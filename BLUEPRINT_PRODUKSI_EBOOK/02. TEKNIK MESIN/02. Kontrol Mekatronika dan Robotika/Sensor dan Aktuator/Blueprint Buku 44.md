<h1>Sinyal dari Lapangan: Pengkondisian Sinyal, 4–20 mA, dan Akuisisi Data</h1>

<h2>Daftar Bab Buku 44</h2>

<p><strong>Batas Cakupan:</strong> rantai pengukuran sensor ke digital, standar loop arus 4–20 mA (IEC 60381-1), diagnostik NAMUR NE 43, penguat instrumentasi dan CMRR, jembatan Wheatstone dan strain gauge, termokopel dan CJC, filter anti-aliasing dan teorema Nyquist, arsitektur ADC SAR serta sigma-delta, multiplekser dan simultaneous sampling, proteksi lonjakan dan EMI, isolasi galvanik dan ground loop, anggaran kesalahan RSS/drift, akuisisi data berbasis PLC/DAQ/MCU, pengantar HART, serta dua kajian kasus terpadu. Protokol jaringan industri penuh dan pengendalian PID lanjut dibahas di buku terpisah.</p>

<p><strong>Rujukan Utama:</strong> [S1] IEC 60381-1:1982 &amp; ANSI/ISA-50.00.01 (Klausul 4); [S2] NAMUR NE 43; [S3] Kester, W., Bryant, J., &amp; Buxton, J. (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>; [S4] Gyorki, J. R. (2004), <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed., IOtech).</p>

<details>
<summary><h2>Bab 1: Rantai pengukuran dari sensor ke data digital</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rantai pengukuran dari sensor ke data digital secara sistematis melalui: Anatomi rantai pengkondisian sinyal lapangan, Spesifikasi rentang, resolusi, dan akurasi sistem, Sinyal tegangan lemah vs arus proses, Sumber impedansi dan pembebanan sinyal, Pengukuran ujung-tunggal dan diferensial. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Anatomi rantai pengkondisian sinyal lapangan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau anatomi rantai pengkondisian sinyal lapangan dalam konteks rantai pengukuran dari sensor ke data digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh blok fisik dari transduser lapangan hingga register digital pengendali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada anatomi rantai pengkondisian sinyal lapangan.</li><li>Langkah kerja verifikasi: identifikasi jenis besaran fisis dan sinyal keluaran sensor (mV, Ω, pC, mA).</li><li>Pencegahan kekeliruan praktis terkait: menghubungkan keluaran milivolt sensor langsung ke pin ADC tanpa penguatan dan filter anti-aliasing.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai pengukuran industri tersusun berurutan atas transduser, pengkondisi sinyal (penguat, filter, isolasi), pengubah analog-ke-digital (ADC), dan unit pengolah data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis besaran fisis dan sinyal keluaran sensor (mV, Ω, pC, mA); 2. Tentukan tahap penguatan, penyaringan, dan isolasi; 3. Hitung rentang masukan penuh ADC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor tekanan 0–10 bar menghasilkan 4–20 mA melewati resistor shunt $250\,\Omega$ menghasilkan 1–5 V untuk ADC 12-bit. Latihan: bila shunt diganti $500\,\Omega$, berapa rentang tegangan masukannya? Kunci singkat: 2–10 V ($4\,\text{mA}\times 500\,\Omega=2\,\text{V}$, $20\,\text{mA}\times 500\,\Omega=10\,\text{V}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur perangkat keras dasar; protokol jaringan industri penuh dibahas pada buku terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Spesifikasi rentang, resolusi, dan akurasi sistem</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran milivolt sensor langsung ke pin ADC tanpa penguatan dan filter anti-aliasing.</p>

  </details>

  <details>
  <summary><h3>B. Spesifikasi rentang, resolusi, dan akurasi sistem</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau spesifikasi rentang, resolusi, dan akurasi sistem dalam konteks rantai pengukuran dari sensor ke data digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan resolusi bit ADC dari akurasi nyata seluruh rantai pengukuran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada spesifikasi rentang, resolusi, dan akurasi sistem.</li><li>Langkah kerja verifikasi: hitung $1\,\text{LSB}$.</li><li>Pencegahan kekeliruan praktis terkait: menyamakan resolusi 16-bit dengan akurasi pengukuran 16-bit tanpa memperhitungkan derau sensor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi ADC $N$-bit untuk rentang tegangan $V_{\text{FS}}$ ialah $1\,\text{LSB}=V_{\text{FS}}/2^N$, sedangkan akurasi total menggabungkan kesalahan sensor, penguat, dan ADC melalui akar jumlah kuadrat (RSS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $1\,\text{LSB}$; 2. Kumpulkan seluruh komponen kesalahan (gain, offset, non-linearitas, drift suhu); 3. Gabungkan sebagai $e_{\text{tot}}=\sqrt{\sum e_i^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 12-bit dengan $V_{\text{FS}}=5\,\text{V}$ memberi $1\,\text{LSB}=5/4096\approx 1{,}22\,\text{mV}$. Latihan: hitung $1\,\text{LSB}$ untuk ADC 16-bit dengan $V_{\text{FS}}=10\,\text{V}$; kunci singkat: $10/65536\approx 0{,}153\,\text{mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Anggaran kesalahan statis; respon transien dinamik dibahas pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Anatomi rantai pengkondisian sinyal lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Sinyal tegangan lemah vs arus proses</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan resolusi 16-bit dengan akurasi pengukuran 16-bit tanpa memperhitungkan derau sensor.</p>

  </details>

  <details>
  <summary><h3>C. Sinyal tegangan lemah vs arus proses</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau sinyal tegangan lemah vs arus proses dalam konteks rantai pengukuran dari sensor ke data digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan transmisi tegangan (0–10 V) cukup dan kapan arus (4–20 mA) wajib dipilih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada sinyal tegangan lemah vs arus proses.</li><li>Langkah kerja verifikasi: hitung jarak kabel dan arus beban.</li><li>Pencegahan kekeliruan praktis terkait: mengirim keluaran 0–10 V melewati kabel panjang di dekat kabel daya motor AC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal tegangan sensitif terhadap jatuh tegangan kabel ($I R_{\text{kabel}}$) dan derau medan magnet, sedangkan loop arus menjaga nilai arus identik di seluruh jalur seri sesuai IEC 60381-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak kabel dan arus beban; 2. Bandingkan jatuh tegangan kabel terhadap kesalahan izin; 3. Pilih arus 4–20 mA untuk jarak jauh (>10 m) atau lingkungan bising.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel 200 m dengan resistansi total $10\,\Omega$ dan arus $20\,\text{mA}$ menjatuhkan tegangan $0{,}2\,\text{V}$ tanpa mengubah nilai arus $20\,\text{mA}$. Latihan: pada sinyal 0–10 V, berapa persen error jika jatuh tegangan $0{,}2\,\text{V}$? Kunci singkat: $2\%$ skala penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangan pemilihan media sinyal analog; transmisi digital serial tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Spesifikasi rentang, resolusi, dan akurasi sistem</em>, subbab ini menjadi fondasi langsung untuk <em>Sumber impedansi dan pembebanan sinyal</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim keluaran 0–10 V melewati kabel panjang di dekat kabel daya motor AC.</p>

  </details>

  <details>
  <summary><h3>D. Sumber impedansi dan pembebanan sinyal</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau sumber impedansi dan pembebanan sinyal dalam konteks rantai pengukuran dari sensor ke data digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kesalahan pembebanan akibat ketidakcocokan impedansi keluaran sensor dan masukan penguat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada sumber impedansi dan pembebanan sinyal.</li><li>Langkah kerja verifikasi: catat impedansi keluaran sensor $Z_s$.</li><li>Pencegahan kekeliruan praktis terkait: mengabaikan impedansi masukan rendah kartu DAQ murah saat membaca jembatan Wheatstone.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pembagi tegangan memenuhi $V_{\text{in}}=V_s\cdot Z_{\text{in}}/(Z_s+Z_{\text{in}})$; untuk kesalahan di bawah $0{,}1\%$, dibutuhkan $Z_{\text{in}}\ge 1000\,Z_s$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat impedansi keluaran sensor $Z_s$; 2. Periksa impedansi masukan penguat $Z_{\text{in}}$; 3. Tambahkan penyangga (voltage follower) jika rasio $Z_{\text{in}}/Z_s$ terlalu kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor dengan $Z_s=10\,\text{k}\Omega$ terhubung ke masukan $Z_{\text{in}}=1\,\text{M}\Omega$ memberi faktor $1000/1010\approx 0{,}9901$ (error $-0{,}99\%$). Latihan: berapa $Z_{\text{in}}$ minimal agar error $\le 0{,}1\%$? Kunci singkat: $Z_{\text{in}}\ge 9{,}99\,\text{M}\Omega$ ($\approx 10\,\text{M}\Omega$).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pembebanan DC/frekuensi rendah; pencocokan impedansi RF di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sinyal tegangan lemah vs arus proses</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran ujung-tunggal dan diferensial</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 1 (Signals, Sensors, and Signal Conditioning). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan impedansi masukan rendah kartu DAQ murah saat membaca jembatan Wheatstone.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran ujung-tunggal dan diferensial</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengukuran ujung-tunggal dan diferensial dalam konteks rantai pengukuran dari sensor ke data digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih konfigurasi masukan single-ended atau differential berdasarkan tingkat derau bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengukuran ujung-tunggal dan diferensial.</li><li>Langkah kerja verifikasi: periksa apakah sumber sinyal mengambang atau terbumi.</li><li>Pencegahan kekeliruan praktis terkait: menggunakan saluran single-ended untuk sensor termokopel yang terpasang pada mesin bergetar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran single-ended merujuk satu referensi ground bersama, sedangkan diferensial mengukur selisih $V_+-V_-$ dan menolak tegangan mode bersama (common-mode).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah sumber sinyal mengambang atau terbumi; 2. Ukur beda potensial ground antar ujung; 3. Gunakan diferensial bila beda ground melebihi beberapa milivolt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penguat diferensial dengan CMRR $100\,\text{dB}$ (rasio $10^5$) meredam derau mode bersama $1\,\text{V}$ menjadi setara $10\,\mu\text{V}$ di keluaran terrujuk masukan. Latihan: berapa tegangan derau lolos jika CMRR $80\,\text{dB}$ ($10^4$)? Kunci singkat: $1\,\text{V}/10^4=100\,\mu\text{V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi dasar masukan analog; rangkaian isolasi galvanik penuh di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sumber impedansi dan pembebanan sinyal</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip live-zero 4–20 mA</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 1 (Signals, Sensors, and Signal Conditioning). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan saluran single-ended untuk sensor termokopel yang terpasang pada mesin bergetar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Loop arus 4–20 mA dan standar IEC 60381-1</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Loop arus 4–20 mA dan standar IEC 60381-1 secara sistematis melalui: Prinsip live-zero 4–20 mA, Persamaan penskalaan linear ke satuan teknik, Konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat, Anggaran tegangan dan resistansi beban maksimum, Pemilihan resistor shunt dan disipasi daya. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Prinsip live-zero 4–20 mA</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau prinsip live-zero 4–20 ma dalam konteks loop arus 4–20 ma dan standar iec 60381-1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi ambang nol hidup 4 mA dalam membedakan nilai proses nol dari kabel putus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada prinsip live-zero 4–20 ma.</li><li>Langkah kerja verifikasi: petakan $4\,\text{mA}\to x_{\min}$ dan $20\,\text{mA}\to x_{\max}$.</li><li>Pencegahan kekeliruan praktis terkait: memakai standar 0–20 mA pada sensor keselamatan sehingga kabel putus terbaca sebagai tekanan nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai IEC 60381-1:1982 dan ANSI/ISA-50.00.01, rentang $4\text{–}20\,\text{mA}$ mewakili $0\text{–}100\%$ skala proses sehingga arus $0\,\text{mA}$ langsung menandakan gangguan loop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan $4\,\text{mA}\to x_{\min}$ dan $20\,\text{mA}\to x_{\max}$; 2. Tetapkan alarm kabel putus di bawah batas ambang (mis. $<3{,}6\,\text{mA}$); 3. Verifikasi daya minimum transmitter saat bekerja di $4\,\text{mA}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada transmitter $4\,\text{mA}$ dan suplai $24\,\text{V}$, daya maksimum yang tersedia untuk elektronik internal ialah kurang dari $96\,\text{mW}$ (sebelum jatuh beban). Latihan: jika skala suhu $0\text{–}200\,^\circ\text{C}$, berapa suhu pada arus $12\,\text{mA}$? Kunci singkat: $100\,^\circ\text{C}$ ($50\%$ rentang).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar IEC 60381-1; deteksi kesalahan detail NAMUR NE 43 di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran ujung-tunggal dan diferensial</em>, subbab ini menjadi fondasi langsung untuk <em>Persamaan penskalaan linear ke satuan teknik</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai standar 0–20 mA pada sensor keselamatan sehingga kabel putus terbaca sebagai tekanan nol.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan penskalaan linear ke satuan teknik</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau persamaan penskalaan linear ke satuan teknik dalam konteks loop arus 4–20 ma dan standar iec 60381-1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konversi presisi antara arus loop, tegangan shunt, dan satuan teknik (engineering units).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada persamaan penskalaan linear ke satuan teknik.</li><li>Langkah kerja verifikasi: hitung fraksi normalisasi $u=(I-4)/16$.</li><li>Pencegahan kekeliruan praktis terkait: membagi dengan $20$ alih-alih $16$ saat menormalisasi arus $4\text{–}20\,\text{mA}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan penskalaan linear ialah $y = y_{\min} + \frac{I - 4}{16}(y_{\max} - y_{\min})$ dengan $I$ dalam miliampere dan rentang $I\in[4,20]\,\text{mA}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung fraksi normalisasi $u=(I-4)/16$; 2. Kalikan $u$ dengan span $(y_{\max}-y_{\min})$; 3. Tambahkan nilai nol $y_{\min}$ dan periksa titik uji $0\%, 25\%, 50\%, 75\%, 100\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki level $0\text{–}5\,\text{m}$ menghasilkan $I=13{,}6\,\text{mA}$, jadi $u=(13{,}6-4)/16=0{,}60$ dan level $=3{,}0\,\text{m}$. Latihan: hitung arus keluaran untuk tekanan $7{,}5\,\text{bar}$ pada sensor $0\text{–}10\,\text{bar}$; kunci singkat: $4+0{,}75\times 16=16\,\text{mA}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penskalaan linear; sensor non-linear seperti orifice beda tekan membutuhkan ekstraksi akar kuadrat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip live-zero 4–20 mA</em>, subbab ini menjadi fondasi langsung untuk <em>Konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $20$ alih-alih $16$ saat menormalisasi arus $4\text{–}20\,\text{mA}$.</p>

  </details>

  <details>
  <summary><h3>C. Konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat dalam konteks loop arus 4–20 ma dan standar iec 60381-1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arsitektur daya dan sinyal pada transmitter 2-wire, 3-wire, dan 4-wire.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat.</li><li>Langkah kerja verifikasi: cek datasheet transmitter apakah pasif (sink) atau aktif (source).</li><li>Pencegahan kekeliruan praktis terkait: menganggap transmitter 4-kawat otomatis memiliki isolasi galvanik antara daya dan sinyal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmitter 2-kawat (pasif) mengambil daya dari loop yang sama dengan sinyal; 3-kawat berbagi konduktor common $0\,\text{V}$; 4-kawat (aktif) memisahkan pasangan kabel catu daya dan sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek datasheet transmitter apakah pasif (sink) atau aktif (source); 2. Cocokkan dengan tipe kartu AI PLC agar hanya ada satu sumber tegangan di loop; 3. Hindari menghubungkan dua catu seri tanpa tujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghubungkan transmitter 4-kawat aktif ke kartu AI PLC yang juga aktif dapat memicu arus berlebih dan merusak kanal masukan. Latihan: berapa total konduktor minimum untuk transmitter 2-kawat jarak jauh? Kunci singkat: 2 konduktor (satu pasang terpilin berpelindung).</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi pengkabelan dasar IEC 60381-1; tata cara pemasangan proteksi ledakan (Ex) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Persamaan penskalaan linear ke satuan teknik</em>, subbab ini menjadi fondasi langsung untuk <em>Anggaran tegangan dan resistansi beban maksimum</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap transmitter 4-kawat otomatis memiliki isolasi galvanik antara daya dan sinyal.</p>

  </details>

  <details>
  <summary><h3>D. Anggaran tegangan dan resistansi beban maksimum</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau anggaran tegangan dan resistansi beban maksimum dalam konteks loop arus 4–20 ma dan standar iec 60381-1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi beban seri maksimum agar loop tidak jenuh di bawah 20 mA.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada anggaran tegangan dan resistansi beban maksimum.</li><li>Langkah kerja verifikasi: jumlahkan $R_{\text{tot}} = R_{\text{kabel}} + R_{\text{AI}} + R_{\text{barrier}}$.</li><li>Pencegahan kekeliruan praktis terkait: menghitung beban memakai arus $4\,\text{mA}$ alih-alih kondisi terburuk $20\,\text{mA}$ (atau $21{,}6\,\text{mA}$ untuk NE 43).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi beban maksimum memenuhi $R_{\text{load,max}} = (V_{\text{sup}} - V_{\text{tx,min}}) / 0{,}020\,\text{A}$, mencakup resistansi kabel pergi-pulang, shunt kartu AI, dan penghalang isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan $R_{\text{tot}} = R_{\text{kabel}} + R_{\text{AI}} + R_{\text{barrier}}$; 2. Pastikan $V_{\text{tx}} = V_{\text{sup}} - 0{,}020\,R_{\text{tot}} \ge V_{\text{tx,min}}$; 3. Sisakan margin minimal $2\,\text{V}$ atau $100\,\Omega$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $V_{\text{sup}}=24\,\text{V}$ dan $V_{\text{tx,min}}=12\,\text{V}$, maka $R_{\text{load,max}}=(24-12)/0{,}020=600\,\Omega$. Latihan: jika kartu AI $250\,\Omega$ dan penghalang IS $300\,\Omega$, berapa sisa resistansi kabel maksimum? Kunci singkat: $600-550=50\,\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan beban DC seri pada suhu kerja normal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan resistor shunt dan disipasi daya</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung beban memakai arus $4\,\text{mA}$ alih-alih kondisi terburuk $20\,\text{mA}$ (atau $21{,}6\,\text{mA}$ untuk NE 43).</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan resistor shunt dan disipasi daya</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pemilihan resistor shunt dan disipasi daya dalam konteks loop arus 4–20 ma dan standar iec 60381-1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai resistansi, toleransi, dan rating daya resistor pengubah arus ke tegangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pemilihan resistor shunt dan disipasi daya.</li><li>Langkah kerja verifikasi: pilih $R=V_{\text{max}}/0{,}020\,\text{A}$ (mis. $250\,\Omega$ untuk $5\,\text{V}$).</li><li>Pencegahan kekeliruan praktis terkait: memakai resistor karbon toleransi $5\%$ sehingga menimbulkan error awal hingga $5\%$ sebelum kalibrasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan pada shunt memenuhi $V=I R$ dan daya disipasi $P=I^2 R$; untuk akurasi tinggi digunakan resistor film logam presisi $0{,}1\%$ dengan koefisien suhu rendah ($\le 25\,\text{ppm/K}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih $R=V_{\text{max}}/0{,}020\,\text{A}$ (mis. $250\,\Omega$ untuk $5\,\text{V}$); 2. Hitung $P$ pada kondisi arus gangguan $25\,\text{mA}$; 3. Pilih rating daya minimal $2\times P$ agar pemanasan sendiri minimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: shunt $250\,\Omega$ pada $20\,\text{mA}$ menghasilkan $5\,\text{V}$ dan disipasi $P=0{,}02^2\times 250=0{,}10\,\text{W}$. Latihan: hitung tegangan dan daya pada shunt $500\,\Omega$ saat arus gangguan $22\,\text{mA}$; kunci singkat: $V=11\,\text{V}$, $P=0{,}022^2\times 500=0{,}242\,\text{W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi I-ke-V presisi; proteksi lonjakan tegangan dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Anggaran tegangan dan resistansi beban maksimum</em>, subbab ini menjadi fondasi langsung untuk <em>Pita sinyal normal, underrange, dan overrange</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor karbon toleransi $5\%$ sehingga menimbulkan error awal hingga $5\%$ sebelum kalibrasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Diagnostik NAMUR NE 43 dan keandalan loop</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Diagnostik NAMUR NE 43 dan keandalan loop secara sistematis melalui: Pita sinyal normal, underrange, dan overrange, Membedakan kabel putus, hubung singkat, dan sensor rusak, Pengaruh saturasi tegangan terhadap pembacaan 20 mA, Penanganan kondisi gagal aman (fail-safe high/low), Verifikasi kalibrasi lima titik di lapangan. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Pita sinyal normal, underrange, dan overrange</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pita sinyal normal, underrange, dan overrange dalam konteks diagnostik namur ne 43 dan keandalan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh pita arus standar NAMUR NE 43 beserta status operasionalnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pita sinyal normal, underrange, dan overrange.</li><li>Langkah kerja verifikasi: konfigurasikan kartu AI agar tidak memotong nilai di bawah $4\,\text{mA}$.</li><li>Pencegahan kekeliruan praktis terkait: mengaktifkan fitur clamping $4\text{–}20\,\text{mA}$ pada kartu AI sehingga sinyal gagal $3{,}5\,\text{mA}$ hilang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut NAMUR NE 43, pita pengukuran normal adalah $4{,}0\text{–}20{,}0\,\text{mA}$, pita toleransi bawah/atas $3{,}8\text{–}20{,}5\,\text{mA}$, dan pita sinyal gangguan eksplisit adalah $\le 3{,}6\,\text{mA}$ atau $\ge 21{,}0\,\text{mA}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfigurasikan kartu AI agar tidak memotong nilai di bawah $4\,\text{mA}$; 2. Definisikan batas alarm warning pada $3{,}85$ dan $20{,}4\,\text{mA}$; 3. Definisikan status fault pada $\le 3{,}6$ dan $\ge 21{,}0\,\text{mA}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor level yang mengalami kondensasi di elektronik internal menurunkan arus ke $3{,}5\,\text{mA}$ sehingga SCADA memicu alarm kegagalan sensor bukan level $0\%$. Latihan: masuk kategori mana pembacaan $20{,}3\,\text{mA}$? Kunci singkat: overrange valid (di antara $20{,}0$ dan $20{,}5\,\text{mA}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar diagnostik analog NAMUR NE 43; diagnostik digital HART di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan resistor shunt dan disipasi daya</em>, subbab ini menjadi fondasi langsung untuk <em>Membedakan kabel putus, hubung singkat, dan sensor rusak</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan fitur clamping $4\text{–}20\,\text{mA}$ pada kartu AI sehingga sinyal gagal $3{,}5\,\text{mA}$ hilang.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan kabel putus, hubung singkat, dan sensor rusak</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau membedakan kabel putus, hubung singkat, dan sensor rusak dalam konteks diagnostik namur ne 43 dan keandalan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel keputusan cepat untuk mendiagnosis gangguan fisik pada loop arus lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada membedakan kabel putus, hubung singkat, dan sensor rusak.</li><li>Langkah kerja verifikasi: ukur arus seri dengan multimeter atau clamp meter.</li><li>Pencegahan kekeliruan praktis terkait: melepas kabel loop saat sistem aktif tanpa mem-bypass interlock keselamatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus $0\,\text{mA}$ mengindikasikan rangkaian terbuka atau catu daya mati; arus $>22\,\text{mA}$ (batas suplai) mengindikasikan hubung singkat; arus tepat $3{,}6$ atau $21{,}0\,\text{mA}$ menandakan kegagalan internal terdeteksi transmitter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur arus seri dengan multimeter atau clamp meter; 2. Ukur tegangan di terminal transmitter; 3. Cocokkan kombinasi $(I,V)$ ke tabel diagnostik gangguan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $I=0\,\text{mA}$ dan tegangan di terminal transmitter $24\,\text{V}$, kerusakan berada di dalam transmitter; bila $V=0\,\text{V}$, kabel putus atau PSU trip. Latihan: bila $I=23{,}5\,\text{mA}$ pada shunt $250\,\Omega$, berapa tegangan shunt? Kunci singkat: $5{,}875\,\text{V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur troubleshooting DC lapangan dengan multimeter standar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pita sinyal normal, underrange, dan overrange</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh saturasi tegangan terhadap pembacaan 20 mA</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas kabel loop saat sistem aktif tanpa mem-bypass interlock keselamatan.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh saturasi tegangan terhadap pembacaan 20 mA</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengaruh saturasi tegangan terhadap pembacaan 20 ma dalam konteks diagnostik namur ne 43 dan keandalan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan loop arus gagal mencapai $20\,\text{mA}$ akibat resistansi beban berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengaruh saturasi tegangan terhadap pembacaan 20 ma.</li><li>Langkah kerja verifikasi: suntikkan arus simulasi $20\,\text{mA}$ (atau $21{,}6\,\text{mA}$ NE 43).</li><li>Pencegahan kekeliruan praktis terkait: menyalahkan sensor sebagai rusak padahal nilai pembacaan mentok di $18\,\text{mA}$ akibat beban seri berlebih.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika resistansi total melebihi $R_{\text{load,max}}$, arus maksimum tertahan pada $I_{\text{sat}}=(V_{\text{sup}}-V_{\text{tx,min}})/R_{\text{tot}} < 20\,\text{mA}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Suntikkan arus simulasi $20\,\text{mA}$ (atau $21{,}6\,\text{mA}$ NE 43); 2. Baca nilai di PLC/SCADA; 3. Jika tertahan di $17\text{–}19\,\text{mA}$, periksa sambungan korosi atau naikkan tegangan suplai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $V_{\text{sup}}=24\,\text{V}$, $V_{\text{tx,min}}=12\,\text{V}$, dan $R_{\text{tot}}=750\,\Omega$, arus tertahan pada $12/750=16{,}0\,\text{mA}$ ($75\%$ skala). Latihan: berapa tegangan suplai minimal agar $R_{\text{tot}}=750\,\Omega$ mampu mencapai $21\,\text{mA}$? Kunci singkat: $12+0{,}021\times 750=27{,}75\,\text{V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi batas suplai untuk loop tunggal dan multi-drop shunt.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membedakan kabel putus, hubung singkat, dan sensor rusak</em>, subbab ini menjadi fondasi langsung untuk <em>Penanganan kondisi gagal aman (fail-safe high/low)</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan sensor sebagai rusak padahal nilai pembacaan mentok di $18\,\text{mA}$ akibat beban seri berlebih.</p>

  </details>

  <details>
  <summary><h3>D. Penanganan kondisi gagal aman (fail-safe high/low)</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau penanganan kondisi gagal aman (fail-safe high/low) dalam konteks diagnostik namur ne 43 dan keandalan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pilihan mode upscale ($\ge 21\,\text{mA}$) atau downscale ($\le 3{,}6\,\text{mA}$) sesuai risiko proses.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada penanganan kondisi gagal aman (fail-safe high/low).</li><li>Langkah kerja verifikasi: analisis dampak bahaya bila pembacaan jatuh ke $0\%$ vs melonjak ke $100\%$.</li><li>Pencegahan kekeliruan praktis terkait: membiarkan setelan pabrik fail-safe tanpa meninjau dampaknya pada interlock proses.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode fail-safe mengarahkan aktuator ke kondisi aman saat sensor gagal: misalnya katup pendingin memilih downscale agar terbuka penuh, sedangkan alarm tekanan berlebih memilih upscale.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Analisis dampak bahaya bila pembacaan jatuh ke $0\%$ vs melonjak ke $100\%$; 2. Tetapkan konfigurasi jumper/software transmitter; 3. Uji respons interlock pada kedua kondisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transmitter suhu reaktor eksotermik disetel upscale ($21{,}5\,\text{mA}$) agar sistem otomatis mematikan pemanas saat sensor putus. Latihan: mengapa sensor level tangki pengisi bahan bakar biasanya tidak disetel downscale tanpa logika NE 43? Kunci singkat: downscale palsu dapat memerintahkan pompa terus mengisi hingga meluap.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi logika diagnostik analog ke keselamatan proses dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh saturasi tegangan terhadap pembacaan 20 mA</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi kalibrasi lima titik di lapangan</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan setelan pabrik fail-safe tanpa meninjau dampaknya pada interlock proses.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi kalibrasi lima titik di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau verifikasi kalibrasi lima titik di lapangan dalam konteks diagnostik namur ne 43 dan keandalan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan uji linearitas dan histeresis loop 4–20 mA pada lima titik baku.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada verifikasi kalibrasi lima titik di lapangan.</li><li>Langkah kerja verifikasi: hubungkan kalibrator loop presisi.</li><li>Pencegahan kekeliruan praktis terkait: hanya menguji titik $4\,\text{mA}$ dan $20\,\text{mA}$ sehingga non-linearitas titik tengah ($12\,\text{mA}$) terlewat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi lima titik menguji arus dan keluaran pada $0\%, 25\%, 50\%, 75\%, 100\%$ baik arah naik maupun turun untuk memverifikasi kesalahan zero, span, dan histeresis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan kalibrator loop presisi; 2. Rekam pembacaan pada $4, 8, 12, 16, 20\,\text{mA}$ arah naik lalu turun; 3. Bandingkan selisih maksimum terhadap batas toleransi (mis. $\pm 0{,}2\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pembacaan $4\,\text{mA}$ menunjukkan $0{,}2\%$ dan $20\,\text{mA}$ menunjukkan $100{,}2\%$, terjadi kesalahan zero sebesar $+0{,}2\%$ (offset murni). Latihan: jika $4\,\text{mA}$ tepat $0{,}0\%$ dan $20\,\text{mA}$ terbaca $98{,}0\%$, jenis error apa itu? Kunci singkat: kesalahan span sebesar $-2{,}0\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur verifikasi statis lima titik sesuai praktik metrologi lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penanganan kondisi gagal aman (fail-safe high/low)</em>, subbab ini menjadi fondasi langsung untuk <em>Penguat operasional ideal dan penguatan lingkar tertutup</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji titik $4\,\text{mA}$ dan $20\,\text{mA}$ sehingga non-linearitas titik tengah ($12\,\text{mA}$) terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penguatan sinyal dan penguat instrumentasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penguatan sinyal dan penguat instrumentasi secara sistematis melalui: Penguat operasional ideal dan penguatan lingkar tertutup, Arsitektur penguat instrumentasi tiga op-amp, CMRR dan perhitungan derau mode bersama, Pengaruh offset, arus bias, dan jalur balik arus DC, Penguat berpenguatan terprogram (PGA) dan auto-ranging. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Penguat operasional ideal dan penguatan lingkar tertutup</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau penguat operasional ideal dan penguatan lingkar tertutup dalam konteks penguatan sinyal dan penguat instrumentasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan op-amp ideal untuk merancang tahap penguatan pembalik dan tak pembalik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada penguat operasional ideal dan penguatan lingkar tertutup.</li><li>Langkah kerja verifikasi: pilih topologi sesuai kebutuhan polaritas dan impedansi masukan.</li><li>Pencegahan kekeliruan praktis terkait: mengabaikan batas gain-bandwidth product saat memperkuat sinyal milivolt pada frekuensi beberapa kilohertz.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk penguat tak pembalik berlaku $A_v = 1 + R_f/R_1$, sedangkan pembalik berlaku $A_v = -R_f/R_1$ dengan asumsi tegangan masukan diferensial nol ($V_+\approx V_-$) dan arus masukan nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih topologi sesuai kebutuhan polaritas dan impedansi masukan; 2. Hitung rasio $R_f/R_1$; 3. Periksa batas bandwidth $BW = \text{GBW}/|A_v|$ dan laju perubahan tegangan (slew rate).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penguat tak pembalik dengan $R_1=1\,\text{k}\Omega$ dan $R_f=9\,\text{k}\Omega$ memberi $A_v=10$. Latihan: dengan op-amp ber-GBW $1\,\text{MHz}$ dan penguatan $100$, berapa bandwidth maksimum? Kunci singkat: $1\,\text{MHz}/100=10\,\text{kHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan analog dasar; efek saturasi dan swing keluaran rail-to-rail di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi kalibrasi lima titik di lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur penguat instrumentasi tiga op-amp</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas gain-bandwidth product saat memperkuat sinyal milivolt pada frekuensi beberapa kilohertz.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur penguat instrumentasi tiga op-amp</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau arsitektur penguat instrumentasi tiga op-amp dalam konteks penguatan sinyal dan penguat instrumentasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan penguat instrumentasi (In-Amp) dalam membaca jembatan dan termokopel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada arsitektur penguat instrumentasi tiga op-amp.</li><li>Langkah kerja verifikasi: tentukan penguatan $G$ agar rentang sensor mengisi $\approx 80\%$ rentang ADC.</li><li>Pencegahan kekeliruan praktis terkait: membangun penguat diferensial satu op-amp dari resistor $1\%$ sehingga CMRR anjlok di bawah $40\,\text{dB}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>In-Amp tiga op-amp menyediakan impedansi masukan sangat tinggi ($>10^9\,\Omega$), penolakan mode bersama tinggi (CMRR $>80\text{–}120\,\text{dB}$), dan penguatan yang diatur lewat satu resistor tunggal $G=1+2R_1/R_G$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan penguatan $G$ agar rentang sensor mengisi $\approx 80\%$ rentang ADC; 2. Hitung $R_G = 2R_1/(G-1)$; 3. Periksa diagram intan (diamond plot) batas tegangan mode bersama masukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada In-Amp dengan $2R_1=50\,\text{k}\Omega$, untuk $G=101$ dibutuhkan $R_G=50\,\text{k}\Omega/100=500\,\Omega$. Latihan: hitung $G$ bila $R_G=2{,}5\,\text{k}\Omega$; kunci singkat: $1+50/2{,}5=21$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi terpadu In-Amp; desain op-amp diskrit tak dianjurkan karena ketidakcocokan resistor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penguat operasional ideal dan penguatan lingkar tertutup</em>, subbab ini menjadi fondasi langsung untuk <em>CMRR dan perhitungan derau mode bersama</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun penguat diferensial satu op-amp dari resistor $1\%$ sehingga CMRR anjlok di bawah $40\,\text{dB}$.</p>

  </details>

  <details>
  <summary><h3>C. CMRR dan perhitungan derau mode bersama</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau cmrr dan perhitungan derau mode bersama dalam konteks penguatan sinyal dan penguat instrumentasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung redaman tegangan derau AC $50/60\,\text{Hz}$ menggunakan spesifikasi CMRR dalam dB.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada cmrr dan perhitungan derau mode bersama.</li><li>Langkah kerja verifikasi: konversi $\text{CMRR}_{\text{dB}}$ ke rasio linear.</li><li>Pencegahan kekeliruan praktis terkait: hanya membaca nilai CMRR DC di lembar data padahal pada $50\text{–}1000\,\text{Hz}$ nilainya dapat turun drastis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CMRR didefinisikan sebagai $\text{CMRR}_{\text{dB}} = 20\log_{10}(A_d / A_{\text{cm}})$, sehingga tegangan kesalahan terrujuk masukan ialah $V_{\text{err,in}} = V_{\text{cm}} / 10^{\text{CMRR}/20}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi $\text{CMRR}_{\text{dB}}$ ke rasio linear; 2. Bagi $V_{\text{cm}}$ dengan rasio tersebut; 3. Bandingkan hasilnya dengan nilai $1\,\text{LSB}$ ADC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\text{CMRR}=100\,\text{dB}$ ($10^5$) dan $V_{\text{cm}}=2\,\text{V}_{\text{pp}}$ pada $50\,\text{Hz}$, kesalahan masukan hanya $20\,\mu\text{V}_{\text{pp}}$. Latihan: berapa CMRR minimal agar $V_{\text{cm}}=1\,\text{V}$ menghasilkan kesalahan $\le 10\,\mu\text{V}$? Kunci singkat: $20\log_{10}(10^5)=100\,\text{dB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi CMRR pada frekuensi kerja rendah; penurunan CMRR terhadap frekuensi tinggi dicatat singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur penguat instrumentasi tiga op-amp</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh offset, arus bias, dan jalur balik arus DC</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca nilai CMRR DC di lembar data padahal pada $50\text{–}1000\,\text{Hz}$ nilainya dapat turun drastis.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh offset, arus bias, dan jalur balik arus DC</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengaruh offset, arus bias, dan jalur balik arus dc dalam konteks penguatan sinyal dan penguat instrumentasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari saturasi keluaran In-Amp dengan menyediakan jalur balik arus bias input ke ground.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengaruh offset, arus bias, dan jalur balik arus dc.</li><li>Langkah kerja verifikasi: hitung tegangan error akibat $V_{\text{os}}+I_B R_s$.</li><li>Pencegahan kekeliruan praktis terkait: menghubungkan termokopel tak terbumi langsung ke In-Amp tanpa resistor balik arus bias.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor mengambang (seperti termokopel tak terbumi) tidak memiliki jalur DC ke referensi sehingga arus bias masukan $I_B$ mengisi kapasitansi liar dan mendorong keluaran ke rel catu daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tegangan error akibat $V_{\text{os}}+I_B R_s$; 2. Pasang resistor jalur balik $R_{\text{bias}}$ (mis. $10\text{–}100\,\text{k}\Omega$) dari masukan ke ground referensi; 3. Seimbangkan impedansi kedua kaki.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus bias $10\,\text{nA}$ melewati $R_{\text{bias}}=100\,\text{k}\Omega$ hanya menimbulkan offset $1\,\text{mV}$ sekaligus mencegah pengapungan keluaran. Latihan: berapa offset keluaran jika $G=100$ dan $V_{\text{os}}=50\,\mu\text{V}$? Kunci singkat: $5\,\text{mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Stabilitas DC masukan diferensial pada sensor mengambang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>CMRR dan perhitungan derau mode bersama</em>, subbab ini menjadi fondasi langsung untuk <em>Penguat berpenguatan terprogram (PGA) dan auto-ranging</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan termokopel tak terbumi langsung ke In-Amp tanpa resistor balik arus bias.</p>

  </details>

  <details>
  <summary><h3>E. Penguat berpenguatan terprogram (PGA) dan auto-ranging</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau penguat berpenguatan terprogram (pga) dan auto-ranging dalam konteks penguatan sinyal dan penguat instrumentasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan rentang dinamis pengukuran memakai pilihan penguatan digital pada PGA.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada penguat berpenguatan terprogram (pga) dan auto-ranging.</li><li>Langkah kerja verifikasi: tentukan penguatan awal terkecil untuk mencegah clipping.</li><li>Pencegahan kekeliruan praktis terkait: mengubah nilai $G$ di tengah siklus akuisisi tanpa membuang sampel transien settling.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PGA memungkinkan perubahan faktor penguatan $G\in\{1,2,4,8,16,32,64,128\}$ melalui kontrol digital sehingga sensor berdinamika lebar tetap memanfaatkan resolusi penuh ADC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan penguatan awal terkecil untuk mencegah clipping; 2. Periksa hasil konversi ADC; 3. Naikkan penguatan jika sinyal di bawah $1/4$ skala penuh dengan memberi waktu settling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal $20\,\text{mV}$ pada ADC $5\,\text{V}$ hanya memakai $0{,}4\%$ rentang; dengan PGA $G=128$, sinyal naik ke $2{,}56\,\text{V}$ ($51{,}2\%$ rentang). Latihan: berapa bit efektif tambahan dari penguatan $G=16$? Kunci singkat: $\log_2(16)=4\,\text{bit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan rentang dinamis; dampak noise penguat saat penguatan tinggi diperhitungkan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh offset, arus bias, dan jalur balik arus DC</em>, subbab ini menjadi fondasi langsung untuk <em>Konfigurasi seperempat, setengah, dan penuh</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai $G$ di tengah siklus akuisisi tanpa membuang sampel transien settling.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pengkondisian jembatan Wheatstone dan strain gauge</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengkondisian jembatan Wheatstone dan strain gauge secara sistematis melalui: Konfigurasi seperempat, setengah, dan penuh, Faktor gauge dan konversi ke regangan mekanik, Kompensasi kabel 3-kawat dan pengukuran Kelvin 4-kawat, Linearisasi RTD dengan persamaan Callendar-Van Dusen, Kalibrasi shunt pada sistem strain gauge. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Konfigurasi seperempat, setengah, dan penuh</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau konfigurasi seperempat, setengah, dan penuh dalam konteks pengkondisian jembatan wheatstone dan strain gauge.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan sensitivitas serta kompensasi suhu pada tiga topologi jembatan Wheatstone.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada konfigurasi seperempat, setengah, dan penuh.</li><li>Langkah kerja verifikasi: identifikasi jumlah elemen aktif yang mengalami regangan berlawanan.</li><li>Pencegahan kekeliruan praktis terkait: memakai quarter-bridge tanpa dummy gauge pada struktur bersuhu berubah-ubah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk perubahan resistansi relatif $\Delta R/R$, keluaran jembatan eksitasi $V_{\text{ex}}$ kira-kira $\frac{1}{4}V_{\text{ex}}\frac{\Delta R}{R}$ (quarter), $\frac{1}{2}V_{\text{ex}}\frac{\Delta R}{R}$ (half), dan $V_{\text{ex}}\frac{\Delta R}{R}$ (full bridge).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jumlah elemen aktif yang mengalami regangan berlawanan; 2. Hitung tegangan keluaran maksimum pada beban penuh; 3. Tentukan penguatan In-Amp yang dibutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: load cell full-bridge ber-sensitivitas $2\,\text{mV/V}$ dengan $V_{\text{ex}}=5\,\text{V}$ menghasilkan $10\,\text{mV}$ pada beban penuh. Latihan: berapa keluaran quarter-bridge dengan $V_{\text{ex}}=5\,\text{V}$ dan $\Delta R/R=0{,}002$? Kunci singkat: $0{,}25\times 5\times 0{,}002=2{,}5\,\text{mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian jembatan eksitasi DC; eksitasi pembawa AC tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penguat berpenguatan terprogram (PGA) dan auto-ranging</em>, subbab ini menjadi fondasi langsung untuk <em>Faktor gauge dan konversi ke regangan mekanik</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai quarter-bridge tanpa dummy gauge pada struktur bersuhu berubah-ubah.</p>

  </details>

  <details>
  <summary><h3>B. Faktor gauge dan konversi ke regangan mekanik</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau faktor gauge dan konversi ke regangan mekanik dalam konteks pengkondisian jembatan wheatstone dan strain gauge.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai regangan mikro ($\mu\varepsilon$) dari perubahan resistansi atau tegangan jembatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada faktor gauge dan konversi ke regangan mekanik.</li><li>Langkah kerja verifikasi: baca $GF$ dari kemasan strain gauge.</li><li>Pencegahan kekeliruan praktis terkait: lupa memperhitungkan faktor $2$ dari $GF$ saat menghitung $\Delta R/R$ dari $\varepsilon$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor gauge didefinisikan $GF = (\Delta R/R)/\varepsilon$, dengan nilai tipikal $GF\approx 2{,}0$ untuk foil logam (konstantan) sehingga regangan $\varepsilon = \Delta R/(R\cdot GF)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca $GF$ dari kemasan strain gauge; 2. Hitung rasio $V_{\text{out}}/V_{\text{ex}}$; 3. Selesaikan $\varepsilon$ (dinyatakan dalam $\mu\varepsilon = 10^{-6}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada quarter-bridge ($GF=2{,}0$) dan $V_{\text{ex}}=5\,\text{V}$, regangan $1000\,\mu\varepsilon$ memberi $\Delta R/R=2\times 10^{-3}$ dan $V_{\text{out}}\approx 2{,}5\,\text{mV}$. Latihan: berapa $\Delta R$ pada gauge $350\,\Omega$ saat regangan $500\,\mu\varepsilon$ ($GF=2{,}0$)? Kunci singkat: $350\times 2\times 5\times 10^{-4}=0{,}35\,\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan linier regangan kecil; koreksi non-linear quarter-bridge ditinjau singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konfigurasi seperempat, setengah, dan penuh</em>, subbab ini menjadi fondasi langsung untuk <em>Kompensasi kabel 3-kawat dan pengukuran Kelvin 4-kawat</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor $2$ dari $GF$ saat menghitung $\Delta R/R$ dari $\varepsilon$.</p>

  </details>

  <details>
  <summary><h3>C. Kompensasi kabel 3-kawat dan pengukuran Kelvin 4-kawat</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kompensasi kabel 3-kawat dan pengukuran kelvin 4-kawat dalam konteks pengkondisian jembatan wheatstone dan strain gauge.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan error resistansi kabel panjang pada RTD dan strain gauge dengan teknik Kelvin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kompensasi kabel 3-kawat dan pengukuran kelvin 4-kawat.</li><li>Langkah kerja verifikasi: pisahkan jalur arus eksitasi $I_{\text{ex}}$ dari jalur pembacaan tegangan berimpedansi tinggi.</li><li>Pencegahan kekeliruan praktis terkait: menjalankan eksitasi arus tinggi ($10\,\text{mA}$) pada Pt100 sehingga terjadi pemanasan sendiri (self-heating).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jembatan 3-kawat, resistansi dua kabel identik terbagi ke dua lengan berlawanan sehingga saling meniadakan; pada RTD 4-kawat (Kelvin), arus eksitasi dan pengukuran tegangan memakai sepasang kawat terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan jalur arus eksitasi $I_{\text{ex}}$ dari jalur pembacaan tegangan berimpedansi tinggi; 2. Pastikan $I_{\text{ex}}\le 1\,\text{mA}$ pada RTD agar efek pemanasan sendiri minimal; 3. Gunakan kabel ukuran seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RTD Pt100 dengan resistansi kabel pergi-pulang $2\,\Omega$ pada 2-kawat menimbulkan error $+2\,\Omega / (0{,}385\,\Omega/\text{K})\approx +5{,}2\,^\circ\text{C}$, sedangkan 4-kawat memberi error $0\,^\circ\text{C}$. Latihan: jika arus eksitasi $1\,\text{mA}$, berapa tegangan RTD Pt100 di $0\,^\circ\text{C}$? Kunci singkat: $100\,\text{mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode eliminasi resistansi kabel untuk RTD dan quarter-bridge.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Faktor gauge dan konversi ke regangan mekanik</em>, subbab ini menjadi fondasi langsung untuk <em>Linearisasi RTD dengan persamaan Callendar-Van Dusen</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan eksitasi arus tinggi ($10\,\text{mA}$) pada Pt100 sehingga terjadi pemanasan sendiri (self-heating).</p>

  </details>

  <details>
  <summary><h3>D. Linearisasi RTD dengan persamaan Callendar-Van Dusen</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau linearisasi rtd dengan persamaan callendar-van dusen dalam konteks pengkondisian jembatan wheatstone dan strain gauge.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan akurasi pengukuran suhu Pt100 dari aproksimasi linear ke model kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada linearisasi rtd dengan persamaan callendar-van dusen.</li><li>Langkah kerja verifikasi: ukur $R(T)$ secara Kelvin 4-kawat.</li><li>Pencegahan kekeliruan praktis terkait: memakai kemiringan konstan $0{,}385\,\Omega/^\circ\text{C}$ untuk suhu tinggi $500\,^\circ\text{C}$ tanpa linearisasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $T\ge 0\,^\circ\text{C}$, resistansi Pt100 mengikuti $R(T)=R_0(1+AT+BT^2)$ dengan $R_0=100\,\Omega$, $A=3{,}9083\times 10^{-3}\,^\circ\text{C}^{-1}$, dan $B=-5{,}775\times 10^{-7}\,^\circ\text{C}^{-2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur $R(T)$ secara Kelvin 4-kawat; 2. Pecahkan persamaan kuadrat untuk $T$; 3. Bandingkan selisihnya dengan rumus linear sederhana $T\approx(R-100)/0{,}385$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T=100\,^\circ\text{C}$, $R=100(1+0{,}39083-0{,}005775)=138{,}5055\,\Omega$. Latihan: hitung $R(200\,^\circ\text{C})$; kunci singkat: $100(1+0{,}78166-0{,}02310)=175{,}856\,\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan baku IEC 60751 untuk rentang positif; rentang kriogenik membutuhkan suku $C(T-100)T^3$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompensasi kabel 3-kawat dan pengukuran Kelvin 4-kawat</em>, subbab ini menjadi fondasi langsung untuk <em>Kalibrasi shunt pada sistem strain gauge</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kemiringan konstan $0{,}385\,\Omega/^\circ\text{C}$ untuk suhu tinggi $500\,^\circ\text{C}$ tanpa linearisasi.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi shunt pada sistem strain gauge</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kalibrasi shunt pada sistem strain gauge dalam konteks pengkondisian jembatan wheatstone dan strain gauge.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keutuhan penguatan dan kabel sistem jembatan tanpa membebani struktur secara fisik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kalibrasi shunt pada sistem strain gauge.</li><li>Langkah kerja verifikasi: hitung $R_{\text{cal}}$ sesuai regangan simulasi target.</li><li>Pencegahan kekeliruan praktis terkait: menganggap kalibrasi shunt menguji kekuatan lem pengikat strain gauge pada logam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi shunt menyambungkan resistor presisi $R_{\text{cal}}$ sejajar dengan satu lengan jembatan untuk mensimulasikan regangan ekuivalen $\varepsilon_{\text{sim}} = \frac{-R}{GF(R+R_{\text{cal}})}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R_{\text{cal}}$ sesuai regangan simulasi target; 2. Hubungkan paralel pada lengan aktif; 3. Bandingkan lonjakan pembacaan terhadap nilai teoretis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gauge $R=350\,\Omega$ ($GF=2{,}0$) diparalelkan dengan $R_{\text{cal}}=100\,\text{k}\Omega$ mensimulasikan regangan $-350/(2\times 100350)\approx -1744\,\mu\varepsilon$. Latihan: bila $R=120\,\Omega$ dan $R_{\text{cal}}=120\,\text{k}\Omega$, hitung $\varepsilon_{\text{sim}}$; kunci singkat: $-120/(2\times 120120)\approx -500\,\mu\varepsilon$.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi end-to-end gain pada instalasi jembatan di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Linearisasi RTD dengan persamaan Callendar-Van Dusen</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip efek Seebeck dan karakteristik termokopel</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 5 (Amplification &amp; Bridges). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kalibrasi shunt menguji kekuatan lem pengikat strain gauge pada logam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pengkondisian termokopel dan kompensasi sambungan dingin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengkondisian termokopel dan kompensasi sambungan dingin secara sistematis melalui: Prinsip efek Seebeck dan karakteristik termokopel, Kompensasi sambungan dingin (CJC) perangkat keras dan lunak, Kesalahan pencampuran kawat ekstensi dan terminal, Deteksi termokopel putus (open thermocouple detection), Pengukuran termokopel terbumi vs tak terbumi. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Prinsip efek Seebeck dan karakteristik termokopel</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau prinsip efek seebeck dan karakteristik termokopel dalam konteks pengkondisian termokopel dan kompensasi sambungan dingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa termokopel selalu mengukur beda suhu antara ujung ukur dan sambungan referensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada prinsip efek seebeck dan karakteristik termokopel.</li><li>Langkah kerja verifikasi: identifikasi tipe termokopel (K, J, T, E).</li><li>Pencegahan kekeliruan praktis terkait: membaca tabel tegangan Tipe K langsung dari $V_{\text{out}}$ tanpa menambahkan tegangan suhu ruang $T_{\text{ref}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan Seebeck termokopel memenuhi $V_{\text{out}} = \int_{T_{\text{ref}}}^{T_{\text{meas}}} S(T)\,dT$, sehingga suhu absolut $T_{\text{meas}}$ tak dapat dihitung tanpa mengetahui suhu $T_{\text{ref}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi tipe termokopel (K, J, T, E); 2. Ukur $V_{\text{out}}$ dengan In-Amp berderau rendah; 3. Terapkan kompensasi sambungan dingin (CJC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: termokopel Tipe K memiliki sensitivitas rata-rata $\approx 41\,\mu\text{V}/^\circ\text{C}$ di sekitar suhu ruang; beda $100\,^\circ\text{C}$ memberi $\approx 4{,}1\,\text{mV}$. Latihan: berapa tegangan keluaran Tipe K bila $T_{\text{meas}}=T_{\text{ref}}=25\,^\circ\text{C}$? Kunci singkat: $0\,\text{mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran termokopel industri tipe K/J/T; kalibrasi laboratorium primer di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kalibrasi shunt pada sistem strain gauge</em>, subbab ini menjadi fondasi langsung untuk <em>Kompensasi sambungan dingin (CJC) perangkat keras dan lunak</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 6 (Temperature Measurement &amp; CJC). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca tabel tegangan Tipe K langsung dari $V_{\text{out}}$ tanpa menambahkan tegangan suhu ruang $T_{\text{ref}}$.</p>

  </details>

  <details>
  <summary><h3>B. Kompensasi sambungan dingin (CJC) perangkat keras dan lunak</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kompensasi sambungan dingin (cjc) perangkat keras dan lunak dalam konteks pengkondisian termokopel dan kompensasi sambungan dingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode CJC berbasis sensor isotermal lokal untuk mendapatkan suhu akurat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kompensasi sambungan dingin (cjc) perangkat keras dan lunak.</li><li>Langkah kerja verifikasi: ukur suhu blok terminal dengan RTD/termistor/IC sensor presisi.</li><li>Pencegahan kekeliruan praktis terkait: menjumlahkan suhu $T_{\text{CJC}}$ langsung dalam derajat Celsius tanpa melewati domain tegangan pada tipe non-linear.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CJC menambahkan tegangan ekuivalen $V_{\text{ref}}=f(T_{\text{CJC}})$ ke tegangan terukur sebelum diubah balik melalui polinomial invers $T_{\text{meas}}=f^{-1}(V_{\text{out}}+V_{\text{ref}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur suhu blok terminal dengan RTD/termistor/IC sensor presisi; 2. Konversi $T_{\text{CJC}}$ ke tegangan Tipe-X lewat tabel ITS-90; 3. Jumlahkan dengan $V_{\text{out}}$ lalu konversi balik ke suhu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Tipe K, bila $V_{\text{out}}=11{,}20\,\text{mV}$ dan $T_{\text{CJC}}=25\,^\circ\text{C}$ ($V_{\text{ref}}=1{,}00\,\text{mV}$), maka $V_{\text{tot}}=12{,}20\,\text{mV}$ ($\approx 300\,^\circ\text{C}$). Latihan: bila $T_{\text{CJC}}$ naik ke $35\,^\circ\text{C}$ namun tak terukur, kira-kira berapa error suhu? Kunci singkat: $\approx -10\,^\circ\text{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kompensasi CJC blok terminal isotermal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip efek Seebeck dan karakteristik termokopel</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan pencampuran kawat ekstensi dan terminal</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 6 (Temperature Measurement &amp; CJC). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suhu $T_{\text{CJC}}$ langsung dalam derajat Celsius tanpa melewati domain tegangan pada tipe non-linear.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan pencampuran kawat ekstensi dan terminal</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kesalahan pencampuran kawat ekstensi dan terminal dalam konteks pengkondisian termokopel dan kompensasi sambungan dingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah terbentuknya termokopel parasitik akibat salah memilih kabel ekstensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kesalahan pencampuran kawat ekstensi dan terminal.</li><li>Langkah kerja verifikasi: gunakan kabel ekstensi dengan kode warna dan paduan yang sesuai tipe termokopel.</li><li>Pencegahan kekeliruan praktis terkait: memakai kabel tembaga biasa sebagai penyambung sementara untuk memperpanjang jalur termokopel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyambung kawat termokopel dengan kawat tembaga biasa pada suhu yang berbeda dari titik sensor CJC menghasilkan sambungan termoelektrik parasitik yang menggeser pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kabel ekstensi dengan kode warna dan paduan yang sesuai tipe termokopel; 2. Jaga polaritas ($+$ dan $-$) di setiap konektor; 3. Tempatkan blok transisi ke tembaga tepat di blok isotermal CJC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membalik polaritas kabel ekstensi Tipe K menyebabkan pembacaan turun sekitar $2\times$ saat suhu proses naik. Latihan: mengapa konektor termokopel dibuat pipih dengan satu pin lebih lebar? Kunci singkat: mencegah pemasangan polaritas terbalik di lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik pengkabelan termokopel bebas sambungan parasitik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompensasi sambungan dingin (CJC) perangkat keras dan lunak</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi termokopel putus (open thermocouple detection)</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 6 (Temperature Measurement &amp; CJC). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kabel tembaga biasa sebagai penyambung sementara untuk memperpanjang jalur termokopel.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi termokopel putus (open thermocouple detection)</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau deteksi termokopel putus (open thermocouple detection) dalam konteks pengkondisian termokopel dan kompensasi sambungan dingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rangkaian pendeteksi putus kabel sensor pada masukan penguat milivolt.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada deteksi termokopel putus (open thermocouple detection).</li><li>Langkah kerja verifikasi: hitung tegangan error akibat arus pull-up melewati resistansi kabel termokopel.</li><li>Pencegahan kekeliruan praktis terkait: memasang resistor pull-up terlalu kecil sehingga membebani tegangan milivolt termokopel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan resistor pull-up/pull-down bernilai besar (mis. $10\,\text{M}\Omega$) ke catu daya, sensor utuh tetap di dekat potensial normal, sedangkan sensor putus mendorong masukan ke saturasi penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tegangan error akibat arus pull-up melewati resistansi kabel termokopel; 2. Pastikan nilainya jauh di bawah resolusi suhu; 3. Atur logika PLC membaca saturasi sebagai alarm sensor putus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pull-up $10\,\text{M}\Omega$ ke $5\,\text{V}$ mengalirkan $0{,}5\,\mu\text{A}$; pada kabel $10\,\Omega$, error hanya $5\,\mu\text{V}$ ($\approx 0{,}12\,^\circ\text{C}$ untuk Tipe K). Latihan: bila resistor pull-up diturunkan menjadi $100\,\text{k}\Omega$, berapa errornya? Kunci singkat: $500\,\mu\text{V}$ ($\approx 12\,^\circ\text{C}$, terlalu besar).</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi putus sensor termokopel kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan pencampuran kawat ekstensi dan terminal</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran termokopel terbumi vs tak terbumi</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 6 (Temperature Measurement &amp; CJC). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor pull-up terlalu kecil sehingga membebani tegangan milivolt termokopel.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran termokopel terbumi vs tak terbumi</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengukuran termokopel terbumi vs tak terbumi dalam konteks pengkondisian termokopel dan kompensasi sambungan dingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih isolasi termokopel dan topologi penguat untuk mencegah ground loop.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengukuran termokopel terbumi vs tak terbumi.</li><li>Langkah kerja verifikasi: cek kontinuitas antara kawat sensor dan selubung logam.</li><li>Pencegahan kekeliruan praktis terkait: menghubungkan beberapa termokopel terbumi ke satu kartu DAQ single-ended tanpa isolasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Termokopel terbumi (grounded junction) memiliki respon termal cepat tetapi menyatukan ujung sensor dengan selubung logam mesin, sehingga wajib dihubungkan ke penguat terisolasi atau diferensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kontinuitas antara kawat sensor dan selubung logam; 2. Gunakan modul input terisolasi per kanal untuk sensor terbumi; 3. Gunakan termokopel tak terbumi jika modul non-isolasi dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua termokopel terbumi pada mesin beda potensial $1{,}5\,\text{V}$ AC yang masuk ke kartu single-ended akan menimbulkan lonjakan bacaan puluhan derajat. Latihan: kapan tipe terbumi lebih disarankan? Kunci singkat: saat butuh konstanta waktu termal kecil dan memakai penguat terisolasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek ground loop pada instalasi termokopel industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi termokopel putus (open thermocouple detection)</em>, subbab ini menjadi fondasi langsung untuk <em>Teorema sampling Nyquist-Shannon dan frekuensi aliasing</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 6 (Temperature Measurement &amp; CJC). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beberapa termokopel terbumi ke satu kartu DAQ single-ended tanpa isolasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Filter analog dan pencegahan aliasing</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Filter analog dan pencegahan aliasing secara sistematis melalui: Teorema sampling Nyquist-Shannon dan frekuensi aliasing, Perancangan filter lolos-rendah RC pasif orde satu, Filter aktif Sallen-Key dan Butterworth orde dua, Perhitungan frekuensi sampling minimum untuk filter praktis, Filter takik (notch) untuk penolakan 50/60 Hz. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Teorema sampling Nyquist-Shannon dan frekuensi aliasing</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau teorema sampling nyquist-shannon dan frekuensi aliasing dalam konteks filter analog dan pencegahan aliasing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi pantul (alias) yang muncul akibat pengambilan sampel terlalu lambat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada teorema sampling nyquist-shannon dan frekuensi aliasing.</li><li>Langkah kerja verifikasi: tentukan frekuensi maksimum sinyal berguna $f_{\max}$.</li><li>Pencegahan kekeliruan praktis terkait: mengira filter digital setelah ADC dapat menghapus sinyal alias yang sudah terlipat saat sampling.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Nyquist mensyaratkan laju sampling $f_s > 2 f_{\max}$; sinyal dengan frekuensi $f > f_s/2$ akan terlipat menjadi frekuensi alias $f_{\text{alias}} = |f - k f_s|$ dengan $k$ bilangan bulat terdekat ke $f/f_s$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan frekuensi maksimum sinyal berguna $f_{\max}$; 2. Identifikasi komponen derau di atas $f_s/2$; 3. Hitung $f_{\text{alias}}$ untuk menilai apakah derau jatuh ke pita sinyal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_s=100\,\text{Hz}$, getaran $85\,\text{Hz}$ terlipat menjadi $|85-100|=15\,\text{Hz}$ (tak terbedakan dari sinyal asli). Latihan: hitung $f_{\text{alias}}$ untuk sinyal $120\,\text{Hz}$ jika $f_s=100\,\text{Hz}$; kunci singkat: $|120-100|=20\,\text{Hz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar Nyquist dan pelipatan spektrum domain frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran termokopel terbumi vs tak terbumi</em>, subbab ini menjadi fondasi langsung untuk <em>Perancangan filter lolos-rendah RC pasif orde satu</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 3 (Nyquist, Aliasing &amp; Sampling). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira filter digital setelah ADC dapat menghapus sinyal alias yang sudah terlipat saat sampling.</p>

  </details>

  <details>
  <summary><h3>B. Perancangan filter lolos-rendah RC pasif orde satu</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perancangan filter lolos-rendah rc pasif orde satu dalam konteks filter analog dan pencegahan aliasing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai $R$ dan $C$ serta redaman pada frekuensi potong dan frekuensi Nyquist.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perancangan filter lolos-rendah rc pasif orde satu.</li><li>Langkah kerja verifikasi: pilih $f_c$ jauh di atas frekuensi sinyal berguna (mis. $f_c\ge 3 f_{\text{sig}}$) atau cukup rendah untuk meredam $f_s/2$.</li><li>Pencegahan kekeliruan praktis terkait: memakai kapasitor keramik X7R/Y5V non-linear yang mengubah nilai $C$ terhadap tegangan DC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter RC orde satu memiliki frekuensi potong $-3\,\text{dB}$ di $f_c = \frac{1}{2\pi RC}$ dan kemiringan redaman $-20\,\text{dB/dekade}$ ($|H(f)|=1/\sqrt{1+(f/f_c)^2}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih $f_c$ jauh di atas frekuensi sinyal berguna (mis. $f_c\ge 3 f_{\text{sig}}$) atau cukup rendah untuk meredam $f_s/2$; 2. Pilih kapasitor film/NP0 stabil; 3. Hitung $R=1/(2\pi f_c C)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $R=1{,}59\,\text{k}\Omega$ dan $C=100\,\text{nF}$, $f_c=1000\,\text{Hz}$; pada $10\,\text{kHz}$ redamannya sekitar $-20\,\text{dB}$ ($1/10$). Latihan: berapa redaman (rasio magnitudo) pada $f=f_c$? Kunci singkat: $1/\sqrt{2}\approx 0{,}707$ ($-3\,\text{dB}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Filter pasif orde satu; untuk kemiringan tajam gunakan filter aktif orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Teorema sampling Nyquist-Shannon dan frekuensi aliasing</em>, subbab ini menjadi fondasi langsung untuk <em>Filter aktif Sallen-Key dan Butterworth orde dua</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitor keramik X7R/Y5V non-linear yang mengubah nilai $C$ terhadap tegangan DC.</p>

  </details>

  <details>
  <summary><h3>C. Filter aktif Sallen-Key dan Butterworth orde dua</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau filter aktif sallen-key dan butterworth orde dua dalam konteks filter analog dan pencegahan aliasing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang filter anti-aliasing orde dua dengan respon amplitudo datar maksimal (Butterworth).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada filter aktif sallen-key dan butterworth orde dua.</li><li>Langkah kerja verifikasi: tentukan $f_c$ dan redaman wajib pada $f_s/2$.</li><li>Pencegahan kekeliruan praktis terkait: mengabaikan lonjakan resonansi (peaking) akibat nilai $Q$ terlalu tinggi pada sinyal tangga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter lolos-rendah orde dua meredam $-40\,\text{dB/dekade}$; untuk respon Butterworth ($Q=0{,}707$), komponen Sallen-Key sama-nilai ($R_1=R_2=R$) memenuhi $C_1/C_2=2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan $f_c$ dan redaman wajib pada $f_s/2$; 2. Hitung $RC$ dan pilih rasio $C_1=2C_2$ untuk Butterworth; 3. Pastikan op-amp memiliki GBW minimal $100\times f_c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk meredam derau $10\,\text{kHz}$ sebesar $-40\,\text{dB}$ (faktor $100$), filter orde dua cukup dipasang pada $f_c=1\,\text{kHz}$. Latihan: berapa redaman filter orde dua pada $2$ dekade di atas $f_c$? Kunci singkat: $-80\,\text{dB}$ (faktor $10^4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Respon Butterworth standar; filter Bessel (fase linear) dibahas singkat sebagai opsi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perancangan filter lolos-rendah RC pasif orde satu</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan frekuensi sampling minimum untuk filter praktis</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 3 (Nyquist, Aliasing &amp; Sampling). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan resonansi (peaking) akibat nilai $Q$ terlalu tinggi pada sinyal tangga.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan frekuensi sampling minimum untuk filter praktis</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perhitungan frekuensi sampling minimum untuk filter praktis dalam konteks filter analog dan pencegahan aliasing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju sampling nyata dengan memperhitungkan kemiringan pita transisi filter analog.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perhitungan frekuensi sampling minimum untuk filter praktis.</li><li>Langkah kerja verifikasi: tentukan dinamika ADC ($6{,}02N+1{,}76\,\text{dB}$).</li><li>Pencegahan kekeliruan praktis terkait: menyetel laju sampling tepat $2{,}1\,f_{\max}$ dengan filter RC orde satu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan $f_s > 2 f_{\max}$ hanya berlaku untuk filter bata ideal; dengan filter orde-$n$, dibutuhkan oversampling $f_s = 2\cdot f_{\text{stop}}$ agar komponen di atas $f_{\text{stop}}$ teredam di bawah lantai derau ADC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dinamika ADC ($6{,}02N+1{,}76\,\text{dB}$); 2. Cari $f_{\text{stop}}$ tempat redaman filter mencapai nilai tersebut; 3. Tetapkan $f_s\ge f_{\max}+f_{\text{stop}}$ (praktik umum $f_s\ge 5\text{–}10\,f_{\max}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sinyal $100\,\text{Hz}$ dengan filter orde dua ($-40\,\text{dB/dekade}$) dan target $-40\,\text{dB}$, $f_{\text{stop}}=10\times 100=1\,\text{kHz}$ sehingga dipilih $f_s\ge 1{,}1\text{–}2\,\text{kHz}$. Latihan: berapa perbandingan redaman pada $f_s/2=1\,\text{kHz}$ terhadap $f_c=100\,\text{Hz}$ untuk filter orde satu? Kunci singkat: $-20\,\text{dB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Keterkaitan orde filter analog dengan laju oversampling ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Filter aktif Sallen-Key dan Butterworth orde dua</em>, subbab ini menjadi fondasi langsung untuk <em>Filter takik (notch) untuk penolakan 50/60 Hz</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel laju sampling tepat $2{,}1\,f_{\max}$ dengan filter RC orde satu.</p>

  </details>

  <details>
  <summary><h3>E. Filter takik (notch) untuk penolakan 50/60 Hz</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau filter takik (notch) untuk penolakan 50/60 hz dalam konteks filter analog dan pencegahan aliasing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak interferensi jala listrik sempit 50/60 Hz menggunakan filter notch atau integrasi ADC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada filter takik (notch) untuk penolakan 50/60 hz.</li><li>Langkah kerja verifikasi: identifikasi frekuensi jala listrik lokal ($50\,\text{Hz}$ di Indonesia).</li><li>Pencegahan kekeliruan praktis terkait: memasang filter notch analog tajam pada sinyal mekanik yang memiliki komponen frekuensi kerja dekat $50\,\text{Hz}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain filter notch Twin-T analog, ADC sigma-delta modern menolak derau $50/60\,\text{Hz}$ secara eksak ketika periode integrasinya merupakan kelipatan bulat dari $20\,\text{ms}$ ($50\,\text{Hz}$) atau $16{,}67\,\text{ms}$ ($60\,\text{Hz}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi frekuensi jala listrik lokal ($50\,\text{Hz}$ di Indonesia); 2. Atur waktu integrasi/laju keluaran ADC sigma-delta ke $10\,\text{SPS}$ atau $50\,\text{SPS}$; 3. Evaluasi waktu tunda settling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC sigma-delta dengan laju data $10\,\text{SPS}$ ($T=100\,\text{ms}=5\times 20\,\text{ms}=6\times 16{,}67\,\text{ms}$) memberi nol transmisi simultan pada $50\,\text{Hz}$ dan $60\,\text{Hz}$. Latihan: berapa periode sinyal $50\,\text{Hz}$ dalam waktu integrasi $40\,\text{ms}$? Kunci singkat: tepat $2$ periode.</p>

  <h4>Batas Cakupan</h4>
  <p>Penolakan interferensi jala listrik secara analog maupun terpadu dalam ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan frekuensi sampling minimum untuk filter praktis</em>, subbab ini menjadi fondasi langsung untuk <em>ADC SAR (Successive Approximation Register)</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang filter notch analog tajam pada sinyal mekanik yang memiliki komponen frekuensi kerja dekat $50\,\text{Hz}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Arsitektur pengubah analog-ke-digital (ADC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Arsitektur pengubah analog-ke-digital (ADC) secara sistematis melalui: ADC SAR (Successive Approximation Register), ADC Sigma-Delta untuk resolusi tinggi 24-bit, Kuantisasi, SNR ideal, dan ENOB, Kesalahan DNL, INL, offset, dan gain, Pengaruh stabilitas tegangan referensi (Vref). Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. ADC SAR (Successive Approximation Register)</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau adc sar (successive approximation register) dalam konteks arsitektur pengubah analog-ke-digital (adc).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis prinsip kerja pencarian biner dan keunggulan ADC SAR pada sistem multipleks.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada adc sar (successive approximation register).</li><li>Langkah kerja verifikasi: pastikan waktu akuisisi mencukupi pengisian kapasitor S/H.</li><li>Pencegahan kekeliruan praktis terkait: menghubungkan sensor berimpedansi tinggi langsung ke masukan kapasitif switched-capacitor SAR tanpa penyangga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ADC SAR menggunakan pencarian biner terhadap DAC internal untuk menghasilkan $N$ bit dalam $N$ siklus clock, unggul karena latensi sangat rendah dan mudah dimultipleks banyak kanal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan waktu akuisisi mencukupi pengisian kapasitor S/H; 2. Sediakan driver op-amp berimpedansi keluaran rendah; 3. Evaluasi throughput total dibagi jumlah kanal $f_s/M$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurut panduan Analog Devices, ADC SAR 12-bit dengan $R_S=50\,\Omega$ dan kapasitor $20\,\text{pF}$ membutuhkan $t_{\text{ACQ}}>9\times(50+125)\times 20\,\text{pF}=31{,}5\,\text{ns}$. Latihan: berapa waktu konstanta minimum yang dibutuhkan ADC SAR 16-bit? Kunci singkat: sekitar $11$ konstanta waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur SAR standar industri; desain IC CMOS internal di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Filter takik (notch) untuk penolakan 50/60 Hz</em>, subbab ini menjadi fondasi langsung untuk <em>ADC Sigma-Delta untuk resolusi tinggi 24-bit</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sensor berimpedansi tinggi langsung ke masukan kapasitif switched-capacitor SAR tanpa penyangga.</p>

  </details>

  <details>
  <summary><h3>B. ADC Sigma-Delta untuk resolusi tinggi 24-bit</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau adc sigma-delta untuk resolusi tinggi 24-bit dalam konteks arsitektur pengubah analog-ke-digital (adc).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keuntungan oversampling, noise shaping, dan filter digital pada ADC sigma-delta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada adc sigma-delta untuk resolusi tinggi 24-bit.</li><li>Langkah kerja verifikasi: pilih laju data keluaran sesuai kebutuhan penolakan $50/60\,\text{Hz}$.</li><li>Pencegahan kekeliruan praktis terkait: mengharapkan seluruh 24-bit kode keluaran bebas derau (semua bit stabil tanpa averaging).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ADC sigma-delta mencuplik sangat cepat pada resolusi rendah (1-bit atau multi-bit), mendorong derau kuantisasi ke frekuensi tinggi, lalu menyaringnya secara digital hingga mencapai resolusi efektif tinggi (18–21 bit efektif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih laju data keluaran sesuai kebutuhan penolakan $50/60\,\text{Hz}$; 2. Perhitungkan waktu settling filter sinc saat berpindah kanal; 3. Gunakan untuk sinyal DC/lambat seperti suhu dan load cell.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC sigma-delta 24-bit pada $10\,\text{SPS}$ memiliki $2^{24}=16{,}78$ juta kode dan umumnya menghasilkan ENOB sekitar $20\text{–}21$ bit (setara $\approx 1\text{–}2$ ppm). Latihan: mengapa sigma-delta kurang cocok untuk multipleks cepat? Kunci singkat: filter digital internal memiliki waktu settling beberapa siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Karakteristik aplikasi sigma-delta untuk besaran proses lambat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>ADC SAR (Successive Approximation Register)</em>, subbab ini menjadi fondasi langsung untuk <em>Kuantisasi, SNR ideal, dan ENOB</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan seluruh 24-bit kode keluaran bebas derau (semua bit stabil tanpa averaging).</p>

  </details>

  <details>
  <summary><h3>C. Kuantisasi, SNR ideal, dan ENOB</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kuantisasi, snr ideal, dan enob dalam konteks arsitektur pengubah analog-ke-digital (adc).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio sinyal terhadap derau (SNR) teoretis serta jumlah bit efektif nyata (ENOB).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kuantisasi, snr ideal, dan enob.</li><li>Langkah kerja verifikasi: hitung $\text{SNR}_{\text{ideal}}$ dari resolusi datasheet $N$.</li><li>Pencegahan kekeliruan praktis terkait: menggunakan resolusi nominal $N$ pada datasheet sebagai ENOB nyata di lingkungan lapangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sinyal terhadap derau kuantisasi ideal memenuhi $\text{SNR}_{\text{ideal}} = 6{,}02N + 1{,}76\,\text{dB}$; dari hasil uji nyata diperoleh $\text{ENOB} = (\text{SINAD} - 1{,}76)/6{,}02$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\text{SNR}_{\text{ideal}}$ dari resolusi datasheet $N$; 2. Ukur $\text{SINAD}$ dengan masukan sinus murni; 3. Tentukan ENOB untuk mengetahui akurasi riil sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 12-bit ideal memiliki $\text{SNR}=6{,}02(12)+1{,}76=74{,}0\,\text{dB}$. Latihan: jika sebuah ADC 16-bit memiliki SINAD nyata $86\,\text{dB}$, berapa ENOB-nya? Kunci singkat: $(86-1{,}76)/6{,}02\approx 14{,}0\,\text{bit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metrik performa dinamis ADC domain frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>ADC Sigma-Delta untuk resolusi tinggi 24-bit</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan DNL, INL, offset, dan gain</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan resolusi nominal $N$ pada datasheet sebagai ENOB nyata di lingkungan lapangan.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan DNL, INL, offset, dan gain</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kesalahan dnl, inl, offset, dan gain dalam konteks arsitektur pengubah analog-ke-digital (adc).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca spesifikasi kesalahan statis ADC serta dampaknya terhadap sifat monotonisitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kesalahan dnl, inl, offset, dan gain.</li><li>Langkah kerja verifikasi: periksa spesifikasi $|\text{DNL}|<1\,\text{LSB}$ untuk menjamin tanpa kode hilang.</li><li>Pencegahan kekeliruan praktis terkait: mengira kalibrasi dua titik (offset & gain) mampu menghilangkan kesalahan INL.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DNL mengukur deviasi lebar tiap langkah kode dari $1\,\text{LSB}$ ideal (jika $\text{DNL}<-1\,\text{LSB}$, ada kode hilang); INL mengukur penyimpangan kurva transfer total dari garis lurus ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa spesifikasi $|\text{DNL}|<1\,\text{LSB}$ untuk menjamin tanpa kode hilang; 2. Kalibrasi kesalahan offset dan gain lewat dua titik referensi; 3. Evaluasi sisa INL sebagai batas linearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 12-bit dengan $\text{INL}=\pm 2\,\text{LSB}$ dan $V_{\text{FS}}=5\,\text{V}$ memiliki batas non-linearitas $\pm 2\times 1{,}22\,\text{mV}\approx \pm 2{,}44\,\text{mV}$. Latihan: apa akibatnya bila DNL pada suatu kode bernilai $+1{,}5\,\text{LSB}$? Kunci singkat: langkah tersebut selebar $2{,}5\,\text{LSB}$ (non-linear tetapi belum tentu kode hilang).</p>

  <h4>Batas Cakupan</h4>
  <p>Spesifikasi statis ADC menurut praktik datasheet industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kuantisasi, SNR ideal, dan ENOB</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh stabilitas tegangan referensi (Vref)</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kalibrasi dua titik (offset & gain) mampu menghilangkan kesalahan INL.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh stabilitas tegangan referensi (Vref)</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengaruh stabilitas tegangan referensi (vref) dalam konteks arsitektur pengubah analog-ke-digital (adc).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran skala penuh pengukuran akibat toleransi dan drift suhu $V_{\text{ref}}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengaruh stabilitas tegangan referensi (vref).</li><li>Langkah kerja verifikasi: hitung toleransi awal $V_{\text{ref}}$.</li><li>Pencegahan kekeliruan praktis terkait: memakai rel catu daya digital $5\,\text{V}$ regulator biasa sebagai $V_{\text{ref}}$ ADC 16-bit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena kode ADC proporsional terhadap $V_{\text{in}}/V_{\text{ref}}$, setiap kesalahan relatif $\delta V_{\text{ref}}/V_{\text{ref}}$ muncul langsung sebagai kesalahan penguatan skala penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung toleransi awal $V_{\text{ref}}$; 2. Hitung drift suhu $\Delta V = \text{TC}\times \Delta T$; 3. Gunakan topologi ratiometrik (jembatan dieksitasi dari $V_{\text{ref}}$ yang sama) untuk membatalkan drift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: referensi $V_{\text{ref}}$ dengan drift $50\,\text{ppm/K}$ pada perubahan suhu $40\,\text{K}$ bergeser sebesar $2000\,\text{ppm}=0{,}2\%$. Latihan: pada ADC 16-bit ($1\,\text{LSB}\approx 15\,\text{ppm}$), berapa LSB pergeseran tersebut? Kunci singkat: $2000/15\approx 133\,\text{LSB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sumber tegangan referensi presisi dan desain ratiometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan DNL, INL, offset, dan gain</em>, subbab ini menjadi fondasi langsung untuk <em>Pembagian laju sampling pada sistem multipleks</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rel catu daya digital $5\,\text{V}$ regulator biasa sebagai $V_{\text{ref}}$ ADC 16-bit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Multiplekser, sample-and-hold, dan kanal serentak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Multiplekser, sample-and-hold, dan kanal serentak secara sistematis melalui: Pembagian laju sampling pada sistem multipleks, Waktu settling multiplekser dan crosstalk antar kanal, Kemiringan fase (channel-to-channel skew), Rangkaian sample-and-hold (S/H) dan aperture jitter, Arsitektur simultaneous sampling. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Pembagian laju sampling pada sistem multipleks</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pembagian laju sampling pada sistem multipleks dalam konteks multiplekser, sample-and-hold, dan kanal serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju sampling efektif per kanal dan batas filter anti-aliasing saat memakai multiplekser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pembagian laju sampling pada sistem multipleks.</li><li>Langkah kerja verifikasi: tentukan $f_{\max}$ kanal tercepat.</li><li>Pencegahan kekeliruan praktis terkait: memasang satu filter lolos-rendah setelah multiplekser alih-alih satu per kanal sebelum multiplekser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila satu ADC berkecepatan $f_s$ menyapu $M$ kanal secara bergiliran, laju sampling efektif tiap kanal adalah $f_{s,\text{ch}} = f_s/M$ sehingga filter anti-aliasing tiap kanal harus meredam di atas $f_s/(2M)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan $f_{\max}$ kanal tercepat; 2. Kalikan dengan $M$ dan faktor oversampling untuk mencari $f_s$ ADC; 3. Rancang filter analog individu di depan multiplekser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC $100\,\text{kSPS}$ yang memultipleks $8$ kanal hanya menghasilkan $12{,}5\,\text{kSPS}$ per kanal (Nyquist $6{,}25\,\text{kHz}$). Latihan: berapa laju ADC minimum untuk $16$ kanal dengan laju per kanal $1\,\text{kSPS}$? Kunci singkat: $16\,\text{kSPS}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem DAQ multipleks hemat biaya; sinkronisasi fase antar kanal di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh stabilitas tegangan referensi (Vref)</em>, subbab ini menjadi fondasi langsung untuk <em>Waktu settling multiplekser dan crosstalk antar kanal</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang satu filter lolos-rendah setelah multiplekser alih-alih satu per kanal sebelum multiplekser.</p>

  </details>

  <details>
  <summary><h3>B. Waktu settling multiplekser dan crosstalk antar kanal</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau waktu settling multiplekser dan crosstalk antar kanal dalam konteks multiplekser, sample-and-hold, dan kanal serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah bocoran tegangan dari kanal bertegangan tinggi ke kanal milivolt di sebelahnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada waktu settling multiplekser dan crosstalk antar kanal.</li><li>Langkah kerja verifikasi: urutkan kanal berdasarkan level tegangan serupa atau beri kanal dummy terhubung ground.</li><li>Pencegahan kekeliruan praktis terkait: menaikkan laju sapuan kanal tanpa memeriksa waktu settling sumber berimpedansi tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perpindahan cepat dari kanal $10\,\text{V}$ ke kanal $10\,\text{mV}$ dapat meninggalkan muatan residu di kapasitor beban (ghosting) bila waktu settling kurang dari $t_s \approx \tau \ln(2^{N+1})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan kanal berdasarkan level tegangan serupa atau beri kanal dummy terhubung ground; 2. Hitung $R_{\text{on}}C_{\text{tot}}$; 3. Beri jeda waktu konversi setelah pergantian alamat mux.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ADC 12-bit, dibutuhkan $\approx 9\tau$ untuk mencapai ketepatan $\frac{1}{2}\,\text{LSB}$. Jika $R_{\text{on}}+R_s=1\,\text{k}\Omega$ dan $C=100\,\text{pF}$, maka $t_s\ge 9\times 100\,\text{ns}=900\,\text{ns}$. Latihan: berapa kira-kira nilai faktor $\ln(2^{16+1})$ untuk settling 16-bit? Kunci singkat: $\approx 11{,}8\tau$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transien RC pada switching analog; injeksi muatan dibahas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pembagian laju sampling pada sistem multipleks</em>, subbab ini menjadi fondasi langsung untuk <em>Kemiringan fase (channel-to-channel skew)</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan laju sapuan kanal tanpa memeriksa waktu settling sumber berimpedansi tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Kemiringan fase (channel-to-channel skew)</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau kemiringan fase (channel-to-channel skew) dalam konteks multiplekser, sample-and-hold, dan kanal serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kesalahan fasa antar dua sinyal AC akibat pengambilan sampel tak serentak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada kemiringan fase (channel-to-channel skew).</li><li>Langkah kerja verifikasi: ukur interval konversi antar kanal $\Delta t$.</li><li>Pencegahan kekeliruan praktis terkait: menghitung beda fasa dua kanal multipleks tanpa mengoreksi jeda konversi $\Delta t$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jeda waktu $\Delta t$ antara pembacaan kanal 1 dan kanal 2 pada frekuensi $f$ menghasilkan pergeseran fasa semu $\Delta\phi = 360^\circ\cdot f\cdot\Delta t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur interval konversi antar kanal $\Delta t$; 2. Evaluasi $\Delta\phi$ pada frekuensi tertinggi; 3. Terapkan koreksi waktu atau beralih ke simultaneous sampling bila $\Delta\phi$ tak dapat diterima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jeda $10\,\mu\text{s}$ antar kanal tegangan dan arus pada jaringan daya $50\,\text{Hz}$ memberi skew $360\times 50\times 10^{-5}=0{,}18^\circ$. Latihan: berapa skew fasa pada sinyal getaran $1\,\text{kHz}$ dengan jeda yang sama? Kunci singkat: $3{,}6^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis skew waktu untuk pengukuran daya dan getaran.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Waktu settling multiplekser dan crosstalk antar kanal</em>, subbab ini menjadi fondasi langsung untuk <em>Rangkaian sample-and-hold (S/H) dan aperture jitter</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 3 (Nyquist, Aliasing &amp; Sampling). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung beda fasa dua kanal multipleks tanpa mengoreksi jeda konversi $\Delta t$.</p>

  </details>

  <details>
  <summary><h3>D. Rangkaian sample-and-hold (S/H) dan aperture jitter</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau rangkaian sample-and-hold (s/h) dan aperture jitter dalam konteks multiplekser, sample-and-hold, dan kanal serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kesalahan tegangan akibat ketidakpastian waktu sampling (aperture jitter).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada rangkaian sample-and-hold (s/h) dan aperture jitter.</li><li>Langkah kerja verifikasi: tentukan frekuensi maksimum dan amplitudo sinyal.</li><li>Pencegahan kekeliruan praktis terkait: mengabaikan jitter clock eksternal ketika mencuplik sinyal audio atau getaran ultrasonik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sinyal sinus beramplitudo $A$ dan frekuensi $f$, aperture jitter $t_j$ menghasilkan batas SNR akibat jitter $\text{SNR}_j = -20\log_{10}(2\pi f t_j)$ dan error tegangan $\Delta V \approx 2\pi f A t_j$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan frekuensi maksimum dan amplitudo sinyal; 2. Cek spesifikasi aperture jitter ADC; 3. Pastikan $\Delta V < 0{,}5\,\text{LSB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sinyal $10\,\text{kHz}$ dengan $t_j=100\,\text{ps}$, $\text{SNR}_j=-20\log_{10}(2\pi\times 10^4\times 10^{-10})\approx 104\,\text{dB}$. Latihan: jika frekuensi naik $10\times$ menjadi $100\,\text{kHz}$, turun berapa dB SNR jitter-nya? Kunci singkat: turun $20\,\text{dB}$ menjadi $\approx 84\,\text{dB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas waktu sampling S/H untuk akuisisi dinamis cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kemiringan fase (channel-to-channel skew)</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur simultaneous sampling</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 3 (Nyquist, Aliasing &amp; Sampling). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jitter clock eksternal ketika mencuplik sinyal audio atau getaran ultrasonik.</p>

  </details>

  <details>
  <summary><h3>E. Arsitektur simultaneous sampling</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau arsitektur simultaneous sampling dalam konteks multiplekser, sample-and-hold, dan kanal serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ADC paralel serentak untuk aplikasi daya listrik, sonar, dan analisis modal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada arsitektur simultaneous sampling.</li><li>Langkah kerja verifikasi: cek spesifikasi channel-to-channel delay match.</li><li>Pencegahan kekeliruan praktis terkait: menyamakan penulisan '200 kSPS total' pada kartu multipleks dengan '50 kSPS simultan'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur simultaneous sampling menyediakan satu penguat S/H dan/atau satu ADC untuk tiap kanal yang dipicu pulsa clock yang sama persis sehingga skew antar kanal mendekati nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek spesifikasi channel-to-channel delay match; 2. Hubungkan seluruh pin CONVST ke jalur clock simetris; 3. Pastikan kalibrasi fasa filter analog antar kanal seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada analisis getaran poros turbin $3$-arah, penggunaan 3 ADC simultan menjamin puncak getaran $x, y, z$ terekam pada instan waktu sama. Latihan: bila kartu 4-kanal simultan memiliki laju $50\,\text{kSPS}$ per kanal, berapa total throughput datanya? Kunci singkat: $200\,\text{kSPS}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembandingan biaya dan performa simultan versus multipleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rangkaian sample-and-hold (S/H) dan aperture jitter</em>, subbab ini menjadi fondasi langsung untuk <em>Sumber derau industri dan kopling kapasitif-induktif</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penulisan '200 kSPS total' pada kartu multipleks dengan '50 kSPS simultan'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Proteksi lonjakan dan ketahanan EMI</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Proteksi lonjakan dan ketahanan EMI secara sistematis melalui: Sumber derau industri dan kopling kapasitif-induktif, Proteksi lonjakan TVS, varistor, dan sekering PTC, Perlindungan salah pasang polaritas pada loop 4–20 mA, Perisai kabel (shielding) dan twisted-pair, Ferrite bead dan penyaring LC pada rel catu analog. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Sumber derau industri dan kopling kapasitif-induktif</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau sumber derau industri dan kopling kapasitif-induktif dalam konteks proteksi lonjakan dan ketahanan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jalur masuk derau elektromagnetik dari inverter, kontaktor, dan motor ke kabel sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada sumber derau industri dan kopling kapasitif-induktif.</li><li>Langkah kerja verifikasi: klasifikasikan sumber derau (PWM inverter, busur relay, radio).</li><li>Pencegahan kekeliruan praktis terkait: mengikat kabel sensor analog satu bundel dengan kabel daya tiga fasa motor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derau memasuki rantai sinyal melalui empat mekanisme utama: kopling konduktif (ground bersama), kapasitif (medan listrik $dV/dt$), induktif (medan magnet $dI/dt$), dan radiasi RF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan sumber derau (PWM inverter, busur relay, radio); 2. Ukur spektrum frekuensi gangguan; 3. Pisahkan rute kabel sinyal dari kabel daya minimal $30\,\text{cm}$ atau bersilangan $90^\circ$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel sinyal yang berjalan sejajar $20\,\text{m}$ bersama kabel daya VFD $400\,\text{V}$ rentan menerima lonjakan $dV/dt$ hingga beberapa volt. Latihan: mengapa persilangan $90^\circ$ meminimalkan kopling induktif? Kunci singkat: fluks magnetik saling tegak lurus sehingga induktansi bersama $M\approx 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mitigasi EMI tingkat instalasi; uji kepatuhan EMC laboratorium formal di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur simultaneous sampling</em>, subbab ini menjadi fondasi langsung untuk <em>Proteksi lonjakan TVS, varistor, dan sekering PTC</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel sensor analog satu bundel dengan kabel daya tiga fasa motor.</p>

  </details>

  <details>
  <summary><h3>B. Proteksi lonjakan TVS, varistor, dan sekering PTC</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau proteksi lonjakan tvs, varistor, dan sekering ptc dalam konteks proteksi lonjakan dan ketahanan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih komponen pelindung tegangan lebih transien dan arus berlebih pada terminal masukan analog.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada proteksi lonjakan tvs, varistor, dan sekering ptc.</li><li>Langkah kerja verifikasi: tetapkan tegangan kerja maksimum kontinu $V_{\text{RWM}}$.</li><li>Pencegahan kekeliruan praktis terkait: memasang TVS bertegangan jebol $5\,\text{V}$ pada saluran $0\text{–}10\,\text{V}$ sehingga sinyal atas terpotong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda TVS membatasi lonjakan transien dalam hitungan pikodetik dengan tegangan clamping di atas rentang sinyal normal, sementara sekering PTC (resettable) melindungi resistor shunt dari sambungan salah ke $24\,\text{V}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tegangan kerja maksimum kontinu $V_{\text{RWM}}$; 2. Pastikan tegangan clamping TVS di bawah batas rusak IC In-Amp; 3. Tambahkan resistor seri pembatas arus sebelum dioda klem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masukan $0\text{–}10\,\text{V}$, dipasang TVS bidirectional ber-$V_{\text{RWM}}=12\,\text{V}$ serta PTC berarus tahan $50\,\text{mA}$ untuk mencegah terbakarnya shunt $250\,\Omega$ bila tersentuh $24\,\text{V}$. Latihan: hitung daya di shunt $250\,\Omega$ bila langsung tersambung $24\,\text{V}$ tanpa proteksi; kunci singkat: $24^2/250=2{,}304\,\text{W}$ (pasti terbakar).</p>

  <h4>Batas Cakupan</h4>
  <p>Proteksi transien ESD dan kesalahan pengkabelan lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sumber derau industri dan kopling kapasitif-induktif</em>, subbab ini menjadi fondasi langsung untuk <em>Perlindungan salah pasang polaritas pada loop 4–20 mA</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang TVS bertegangan jebol $5\,\text{V}$ pada saluran $0\text{–}10\,\text{V}$ sehingga sinyal atas terpotong.</p>

  </details>

  <details>
  <summary><h3>C. Perlindungan salah pasang polaritas pada loop 4–20 mA</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perlindungan salah pasang polaritas pada loop 4–20 ma dalam konteks proteksi lonjakan dan ketahanan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi transmitter dan modul AI terhadap pemasangan kabel terbalik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perlindungan salah pasang polaritas pada loop 4–20 ma.</li><li>Langkah kerja verifikasi: periksa spesifikasi jatuh tegangan maju $V_f$ dioda.</li><li>Pencegahan kekeliruan praktis terkait: mengabaikan jatuh tegangan maju dioda proteksi saat menghitung anggaran beban kabel panjang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda Schottky seri atau jembatan penyearah masukan menjamin transmitter tidak rusak akibat polaritas terbalik, dengan konsekuensi jatuh tegangan maju $0{,}3\text{–}1{,}4\,\text{V}$ yang harus masuk anggaran tegangan loop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa spesifikasi jatuh tegangan maju $V_f$ dioda; 2. Tambahkan $V_f$ ke $V_{\text{tx,min}}$ dalam perhitungan beban; 3. Uji kondisi polaritas terbalik dengan suplai terbatas arus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penambahan dioda Schottky ($V_f=0{,}35\,\text{V}$) pada loop $24\,\text{V}$ menurunkan resistansi beban maksimum hanya sebesar $0{,}35/0{,}020=17{,}5\,\Omega$. Latihan: berapa penurunan $R_{\text{load,max}}$ bila dipakai jembatan dua dioda silikon ($2\times 0{,}7=1{,}4\,\text{V}$)? Kunci singkat: $1{,}4/0{,}020=70\,\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Proteksi polaritas pasif pada loop arus searah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Proteksi lonjakan TVS, varistor, dan sekering PTC</em>, subbab ini menjadi fondasi langsung untuk <em>Perisai kabel (shielding) dan twisted-pair</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jatuh tegangan maju dioda proteksi saat menghitung anggaran beban kabel panjang.</p>

  </details>

  <details>
  <summary><h3>D. Perisai kabel (shielding) dan twisted-pair</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perisai kabel (shielding) dan twisted-pair dalam konteks proteksi lonjakan dan ketahanan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kaidah pembumian perisai kabel satu titik untuk menolak medan listrik dan magnet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perisai kabel (shielding) dan twisted-pair.</li><li>Langkah kerja verifikasi: gunakan twisted-pair berpelindung untuk semua sinyal analog.</li><li>Pencegahan kekeliruan praktis terkait: membumikan perisai kabel analog di kedua ujung secara langsung pada instalasi beda potensial tanah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel terpilin (twisted-pair) membatalkan kopling induktif karena luas loop tiap pilinan saling berlawanan arah, sedangkan perisai foil/kepang membuang kopling kapasitif ke ground bila dibumikan pada satu ujung saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan twisted-pair berpelindung untuk semua sinyal analog; 2. Hubungkan perisai ke earth panel kontrol (satu titik) dan isolasi ujung sensor; 3. Jaga panjang kuncir (pigtail) sesingkat mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membumikan perisai pada kedua ujung saat beda potensial tanah $2\,\text{V}$ AC memicu arus sirkulasi perisai yang justru menginduksi derau $50\,\text{Hz}$ ke kawat sinyal. Latihan: mengapa kedua ujung perisai kadang tetap dibumikan lewat kapasitor kecil untuk frekuensi RF tinggi? Kunci singkat: menahan arus loop DC/$50\,\text{Hz}$ sambil membuang interferensi RF ke tanah.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaidah pembumian perisai sinyal analog frekuensi rendah hingga menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perlindungan salah pasang polaritas pada loop 4–20 mA</em>, subbab ini menjadi fondasi langsung untuk <em>Ferrite bead dan penyaring LC pada rel catu analog</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Membumikan perisai kabel analog di kedua ujung secara langsung pada instalasi beda potensial tanah.</p>

  </details>

  <details>
  <summary><h3>E. Ferrite bead dan penyaring LC pada rel catu analog</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau ferrite bead dan penyaring lc pada rel catu analog dalam konteks proteksi lonjakan dan ketahanan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meredam riak frekuensi tinggi dari catu daya switching (SMPS) sebelum masuk ke penguat presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada ferrite bead dan penyaring lc pada rel catu analog.</li><li>Langkah kerja verifikasi: tempatkan kapasitor decoupling sedekat mungkin dengan pin VCC op-amp/ADC.</li><li>Pencegahan kekeliruan praktis terkait: menarik kabel catu motor stepper dan rel referensi ADC dari titik regulator yang sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi ferrite bead seri dan kapasitor decoupling $100\,\text{nF}+10\,\mu\text{F}$ membentuk filter lolos-rendah yang memblokir riak pensaklaran ratusan kilohertz hingga megahertz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan kapasitor decoupling sedekat mungkin dengan pin VCC op-amp/ADC; 2. Pisahkan jalur analog (AVCC) dan digital (DVCC) lewat ferrite bead; 3. Gunakan regulator LDO rendah derau untuk tahap analog.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SMPS $24\,\text{V}$ beriak $50\,\text{mV}_{\text{pp}}$ pada $100\,\text{kHz}$ yang masuk ke LDO ber-PSRR $60\,\text{dB}$ (faktor $1000$) turun menjadi $50\,\mu\text{V}_{\text{pp}}$. Latihan: jika PSRR hanya $40\,\text{dB}$ (faktor $100$), berapa riak yang lolos? Kunci singkat: $0{,}5\,\text{mV}_{\text{pp}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kebersihan catu daya papan pengkondisi sinyal analog.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perisai kabel (shielding) dan twisted-pair</em>, subbab ini menjadi fondasi langsung untuk <em>Mekanisme terbentuknya ground loop antar gedung atau panel</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kabel catu motor stepper dan rel referensi ADC dari titik regulator yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Isolasi galvanik dan eliminasi ground loop</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Isolasi galvanik dan eliminasi ground loop secara sistematis melalui: Mekanisme terbentuknya ground loop antar gedung atau panel, Teknologi isolasi optik, magnetik, dan kapasitif, Isolator loop 4–20 mA pasif vs aktif, Penghalang keamanan intrinsik (IS barrier) pengantar, Pengukuran tegangan mengambang dengan catu daya terisolasi. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Mekanisme terbentuknya ground loop antar gedung atau panel</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau mekanisme terbentuknya ground loop antar gedung atau panel dalam konteks isolasi galvanik dan eliminasi ground loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana beda potensial tanah menimbulkan arus parasitik dan pergeseran pembacaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada mekanisme terbentuknya ground loop antar gedung atau panel.</li><li>Langkah kerja verifikasi: ukur tegangan AC/DC antara ground panel A dan B.</li><li>Pencegahan kekeliruan praktis terkait: menaikkan penguatan filter perangkat lunak untuk menutupi pergeseran DC akibat ground loop.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sensor terbumi di titik A dan PLC terbumi di titik B dengan beda potensial $\Delta V_{\text{gnd}}$, arus loop $I=\Delta V_{\text{gnd}}/R_{\text{jalur}}$ mengalir di kabel sinyal dan menambahkan tegangan error langsung ke pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tegangan AC/DC antara ground panel A dan B; 2. Telusuri titik pembumian ganda; 3. Putus jalur arus loop menggunakan isolator sinyal galvanik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beda potensial tanah $1\,\text{V}$ AC yang menghasilkan arus $4\,\text{mA}$ di atas loop arus merusak skala pengukuran sebesar $25\%$ penuh. Latihan: apakah resistor shunt mampu menghentikan arus ground loop? Kunci singkat: tidak, hanya isolator galvanik atau pemutusan ground ganda.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis dan eliminasi ground loop pada instalasi pabrik multi-panel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ferrite bead dan penyaring LC pada rel catu analog</em>, subbab ini menjadi fondasi langsung untuk <em>Teknologi isolasi optik, magnetik, dan kapasitif</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan filter perangkat lunak untuk menutupi pergeseran DC akibat ground loop.</p>

  </details>

  <details>
  <summary><h3>B. Teknologi isolasi optik, magnetik, dan kapasitif</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau teknologi isolasi optik, magnetik, dan kapasitif dalam konteks isolasi galvanik dan eliminasi ground loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga teknologi penghalang isolasi galvanik pada modul pengkondisi sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada teknologi isolasi optik, magnetik, dan kapasitif.</li><li>Langkah kerja verifikasi: tentukan rating tegangan isolasi kontinu dan uji (mis. $1500\text{–}3750\,\text{V}_{\text{rms}}$).</li><li>Pencegahan kekeliruan praktis terkait: memakai optocoupler digital murah untuk meloloskan sinyal analog 4–20 mA tanpa rangkaian linearisasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isolator optik (optocoupler) baik untuk sinyal digital namun non-linear untuk analog tanpa kompensasi; isolator magnetik (transformator/iCoupler) dan kapasitif menawarkan linearitas tinggi, ukuran ringkas, dan laju data cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rating tegangan isolasi kontinu dan uji (mis. $1500\text{–}3750\,\text{V}_{\text{rms}}$); 2. Cek CMTI (common-mode transient immunity); 3. Pilih tipe per kanal atau per grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: isolator analog 4–20 mA berating $2500\,\text{V}_{\text{rms}}$ melindungi kartu AI PLC dari lonjakan potensial tanah mesin las atau VFD. Latihan: sebutkan perbedaan isolasi channel-to-channel vs group-isolated; kunci singkat: channel-to-channel memisahkan tiap sensor, sedangkan group-isolated masih berbagi ground antar kanal sekelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Seleksi teknologi isolator industri; desain keselamatan medis tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mekanisme terbentuknya ground loop antar gedung atau panel</em>, subbab ini menjadi fondasi langsung untuk <em>Isolator loop 4–20 mA pasif vs aktif</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai optocoupler digital murah untuk meloloskan sinyal analog 4–20 mA tanpa rangkaian linearisasi.</p>

  </details>

  <details>
  <summary><h3>C. Isolator loop 4–20 mA pasif vs aktif</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau isolator loop 4–20 ma pasif vs aktif dalam konteks isolasi galvanik dan eliminasi ground loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih loop isolator pasif (tanpa catu tambahan) atau isolator aktif yang sekaligus menyuplai transmitter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada isolator loop 4–20 ma pasif vs aktif.</li><li>Langkah kerja verifikasi: cek apakah tersedia catu daya $24\,\text{V}$ di panel.</li><li>Pencegahan kekeliruan praktis terkait: memasang isolator pasif seri pada loop yang sudah mendekati batas $R_{\text{load,max}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop isolator pasif mengambil daya dari sinyal $4\text{–}20\,\text{mA}$ (menambah jatuh tegangan $\approx 2\text{–}3\,\text{V}$), sedangkan isolator aktif memakai catu $24\,\text{V}$ eksternal dan mampu memisahkan dua beban sekaligus (signal splitter).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah tersedia catu daya $24\,\text{V}$ di panel; 2. Pastikan sisa anggaran tegangan loop mencukupi bila memilih isolator pasif; 3. Pilih splitter aktif bila satu sensor harus menuju PLC dan indikator lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: isolator pasif dengan jatuh tegangan $2{,}5\,\text{V}$ setara tambahan beban $125\,\Omega$ pada arus $20\,\text{mA}$. Latihan: jika anggaran sisa hanya $80\,\Omega$, bolehkah memakai isolator pasif tersebut? Kunci singkat: tidak, akan memicu saturasi loop di bawah $20\,\text{mA}$; gunakan isolator aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi isolator pada panel kontrol proses.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Teknologi isolasi optik, magnetik, dan kapasitif</em>, subbab ini menjadi fondasi langsung untuk <em>Penghalang keamanan intrinsik (IS barrier) pengantar</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang isolator pasif seri pada loop yang sudah mendekati batas $R_{\text{load,max}}$.</p>

  </details>

  <details>
  <summary><h3>D. Penghalang keamanan intrinsik (IS barrier) pengantar</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau penghalang keamanan intrinsik (is barrier) pengantar dalam konteks isolasi galvanik dan eliminasi ground loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran dasar penghalang Zener dan isolator galvanik IS di area berbahaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada penghalang keamanan intrinsik (is barrier) pengantar.</li><li>Langkah kerja verifikasi: periksa parameter entitas ($U_o, I_o, P_o$ terhadap $U_i, I_i, P_i$).</li><li>Pencegahan kekeliruan praktis terkait: lupa memasukkan resistansi internal penghalang IS saat menghitung tegangan suplai loop.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghalang Zener membatasi tegangan dan arus ke area berbahaya namun membutuhkan pembumian aman khusus ($<1\,\Omega$); isolator IS menggabungkan pembatasan energi sekaligus isolasi galvanik tanpa syarat ground kaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa parameter entitas ($U_o, I_o, P_o$ terhadap $U_i, I_i, P_i$); 2. Pastikan kapasitansi dan induktansi kabel di bawah $C_o, L_o$; 3. Masukkan resistansi penghalang ($250\text{–}350\,\Omega$) ke anggaran beban loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada loop dengan penghalang IS ber-resistansi $300\,\Omega$ dan kartu AI $250\,\Omega$, beban total sudah mencapai $550\,\Omega$ sebelum menghitung kabel. Latihan: berapa jatuh tegangan di penghalang $300\,\Omega$ pada $20\,\text{mA}$? Kunci singkat: $6{,}0\,\text{V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar batas beban elektrikal IS; sertifikasi penuh ATEX/IECEx di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Isolator loop 4–20 mA pasif vs aktif</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran tegangan mengambang dengan catu daya terisolasi</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan resistansi internal penghalang IS saat menghitung tegangan suplai loop.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran tegangan mengambang dengan catu daya terisolasi</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengukuran tegangan mengambang dengan catu daya terisolasi dalam konteks isolasi galvanik dan eliminasi ground loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan konverter DC-DC terisolasi untuk mencatu penguat sisi sensor lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengukuran tegangan mengambang dengan catu daya terisolasi.</li><li>Langkah kerja verifikasi: tentukan tegangan isolasi kerja kontinu $\ge V_{\text{cm,max}}$.</li><li>Pencegahan kekeliruan praktis terkait: menyatukan ground sekunder dan primer isolator pada satu jalur tembaga PCB.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengukur sinyal mengambang di potensial DC tinggi (mis. shunt arus sisi atas $48\,\text{V}$), sisi depan analog (In-Amp + ADC) dicatu DC-DC terisolasi lalu datanya dikirim ke mikrokontroler melalui isolator digital SPI/I2C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tegangan isolasi kerja kontinu $\ge V_{\text{cm,max}}$; 2. Pilih DC-DC terisolasi berkapasitansi kopling rendah ($<20\,\text{pF}$); 3. Tambahkan filter pasca-DC-DC untuk menekan riak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan digitalisasi SPI melintasi isolator $3\,\text{kV}$ jauh lebih mudah dan linier daripada mengisolasi sinyal analog milivolt. Latihan: mengapa kapasitansi kopling rendah penting pada isolasi? Kunci singkat: mengurangi arus bocor frekuensi tinggi ($I=C\,dV/dt$) lintas penghalang.</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi isolasi sisi digital versus sisi analog.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penghalang keamanan intrinsik (IS barrier) pengantar</em>, subbab ini menjadi fondasi langsung untuk <em>Konstanta waktu dan respon tangga rantai sinyal</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 7 (Shielding, Grounding &amp; Isolation). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan ground sekunder dan primer isolator pada satu jalur tembaga PCB.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengukuran respon dinamik dan kesalahan terukur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengukuran respon dinamik dan kesalahan terukur secara sistematis melalui: Konstanta waktu dan respon tangga rantai sinyal, Anggaran kesalahan RSS vs penjumlahan terburuk, Pengaruh drift suhu pada seluruh komponen analog, Analisis derau termal Johnson-Nyquist, Teknik averaging dan penyaringan digital ringan. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Konstanta waktu dan respon tangga rantai sinyal</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau konstanta waktu dan respon tangga rantai sinyal dalam konteks pengukuran respon dinamik dan kesalahan terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keterlambatan waktu pengukuran akibat gabungan konstanta waktu sensor dan filter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada konstanta waktu dan respon tangga rantai sinyal.</li><li>Langkah kerja verifikasi: identifikasi konstanta waktu sensor termal/tekanan $\tau_s$ dan filter $\tau_f$.</li><li>Pencegahan kekeliruan praktis terkait: memasang filter berat ($f_c=0{,}1\,\text{Hz}$) pada sensor tekanan katup kontrol cepat sehingga loop kendali berosilasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem orde satu berkonstanta waktu $\tau$, respon tangga mencapai $63{,}2\%$ pada $1\tau$, $95\%$ pada $3\tau$, dan $99{,}3\%$ pada $5\tau$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi konstanta waktu sensor termal/tekanan $\tau_s$ dan filter $\tau_f$; 2. Estimasi total settling $t_{99\%}\approx 5\sqrt{\tau_s^2+\tau_f^2}$ (atau jumlah langsung untuk sistem seri lambat); 3. Sesuaikan laju kontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: filter lolos-rendah dengan $f_c=10\,\text{Hz}$ memiliki $\tau=1/(2\pi\times 10)\approx 15{,}9\,\text{ms}$, sehingga waktu settling $99\%$ sekitar $5\tau\approx 80\,\text{ms}$. Latihan: berapa $\tau$ untuk filter $f_c=1\,\text{Hz}$? Kunci singkat: $\approx 159\,\text{ms}$ (settling $99\%\approx 0{,}8\,\text{s}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Respon transien orde satu; sistem berresonansi dibahas pada instrumen akselerometer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran tegangan mengambang dengan catu daya terisolasi</em>, subbab ini menjadi fondasi langsung untuk <em>Anggaran kesalahan RSS vs penjumlahan terburuk</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 1 (Signals, Sensors, and Signal Conditioning). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang filter berat ($f_c=0{,}1\,\text{Hz}$) pada sensor tekanan katup kontrol cepat sehingga loop kendali berosilasi.</p>

  </details>

  <details>
  <summary><h3>B. Anggaran kesalahan RSS vs penjumlahan terburuk</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau anggaran kesalahan rss vs penjumlahan terburuk dalam konteks pengukuran respon dinamik dan kesalahan terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan estimasi ketidakpastian statistik (RSS) dari batas kasus terburuk (worst-case).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada anggaran kesalahan rss vs penjumlahan terburuk.</li><li>Langkah kerja verifikasi: pisahkan kesalahan sistematik (bias tetap) dari kesalahan acak.</li><li>Pencegahan kekeliruan praktis terkait: menjumlahkan error dalam satuan berbeda (mV, Ω, dan %) tanpa konversi seragam terlebih dahulu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan worst-case menghitung $e_{\text{wc}}=\sum|e_i|$ (konservatif), sedangkan RSS menghitung $e_{\text{rss}}=\sqrt{\sum e_i^2}$ untuk sumber kesalahan acak yang saling independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan kesalahan sistematik (bias tetap) dari kesalahan acak; 2. Konversikan seluruh error ke satuan persen skala penuh ($\%\,\text{FS}$); 3. Laporkan baik $e_{\text{rss}}$ maupun $e_{\text{wc}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga blok dengan error masing-masing $0{,}2\%$, $0{,}15\%$, dan $0{,}1\%$ memberi $e_{\text{wc}}=0{,}45\%$ dan $e_{\text{rss}}=\sqrt{0{,}04+0{,}0225+0{,}01}\approx 0{,}27\%$. Latihan: hitung $e_{\text{rss}}$ untuk dua error $0{,}3\%$ dan $0{,}4\%$; kunci singkat: $0{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Propagasi kesalahan dasar; evaluasi ketidakpastian penuh GUM (ISO/IEC Guide 98-3) di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konstanta waktu dan respon tangga rantai sinyal</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh drift suhu pada seluruh komponen analog</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 1 (Signals, Sensors, and Signal Conditioning). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan error dalam satuan berbeda (mV, Ω, dan %) tanpa konversi seragam terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh drift suhu pada seluruh komponen analog</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengaruh drift suhu pada seluruh komponen analog dalam konteks pengukuran respon dinamik dan kesalahan terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran total sistem akibat perubahan suhu lingkungan panel kontrol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengaruh drift suhu pada seluruh komponen analog.</li><li>Langkah kerja verifikasi: tentukan suhu maksimum dan minimum panel.</li><li>Pencegahan kekeliruan praktis terkait: mengkalibrasi sistem di ruang AC $22\,^\circ\text{C}$ tanpa memverifikasi drift di panel pabrik $55\,^\circ\text{C}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen memiliki koefisien suhu (TC): shunt ($10\text{–}50\,\text{ppm/K}$), In-Amp gain/offset, dan $V_{\text{ref}}$ ($5\text{–}50\,\text{ppm/K}$); deviasi total dihitung pada selang $\Delta T = |T_{\text{kerja}}-25\,^\circ\text{C}|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan suhu maksimum dan minimum panel; 2. Kalikan masing-masing TC dengan $\Delta T$; 3. Evaluasi apakah akurasi tetap memenuhi spesifikasi pada kondisi suhu ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panel bersuhu $55\,^\circ\text{C}$ ($\Delta T=30\,\text{K}$) dengan shunt $25\,\text{ppm/K}$ dan $V_{\text{ref}}$ $30\,\text{ppm/K}$ mengalami drift gabungan RSS $\approx 39\times 30=1170\,\text{ppm}\approx 0{,}12\%$. Latihan: jika suhu turun $20\,\text{K}$ di bawah $25\,^\circ\text{C}$, berapa drift dari $V_{\text{ref}}$ $50\,\text{ppm/K}$? Kunci singkat: $1000\,\text{ppm}=0{,}10\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis drift suhu statis panel kontrol industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Anggaran kesalahan RSS vs penjumlahan terburuk</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis derau termal Johnson-Nyquist</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkalibrasi sistem di ruang AC $22\,^\circ\text{C}$ tanpa memverifikasi drift di panel pabrik $55\,^\circ\text{C}$.</p>

  </details>

  <details>
  <summary><h3>D. Analisis derau termal Johnson-Nyquist</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau analisis derau termal johnson-nyquist dalam konteks pengukuran respon dinamik dan kesalahan terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lantai derau termal resistor untuk mengetahui batas sensitivitas penguat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada analisis derau termal johnson-nyquist.</li><li>Langkah kerja verifikasi: hitung $R_{\text{eq}}$ sumber.</li><li>Pencegahan kekeliruan praktis terkait: memakai resistor pembagi tegangan bernilai megaohm pada rangkaian berkecepatan tinggi berderau rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan derau termal RMS dari resistansi $R$ pada suhu absolut $T$ (Kelvin) dan bandwidth $B$ (Hz) adalah $v_n = \sqrt{4 k_B T R B}$ dengan $k_B=1{,}38\times 10^{-23}\,\text{J/K}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R_{\text{eq}}$ sumber; 2. Tentukan bandwidth derau efektif ENB ($\approx 1{,}57 f_c$ untuk RC orde satu); 3. Bandingkan $v_n$ dengan nilai $1\,\text{LSB}$ ADC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resistor $10\,\text{k}\Omega$ pada $300\,\text{K}$ dalam bandwidth $10\,\text{kHz}$ memberi $v_n\approx \sqrt{4(1{,}38\times 10^{-23})(300)(10^4)(10^4)}\approx 1{,}29\,\mu\text{V}_{\text{rms}}$. Latihan: bila bandwidth dipersempit menjadi $100\,\text{Hz}$ (faktor $1/100$), menjadi berapa $v_n$? Kunci singkat: turun $1/10\times$ menjadi $\approx 0{,}129\,\mu\text{V}_{\text{rms}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Lantai derau termal dasar untuk pengkondisian sensor milivolt.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh drift suhu pada seluruh komponen analog</em>, subbab ini menjadi fondasi langsung untuk <em>Teknik averaging dan penyaringan digital ringan</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 1 (Signals, Sensors, and Signal Conditioning). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor pembagi tegangan bernilai megaohm pada rangkaian berkecepatan tinggi berderau rendah.</p>

  </details>

  <details>
  <summary><h3>E. Teknik averaging dan penyaringan digital ringan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau teknik averaging dan penyaringan digital ringan dalam konteks pengukuran respon dinamik dan kesalahan terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan derau acak putih secara perangkat lunak tanpa merusak respon proses.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada teknik averaging dan penyaringan digital ringan.</li><li>Langkah kerja verifikasi: pastikan derau dominan bersifat acak (bukan bias atau interferensi periodik).</li><li>Pencegahan kekeliruan praktis terkait: mengharapkan averaging dapat menghilangkan kesalahan offset atau aliasing yang sudah terjadi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Merata-ratakan $M$ sampel independen yang mengandung derau acak tak berkorelasi menurunkan simpangan baku derau sebesar faktor $1/\sqrt{M}$, setara peningkatan SNR sebesar $10\log_{10}(M)\,\text{dB}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan derau dominan bersifat acak (bukan bias atau interferensi periodik); 2. Pilih $M$ sehingga total waktu akuisisi masih di bawah batas respon kontrol; 3. Hindari median filter pada sinyal sinus cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: merata-ratakan $16$ sampel menurunkan derau RMS sebesar $1/\sqrt{16}=1/4$ (menambah SNR $12\,\text{dB}$ atau sekitar $2\,\text{bit}$ efektif). Latihan: berapa sampel yang diperlukan untuk menurunkan derau acak menjadi $1/10$-nya? Kunci singkat: $M=10^2=100$ sampel.</p>

  <h4>Batas Cakupan</h4>
  <p>Oversampling & averaging dasar; perancangan filter FIR/IIR lengkap di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis derau termal Johnson-Nyquist</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan front-end PLC AI, DAQ USB/Ethernet, dan MCU</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 1 (Signals, Sensors, and Signal Conditioning). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan averaging dapat menghilangkan kesalahan offset atau aliasing yang sudah terjadi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Akuisisi data berbasis PC, PLC, dan mikrokontroler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Akuisisi data berbasis PC, PLC, dan mikrokontroler secara sistematis melalui: Perbandingan front-end PLC AI, DAQ USB/Ethernet, dan MCU, Buffer DMA, interrupt, dan pencegahan data hilang, Pencatatan timestamp dan sinkronisasi waktu, Format penyimpanan data, metadata, dan auditabilitas, Verifikasi akhir commissioning sistem akuisisi. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Perbandingan front-end PLC AI, DAQ USB/Ethernet, dan MCU</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perbandingan front-end plc ai, daq usb/ethernet, dan mcu dalam konteks akuisisi data berbasis pc, plc, dan mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih platform akuisisi data yang sepadan dengan kebutuhan akurasi, kecepatan, dan ketahanan lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perbandingan front-end plc ai, daq usb/ethernet, dan mcu.</li><li>Langkah kerja verifikasi: tetapkan laju sampling, jumlah kanal, dan kelas lingkungan.</li><li>Pencegahan kekeliruan praktis terkait: memakai ADC 10-bit mikrokontroler tanpa filter/isolasi untuk menggantikan kartu AI pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kartu AI PLC unggul dalam isolasi, diagnostik NE 43, dan keandalan $24/7$; DAQ khusus unggul pada laju sampling tinggi dan sinkronisasi; ADC mikrokontroler hemat biaya untuk sistem tertanam namun menuntut perancangan front-end analog mandiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan laju sampling, jumlah kanal, dan kelas lingkungan; 2. Bandingkan total biaya rekayasa front-end; 3. Pilih platform yang memenuhi standar keselamatan dan kemudahan perawatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemantauan getaran bantalan $20\,\text{kSPS}$ memerlukan modul DAQ IEPE khusus, bukan kartu AI PLC standar yang berkecepatan $5\text{–}100\,\text{SPS}$. Latihan: mana platform paling praktis untuk $8$ loop $4\text{–}20\,\text{mA}$ di lantai pabrik? Kunci singkat: kartu AI PLC industri.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria pemilihan arsitektur akuisisi data lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Teknik averaging dan penyaringan digital ringan</em>, subbab ini menjadi fondasi langsung untuk <em>Buffer DMA, interrupt, dan pencegahan data hilang</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ADC 10-bit mikrokontroler tanpa filter/isolasi untuk menggantikan kartu AI pabrik.</p>

  </details>

  <details>
  <summary><h3>B. Buffer DMA, interrupt, dan pencegahan data hilang</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau buffer dma, interrupt, dan pencegahan data hilang dalam konteks akuisisi data berbasis pc, plc, dan mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kelangsungan perekaman data berkecepatan tinggi tanpa membebani CPU.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada buffer dma, interrupt, dan pencegahan data hilang.</li><li>Langkah kerja verifikasi: hitung laju data byte/detik $= f_s \times M \times \text{byte/sampel}$.</li><li>Pencegahan kekeliruan praktis terkait: membaca ADC satu per satu di dalam loop polling utama yang diselingi penulisan file SD card.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan Direct Memory Access (DMA) dengan double-buffer (ping-pong buffer) memungkinkan sampel ADC langsung ditulis ke memori sementara CPU memproses blok sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung laju data byte/detik $= f_s \times M \times \text{byte/sampel}$; 2. Tetapkan ukuran buffer agar cukup menampung latensi tulis disk/jaringan; 3. Pasang penghitung overrun untuk deteksi kehilangan sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $4$ kanal, $10\,\text{kSPS}$, $2$ byte/sampel menghasilkan $80\,\text{kB/detik}$; buffer $16\,\text{kB}$ penuh setiap $200\,\text{ms}$. Latihan: bila latensi sistem operasi sesekali $500\,\text{ms}$, ukuran buffer aman minimalnya berapa? Kunci singkat: minimal $40\,\text{kB}$ (disarankan $\ge 80\,\text{kB}$ untuk margin).</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen aliran data kontinu akuisisi real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan front-end PLC AI, DAQ USB/Ethernet, dan MCU</em>, subbab ini menjadi fondasi langsung untuk <em>Pencatatan timestamp dan sinkronisasi waktu</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca ADC satu per satu di dalam loop polling utama yang diselingi penulisan file SD card.</p>

  </details>

  <details>
  <summary><h3>C. Pencatatan timestamp dan sinkronisasi waktu</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pencatatan timestamp dan sinkronisasi waktu dalam konteks akuisisi data berbasis pc, plc, dan mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan keselarasan cap waktu (timestamp) saat menggabungkan data dari beberapa modul akuisisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pencatatan timestamp dan sinkronisasi waktu.</li><li>Langkah kerja verifikasi: pisahkan clock sampling (stabilitas tinggi) dari clock dinding sistem.</li><li>Pencegahan kekeliruan praktis terkait: memanggil waktu sistem komputer saat data selesai di-flush ke disk alih-alih saat cuplikan diambil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekaman multi-perangkat memerlukan referensi waktu bersama (trigger perangkat keras, PTP/IEEE 1588, atau NTP untuk laju lambat) agar korelasi sebab-akibat antar peristiwa akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan clock sampling (stabilitas tinggi) dari clock dinding sistem; 2. Simpan timestamp awal dan indeks sampel untuk menghindari drift kumulatif; 3. Catat zona waktu dalam format ISO-8601 UTC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua perangkat pencatat yang memiliki deviasi kristal $20\,\text{ppm}$ dapat saling bergeser $1{,}73\,\text{detik}$ dalam $24\,\text{jam}$ tanpa sinkronisasi. Latihan: berapa detik drift dalam $1\,\text{jam}$ ($3600\,\text{s}$) untuk kristal $50\,\text{ppm}$? Kunci singkat: $3600\times 50\times 10^{-6}=0{,}18\,\text{s}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sinkronisasi waktu akuisisi data terdistribusi tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Buffer DMA, interrupt, dan pencegahan data hilang</em>, subbab ini menjadi fondasi langsung untuk <em>Format penyimpanan data, metadata, dan auditabilitas</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil waktu sistem komputer saat data selesai di-flush ke disk alih-alih saat cuplikan diambil.</p>

  </details>

  <details>
  <summary><h3>D. Format penyimpanan data, metadata, dan auditabilitas</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau format penyimpanan data, metadata, dan auditabilitas dalam konteks akuisisi data berbasis pc, plc, dan mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun berkas data pengukuran yang lengkap dengan metadata kalibrasi agar dapat diaudit ulang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada format penyimpanan data, metadata, dan auditabilitas.</li><li>Langkah kerja verifikasi: pilih format efisien (CSV untuk uji singkat, HDF5/Parquet/TDMS untuk volume besar).</li><li>Pencegahan kekeliruan praktis terkait: menyimpan deretan kode mentah ADC tanpa mencatat skala, $V_{\text{ref}}$, atau tanggal kalibrasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap berkas rekaman wajib menyimpan satuan teknik, laju sampling, nilai penguatan, tanggal kalibrasi terakhir, dan penanda status fault (mis. NaN untuk NAMUR NE 43 $\le 3{,}6\,\text{mA}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih format efisien (CSV untuk uji singkat, HDF5/Parquet/TDMS untuk volume besar); 2. Sertakan header metadata tetap; 3. Gunakan nilai penanda khusus untuk data gagal agar tidak mengacaukan rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menuliskan angka $0{,}0$ saat sensor putus akan menarik rata-rata suhu harian turun tajam; menuliskan penanda NaN/fault menjaga validitas statistik. Latihan: berapa ukuran kasar file biner 16-bit untuk $1$ kanal $1\,\text{kSPS}$ selama $1\,\text{jam}$? Kunci singkat: $2\times 1000\times 3600=7{,}2\,\text{MB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik manajemen data rekayasa pengukuran lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pencatatan timestamp dan sinkronisasi waktu</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi akhir commissioning sistem akuisisi</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan deretan kode mentah ADC tanpa mencatat skala, $V_{\text{ref}}$, atau tanggal kalibrasi.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi akhir commissioning sistem akuisisi</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau verifikasi akhir commissioning sistem akuisisi dalam konteks akuisisi data berbasis pc, plc, dan mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa uji terima lapangan (SAT) sebelum data dipakai untuk keputusan produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada verifikasi akhir commissioning sistem akuisisi.</li><li>Langkah kerja verifikasi: uji kanal saat panel dingin/diam.</li><li>Pencegahan kekeliruan praktis terkait: hanya melakukan uji fungsi loop di meja laboratorium tanpa menguji ulang saat beban industri aktif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi SAT mencakup uji polaritas, uji simulasi sinyal $4/12/20\,\text{mA}$, uji gangguan kabel putus, uji isolasi, serta uji beban derau dengan seluruh motor dan inverter beroperasi penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kanal saat panel dingin/diam; 2. Ulangi pembacaan ketika beban listrik pabrik (VFD/heater) aktif penuh; 3. Bandingkan standar deviasi derau terhadap anggaran kesalahan sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lonjakan standar deviasi bacaan dari $0{,}02\%$ saat diam menjadi $0{,}8\%$ saat VFD aktif langsung mengungkap kopling EMI yang tersembunyi. Latihan: sebut satu uji wajib sebelum menutup berita acara SAT loop $4\text{–}20\,\text{mA}$; kunci singkat: uji cabut kabel untuk memverifikasi alarm fault aktif di HMI/SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar uji terima sistem pengukuran lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Format penyimpanan data, metadata, dan auditabilitas</em>, subbab ini menjadi fondasi langsung untuk <em>Studi hitung loop tekanan jarak 350 m</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan uji fungsi loop di meja laboratorium tanpa menguji ulang saat beban industri aktif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan perancangan dan perhitungan loop</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan perancangan dan perhitungan loop secara sistematis melalui: Studi hitung loop tekanan jarak 350 m, Latihan penskalaan ADC 16-bit untuk transmitter 4–20 mA, Latihan memilih filter anti-aliasing untuk sensor getaran, Latihan penguatan In-Amp untuk load cell 2 mV/V, Latihan mendiagnosis kesalahan loop dari gejala lapangan. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Studi hitung loop tekanan jarak 350 m</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau studi hitung loop tekanan jarak 350 m dalam konteks latihan perancangan dan perhitungan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan perhitungan lengkap anggaran tegangan dan beban untuk kabel transmisi panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada studi hitung loop tekanan jarak 350 m.</li><li>Langkah kerja verifikasi: hitung $R_{\text{kabel}}$ dari tabel AWG/mm².</li><li>Pencegahan kekeliruan praktis terkait: lupa faktor $2$ (jalur pergi dan pulang) ketika menghitung resistansi kabel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi kabel tembaga pergi-pulang dihitung dari $R_{\text{kabel}} = 2 \cdot L \cdot r_{\Omega/\text{m}}$ dan dijumlahkan bersama beban kartu AI dan penghalang isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R_{\text{kabel}}$ dari tabel AWG/mm²; 2. Jumlahkan $R_{\text{tot}}$; 3. Cek $V_{\text{tx}}=V_{\text{sup}}-I_{\max}R_{\text{tot}}\ge V_{\text{tx,min}}$ pada $I_{\max}=21{,}6\,\text{mA}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel $0{,}5\,\text{mm}^2$ ($36\,\Omega/\text{km}$) sepanjang $350\,\text{m}$ memiliki $R_{\text{kabel}}=2\times 0{,}35\times 36=25{,}2\,\Omega$. Dengan shunt $250\,\Omega$, $R_{\text{tot}}=275{,}2\,\Omega$; pada $24\,\text{V}$ dan $20\,\text{mA}$, $V_{\text{tx}}=24-5{,}5=18{,}5\,\text{V}$ (aman). Latihan: hitung $V_{\text{tx}}$ jika ada tambahan isolator pasif $2{,}5\,\text{V}$ dan penghalang $300\,\Omega$; kunci singkat: $24-2{,}5-0{,}02\times 575{,}2=10{,}0\,\text{V}$ (berisiko saturasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan terhitung instalasi kabel panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi akhir commissioning sistem akuisisi</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan penskalaan ADC 16-bit untuk transmitter 4–20 mA</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $2$ (jalur pergi dan pulang) ketika menghitung resistansi kabel.</p>

  </details>

  <details>
  <summary><h3>B. Latihan penskalaan ADC 16-bit untuk transmitter 4–20 mA</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau latihan penskalaan adc 16-bit untuk transmitter 4–20 ma dalam konteks latihan perancangan dan perhitungan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kode biner ADC menjadi nilai satuan teknik secara tepat dan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada latihan penskalaan adc 16-bit untuk transmitter 4–20 ma.</li><li>Langkah kerja verifikasi: hitung kode digital pada $4\,\text{mA}$ ($D_{\min}$) dan $20\,\text{mA}$ ($D_{\max}$).</li><li>Pencegahan kekeliruan praktis terkait: memilih shunt $250\,\Omega$ untuk ADC $5\,\text{V}$ sehingga arus NE 43 $21\,\text{mA}$ ($5{,}25\,\text{V}$) mengalami saturasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode ADC untuk arus $I$ melalui shunt $R$ dengan referensi $V_{\text{ref}}$ adalah $D = \frac{I\cdot R}{V_{\text{ref}}}\cdot (2^N-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kode digital pada $4\,\text{mA}$ ($D_{\min}$) dan $20\,\text{mA}$ ($D_{\max}$); 2. Pastikan $D_{\max}\le 2^N-1$ termasuk untuk batas NE 43 ($21{,}5\,\text{mA}$); 3. Rumuskan fungsi skala linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: shunt $200\,\Omega$ memberi $0{,}8\text{–}4{,}0\,\text{V}$ pada ADC 16-bit ber-$V_{\text{ref}}=5\,\text{V}$: $D_{\min}=0{,}8/5\times 65535\approx 10486$ dan $D_{\max}=4{,}0/5\times 65535=52428$. Latihan: pada $21{,}5\,\text{mA}$, berapa tegangan shuntnya? Kunci singkat: $4{,}3\,\text{V}$ (masih di bawah $5\,\text{V}$ tanpa clipping).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan digital-analog tanpa pemotongan batas NE 43.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Studi hitung loop tekanan jarak 350 m</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan memilih filter anti-aliasing untuk sensor getaran</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih shunt $250\,\Omega$ untuk ADC $5\,\text{V}$ sehingga arus NE 43 $21\,\text{mA}$ ($5{,}25\,\text{V}$) mengalami saturasi.</p>

  </details>

  <details>
  <summary><h3>C. Latihan memilih filter anti-aliasing untuk sensor getaran</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau latihan memilih filter anti-aliasing untuk sensor getaran dalam konteks latihan perancangan dan perhitungan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan frekuensi potong, orde filter, dan laju sampling sistem pemantauan getaran mesin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada latihan memilih filter anti-aliasing untuk sensor getaran.</li><li>Langkah kerja verifikasi: tetapkan frekuensi sinyal tertinggi $f_{\max}$.</li><li>Pencegahan kekeliruan praktis terkait: memakai filter orde satu untuk pemantauan getaran frekuensi tinggi beresolusi 16-bit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi orde filter $n$ dan frekuensi potong $f_c$ dipilih agar redaman pada $f_s/2$ memenuhi $-20n\log_{10}((f_s/2)/f_c)\le -\text{SNR}_{\text{target}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan frekuensi sinyal tertinggi $f_{\max}$; 2. Pilih target redaman alias (mis. $-60\,\text{dB}$); 3. Hitung $f_s$ minimum untuk filter orde dua vs orde empat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal getaran hingga $1\,\text{kHz}$ dengan filter Butterworth orde empat ($-80\,\text{dB/dekade}$) dan $f_c=1{,}2\,\text{kHz}$ mencapai $-60\,\text{dB}$ sekitar $6{,}7\,\text{kHz}$, jadi $f_s\ge 13{,}5\,\text{kHz}$ (pilih $16\,\text{kSPS}$). Latihan: bila memakai orde dua ($-40\,\text{dB/dekade}$), berapa rasio frekuensi untuk mencapai $-60\,\text{dB}$? Kunci singkat: $10^{60/40}\approx 31{,}6\times f_c$.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain praktis anti-aliasing domain getaran mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan penskalaan ADC 16-bit untuk transmitter 4–20 mA</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan penguatan In-Amp untuk load cell 2 mV/V</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai filter orde satu untuk pemantauan getaran frekuensi tinggi beresolusi 16-bit.</p>

  </details>

  <details>
  <summary><h3>D. Latihan penguatan In-Amp untuk load cell 2 mV/V</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau latihan penguatan in-amp untuk load cell 2 mv/v dalam konteks latihan perancangan dan perhitungan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai resistor $R_G$ dan batas tegangan keluaran untuk jembatan load cell.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada latihan penguatan in-amp untuk load cell 2 mv/v.</li><li>Langkah kerja verifikasi: hitung $V_{\text{full}}$.</li><li>Pencegahan kekeliruan praktis terkait: menyetel penguatan agar $100\%$ beban tepat menyentuh batas suplai sehingga beban kejut terpotong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan keluaran maksimum $V_{\text{full}}=S\cdot V_{\text{ex}}$ diperkuat faktor $G\approx (0{,}8\,V_{\text{FS}})/V_{\text{full}}$ agar tetap memberi ruang margin over-load mekanis $20\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $V_{\text{full}}$; 2. Tentukan $G$ dengan margin $20\%$; 3. Hitung $R_G=2R_1/(G-1)$ dan pilih resistor toleransi $0{,}1\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: load cell $2\,\text{mV/V}$, $V_{\text{ex}}=5\,\text{V}$ ($V_{\text{full}}=10\,\text{mV}$), ADC $V_{\text{FS}}=5\,\text{V}$: target $4{,}0\,\text{V}$ butuh $G=400$. Jika $2R_1=50\,\text{k}\Omega$, $R_G=50000/399\approx 125{,}3\,\Omega$. Latihan: berapa tegangan keluaran pada beban $125\%$ kapasitas? Kunci singkat: $12{,}5\,\text{mV}\times 400=5{,}0\,\text{V}$ (tepat batas penuh).</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi jembatan penuh dengan In-Amp terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan memilih filter anti-aliasing untuk sensor getaran</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan mendiagnosis kesalahan loop dari gejala lapangan</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel penguatan agar $100\%$ beban tepat menyentuh batas suplai sehingga beban kejut terpotong.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mendiagnosis kesalahan loop dari gejala lapangan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau latihan mendiagnosis kesalahan loop dari gejala lapangan dalam konteks latihan perancangan dan perhitungan loop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan lima skenario gangguan nyata menggunakan pembacaan arus dan tegangan serentak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada latihan mendiagnosis kesalahan loop dari gejala lapangan.</li><li>Langkah kerja verifikasi: ukur $V_{\text{sup}}$ di panel.</li><li>Pencegahan kekeliruan praktis terkait: langsung mengganti transmitter mahal tanpa terlebih dulu memeriksa tegangan terminal dan resistansi beban.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi pengukuran $(I_{\text{loop}}, V_{\text{tx}}, V_{\text{AI}})$ secara unik memisahkan lokasi kerusakan antara catu daya, kabel, penghalang, transmitter, dan kartu AI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur $V_{\text{sup}}$ di panel; 2. Ukur arus loop $I$; 3. Ukur $V_{\text{tx}}$ di lapangan dan bandingkan dengan nilai nominal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gejala bacaan SCADA tetap di $16{,}2\,\text{mA}$ meski tekanan berubah, $V_{\text{sup}}=24\,\text{V}$, dan $V_{\text{tx}}=11{,}5\,\text{V}$ menandakan loop jenuh akibat beban seri tinggi (korosi terminal). Latihan: bila $I=0\,\text{mA}$, $V_{\text{sup}}=24\,\text{V}$, dan $V_{\text{tx}}=0\,\text{V}$, di mana letak gangguan? Kunci singkat: kabel putus antara panel dan transmitter (atau sekering/terminal terbuka).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan diagnostik praktis untuk teknisi instrumentasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan penguatan In-Amp untuk load cell 2 mV/V</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip modulasi FSK di atas sinyal 4–20 mA</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti transmitter mahal tanpa terlebih dulu memeriksa tegangan terminal dan resistansi beban.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar transmitter pintar HART</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar transmitter pintar HART secara sistematis melalui: Prinsip modulasi FSK di atas sinyal 4–20 mA, Syarat resistansi minimum dan kapasitansi kabel HART, Manfaat diagnostik dan re-ranging jarak jauh, Perbedaan HART point-to-point vs multidrop, Transisi dari analog klasik ke IO-Link dan Ethernet-APL. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Prinsip modulasi FSK di atas sinyal 4–20 mA</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau prinsip modulasi fsk di atas sinyal 4–20 ma dalam konteks pengantar transmitter pintar hart.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara sinyal digital HART ditumpangkan tanpa mengganggu nilai arus rata-rata analog.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada prinsip modulasi fsk di atas sinyal 4–20 ma.</li><li>Langkah kerja verifikasi: pastikan resistansi beban loop minimal $230\,\Omega$ (lazimnya $250\,\Omega$) agar amplitudo FSK terbaca.</li><li>Pencegahan kekeliruan praktis terkait: memasang transmitter HART pada loop berbeban total $100\,\Omega$ sehingga komunikasi digital gagal total.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HART menggunakan modulasi Bell 202 FSK beramplitudo $\pm 0{,}5\,\text{mA}$ ($1200\,\text{Hz}$ untuk bit $1$, $2200\,\text{Hz}$ untuk bit $0$) sehingga nilai rata-rata DC tetap tepat sama dengan sinyal proses $4\text{–}20\,\text{mA}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan resistansi beban loop minimal $230\,\Omega$ (lazimnya $250\,\Omega$) agar amplitudo FSK terbaca; 2. Hubungkan komunikator HART paralel di atas resistor beban; 3. Hindari filter kapasitif besar yang meredam $2200\,\text{Hz}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang sinus $\pm 0{,}5\,\text{mA}$ di atas arus $12{,}0\,\text{mA}$ memiliki rata-rata tepat $12{,}0\,\text{mA}$ sehingga kartu AI analog biasa tidak terganggu. Latihan: berapa tegangan FSK puncak-ke-puncak di atas resistor $250\,\Omega$? Kunci singkat: $1{,}0\,\text{mA}\times 250\,\Omega=250\,\text{mV}_{\text{pp}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep fisik HART saja; lanskap jaringan industri penuh dan konfigurasi DD/DTM di buku otomasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan mendiagnosis kesalahan loop dari gejala lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Syarat resistansi minimum dan kapasitansi kabel HART</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang transmitter HART pada loop berbeban total $100\,\Omega$ sehingga komunikasi digital gagal total.</p>

  </details>

  <details>
  <summary><h3>B. Syarat resistansi minimum dan kapasitansi kabel HART</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau syarat resistansi minimum dan kapasitansi kabel hart dalam konteks pengantar transmitter pintar hart.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas elektrikal beban ($230\text{–}1100\,\Omega$) dan panjang kabel agar sinyal HART tetap jernih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada syarat resistansi minimum dan kapasitansi kabel hart.</li><li>Langkah kerja verifikasi: verifikasi $R_{\text{tot}}\in[230,600]\,\Omega$ (khas suplai $24\,\text{V}$).</li><li>Pencegahan kekeliruan praktis terkait: menghubungkan komunikator HART di sisi terminal catu daya berimpedansi nol tanpa resistor beban.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol HART menuntut resistansi seri antara catu daya dan titik penyadapan minimal $230\,\Omega$ agar impedansi rendah PSU tidak menelan sinyal FSK, serta batas kapasitansi total kabel agar tidak melemahkan frekuensi $2200\,\text{Hz}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi $R_{\text{tot}}\in[230,600]\,\Omega$ (khas suplai $24\,\text{V}$); 2. Cek batas panjang kabel berdasarkan $C/m$ kabel; 3. Sisipkan resistor HART $250\,\Omega$ jika beban terlalu kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel berkapasitansi $100\,\text{pF/m}$ sepanjang $1000\,\text{m}$ memberi $100\,\text{nF}$; pada $2200\,\text{Hz}$, reaktansinya $X_C=1/(2\pi\times 2200\times 10^{-7})\approx 723\,\Omega$. Latihan: apa akibatnya bila kabel terlalu panjang? Kunci singkat: reaktansi kapasitif mengecil dan meredam amplitudo FSK.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas kelistrikan lapisan fisik HART pada loop tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip modulasi FSK di atas sinyal 4–20 mA</em>, subbab ini menjadi fondasi langsung untuk <em>Manfaat diagnostik dan re-ranging jarak jauh</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan komunikator HART di sisi terminal catu daya berimpedansi nol tanpa resistor beban.</p>

  </details>

  <details>
  <summary><h3>C. Manfaat diagnostik dan re-ranging jarak jauh</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau manfaat diagnostik dan re-ranging jarak jauh dalam konteks pengantar transmitter pintar hart.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan pembacaan variabel sekunder dan diagnostik internal transmitter pintar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada manfaat diagnostik dan re-ranging jarak jauh.</li><li>Langkah kerja verifikasi: hubungkan modem HART ke loop aktif.</li><li>Pencegahan kekeliruan praktis terkait: mengubah LRV/URV transmitter di lapangan tanpa memperbarui skala padanan di PLC/SCADA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain variabel proses utama (PV) secara analog, HART mengirim variabel sekunder (SV, TV, QV), status kesehatan elektronik, serta memungkinkan perubahan rentang (LRV/URV) dari ruang kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan modem HART ke loop aktif; 2. Baca status kesehatan dan suhu internal transmitter; 3. Lakukan trim sensor dan re-ranging tanpa melepas kabel fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transmitter tekanan diferensial mampu melapor sekaligus tekanan statis, suhu bodi, dan peringatan diafragma tersumbat. Latihan: apakah perubahan rentang LRV/URV mengubah sinyal analog $4\text{–}20\,\text{mA}$? Kunci singkat: ya, titik $4$ dan $20\,\text{mA}$ dipetakan ke nilai baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan operasional tingkat dasar; manajemen aset pabrik penuh di buku SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Syarat resistansi minimum dan kapasitansi kabel HART</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan HART point-to-point vs multidrop</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah LRV/URV transmitter di lapangan tanpa memperbarui skala padanan di PLC/SCADA.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan HART point-to-point vs multidrop</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perbedaan hart point-to-point vs multidrop dalam konteks pengantar transmitter pintar hart.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mode analog+digital point-to-point dari mode digital murni multidrop.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perbedaan hart point-to-point vs multidrop.</li><li>Langkah kerja verifikasi: tetapkan alamat $0$ untuk menjaga keluaran analog $4\text{–}20\,\text{mA}$.</li><li>Pencegahan kekeliruan praktis terkait: tidak sengaja mengubah alamat polling transmitter ke $1$ sehingga keluarannya terkunci di $4\,\text{mA}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada point-to-point (alamat $0$), arus bervariasi $4\text{–}20\,\text{mA}$ membawa PV; pada multidrop (alamat $1\text{–}63$), seluruh transmitter dikunci pada arus konstan $4\,\text{mA}$ dan komunikasi hanya lewat digital FSK.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan alamat $0$ untuk menjaga keluaran analog $4\text{–}20\,\text{mA}$; 2. Gunakan multidrop hanya untuk pemantauan non-kritis berkecepatan lambat; 3. Hitung arus total PSU $= N\times 4\,\text{mA}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $10$ transmitter dalam mode multidrop menarik arus konstan $10\times 4=40\,\text{mA}$ dari satu catu daya. Latihan: mengapa mode multidrop tak dipakai untuk loop kontrol cepat? Kunci singkat: laju polling digital HART lambat ($\approx 2$ pembacaan/detik per perangkat).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas praktis dua mode pengkabelan HART.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Manfaat diagnostik dan re-ranging jarak jauh</em>, subbab ini menjadi fondasi langsung untuk <em>Transisi dari analog klasik ke IO-Link dan Ethernet-APL</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak sengaja mengubah alamat polling transmitter ke $1$ sehingga keluarannya terkunci di $4\,\text{mA}$.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari analog klasik ke IO-Link dan Ethernet-APL</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau transisi dari analog klasik ke io-link dan ethernet-apl dalam konteks pengantar transmitter pintar hart.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan posisi historis dan masa depan sinyal $4\text{–}20\,\text{mA}$ terhadap teknologi digital modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada transisi dari analog klasik ke io-link dan ethernet-apl.</li><li>Langkah kerja verifikasi: nilai kebutuhan bandwidth dan diagnostik aplikasi.</li><li>Pencegahan kekeliruan praktis terkait: menganggap $4\text{–}20\,\text{mA}$ sudah usang sepenuhnya dan selalu memaksakan protokol digital kompleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun IO-Link (untuk sensor jarak pendek) dan Ethernet-APL (untuk industri proses) terus berkembang, $4\text{–}20\,\text{mA}$ tetap dominan karena kesederhanaan, ketahanan EMI, dan kompatibilitas lintas merek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai kebutuhan bandwidth dan diagnostik aplikasi; 2. Pertahankan $4\text{–}20\,\text{mA}$/NE 43 untuk loop proses andal jarak jauh; 3. Evaluasi migrasi digital hanya bila manfaat diagnostik sepadan dengan biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik modern kerap memakai $4\text{–}20\,\text{mA}$ untuk interlock keselamatan dan Ethernet-APL untuk instrumen kaya diagnostik. Latihan: sebut satu keunggulan utama $4\text{–}20\,\text{mA}$ dibanding protokol digital murni; kunci singkat: tahan gangguan, mudah didiagnosis cukup dengan multimeter, dan kompatibel lintas vendor.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan konteks teknologi; tidak membahas implementasi protokol digital lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan HART point-to-point vs multidrop</em>, subbab ini menjadi fondasi langsung untuk <em>Salah kaprah ground loop dan pemutusan ground pengaman</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $4\text{–}20\,\text{mA}$ sudah usang sepenuhnya dan selalu memaksakan protokol digital kompleks.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan umum pengkondisian sinyal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum pengkondisian sinyal secara sistematis melalui: Salah kaprah ground loop dan pemutusan ground pengaman, Mengira filter digital mampu memperbaiki aliasing, Menghubungkan beban berlebih ke keluaran sensor tegangan, Mengabaikan self-heating dan arus eksitasi berlebih, Mencampur standar 0–20 mA, 4–20 mA, dan tegangan. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Salah kaprah ground loop dan pemutusan ground pengaman</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau salah kaprah ground loop dan pemutusan ground pengaman dalam konteks kesalahan umum pengkondisian sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari praktik berbahaya memotong kabel ground pengaman (PE) demi menghilangkan derau sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada salah kaprah ground loop dan pemutusan ground pengaman.</li><li>Langkah kerja verifikasi: pertahankan seluruh ikatan PE sesuai standar keselamatan listrik.</li><li>Pencegahan kekeliruan praktis terkait: memotong kabel PE pada panel kontrol atau osiloskop untuk menghentikan dengung $50\,\text{Hz}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ground pengaman (PE) melindungi nyawa dari kejutan listrik dan wajib tetap terhubung; eliminasi ground loop sinyal harus dilakukan lewat isolasi galvanik atau topologi diferensial, bukan melepas PE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan seluruh ikatan PE sesuai standar keselamatan listrik; 2. Identifikasi loop pada referensi sinyal (0 V / common); 3. Pasang isolator sinyal galvanik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melepas pin ground sasis osiloskop untuk mengukur tegangan melayang adalah tindakan berbahaya yang dapat mengalirkan tegangan jala ke bodi logam. Latihan: alat apa yang aman dipakai untuk mengukur sinyal mengambang bertegangan tinggi? Kunci singkat: differential probe terisolasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan keselamatan elektrikal dan integritas sinyal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Transisi dari analog klasik ke IO-Link dan Ethernet-APL</em>, subbab ini menjadi fondasi langsung untuk <em>Mengira filter digital mampu memperbaiki aliasing</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong kabel PE pada panel kontrol atau osiloskop untuk menghentikan dengung $50\,\text{Hz}$.</p>

  </details>

  <details>
  <summary><h3>B. Mengira filter digital mampu memperbaiki aliasing</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau mengira filter digital mampu memperbaiki aliasing dalam konteks kesalahan umum pengkondisian sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lewat contoh frekuensi nyata mengapa anti-aliasing wajib dilakukan sebelum ADC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada mengira filter digital mampu memperbaiki aliasing.</li><li>Langkah kerja verifikasi: selalu letakkan filter lolos-rendah analog sebelum pin masukan ADC.</li><li>Pencegahan kekeliruan praktis terkait: menambah filter moving-average berat di perangkat lunak untuk menghilangkan alias yang sudah masuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah sinyal di atas $f_s/2$ terlipat masuk ke pita dasar oleh proses sampling, sifatnya secara matematis identik dengan sinyal asli sehingga tidak ada filter digital apa pun yang mampu memisahkannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu letakkan filter lolos-rendah analog sebelum pin masukan ADC; 2. Pastikan redaman pada $f_s/2$ memadai; 3. Gunakan filter digital hanya untuk pembersihan lanjutan pita dalam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal getaran bantalan $1{,}2\,\text{kHz}$ yang dicuplik pada $f_s=1\,\text{kSPS}$ terlipat menjadi $|1200-1000|=200\,\text{Hz}$ dan mengacaukan analisis harmonisa rendah. Latihan: jika $f_s=2\,\text{kSPS}$, berapa frekuensi alias untuk sinyal getaran $1{,}4\,\text{kHz}$? Kunci singkat: $|1400-2000|=600\,\text{Hz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas fundamental pemrosesan sinyal digital pasca-sampling.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Salah kaprah ground loop dan pemutusan ground pengaman</em>, subbab ini menjadi fondasi langsung untuk <em>Menghubungkan beban berlebih ke keluaran sensor tegangan</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah filter moving-average berat di perangkat lunak untuk menghilangkan alias yang sudah masuk.</p>

  </details>

  <details>
  <summary><h3>C. Menghubungkan beban berlebih ke keluaran sensor tegangan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau menghubungkan beban berlebih ke keluaran sensor tegangan dalam konteks kesalahan umum pengkondisian sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kesalahan pembebanan yang menekan pembacaan sensor dan menggeser kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada menghubungkan beban berlebih ke keluaran sensor tegangan.</li><li>Langkah kerja verifikasi: bandingkan $Z_{\text{in}}$ terhadap $Z_s$.</li><li>Pencegahan kekeliruan praktis terkait: mengukur tegangan elektroda pH memakai multimeter biasa lalu menyimpulkan elektrodanya mati.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor berimpedansi keluaran tinggi (mis. termistor atau piezo) akan mengalami penurunan tegangan dan pergeseran fasa bila dihubungkan langsung ke masukan berimpedansi rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan $Z_{\text{in}}$ terhadap $Z_s$; 2. Sisipkan pengikut tegangan (buffer op-amp) bila $Z_{\text{in}}<1000\,Z_s$; 3. Uji kembali tegangan di terminal sensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor pH ($Z_s=100\,\text{M}\Omega$) yang dibaca multimeter standar ($10\,\text{M}\Omega$) hanya menampilkan $10/110\approx 9\%$ tegangan aslinya! Latihan: berapa impedansi masukan minimal penguat pH untuk error $<1\%$? Kunci singkat: $>10\,\text{G}\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencocokan impedansi pasif pada sensor berimpedansi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengira filter digital mampu memperbaiki aliasing</em>, subbab ini menjadi fondasi langsung untuk <em>Mengabaikan self-heating dan arus eksitasi berlebih</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan elektroda pH memakai multimeter biasa lalu menyimpulkan elektrodanya mati.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan self-heating dan arus eksitasi berlebih</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau mengabaikan self-heating dan arus eksitasi berlebih dalam konteks kesalahan umum pengkondisian sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan suhu semu akibat disipasi daya eksitasi $P=I^2 R$ pada RTD dan termistor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada mengabaikan self-heating dan arus eksitasi berlebih.</li><li>Langkah kerja verifikasi: baca konstanta disipasi $\delta$ pada lembar data sensor.</li><li>Pencegahan kekeliruan praktis terkait: memakai arus eksitasi sama besar untuk Pt100 di udara diam dan di dalam pipa air mengalir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor resistif mengalami pemanasan sendiri sebesar $\Delta T = I^2 R / \delta$, dengan $\delta$ konstanta disipasi (mW/K) yang bergantung pada medium (udara diam vs air mengalir).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca konstanta disipasi $\delta$ pada lembar data sensor; 2. Hitung $P=I^2 R$; 3. Turunkan $I_{\text{ex}}$ agar $\Delta T$ jauh di bawah toleransi akurasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pt100 di udara diam ($\delta=2\,\text{mW/K}$) dengan arus eksitasi $5\,\text{mA}$ mendisipasikan $P=0{,}005^2\times 100=2{,}5\,\text{mW}$, menyebabkan error semu $+1{,}25\,\text{K}$. Latihan: jika arus diturunkan menjadi $1\,\text{mA}$, menjadi berapa error semunya? Kunci singkat: $P=0{,}1\,\text{mW}\Rightarrow \Delta T=+0{,}05\,\text{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan eksitasi sensor resistif pada medium udara dan fluida.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghubungkan beban berlebih ke keluaran sensor tegangan</em>, subbab ini menjadi fondasi langsung untuk <em>Mencampur standar 0–20 mA, 4–20 mA, dan tegangan</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai arus eksitasi sama besar untuk Pt100 di udara diam dan di dalam pipa air mengalir.</p>

  </details>

  <details>
  <summary><h3>E. Mencampur standar 0–20 mA, 4–20 mA, dan tegangan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau mencampur standar 0–20 ma, 4–20 ma, dan tegangan dalam konteks kesalahan umum pengkondisian sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kesalahan konfigurasi skala akibat tertukarnya standar sinyal pada kartu AI.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada mencampur standar 0–20 ma, 4–20 ma, dan tegangan.</li><li>Langkah kerja verifikasi: cocokkan tipe sinyal pada label terminal, konfigurasi DIP-switch, dan konfigurasi perangkat lunak.</li><li>Pencegahan kekeliruan praktis terkait: mengubah offset di HMI untuk menutupi kesalahan setelan $0\text{–}20\,\text{mA}$ alih-alih memperbaiki konfigurasi kartu AI.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyetel kartu AI ke $0\text{–}20\,\text{mA}$ saat transmitter mengeluarkan $4\text{–}20\,\text{mA}$ membuat nilai proses nol terbaca sebagai $20\%$ skala penuh dan mematikan diagnostik live-zero.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan tipe sinyal pada label terminal, konfigurasi DIP-switch, dan konfigurasi perangkat lunak; 2. Tandai tiap saluran secara jelas pada wiring diagram; 3. Lakukan uji 3 titik ($0\%, 50\%, 100\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sensor tekanan $0\text{–}10\,\text{bar}$ ($4\text{–}20\,\text{mA}$), bila kartu AI salah disetel $0\text{–}20\,\text{mA}$, arus $4\,\text{mA}$ terbaca $2{,}0\,\text{bar}$ (bukan $0\,\text{bar}$). Latihan: pada setelan salah tersebut, berapa bacaan saat arus $12\,\text{mA}$? Kunci singkat: $6{,}0\,\text{bar}$ (seharusnya $5{,}0\,\text{bar}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan konfigurasi integrasi PLC/SCADA paling sering di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengabaikan self-heating dan arus eksitasi berlebih</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur sistem pemantauan 8 kanal campuran</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah offset di HMI untuk menutupi kesalahan setelan $0\text{–}20\,\text{mA}$ alih-alih memperbaiki konfigurasi kartu AI.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus akuisisi data suhu dan tekanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus akuisisi data suhu dan tekanan secara sistematis melalui: Arsitektur sistem pemantauan 8 kanal campuran, Perhitungan anggaran kesalahan menyeluruh, Tata letak kabel dan pembumian panel uji, Perangkat lunak akuisisi, alarm NE 43, dan pencatatan, Pengujian penerimaan dan verifikasi data lapangan. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Arsitektur sistem pemantauan 8 kanal campuran</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau arsitektur sistem pemantauan 8 kanal campuran dalam konteks kajian kasus akuisisi data suhu dan tekanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sistem akuisisi terpadu yang menggabungkan termokopel, RTD, dan transmitter $4\text{–}20\,\text{mA}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada arsitektur sistem pemantauan 8 kanal campuran.</li><li>Langkah kerja verifikasi: daftar seluruh 8 sensor beserta jenis sinyal, rentang, dan jarak kabel.</li><li>Pencegahan kekeliruan praktis terkait: menyandingkan terminal $24\,\text{V}$ berarus tinggi bersebelahan langsung dengan terminal milivolt tanpa penyekat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem campuran memisahkan pengkondisian berdasarkan jenis sinyal: modul RTD 4-kawat, modul termokopel dengan blok isotermal CJC, dan modul $4\text{–}20\,\text{mA}$ dengan shunt $200\,\Omega$ dan proteksi NE 43.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh 8 sensor beserta jenis sinyal, rentang, dan jarak kabel; 2. Kelompokkan modul terisolasi per jenis sinyal; 3. Susun anggaran daya PSU $24\,\text{V}$ dengan margin $30\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $4$ loop $4\text{–}20\,\text{mA}$ menarik maksimal $4\times 22\,\text{mA}=88\,\text{mA}$ pada $24\,\text{V}$ ($\approx 2{,}1\,\text{W}$); ditambah modul DAQ $5\,\text{W}$, cukup PSU $24\,\text{V}/1\,\text{A}$ ($24\,\text{W}$). Latihan: mengapa kanal termokopel dan $4\text{–}20\,\text{mA}$ sebaiknya dipisah terminalnya? Kunci singkat: mencegah tegangan loop $24\,\text{V}$ bocor merusak masukan milivolt.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan tingkat blok panel akuisisi data mini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mencampur standar 0–20 mA, 4–20 mA, dan tegangan</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan anggaran kesalahan menyeluruh</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyandingkan terminal $24\,\text{V}$ berarus tinggi bersebelahan langsung dengan terminal milivolt tanpa penyekat.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan anggaran kesalahan menyeluruh</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perhitungan anggaran kesalahan menyeluruh dalam konteks kajian kasus akuisisi data suhu dan tekanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel anggaran kesalahan ujung-ke-ujung untuk satu kanal tekanan $0\text{–}16\,\text{bar}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perhitungan anggaran kesalahan menyeluruh.</li><li>Langkah kerja verifikasi: daftarkan seluruh komponen error dalam $\%\,\text{FS}$.</li><li>Pencegahan kekeliruan praktis terkait: membeli sensor mahal $0{,}05\%$ namun memakai shunt $1\%$ sehingga akurasi total didominasi resistor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi sistem menggabungkan kesalahan transmitter ($\%\,\text{FS}$), shunt ($0{,}1\%$), drift suhu, In-Amp, dan ADC melalui rumus RSS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh komponen error dalam $\%\,\text{FS}$; 2. Hitung $e_{\text{rss}}$ dalam $\%$; 3. Kalikan dengan rentang penuh $16\,\text{bar}$ untuk memperoleh batas ketidakpastian dalam satuan bar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: error transmitter $0{,}25\%$, shunt $0{,}10\%$, ADC+Vref $0{,}08\%$ menghasilkan $e_{\text{rss}}=\sqrt{0{,}0625+0{,}01+0{,}0064}\approx 0{,}28\%\,\text{FS}$, setara $\pm 0{,}045\,\text{bar}$. Latihan: berapa kesalahan maksimum absolut jika transmitter $0{,}1\%$? Kunci singkat: $\sqrt{0{,}01+0{,}01+0{,}0064}\approx 0{,}16\%\,\text{FS}\approx \pm 0{,}026\,\text{bar}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi akurasi menyeluruh terhadap syarat mutu proses.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur sistem pemantauan 8 kanal campuran</em>, subbab ini menjadi fondasi langsung untuk <em>Tata letak kabel dan pembumian panel uji</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli sensor mahal $0{,}05\%$ namun memakai shunt $1\%$ sehingga akurasi total didominasi resistor.</p>

  </details>

  <details>
  <summary><h3>C. Tata letak kabel dan pembumian panel uji</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau tata letak kabel dan pembumian panel uji dalam konteks kajian kasus akuisisi data suhu dan tekanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaplikasikan aturan pemisahan kabel, shield, dan blok terminal dalam panel kontrol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada tata letak kabel dan pembumian panel uji.</li><li>Langkah kerja verifikasi: gunakan trunking terpisah untuk daya dan sinyal.</li><li>Pencegahan kekeliruan praktis terkait: menggabungkan kabel power AC dan kabel sinyal milivolt dalam satu ducting demi kerapian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak panel yang rapi memisahkan saluran daya ($220/380\,\text{V}$), saluran $24\,\text{V}$ digital, dan saluran analog sensitif dengan rel ground bintang (star ground) tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan trunking terpisah untuk daya dan sinyal; 2. Hubungkan seluruh perisai kabel analog ke busbar earth terisolasi menuju titik bintang; 3. Beri jarak aman dari relai dan VFD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan kabel RTD sejauh $25\,\text{cm}$ dari kontaktor AC dapat menurunkan lonjakan derau induktif lebih dari $80\%$. Latihan: apa tujuan topologi star ground? Kunci singkat: mencegah arus balik beban berat mengalir melewati jalur referensi sinyal analog.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar instalasi panel industri untuk meminimalkan derau.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan anggaran kesalahan menyeluruh</em>, subbab ini menjadi fondasi langsung untuk <em>Perangkat lunak akuisisi, alarm NE 43, dan pencatatan</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kabel power AC dan kabel sinyal milivolt dalam satu ducting demi kerapian.</p>

  </details>

  <details>
  <summary><h3>D. Perangkat lunak akuisisi, alarm NE 43, dan pencatatan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perangkat lunak akuisisi, alarm ne 43, dan pencatatan dalam konteks kajian kasus akuisisi data suhu dan tekanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan logika pemrosesan data, alarm batas proses, dan alarm kegagalan sensor pada SCADA/PC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perangkat lunak akuisisi, alarm ne 43, dan pencatatan.</li><li>Langkah kerja verifikasi: periksa kondisi fault ($\le 3{,}6$ atau $\ge 21{,}0\,\text{mA}$) sebelum menghitung nilai bar/°C.</li><li>Pencegahan kekeliruan praktis terkait: membiarkan alarm proses mati diam-diam saat kabel sensor putus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur perangkat lunak menjalankan pembacaan terjadwal, validasi status NE 43 sebelum penskalaan, penyaringan ringan, pencatatan timestamp UTC, dan pemicuan alarm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi fault ($\le 3{,}6$ atau $\ge 21{,}0\,\text{mA}$) sebelum menghitung nilai bar/°C; 2. Tulis NaN dan flag fault bila rusak; 3. Simpan log harian lengkap dengan metadata kalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila arus terbaca $3{,}4\,\text{mA}$, sistem menampilkan status 'SENSOR FAULT' alih-alih nilai negatif $-0{,}6\,\text{bar}$. Latihan: berapa persentase skala untuk arus $3{,}4\,\text{mA}$ bila tidak diblokir? Kunci singkat: $(3{,}4-4)/16=-3{,}75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi perangkat lunak pemantauan dasar; desain HMI lengkap di buku SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Tata letak kabel dan pembumian panel uji</em>, subbab ini menjadi fondasi langsung untuk <em>Pengujian penerimaan dan verifikasi data lapangan</em>. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan alarm proses mati diam-diam saat kabel sensor putus.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian penerimaan dan verifikasi data lapangan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau pengujian penerimaan dan verifikasi data lapangan dalam konteks kajian kasus akuisisi data suhu dan tekanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan uji terima lengkap beserta kriteria lulus/gagal tiap kanal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada pengujian penerimaan dan verifikasi data lapangan.</li><li>Langkah kerja verifikasi: dokumentasikan hasil bacaan 5 titik pada tabel.</li><li>Pencegahan kekeliruan praktis terkait: menutup proyek tanpa menyimpan catatan titik kalibrasi awal sebagai pembanding perawatan mendatang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kanal diuji pada 5 titik kalibrasi, diuji lepas kabel (open-wire), dan dibandingkan antara kondisi beban pabrik mati dan aktif penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dokumentasikan hasil bacaan 5 titik pada tabel; 2. Verifikasi deviasi $\le e_{\text{rss}}$ target; 3. Tandatangani berita acara SAT setelah semua kanal lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila seluruh 8 kanal memiliki error maksimum $\le 0{,}25\%\,\text{FS}$ dan alarm putus bekerja dalam $<1\,\text{detik}$, sistem dinyatakan lulus SAT. Latihan: berapa deviasi maksimum izin dalam bar untuk sensor $0\text{–}16\,\text{bar}$ pada batas $0{,}25\%\,\text{FS}$? Kunci singkat: $\pm 0{,}04\,\text{bar}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur penutupan proyek sistem akuisisi data.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perangkat lunak akuisisi, alarm NE 43, dan pencatatan</em>, subbab ini menjadi fondasi langsung untuk <em>Sensor piezoelektrik IEPE dan eksitasi arus konstan</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup proyek tanpa menyimpan catatan titik kalibrasi awal sebagai pembanding perawatan mendatang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rantai getaran dan akuisisi cepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus rantai getaran dan akuisisi cepat secara sistematis melalui: Sensor piezoelektrik IEPE dan eksitasi arus konstan, Perancangan filter anti-aliasing untuk spektrum FFT, Penguatan, rentang dinamis, dan pencegahan clipping puncak, Analisis perbandingan noise floor dan sensitivitas, Ringkasan panduan seleksi komponen rantai sinyal, Dokumentasi kalibrasi dan pemeliharaan prediktif rantai sinyal. Seluruh rumus dan contoh mengacu pada standar IEC, NAMUR, dan buku pegangan akuisisi data.</p>

  <details>
  <summary><h3>A. Sensor piezoelektrik IEPE dan eksitasi arus konstan</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau sensor piezoelektrik iepe dan eksitasi arus konstan dalam konteks kajian kasus rantai getaran dan akuisisi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip kopling AC arus konstan pada akselerometer IEPE/ICP industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada sensor piezoelektrik iepe dan eksitasi arus konstan.</li><li>Langkah kerja verifikasi: aktifkan eksitasi arus konstan $2\text{–}4\,\text{mA}$.</li><li>Pencegahan kekeliruan praktis terkait: menghubungkan sensor IEPE ke masukan ADC biasa tanpa sumber arus konstan dan kopling AC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor IEPE (Integrated Electronics Piezo-Electric) menggunakan sumber arus konstan $2\text{–}4\,\text{mA}$ ($18\text{–}30\,\text{V}$ DC) di atas kabel koaksial yang sama; sinyal getaran AC menumpang di atas tegangan bias DC ($\approx 10\text{–}12\,\text{V}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan eksitasi arus konstan $2\text{–}4\,\text{mA}$; 2. Pasang kapasitor kopling AC untuk membuang bias DC sebelum ADC; 3. Pantau tegangan bias untuk mendeteksi kabel putus/short.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akselerometer $100\,\text{mV/g}$ dengan bias $11\,\text{V}$ pada getaran $5\,\text{g}$ menghasilkan sinyal AC $0{,}5\,\text{V}_{\text{pk}}$ menumpang di atas $11\,\text{V}$. Latihan: apa makna tegangan bias terbaca $0\,\text{V}$ atau $24\,\text{V}$? Kunci singkat: $0\,\text{V}$ = hubung singkat, $24\,\text{V}$ = kabel putus/rangkaian terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengkondisian dasar IEPE; analisis getaran modal mendalam di cabang mekanika getaran.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengujian penerimaan dan verifikasi data lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Perancangan filter anti-aliasing untuk spektrum FFT</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sensor IEPE ke masukan ADC biasa tanpa sumber arus konstan dan kopling AC.</p>

  </details>

  <details>
  <summary><h3>B. Perancangan filter anti-aliasing untuk spektrum FFT</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau perancangan filter anti-aliasing untuk spektrum fft dalam konteks kajian kasus rantai getaran dan akuisisi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi sampling dan filter lolos-rendah untuk analisis spektrum FFT getaran bantalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada perancangan filter anti-aliasing untuk spektrum fft.</li><li>Langkah kerja verifikasi: tetapkan frekuensi analisis maksimum $f_{\max}$.</li><li>Pencegahan kekeliruan praktis terkait: memakai jendela persegi (rectangular) pada sinyal tak periodik sehingga memicu kebocoran spektrum besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi frekuensi FFT ditentukan oleh $\Delta f = f_s / N_{\text{FFT}}$; untuk mengamati harmonisa bantalan hingga $5\,\text{kHz}$ digunakan $f_s=12{,}8$ atau $25{,}6\,\text{kSPS}$ dengan filter tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan frekuensi analisis maksimum $f_{\max}$; 2. Pilih $f_s = 2{,}56\times f_{\max}$ (standar analyzer FFT); 3. Pilih panjang jendela $N_{\text{FFT}}$ sesuai target $\Delta f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $f_{\max}=5\,\text{kHz}$, dipilih $f_s=12{,}8\,\text{kSPS}$; bila $N_{\text{FFT}}=2048$, resolusi $\Delta f = 12800/2048 = 6{,}25\,\text{Hz}$. Latihan: berapa panjang waktu satu blok akuisisi $T=1/\Delta f$? Kunci singkat: $0{,}16\,\text{detik}$ ($160\,\text{ms}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter akuisisi cepat untuk diagnostik getaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sensor piezoelektrik IEPE dan eksitasi arus konstan</em>, subbab ini menjadi fondasi langsung untuk <em>Penguatan, rentang dinamis, dan pencegahan clipping puncak</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jendela persegi (rectangular) pada sinyal tak periodik sehingga memicu kebocoran spektrum besar.</p>

  </details>

  <details>
  <summary><h3>C. Penguatan, rentang dinamis, dan pencegahan clipping puncak</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau penguatan, rentang dinamis, dan pencegahan clipping puncak dalam konteks kajian kasus rantai getaran dan akuisisi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan headroom tegangan agar lonjakan impuls bantalan tidak memotong sinyal masukan ADC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada penguatan, rentang dinamis, dan pencegahan clipping puncak.</li><li>Langkah kerja verifikasi: estimasi getaran RMS maksimum.</li><li>Pencegahan kekeliruan praktis terkait: mengatur penguatan hanya berdasarkan nilai RMS sehingga puncak impak terpotong dan menciptakan harmonisa palsu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal getaran impulsif memiliki faktor puncak (crest factor) tinggi ($3\text{–}6\times$ nilai RMS); oleh sebab itu rentang puncak masukan ADC wajib disediakan di atas $5\times V_{\text{rms}}$ nominal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi getaran RMS maksimum; 2. Kalikan dengan crest factor $5$ untuk mendapat tegangan puncak; 3. Atur penguatan agar puncak tersebut masih di bawah $80\%$ skala penuh ADC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor $100\,\text{mV/g}$ mengukur getaran $2\,\text{g}_{\text{rms}}$ ($0{,}2\,\text{V}_{\text{rms}}$); dengan crest factor $5$, puncak mencapai $1{,}0\,\text{V}$. Latihan: jika masukan ADC berentang $\pm 5\,\text{V}$, berapa gain maksimum aman? Kunci singkat: $0{,}8\times 5/1{,}0=4\times$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan saturasi pada sinyal impulsif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perancangan filter anti-aliasing untuk spektrum FFT</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis perbandingan noise floor dan sensitivitas</em>. <em>Sumber:</em> Gyorki, J. R. (2004). <em>Signal Conditioning and PC-Based Data Acquisition Handbook</em> (3rd ed.), Ch. 2 &amp; Ch. 8 (Data Acquisition &amp; Calibration). IOtech.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur penguatan hanya berdasarkan nilai RMS sehingga puncak impak terpotong dan menciptakan harmonisa palsu.</p>

  </details>

  <details>
  <summary><h3>D. Analisis perbandingan noise floor dan sensitivitas</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau analisis perbandingan noise floor dan sensitivitas dalam konteks kajian kasus rantai getaran dan akuisisi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan lantai derau listrik front-end terhadap batas deteksi awal kerusakan bantalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada analisis perbandingan noise floor dan sensitivitas.</li><li>Langkah kerja verifikasi: ukur lantai derau masukan terhubung resistor beban.</li><li>Pencegahan kekeliruan praktis terkait: mengabaikan derau kabel panjang saat memilih sensor getaran sensitivitas rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila sensitivitas sensor $S$ (mV/g) dan lantai derau penguat $v_n$ ($\mu\text{V}$), maka getaran minimum terdeteksi adalah $a_{\min} = v_n / S$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur lantai derau masukan terhubung resistor beban; 2. Bagi dengan sensitivitas sensor $S$; 3. Pastikan $a_{\min}$ minimal $10\times$ lebih kecil dari ambang deteksi dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $S=100\,\text{mV/g}$ dan $v_n=200\,\mu\text{V}_{\text{rms}}$, maka $a_{\min}=0{,}002\,\text{g}_{\text{rms}}$ ($2\,\text{mg}$). Latihan: jika sensitivitas sensor diturunkan ke $10\,\text{mV/g}$, berapa $a_{\min}$-nya? Kunci singkat: $0{,}02\,\text{g}_{\text{rms}}$ ($20\,\text{mg}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas deteksi getaran awal pada bantalan gelinding.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penguatan, rentang dinamis, dan pencegahan clipping puncak</em>, subbab ini menjadi fondasi langsung untuk <em>Ringkasan panduan seleksi komponen rantai sinyal</em>. <em>Sumber:</em> Kester, Bryant, &amp; Buxton (Analog Devices), <em>Sensor Signal Conditioning — Ch. 8: ADCs for Signal Conditioning</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan derau kabel panjang saat memilih sensor getaran sensitivitas rendah.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan panduan seleksi komponen rantai sinyal</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau ringkasan panduan seleksi komponen rantai sinyal dalam konteks kajian kasus rantai getaran dan akuisisi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun panduan keputusan akhir untuk memilih arsitektur sinyal lapangan terbaik di proyek industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada ringkasan panduan seleksi komponen rantai sinyal.</li><li>Langkah kerja verifikasi: tentukan jenis sensor dan bandwidth sinyal.</li><li>Pencegahan kekeliruan praktis terkait: menggunakan satu spesifikasi kartu AI seragam untuk semua jenis sinyal tanpa mempertimbangkan bandwidth dan isolasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan akhir memadukan tiga parameter utama: jarak transmisi ($4\text{–}20\,\text{mA}$ vs tegangan vs IEPE), laju perubahan sinyal (sigma-delta lambat vs SAR/simultan cepat), dan kelas lingkungan EMI/isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jenis sensor dan bandwidth sinyal; 2. Pilih standar transmisi dan proteksi/isolasi; 3. Verifikasi resolusi ENOB, filter anti-aliasing, dan anggaran kesalahan RSS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proses suhu/tekanan jarak $200\,\text{m}$ paling efektif memakai $4\text{–}20\,\text{mA}$ + NAMUR NE 43 + isolator; getaran $5\,\text{kHz}$ memakai IEPE + simultaneous ADC 24-bit. Latihan: sebutkan kombinasi terbaik untuk load cell statis jarak $3\,\text{m}$; kunci singkat: eksitasi ratiometrik + In-Amp/ADC sigma-delta 24-bit pada $10\text{–}50\,\text{SPS}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup buku yang siap dipakai sebagai acuan desain rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis perbandingan noise floor dan sensitivitas</em>, subbab ini menjadi fondasi langsung untuk <em>Dokumentasi kalibrasi dan pemeliharaan prediktif rantai sinyal</em>. <em>Sumber:</em> IEC 60381-1:1982 (Klausul 4) &amp; ANSI/ISA-50.00.01 (<em>Direct current process signals</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu spesifikasi kartu AI seragam untuk semua jenis sinyal tanpa mempertimbangkan bandwidth dan isolasi.</p>

  </details>

  <details>
  <summary><h3>F. Dokumentasi kalibrasi dan pemeliharaan prediktif rantai sinyal</h3></summary>

  <p><strong>Catatan:</strong> Ruang lingkup subbab ini meninjau dokumentasi kalibrasi dan pemeliharaan prediktif rantai sinyal dalam konteks kajian kasus rantai getaran dan akuisisi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun arsip jejak kalibrasi berkala untuk memantau pergeseran transmitter sebelum melampaui batas toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan parameter utama pada dokumentasi kalibrasi dan pemeliharaan prediktif rantai sinyal.</li><li>Langkah kerja verifikasi: simpan sertifikat kalibrasi 5 titik beserta nomor seri instrumen.</li><li>Pencegahan kekeliruan praktis terkait: hanya mencatat status 'OK' tanpa menyimpan angka mentah deviasi as-found dan as-left.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeliharaan berbasis kondisi mencatat deviasi zero dan span tiap periode kalibrasi sehingga tren drift transmitter dapat diprediksi sebelum memicu gangguan proses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan sertifikat kalibrasi 5 titik beserta nomor seri instrumen; 2. Bandingkan nilai as-found dengan as-left setiap siklus 6–12 bulan; 3. Jadwalkan penggantian bila drift mendekati batas $80\%$ toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila error span transmitter naik konsisten dari $+0{,}05\%$ menjadi $+0{,}15\%$ lalu $+0{,}28\%$ per tahun pada batas $\pm 0{,}3\%$, instrumen dijadwalkan ganti sebelum kalibrasi berikutnya. Latihan: berapa sisa margin toleransi saat error as-found $+0{,}24\%$ dari batas $0{,}30\%$? Kunci singkat: $0{,}06\%$ ($20\%$ tersisa).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelolaan dokumentasi metrologi dasar; manajemen aset CMMS penuh di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini menyatukan alur sejak <em>Ringkasan panduan seleksi komponen rantai sinyal</em> sebagai acuan praktis perancangan rantai sinyal. <em>Sumber:</em> NAMUR NE 43 (<em>Failure Information of Digital Transmitters — Pita 3,8–20,5 mA &amp; Fault ≤3,6 / ≥21,0 mA</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat status 'OK' tanpa menyimpan angka mentah deviasi as-found dan as-left.</p>

  </details>

</details>
