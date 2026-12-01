<h1>MOSFET dan IGBT Daya: Switching dan R_DS(on)</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> MOSFET daya (IRF540, IRFP460); R_DS(on) vs V_DS rating; IGBT untuk tegangan tinggi (›600V); gate driver IC; switching losses. TIDAK membahas konverter DC-DC (dibahas di Buku 20, rumpun Elektronika Daya)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini; Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: MOSFET dan IGBT Daya: Switching dan R_DS(on) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V); Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah; Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IGBT untuk tegangan tinggi (›600V) dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok hubungan dasar IGBT untuk tegangan tinggi (›600V) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok kegagalan model IGBT untuk tegangan tinggi (›600V) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V) dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V); Salah tafsir yang lazim mengenai IGBT untuk tegangan tinggi (›600V); Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai IGBT untuk tegangan tinggi (›600V) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IGBT untuk tegangan tinggi (›600V) dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok hubungan dasar IGBT untuk tegangan tinggi (›600V) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IGBT untuk tegangan tinggi (›600V) dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai IGBT untuk tegangan tinggi (›600V) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V) dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IGBT untuk tegangan tinggi (›600V) dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai IGBT untuk tegangan tinggi (›600V) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V) dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Sintesis sementara mengenai IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IGBT untuk tegangan tinggi (›600V) dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating; Penerapan r_DS(on) vs V_DS rating pada kasus nyata; Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating; Pertanyaan terbuka terkait r_DS(on) vs V_DS rating. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: r_DS(on) vs V_DS rating pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</li>
    <li>Pokok hubungan dasar r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: r_DS(on) vs V_DS rating pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan r_DS(on) vs V_DS rating pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan r_DS(on) vs V_DS rating pada kasus nyata dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: r_DS(on) vs V_DS rating pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating") dan subbab berikutnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata. Ruang subbab sebelumnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait r_DS(on) vs V_DS rating dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") dan subbab berikutnya ("Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait r_DS(on) vs V_DS rating") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: r_DS(on) vs V_DS rating pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Mekanisme di balik MOSFET daya (IRF540, IRFP460)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini; Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata; Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460); Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik MOSFET daya (IRF540, IRFP460) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian MOSFET daya (IRF540 dalam mekanisme di balik MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik MOSFET daya (IRF540, IRFP460). Ruang subbab berikutnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan MOSFET daya (IRF540 dalam mekanisme di balik MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MOSFET daya (IRF540 dalam mekanisme di balik MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MOSFET daya (IRF540 dalam mekanisme di balik MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Sintesis sementara mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai MOSFET daya (IRF540 dalam mekanisme di balik MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan r_DS(on) vs V_DS rating</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating; Penerapan r_DS(on) vs V_DS rating pada kasus nyata; Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan r_DS(on) vs V_DS rating sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian r_DS(on) vs V_DS rating dalam contoh penerapan gagasan r_DS(on) vs V_DS rating</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan r_DS(on) vs V_DS rating</li>
    <li>Pokok hubungan dasar r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan r_DS(on) vs V_DS rating pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan r_DS(on) vs V_DS rating pada kasus nyata dalam contoh penerapan gagasan r_DS(on) vs V_DS rating</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating") dan subbab berikutnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan r_DS(on) vs V_DS rating</li>
    <li>Pokok kegagalan model r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating dalam contoh penerapan gagasan r_DS(on) vs V_DS rating</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating dalam contoh penerapan gagasan r_DS(on) vs V_DS rating</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada gate driver IC</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian gate driver IC dan kedudukannya dalam bab ini; Mekanisme gate driver IC langkah demi langkah; Bukti, data, dan contoh pendukung gate driver IC; Penerapan gate driver IC pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada gate driver IC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gate driver IC dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gate driver IC dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada gate driver IC. Ruang subbab berikutnya ("Mekanisme gate driver IC langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gate driver IC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gate driver IC langkah demi langkah dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada gate driver IC. Ruang subbab sebelumnya ("Pengertian gate driver IC dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gate driver IC pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada gate driver IC. Ruang subbab sebelumnya ("Mekanisme gate driver IC langkah demi langkah") dan subbab berikutnya ("Penerapan gate driver IC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan gate driver IC pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gate driver IC pada kasus nyata dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada gate driver IC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gate driver IC") dan subbab berikutnya ("Pertanyaan terbuka terkait gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gate driver IC dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada gate driver IC. Ruang subbab sebelumnya ("Penerapan gate driver IC pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gate driver IC dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada gate driver IC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gate driver IC") dan subbab berikutnya ("Sintesis sementara mengenai gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gate driver IC dalam besaran dan hubungan kunci pada gate driver IC</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada gate driver IC. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah; Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460); Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460); Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme MOSFET daya (IRF540 dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok IRFP460) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung MOSFET daya (IRF540 pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MOSFET daya (IRF540 dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MOSFET daya (IRF540 dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MOSFET daya (IRF540 dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540 dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Sintesis sementara mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai MOSFET daya (IRF540 dalam studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: MOSFET daya (IRF540, IRFP460) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait MOSFET daya (IRF540, IRFP460)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460); Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata; Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait MOSFET daya (IRF540, IRFP460) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian MOSFET daya (IRF540 dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung MOSFET daya (IRF540 pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan MOSFET daya (IRF540 dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MOSFET daya (IRF540 dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MOSFET daya (IRF540 dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460); Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah; Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian MOSFET daya (IRF540 dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok hubungan dasar MOSFET daya (IRF540 pada subbab ini</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme MOSFET daya (IRF540 dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan MOSFET daya (IRF540 dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MOSFET daya (IRF540 dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MOSFET daya (IRF540 dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam MOSFET daya (IRF540 dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini; Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah; Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata; Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IGBT untuk tegangan tinggi (›600V) dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab berikutnya ("Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Pengertian IGBT untuk tegangan tinggi (›600V) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Mekanisme IGBT untuk tegangan tinggi (›600V) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Pokok kegagalan model IGBT untuk tegangan tinggi (›600V) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Penerapan IGBT untuk tegangan tinggi (›600V) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V) dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V) dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IGBT untuk tegangan tinggi (›600V)") dan subbab berikutnya ("Sintesis sementara mengenai IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai IGBT untuk tegangan tinggi (›600V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IGBT untuk tegangan tinggi (›600V) dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V)</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada IGBT untuk tegangan tinggi (›600V). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IGBT untuk tegangan tinggi (›600V)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang r_DS(on) vs V_DS rating</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini; Mekanisme r_DS(on) vs V_DS rating langkah demi langkah; Penerapan r_DS(on) vs V_DS rating pada kasus nyata; Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang r_DS(on) vs V_DS rating sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian r_DS(on) vs V_DS rating dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme r_DS(on) vs V_DS rating langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme r_DS(on) vs V_DS rating langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme r_DS(on) vs V_DS rating langkah demi langkah dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan r_DS(on) vs V_DS rating pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan r_DS(on) vs V_DS rating pada kasus nyata dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme r_DS(on) vs V_DS rating langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Pokok kegagalan model r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") dan subbab berikutnya ("Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") dan subbab berikutnya ("Sintesis sementara mengenai r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai r_DS(on) vs V_DS rating dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Salah tafsir yang lazim tentang r_DS(on) vs V_DS rating</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini; Mekanisme r_DS(on) vs V_DS rating langkah demi langkah; Penerapan r_DS(on) vs V_DS rating pada kasus nyata; Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang r_DS(on) vs V_DS rating sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian r_DS(on) vs V_DS rating dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme r_DS(on) vs V_DS rating langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme r_DS(on) vs V_DS rating langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme r_DS(on) vs V_DS rating langkah demi langkah dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan r_DS(on) vs V_DS rating pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan r_DS(on) vs V_DS rating pada kasus nyata dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Mekanisme r_DS(on) vs V_DS rating langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating</li>
    <li>Pokok kegagalan model r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating; Mekanisme r_DS(on) vs V_DS rating langkah demi langkah; Penerapan r_DS(on) vs V_DS rating pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian r_DS(on) vs V_DS rating dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Pokok hubungan dasar r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme r_DS(on) vs V_DS rating langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme r_DS(on) vs V_DS rating langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme r_DS(on) vs V_DS rating langkah demi langkah dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar r_DS(on) vs V_DS rating") dan subbab berikutnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan r_DS(on) vs V_DS rating pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan r_DS(on) vs V_DS rating pada kasus nyata dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Mekanisme r_DS(on) vs V_DS rating langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Pokok kegagalan model r_DS(on) vs V_DS rating pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Penerapan r_DS(on) vs V_DS rating pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model r_DS(on) vs V_DS rating") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating dalam perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Contoh penerapan gagasan gate driver IC</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui mekanisme gate driver IC langkah demi langkah; Salah tafsir yang lazim mengenai gate driver IC; Pertanyaan terbuka terkait gate driver IC; Sejarah singkat pemahaman tentang gate driver IC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan gate driver IC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme gate driver IC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gate driver IC langkah demi langkah dalam contoh penerapan gagasan gate driver IC</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan gate driver IC. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gate driver IC dalam contoh penerapan gagasan gate driver IC</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan gate driver IC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme gate driver IC langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gate driver IC dalam contoh penerapan gagasan gate driver IC</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan gate driver IC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gate driver IC") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gate driver IC dalam contoh penerapan gagasan gate driver IC</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan gate driver IC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gate driver IC") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gate driver IC dalam contoh penerapan gagasan gate driver IC</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan gate driver IC. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Salah tafsir yang lazim tentang switching losses</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian switching losses dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar switching losses; Bukti, data, dan contoh pendukung switching losses; Sejarah singkat pemahaman tentang switching losses. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang switching losses sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian switching losses dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian switching losses dalam salah tafsir yang lazim tentang switching losses</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang switching losses. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang switching losses</li>
    <li>Pokok hubungan dasar switching losses pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang switching losses. Ruang subbab sebelumnya ("Pengertian switching losses dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang switching losses</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung switching losses pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang switching losses. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar switching losses") dan subbab berikutnya ("Sejarah singkat pemahaman tentang switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang switching losses dalam salah tafsir yang lazim tentang switching losses</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang switching losses. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung switching losses") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan switching losses dalam salah tafsir yang lazim tentang switching losses</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating; Pertanyaan terbuka terkait r_DS(on) vs V_DS rating; Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian r_DS(on) vs V_DS rating dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Pengertian r_DS(on) vs V_DS rating dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait r_DS(on) vs V_DS rating dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai r_DS(on) vs V_DS rating") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait r_DS(on) vs V_DS rating") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan r_DS(on) vs V_DS rating") dan subbab berikutnya ("Sintesis sementara mengenai r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai r_DS(on) vs V_DS rating</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai r_DS(on) vs V_DS rating dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang r_DS(on) vs V_DS rating. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam r_DS(on) vs V_DS rating") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Batas keabsahan uraian tentang switching losses</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui mekanisme switching losses langkah demi langkah; Bukti, data, dan contoh pendukung switching losses; Penerapan switching losses pada kasus nyata; Batas keabsahan dan kegagalan model switching losses. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang switching losses sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme switching losses langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme switching losses langkah demi langkah dalam batas keabsahan uraian tentang switching losses</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang switching losses</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung switching losses pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang switching losses. Ruang subbab sebelumnya ("Mekanisme switching losses langkah demi langkah") dan subbab berikutnya ("Penerapan switching losses pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan switching losses pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan switching losses pada kasus nyata dalam batas keabsahan uraian tentang switching losses</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung switching losses") dan subbab berikutnya ("Batas keabsahan dan kegagalan model switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang switching losses</li>
    <li>Pokok kegagalan model switching losses pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang switching losses. Ruang subbab sebelumnya ("Penerapan switching losses pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai switching losses dalam batas keabsahan uraian tentang switching losses</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang switching losses. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model switching losses") dan subbab berikutnya ("Pertanyaan terbuka terkait switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait switching losses dalam batas keabsahan uraian tentang switching losses</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai switching losses") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan switching losses dalam batas keabsahan uraian tentang switching losses</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang switching losses. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pendalaman: switching losses</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui besaran penentu dan hubungan dasar switching losses; Mekanisme switching losses langkah demi langkah; Bukti, data, dan contoh pendukung switching losses; Salah tafsir yang lazim mengenai switching losses. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: switching losses sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: switching losses</li>
    <li>Pokok hubungan dasar switching losses pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: switching losses. Ruang subbab berikutnya ("Mekanisme switching losses langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme switching losses langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme switching losses langkah demi langkah dalam pendalaman: switching losses</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar switching losses") dan subbab berikutnya ("Bukti, data, dan contoh pendukung switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: switching losses</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung switching losses pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: switching losses. Ruang subbab sebelumnya ("Mekanisme switching losses langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai switching losses dalam pendalaman: switching losses</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung switching losses") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan switching losses dalam pendalaman: switching losses</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: switching losses. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai switching losses") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam switching losses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam switching losses dalam pendalaman: switching losses</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: switching losses dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan switching losses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Bukti dan data mengenai gate driver IC</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui bukti, data, dan contoh pendukung gate driver IC; Penerapan gate driver IC pada kasus nyata; Batas keabsahan dan kegagalan model gate driver IC; Pertanyaan terbuka terkait gate driver IC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai gate driver IC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai gate driver IC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gate driver IC pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gate driver IC. Ruang subbab berikutnya ("Penerapan gate driver IC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan gate driver IC pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gate driver IC pada kasus nyata dalam bukti dan data mengenai gate driver IC</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gate driver IC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gate driver IC") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai gate driver IC</li>
    <li>Pokok kegagalan model gate driver IC pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gate driver IC. Ruang subbab sebelumnya ("Penerapan gate driver IC pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gate driver IC dalam bukti dan data mengenai gate driver IC</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gate driver IC. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gate driver IC") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gate driver IC dalam bukti dan data mengenai gate driver IC</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gate driver IC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gate driver IC") dan subbab berikutnya ("Sintesis sementara mengenai gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gate driver IC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gate driver IC dalam bukti dan data mengenai gate driver IC</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; kerangka kerja terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gate driver IC. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gate driver IC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pendalaman: MOSFET daya (IRF540, IRFP460)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini; Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah; Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460); Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: MOSFET daya (IRF540, IRFP460) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian MOSFET daya (IRF540 dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: MOSFET daya (IRF540, IRFP460). Ruang subbab berikutnya ("Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme MOSFET daya (IRF540 dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung MOSFET daya (IRF540 pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Mekanisme MOSFET daya (IRF540, IRFP460) langkah demi langkah") dan subbab berikutnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan MOSFET daya (IRF540 dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok kegagalan model MOSFET daya (IRF540 pada subbab ini</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: induktor dan kapasitor menyaring riak keluaran konverter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Penerapan MOSFET daya (IRF540, IRFP460) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MOSFET daya (IRF540 dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; kerangka kerja terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: MOSFET daya (IRF540, IRFP460). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Pertanyaan terbuka terkait MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MOSFET daya (IRF540 dalam pendalaman: MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; dimensi hitung terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460); Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460); Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian MOSFET daya (IRF540 dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok hubungan dasar MOSFET daya (IRF540 pada subbab ini</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; kerangka kerja terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian MOSFET daya (IRF540, IRFP460) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung MOSFET daya (IRF540 pada subbab ini</li>
    <li>Kerangka: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok kegagalan model MOSFET daya (IRF540 pada subbab ini</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MOSFET daya (IRF540 dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; dimensi hitung terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model MOSFET daya (IRF540, IRFP460)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang MOSFET daya (IRF540, IRFP460)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MOSFET daya (IRF540 dalam batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460)</li>
    <li>Pokok IRFP460) pada subbab ini</li>
    <li>Kerangka: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang MOSFET daya (IRF540, IRFP460) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MOSFET daya (IRF540, IRFP460)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "MOSFET dan IGBT Daya: Switching dan R_DS(on)" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Daya). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: induktor dan kapasitor menyaring riak keluaran konverter; kerangka kerja terkait: konverter buck: Vo = D x Vin lewat duty cycle</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: PWM mengatur lebar pulsa pada frekuensi tetap; dimensi hitung terkait: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: penyearah sinkron MOSFET mengurangi rugi konduksi dioda; dimensi hitung terkait: IGBT: karakteristik keluaran BJT, kendali gerbang MOSFET</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: rugi pensaklaran naik dengan frekuensi; rugi konduksi dengan arus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: konverter buck: Vo = D x Vin lewat duty cycle; kerangka kerja terkait: penyearah sinkron MOSFET mengurangi rugi konduksi dioda</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on)</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: driver gerbang menaikkan sinyal PWM 5 V menjadi ±15 V; dimensi hitung terkait: PWM mengatur lebar pulsa pada frekuensi tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: MOSFET dan IGBT Daya: Switching dan R_DS(on). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
