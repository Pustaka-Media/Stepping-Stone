<h1>Kestabilan: Routh–Hurwitz dan Root Locus</h1>

<h2>Daftar Bab Buku 72</h2>

<p><strong>Batas Cakupan:</strong> Konsep kestabilan (BIBO, stabilitas internal pengantar); kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol); relative stability dan daerah stabilitas di s-plane; root locus: konstruksi aturan (jumlah/segmen asimtot, sudut keluar/masuk, titik persilangan sumbu), efek penambahan pole/zero; perancangan via root locus (penguatan, pergeseran pole); batas kestabilan absolut. TIDAK membahas analisis frekuensi dan margin (milik Buku 73 (Kontrol Mekatronika dan Robotika)), tidak membahas desain kompensator penuh (milik Buku 76 (Kontrol Mekatronika dan Robotika)), dan tidak membahas kestabilan nonlinier (milik Buku 80 (Kontrol Mekatronika dan Robotika))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole); Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah; Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perancangan via root locus (penguatan dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok hubungan dasar perancangan via root locus (penguatan pada subbab ini</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perancangan via root locus (penguatan dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perancangan via root locus (penguatan dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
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
  <p>Di sini teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perancangan via root locus (penguatan dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Sintesis sementara mengenai perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perancangan via root locus (penguatan dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole); Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole); Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perancangan via root locus (penguatan dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok hubungan dasar perancangan via root locus (penguatan pada subbab ini</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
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
  <p>Di sini pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perancangan via root locus (penguatan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perancangan via root locus (penguatan dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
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
  <p>Di sini pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perancangan via root locus (penguatan dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perancangan via root locus (penguatan dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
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
  <p>Di sini pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan batas kestabilan absolut</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar batas kestabilan absolut; Batas keabsahan dan kegagalan model batas kestabilan absolut; Salah tafsir yang lazim mengenai batas kestabilan absolut; Teknik pengukuran yang terkait dengan batas kestabilan absolut. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan batas kestabilan absolut sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar batas kestabilan absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan batas kestabilan absolut</li>
    <li>Pokok hubungan dasar batas kestabilan absolut pada subbab ini</li>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan batas kestabilan absolut. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model batas kestabilan absolut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model batas kestabilan absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan batas kestabilan absolut</li>
    <li>Pokok kegagalan model batas kestabilan absolut pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan batas kestabilan absolut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar batas kestabilan absolut") dan subbab berikutnya ("Salah tafsir yang lazim mengenai batas kestabilan absolut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai batas kestabilan absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai batas kestabilan absolut dalam contoh penerapan gagasan batas kestabilan absolut</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan batas kestabilan absolut. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model batas kestabilan absolut") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan batas kestabilan absolut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan batas kestabilan absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan batas kestabilan absolut dalam contoh penerapan gagasan batas kestabilan absolut</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan batas kestabilan absolut. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai batas kestabilan absolut") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam batas kestabilan absolut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam batas kestabilan absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam batas kestabilan absolut dalam contoh penerapan gagasan batas kestabilan absolut</li>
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
  <p>Di sini contoh penerapan gagasan batas kestabilan absolut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan batas kestabilan absolut") dan subbab berikutnya ("Sintesis sementara mengenai batas kestabilan absolut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai batas kestabilan absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai batas kestabilan absolut dalam contoh penerapan gagasan batas kestabilan absolut</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan batas kestabilan absolut. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam batas kestabilan absolut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dan kedudukannya dalam bab ini; Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah; Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Penerapan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian root locus: konstruksi aturan (jumlah/segmen asimtot dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Pengertian root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah") dan subbab berikutnya ("Penerapan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan root locus: konstruksi aturan (jumlah/segmen asimtot dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Penerapan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Sintesis sementara mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai root locus: konstruksi aturan (jumlah/segmen asimtot dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendalaman: relative stability dan daerah stabilitas di s-plane</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian relative stability dan daerah stabilitas di s-plane dan kedudukannya dalam bab ini; Penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata; Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane; Perbandingan dengan pendekatan lain dalam relative stability dan daerah stabilitas di s-plane. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: relative stability dan daerah stabilitas di s-plane sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian relative stability dan daerah stabilitas di s-plane dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian relative stability dalam pendalaman: relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: relative stability dan daerah stabilitas di s-plane. Ruang subbab berikutnya ("Penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan relative stability dalam pendalaman: relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: relative stability dan daerah stabilitas di s-plane dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian relative stability dan daerah stabilitas di s-plane dan kedudukannya dalam bab ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan relative stability dalam pendalaman: relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: relative stability dan daerah stabilitas di s-plane. Ruang subbab sebelumnya ("Penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam relative stability dalam pendalaman: relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: relative stability dan daerah stabilitas di s-plane. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane") dan subbab berikutnya ("Sintesis sementara mengenai relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai relative stability dalam pendalaman: relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: relative stability dan daerah stabilitas di s-plane. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Batas keabsahan dan kegagalan model root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot pada subbab ini</li>
    <li>Pokok sudut pada subbab ini</li>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok kegagalan model root locus: konstruksi aturan (jumlah/segmen asimtot pada subbab ini</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Sintesis sementara mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai root locus: konstruksi aturan (jumlah/segmen asimtot dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah; Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot pada subbab ini</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam root locus: konstruksi aturan (jumlah/segmen asimtot dalam contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dan kedudukannya dalam bab ini; Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah; Penerapan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) pada kasus nyata; Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kriteria Routh–Hurwitz dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab berikutnya ("Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria Routh–Hurwitz dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Pengertian kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kriteria Routh–Hurwitz dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kegagalan model kriteria Routh–Hurwitz pada subbab ini</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Penerapan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Sintesis sementara mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kriteria Routh–Hurwitz dalam sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian konsep kestabilan (BIBO, stabilitas internal pengantar) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar); Mekanisme konsep kestabilan (BIBO, stabilitas internal pengantar) langkah demi langkah; Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian konsep kestabilan (BIBO, stabilitas internal pengantar) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian konsep kestabilan (BIBO dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok hubungan dasar konsep kestabilan (BIBO pada subbab ini</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian konsep kestabilan (BIBO, stabilitas internal pengantar) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme konsep kestabilan (BIBO, stabilitas internal pengantar) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme konsep kestabilan (BIBO, stabilitas internal pengantar) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme konsep kestabilan (BIBO dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) langkah demi langkah pada subbab ini</li>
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
  <p>Di sini contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung konsep kestabilan (BIBO pada subbab ini</li>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar). Ruang subbab sebelumnya ("Mekanisme konsep kestabilan (BIBO, stabilitas internal pengantar) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan konsep kestabilan (BIBO dalam contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah; Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol); Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol); Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria Routh–Hurwitz dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kriteria Routh–Hurwitz pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kegagalan model kriteria Routh–Hurwitz pada subbab ini</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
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
  <p>Di sini perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Pertanyaan terbuka terkait kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kriteria Routh–Hurwitz dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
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
  <p>Di sini perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kriteria Routh–Hurwitz dalam perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata; Batas keabsahan dan kegagalan model relative stability dan daerah stabilitas di s-plane; Salah tafsir yang lazim mengenai relative stability dan daerah stabilitas di s-plane; Pertanyaan terbuka terkait relative stability dan daerah stabilitas di s-plane. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai relative stability dan daerah stabilitas di s-plane sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan relative stability dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada kasus nyata pada subbab ini</li>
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
  <p>Di sini bukti dan data mengenai relative stability dan daerah stabilitas di s-plane dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok kegagalan model relative stability pada subbab ini</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane. Ruang subbab sebelumnya ("Penerapan relative stability dan daerah stabilitas di s-plane pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai relative stability dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model relative stability dan daerah stabilitas di s-plane") dan subbab berikutnya ("Pertanyaan terbuka terkait relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait relative stability dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai relative stability dan daerah stabilitas di s-plane") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan relative stability dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai relative stability dan daerah stabilitas di s-plane dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait relative stability dan daerah stabilitas di s-plane") dan subbab berikutnya ("Sintesis sementara mengenai relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai relative stability dan daerah stabilitas di s-plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai relative stability dalam bukti dan data mengenai relative stability dan daerah stabilitas di s-plane</li>
    <li>Pokok daerah stabilitas di s-plane pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai relative stability dan daerah stabilitas di s-plane dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan relative stability dan daerah stabilitas di s-plane") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah; Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut; Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot pada subbab ini</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab berikutnya ("Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut langkah demi langkah pada subbab ini</li>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Mekanisme root locus: konstruksi aturan (jumlah/segmen asimtot, sudut langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Sejarah singkat pemahaman tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang root locus: konstruksi aturan (jumlah/segmen asimtot dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan root locus: konstruksi aturan (jumlah/segmen asimtot dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut</li>
    <li>Pokok sudut pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk root locus: konstruksi aturan (jumlah/segmen asimtot, sudut. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang root locus: konstruksi aturan (jumlah/segmen asimtot, sudut") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini; Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah; Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole); Penerapan perancangan via root locus (penguatan, pergeseran pole) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perancangan via root locus (penguatan dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole). Ruang subbab berikutnya ("Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perancangan via root locus (penguatan dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perancangan via root locus (penguatan pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah") dan subbab berikutnya ("Penerapan perancangan via root locus (penguatan, pergeseran pole) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan perancangan via root locus (penguatan, pergeseran pole) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan perancangan via root locus (penguatan dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok kegagalan model perancangan via root locus (penguatan pada subbab ini</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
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
  <p>Di sini parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan perancangan via root locus (penguatan, pergeseran pole) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perancangan via root locus (penguatan dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perancangan via root locus (penguatan dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol); Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah; Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol); Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok hubungan dasar kriteria Routh–Hurwitz pada subbab ini</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab berikutnya ("Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria Routh–Hurwitz dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kriteria Routh–Hurwitz pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Mekanisme kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Pertanyaan terbuka terkait kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kriteria Routh–Hurwitz dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") dan subbab berikutnya ("Sintesis sementara mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kriteria Routh–Hurwitz dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)</li>
    <li>Pokok kasus khusus (baris nol pada subbab ini</li>
    <li>Pokok kolom nol) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kriteria Routh–Hurwitz dan kasus khusus (baris nol, kolom nol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole); Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole); Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perancangan via root locus (penguatan dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata</li>
    <li>Pokok hubungan dasar perancangan via root locus (penguatan pada subbab ini</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata</li>
    <li>Pokok kegagalan model perancangan via root locus (penguatan pada subbab ini</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perancangan via root locus (penguatan dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: perancangan via root locus (penguatan, pergeseran pole) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian konsep kestabilan (BIBO, stabilitas internal pengantar) dan kedudukannya dalam bab ini; Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata; Pertanyaan terbuka terkait konsep kestabilan (BIBO, stabilitas internal pengantar); Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian konsep kestabilan (BIBO, stabilitas internal pengantar) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar). Ruang subbab berikutnya ("Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian konsep kestabilan (BIBO, stabilitas internal pengantar) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait konsep kestabilan (BIBO, stabilitas internal pengantar)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)") dan subbab berikutnya ("Sintesis sementara mengenai konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai konsep kestabilan (BIBO dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar)</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar konsep kestabilan (BIBO, stabilitas internal pengantar). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar); Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar); Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata; Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar konsep kestabilan (BIBO pada subbab ini</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung konsep kestabilan (BIBO pada subbab ini</li>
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
  <p>Di sini keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar konsep kestabilan (BIBO, stabilitas internal pengantar)") dan subbab berikutnya ("Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan konsep kestabilan (BIBO dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini</li>
    <li>Pokok stabilitas internal pengantar) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung konsep kestabilan (BIBO, stabilitas internal pengantar)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konsep kestabilan (BIBO dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan konsep kestabilan (BIBO, stabilitas internal pengantar) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan konsep kestabilan (BIBO, stabilitas internal pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan konsep kestabilan (BIBO dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini</li>
    <li>Pokok stabilitas internal pengantar) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan konsep kestabilan (BIBO, stabilitas internal pengantar) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang konsep kestabilan (BIBO, stabilitas internal pengantar)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perancangan via root locus (penguatan, pergeseran pole)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini; Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah; Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole); Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perancangan via root locus (penguatan, pergeseran pole) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perancangan via root locus (penguatan dalam perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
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
  <p>Di sini perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perancangan via root locus (penguatan dalam perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perancangan via root locus (penguatan, pergeseran pole) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perancangan via root locus (penguatan pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perancangan via root locus (penguatan, pergeseran pole) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme perancangan via root locus (penguatan, pergeseran pole) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perancangan via root locus (penguatan dalam perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perancangan via root locus (penguatan, pergeseran pole)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan, pergeseran pole)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perancangan via root locus (penguatan dalam perancangan via root locus (penguatan, pergeseran pole)</li>
    <li>Pokok pergeseran pole) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perancangan via root locus (penguatan, pergeseran pole). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perancangan via root locus (penguatan, pergeseran pole)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kestabilan: Routh–Hurwitz dan Root Locus" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kestabilan: Routh–Hurwitz dan Root Locus. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
