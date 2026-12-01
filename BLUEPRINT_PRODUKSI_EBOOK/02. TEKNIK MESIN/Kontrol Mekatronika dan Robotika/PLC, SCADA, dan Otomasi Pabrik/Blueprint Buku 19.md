<h1>Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — serta karakteristiknya: rentang, hidup nol, deteksi kabel putus secara fungsional; resolusi ADC/DAC (12/16-bit) secara fungsional; penskalaan PV ↔ engineering units dan fault handling di level PLC (indikator wire-break). Rantai pengukuran, pengkondisian sinyal, dan teori sampling (Nyquist) dibahas di Buku 44 (Kontrol Mekatronika dan Robotika). Fungsi PID di PLC — bentuk P–PI–PID, parameter gain/reset/derivative secara prosedural, pemantauan dan bumpless transfer ringkas — hanya pada tingkat pemrosesan di PLC; teori kendali, penalaan PID mendalam, dan struktur kaskade ada di rumpun Teori Sistem Kendali. TIDAK membahas rantai pengukuran dan akuisisi data (milik Buku 44 (Kontrol Mekatronika dan Robotika)), tidak membahas teori kendali proses penuh (milik rumpun Teori Sistem Kendali), tidak membahas DCS detail (milik Buku 21 (Kontrol Mekatronika dan Robotika)), dan tidak membahas analisis harmonik dan sinyal (milik bidang 01 MATEMATIKA)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah; Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab sebelumnya ("Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — langkah demi langkah pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah; Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok hubungan dasar teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teori kendali dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teori kendali pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok kegagalan model teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level; Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level; Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level; Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok kegagalan model penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini; Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata; Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Resolusi ADC/DAC (12/16-bit) secara fungsional</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional; Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah; Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan resolusi ADC/DAC (12/16-bit) secara fungsional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional; Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional; Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab berikutnya ("Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok hubungan dasar teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teori kendali pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok kegagalan model teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional; Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional; Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional; Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini; Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah; Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata; Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level; Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah; Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level; Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok hubungan dasar penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab berikutnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") dan subbab berikutnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada kasus nyata pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok kegagalan model penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata; Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level; Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah; Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level; Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok hubungan dasar penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab berikutnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penskalaan PV ↔ engineering units dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai penskalaan PV ↔ engineering units dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata; Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah; Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teori kendali pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level; Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level; Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
