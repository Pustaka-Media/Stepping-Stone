<h1>Sistem Kendali Loop Terbuka dan Tertutup</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Loop terbuka vs tertutup; feedback control; set-point; error; gangguan; contoh aplikasi di rumah (AC) dan industri. TIDAK membahas transfer function (dibahas di Buku 03, rumpun Rekayasa Sistem Kendali)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang set-point</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung set-point; Batas keabsahan dan kegagalan model set-point; Salah tafsir yang lazim mengenai set-point; Sejarah singkat pemahaman tentang set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang set-point. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Salah tafsir yang lazim mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai set-point dalam batas keabsahan uraian tentang set-point</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang set-point dalam batas keabsahan uraian tentang set-point</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai set-point") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam set-point dalam batas keabsahan uraian tentang set-point</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang set-point</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar set-point; Batas keabsahan dan kegagalan model set-point; Pertanyaan terbuka terkait set-point; Teknik pengukuran yang terkait dengan set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Pokok hubungan dasar set-point pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang set-point. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang set-point. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar set-point") dan subbab berikutnya ("Pertanyaan terbuka terkait set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait set-point dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan set-point dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait set-point") dan subbab berikutnya ("Sintesis sementara mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai set-point dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Set-point</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme set-point langkah demi langkah; Bukti, data, dan contoh pendukung set-point; Batas keabsahan dan kegagalan model set-point; Salah tafsir yang lazim mengenai set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme set-point langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme set-point langkah demi langkah dalam set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam set-point. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme set-point langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Salah tafsir yang lazim mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai set-point dalam set-point</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Sintesis sementara mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai set-point dalam set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar loop terbuka vs tertutup; Mekanisme loop terbuka vs tertutup langkah demi langkah; Bukti, data, dan contoh pendukung loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loop terbuka vs tertutup dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Penerapan loop terbuka vs tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loop terbuka vs tertutup pada kasus nyata dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai error</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian error dan kedudukannya dalam bab ini; Mekanisme error langkah demi langkah; Bukti, data, dan contoh pendukung error; Penerapan error pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian error dalam bukti dan data mengenai error</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai error. Ruang subbab berikutnya ("Mekanisme error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme error langkah demi langkah dalam bukti dan data mengenai error</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung error pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme error langkah demi langkah") dan subbab berikutnya ("Penerapan error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan error pada kasus nyata dalam bukti dan data mengenai error</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung error") dan subbab berikutnya ("Batas keabsahan dan kegagalan model error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai error</li>
    <li>Pokok kegagalan model error pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan error pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam error dalam bukti dan data mengenai error</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai error. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model error") dan subbab berikutnya ("Sintesis sementara mengenai error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai error dalam bukti dan data mengenai error</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai error. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: feedback control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian feedback control dan kedudukannya dalam bab ini; Penerapan feedback control pada kasus nyata; Pertanyaan terbuka terkait feedback control; Sejarah singkat pemahaman tentang feedback control. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: feedback control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian feedback control dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian feedback control dalam pendalaman: feedback control</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab berikutnya ("Penerapan feedback control pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan feedback control pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan feedback control pada kasus nyata dalam pendalaman: feedback control</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Pengertian feedback control dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Penerapan feedback control pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: feedback control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait feedback control") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang feedback control") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan feedback control") dan subbab berikutnya ("Sintesis sementara mengenai feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: feedback control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri; Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri; Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian contoh aplikasi di rumah (AC) dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok hubungan dasar contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok kegagalan model contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Sintesis sementara mengenai contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh aplikasi di rumah (AC) dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendalaman: error</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar error; Bukti, data, dan contoh pendukung error; Batas keabsahan dan kegagalan model error; Pertanyaan terbuka terkait error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: error</li>
    <li>Pokok hubungan dasar error pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: error dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung error pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: error. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar error") dan subbab berikutnya ("Batas keabsahan dan kegagalan model error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: error</li>
    <li>Pokok kegagalan model error pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: error. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung error") dan subbab berikutnya ("Pertanyaan terbuka terkait error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait error dalam pendalaman: error</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model error") dan subbab berikutnya ("Sintesis sementara mengenai error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai error dalam pendalaman: error</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme loop terbuka vs tertutup langkah demi langkah; Bukti, data, dan contoh pendukung loop terbuka vs tertutup; Batas keabsahan dan kegagalan model loop terbuka vs tertutup; Sejarah singkat pemahaman tentang loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai loop terbuka vs tertutup. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop terbuka vs tertutup dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai loop terbuka vs tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri; Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri; Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok kegagalan model contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar loop terbuka vs tertutup; Penerapan loop terbuka vs tertutup pada kasus nyata; Sejarah singkat pemahaman tentang loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loop terbuka vs tertutup dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang loop terbuka vs tertutup. Ruang subbab sebelumnya ("Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan loop terbuka vs tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loop terbuka vs tertutup pada kasus nyata dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop terbuka vs tertutup dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loop terbuka vs tertutup dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang loop terbuka vs tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi kasus: error pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian error dan kedudukannya dalam bab ini; Mekanisme error langkah demi langkah; Batas keabsahan dan kegagalan model error; Teknik pengukuran yang terkait dengan error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: error pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian error dalam studi kasus: error pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: error pada sistem nyata. Ruang subbab berikutnya ("Mekanisme error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme error langkah demi langkah dalam studi kasus: error pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: error pada sistem nyata. Ruang subbab sebelumnya ("Pengertian error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: error pada sistem nyata</li>
    <li>Pokok kegagalan model error pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: error pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme error langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan error dalam studi kasus: error pada sistem nyata</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: error pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam error dalam studi kasus: error pada sistem nyata</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: error pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan gangguan dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian gangguan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar gangguan; Penerapan gangguan pada kasus nyata; Salah tafsir yang lazim mengenai gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan gangguan dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gangguan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar gangguan pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian gangguan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan gangguan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan gangguan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gangguan pada kasus nyata dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gangguan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan gangguan dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan gangguan pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gangguan") dan subbab berikutnya ("Sintesis sementara mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang set-point</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian set-point dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung set-point; Batas keabsahan dan kegagalan model set-point; Sejarah singkat pemahaman tentang set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian set-point dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Pengertian set-point dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang set-point") dan subbab berikutnya ("Sintesis sementara mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar loop terbuka vs tertutup; Mekanisme loop terbuka vs tertutup langkah demi langkah; Penerapan loop terbuka vs tertutup pada kasus nyata; Batas keabsahan dan kegagalan model loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk loop terbuka vs tertutup. Ruang subbab berikutnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk loop terbuka vs tertutup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan loop terbuka vs tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loop terbuka vs tertutup pada kasus nyata dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop terbuka vs tertutup dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") dan subbab berikutnya ("Sintesis sementara mengenai loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loop terbuka vs tertutup dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk loop terbuka vs tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar loop terbuka vs tertutup; Mekanisme loop terbuka vs tertutup langkah demi langkah; Bukti, data, dan contoh pendukung loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loop terbuka vs tertutup dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loop terbuka vs tertutup dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Gangguan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar gangguan; Salah tafsir yang lazim mengenai gangguan; Sejarah singkat pemahaman tentang gangguan; Teknik pengukuran yang terkait dengan gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gangguan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam gangguan</li>
    <li>Pokok hubungan dasar gangguan pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gangguan. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gangguan dalam gangguan</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gangguan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gangguan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gangguan dalam gangguan</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gangguan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gangguan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gangguan dalam gangguan</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gangguan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gangguan dalam gangguan</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gangguan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi kasus: gangguan pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian gangguan dan kedudukannya dalam bab ini; Mekanisme gangguan langkah demi langkah; Bukti, data, dan contoh pendukung gangguan; Pertanyaan terbuka terkait gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: gangguan pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gangguan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: gangguan pada sistem nyata. Ruang subbab berikutnya ("Mekanisme gangguan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gangguan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gangguan langkah demi langkah dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gangguan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian gangguan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gangguan pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gangguan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme gangguan langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gangguan pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gangguan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gangguan pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gangguan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gangguan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gangguan") dan subbab berikutnya ("Sintesis sementara mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gangguan pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Model teoretis untuk contoh aplikasi di rumah (AC) dan industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah; Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri; Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata; Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk contoh aplikasi di rumah (AC) dan industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh aplikasi di rumah (AC) dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah") dan subbab berikutnya ("Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh aplikasi di rumah (AC) dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok kegagalan model contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Parameter penentu dan sensitivitasnya pada set-point</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme set-point langkah demi langkah; Bukti, data, dan contoh pendukung set-point; Pertanyaan terbuka terkait set-point; Sejarah singkat pemahaman tentang set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme set-point langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme set-point langkah demi langkah dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Mekanisme set-point langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait set-point dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang set-point dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait set-point") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan set-point dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
