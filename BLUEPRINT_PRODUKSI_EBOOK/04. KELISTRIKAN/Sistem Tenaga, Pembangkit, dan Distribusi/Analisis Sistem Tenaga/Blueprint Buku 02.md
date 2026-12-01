<h1>Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Load flow equations; Jacobian matrix; Newton-Raphson iteration; Gauss-Seidel; PQ/PV/Slack bus; convergence criteria. TIDAK membahas optimal power flow (dibahas di Buku 04, rumpun Analisis Sistem Tenaga)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk load flow equations</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar load flow equations; Bukti, data, dan contoh pendukung load flow equations; Pertanyaan terbuka terkait load flow equations; Sejarah singkat pemahaman tentang load flow equations. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk load flow equations sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk load flow equations</li>
    <li>Pokok hubungan dasar load flow equations pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk load flow equations. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk load flow equations</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung load flow equations pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar load flow equations") dan subbab berikutnya ("Pertanyaan terbuka terkait load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung load flow equations") dan subbab berikutnya ("Sejarah singkat pemahaman tentang load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk load flow equations. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait load flow equations") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk load flow equations. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang load flow equations") dan subbab berikutnya ("Sintesis sementara mengenai load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk load flow equations. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: PQ/PV/Slack bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PQ/PV/Slack bus; Pertanyaan terbuka terkait PQ/PV/Slack bus; Teknik pengukuran yang terkait dengan PQ/PV/Slack bus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan PQ/PV/Slack bus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam PQ/PV/Slack bus. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam PQ/PV/Slack bus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam PQ/PV/Slack bus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam PQ/PV/Slack bus. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PQ/PV/Slack bus") dan subbab berikutnya ("Sintesis sementara mengenai PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam PQ/PV/Slack bus. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme newton-Raphson iteration langkah demi langkah; Bukti, data, dan contoh pendukung newton-Raphson iteration; Penerapan newton-Raphson iteration pada kasus nyata; Batas keabsahan dan kegagalan model newton-Raphson iteration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme newton-Raphson iteration langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme newton-Raphson iteration langkah demi langkah dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme newton-Raphson iteration langkah demi langkah") dan subbab berikutnya ("Penerapan newton-Raphson iteration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan newton-Raphson iteration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan newton-Raphson iteration pada kasus nyata dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") dan subbab berikutnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Pokok kegagalan model newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan newton-Raphson iteration pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang newton-Raphson iteration dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam newton-Raphson iteration dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait load flow equations</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar load flow equations; Bukti, data, dan contoh pendukung load flow equations; Sejarah singkat pemahaman tentang load flow equations; Teknik pengukuran yang terkait dengan load flow equations. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait load flow equations sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait load flow equations</li>
    <li>Pokok hubungan dasar load flow equations pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait load flow equations. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait load flow equations</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung load flow equations pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar load flow equations") dan subbab berikutnya ("Sejarah singkat pemahaman tentang load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang load flow equations dalam teknik analisis terkait load flow equations</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait load flow equations. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung load flow equations") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan load flow equations dalam teknik analisis terkait load flow equations</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang load flow equations") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam load flow equations dalam teknik analisis terkait load flow equations</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait load flow equations. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan PQ/PV/Slack bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PQ/PV/Slack bus; Penerapan PQ/PV/Slack bus pada kasus nyata; Batas keabsahan dan kegagalan model PQ/PV/Slack bus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan PQ/PV/Slack bus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PQ/PV/Slack bus dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PQ/PV/Slack bus. Ruang subbab sebelumnya ("Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan PQ/PV/Slack bus pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PQ/PV/Slack bus pada kasus nyata dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PQ/PV/Slack bus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Pokok kegagalan model PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PQ/PV/Slack bus. Ruang subbab sebelumnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar gauss-Seidel; Mekanisme gauss-Seidel langkah demi langkah; Salah tafsir yang lazim mengenai gauss-Seidel; Pertanyaan terbuka terkait gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Pokok hubungan dasar gauss-Seidel pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme gauss-Seidel langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gauss-Seidel langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gauss-Seidel langkah demi langkah dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gauss-Seidel") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme gauss-Seidel langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gauss-Seidel") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gauss-Seidel") dan subbab berikutnya ("Sintesis sementara mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teknik analisis terkait newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar newton-Raphson iteration; Mekanisme newton-Raphson iteration langkah demi langkah; Bukti, data, dan contoh pendukung newton-Raphson iteration; Penerapan newton-Raphson iteration pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Pokok hubungan dasar newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab berikutnya ("Mekanisme newton-Raphson iteration langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme newton-Raphson iteration langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme newton-Raphson iteration langkah demi langkah dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar newton-Raphson iteration") dan subbab berikutnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab sebelumnya ("Mekanisme newton-Raphson iteration langkah demi langkah") dan subbab berikutnya ("Penerapan newton-Raphson iteration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan newton-Raphson iteration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan newton-Raphson iteration pada kasus nyata dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") dan subbab berikutnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait newton-Raphson iteration dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab sebelumnya ("Penerapan newton-Raphson iteration pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan pendekatan dalam memahami jacobian matrix</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar jacobian matrix; Mekanisme jacobian matrix langkah demi langkah; Salah tafsir yang lazim mengenai jacobian matrix; Teknik pengukuran yang terkait dengan jacobian matrix. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami jacobian matrix sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Pokok hubungan dasar jacobian matrix pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami jacobian matrix. Ruang subbab berikutnya ("Mekanisme jacobian matrix langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme jacobian matrix langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme jacobian matrix langkah demi langkah dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar jacobian matrix") dan subbab berikutnya ("Salah tafsir yang lazim mengenai jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai jacobian matrix dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme jacobian matrix langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jacobian matrix dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai jacobian matrix") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam jacobian matrix dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami jacobian matrix. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar gauss-Seidel; Bukti, data, dan contoh pendukung gauss-Seidel; Penerapan gauss-Seidel pada kasus nyata; Batas keabsahan dan kegagalan model gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam gauss-Seidel</li>
    <li>Pokok hubungan dasar gauss-Seidel pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gauss-Seidel") dan subbab berikutnya ("Penerapan gauss-Seidel pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan gauss-Seidel pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gauss-Seidel pada kasus nyata dalam gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam gauss-Seidel</li>
    <li>Pokok kegagalan model gauss-Seidel pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab sebelumnya ("Penerapan gauss-Seidel pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gauss-Seidel dalam gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gauss-Seidel. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang jacobian matrix</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian jacobian matrix dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung jacobian matrix; Batas keabsahan dan kegagalan model jacobian matrix; Salah tafsir yang lazim mengenai jacobian matrix. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang jacobian matrix sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jacobian matrix dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung jacobian matrix pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian jacobian matrix dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Pokok kegagalan model jacobian matrix pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung jacobian matrix") dan subbab berikutnya ("Salah tafsir yang lazim mengenai jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jacobian matrix") dan subbab berikutnya ("Pertanyaan terbuka terkait jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai jacobian matrix") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang convergence criteria</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme convergence criteria langkah demi langkah; Bukti, data, dan contoh pendukung convergence criteria; Penerapan convergence criteria pada kasus nyata; Teknik pengukuran yang terkait dengan convergence criteria. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang convergence criteria sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme convergence criteria langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme convergence criteria langkah demi langkah dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung convergence criteria pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab sebelumnya ("Mekanisme convergence criteria langkah demi langkah") dan subbab berikutnya ("Penerapan convergence criteria pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan convergence criteria pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan convergence criteria pada kasus nyata dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung convergence criteria") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan convergence criteria dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan convergence criteria pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai convergence criteria dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Besaran dan hubungan kunci pada load flow equations</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian load flow equations dan kedudukannya dalam bab ini; Penerapan load flow equations pada kasus nyata; Pertanyaan terbuka terkait load flow equations; Teknik pengukuran yang terkait dengan load flow equations. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada load flow equations sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian load flow equations dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada load flow equations. Ruang subbab berikutnya ("Penerapan load flow equations pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan load flow equations pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan load flow equations pada kasus nyata dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian load flow equations dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada load flow equations. Ruang subbab sebelumnya ("Penerapan load flow equations pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait load flow equations") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada load flow equations. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian newton-Raphson iteration dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung newton-Raphson iteration; Penerapan newton-Raphson iteration pada kasus nyata; Batas keabsahan dan kegagalan model newton-Raphson iteration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: newton-Raphson iteration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan newton-Raphson iteration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan newton-Raphson iteration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan newton-Raphson iteration pada kasus nyata dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") dan subbab berikutnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: newton-Raphson iteration</li>
    <li>Pokok kegagalan model newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab sebelumnya ("Penerapan newton-Raphson iteration pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait newton-Raphson iteration") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Mekanisme di balik gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar gauss-Seidel; Mekanisme gauss-Seidel langkah demi langkah; Bukti, data, dan contoh pendukung gauss-Seidel; Penerapan gauss-Seidel pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik gauss-Seidel</li>
    <li>Pokok hubungan dasar gauss-Seidel pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab berikutnya ("Mekanisme gauss-Seidel langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gauss-Seidel langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gauss-Seidel langkah demi langkah dalam mekanisme di balik gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gauss-Seidel") dan subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme gauss-Seidel langkah demi langkah") dan subbab berikutnya ("Penerapan gauss-Seidel pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan gauss-Seidel pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gauss-Seidel pada kasus nyata dalam mekanisme di balik gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik gauss-Seidel</li>
    <li>Pokok kegagalan model gauss-Seidel pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Penerapan gauss-Seidel pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam mekanisme di balik gauss-Seidel</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: convergence criteria pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian convergence criteria dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar convergence criteria; Mekanisme convergence criteria langkah demi langkah; Batas keabsahan dan kegagalan model convergence criteria. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: convergence criteria pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian convergence criteria dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: convergence criteria pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Pokok hubungan dasar convergence criteria pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Pengertian convergence criteria dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme convergence criteria langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme convergence criteria langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme convergence criteria langkah demi langkah dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar convergence criteria") dan subbab berikutnya ("Batas keabsahan dan kegagalan model convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Pokok kegagalan model convergence criteria pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme convergence criteria langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: convergence criteria pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model convergence criteria") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: convergence criteria pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai convergence criteria") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Jacobian matrix</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian jacobian matrix dan kedudukannya dalam bab ini; Mekanisme jacobian matrix langkah demi langkah; Penerapan jacobian matrix pada kasus nyata; Batas keabsahan dan kegagalan model jacobian matrix. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan jacobian matrix sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jacobian matrix dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jacobian matrix dalam jacobian matrix</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jacobian matrix. Ruang subbab berikutnya ("Mekanisme jacobian matrix langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme jacobian matrix langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme jacobian matrix langkah demi langkah dalam jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jacobian matrix. Ruang subbab sebelumnya ("Pengertian jacobian matrix dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan jacobian matrix pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan jacobian matrix pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan jacobian matrix pada kasus nyata dalam jacobian matrix</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Mekanisme jacobian matrix langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam jacobian matrix</li>
    <li>Pokok kegagalan model jacobian matrix pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Penerapan jacobian matrix pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jacobian matrix dalam jacobian matrix</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jacobian matrix") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jacobian matrix dalam jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jacobian matrix") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam jacobian matrix dalam jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jacobian matrix. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme gauss-Seidel langkah demi langkah; Bukti, data, dan contoh pendukung gauss-Seidel; Pertanyaan terbuka terkait gauss-Seidel; Sejarah singkat pemahaman tentang gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme gauss-Seidel langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gauss-Seidel langkah demi langkah dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme gauss-Seidel langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gauss-Seidel") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gauss-Seidel") dan subbab berikutnya ("Sintesis sementara mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan gauss-Seidel dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian gauss-Seidel dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung gauss-Seidel; Batas keabsahan dan kegagalan model gauss-Seidel; Pertanyaan terbuka terkait gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan gauss-Seidel dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gauss-Seidel dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian gauss-Seidel dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model gauss-Seidel pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Pertanyaan terbuka terkait gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gauss-Seidel") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gauss-Seidel") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan gauss-Seidel dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gauss-Seidel") dan subbab berikutnya ("Sintesis sementara mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian newton-Raphson iteration dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model newton-Raphson iteration; Pertanyaan terbuka terkait newton-Raphson iteration; Sejarah singkat pemahaman tentang newton-Raphson iteration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam newton-Raphson iteration. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam newton-Raphson iteration</li>
    <li>Pokok kegagalan model newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam newton-Raphson iteration. Ruang subbab sebelumnya ("Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam newton-Raphson iteration. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") dan subbab berikutnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait newton-Raphson iteration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam newton-Raphson iteration. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Convergence criteria</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian convergence criteria dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung convergence criteria; Penerapan convergence criteria pada kasus nyata; Salah tafsir yang lazim mengenai convergence criteria. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan convergence criteria sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian convergence criteria dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian convergence criteria dalam convergence criteria</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam convergence criteria</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung convergence criteria pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian convergence criteria dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan convergence criteria pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan convergence criteria pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan convergence criteria pada kasus nyata dalam convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung convergence criteria") dan subbab berikutnya ("Salah tafsir yang lazim mengenai convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai convergence criteria dalam convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan convergence criteria pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait convergence criteria dalam convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai convergence criteria") dan subbab berikutnya ("Sejarah singkat pemahaman tentang convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang convergence criteria dalam convergence criteria</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convergence criteria. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait convergence criteria") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam convergence criteria dalam convergence criteria</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Perbandingan pendekatan dalam memahami PQ/PV/Slack bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung PQ/PV/Slack bus; Penerapan PQ/PV/Slack bus pada kasus nyata; Batas keabsahan dan kegagalan model PQ/PV/Slack bus; Pertanyaan terbuka terkait PQ/PV/Slack bus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PQ/PV/Slack bus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab berikutnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan PQ/PV/Slack bus pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PQ/PV/Slack bus pada kasus nyata dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Pokok kegagalan model PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PQ/PV/Slack bus dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") dan subbab berikutnya ("Sintesis sementara mengenai PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PQ/PV/Slack bus dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
