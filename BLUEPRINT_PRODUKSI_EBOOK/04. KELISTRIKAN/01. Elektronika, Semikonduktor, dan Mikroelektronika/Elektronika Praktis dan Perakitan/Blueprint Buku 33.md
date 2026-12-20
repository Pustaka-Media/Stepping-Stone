<h1>Alat Ukur: Multimeter, Oscilloscope, dan Logic Analyzer</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Multimeter digital (V, I, R, continuity); oscilloscope (bandwidth, sample rate, trigger); logic analyzer untuk debug digital. TIDAK membahas spectrum analyzer (di cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal)</p>

<details>
<summary><h2>Bab 1: Fondasi Metrologi Elektronika dan Keselamatan Kerja</h2></summary>

<p><strong>Catatan:</strong> Konsep dasar akurasi, presisi, resolusi, kategori keselamatan IEC 61010 (CAT I–IV), serta perlindungan busur listrik saat mengukur rangkaian nyata. Rujukan utama: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1.</p>

  <details>
  <summary><h3>A. Akurasi, presisi, resolusi, dan hitungan digit (counts)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas kesalahan absolut dari spesifikasi akurasi ±(% bacaan + digit) multimeter 6.000-count.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Akurasi, presisi, resolusi, dan hitungan digit (counts) pada Bab 1 (Fondasi Metrologi Elektronika dan Keselamatan Kerja) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada akurasi, presisi, resolusi, dan hitungan digit (counts)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada akurasi, presisi, resolusi, dan hitungan digit (counts) (acuan numerik: 0,05%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait akurasi, presisi, resolusi, dan hitungan digit (counts)</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi menyatakan kedekatan hasil ukur ke nilai benar; presisi menyatakan keterulangan hasil; resolusi adalah perubahan terkecil yang dapat ditampilkan. Fluke 87V menampilkan 6.000 count (19.999 di mode resolusi tinggi). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas galat = ±(a% × |pembacaan| + n × resolusi_skala).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur 5,000 V DC pada skala 6,000 V (resolusi 0,001 V) dengan Fluke 87V berakurasi ±(0,05% + 1): galat = (0,0005 × 5,000) + (1 × 0,001) = 0,0025 + 0,001 = ±0,0035 V. Nilai sebenarnya berada di rentang 4,9965 V hingga 5,0035 V. Latihan: (1) Hitung batas galat pembacaan 12,00 V DC pada skala 60,00 V (±0,05% + 1). (2) Jelaskan mengapa instrumen berpresisi tinggi belum tentu akurat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi ISO/IEC 17025 laboratorium kalibrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar kuantitatif wajib sebelum menggunakan multimeter, osiloskop, maupun logic analyzer. Bahasan ini dilanjutkan menuju "Kategori keselamatan tegangan lebih IEC 61010 (CAT I–CAT IV)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka resolusi 0,001 V sama dengan tingkat akurasi alat.</p>

  </details>

  <details>
  <summary><h3>B. Kategori keselamatan tegangan lebih IEC 61010 (CAT I–CAT IV)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih rating CAT multimeter dan probe yang sesuai berdasarkan jarak titik ukur terhadap transformator distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kategori keselamatan tegangan lebih IEC 61010 (CAT I–CAT IV) pada Bab 1 (Fondasi Metrologi Elektronika dan Keselamatan Kerja) (melibatkan CAT IV, CAT III, Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kategori keselamatan tegangan lebih iec 61010 (cat i–cat iv)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kategori keselamatan tegangan lebih iec 61010 (cat i–cat iv)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kategori keselamatan tegangan lebih iec 61010 (cat i–cat iv)</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EN 61010-1 membagi lingkungan energi transien: CAT I (sinyal berenergi rendah), CAT II (stopkontak peralatan), CAT III (panel distribusi gedung), CAT IV (meteran utama luar/kabel layanan). Fluke 87V berating CAT III 1000 V / CAT IV 600 V. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin dekat ke sumber distribusi utama, semakin besar energi lonjakan transien (kA) yang wajib ditahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur tegangan terminal motor industri 480 V AC di panel distribusi wajib memakai meter CAT III ≥ 600 V (seperti Fluke 87V). Memakai meter murahan CAT I/II 300 V dapat memicu ledakan busur listrik (arc flash) saat terjadi transien switching. Latihan: (1) Tentukan kategori CAT untuk stopkontak rumah tangga dan panel utama gedung. (2) Mengapa rating tegangan osiloskop CAT I 300 Vrms berbahaya jika langsung dicolok ke jala-jala PLN 220 V?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau klasifikasi alat ukur portabel, bukan standar APD listrik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip keselamatan mutlak sebelum menyentuh satu pun terminal hidup. Bahasan ini dilanjutkan menuju "Sekering HRC (High Rupturing Capacity) dan bahaya salah colok".</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih multimeter hanya dari angka '1000 V' tanpa memeriksa rating CAT III atau CAT IV.</p>

  </details>

  <details>
  <summary><h3>C. Sekering HRC (High Rupturing Capacity) dan bahaya salah colok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi sekering berpasir keramik cepat-putus pada terminal arus (mA/A) multimeter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Sekering HRC (High Rupturing Capacity) dan bahaya salah colok pada Bab 1 (Fondasi Metrologi Elektronika dan Keselamatan Kerja) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada sekering hrc (high rupturing capacity) dan bahaya salah colok</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada sekering hrc (high rupturing capacity) dan bahaya salah colok</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait sekering hrc (high rupturing capacity) dan bahaya salah colok</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminal arus memiliki resistansi shunt sangat kecil (mendekati hubung singkat). Jika probe arus tidak sengaja disentuhkan ke tegangan PLN 220 V, arus hubung singkat melonjak ribuan ampere. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas pemutus sekering HRC (misal 10 kA) harus melampaui arus gangguan maksimum sumber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fluke 87V melindungi jack arus 10 A dengan sekering HRC berating tinggi agar busur api langsung dipadamkan di dalam tabung keramik berisi pasir kuarsa tanpa meledakkan casing meter. Latihan: (1) Mengapa sekering kaca biasa dilarang keras dipakai sebagai pengganti sekering HRC multimeter? (2) Sebutkan kebiasaan aman sebelum berpindah dari mode ukur arus ke mode tegangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci nomor suku cadang sekering vendor lain.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah cedera serius dan kerusakan instrumen akibat kesalahan pemula yang paling sering terjadi. Bahasan ini dilanjutkan menuju "Beban instrumen (loading effect) dan impedansi masukan".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kabel merah tetap tertancap di jack 10 A lalu mengukur tegangan stopkontak AC.</p>

  </details>

  <details>
  <summary><h3>D. Beban instrumen (loading effect) dan impedansi masukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kesalahan tegangan akibat resistansi paralel multimeter (10 MΩ) saat mengukur pembagi tegangan impedansi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Beban instrumen (loading effect) dan impedansi masukan pada Bab 1 (Fondasi Metrologi Elektronika dan Keselamatan Kerja) (melibatkan Fluke 87V, Rigol DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada beban instrumen (loading effect) dan impedansi masukan</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada beban instrumen (loading effect) dan impedansi masukan (acuan numerik: 10 MΩ, 100 pF, 1 MΩ, 15 pF, 5 MΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait beban instrumen (loading effect) dan impedansi masukan</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap alat ukur menarik sedikit arus dari rangkaian yang diukur. Fluke 87V memiliki impedansi masukan 10 MΩ paralel kurang dari 100 pF; Rigol DS1054Z memiliki 1 MΩ paralel 15 pF. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_ukur = V_asli × (R_eq_meter / (R_thevenin + R_eq_meter)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembagi tegangan 10 V memakai dua resistor masing-masing R1 = R2 = 10 MΩ (V_asli = 5,00 V, R_thevenin = 5 MΩ). Ketika Fluke 87V (10 MΩ) dipasang paralel di R2, R_bawah menjadi 10 || 10 = 5 MΩ. Pembacaan jatuh menjadi 10 × 5 / (10 + 5) = 3,33 V (galat −33%!). Latihan: (1) Hitung galat pembacaan jika R1 = R2 = 10 kΩ. (2) Mengapa probe 10× osiloskop (10 MΩ) jauh lebih sedikit membebani rangkaian daripada probe 1× (1 MΩ)?</p>

  <h4>Batas Cakupan</h4>
  <p>Model statis DC; efek kapasitansi beban AC dibahas pada bab probe osiloskop.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan anomali klasik ketika hasil ukur tidak cocok dengan simulasi teori. Bahasan ini dilanjutkan menuju "Pengaruh derau, grounding, dan ground loop pada pengukuran".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan resistor rusak padahal penurunan tegangan disebabkan oleh efek beban multimeter sendiri.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh derau, grounding, dan ground loop pada pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan alat ukur mengambang (baterai) dari instrumen terhubung ground bumi (osiloskop meja).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengaruh derau, grounding, dan ground loop pada pengukuran pada Bab 1 (Fondasi Metrologi Elektronika dan Keselamatan Kerja) (melibatkan Rigol DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengaruh derau, grounding, dan ground loop pada pengukuran</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengaruh derau, grounding, dan ground loop pada pengukuran</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengaruh derau, grounding, dan ground loop pada pengukuran</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multimeter baterai sepenuhnya terisolasi (floating). Sebaliknya, klip buaya hitam probe osiloskop meja terhubung langsung ke ground bumi (PE) melalui kabel daya AC! Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet; IEC/EN 61010-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan wajib: jangan pernah menjepit klip ground osiloskop ke simpul bertegangan bukan-ground.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika insinyur menjepit klip ground Rigol DS1054Z langsung ke fasa netral/positif baterai pada rangkaian ber-ground sama, arus hubung singkat langsung mengalir lewat kabel ground probe dan dapat membakar jejak PCB maupun chasis osiloskop. Solusi: gunakan differential probe atau metode pengukuran beda dua kanal (Ch1 − Ch2). Latihan: (1) Mengapa multimeter genggam aman mengukur titik non-ground? (2) Sebutkan bahaya melepas pin ground bumi (cheater plug) pada steker osiloskop.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup isolasi optik/transformator bertegangan tinggi khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Pelajaran keselamatan paling mahal bagi pengguna osiloskop pertama kali. Bahasan ini dilanjutkan menuju Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan dua klip ground dari dua kanal osiloskop ke dua titik tegangan berbeda dalam satu papan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Multimeter Digital (DMM): Tegangan, Arus, dan True-RMS</h2></summary>

<p><strong>Catatan:</strong> Arsitektur ADC terintegrasi pada DMM, pengukuran tegangan DC/AC, beban arus shunt (burden voltage), serta perbedaan True-RMS vs Average-Responding. Rujukan utama: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <details>
  <summary><h3>A. Prinsip pengukuran tegangan DC dan konversi ADC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kerja pembagi rentang masukan, penolakan derau mode normal (NMRR), dan mode resolusi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Prinsip pengukuran tegangan DC dan konversi ADC pada Bab 2 (Multimeter Digital (DMM): Tegangan, Arus, dan True-RMS) (melibatkan Fluke 87V, CMRR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada prinsip pengukuran tegangan dc dan konversi adc</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada prinsip pengukuran tegangan dc dan konversi adc (acuan numerik: 60 dB, 60 Hz, 120 dB, 1 mV, 0,05%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait prinsip pengukuran tegangan dc dan konversi adc</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DMM mengkondisikan tegangan DC lewat jaringan pelemah presisi menuju ADC berkecepatan lambat namun sangat akurat (integrating/delta-sigma). Fluke 87V memiliki NMRR lebih dari 60 dB pada 50/60 Hz dan CMRR lebih dari 120 dB pada DC/50/60 Hz. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skala 600 mV, 6 V, 60 V, 600 V, 1000 V (autoranging atau manual).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengukur output regulator presisi 3,300 V, mode 6.000 count membaca 3,300 V (resolusi 1 mV). Mengaktifkan mode resolusi tinggi 19.999 count meningkatkan ketajaman tampilan menjadi 3,3002 V untuk melihat drift termal halus. Latihan: (1) Hitung batas galat pembacaan 3,300 V pada akurasi ±(0,05% + 1). (2) Mengapa autoranging lebih lambat saat mengukur sinyal berfluktuasi cepat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain sirkuit internal dual-slope integrator ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Fungsi paling sering dipakai sehari-hari dalam diagnostik papan elektronika. Bahasan ini dilanjutkan menuju "True-RMS vs Average-Responding dan faktor puncak (Crest Factor)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur riak switching 100 kHz menggunakan mode DC DMM lalu menyimpulkan tegangan benar-benar rata.</p>

  </details>

  <details>
  <summary><h3>B. True-RMS vs Average-Responding dan faktor puncak (Crest Factor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kesalahan pengukuran gelombang non-sinusoidal (seperti PWM atau penyearah) pada meter bukan True-RMS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: True-RMS vs Average-Responding dan faktor puncak (Crest Factor) pada Bab 2 (Multimeter Digital (DMM): Tegangan, Arus, dan True-RMS) (melibatkan True-RMS, Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada true-rms vs average-responding dan faktor puncak (crest factor)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada true-rms vs average-responding dan faktor puncak (crest factor) (acuan numerik: 25%, 44%, 10%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait true-rms vs average-responding dan faktor puncak (crest factor)</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meter Average-Responding hanya akurat untuk gelombang sinus murni (dikalikan faktor tetap 1,11). Meter True-RMS menghitung akar kuadrat dari rata-rata kuadrat sinyal nyata: √((1/T)∫v²(t)dt). Fluke 87V mendukung crest factor hingga 3 pada skala penuh (6 pada setengah skala). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Crest Factor CF = V_peak / V_rms; gelombang sinus memiliki CF = √2 ≈ 1,414.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang kotak unipolar 0 V hingga 10 V dengan duty cycle 25% memiliki V_rms = 10 × √0,25 = 5,00 V. Meter rata-rata salah menafsirkan V_avg = 2,5 V × 1,11 = 2,78 V (galat −44%!). Meter True-RMS (dengan kopling DC atau batas bandwidth cukup) membaca nilai benar. Latihan: (1) Hitung CF gelombang kotak duty cycle 10%. (2) Apa akibat jika pulsa memiliki CF = 8 pada meter yang dibatasi CF = 3?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan pembatasan bandwidth AC 20 kHz Fluke 87V.</p>

  <h4>Keterkaitan</h4>
  <p>Krusial saat mengukur catu daya switching (SMPS) dan penggerak motor VFD. Bahasan ini dilanjutkan menuju "Pengukuran arus DC/AC dan tegangan beban (Burden Voltage)".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai meter average-responding murah untuk mengukur tegangan keluaran UPS gelombang kotak termodifikasi.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran arus DC/AC dan tegangan beban (Burden Voltage)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan tegangan di resistor shunt internal DMM dan dampaknya pada rangkaian berdaya rendah 3,3 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran arus DC/AC dan tegangan beban (Burden Voltage) pada Bab 2 (Multimeter Digital (DMM): Tegangan, Arus, dan True-RMS) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran arus dc/ac dan tegangan beban (burden voltage)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran arus dc/ac dan tegangan beban (burden voltage) (acuan numerik: 400 mA, 200 mA, 1,8 mV, 6 mV, 3.000 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran arus dc/ac dan tegangan beban (burden voltage)</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multimeter mengukur arus secara seri dengan membaca tegangan di atas resistor shunt R_shunt. Fluke 87V mencantumkan burden voltage: 1,8 mV/mA pada skala mA (400 mA), 100 µV/µA pada skala µA, dan 0,03 V/A pada skala 6/10 A. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_burden = I_ukur × burden_rate; R_shunt = V_burden / I_ukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler 3,3 V menarik arus 200 mA. Saat diukur lewat jack mA Fluke 87V (1,8 mV/mA), jatuh tegangan di dalam meter = 200 × 1,8 mV = 0,36 V! Tegangan tersisa di mikrokontroler tinggal 3,30 − 0,36 = 2,94 V — cukup untuk memicu brown-out reset! Pindah ke jack 10 A (0,03 V/A): jatuh tegangan hanya 6 mV. Latihan: (1) Hitung burden voltage saat mengukur 3.000 µA di rentang 6.000 µA. (2) Mengapa papan IoT tidur-bangun sulit diukur arus rata-ratanya memakai satu skala µA?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas shunt eksternal presisi 4-kawat Kelvin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan penyebab klasik papan mikrokontroler mati setiap kali multimeter arus dipasang. Bahasan ini dilanjutkan menuju "Bandwidth AC dan filter low-pass pada penggerak motor VFD".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur arus lonjakan motor start-up di jack 400 mA alih-alih jack 10 A sehingga sekering langsung putus.</p>

  </details>

  <details>
  <summary><h3>D. Bandwidth AC dan filter low-pass pada penggerak motor VFD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan filter low-pass AC Fluke 87V (-3 dB @ 1 kHz) untuk memisahkan tegangan fundamental motor dari derau PWM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Bandwidth AC dan filter low-pass pada penggerak motor VFD pada Bab 2 (Multimeter Digital (DMM): Tegangan, Arus, dan True-RMS) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada bandwidth ac dan filter low-pass pada penggerak motor vfd</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada bandwidth ac dan filter low-pass pada penggerak motor vfd (acuan numerik: 60 Hz, 50 Hz, 8 kHz, 5 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait bandwidth ac dan filter low-pass pada penggerak motor vfd</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal Variable Frequency Drive (VFD) berisi pulsa pembawa switching kHz bertegangan tinggi di atas gelombang fundamental 50/60 Hz. Filter low-pass menahan komponen frekuensi tinggi agar pembacaan stabil. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandwidth AC standar Fluke 87V: 20 kHz; mode low-pass: −3 dB pada 1 kHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengukur keluaran VFD 400 V / 50 Hz dengan pembawa PWM 8 kHz, meter biasa menampilkan angka melompat liar lebih dari 500 V. Mengaktifkan tombol filter VFD pada Fluke 87V menyaring harmonisa 8 kHz sehingga tegangan fundamental motor terbaca stabil dan akurat. Latihan: (1) Mengapa filter low-pass ini tidak boleh dibiarkan aktif saat mengukur sinyal audio 5 kHz? (2) Apa risiko jika terjadi transien di luar bandwidth AC meter?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip kerja filter analog internal.</p>

  <h4>Keterkaitan</h4>
  <p>Fitur industri utama Fluke 87V dalam pemeliharaan mesin pabrik. Bahasan ini dilanjutkan menuju "Fungsi Peak Capture (Min/Max 250 µs) dan relatif (REL Δ)".</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mematikan mode Low-Pass setelah mengukur VFD lalu mengukur rangkaian inverter 15 kHz.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi Peak Capture (Min/Max 250 µs) dan relatif (REL Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan mode REL Δ untuk meniadakan resistansi kabel uji serta Peak Capture untuk menangkap lonjakan transien singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Fungsi Peak Capture (Min/Max 250 µs) dan relatif (REL Δ) pada Bab 2 (Multimeter Digital (DMM): Tegangan, Arus, dan True-RMS) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada fungsi peak capture (min/max 250 µs) dan relatif (rel δ)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada fungsi peak capture (min/max 250 µs) dan relatif (rel δ) (acuan numerik: 200 ms, 250 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait fungsi peak capture (min/max 250 µs) dan relatif (rel δ)</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode REL menyimpan nilai pembacaan saat ini sebagai nol referensi baru. Mode Min/Max standar menangkap perubahan lebih dari 100–200 ms, sedangkan Peak Capture menangkap lonjakan hingga 250 µs. Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembacaan relatif = Nilai_ukur − Nilai_offset_REL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel probe memiliki resistansi kontak 0,18 Ω. Saat mengukur resistor shunt 1,00 Ω, meter terbaca 1,18 Ω. Setelah menyatukan kedua ujung probe dan menekan tombol REL, layar menjadi 0,00 Ω dan pengukuran berikutnya langsung menampilkan 1,00 Ω akurat. Latihan: (1) Berapa durasi pulsa minimum agar tertangkap mode Peak Capture Fluke 87V? (2) Mengapa mode REL berguna untuk mengukur kapasitansi kecil di orde pikofarad?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan fungsi trigger osiloskop untuk melihat bentuk gelombang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan kemampuan diagnostik tersembunyi pada DMM modern. Bahasan ini dilanjutkan menuju Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan mode Min/Max biasa (100 ms) untuk mendeteksi glitch brown-out selebar 1 ms.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: DMM: Resistansi, Kontinuitas, Dioda, dan Kapasitansi</h2></summary>

<p><strong>Catatan:</strong> Pengukuran komponen pasif dan semikonduktor tanpa daya (de-energized), efek jalur paralel in-circuit, serta batasan uji dioda/kapasitansi. Rujukan utama: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <details>
  <summary><h3>A. Pengukuran resistansi 2-kawat dan pengaruh jalur paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan pengukuran resistor ketika masih terpasang di atas papan PCB (in-circuit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran resistansi 2-kawat dan pengaruh jalur paralel pada Bab 3 (DMM: Resistansi, Kontinuitas, Dioda, dan Kapasitansi) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran resistansi 2-kawat dan pengaruh jalur paralel</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran resistansi 2-kawat dan pengaruh jalur paralel (acuan numerik: 50 MΩ, 0,2%, 100 kΩ, 50 kΩ, 100 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran resistansi 2-kawat dan pengaruh jalur paralel</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DMM mengukur resistansi dengan menyuntikkan arus uji konstan kecil I_uji dan membaca tegangan balik V = I_uji × R. Fluke 87V menjangkau hingga 50 MΩ (±0,2% + 1). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_ukur = R_target || R_jalur_lain ≤ R_target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Resistor 100 kΩ terpasang di PCB paralel dengan jalur lain setara 100 kΩ. DMM menampilkan 50 kΩ — setengah dari kode warnanya! Tidak boleh langsung menyimpulkan resistor rusak; angkat satu kaki resistor untuk mengukurnya terisolasi. Latihan: (1) Kapan hasil ukur in-circuit lebih besar dari nilai nominal resistor? (2) Hitung tegangan uji jika meter menyuntikkan 100 µA ke resistor 10 kΩ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jembatan Kelvin 4-kawat untuk resistansi mili-ohm.</p>

  <h4>Keterkaitan</h4>
  <p>Keterampilan diagnostik harian saat memeriksa komponen rusak. Bahasan ini dilanjutkan menuju "Uji kontinuitas (beep) dan ambang resistansi buzz".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur resistansi pada rangkaian yang masih diberi catu daya aktif sehingga pembacaan kacau atau meter rusak.</p>

  </details>

  <details>
  <summary><h3>B. Uji kontinuitas (beep) dan ambang resistansi buzz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan respons cepat buzzer kontinuitas untuk melacak jalur PCB terputus atau hubung singkat tanpa melihat layar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Uji kontinuitas (beep) dan ambang resistansi buzz pada Bab 3 (DMM: Resistansi, Kontinuitas, Dioda, dan Kapasitansi)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada uji kontinuitas (beep) dan ambang resistansi buzz</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada uji kontinuitas (beep) dan ambang resistansi buzz</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait uji kontinuitas (beep) dan ambang resistansi buzz</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kontinuitas menyuntikkan arus uji kecil dan membunyikan buzzer bila resistansi jalur berada di bawah ambang batas tertentu (umumnya ~20–50 Ω). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Deteksi cepat short circuit antar rel VCC dan GND sebelum papan baru dinyalakan pertama kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum menyalakan catu 5 V pada papan prototipe baru, teknisi selalu mengecek kontinuitas VCC–GND. Jika buzzer berbunyi terus-menerus, ada solder bridge atau kapasitor terbalik. Latihan: (1) Mengapa buzzer kontinuitas dapat berbunyi sesaat lalu mati ketika menyentuh kapasitor elektrolitik besar? (2) Mengapa pengukuran resistansi akurat tetap diperlukan untuk jalur trafo beresistansi 60 Ω?</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai ambang bunyi spesifik sedikit bervariasi antar merek DMM.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah wajib pertama (smoke test dingin) setiap perakitan elektronika. Bahasan ini dilanjutkan menuju "Uji sambungan dioda dan deteksi LED / transistor".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bunyi bip kontinuitas berarti resistansi tepat 0,0 Ω (padahal bisa saja 15–30 Ω yang bermasalah pada jalur daya).</p>

  </details>

  <details>
  <summary><h3>C. Uji sambungan dioda dan deteksi LED / transistor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan tegangan jatuh maju (V_f) sambungan PN untuk menguji dioda, Schottky, Zener, LED, serta BJT/MOSFET.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Uji sambungan dioda dan deteksi LED / transistor pada Bab 3 (DMM: Resistansi, Kontinuitas, Dioda, dan Kapasitansi) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada uji sambungan dioda dan deteksi led / transistor</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada uji sambungan dioda dan deteksi led / transistor (acuan numerik: 1 mA, 1 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait uji sambungan dioda dan deteksi led / transistor</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode dioda memaksa arus uji tetap (~0,5–1 mA) dan menampilkan tegangan jatuh hingga ~3 V (Fluke 87V resolusi 1 mV, rentang 3 V). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tipikal V_f: Schottky ~0,2–0,35 V; Silikon 1N4148 ~0,6–0,7 V; LED merah ~1,8–2,0 V; LED biru/putih ~2,6–3,2 V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji dioda silikon dalam dua arah: arah maju terbaca 0,624 V; arah balik terbaca 'OL' (open loop). Bila kedua arah terbaca 0,002 V, dioda mengalami hubung singkat (short). Bila keduanya 'OL', dioda putus (open). Latihan: (1) Mengapa LED putih kadang tampak redup atau tidak menyala saat diuji DMM murah ber-tegangan uji 2 V? (2) Bagaimana membedakan basis-kolektor dan basis-emiter BJT NPN dengan mode dioda?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kurva tracer I-V semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Metode paling cepat menguji kerusakan komponen aktif saat troubleshooting. Bahasan ini dilanjutkan menuju "Pengukuran kapasitansi dan keterbatasan ESR".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai mode resistansi biasa untuk menguji dioda (tegangan uji terlalu kecil sehingga sambungan tidak terbias maju).</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran kapasitansi dan keterbatasan ESR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kapasitor menggunakan mode pengisian arus konstan serta mengetahui kapan mode ini gagal mendeteksi kapasitor kering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran kapasitansi dan keterbatasan ESR pada Bab 3 (DMM: Resistansi, Kontinuitas, Dioda, dan Kapasitansi) (melibatkan Fluke 87V, SMPS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran kapasitansi dan keterbatasan esr</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran kapasitansi dan keterbatasan esr (acuan numerik: 9.999 µF, 1%, 470 µF, 420 µF, 22 pF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran kapasitansi dan keterbatasan esr</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DMM mengisi kapasitor dengan arus diketahui I dan mengukur waktu naik tegangan Δt: C = (I × Δt) / ΔV. Fluke 87V mengukur hingga 9.999 µF dengan akurasi ±(1% + 2). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C = I_uji × (t_akhir − t_awal) / ΔV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitor elektrolitik 470 µF yang kering (ESR membengkak dari 0,1 Ω menjadi 15 Ω) kadang masih terbaca ~420 µF di DMM biasa karena arus pengisian lambat! Akibatnya rangkaian SMPS tetap bermasalah walau kapasitas terlihat normal. Diperlukan ESR meter terpisah atau uji riak osiloskop. Latihan: (1) Mengapa kapasitor wajib dikosongkan (discharge) sebelum dihubungkan ke DMM? (2) Bagaimana mengimbangi kapasitansi kabel probe pada uji kapasitor 22 pF?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jembatan LCR frekuensi variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas instrumen DMM pada kapasitor catu daya. Bahasan ini dilanjutkan menuju "Pengukuran frekuensi, duty cycle, dan konduktansi (nS)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung kapasitor bank bertegangan sisa 300 V langsung ke port kapasitansi DMM tanpa pengosongan aman.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran frekuensi, duty cycle, dan konduktansi (nS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan penghitung frekuensi terintegrasi DMM untuk memverifikasi sinyal clock lambat dan kebocoran isolator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran frekuensi, duty cycle, dan konduktansi (nS) pada Bab 3 (DMM: Resistansi, Kontinuitas, Dioda, dan Kapasitansi) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran frekuensi, duty cycle, dan konduktansi (ns)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran frekuensi, duty cycle, dan konduktansi (ns) (acuan numerik: 200 kHz, 0,005%, 99,9%, 50 Hz, 50,01 Hz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran frekuensi, duty cycle, dan konduktansi (ns)</li>
    <li>Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluke 87V menyediakan counter frekuensi hingga 200 kHz (±0,005% + 1), duty cycle hingga 99,9%, serta konduktansi 60 nS (setara resistansi hingga puluhan GΩ untuk uji kebocoran). Sumber: Fluke 87V Industrial Multimeter Detailed Specifications Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G [nS] = 1 / R [GΩ]; 1 nS = 1.000 MΩ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur kristal PWM penggerak servo 50 Hz: DMM membaca frekuensi 50,01 Hz dan duty cycle 7,5% (pulsa 1,5 ms). Pengukuran ini akurat untuk gelombang bersih bertegangan stabil tanpa menyalakan osiloskop. Latihan: (1) Hitung resistansi ekuivalen untuk konduktansi 2 nS. (2) Mengapa pengukuran frekuensi DMM dapat meleset pada sinyal dengan derau atau offset DC besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas hingga 200 kHz (sinyal MHz wajib memakai osiloskop atau frequency counter).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan fitur lengkap multimeter digital modern. Bahasan ini dilanjutkan menuju Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai DMM frekuensi 200 kHz untuk memverifikasi osilator kristal 16 MHz mikrokontroler.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Arsitektur Osiloskop Digital (DSO) dan Bandwidth</h2></summary>

<p><strong>Catatan:</strong> Anatomi front-end analog, ADC 8-bit, aturan bandwidth (-3 dB) terhadap waktu naik sinyal, serta kalkulasi sample rate Nyquist. Rujukan utama: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <details>
  <summary><h3>A. Diagram blok DSO: front-end, ADC, memori akuisisi, dan layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri jalur sinyal mulai dari BNC input hingga tampilan gelombang pada layar LCD 800×480 piksel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Diagram blok DSO: front-end, ADC, memori akuisisi, dan layar pada Bab 4 (Arsitektur Osiloskop Digital (DSO) dan Bandwidth) (melibatkan Rigol DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada diagram blok dso: front-end, adc, memori akuisisi, dan layar</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada diagram blok dso: front-end, adc, memori akuisisi, dan layar (acuan numerik: 31,25 mV, 5 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait diagram blok dso: front-end, adc, memori akuisisi, dan layar</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal masuk melalui pelemah/penguat analog, dikonversi oleh ADC 8-bit menjadi deretan angka diskrit, disimpan sementara ke memori akuisisi (buffer), lalu dipetakan oleh prosesor ke layar. Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi vertikal ADC 8-bit = 2^8 = 256 level kuantisasi (pada skala 8 divisi vertikal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala 1 V/div (rentang penuh 8 divisi = 8 V pada Rigol DS1054Z), satu langkah kuantisasi ADC 8-bit adalah 8 V / 256 = 31,25 mV per LSB. Jika kita ingin melihat riak halus 5 mV, ubah skala vertikal ke 10 mV/div atau 20 mV/div agar seluruh rentang ADC termanfaatkan! Latihan: (1) Hitung resolusi LSB pada skala 50 mV/div (8 divisi penuh). (2) Mengapa memakai skala 10 V/div untuk sinyal 0,5 V menghasilkan gelombang bergerigi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur osiloskop 12-bit HD generasi terbaru.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi pemahaman fisika di balik pengaturan vertikal/horizontal panel depan. Bahasan ini dilanjutkan menuju "Bandwidth analog (−3 dB) dan waktu naik osiloskop".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan skala vertikal terlalu besar lalu memperbesar gambar lewat fitur zoom pasca-tangkapan (software zoom tidak menambah resolusi ADC).</p>

  </details>

  <details>
  <summary><h3>B. Bandwidth analog (−3 dB) dan waktu naik osiloskop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu naik tercepat yang dapat diukur akurat serta menggunakan aturan 5× bandwidth untuk gelombang kotak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Bandwidth analog (−3 dB) dan waktu naik osiloskop pada Bab 4 (Arsitektur Osiloskop Digital (DSO) dan Bandwidth) (melibatkan Rigol DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada bandwidth analog (−3 db) dan waktu naik osiloskop</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada bandwidth analog (−3 db) dan waktu naik osiloskop (acuan numerik: 3 dB, 70,7%, 50 MHz, 0,05 GHz, 7,0 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait bandwidth analog (−3 db) dan waktu naik osiloskop</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth (−3 dB) adalah frekuensi saat amplitudo gelombang sinus melemah menjadi 70,7% (−3 dB) dari nilai sebenarnya. Rigol DS1054Z memiliki bandwidth 50 MHz. Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_r_scope [ns] ≈ 0,35 / BW [GHz]; t_r_ukur = √(t_r_sinyal² + t_r_scope²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rigol DS1054Z (50 MHz = 0,05 GHz) memiliki waktu naik internal t_r_scope ≈ 0,35 / 0,05 = 7,0 ns. Bila mengukur sinyal digital ber-waktu naik 5 ns, tampilan di layar adalah √(5² + 7²) = 8,6 ns (galat +72%!). Agar galat di bawah 5%, t_r_scope harus ≤ t_r_sinyal / 3. Latihan: (1) Hitung bandwidth minimum osiloskop untuk mengukur sinyal t_r = 2 ns dengan galat ≤ 5%. (2) Mengapa gelombang kotak 50 MHz di osiloskop 50 MHz tampak seperti gelombang sinus?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi respons Gaussian orde pertama (0,35); beberapa DSO ultra-cepat memakai faktor 0,40–0,45.</p>

  <h4>Keterkaitan</h4>
  <p>Alasan utama mengapa membeli osiloskop 50 MHz tidak cukup untuk memverifikasi sinyal SPI 50 MHz. Bahasan ini dilanjutkan menuju "Sample rate real-time (GSa/s) dan pembagian antar kanal".</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli osiloskop 50 MHz untuk memeriksa gelombang kotak 50 MHz dengan harapan tepinya tetap tajam vertikal.</p>

  </details>

  <details>
  <summary><h3>C. Sample rate real-time (GSa/s) dan pembagian antar kanal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sampel per periode dan memantau penurunan sample rate saat 3 atau 4 kanal diaktifkan bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Sample rate real-time (GSa/s) dan pembagian antar kanal pada Bab 4 (Arsitektur Osiloskop Digital (DSO) dan Bandwidth) (melibatkan Rigol DS1054Z, DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada sample rate real-time (gsa/s) dan pembagian antar kanal</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada sample rate real-time (gsa/s) dan pembagian antar kanal (acuan numerik: 4 ns, 50 MHz, 20 ns, 200 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait sample rate real-time (gsa/s) dan pembagian antar kanal</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Nyquist mensyaratkan sample rate &gt; 2× frekuensi tertinggi sinyal; dalam praktik osiloskop disarankan ≥ 5–10× bandwidth. Rigol DS1054Z memakai ADC tunggal 1 GSa/s yang dibagi: 1 GSa/s (1 ch), 500 MSa/s (2 ch), dan 250 MSa/s (3/4 ch). Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_Nyquist = f_sample / 2; resolusi waktu antar sampel Δt = 1 / f_sample.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika 4 kanal DS1054Z aktif bersamaan (250 MSa/s), jarak antar sampel adalah 4 ns. Untuk sinyal sinus 50 MHz (periode 20 ns), hanya terdapat 5 sampel per siklus! Interpolasi sinc (sin x / x) membantu merekonstruksi sinus, tetapi pada pulsa transien sangat sempit diperlukan kehati-hatian. Latihan: (1) Hitung Δt saat hanya 1 kanal aktif (1 GSa/s). (2) Mengapa aliasing dapat menampilkan sinyal 200 MHz sebagai gelombang 50 MHz palsu?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mode equivalent-time sampling.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan hubungan langsung jumlah kanal aktif dengan ketajaman tangkapan. Bahasan ini dilanjutkan menuju "Kedalaman memori (Memory Depth) dan retensi sample rate".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan 4 kanal untuk mengukur sinyal cepat tunggal tanpa menyadari sample rate langsung turun menjadi seperempatnya.</p>

  </details>

  <details>
  <summary><h3>D. Kedalaman memori (Memory Depth) dan retensi sample rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara rentang waktu tangkapan (timebase), memory depth, dan sample rate aktual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kedalaman memori (Memory Depth) dan retensi sample rate pada Bab 4 (Arsitektur Osiloskop Digital (DSO) dan Bandwidth) (melibatkan DS1054Z, UART, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kedalaman memori (memory depth) dan retensi sample rate</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kedalaman memori (memory depth) dan retensi sample rate</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kedalaman memori (memory depth) dan retensi sample rate</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus emas DSO: Sample_Rate = Memory_Depth / Time_Window. Jika memori penuh saat timebase diperlebar, osiloskop otomatis MENURUNKAN sample rate! Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_capture = N_div_horizontal × (timebase / div); f_s_aktual = M_pts / T_capture.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>DS1054Z (1 kanal, 12 Mpts) disetel ke 100 ms/div (12 div = 1,2 detik total). Maka f_s_aktual turun menjadi 12.000.000 / 1,2 = 10 MSa/s (jauh di bawah 1 GSa/s!). Jika menggunakan memori kecil 12 kpts, sample rate jatuh menjadi hanya 10 kSa/s dan glitch hilang total. Latihan: (1) Hitung waktu tangkapan maksimum sambil menjaga 250 MSa/s pada 3 Mpts (4 kanal). (2) Mengapa memory depth besar sangat berharga untuk menangkap paket UART/SPI panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau memori akuisisi standar 12 Mpts.</p>

  <h4>Keterkaitan</h4>
  <p>Sering menjadi fitur paling diabaikan namun paling krusial saat debug sinyal langka. Bahasan ini dilanjutkan menuju "Waveform capture rate dan blind time (waktu buta)".</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka jendela waktu lebar (10 ms/div) lalu langsung mempercayai layar tanpa memeriksa angka 'Sa/s' aktif.</p>

  </details>

  <details>
  <summary><h3>E. Waveform capture rate dan blind time (waktu buta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menangkap glitch langka berdasarkan laju tangkapan bentuk gelombang per detik (wfms/s).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Waveform capture rate dan blind time (waktu buta) pada Bab 4 (Arsitektur Osiloskop Digital (DSO) dan Bandwidth) (melibatkan Rigol DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada waveform capture rate dan blind time (waktu buta)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada waveform capture rate dan blind time (waktu buta) (acuan numerik: 120 ns, 3,6 ms, 0,36%, 99,64%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait waveform capture rate dan blind time (waktu buta)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama DSO memproses dan menggambar data ke layar, input tidak direkam (blind time). Rigol DS1054Z memiliki capture rate hingga 30.000 wfms/s. Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio aktif = T_display × capture_rate; blind_time_% = (1 − rasio_aktif) × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada timebase 10 ns/div (jendela 120 ns) dan capture rate 30.000 wfms/s: total waktu yang terpantau tiap detik = 30.000 × 120 ns = 3,6 ms (hanya 0,36%!). Artinya 99,64% waktu adalah waktu buta! Mode persistence atau pulse-width trigger sangat penting untuk menangkap glitch langka. Latihan: (1) Hitung persentase waktu aktif jika timebase 1 µs/div pada 30.000 wfms/s. (2) Mengapa mode trigger Normal lebih aman daripada Auto untuk menunggu pulsa langka?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung distribusi probabilitas Poisson waktu tunggu glitch.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman kebutuhan trigger tingkat lanjut di bab 6. Bahasan ini dilanjutkan menuju Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap mata manusia langsung melihat glitch 1-kali-per-menit hanya dengan menatap layar mode Auto.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Probe Osiloskop, Kompensasi, dan Pengukuran Aman</h2></summary>

<p><strong>Catatan:</strong> Memahami redaman probe 1× vs 10×, kapasitansi parasitik, kompensasi kapasitor trimmer, efek induktansi klip ground panjang, serta differential probe. Rujukan utama: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal.</p>

  <details>
  <summary><h3>A. Perbedaan probe pasif 1× vs 10× (impedansi dan bandwidth)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbandingan bandwidth dan pembebanan kapasitif antara mode probe 1× dan 10×.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbedaan probe pasif 1× vs 10× (impedansi dan bandwidth) pada Bab 5 (Probe Osiloskop, Kompensasi, dan Pengukuran Aman)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbedaan probe pasif 1× vs 10× (impedansi dan bandwidth)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbedaan probe pasif 1× vs 10× (impedansi dan bandwidth) (acuan numerik: 9 MΩ, 10 MΩ, 1 MΩ, 120 pF, 10 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbedaan probe pasif 1× vs 10× (impedansi dan bandwidth)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Probe 10× menyisipkan resistor 9 MΩ paralel kapasitor kecil di ujung probe sehingga total impedansi masukan menjadi 10 MΩ (10× lebih ringan bebannya daripada 1 MΩ mode 1×) dan memperluas bandwidth penuh. Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagi tegangan 10×: V_scope = V_ujung × (1 MΩ / (9 MΩ + 1 MΩ)) = 0,1 × V_ujung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mode 1×, kapasitansi kabel probe (~80–120 pF) langsung membebani rangkaian sehingga bandwidth anjlok menjadi ~6–10 MHz! Pada mode 10×, kapasitansi beban turun drastis menjadi ~12–18 pF dan bandwidth penuh 50–100 MHz tercapai. Latihan: (1) Kapan mode 1× justru masih berguna? (2) Apa akibat jika sakelar probe di 10× tetapi menu osiloskop lupa diubah dari 1×?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau probe pasif standar 10 MΩ.</p>

  <h4>Keterkaitan</h4>
  <p>Kebiasaan dasar wajib: selalu mulai dari posisi 10×. Bahasan ini dilanjutkan menuju "Prosedur kompensasi probe 10× (under vs over-compensated)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur osilator kristal 16 MHz memakai probe 1× sehingga beban kapasitif 100 pF langsung mematikan osilasi.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur kompensasi probe 10× (under vs over-compensated)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan kapasitor trimmer probe terhadap sinyal kalibrasi 1 kHz osiloskop agar respons datar di seluruh frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Prosedur kompensasi probe 10× (under vs over-compensated) pada Bab 5 (Probe Osiloskop, Kompensasi, dan Pengukuran Aman) (melibatkan DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada prosedur kompensasi probe 10× (under vs over-compensated)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada prosedur kompensasi probe 10× (under vs over-compensated) (acuan numerik: 1 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait prosedur kompensasi probe 10× (under vs over-compensated)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompensasi ideal tercapai ketika C_probe × R_probe = C_scope × R_scope. Kurang kompensasi membuat sudut gelombang kotak membulat (melemahkan frekuensi tinggi); kelebihan kompensasi menimbulkan overshoot runcing. Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio RC seimbang: 9 MΩ × C_p = 1 MΩ × (C_in + C_kabel).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>DS1054Z menyediakan terminal keluaran kalibrasi 3 Vpp / 1 kHz di panel depan. Hubungkan probe 10×, atur skala vertikal agar gelombang jelas, lalu putar sekrup trimmer perlahan hingga tepi atas dan bawah gelombang kotak tepat mendatar tanpa lengkungan maupun paku. Latihan: (1) Gambar bentuk gelombang kotak under-compensated dan over-compensated. (2) Mengapa probe wajib dikompensasi ulang saat dipindahkan ke kanal atau osiloskop berbeda?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup probe aktif FET berkapasitansi &lt;1 pF.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah wajib pertama sebelum memulai sesi pengukuran presisi. Bahasan ini dilanjutkan menuju "Efek induktansi klip buaya ground panjang dan spring ground".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan rangkaian catu daya mengalami ringing padahal probe 10× sendiri yang belum terkompensasi.</p>

  </details>

  <details>
  <summary><h3>C. Efek induktansi klip buaya ground panjang dan spring ground</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi resonansi parasitik yang diciptakan kabel ground 15 cm ketika mengukur sinyal cepat/riak SMPS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Efek induktansi klip buaya ground panjang dan spring ground pada Bab 5 (Probe Osiloskop, Kompensasi, dan Pengukuran Aman) (melibatkan SMPS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada efek induktansi klip buaya ground panjang dan spring ground</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada efek induktansi klip buaya ground panjang dan spring ground (acuan numerik: 15 pF, 118,6 MHz, 400 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait efek induktansi klip buaya ground panjang dan spring ground</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel ground standar (~10–15 cm) memiliki induktansi parasitik ~100–150 nH. Bersama kapasitansi probe (~15 pF), terbentuk rangkaian resonansi LC yang berdering (ringing) palsu di layar! Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_res = 1 / (2π × √(L_ground × C_probe)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan L_ground = 120 nH dan C_probe = 15 pF: f_res = 1 / (2π × √(120e-9 × 15e-12)) = 118,6 MHz! Ketika mengukur pulsa switching SMPS cepat, layar menampilkan ringing besar palsu yang sebenarnya tidak ada di papan. Menggunakan pegas ground pendek (ground spring, L ~10 nH) langsung menggeser f_res ke lebih dari 400 MHz dan menampakkan sinyal asli! Latihan: (1) Hitung f_res jika L_ground dipangkas menjadi 15 nH. (2) Mengapa mengukur riak SMPS wajib memakai teknik tip-and-barrel?</p>

  <h4>Batas Cakupan</h4>
  <p>Model resonansi LC sederhana tanpa peredaman resistansi kabel.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu rahasia lapangan paling penting dalam pengukuran daya dan digital. Bahasan ini dilanjutkan menuju "Pengukuran diferensial (Ch1 − Ch2) vs differential probe".</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit klip ground panjang 15 cm di ujung PCB lalu menambahkan banyak kapasitor snubber hanya untuk melawan ringing palsu.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran diferensial (Ch1 − Ch2) vs differential probe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur tegangan mengambang antara dua titik non-ground secara aman tanpa membahayakan chasis osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran diferensial (Ch1 − Ch2) vs differential probe pada Bab 5 (Probe Osiloskop, Kompensasi, dan Pengukuran Aman) (melibatkan CMRR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran diferensial (ch1 − ch2) vs differential probe</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran diferensial (ch1 − ch2) vs differential probe (acuan numerik: 200 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran diferensial (ch1 − ch2) vs differential probe</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghubungkan kedua klip ground ke referensi GND umum papan, fitur Math (Ch1 − Ch2) menampilkan beda potensial V_A − V_B tanpa menjepit ground probe ke simpul bertegangan. Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_diff = V_Ch1 − V_Ch2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengukur jatuh tegangan pada resistor shunt high-side 0,1 Ω yang berada di rel +12 V, pasang probe Ch1 di sisi input shunt (+12,0 V) dan Ch2 di sisi beban (+11,8 V), klip ground tetap di GND. Math (Ch1 − Ch2) menampilkan 200 mV (arus 2 A) dengan aman. Latihan: (1) Apa keterbatasan CMRR metode Ch1 − Ch2 dibanding active differential probe khusus? (2) Mengapa gain kedua probe harus terkalibrasi sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau tegangan rendah aman; pengukuran tegangan tinggi AC tetap wajib memakai probe diferensial terisolasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif praktis di laboratorium saat tidak tersedia active differential probe. Bahasan ini dilanjutkan menuju "Pemilihan mode kopling input: DC, AC, dan GND".</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan koneksi ground bumi colokan AC osiloskop (sangat berbahaya bagi keselamatan jiwa!).</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan mode kopling input: DC, AC, dan GND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kopling AC untuk memperbesar riak kecil puluhan milivolt di atas tegangan offset DC tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pemilihan mode kopling input: DC, AC, dan GND pada Bab 5 (Probe Osiloskop, Kompensasi, dan Pengukuran Aman)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pemilihan mode kopling input: dc, ac, dan gnd</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pemilihan mode kopling input: dc, ac, dan gnd (acuan numerik: 10 Hz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pemilihan mode kopling input: dc, ac, dan gnd</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kopling DC melewatkan seluruh komponen frekuensi termasuk tegangan DC rata-rata. Kopling AC menyisipkan kapasitor seri (memblokir DC, hanya melewatkan perubahan &gt;~10 Hz). Mode GND memutus input luar untuk menyetel posisi garis nol volt. Sumber: Rigol DS1054Z Specification Sheet; praktik rekayasa integritas sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: riak 40 mVpp di atas DC 12,0 V tidak terlihat jelas di 5 V/div kopling DC; pindah ke kopling AC lalu turunkan ke 10 mV/div!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada catu daya switching 5,0 V, batas spesifikasi riak adalah 50 mVpp. Memakai kopling AC 20 mV/div langsung menampilkan bentuk gelombang gergaji pengisian/pengosongan kapasitor keluaran dengan jelas dan resolusi ADC penuh. Latihan: (1) Mengapa kopling AC merusak bentuk gelombang pulsa PWM duty cycle rendah? (2) Kapan mode GND sangat membantu saat mengkalibrasi offset nol layar?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling terminasi 50 Ω internal osiloskop kelas atas.</p>

  <h4>Keterkaitan</h4>
  <p>Memaksimalkan penggunaan resolusi 8-bit ADC DS1054Z. Bahasan ini dilanjutkan menuju Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kopling AC saat ingin memeriksa nilai tegangan rata-rata logika TTL atau reset aktif-rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sistem Trigger, Akuisisi, dan Pengukuran Osiloskop</h2></summary>

<p><strong>Catatan:</strong> Penguasaan trigger Edge, Pulse Width, Holdoff, mode Auto/Normal/Single, pengukuran kursor, dan pemanfaatan FFT dasar di osiloskop. Rujukan utama: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <details>
  <summary><h3>A. Prinsip kerja trigger Edge dan pemilihan mode Auto/Normal/Single</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghentikan gelombang berulang atau menangkap tepat satu kejadian tunggal (one-shot) tanpa gambar berjalan liar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Prinsip kerja trigger Edge dan pemilihan mode Auto/Normal/Single pada Bab 6 (Sistem Trigger, Akuisisi, dan Pengukuran Osiloskop)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada prinsip kerja trigger edge dan pemilihan mode auto/normal/single</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada prinsip kerja trigger edge dan pemilihan mode auto/normal/single</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait prinsip kerja trigger edge dan pemilihan mode auto/normal/single</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trigger Edge mengunci akuisisi saat sinyal melintasi level tegangan tertentu pada arah naik (rising) atau turun (falling). Auto tetap memperbarui layar walau tanpa trigger; Normal membeku menunggu trigger valid; Single menangkap 1 event lalu berhenti. Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Posisi trigger level optimal umumnya di tengah amplitudo sinyal (50% untuk digital).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menangkap urutan lonjakan arus saat papan pertama kali dinyalakan (hanya terjadi 1 kali), atur trigger Rising Edge pada 1,5 V, mode SINGLE, dan timebase 1 ms/div. Begitu tombol power ditekan, seluruh urutan start-up tersimpan utuh di memori akuisisi. Latihan: (1) Mengapa mode Auto menyulitkan penangkapan pulsa intermiten yang hanya muncul tiap 5 detik? (2) Di mana posisi layar referensi t = 0 pada pengaturan pre-trigger?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas trigger zona layar sentuh kelas atas.</p>

  <h4>Keterkaitan</h4>
  <p>Fitur paling vital yang membedakan osiloskop modern dari sekadar penampil gelombang acak. Bahasan ini dilanjutkan menuju "Pulse Width trigger dan Holdoff untuk sinyal berulang kompleks".</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan tombol STOP secara manual dengan harapan dapat menangkap event transien 1 milidetik.</p>

  </details>

  <details>
  <summary><h3>B. Pulse Width trigger dan Holdoff untuk sinyal berulang kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap glitch pulsa terlalu sempit atau mengunci burst paket data serial agar tidak bergetar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pulse Width trigger dan Holdoff untuk sinyal berulang kompleks pada Bab 6 (Sistem Trigger, Akuisisi, dan Pengukuran Osiloskop) (melibatkan DS1054Z, UART)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pulse width trigger dan holdoff untuk sinyal berulang kompleks</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pulse width trigger dan holdoff untuk sinyal berulang kompleks (acuan numerik: 8 ns, 16 ns, 1 µs, 50 ns, 200 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pulse width trigger dan holdoff untuk sinyal berulang kompleks</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulse Width trigger aktif hanya jika lebar pulsa lebih kecil, lebih besar, atau sama dengan batas waktu (misal 8 ns–10 s pada DS1054Z). Trigger Holdoff memaksa osiloskop mengabaikan trigger sementara setelah satu akuisisi (16 ns–10 s). Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur Holdoff lebih besar dari durasi burst paket namun lebih kecil dari jeda antar paket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jalur digital normal mengirim pulsa 1 µs, namun sesekali muncul glitch 50 ns yang mereset CPU. Mengatur Pulse Width trigger 'kurang dari 200 ns' langsung mengisolasi glitch 50 ns tersebut tepat di tengah layar! Latihan: (1) Mengapa paket UART 8-bit bergetar pada trigger Edge biasa? (2) Berapa kira-kira nilai Holdoff untuk paket berdurasi 1 ms yang berulang setiap 10 ms?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada trigger umum standar bawaan DS1054Z.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah osiloskop menjadi alat pemburu bug intermiten yang sangat tajam. Bahasan ini dilanjutkan menuju "Mode akuisisi: Normal, Average, dan Peak Detect".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengenal trigger Edge sepanjang waktu sehingga kesulitan mengunci sinyal burst komunikasi.</p>

  </details>

  <details>
  <summary><h3>C. Mode akuisisi: Normal, Average, dan Peak Detect</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih mode akuisisi tepat untuk menyingkirkan derau acak (Average) atau menangkap pulsa jarum sempit (Peak Detect).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mode akuisisi: Normal, Average, dan Peak Detect pada Bab 6 (Sistem Trigger, Akuisisi, dan Pengukuran Osiloskop) (melibatkan DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mode akuisisi: normal, average, dan peak detect</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mode akuisisi: normal, average, dan peak detect (acuan numerik: 4 ns, 12 dB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mode akuisisi: normal, average, dan peak detect</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Normal menampilkan sampel asli. Average merata-ratakan N tangkapan berulang untuk menaikkan SNR (faktor √N). Peak Detect menyimpan nilai min/max selama interval waktu untuk memastikan glitch sangat sempit (4 ns pada DS1054Z) tetap terlihat walau di timebase lambat. Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penurunan derau acak Gaussian pada mode Average ≈ 1 / √N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Merata-ratakan 16 tangkapan (N = 16) memangkas derau acak hingga 1/4 (−12 dB), menampakkan gelombang sinus lemah yang sebelumnya tenggelam di lantai derau. Sebaliknya, pada pencarian glitch di 1 ms/div, wajib gunakan Peak Detect. Latihan: (1) Berapa kali pengurangan derau jika N = 64? (2) Mengapa mode Average dilarang dipakai untuk menangkap event tunggal (one-shot)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mode High-Res (Hi-Res boxcar averaging).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan akurasi visualisasi sinyal nyata. Bahasan ini dilanjutkan menuju "Pengukuran otomatis vs kursor manual".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode Average saat sinyal tidak sinkron sehingga bentuk gelombang malah melebur menjadi garis rata nol.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran otomatis vs kursor manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kursor waktu/tegangan untuk mengukur selisih fase, waktu naik, dan frekuensi dengan kesadaran atas akurasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran otomatis vs kursor manual pada Bab 6 (Sistem Trigger, Akuisisi, dan Pengukuran Osiloskop)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran otomatis vs kursor manual</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran otomatis vs kursor manual (acuan numerik: 20 µs, 2,5 µs, 5 µs, 50 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran otomatis vs kursor manual</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran otomatis menghitung statistik langsung dari buffer/layar (Vpp, Vrms, Freq, Rise Time, Duty Cycle). Kursor manual memberi kendali penuh pada titik spesifik (misal antara puncak lonjakan ke tepi clock). Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi = 1 / Δt; Beda fase [°] = (Δt / T) × 360°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua gelombang sinus berperiode T = 20 µs memiliki pergeseran puncak Δt = 2,5 µs. Beda fase = (2,5 / 20) × 360° = 45°. Menggunakan kursor manual memastikan pengukuran tepat pada titik silang nol bebas distorsi puncak. Latihan: (1) Hitung beda fase jika Δt = 5 µs pada frekuensi 50 kHz. (2) Mengapa pengukuran otomatis 'Vmax' dapat menipu saat ada 1 spike ringing tipis?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau analisis domain waktu dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembacaan osiloskop ke perhitungan teori rangkaian. Bahasan ini dilanjutkan menuju "Analisis spektrum sederhana (FFT) di osiloskop".</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka otomatis 'Freq' pada sinyal penuh derau tanpa mengecek bentuk gelombangnya sendiri.</p>

  </details>

  <details>
  <summary><h3>E. Analisis spektrum sederhana (FFT) di osiloskop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat komponen harmonisa utama dari sinyal switching atau audio menggunakan fungsi FFT bawaan osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Analisis spektrum sederhana (FFT) di osiloskop pada Bab 6 (Sistem Trigger, Akuisisi, dan Pengukuran Osiloskop) (melibatkan FFT)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada analisis spektrum sederhana (fft) di osiloskop</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada analisis spektrum sederhana (fft) di osiloskop (acuan numerik: 1 MHz, 3 MHz, 9,5 dB, 5 MHz, 14 dB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait analisis spektrum sederhana (fft) di osiloskop</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fast Fourier Transform (FFT) mengubah tangkapan domain waktu menjadi magnitudo terhadap frekuensi (dBV/dBm). Jendela pembobotan (Hanning, Hamming, Blackman, Rectangle) menekan kebocoran spektrum. Sumber: Rigol DS1054Z Specification Sheet (DS1000Z Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi frekuensi Δf = f_sample / N_FFT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal kotak 1 MHz diamati memakai FFT dengan jendela Hanning. Tampak puncak fundamental kuat di 1 MHz, diikuti harmonisa ganjil di 3 MHz (−9,5 dB), 5 MHz (−14 dB), dan 7 MHz (−17 dB). Berguna untuk memeriksa sumber EMI dasar di meja kerja. Latihan: (1) Mengapa batas cakupan buku ini memisahkan spectrum analyzer khusus ke cabang Telekomunikasi? (2) Apa perbedaan jendela Hanning vs Rectangle?</p>

  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas spectrum analyzer RF khusus (dibahas di cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Batas Cakupan buku sambil tetap memberi nilai praktis FFT bawaan DSO. Bahasan ini dilanjutkan menuju Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan FFT osiloskop 8-bit (~45 dB dynamic range) untuk uji sertifikasi EMI resmi yang menuntut dynamic range &gt;90 dB.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Logic Analyzer: Sampling, Threshold, dan Kapasitas Kanal</h2></summary>

<p><strong>Catatan:</strong> Bagaimana logic analyzer berbeda dari osiloskop, pemanfaatan komparator 1-bit, pemilihan tegangan ambang, serta studi Saleae Logic Pro 8. Rujukan utama: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <details>
  <summary><h3>A. Perbedaan mendasar logic analyzer vs osiloskop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih alat yang tepat: osiloskop untuk integritas sinyal analog, logic analyzer untuk protokol dan waktu banyak kanal digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbedaan mendasar logic analyzer vs osiloskop pada Bab 7 (Logic Analyzer: Sampling, Threshold, dan Kapasitas Kanal) (melibatkan SPI, I2C)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbedaan mendasar logic analyzer vs osiloskop</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbedaan mendasar logic analyzer vs osiloskop (acuan numerik: 12 bit, 0x00)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbedaan mendasar logic analyzer vs osiloskop</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Osiloskop merekam tegangan analog kontinu (8–12 bit) pada sedikit kanal (2–4 ch). Logic analyzer mencuplik status biner 0/1 (komparator 1-bit) pada banyak kanal (8–64+ ch) dengan memori tangkapan sangat panjang. Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Trade-off: logic analyzer kehilangan informasi analog (ringing, rise time, level 1,5 V), tetapi unggul dalam durasi rekam dan decoding protokol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat bus SPI tiba-tiba mengembalikan data 0x00, logic analyzer langsung merekam 10 menit transaksi I2C/SPI untuk mencari perintah mana yang salah. Namun bila ada dugaan sinyal MISO tidak mencapai 3,3 V atau mengalami ringing, wajib beralih ke osiloskop! Latihan: (1) Alat mana yang dipakai untuk mendeteksi bus contention 1,5 V? (2) Alat mana yang dipakai untuk merekam 500 paket CAN bus berurutan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup Logic Analyzer modular rack-mount kelas server.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kedua instrumen sebagai pasangan saling melengkapi di meja kerja. Bahasan ini dilanjutkan menuju "Mode Asynchronous (Timing) vs Synchronous (State) sampling".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai logic analyzer untuk mendiagnosis masalah tegangan jatuh, ringing, atau pantulan PCB.</p>

  </details>

  <details>
  <summary><h3>B. Mode Asynchronous (Timing) vs Synchronous (State) sampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara mencuplik dengan clock internal cepat (timing) atau dengan clock milik rangkaian target (state).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mode Asynchronous (Timing) vs Synchronous (State) sampling pada Bab 7 (Logic Analyzer: Sampling, Threshold, dan Kapasitas Kanal) (melibatkan SPI, Logic Pro 8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mode asynchronous (timing) vs synchronous (state) sampling</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mode asynchronous (timing) vs synchronous (state) sampling (acuan numerik: 10 MHz, 10 ns, 50 MHz, 2 ns, 25 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mode asynchronous (timing) vs synchronous (state) sampling</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode timing memakai clock internal sendiri (misal 100–500 MSPS) untuk menangkap durasi pulsa dan glitch. Mode state memakai tepi clock sistem target (CLK) agar setiap sampel tepat mewakili 1 transaksi bus. Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis mode timing: f_sample ≥ 5×–10× laju transisi data tercepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bus SPI 10 MHz, Saleae Logic Pro 8 pada mode timing 100 MSPS memberi resolusi 10 ns (10 sampel per periode clock) — cukup jernih melihat relasi fase CPOL/CPHA. Pada kecepatan tinggi lebih dari 50 MHz, disarankan 500 MSPS (resolusi 2 ns). Latihan: (1) Hitung jumlah sampel per periode untuk SPI 25 MHz @ 500 MSPS. (2) Mengapa mode state berguna saat menginspeksi bus alamat mikroprosesor?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada USB logic analyzer modern yang umumnya berbasis timing cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pengaturan sample rate minimum sebelum merekam. Bahasan ini dilanjutkan menuju "Pemilihan tegangan ambang (logic threshold)".</p>

  <h4>Kesalahan umum</h4>
  <p>Merekam sinyal SPI 20 MHz pada sample rate 25 MSPS sehingga hampir seluruh bit terbaca korup karena aliasing.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan tegangan ambang (logic threshold)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyetel tegangan ambang komparator logic analyzer agar sesuai keluarga logika 1,2 V, 1,8 V, 2,5 V, 3,3 V, atau 5,0 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pemilihan tegangan ambang (logic threshold) pada Bab 7 (Logic Analyzer: Sampling, Threshold, dan Kapasitas Kanal) (melibatkan Logic Pro 8, TTL, CMOS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pemilihan tegangan ambang (logic threshold)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pemilihan tegangan ambang (logic threshold)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pemilihan tegangan ambang (logic threshold)</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saleae Logic Pro 8 mendukung standar IO digital 1,2 V, 1,8 V, 2,5 V, 3,3 V, 5,0 V, RS-232, dan +12 V TTL. Ambang umumnya disetel di sekitar V_DD / 2 (atau 1,4 V untuk TTL). Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas ideal CMOS: V_threshold ≈ 0,5 × V_DD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika papan target memakai logika 1,8 V tetapi perangkat lunak logic analyzer masih disetel ke ambang 3,3 V (~1,65 V), noise kecil bisa memicu transisi palsu atau sinyal gagal melintasi ambang tinggi. Mengubah profil ke '1,8 V' segera menampilkan gelombang bersih. Latihan: (1) Berapa titik ambang tipikal untuk sinyal logika CMOS 3,3 V? (2) Apa risiko jika ambang terlalu dekat dengan tegangan V_OL?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup deteksi sinyal diferensial murni tanpa adaptor.</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan pengaturan paling sering saat merekam papan modern bertegangan rendah. Bahasan ini dilanjutkan menuju "Studi spesifikasi Saleae Logic Pro 8 (digital dan analog)".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengaturan default 5 V/TTL saat merekam bus I2C atau QSPI bertegangan 1,8 V.</p>

  </details>

  <details>
  <summary><h3>D. Studi spesifikasi Saleae Logic Pro 8 (digital dan analog)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung trade-off jumlah kanal aktif terhadap sample rate maksimum USB 3.0 pada Saleae Logic Pro 8.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi spesifikasi Saleae Logic Pro 8 (digital dan analog) pada Bab 7 (Logic Analyzer: Sampling, Threshold, dan Kapasitas Kanal) (melibatkan Logic Pro 8, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi spesifikasi saleae logic pro 8 (digital dan analog)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi spesifikasi saleae logic pro 8 (digital dan analog) (acuan numerik: 100 MHz, 2 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi spesifikasi saleae logic pro 8 (digital dan analog)</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datasheet Saleae Logic Pro 8: 8 kanal digital/analog berbagi. Digital maks 500 MSPS (4 ch) / 100 MSPS (8 ch), bandwidth digital 100 MHz square wave @ 500 MSPS. Analog maks 50 MSPS (3 ch) / 12,5 MSPS (8 ch), ADC 12-bit (4,88 mV/LSB, −10 V hingga +10 V). Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi analog 12-bit = 20 V / 4.096 ≈ 4,88 mV per LSB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mengaktifkan hanya 4 kanal digital untuk SPI (MOSI, MISO, SCK, CS), seluruh bandwidth USB 3.0 difokuskan untuk sample rate 500 MSPS (resolusi 2 ns). Mengaktifkan 8 kanal analog bersamaan menurunkannya ke 12,5 MSPS. Latihan: (1) Mengapa USB 3.0 wajib untuk mencapai 500 MSPS? (2) Sebutkan keunggulan mengaktifkan 1 kanal analog bersama 4 kanal digital (mixed-signal debug).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka mengacu langsung ke fact sheet resmi Saleae Logic Pro 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh konkret kapabilitas logic analyzer USB profesional. Bahasan ini dilanjutkan menuju "Keterbatasan bandwidth kabel dan efek kapasitansi input".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencolokkan logic analyzer USB 3.0 ke port USB 2.0 hub lalu bingung mengapa opsi 500 MSPS terkunci.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan bandwidth kabel dan efek kapasitansi input</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh kabel klip (grabber) logic analyzer terhadap bus berkecepatan tinggi di atas 25 MHz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keterbatasan bandwidth kabel dan efek kapasitansi input pada Bab 7 (Logic Analyzer: Sampling, Threshold, dan Kapasitas Kanal) (melibatkan I2C)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keterbatasan bandwidth kabel dan efek kapasitansi input</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keterbatasan bandwidth kabel dan efek kapasitansi input (acuan numerik: 400 kHz, 80 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keterbatasan bandwidth kabel dan efek kapasitansi input</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seperti probe osiloskop, kabel klip logic analyzer juga menambah kapasitansi parasitik dan induktansi ground. Sambungkan pin GND logic analyzer sedekat mungkin ke GND chip target. Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas praktis kabel grabber tunggal tanpa terminasi khusus biasanya aman hingga ~25–50 MHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bus I2C 400 kHz memiliki tepi lambat sehingga tahan terhadap kabel grabber panjang 20 cm. Sebaliknya, bus QSPI 80 MHz dapat langsung gagal bekerja ketika ditempeli klip kabel panjang tanpa ground pendek. Latihan: (1) Mengapa menyambung 1 kabel ground tunggal untuk 8 sinyal cepat rentan memicu crosstalk antar kanal? (2) Kapan mixed-signal oscilloscope (MSO) lebih unggul dibanding USB logic analyzer?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas probe diferensial Mictor kelas atas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan papan target saat proses debugging. Bahasan ini dilanjutkan menuju Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan seluruh 8 kabel sinyal tanpa menyambungkan kabel referensi GND ke papan target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Decoding Protokol Digital: UART, I2C, dan SPI</h2></summary>

<p><strong>Catatan:</strong> Penggunaan logic analyzer dan osiloskop untuk mendekode bingkai data serial, mendeteksi kesalahan baud rate, NACK I2C, dan fase CPOL/CPHA SPI. Rujukan utama: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <details>
  <summary><h3>A. Decoding bingkai UART (8N1) dan pengukuran baud rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur lebar satu bit pada sinyal serial untuk memverifikasi baud rate aktual serta menghitung persentase error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Decoding bingkai UART (8N1) dan pengukuran baud rate pada Bab 8 (Decoding Protokol Digital: UART, I2C, dan SPI) (melibatkan UART)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada decoding bingkai uart (8n1) dan pengukuran baud rate</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada decoding bingkai uart (8n1) dan pengukuran baud rate (acuan numerik: 8 bit, 8,68 µs, 1 bit, 9,05 µs, 4,1%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait decoding bingkai uart (8n1) dan pengukuran baud rate</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UART bersifat asinkron (tanpa jalur clock). Kondisi idle berada di HIGH (1), diikuti 1 start bit LOW (0), 8 bit data (LSB duluan), paritas opsional, dan 1 stop bit HIGH (1). Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baud_aktual = 1 / T_bit; Error_% = ((Baud_aktual − Baud_target) / Baud_target) × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal UART 115.200 bps seharusnya memiliki T_bit = 1 / 115.200 = 8,68 µs. Di layar logic analyzer terukur lebar 1 bit = 9,05 µs (Baud_aktual = 110.497 bps, error = −4,1%!). Kesalahan lebih dari ±2% menjelaskan mengapa karakter di terminal muncul acak. Latihan: (1) Hitung lebar 1 bit ideal untuk 9.600 bps. (2) Mengapa data UART dikirim dari LSB terlebih dahulu?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar level tegangan RS-232 ±12 V secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Masalah komunikasi serial paling sering ditemui saat menghidupkan papan mikrokontroler. Bahasan ini dilanjutkan menuju "Decoding I2C: Start, Alamat 7-bit, R/W, ACK/NACK".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur baud rate dari satu karakter panjang alih-alih lebar pulsa bit tunggal tersempit.</p>

  </details>

  <details>
  <summary><h3>B. Decoding I2C: Start, Alamat 7-bit, R/W, ACK/NACK</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi Start/Stop, membaca alamat perangkat 7-bit, serta melacak mengapa perangkat mengembalikan NACK.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Decoding I2C: Start, Alamat 7-bit, R/W, ACK/NACK pada Bab 8 (Decoding Protokol Digital: UART, I2C, dan SPI) (melibatkan I2C, Logic Pro 8, EEPROM, 24LC256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada decoding i2c: start, alamat 7-bit, r/w, ack/nack</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada decoding i2c: start, alamat 7-bit, r/w, ack/nack (acuan numerik: 0xEC, 0x76, 0x77, 0x50)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait decoding i2c: start, alamat 7-bit, r/w, ack/nack</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I2C memakai dua jalur open-drain (SDA, SCL). Start terjadi saat SDA turun ketika SCL tinggi; Stop saat SDA naik ketika SCL tinggi. Bit ke-9 tiap byte adalah ACK (LOW) atau NACK (HIGH). Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai alamat 7-bit di software sering berbeda dari 8-bit tergeser (addr_8bit = (addr_7bit &lt;&lt; 1) | R/W).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Papan sensor I2C tidak merespons. Rekam dengan Saleae Logic Pro 8 menunjukkan master mengirim alamat 8-bit 0xEC (7-bit 0x76 + Write), tetapi bit ke-9 berada di HIGH (NACK). Penyebab cepat terisolasi: alamat sensor seharusnya 0x77 atau jalur daya sensor mati! Latihan: (1) Hitung alamat 8-bit tulis dan baca untuk alamat 7-bit 0x50 (EEPROM 24LC256). (2) Bagaimana mendeteksi waktu naik pull-up I2C terlalu lambat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis bentuk kurva RC pull-up (wajib pakai osiloskop).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pemahaman perangkat Buku 31 (24LC256) dengan teknik diagnostik Buku 33. Bahasan ini dilanjutkan menuju "Decoding SPI: mode CPOL/CPHA dan kesalahan /CS".</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung membaca alamat 7-bit vs 8-bit sehingga terus menyalahkan kabel SDA/SCL.</p>

  </details>

  <details>
  <summary><h3>C. Decoding SPI: mode CPOL/CPHA dan kesalahan /CS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keselarasan fase clock-data (Mode 0–3) dan mendeteksi sinyal /CS terlepas terlalu dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Decoding SPI: mode CPOL/CPHA dan kesalahan /CS pada Bab 8 (Decoding Protokol Digital: UART, I2C, dan SPI) (melibatkan SPI, W25Q128JV, I2C)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada decoding spi: mode cpol/cpha dan kesalahan /cs</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada decoding spi: mode cpol/cpha dan kesalahan /cs (acuan numerik: 1 bit, 0xEF, 0xDE, 0xEF4018)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait decoding spi: mode cpol/cpha dan kesalahan /cs</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SPI adalah protokol sinkron full-duplex 4-kawat (SCK, MOSI, MISO, /CS). CPOL menentukan level idle clock (0=LOW, 1=HIGH); CPHA menentukan tepi pencuplikan data (0=tepi pertama, 1=tepi kedua). Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mode 0: CPOL=0, CPHA=0 (cuplik tepi naik); Mode 3: CPOL=1, CPHA=1 (cuplik tepi naik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transaksi ke Flash W25Q128JV mengembalikan data tergeser 1 bit (0xEF menjadi 0xDE). Rekaman logic analyzer langsung menunjukkan SCK mulai pada idle HIGH (Mode 3) padahal dekoder disetel ke Mode 0. Memperbaiki konfigurasi mode segera memulihkan pembacaan ID 0xEF4018! Latihan: (1) Apa yang terjadi jika /CS naik sebelum bit ke-8 selesai dikirim? (2) Mengapa mode SPI tidak mendukung ACK perangkat keras seperti I2C?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Dual/Quad SPI DDR 8-jalur.</p>

  <h4>Keterkaitan</h4>
  <p>Alat bantu utama saat menguji Flash NOR dan ADC berkecepatan tinggi. Bahasan ini dilanjutkan menuju "Penggunaan mixed-signal debug (digital + analog bersamaan)".</p>

  <h4>Kesalahan umum</h4>
  <p>Merekam SPI 10 MHz hanya pada 12 MSPS sehingga urutan bit MOSI dan SCK tampak bergetar.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan mixed-signal debug (digital + analog bersamaan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kanal digital dan analog untuk melihat korelasi waktu antara perintah bus dan lonjakan arus/tegangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Penggunaan mixed-signal debug (digital + analog bersamaan) pada Bab 8 (Decoding Protokol Digital: UART, I2C, dan SPI) (melibatkan Logic Pro 8, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada penggunaan mixed-signal debug (digital + analog bersamaan)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada penggunaan mixed-signal debug (digital + analog bersamaan) (acuan numerik: 20 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait penggunaan mixed-signal debug (digital + analog bersamaan)</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengaktifkan kanal analog bersamaan (misal 1 kanal analog pada Saleae Logic Pro 8 atau MSO), kita dapat memastikan apakah transaksi digital memicu brown-out atau gangguan pada sensor analog. Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Korelasi waktu tunggal memungkinkan penelusuran sebab-akibat lintas domain analog-digital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler tiba-tiba reset setiap kali mengirim perintah SPI 'Radio TX'. Tangkapan campuran memperlihatkan tepat 20 µs setelah bit terakhir perintah TX terkirim, tegangan rel 3,3 V jatuh ke 2,2 V akibat lonjakan arus pemancar! Latihan: (1) Mengapa tidak cukup hanya merekam kanal digital untuk bug tersebut? (2) Berapa sample rate analog maksimum Saleae Logic Pro 8 saat 3 kanal analog aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau korelasi sinyal tegangan/logika dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan nyata integrasi logika dan osiloskop. Bahasan ini dilanjutkan menuju "Pencarian event, trigger protokol, dan ekspor CSV".</p>

  <h4>Kesalahan umum</h4>
  <p>Memisahkan waktu rekam analog dan digital pada sesi berbeda sehingga urutan sebab-akibat tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>E. Pencarian event, trigger protokol, dan ekspor CSV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring jutaan sampel tangkapan panjang untuk langsung melompat ke transaksi I2C/SPI yang mengandung byte error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pencarian event, trigger protokol, dan ekspor CSV pada Bab 8 (Decoding Protokol Digital: UART, I2C, dan SPI) (melibatkan UART)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pencarian event, trigger protokol, dan ekspor csv</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pencarian event, trigger protokol, dan ekspor csv</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pencarian event, trigger protokol, dan ekspor csv</li>
    <li>Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat lunak logic analyzer menyediakan fitur pencarian paket hasil dekode, bookmark anotasi, serta ekspor data ke CSV agar dapat dianalisis lebih lanjut dengan skrip Python. Sumber: Saleae Logic Pro 8 Product Fact Sheet; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi efisien: rekam panjang pada sample rate cukup → dekode → filter/cari paket gagal (NACK/CRC fail).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam rekaman 60 detik komunikasi Modbus/UART (12.000 paket), pencarian cepat kata kunci 'Error' atau 'NACK' langsung menyorot paket ke-8.412 yang gagal tanpa harus menggulir layar secara manual selama sejam. Latihan: (1) Mengapa pengaturan kompresi buffer memori sangat membantu pada sinyal yang jarang berubah? (2) Sebutkan dua manfaat mengekspor rekaman ke CSV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menulis skrip parser Python di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian protokol serial logic analyzer. Bahasan ini dilanjutkan menuju Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Merekam data 100 MB tanpa filter atau pencarian sehingga tenggelam dalam lautan pulsa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pengukuran Daya, Riak Catu Daya (SMPS), dan Baterai</h2></summary>

<p><strong>Catatan:</strong> Teknik akurat mengukur riak (ripple) dan derau regulator switching, arus lonjakan dinamis, efisiensi DC-DC, serta waktu bangun perangkat IoT. Rujukan utama: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <details>
  <summary><h3>A. Teknik tip-and-barrel untuk mengukur riak SMPS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan ringing palsu saat mengukur riak 20–50 mVpp di atas tegangan DC regulator buck/boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Teknik tip-and-barrel untuk mengukur riak SMPS pada Bab 9 (Pengukuran Daya, Riak Catu Daya (SMPS), dan Baterai) (melibatkan SMPS, DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada teknik tip-and-barrel untuk mengukur riak smps</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada teknik tip-and-barrel untuk mengukur riak smps (acuan numerik: 20 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait teknik tip-and-barrel untuk mengukur riak smps</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran riak wajib memakai probe 1× (bila noise floor rendah) atau 10× dengan pegas ground pendek (spring ground), kopling AC, dan pembatas bandwidth 20 MHz (BW Limit pada DS1054Z). Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas bandwidth 20 MHz menekan derau broadband frekuensi tinggi di luar spesifikasi ripple datasheet regulator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran riak regulator buck 5 V memakai klip buaya panjang tampak 240 mVpp penuh paku jarum. Setelah beralih ke kopling AC, BW Limit 20 MHz, dan spring ground langsung di atas kapasitor keluaran, riak sesungguhnya terukur rapi 28 mVpp (lulus batas ≤ 50 mVpp!). Latihan: (1) Mengapa mengukur tepat di atas pad kapasitor output berbeda dengan ujung kabel beban 30 cm? (2) Kapan pembatas bandwidth 20 MHz justru harus dimatikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas probe rel daya aktif 1:1 ber-offset DC tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu pengukuran paling sering dilakukan dalam desain papan PCB. Bahasan ini dilanjutkan menuju "Mengukur efisiensi konverter DC-DC dengan dua DMM".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur riak regulator menggunakan klip buaya 15 cm dan panik melihat lonjakan palsu ratusan milivolt.</p>

  </details>

  <details>
  <summary><h3>B. Mengukur efisiensi konverter DC-DC dengan dua DMM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi η konverter buck/boost secara akurat dari empat pengukuran simultan (V_in, I_in, V_out, I_out).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mengukur efisiensi konverter DC-DC dengan dua DMM pada Bab 9 (Pengukuran Daya, Riak Catu Daya (SMPS), dan Baterai)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mengukur efisiensi konverter dc-dc dengan dua dmm</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mengukur efisiensi konverter dc-dc dengan dua dmm (acuan numerik: 100%, 90,6%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mengukur efisiensi konverter dc-dc dengan dua dmm</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi η = (P_out / P_in) × 100% = ((V_out × I_out) / (V_in × I_in)) × 100%. Tegangan harus diukur tepat di terminal papan untuk menghilangkan jatuh tegangan kabel sumber. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya hilang (panas) P_loss = P_in − P_out.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modul buck menurunkan 12,00 V (I_in = 0,46 A → P_in = 5,52 W) menjadi 5,00 V (I_out = 1,00 A → P_out = 5,00 W). Efisiensi η = (5,00 / 5,52) × 100% = 90,6%; panas yang dibuang = 0,52 W. Latihan: (1) Hitung η jika I_in naik menjadi 0,52 A pada beban sama. (2) Mengapa burden voltage DMM arus di sisi input memengaruhi pengukuran jika tegangan diukur sebelum meter arus?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan beban resistif DC konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Validasi nyata terhadap grafik efisiensi datasheet IC regulator. Bahasan ini dilanjutkan menuju "Mengukur arus tidur-bangun (IoT) dan burden voltage".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan input di panel catu daya alih-alih di terminal papan sehingga rugi kabel ikut terhitung sebagai rugi IC.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur arus tidur-bangun (IoT) dan burden voltage</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus rata-rata siklus tidur-bangun perangkat baterai dan menghindari reset akibat shunt DMM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mengukur arus tidur-bangun (IoT) dan burden voltage pada Bab 9 (Pengukuran Daya, Riak Catu Daya (SMPS), dan Baterai)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mengukur arus tidur-bangun (iot) dan burden voltage</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mengukur arus tidur-bangun (iot) dan burden voltage (acuan numerik: 10 µA, 100 mA, 15 µA, 80 mA, 681,5 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mengukur arus tidur-bangun (iot) dan burden voltage</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat IoT menarik arus 10 µA saat tidur dan 100 mA saat transmisi Wi-Fi/BLE (rasio dinamis 10.000:1!). Tidak ada satu pun rentang DMM tunggal yang sekaligus akurat tanpa burden voltage berlebih. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_avg = (I_tidur × t_tidur + I_aktif × t_aktif) / (t_tidur + t_aktif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Node sensor tidur 59,5 s pada 15 µA dan aktif mengirim data 0,5 s pada 80 mA. I_avg = (15e-6 × 59,5 + 0,080 × 0,5) / 60 = 0,04089 / 60 = 681,5 µA! Baterai 2.000 mAh bertahan ~2.934 jam (~4,1 bulan). Latihan: (1) Hitung umur baterai jika durasi transmisi dipangkas dari 0,5 s ke 0,1 s. (2) Mengapa osiloskop di atas shunt presisi 1 Ω lebih aman dipakai untuk melihat lonjakan arus aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup alat khusus current profiler (misal Joulescope/PPK2).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung konsep burden voltage bab 2 ke kasus IoT. Bahasan ini dilanjutkan menuju "Uji respons beban transien (load transient response)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur arus tidur di rentang µA lalu membiarkan perangkat melakukan transmisi radio 100 mA hingga papan langsung reset.</p>

  </details>

  <details>
  <summary><h3>D. Uji respons beban transien (load transient response)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kestabilan regulator tegangan ketika arus beban melompat tiba-tiba dari ringan ke berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Uji respons beban transien (load transient response) pada Bab 9 (Pengukuran Daya, Riak Catu Daya (SMPS), dan Baterai)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada uji respons beban transien (load transient response)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada uji respons beban transien (load transient response) (acuan numerik: 5 µs, 320 mV, 40 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait uji respons beban transien (load transient response)</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan arus mendadak ΔI menguji kecepatan loop umpan balik regulator dan kecukupan kapasitor keluaran (ESR dan kapasitansi). Terlihat di layar sebagai overshoot/undershoot tegangan (ΔV). Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria sehat: tegangan pulih stabil tanpa osilasi dering berkepanjangan (damped).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat modem seluler mulai transmisi (lonjakan 0,05 A → 1,5 A dalam 5 µs), tegangan rel 3,8 V turun sesaat (undershoot) sebesar 320 mV ke 3,48 V lalu pulih dalam 40 µs. Karena masih di atas batas minimum modem (3,3 V), desain dinyatakan aman! Latihan: (1) Apa indikasi jika tegangan terus berosilasi sinus setelah lompatan beban? (2) Mengapa kapasitor keramik rendah-ESR membantu meredam undershoot cepat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis Bode plot loop kompensasi analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin papan tidak reset acak di lapangan saat periferal berdaya tinggi aktif. Bahasan ini dilanjutkan menuju "Pengukuran arus bocor dan deteksi hubung singkat dengan 4-digit".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji regulator dengan beban statis konstan tanpa uji lonjakan dinamis.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran arus bocor dan deteksi hubung singkat dengan 4-digit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak lokasi fisik hubung singkat (short circuit) VCC–GND di atas papan PCB padat dengan metode Kelvin resistansi mikro.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran arus bocor dan deteksi hubung singkat dengan 4-digit pada Bab 9 (Pengukuran Daya, Riak Catu Daya (SMPS), dan Baterai) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran arus bocor dan deteksi hubung singkat dengan 4-digit</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran arus bocor dan deteksi hubung singkat dengan 4-digit (acuan numerik: 200 mA, 100 mA, 0,1 mV, 1,2 mV, 3,8 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran arus bocor dan deteksi hubung singkat dengan 4-digit</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat jalur VCC–GND terhubung singkat, ohmmeter biasa menampilkan 0,0 Ω di mana-mana. Memakai mode mV DC dengan injeksi arus terbatas kecil (misal 100–200 mA) mengungkap titik tegangan paling rendah — tepat di komponen yang rusak! Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jatuh tegangan kecil sepanjang jejak tembaga (beberapa mΩ) membentuk peta gradien menuju lokasi short.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada papan 4-lapis dengan 20 kapasitor decoupling paralel di rel 3,3 V, satu kapasitor short. Mengalirkan 100 mA dibatasi arus lalu menyusuri bantalan tiap kapasitor dengan probe mV Fluke 87V (resolusi 0,1 mV) menunjukkan nilai terendah 1,2 mV tepat pada C14 (dibanding 3,8 mV di C1). C14 dilepas, short hilang! Latihan: (1) Mengapa batas arus catu harus disetel rendah saat metode ini dipakai? (2) Mengapa kamera termal sering dikombinasikan dengan metode ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup injeksi arus aman rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Trik troubleshooting klasik penyelamat papan PCB mahal. Bahasan ini dilanjutkan menuju Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan arus penuh 5 A ke rel pendek yang langsung membakar jalur tembaga dalam PCB.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Diagnostik Rangkaian Digital dan Analisis Timing</h2></summary>

<p><strong>Catatan:</strong> Memverifikasi clock, margin setup/hold, rise time, pantulan jalur PCB, dan sinyal reset pada papan mikrokontroler, memori, maupun CPLD. Rujukan utama: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <details>
  <summary><h3>A. Mengukur setup time dan hold time antar dua kanal osiloskop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kursor waktu vertikal untuk memastikan margin setup dan hold sinyal bus memori atau SPI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mengukur setup time dan hold time antar dua kanal osiloskop pada Bab 10 (Diagnostik Rangkaian Digital dan Analisis Timing) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mengukur setup time dan hold time antar dua kanal osiloskop</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mengukur setup time dan hold time antar dua kanal osiloskop (acuan numerik: 50%, 14 ns, 9 ns, 10 ns, 5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mengukur setup time dan hold time antar dua kanal osiloskop</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasang Ch1 pada pin Clock dan Ch2 pada pin Data. Trigger pada tepi aktif clock (50% level), lalu ukur selisih waktu dari stabilnya data ke tepi clock (t_SU) dan dari tepi clock ke berubahnya data (t_H). Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Margin aman: t_SU_ukur ≥ t_SU_min_datasheet dan t_H_ukur ≥ t_H_min_datasheet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada antarmuka SRAM/MCU, terukur data stabil 14 ns sebelum tepi clock (t_SU = 14 ns) dan bertahan 9 ns sesudah tepi clock (t_H = 9 ns). Jika datasheet IC meminta t_SU ≥ 10 ns dan t_H ≥ 5 ns, maka tersedia margin positif +4 ns di kedua sisi! Latihan: (1) Apa akibat jika t_SU terukur hanya 6 ns? (2) Mengapa perbedaan panjang dua probe (deskew) harus diperhatikan pada sinyal sub-nanodetik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis eye diagram GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori timing Buku 31–32 dengan verifikasi langsung di layar osiloskop. Bahasan ini dilanjutkan menuju "Pemeriksaan kualitas sinyal clock: jitter, overshoot, dan monotinisitas".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan toleransi suhu maksimum saat menilai margin tipis +0,5 ns di suhu ruang.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan kualitas sinyal clock: jitter, overshoot, dan monotinisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah tepi clock bersih dari langkah datar (non-monotonic ledge) yang dapat memicu double-clocking.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pemeriksaan kualitas sinyal clock: jitter, overshoot, dan monotinisitas pada Bab 10 (Diagnostik Rangkaian Digital dan Analisis Timing) (melibatkan CMOS, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pemeriksaan kualitas sinyal clock: jitter, overshoot, dan monotinisitas</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pemeriksaan kualitas sinyal clock: jitter, overshoot, dan monotinisitas (acuan numerik: 40 MHz, 33%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pemeriksaan kualitas sinyal clock: jitter, overshoot, dan monotinisitas</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tepi clock ideal naik/turun mulus melintasi wilayah ambang logika V_IL–V_IH. Ledge atau pantulan balik di tengah tepi dapat dibaca IC CMOS sebagai dua pulsa clock terpisah! Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas overshoot aman umumnya ≤ 10–15% di atas VCCIO atau sesuai Absolute Maximum Ratings.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Clock SPI 40 MHz memantul di jalur PCB tak terterminasi sehingga puncak mencapai 4,4 V pada papan 3,3 V (+33% overshoot!) dan turun kembali ke 2,4 V di tengah tepi naik. Menambahkan resistor seri 33 Ω dekat driver langsung merapikan tepi menjadi mulus tanpa double-clocking. Latihan: (1) Mengapa sinyal osilator kristal tidak boleh diukur langsung dengan probe 1×? (2) Apa indikasi visual jitter pada layar mode persistence?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada clock digital MHz kelas DSO 50–100 MHz.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi langsung atas bug misterius 'counter menghitung melompat dua kali'. Bahasan ini dilanjutkan menuju "Mengukur propagasi delay dan skew antar jalur paralel".</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima bentuk gelombang clock penuh ringing sebagai hal wajar selama frekuensinya terbaca benar.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur propagasi delay dan skew antar jalur paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih waktu tempuh dua sinyal yang seharusnya berubah serentak menggunakan dual-channel osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mengukur propagasi delay dan skew antar jalur paralel pada Bab 10 (Diagnostik Rangkaian Digital dan Analisis Timing)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mengukur propagasi delay dan skew antar jalur paralel</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mengukur propagasi delay dan skew antar jalur paralel (acuan numerik: 50%, 0 ns, 11,4 ns, 18 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mengukur propagasi delay dan skew antar jalur paralel</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasang Ch1 di input gerbang/IC dan Ch2 di output. Selisih waktu antara titik 50% kedua tepi adalah propagasi delay (t_PD). Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skew jalur = |t_sampai_A − t_sampai_B|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur buffer 74HC245: tepi input 50% muncul di t = 0 ns; tepi output 50% muncul di t = 11,4 ns → t_PD = 11,4 ns. Perbandingan terhadap datasheet (maks 18 ns @ 4,5 V) mengonfirmasi IC bekerja normal. Latihan: (1) Hitung selisih delay jika sinyal melewati 3 gerbang berturutan identik. (2) Mengapa sumber dan tujuan tidak boleh diukur memakai probe berbeda panjang tanpa kompensasi deskew?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup TDC pikodetik khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Validasi nyata angka datasheet gerbang logika dan PLD. Bahasan ini dilanjutkan menuju "Menangkap sinyal reset, brown-out, dan urutan power-up".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur t_PD dari titik 10% input ke 90% output alih-alih titik standar 50%–50%.</p>

  </details>

  <details>
  <summary><h3>D. Menangkap sinyal reset, brown-out, dan urutan power-up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan 4 kanal osiloskop mode SINGLE untuk memverifikasi sekuens nyala rel daya (5 V → 3,3 V → 1,8 V → /RESET).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menangkap sinyal reset, brown-out, dan urutan power-up pada Bab 10 (Diagnostik Rangkaian Digital dan Analisis Timing) (melibatkan DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menangkap sinyal reset, brown-out, dan urutan power-up</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menangkap sinyal reset, brown-out, dan urutan power-up (acuan numerik: 50 ms, 3 ms, 100%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menangkap sinyal reset, brown-out, dan urutan power-up</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atur Ch1 = 5 V, Ch2 = 3,3 V, Ch3 = 1,8 V, Ch4 = /RESET. Mode Single Rising Edge di Ch1 menangkap seluruh drama 50 ms pertama saat sakelar daya ditekan. Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria aman: /RESET tetap ditahan LOW hingga seluruh rel VCC stabil ≥ 100% nominal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Papan prosesor gagal boot 1 dari 10 kali. Tangkapan 4 kanal mode Single membongkar fakta: pin /RESET sudah dilepas ke HIGH 3 ms SEBELUM rel 1,8 V selesai naik! Memperpanjang tunda supervisor reset menjadi 50 ms langsung memperbaiki reliabilitas boot menjadi 100%. Latihan: (1) Mengapa 4 kanal DS1054Z sangat ideal untuk pengujian ini? (2) Apa akibat jika rel 3,3 V naik terlebih dahulu sebelum rel inti 1,8 V pada chip sensitif?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sekuens ms–detik.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan praktis terbaik kombinasi osiloskop 4 kanal dan sistem tertanam. Bahasan ini dilanjutkan menuju "Melacak derau crosstalk dan pantulan sinyal bus digital".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa tegangan rel daya dengan multimeter setelah papan menyala stabil selama 5 detik.</p>

  </details>

  <details>
  <summary><h3>E. Melacak derau crosstalk dan pantulan sinyal bus digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan apakah pulsa mengganggu pada jalur korban sinkron dengan tepi tajam jalur agresor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Melacak derau crosstalk dan pantulan sinyal bus digital pada Bab 10 (Diagnostik Rangkaian Digital dan Analisis Timing)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada melacak derau crosstalk dan pantulan sinyal bus digital</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada melacak derau crosstalk dan pantulan sinyal bus digital</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait melacak derau crosstalk dan pantulan sinyal bus digital</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trigger osiloskop pada jalur agresor (Ch1, misal bus data atau clock). Amati jalur korban yang seharusnya diam (Ch2) tepat pada waktu t = 0 transisi agresor. Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika muncul paku tegangan tepat selaras tepi Ch1 dan hilang saat Ch1 dihentikan, itu adalah crosstalk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur /INT mikrokontroler yang seharusnya diam di 3,3 V menunjukkan paku turun −1,1 V persis setiap kali jalur PWM motor (Ch1) beralih. Memisahkan jalur PCB dan memberi ground guard ring menghilangkan paku tersebut. Latihan: (1) Bagaimana membedakan crosstalk kapasitif dari ground bounce? (2) Mengapa paku crosstalk muncul terutama saat tepi naik/turun sinyal sangat cepat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi medan elektromagnetik 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat erat teori integritas sinyal Buku 31–32 ke pembuktian instrumen. Bahasan ini dilanjutkan menuju Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira paku derau periodik berasal dari bug perangkat lunak padahal disebabkan kopling jalur fisik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pengukuran Sinyal Analog, Audio, dan Filter</h2></summary>

<p><strong>Catatan:</strong> Mengukur respons frekuensi (Bode sederhana), pergeseran fase filter RC, penguatan penguat op-amp, distorsi clipping, serta derau lantai. Rujukan utama: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications.</p>

  <details>
  <summary><h3>A. Mengukur penguatan tegangan (gain) dan titik potong −3 dB filter RC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan frekuensi cut-off f_c nyata filter RC dengan membandingkan amplitudo keluaran terhadap masukan pada berbagai frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mengukur penguatan tegangan (gain) dan titik potong −3 dB filter RC pada Bab 11 (Pengukuran Sinyal Analog, Audio, dan Filter)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mengukur penguatan tegangan (gain) dan titik potong −3 db filter rc</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mengukur penguatan tegangan (gain) dan titik potong −3 db filter rc (acuan numerik: 3 dB, 1 kΩ, 100 nF, 1.592 Hz, 100 Hz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mengukur penguatan tegangan (gain) dan titik potong −3 db filter rc</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi potong (−3 dB) terjadi ketika amplitudo keluaran turun menjadi 0,707 × V_in (atau daya separuh) dan beda fase mencapai −45° (low-pass) atau +45° (high-pass). Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gain [dB] = 20 × log10(V_out / V_in); f_c = 1 / (2π R C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Filter low-pass RC memakai R = 1 kΩ dan C = 100 nF (teori f_c = 1.592 Hz). Pada sinyal input 2,00 Vpp: di 100 Hz terbaca 2,00 Vpp (0 dB); di 1.590 Hz terbaca 1,41 Vpp (−3,0 dB) dengan fase tertinggal −45°; di 15,9 kHz terbaca 0,20 Vpp (−20 dB). Latihan: (1) Hitung gain dB jika V_out = 0,50 Vpp untuk V_in = 2,00 Vpp. (2) Mengapa pada 10× f_c kemiringan filter orde-1 adalah −20 dB/dekade?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sweep generator otomatis FRA (Frequency Response Analyzer).</p>

  <h4>Keterkaitan</h4>
  <p>Metode dasar verifikasi seluruh rangkaian filter analog dan sensor. Bahasan ini dilanjutkan menuju "Deteksi clipping, saturasi, dan distorsi penguat op-amp".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio 10×log10 alih-alih 20×log10 saat mengonversi perbandingan tegangan ke desibel.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi clipping, saturasi, dan distorsi penguat op-amp</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas ayunan tegangan keluaran (rail-to-rail vs non-rail-to-rail) dan crossover distortion di layar osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Deteksi clipping, saturasi, dan distorsi penguat op-amp pada Bab 11 (Pengukuran Sinyal Analog, Audio, dan Filter) (melibatkan FFT)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada deteksi clipping, saturasi, dan distorsi penguat op-amp</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada deteksi clipping, saturasi, dan distorsi penguat op-amp</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait deteksi clipping, saturasi, dan distorsi penguat op-amp</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika input berlebih melampaui headroom catu daya op-amp, puncak gelombang sinus terpotong rata (clipping). Pada penguat kelas B tanpa bias tepat, muncul lekukan datar di dekat nol volt (crossover distortion). Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Headroom puncak = V_CC − V_out_max_sat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat op-amp non-inverting gain 10× ditenagai ±5 V diberi input sinus 1,2 Vpp (output seharusnya 12 Vpp). Layar menampilkan gelombang sinus terpotong datar di ±3,6 V (batas saturasi IC non-rail-to-rail). Solusi: turunkan gain atau ganti op-amp rail-to-rail. Latihan: (1) Bagaimana membedakan clipping akibat gain berlebih vs catu daya terlalu kecil? (2) Apa akibat clipping terhadap spektrum harmonisa FFT?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audio analyzer THD+N presisi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Diagnostik cepat rangkaian pengkondisi sinyal sensor dan audio. Bahasan ini dilanjutkan menuju "Mode XY (Lissajous) untuk mengukur beda fase dan rasio frekuensi".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur amplitudo sinyal ter-clipping memakai RMS meter biasa tanpa melihat bentuk gelombang di osiloskop.</p>

  </details>

  <details>
  <summary><h3>C. Mode XY (Lissajous) untuk mengukur beda fase dan rasio frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan Ch1 di sumbu X dan Ch2 di sumbu Y untuk membaca beda fase atau perbandingan frekuensi dua sinyal secara visual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mode XY (Lissajous) untuk mengukur beda fase dan rasio frekuensi pada Bab 11 (Pengukuran Sinyal Analog, Audio, dan Filter)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mode xy (lissajous) untuk mengukur beda fase dan rasio frekuensi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mode xy (lissajous) untuk mengukur beda fase dan rasio frekuensi</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mode xy (lissajous) untuk mengukur beda fase dan rasio frekuensi</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang sinus berfrekuensi sama pada mode XY membentuk garis lurus (0° atau 180°), elips (fase antara), atau lingkaran penuh (90° bila amplitudo sama). Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>sin(φ) = y_intercept / y_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji pergeseran fase filter RC pada f_c, mode XY menampilkan elips miring. Dengan tinggi total maksimum y_max = 4,0 div dan perpotongan sumbu Y y_intercept = 2,83 div, sin(φ) = 2,83 / 4,0 = 0,707 → φ = 45°! Latihan: (1) Bentuk apa yang tampak bila beda fase tepat 180°? (2) Bagaimana menentukan rasio frekuensi 2:1 dari kurva angka-8 Lissajous?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau mode XY osiloskop digital dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik visual klasik elegan untuk kalibrasi fase dan uji komponen. Bahasan ini dilanjutkan menuju "Pengukuran noise floor dan batas kepekaan instrumen".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal non-periodik penuh derau ke mode XY sehingga layar hanya menampilkan gumpalan titik.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran noise floor dan batas kepekaan instrumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji derau internal osiloskop sendiri (self-noise) sebelum mengukur sinyal mikrovolt atau milivolt lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran noise floor dan batas kepekaan instrumen pada Bab 11 (Pengukuran Sinyal Analog, Audio, dan Filter) (melibatkan DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran noise floor dan batas kepekaan instrumen</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran noise floor dan batas kepekaan instrumen (acuan numerik: 20 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran noise floor dan batas kepekaan instrumen</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cabut seluruh sinyal input (atau hubungkan ujung probe ke klip ground sendiri — zero loop) lalu atur skala vertikal terkecil (1 mV/div). Nilai Vrms/Vpp yang tampak adalah batas lantai derau alat. Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal yang lebih kecil dari noise floor tidak dapat dibedakan dari derau instrumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada DS1054Z di 1 mV/div tanpa sinyal, noise floor tipikal tampak beberapa ratus mikrovolt hingga ~1 mVpp. Oleh sebab itu, pengukuran sinyal sensor 50 µV membutuhkan penguat awal (pre-amplifier low-noise) sebelum masuk osiloskop! Latihan: (1) Bagaimana mode Average membantu melihat sinyal periodik kecil di dekat noise floor? (2) Mengapa pembatas bandwidth 20 MHz menurunkan noise floor?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kerapatan spektral derau nV/√Hz.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga objektivitas rekayasa saat bekerja dengan sinyal analog sangat kecil. Bahasan ini dilanjutkan menuju "Pengukuran sinyal jembatan sensor (Wheatstone bridge) dengan DMM".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka derau 1 mVpp yang tampil saat probe di-short ke ground berasal dari rangkaian luar.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran sinyal jembatan sensor (Wheatstone bridge) dengan DMM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sensitivitas pembacaan milivolt DC pada sensor tekanan/load cell menggunakan mode resolusi tinggi DMM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran sinyal jembatan sensor (Wheatstone bridge) dengan DMM pada Bab 11 (Pengukuran Sinyal Analog, Audio, dan Filter) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran sinyal jembatan sensor (wheatstone bridge) dengan dmm</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran sinyal jembatan sensor (wheatstone bridge) dengan dmm (acuan numerik: 10,00 mV, 600 mV, 0,1 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran sinyal jembatan sensor (wheatstone bridge) dengan dmm</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan Wheatstone mengeluarkan tegangan diferensial kecil (orde mV/V eksitasi). Karena multimeter genggam mengambang (floating), kedua terminal output jembatan dapat langsung diukur aman! Sumber: Rigol DS1054Z Specification Sheet; Fluke 87V Detailed Specifications.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_out_bridge = V_ex × (ΔR / 4R) untuk konfigurasi 1 elemen aktif (quarter bridge).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Load cell ber-sensitivitas 2 mV/V diberi eksitasi 5,000 V DC (kapasitas penuh 10 kg). Keluaran penuh adalah 10,00 mV. Fluke 87V skala 600 mV (resolusi 0,1 mV) mendeteksi perubahan beban 100 gram (0,1 mV) dengan akurat. Latihan: (1) Hitung V_out penuh bila V_ex dinaikkan ke 10,000 V. (2) Mengapa osiloskop meja tidak boleh langsung menjepit ground ke satu sisi keluaran jembatan ber-ground?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat instrumentasi (INA128) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ideal keunggulan multimeter mengambang di atas osiloskop. Bahasan ini dilanjutkan menuju Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur selisih sinyal jembatan 10 mV dengan osiloskop tanpa differential probe sehingga langsung menimbulkan hubung singkat separuh jembatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kalibrasi, Pemeliharaan, dan Pencegahan Kesalahan Ukur</h2></summary>

<p><strong>Catatan:</strong> Mengenali drift kalibrasi, verifikasi nol, pengujian probe dan kabel uji, penyimpanan aman, serta daftar sumber kesalahan pengukuran umum. Rujukan utama: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <details>
  <summary><h3>A. Verifikasi kalibrasi tahunan dan drift basis waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penyimpangan waktu (ppm) osiloskop atau frekuensi DMM setelah pemakaian bertahun-tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Verifikasi kalibrasi tahunan dan drift basis waktu pada Bab 12 (Kalibrasi, Pemeliharaan, dan Pencegahan Kesalahan Ukur) (melibatkan Rigol DS1054Z, Fluke 87V, DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada verifikasi kalibrasi tahunan dan drift basis waktu</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada verifikasi kalibrasi tahunan dan drift basis waktu (acuan numerik: 28 °C, 10,000000 MHz, 250 Hz, 0,005%, 100,000 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait verifikasi kalibrasi tahunan dan drift basis waktu</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Oscillator referensi instrumen mengalami penuaan (aging). Rigol DS1054Z memiliki akurasi timebase ≤ ±25 ppm dan clock drift ≤ ±5 ppm/tahun. Fluke 87V menjamin akurasi dasar 1 tahun pada suhu 18–28 °C. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 ppm = 0,0001% = 1 µs per detik (atau 1 Hz per MHz).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur kristal presisi 10,000000 MHz pada DS1054Z dengan akurasi ±25 ppm: simpangan maksimum alat = ±250 Hz (rentang baca 9.999.750 Hz hingga 10.000.250 Hz). Setelah 5 tahun drift (±5 ppm/tahun), ketidakpastian bertambah ±25 ppm lagi. Latihan: (1) Hitung simpangan maksimum DMM berakurasi ±(0,005% + 1) saat mengukur 100,000 kHz. (2) Mengapa suhu lingkungan 45 °C menambah galat di luar spesifikasi 23 °C ±5 °C?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur adjustment kalibrasi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan kesadaran atas batas kepercayaan angka hasil ukur. Bahasan ini dilanjutkan menuju "Inspeksi rutin kabel uji, probe, dan konektor BNC".</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai 6 digit angka tampilan seolah berlaku akurat mutlak tanpa mengecek masa berlaku kalibrasi.</p>

  </details>

  <details>
  <summary><h3>B. Inspeksi rutin kabel uji, probe, dan konektor BNC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kabel uji putus internal, insulasi terkelupas, atau resistansi kontak tinggi sebelum mengukur rangkaian bertegangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Inspeksi rutin kabel uji, probe, dan konektor BNC pada Bab 12 (Kalibrasi, Pemeliharaan, dan Pencegahan Kesalahan Ukur)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada inspeksi rutin kabel uji, probe, dan konektor bnc</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada inspeksi rutin kabel uji, probe, dan konektor bnc</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait inspeksi rutin kabel uji, probe, dan konektor bnc</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel uji yang tertekuk ratusan kali dapat putus halus di dalam isolasi sehingga pembacaan melompat-lompat atau tidak akurat pada uji arus besar. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat sehat kabel DMM: resistansi hubung singkat kedua ujung probe ≤ 0,2 Ω dan isolasi utuh tanpa retak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengukur resistor 1 Ω, kabel uji aus menunjukkan 1,9 Ω sehingga merusak seluruh pengukuran komponen shunt. Mengganti kabel silikon berkualitas baru menurunkan resistansi kontak ke 0,08 Ω. Latihan: (1) Mengapa bahaya mengabaikan retakan kecil pada isolasi kabel probe saat mengukur panel 220 V? (2) Bagaimana menguji kontinuitas kabel BNC osiloskop?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pemeliharaan dasar meja kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Kebiasaan keselamatan harian yang sederhana namun vital. Bahasan ini dilanjutkan menuju "Waktu pemanasan (warm-up time) instrumen presisi".</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki kabel probe bertegangan tinggi dengan lilitan isolasi listrik tipis biasa.</p>

  </details>

  <details>
  <summary><h3>C. Waktu pemanasan (warm-up time) instrumen presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa osiloskop dan DMM butuh waktu stabilisasi termal 15–30 menit sebelum pengukuran presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Waktu pemanasan (warm-up time) instrumen presisi pada Bab 12 (Kalibrasi, Pemeliharaan, dan Pencegahan Kesalahan Ukur) (melibatkan Rigol DS1054Z, Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada waktu pemanasan (warm-up time) instrumen presisi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada waktu pemanasan (warm-up time) instrumen presisi</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait waktu pemanasan (warm-up time) instrumen presisi</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen referensi tegangan internal dan amplifier analog mengalami perubahan offset sedikit selama suhu casing naik dari suhu ruang ke suhu kesetimbangan operasi. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Spesifikasi akurasi resmi datasheet umumnya berlaku setelah warm-up 30 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Rigol DS1054Z, menjalankan prosedur Self-Calibration setelah alat dinyalakan selama 30 menit menghilangkan offset vertikal halus beberapa milivolt sehingga garis 0 V tepat berimpit dengan sumbu horizontal. Latihan: (1) Mengapa self-calibration tidak boleh dijalankan saat probe masih tersambung ke rangkaian luar? (2) Berapa suhu operasi aman Fluke 87V?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau stabilisasi termal dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk pengujian komponen presisi dan sensor. Bahasan ini dilanjutkan menuju "Daftar kesalahan sistematik dan acak dalam pengukuran".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeluhkan osiloskop meleset beberapa milivolt tepat 30 detik setelah tombol power baru ditekan.</p>

  </details>

  <details>
  <summary><h3>D. Daftar kesalahan sistematik dan acak dalam pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kesalahan sistematik (offset tetap, loading, probe belum kompensasi) dari kesalahan acak (derau termal, interferensi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Daftar kesalahan sistematik dan acak dalam pengukuran pada Bab 12 (Kalibrasi, Pemeliharaan, dan Pencegahan Kesalahan Ukur)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada daftar kesalahan sistematik dan acak dalam pengukuran</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada daftar kesalahan sistematik dan acak dalam pengukuran (acuan numerik: 50 Hz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait daftar kesalahan sistematik dan acak dalam pengukuran</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan sistematik selalu menggeser hasil ke satu arah tertentu dan dapat dikoreksi (kalibrasi, kompensasi, REL). Kesalahan acak berfluktuasi dua arah dan ditekan dengan perata-rataan (averaging). Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidakpastian gabungan: u_total = √(u_alat² + u_resolusi² + u_beban²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sistematik: sakelar probe 10× tetapi osiloskop masih 1× (selalu terbaca 10× lebih kecil). Contoh acak: derau 50 Hz masuk ke kabel sinyal lemah tanpa pelindung (nilai naik turun acak). Latihan: (1) Klasifikasikan resistansi kabel 0,2 Ω sebagai kesalahan sistematik atau acak. (2) Bagaimana cara meniadakan pengaruh kesalahan sistematik akibat resistansi kabel tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan panduan GUM (Guide to the Expression of Uncertainty in Measurement) penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka berpikir ilmiah bagi setiap insinyur pengukuran. Bahasan ini dilanjutkan menuju "Menyimpan dan merawat alat ukur agar berumur panjang".</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan 100 sampel dengan harapan dapat menghilangkan kesalahan sistematik akibat salah posisi sakelar probe 10×.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpan dan merawat alat ukur agar berumur panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan praktik penyimpanan baterai, batas suhu, perlindungan kelembapan, dan pembersihan panel depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menyimpan dan merawat alat ukur agar berumur panjang pada Bab 12 (Kalibrasi, Pemeliharaan, dan Pencegahan Kesalahan Ukur) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menyimpan dan merawat alat ukur agar berumur panjang</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menyimpan dan merawat alat ukur agar berumur panjang (acuan numerik: 40 °C, 60 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menyimpan dan merawat alat ukur agar berumur panjang</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lepaskan baterai alkalin dari DMM yang jarang dipakai lebih dari 3 bulan untuk mencegah kebocoran cairan korosif. Simpan di suhu −40 °C hingga +60 °C (Fluke 87V) bebas kondensasi. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menutup lubang ventilasi kipas belakang osiloskop meja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Banyak multimeter industri rusak permanen bukan akibat kelebihan tegangan, melainkan baterai 9 V yang bocor dan menggerogoti jalur tembaga PCB di dalam kompartemen baterai. Pemeriksaan baterai tahunan mencegah kerusakan total. Latihan: (1) Mengapa multimeter sebaiknya selalu dimatikan dan dial dikembalikan ke posisi OFF atau V~ tertinggi setelah dipakai? (2) Cairan apa yang aman untuk membersihkan layar LCD osiloskop?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemeliharaan fisik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek keandalan instrumen jangka panjang. Bahasan ini dilanjutkan menuju Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan probe osiloskop dalam keadaan tergulung sangat ketat yang mematahkan inti kawat koaksial halus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi Kasus Perbandingan dan Memilih Alat Ukur</h2></summary>

<p><strong>Catatan:</strong> Integrasi pemilihan antara multimeter, osiloskop, dan logic analyzer pada lima skenario nyata perbaikan dan verifikasi perangkat keras. Rujukan utama: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <details>
  <summary><h3>A. Skenario 1: Papan mikrokontroler baru mati total (cold &amp; hot test)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan sistematis memakai DMM lalu osiloskop dari tidak berdaya hingga program pertama berjalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Skenario 1: Papan mikrokontroler baru mati total (cold &amp; hot test) pada Bab 13 (Studi Kasus Perbandingan dan Memilih Alat Ukur) (melibatkan UART, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada skenario 1: papan mikrokontroler baru mati total (cold &amp; hot test)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada skenario 1: papan mikrokontroler baru mati total (cold &amp; hot test) (acuan numerik: 200 mA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait skenario 1: papan mikrokontroler baru mati total (cold &amp; hot test)</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan aman: (1) Uji kontinuitas VCC–GND tanpa daya (DMM), (2) Nyalakan catu terbatas arus dan ukur semua rel tegangan DC (DMM), (3) Cek osilasi kristal dan pin /RESET (Osiloskop), (4) Verifikasi komunikasi firmware UART/SPI (Logic Analyzer). Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan lapis-demi-lapis mencegah lompatan analisis yang membuang waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada papan ESP32/STM32 mati total, DMM langsung menemukan rel 3,3 V hanya terbaca 0,8 V (short halus atau regulator gagal). Tanpa melewati langkah 1–2, menyambungkan logic analyzer untuk membaca UART sama sekali sia-sia! Latihan: (1) Mengapa batas arus power supply sebaiknya disetel 100–200 mA saat menyalakan papan pertama kali? (2) Kapan beralih dari DMM ke osiloskop dalam urutan di atas?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada alur kerja diagnostik papan elektronik umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman langsung bagi setiap teknisi dan penghobi elektronika. Bahasan ini dilanjutkan menuju "Skenario 2: Sensor suhu I2C kadang terbaca 0xFF atau gagal".</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar kode program selama berjam-jam sebelum memastikan rel daya 3,3 V dan pin reset normal.</p>

  </details>

  <details>
  <summary><h3>B. Skenario 2: Sensor suhu I2C kadang terbaca 0xFF atau gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengombinasikan logic analyzer (untuk menemukan NACK/glitch protokol) dan osiloskop (untuk melihat waktu naik SDA/SCL).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Skenario 2: Sensor suhu I2C kadang terbaca 0xFF atau gagal pada Bab 13 (Studi Kasus Perbandingan dan Memilih Alat Ukur) (melibatkan I2C, Logic Pro 8, DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada skenario 2: sensor suhu i2c kadang terbaca 0xff atau gagal</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada skenario 2: sensor suhu i2c kadang terbaca 0xff atau gagal (acuan numerik: 100 kHz, 400 kHz, 850 ns, 300 ns, 10 kΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait skenario 2: sensor suhu i2c kadang terbaca 0xff atau gagal</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logic analyzer menunjukkan *apa* yang gagal secara logis (alamat/NACK/timing frame). Osiloskop menunjukkan *mengapa* gagal secara fisik (pull-up terlalu besar, kapasitansi kabel tinggi, level tegangan setengah). Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kedua alat saling mengonfirmasi: digital logic → analog waveform.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saleae Logic Pro 8 menunjukkan sensor I2C merespons normal pada 100 kHz, tetapi gagal sesekali pada 400 kHz. Pengecekan osiloskop DS1054Z mengungkap waktu naik tepi SDA sebesar 850 ns (jauh di atas batas maksimum Fast Mode 300 ns) akibat resistor pull-up 10 kΩ. Ganti ke 2,2 kΩ → masalah tuntas! Latihan: (1) Berapa nilai R_p ideal pada contoh tersebut jika C_bus = 100 pF? (2) Mengapa logic analyzer tidak mampu melihat tepi naik 850 ns secara langsung?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kolaborasi DSO dan logic analyzer.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi terbaik seluruh materi Buku 33. Bahasan ini dilanjutkan menuju "Skenario 3: Motor VFD bergetar dan memutus MCB secara berkala".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyalahkan bug library perangkat lunak tanpa pernah memeriksa bentuk fisik gelombang I2C di osiloskop.</p>

  </details>

  <details>
  <summary><h3>C. Skenario 3: Motor VFD bergetar dan memutus MCB secara berkala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih multimeter True-RMS berfilter low-pass (Fluke 87V) untuk mengukur tegangan fasa motor dan lonjakan arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Skenario 3: Motor VFD bergetar dan memutus MCB secara berkala pada Bab 13 (Studi Kasus Perbandingan dan Memilih Alat Ukur) (melibatkan CAT III, Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada skenario 3: motor vfd bergetar dan memutus mcb secara berkala</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada skenario 3: motor vfd bergetar dan memutus mcb secara berkala (acuan numerik: 15%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait skenario 3: motor vfd bergetar dan memutus mcb secara berkala</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal keluaran inverter PWM bertegangan tinggi berbahaya bagi osiloskop meja tanpa probe diferensial terisolasi. Meter industri CAT III 1000 V dengan filter VFD aman dan akurat. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib utamakan rating CAT III/IV dan probe terisolasi sebelum menyentuh sistem tenaga 380/480 V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi memakai Fluke 87V mode Low-Pass untuk memeriksa keseimbangan tiga fasa (U-V, V-W, W-U) di terminal motor dan menemukan satu fasa turun 15% dibanding dua fasa lain — tanda kerusakan modul IGBT inverter. Latihan: (1) Mengapa osiloskop meja biasa berbahaya jika langsung dijepit ke fasa motor VFD? (2) Sebutkan fungsi mode Peak Capture saat memeriksa lonjakan start motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kualitas daya harmonisa 3-fasa penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali disiplin keselamatan CAT III/IV dari bab 1. Bahasan ini dilanjutkan menuju "Skenario 4: Memilih perangkat laboratorium pertama sesuai anggaran".</p>

  <h4>Kesalahan umum</h4>
  <p>Membawa osiloskop benchtop murah ke panel listrik pabrik tanpa isolasi yang memadai.</p>

  </details>

  <details>
  <summary><h3>D. Skenario 4: Memilih perangkat laboratorium pertama sesuai anggaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang paket alat ukur bertahap yang proporsional untuk mahasiswa, penghobi, dan insinyur profesional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Skenario 4: Memilih perangkat laboratorium pertama sesuai anggaran pada Bab 13 (Studi Kasus Perbandingan dan Memilih Alat Ukur) (melibatkan CAT III, Rigol DS1054Z, UART, I2C, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada skenario 4: memilih perangkat laboratorium pertama sesuai anggaran</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada skenario 4: memilih perangkat laboratorium pertama sesuai anggaran (acuan numerik: 100 MHz, 80%, 50 MHz, 95%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait skenario 4: memilih perangkat laboratorium pertama sesuai anggaran</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas belanja logis: (1) DMM akurat &amp; aman CAT III (fondasi wajib pertama), (2) USB Logic Analyzer 8-ch ekonomis (bila fokus mikrokontroler/digital), (3) Osiloskop 4-ch 50–100 MHz (seperti Rigol DS1054Z) untuk visibilitas sinyal penuh. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan membeli alat berspesifikasi tinggi namun tanpa kabel/probe berkualitas dan aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengembang IoT yang 80% waktunya mendebug UART/I2C/SPI + sesekali memeriksa catu 3,3 V/5 V: DMM True-RMS + Saleae/USB logic analyzer + DSO 4-ch 50 MHz (1 GSa/s) sudah mencakup lebih dari 95% seluruh kebutuhan harian. Latihan: (1) Mengapa 4 kanal osiloskop lebih fleksibel daripada 2 kanal saat debug SPI? (2) Sebutkan dua aksesori wajib tambahan (misal klip spring ground dan kabel silikon).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan harga ritel spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan praktis yang langsung dapat diterapkan pembaca. Bahasan ini dilanjutkan menuju "Skenario 5: Debug reset intermiten akibat ripple catu daya switching".</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli osiloskop 1 GHz mahal sambil mengabaikan kepemilikan multimeter aman ber-sekering HRC.</p>

  </details>

  <details>
  <summary><h3>E. Skenario 5: Debug reset intermiten akibat ripple catu daya switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis mikrokontroler yang reset acak saat beban motor aktif menggunakan kombinasi DMM, osiloskop, dan logic analyzer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Skenario 5: Debug reset intermiten akibat ripple catu daya switching pada Bab 13 (Studi Kasus Perbandingan dan Memilih Alat Ukur) (melibatkan BOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada skenario 5: debug reset intermiten akibat ripple catu daya switching</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada skenario 5: debug reset intermiten akibat ripple catu daya switching (acuan numerik: 750 mV, 40 µs, 80%, 120 µs, 470 µF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait skenario 5: debug reset intermiten akibat ripple catu daya switching</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reset intermiten terjadi saat tegangan rel 3,3 V jatuh sesaat di bawah ambang brown-out detector (BOR ≈ 2,7 V) akibat arus lonjakan beban atau ESR kapasitor output yang meningkat. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Ukur V_DC rata-rata dengan DMM (Fluke 87V), (2) Pasang trigger jatuh osiloskop di 2,8 V pada pin VDD dengan ground spring pendek, (3) Hubungkan kanal logic analyzer ke pin nRESET dan sinyal kontrol motor, (4) Bandingkan waktu jatuh VDD terhadap pulsa nRESET.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila V_DC terbaca normal 3,29 V pada DMM namun osiloskop menangkap dip 750 mV selama 40 µs hingga 2,54 V saat motor mulai berputar (duty 80%), BOR terpicu dan nRESET turun 120 µs kemudian. Solusi: tambah kapasitor bulk low-ESR 470 µF paralel 100 nF keramik dekat beban. Latihan: (1) Mengapa DMM gagal menangkap dip 40 µs? [Jawaban: Waktu integrasi/sampling DMM ~0,25 s terlalu lambat sehingga merata-ratakan transien 40 µs]. (2) Berapa margin ke BOR 2,7 V jika ripple puncak-ke-puncak 300 mV di sekitar 3,3 V? [Jawaban: 3,3 - 0,15 - 2,7 = 0,45 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi rel daya dan sinyal reset berkecepatan rendah; tidak membahas desain kompensasi loop umpan balik regulator switching.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan teknik trigger osiloskop (Bab 4–6) dan korelasi digital logic analyzer (Bab 7–8) untuk studi kasus nyata sebelum Bab 14 (SMPS lanjut). Bahasan ini dilanjutkan menuju "Skenario 6: Pengujian kabel USB dan konektor daya intermittent".</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kesehatan catu daya hanya dari pembacaan DMM rata-rata sehingga mengabaikan dip tegangan mikrodetik penyebab reset.</p>

  </details>

  <details>
  <summary><h3>F. Skenario 6: Pengujian kabel USB dan konektor daya intermittent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi putus sambung mikro pada kabel daya/data menggunakan mode Min/Max DMM dan continuity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Skenario 6: Pengujian kabel USB dan konektor daya intermittent pada Bab 13 (Studi Kasus Perbandingan dan Memilih Alat Ukur) (melibatkan Fluke 87V)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada skenario 6: pengujian kabel usb dan konektor daya intermittent</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada skenario 6: pengujian kabel usb dan konektor daya intermittent</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait skenario 6: pengujian kabel usb dan konektor daya intermittent</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel yang putus sebagian hanya terputus saat ditekuk pada sudut tertentu. Mode perekaman Min/Max/Peak pada Fluke 87V atau buzzer cepat menangkap lonjakan resistansi sesaat saat kabel digoyang perlahan. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Resistansi sehat kabel daya USB ≤ 0,2–0,5 Ω (total jalur VCC + GND).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Charger ponsel mengisi sangat lambat walau sumber 5,0 V normal. Pengukuran jatuh tegangan pada ujung beban menunjukkan turun ke 4,15 V pada arus 1,5 A → resistansi kabel = (5,00 − 4,15) / 1,5 = 0,57 Ω (berlebih!). Ganti kabel AWG lebih tebal. Latihan: (1) Hitung jatuh tegangan jika arus 2,0 A melalui kabel 0,4 Ω. (2) Mengapa pengujian kabel berbeban arus lebih akurat daripada hanya uji kontinuitas tanpa beban?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau uji listrik dasar kabel DC/USB.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap praktis skenario diagnostik lapangan. Bahasan ini dilanjutkan menuju Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kabel USB bagus hanya karena buzzer kontinuitas berbunyi saat kabel tergeletak diam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pengukuran Komponen Magnetik, Induktor, dan Transformator</h2></summary>

<p><strong>Catatan:</strong> Teknik praktis menguji lilitan transformator, polaritas titik (dot convention), resistansi DCR, serta saturasi induktor dengan DMM dan osiloskop. Rujukan utama: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <details>
  <summary><h3>A. Pengujian kontinuitas dan DCR lilitan transformator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan lilitan primer (220 V) dari sekunder (tegangan rendah) berdasarkan nilai resistansi DC (DCR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengujian kontinuitas dan DCR lilitan transformator pada Bab 14 (Pengukuran Komponen Magnetik, Induktor, dan Transformator)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengujian kontinuitas dan dcr lilitan transformator</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengujian kontinuitas dan dcr lilitan transformator (acuan numerik: 10 MΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengujian kontinuitas dan dcr lilitan transformator</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lilitan primer bertegangan tinggi memiliki jumlah lilitan banyak dan kawat tipis sehingga DCR tinggi (puluhan hingga ratusan ohm). Sekunder berarus besar memakai kawat tebal sehingga DCR sangat rendah (kurang dari 1–5 Ω). Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika DCR terbaca OL → lilitan putus; jika jauh lebih rendah dari normal → kemungkinan lilitan short antar-belitan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transformator daya kecil 220 V / 12 V diuji DMM: sisi primer terbaca 480 Ω, sisi sekunder terbaca 1,8 Ω. Tidak ada kebocoran (OL) antara primer, sekunder, dan inti besi. Latihan: (1) Mengapa uji hubung singkat antar lilitan halus kadang gagal terdeteksi hanya dengan DMM? (2) Apa arti nilai DCR lebih dari 10 MΩ antara primer dan bodi logam?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji megger tegangan tinggi (insulation tester).</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap uji komponen pasif bab 3. Bahasan ini dilanjutkan menuju "Verifikasi rasio lilitan dan polaritas titik transformator".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencolokkan lilitan sekunder beresistansi 1 Ω langsung ke stopkontak 220 V tanpa identifikasi DCR.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi rasio lilitan dan polaritas titik transformator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rasio tegangan N1/N2 dan fase lilitan (in-phase vs out-of-phase) memakai dua kanal osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Verifikasi rasio lilitan dan polaritas titik transformator pada Bab 14 (Pengukuran Komponen Magnetik, Induktor, dan Transformator)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada verifikasi rasio lilitan dan polaritas titik transformator</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada verifikasi rasio lilitan dan polaritas titik transformator (acuan numerik: 1 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait verifikasi rasio lilitan dan polaritas titik transformator</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berikan sinyal sinus aman rendah (misal 1–5 Vpp / 1 kHz) ke primer (Ch1) dan ukur tegangan sekunder (Ch2). Perbandingan amplitudo menyatakan rasio lilitan; fase 0° berarti titik sama, 180° berarti berlawanan. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_sekunder / V_primer = N_sekunder / N_primer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Input 4,00 Vpp di Ch1 menghasilkan 0,50 Vpp di Ch2 tanpa pembalikan fase → rasio N1:N2 = 8:1 sefase. Latihan: (1) Mengapa pengujian tidak boleh langsung memakai jala-jala PLN untuk identifikasi polaritas? (2) Apa akibat memasang dua lilitan sekunder paralel berlawanan fase?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pengujian tegangan aman meja kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Krusial saat mengidentifikasi transformator tanpa label atau merakit SMPS. Bahasan ini dilanjutkan menuju "Mendeteksi saturasi inti induktor dengan osiloskop".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua gulungan sekunder tanpa memeriksa kesesuaian fase 0° terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Mendeteksi saturasi inti induktor dengan osiloskop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati kemiringan arus di atas resistor shunt saat induktor daya diberi pulsa tegangan DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mendeteksi saturasi inti induktor dengan osiloskop pada Bab 14 (Pengukuran Komponen Magnetik, Induktor, dan Transformator) (melibatkan SMPS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mendeteksi saturasi inti induktor dengan osiloskop</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mendeteksi saturasi inti induktor dengan osiloskop</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mendeteksi saturasi inti induktor dengan osiloskop</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada induktor linear, arus naik membentuk garis lurus dI/dt = V/L. Saat inti ferit mencapai kejenuhan magnet (saturasi), induktansi jatuh tajam dan kurva arus melengkung naik vertikal secara drastis! Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikasi saturasi: kemiringan dI/dt melompat tajam sebelum pulsa selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Induktor buck 47 µH dipasang seri dengan shunt 0,1 Ω. Di bawah 1,5 A, tegangan shunt naik lurus mulus. Di atas 2,0 A, kurva melesat ke atas — menegaskan arus saturasi I_sat ≈ 2,0 A. Latihan: (1) Apa bahaya mengoperasikan induktor SMPS di daerah saturasi? (2) Mengapa probe arus klem (current probe) memudahkan pengujian ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau metode shunt resistif aman.</p>

  <h4>Keterkaitan</h4>
  <p>Validasi nyata angka I_sat datasheet pada konverter DC-DC. Bahasan ini dilanjutkan menuju "Pengukuran induktansi sederhana dengan rangkaian resonansi RL/LC".</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca rating arus termal (I_rms) induktor tanpa menguji batas I_sat.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran induktansi sederhana dengan rangkaian resonansi RL/LC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai induktansi L memakai frekuensi resonansi rangkaian LC yang diamati di osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran induktansi sederhana dengan rangkaian resonansi RL/LC pada Bab 14 (Pengukuran Komponen Magnetik, Induktor, dan Transformator)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran induktansi sederhana dengan rangkaian resonansi rl/lc</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran induktansi sederhana dengan rangkaian resonansi rl/lc (acuan numerik: 10 nF, 159 kHz, 50 kHz, 100 nF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran induktansi sederhana dengan rangkaian resonansi rl/lc</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian LC paralel/seri memiliki puncak resonansi di f_0 = 1 / (2π√(LC)). Dengan kapasitor diketahui C, L dihitung langsung dari f_0 terukur. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L = 1 / (4π² × f_0² × C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Induktor tanpa kode diparalelkan dengan kapasitor presisi C = 10 nF. Puncak resonansi terukur pada osiloskop berada di f_0 = 159 kHz → L = 1 / (4π² × 159000² × 10e-9) ≈ 100 µH! Latihan: (1) Hitung L jika f_0 = 50 kHz dengan C = 100 nF. (2) Mengapa kapasitor polipropilena/NP0 lebih disarankan daripada keramik Y5V untuk pengukuran ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Model ideal mengabaikan resistansi DCR dan kapasitansi parasitik lilitan.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi praktis saat meja kerja belum memiliki LCR meter dedikasi. Bahasan ini dilanjutkan menuju "Uji ring test cepat untuk transformator switching (flyback)".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitor elektrolitik terpolarisasi untuk membuat tangki resonansi AC LC.</p>

  </details>

  <details>
  <summary><h3>E. Uji ring test cepat untuk transformator switching (flyback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kualitas Q dan ada-tidaknya shorted turn pada lilitan switching memakai osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Uji ring test cepat untuk transformator switching (flyback) pada Bab 14 (Pengukuran Komponen Magnetik, Induktor, dan Transformator)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada uji ring test cepat untuk transformator switching (flyback)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada uji ring test cepat untuk transformator switching (flyback)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait uji ring test cepat untuk transformator switching (flyback)</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suntikan pulsa sempit ke gulungan tanpa beban menghasilkan osilasi teredam (ringing). Transformator sehat berdering 5–10 siklus; satu lilitan saja yang terhubung singkat langsung meredam osilasi dalam 1–2 siklus! Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah siklus teredam berbanding lurus dengan faktor kualitas Q lilitan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua transformator flyback identik diuji pulsa: unit A menunjukkan 7 gelombang teredam rapi; unit B mati dalam 1 siklus. Unit B terbukti mengalami shorted turn internal walau nilai DCR-nya terlihat hampir sama di DMM! Latihan: (1) Mengapa DCR DMM gagal melihat 1 lilitan terhubung singkat pada primer? (2) Apa syarat beban sekunder saat melakukan ring test?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip fungsional uji ring test.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan komponen magnetik dasar. Bahasan ini dilanjutkan menuju Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan ring test dengan beban sekunder masih terpasang sehingga memberikan kesimpulan palsu 'rusak'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengujian Rangkaian Mikrokontroler dan Clock Kristal</h2></summary>

<p><strong>Catatan:</strong> Teknik memeriksa kesehatan catu daya, osilator kristal/PLL, pin boot/reset, serta jalur pemrograman SWD/JTAG memakai kombinasi tiga alat ukur. Rujukan utama: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <details>
  <summary><h3>A. Mengukur osilator kristal tanpa mematikan osilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sensitivitas node XTAL berimpedansi tinggi terhadap kapasitansi probe 10× dan cara mengukurnya di pin XTAL_OUT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mengukur osilator kristal tanpa mematikan osilasi pada Bab 15 (Pengujian Rangkaian Mikrokontroler dan Clock Kristal)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mengukur osilator kristal tanpa mematikan osilasi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mengukur osilator kristal tanpa mematikan osilasi (acuan numerik: 15 pF, 8 MHz, 18 pF, 100 pF, 7,999 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mengukur osilator kristal tanpa mematikan osilasi</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Probe 10× menambah beban 12–15 pF yang dapat menggeser frekuensi kristal atau menghentikan osilasi jika disentuhkan ke pin XTAL_IN. Selalu ukur pada pin driver XTAL_OUT atau pin MCO (output clock internal). Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beban kapasitif ideal C_L = (C1 × C2) / (C1 + C2) + C_stray.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal 8 MHz memakai dua kapasitor beban 18 pF. Probe 1× (100 pF) langsung menghentikan osilasi. Beralih ke probe 10× (15 pF) pada pin XTAL_OUT menampilkan gelombang sinus ~7,999 MHz yang sehat. Latihan: (1) Mengapa fitur output MCO mikrokontroler jauh lebih aman untuk mengukur frekuensi PLL? (2) Berapa kapasitas ekuivalen seri dari dua kapasitor 22 pF?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain kapasitor beban kristal presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu jebakan paling populer saat debugging papan mikrokontroler baru. Bahasan ini dilanjutkan menuju "Verifikasi pin /RESET, BOOT, dan Watchdog Timer".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur pin XTAL_IN memakai probe 1× lalu menyimpulkan kristal mati.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi pin /RESET, BOOT, dan Watchdog Timer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap pulsa reset siklis akibat Watchdog Timer atau brown-out dengan mode trigger jatuh di osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Verifikasi pin /RESET, BOOT, dan Watchdog Timer pada Bab 15 (Pengujian Rangkaian Mikrokontroler dan Clock Kristal)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada verifikasi pin /reset, boot, dan watchdog timer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada verifikasi pin /reset, boot, dan watchdog timer</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait verifikasi pin /reset, boot, dan watchdog timer</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika mikrokontroler selalu kembali ke awal tiap beberapa milidetik, trigger Falling Edge pada pin /RESET mengungkap apakah reset terjadi secara periodik teratur (tanda Watchdog) atau acak (tanda noise/brown-out). Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periode reset konstan menunjukkan pemicu timer software/watchdog; pola acak menandakan gangguan daya/EMI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Layar osiloskop menunjukkan pulsa /RESET turun setiap tepat 1,02 detik. Ini langsung membuktikan penyebabnya adalah Watchdog Timer yang lupa di-refresh, bukan kerusakan regulator tegangan! Latihan: (1) Mengapa pin /RESET harus diberi resistor pull-up eksternal dan kapasitor kecil? (2) Apa indikasi visual pada osiloskop jika reset disebabkan oleh brown-out?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnostik perangkat keras pin reset.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat jam kerja pelacakan bug firmware. Bahasan ini dilanjutkan menuju "Debug antarmuka SWD/JTAG dengan Logic Analyzer".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan tombol reset tanpa debounce atau pull-up di lingkungan industri bising.</p>

  </details>

  <details>
  <summary><h3>C. Debug antarmuka SWD/JTAG dengan Logic Analyzer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam komunikasi 2-kawat SWD (SWCLK, SWDIO) atau JTAG untuk melacak mengapa debugger gagal terhubung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Debug antarmuka SWD/JTAG dengan Logic Analyzer pada Bab 15 (Pengujian Rangkaian Mikrokontroler dan Clock Kristal) (melibatkan SWD, JTAG, Logic Pro 8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada debug antarmuka swd/jtag dengan logic analyzer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada debug antarmuka swd/jtag dengan logic analyzer (acuan numerik: 100 kHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait debug antarmuka swd/jtag dengan logic analyzer</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saleae Logic Pro 8 langsung merekam aktivitas pin SWCLK/SWDIO saat tombol 'Connect' ditekan, memperlihatkan apakah target mengembalikan respons ACK atau tetap diam. Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek awal: frekuensi SWCLK (biasanya 100 kHz–4 MHz), level tegangan VREF, dan respons SWDIO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat IDE menampilkan 'No target connected', rekaman logic analyzer menunjukkan pulsa SWCLK berjalan bersih namun SWDIO selalu HIGH tanpa pull-down respons — tanda pin /RESET target tertahan rendah atau solder kaki SWDIO lepas. Latihan: (1) Mengapa menurunkan kecepatan clock SWD ke 100 kHz membantu pengujian papan dengan kabel jumper panjang? (2) Sebutkan fungsi pin VREF/VTref pada header SWD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol debug tingkat instruksi ARM CoreSight.</p>

  <h4>Keterkaitan</h4>
  <p>Keterampilan praktis wajib bagi pengembang firmware tertanam. Bahasan ini dilanjutkan menuju "Pengukuran timing interupsi dan latensi eksekusi kode (GPIO toggle)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tegangan VREF pada header JTAG/SWD saat menggunakan papan 1,8 V.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran timing interupsi dan latensi eksekusi kode (GPIO toggle)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan 1 pin GPIO cadangan sebagai penanda waktu (benchmark pin) yang diukur dengan osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran timing interupsi dan latensi eksekusi kode (GPIO toggle) pada Bab 15 (Pengujian Rangkaian Mikrokontroler dan Clock Kristal) (melibatkan UART)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran timing interupsi dan latensi eksekusi kode (gpio toggle)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran timing interupsi dan latensi eksekusi kode (gpio toggle) (acuan numerik: 100 µs, 10 kHz, 18 µs, 18%, 82%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran timing interupsi dan latensi eksekusi kode (gpio toggle)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atur pin GPIO = HIGH tepat saat fungsi/ISR dimulai dan LOW tepat saat selesai. Osiloskop menampilkan lebar pulsa durasi eksekusi CPU secara real-time bebas overhead debugger. Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beban CPU_% = (durasi_ISR / periode_interupsi) × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Interupsi kontrol motor dipicu setiap 100 µs (10 kHz). Pin penanda GPIO terukur HIGH selama 18 µs → beban CPU sebesar 18%! Sisa 82% tersedia untuk komunikasi dan antarmuka layar. Latihan: (1) Hitung beban CPU jika ISR memakan 42 µs pada periode 50 µs. (2) Mengapa cara toggle GPIO jauh lebih akurat daripada mencetak log printf via UART?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau teknik instrumentasi eksternal sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Trik rekayasa paling efektif untuk profil kinerja real-time. Bahasan ini dilanjutkan menuju "Deteksi lonjakan arus saat inisialisasi periferal (ADC/Radio)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan perintah printf lambat di dalam ISR lalu bingung mengapa sistem mengalami timing overrun.</p>

  </details>

  <details>
  <summary><h3>E. Deteksi lonjakan arus saat inisialisasi periferal (ADC/Radio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengorelasikan pulsa GPIO debug dengan penurunan tegangan rel VCC menggunakan 2 kanal osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Deteksi lonjakan arus saat inisialisasi periferal (ADC/Radio) pada Bab 15 (Pengujian Rangkaian Mikrokontroler dan Clock Kristal) (melibatkan BOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada deteksi lonjakan arus saat inisialisasi periferal (adc/radio)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada deteksi lonjakan arus saat inisialisasi periferal (adc/radio) (acuan numerik: 120 µs, 100 µF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait deteksi lonjakan arus saat inisialisasi periferal (adc/radio)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasang Ch1 di pin GPIO sebelum modul radio dihidupkan dan Ch2 di rel 3,3 V (kopling AC). Lonjakan turun tegangan yang tepat sejajar dengan tepi Ch1 membuktikan kecukupan kapasitor bulk. Sumber: Rigol DS1054Z Specification Sheet; Saleae Logic Pro 8 Product Fact Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas jatuh tegangan aman harus menyisakan margin ≥ 0,2 V di atas ambang Brown-Out Reset (BOR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika modul Wi-Fi mulai menyala (Ch1 naik), Ch2 (rel 3,3 V) drop −0,45 V menjadi 2,85 V selama 120 µs — tepat memicu BOR 2,9 V! Menambahkan kapasitor bulk 100 µF dekat modul langsung memangkas drop menjadi hanya −0,08 V. Latihan: (1) Mengapa kopling AC 200 mV/div membuat drop ini terlihat jauh lebih tajam daripada DC 1 V/div? (2) Sebutkan dua parameter kapasitor yang memengaruhi besarnya drop sesaat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan ESR/ESL tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik penanda waktu GPIO dengan analisis daya bab 9. Bahasan ini dilanjutkan menuju Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan catu daya USB laptop ber-resistansi kabel tinggi untuk menyalahkan desain PCB sendiri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengukuran Sinyal Motor, PWM, dan Relay</h2></summary>

<p><strong>Catatan:</strong> Mengamati gelombang PWM penggerak motor, spike induktif back-EMF, dioda flyback, serta bahaya isolasi saat menguji beban induktif. Rujukan utama: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <details>
  <summary><h3>A. Verifikasi frekuensi, duty cycle, dan dead-time sinyal PWM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur waktu mati (dead-time) antara pulsa gate MOSFET sisi atas dan bawah pada jembatan H-bridge memakai 2 kanal osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Verifikasi frekuensi, duty cycle, dan dead-time sinyal PWM pada Bab 16 (Pengukuran Sinyal Motor, PWM, dan Relay)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada verifikasi frekuensi, duty cycle, dan dead-time sinyal pwm</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada verifikasi frekuensi, duty cycle, dan dead-time sinyal pwm (acuan numerik: 20 kHz, 350 ns, 0 ns, 20 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait verifikasi frekuensi, duty cycle, dan dead-time sinyal pwm</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dead-time mencegah kedua MOSFET satu kaki (high-side &amp; low-side) menyala bersamaan (shoot-through) yang dapat langsung meledakkan driver. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan t_dead_ukur ≥ t_off_max_MOSFET + margin keamanan (tipikal 100–500 ns).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ch1 mengukur Gate High-Side dan Ch2 mengukur Gate Low-Side pada jembatan H 20 kHz. Kursor waktu menunjukkan jeda 350 ns di mana keduanya sama-sama di 0 V sebelum pasangan berikutnya naik — bebas shoot-through! Latihan: (1) Apa akibat jika dead-time = 0 ns atau terjadi overlap 20 ns? (2) Mengapa dead-time terlalu besar menurunkan efisiensi dan menambah distorsi?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pengukuran tegangan gate rendah; gate mengambang wajib memakai probe diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Validasi kritis sebelum menghubungkan motor berarus tinggi. Bahasan ini dilanjutkan menuju "Menangkap lonjakan induktif back-EMF dan uji dioda flyback".</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit klip ground Ch1 pada sumber (source) MOSFET high-side yang sedang berayun ke 24 V/48 V.</p>

  </details>

  <details>
  <summary><h3>B. Menangkap lonjakan induktif back-EMF dan uji dioda flyback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan efektivitas dioda flyback dalam menjepit lonjakan tegangan V = −L(dI/dt) saat relay/solenoid dimatikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menangkap lonjakan induktif back-EMF dan uji dioda flyback pada Bab 16 (Pengukuran Sinyal Motor, PWM, dan Relay)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menangkap lonjakan induktif back-emf dan uji dioda flyback</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menangkap lonjakan induktif back-emf dan uji dioda flyback</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menangkap lonjakan induktif back-emf dan uji dioda flyback</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban induktif menentang perubahan arus mendadak. Tanpa dioda flyback, tegangan balik dapat melonjak ratusan volt dan merusak transistor driver. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan puncak terjepit idealnya ≤ V_suplai + V_f_dioda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kumparan relay 12 V dimatikan tanpa dioda flyback: mode Single osiloskop menangkap paku tegangan negatif/positif mencapai 85 V (melampaui batas 40 V transistor NPN!). Setelah memasang dioda 1N4007 antiparalel, puncak terjepit rapi pada 12,7 V. Latihan: (1) Mengapa dioda Schottky lebih cepat menjepit lonjakan switching cepat? (2) Apa risiko jika polaritas dioda flyback terpasang terbalik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit snubber RCD lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian visual langsung hukum Faraday di meja kerja. Bahasan ini dilanjutkan menuju "Pengukuran arus motor dengan clamp meter vs shunt resistor".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira relay kecil 5 V tidak membutuhkan dioda flyback karena tegangan kerjanya rendah.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran arus motor dengan clamp meter vs shunt resistor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara penjepit arus non-invasif (clamp meter AC/DC) untuk arus besar dan resistor shunt presisi untuk bentuk gelombang dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengukuran arus motor dengan clamp meter vs shunt resistor pada Bab 16 (Pengukuran Sinyal Motor, PWM, dan Relay)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengukuran arus motor dengan clamp meter vs shunt resistor</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengukuran arus motor dengan clamp meter vs shunt resistor (acuan numerik: 200 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengukuran arus motor dengan clamp meter vs shunt resistor</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clamp meter berbasis efek Hall mengukur arus DC/AC tanpa memutus kabel. Resistor shunt seri ber-nilai kecil (10–100 mΩ) terhubung ke osiloskop memberikan respons bandwidth tinggi untuk melihat riak arus PWM. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_disipasi_shunt = I² × R_shunt; pastikan rating daya resistor cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor DC 24 V menarik arus start 4 A. Shunt 0,05 Ω menghasilkan 200 mV (daya panas hanya 0,8 W) sehingga aman diamati di osiloskop untuk memverifikasi lonjakan inrush. Latihan: (1) Mengapa shunt 1 Ω tidak cocok untuk motor 5 A (hitung jatuh tegangan dan panas)? (2) Kapan clamp meter Hall-effect wajib dinolkan (zero) sebelum pengukuran DC?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensor arus terisolasi fluxgate.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keamanan dan akurasi saat menguji sistem elektromekanik. Bahasan ini dilanjutkan menuju "Menguji pantulan (bouncing) kontak relay dan sakelar".</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepitkan dua kawat (positif dan negatif) sekaligus ke dalam rahang clamp meter sehingga bacaan selalu nol.</p>

  </details>

  <details>
  <summary><h3>D. Menguji pantulan (bouncing) kontak relay dan sakelar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur durasi bouncing mekanis sakelar memakai mode Single Trigger osiloskop guna menentukan parameter debounce.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menguji pantulan (bouncing) kontak relay dan sakelar pada Bab 16 (Pengukuran Sinyal Motor, PWM, dan Relay)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menguji pantulan (bouncing) kontak relay dan sakelar</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menguji pantulan (bouncing) kontak relay dan sakelar (acuan numerik: 4,2 ms, 10 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menguji pantulan (bouncing) kontak relay dan sakelar</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontak logam memantul membuka-menutup berkali-kali selama ratusan mikrodetik hingga belasan milidetik saat ditekan. Nilai terukur dipakai sebagai dasar durasi filter debounce software maupun hardware. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Durasi debounce aman ≥ 2× waktu bouncing maksimum hasil ukur 10 kali pengujian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sakelar taktil diuji 10 kali dengan mode Single (timebase 1 ms/div). Pantulan terlama berlangsung 4,2 ms. Maka timer debounce perangkat lunak disetel pada 10 ms agar responsif namun bebas double-trigger. Latihan: (1) Mengapa mode trigger Normal dipakai untuk mengamati berbagai pantulan berturut-turut? (2) Apa perbedaan bouncing saat sakelar ditekan vs dilepas?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian komponen elektromekanik standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data pengukuran langsung ke desain FSM debouncer Buku 32. Bahasan ini dilanjutkan menuju "Keselamatan isolasi saat menguji inverter dan motor industri".</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak angka delay debounce secara acak (misal 100 µs) tanpa pernah mengukur pantulan asli komponen.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan isolasi saat menguji inverter dan motor industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan wajib penggunaan active differential probe atau meter CAT III/IV baterai saat berhadapan dengan tenaga 220/380 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keselamatan isolasi saat menguji inverter dan motor industri pada Bab 16 (Pengukuran Sinyal Motor, PWM, dan Relay) (melibatkan CAT III, CAT IV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keselamatan isolasi saat menguji inverter dan motor industri</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keselamatan isolasi saat menguji inverter dan motor industri</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keselamatan isolasi saat menguji inverter dan motor industri</li>
    <li>Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada alasan teknis untuk memutus pin ground bumi steker osiloskop (cheater plug). Pengukuran non-isolasi pada sirkuit jala-jala berisiko sengatan listrik fatal dan merusak peralatan. Sumber: Fluke 87V Detailed Specifications; Rigol DS1054Z Specification Sheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilihan aman tegangan tinggi: (1) Active Differential Probe, (2) Oscilloscope terisolasi tiap kanal, (3) DMM CAT III/IV baterai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi yang ingin melihat bentuk tegangan gate driver sisi tinggi inverter 310 V DC wajib memakai differential probe berating ≥ 600 V CAT III agar chasis dan tangan tetap berada pada potensial ground bumi aman. Latihan: (1) Jelaskan mengapa kabel ground probe osiloskop biasa dapat memicu ledakan bila menyentuh titik fasa. (2) Sebutkan dua keunggulan DMM CAT IV dibanding CAT II pada panel utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengingat keselamatan tegangan tinggi; bukan pengganti pelatihan K3 listrik berlisensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang prinsip keselamatan bab 1. Bahasan ini dilanjutkan menuju Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas kawat ground pada colokan listrik osiloskop agar dapat mengukur langsung terminal 220 V.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Otomasi Pengukuran dan Akuisisi Data (SCPI, USB, LAN)</h2></summary>

<p><strong>Catatan:</strong> Pengenalan antarmuka kendali jarak jauh SCPI pada osiloskop dan DMM meja agar pengukuran berulang dapat diotomatisasi dengan skrip. Rujukan utama: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB).</p>

  <details>
  <summary><h3>A. Antarmuka fisik: USB-TMC, LAN (LXI), dan serial/GPIB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antarmuka komunikasi paling praktis antara PC dan osiloskop untuk akuisisi data otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Antarmuka fisik: USB-TMC, LAN (LXI), dan serial/GPIB pada Bab 17 (Otomasi Pengukuran dan Akuisisi Data (SCPI, USB, LAN)) (melibatkan Rigol DS1054Z, DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada antarmuka fisik: usb-tmc, lan (lxi), dan serial/gpib</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada antarmuka fisik: usb-tmc, lan (lxi), dan serial/gpib</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait antarmuka fisik: usb-tmc, lan (lxi), dan serial/gpib</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rigol DS1054Z mendukung USB-Device (USBTMC), LAN (LXI compliant), serta USB-Host untuk menyimpan tangkapan layar ke flashdisk. LAN LXI menyediakan isolasi galvanik bawaan via transformator Ethernet! Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>LAN TCP port 5555 (raw socket SCPI) sering menjadi koneksi paling stabil bebas driver USB rumit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengujian otomatis di rak uji pabrik bersuhu tinggi, menghubungkan osiloskop via kabel LAN lebih tahan derau EMI dan terisolasi secara elektrik dibanding kabel USB langsung. Latihan: (1) Apa keuntungan isolasi transformator Ethernet saat mengukur rangkaian berpotensi ground berbeda? (2) Sebutkan satu kegunaan port USB-Host depan pada DS1054Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi router jaringan pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani instrumen meja kerja ke sistem pengujian otomatis (ATE). Bahasan ini dilanjutkan menuju "Sintaks dasar perintah SCPI (*IDN?, :MEAS?, :WAV?)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kabel USB terlalu panjang lebih dari 5 meter tanpa repeater di dekat mesin penggerak motor.</p>

  </details>

  <details>
  <summary><h3>B. Sintaks dasar perintah SCPI (*IDN?, :MEAS?, :WAV?)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan perintah teks SCPI sederhana untuk menanyakan identitas alat, mengubah skala, dan membaca Vpp.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Sintaks dasar perintah SCPI (*IDN?, :MEAS?, :WAV?) pada Bab 17 (Otomasi Pengukuran dan Akuisisi Data (SCPI, USB, LAN))</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada sintaks dasar perintah scpi (*idn?, :meas?, :wav?)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada sintaks dasar perintah scpi (*idn?, :meas?, :wav?) (acuan numerik: 50 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait sintaks dasar perintah scpi (*idn?, :meas?, :wav?)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SCPI (Standard Commands for Programmable Instruments) memakai hierarki teks ASCII yang mudah dibaca. Perintah umum diawali bintang (*IDN?, *RST), sedangkan kueri diakhiri tanda tanya (?). Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: '*IDN?' → mengembalikan 'RIGOL TECHNOLOGIES,DS1054Z,...'; ':MEAS:VPP? CHAN1' → membaca Vpp kanal 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skrip pengujian memeriksa 100 unit catu daya secara otomatis: kirim ':SINGLE', tunggu akuisisi selesai, kirim ':MEAS:VPP? CHAN1', catat ke CSV, lalu tampilkan PASS bila Vpp kurang dari 50 mV! Latihan: (1) Bedakan perintah perintah set (:CHAN1:SCAL 1.0) vs kueri (:CHAN1:SCAL?). (2) Mengapa perintah '*OPC?' penting untuk menunggu proses selesai sebelum membaca hasil?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keseluruhan manual SCPI ratusan halaman.</p>

  <h4>Keterkaitan</h4>
  <p>Standar lintas vendor (Keysight, Tektronix, Rigol, Fluke). Bahasan ini dilanjutkan menuju "Ekspor tangkapan layar dan data gelombang mentah (CSV/BIN)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim kueri pembacaan terlalu cepat setelah mengubah timebase tanpa menunggu penyelesaian akuisisi.</p>

  </details>

  <details>
  <summary><h3>C. Ekspor tangkapan layar dan data gelombang mentah (CSV/BIN)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format CSV (mudah dibaca di Excel/Python) vs format biner (jauh lebih cepat dan hemat ruang untuk 12 Mpts).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ekspor tangkapan layar dan data gelombang mentah (CSV/BIN) pada Bab 17 (Otomasi Pengukuran dan Akuisisi Data (SCPI, USB, LAN)) (melibatkan UART)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ekspor tangkapan layar dan data gelombang mentah (csv/bin)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ekspor tangkapan layar dan data gelombang mentah (csv/bin) (acuan numerik: 200 MB, 12 MB, 1,5 MB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ekspor tangkapan layar dan data gelombang mentah (csv/bin)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data CSV menyimpan setiap titik sampel sebagai teks ASCII (~15–20 byte/titik), sehingga 12 Mpts membengkak menjadi ~200 MB. Format biner hanya memakai 1 byte per sampel ADC 8-bit (~12 MB). Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio ukuran CSV vs Biner ≈ 15:1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji satu paket UART 100 kpts, format CSV (~1,5 MB) sangat praktis untuk dibuka cepat di spreadsheet. Namun saat merekam jutaan sampel kontinu, selalu gunakan format biner/WFM agar transfer cepat. Latihan: (1) Perkirakan ukuran berkas teks CSV untuk 1.000.000 sampel (asumsi 16 byte/sampel). (2) Mengapa informasi skala vertikal (V/div) dan offset wajib dicatat saat menyimpan data ADC biner?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek format penyimpanan data.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan dokumentasi laporan uji teknik. Bahasan ini dilanjutkan menuju "Pengolahan data akuisisi dengan Python (PyVISA / Matplotlib)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan screenshot gambar PNG saja tanpa menyimpan data mentah saat data perlu dihitung ulang di kemudian hari.</p>

  </details>

  <details>
  <summary><h3>D. Pengolahan data akuisisi dengan Python (PyVISA / Matplotlib)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang alur kerja sederhana: kueri data dari osiloskop → konversi ke volt/detik → analisis statistik/FFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengolahan data akuisisi dengan Python (PyVISA / Matplotlib) pada Bab 17 (Otomasi Pengukuran dan Akuisisi Data (SCPI, USB, LAN)) (melibatkan PyVISA)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengolahan data akuisisi dengan python (pyvisa / matplotlib)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengolahan data akuisisi dengan python (pyvisa / matplotlib)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengolahan data akuisisi dengan python (pyvisa / matplotlib)</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka standar PyVISA menghubungkan skrip Python ke instrumen lewat USB/LAN. Hasil array tegangan dapat diuji otomatis terhadap ambang batas desain tanpa kesalahan baca manusia. Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur: open_resource() → query(':WAV:DATA?') → validasi batas → simpan laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim QA mengotomatisasi uji drift suhu 24 jam pada 1 regulator: skrip membaca DMM setiap 10 detik (8.640 titik data), menghitung mean, min, max, dan deviasi standar otomatis, lalu menghasilkan grafik laporan siap cetak. Latihan: (1) Sebutkan dua manfaat uji otomatis 24 jam dibandingkan pencatatan manual. (2) Mengapa pencatatan timestamp UTC/ISO penting dalam berkas log?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan kode driver lengkap di dalam buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas praktik penggunaan instrumen modern di era rekayasa berbasis data. Bahasan ini dilanjutkan menuju "Dokumentasi laporan pengujian yang dapat direproduksi".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penanganan timeout komunikasi sehingga skrip pengujian panjang hang di jam ke-18.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi laporan pengujian yang dapat direproduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencantumkan metadata pengaturan alat ukur (probe, coupling, BW limit, sample rate, suhu) agar hasil uji dapat diulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Dokumentasi laporan pengujian yang dapat direproduksi pada Bab 17 (Otomasi Pengukuran dan Akuisisi Data (SCPI, USB, LAN)) (melibatkan DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada dokumentasi laporan pengujian yang dapat direproduksi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada dokumentasi laporan pengujian yang dapat direproduksi (acuan numerik: 20 MHz, 25 °C, 28 mV)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait dokumentasi laporan pengujian yang dapat direproduksi</li>
    <li>Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu angka hasil ukur tanpa konteks pengaturan tidak bernilai ilmiah. Laporan wajib memuat: model &amp; nomor seri alat, tanggal kalibrasi, rasio probe, kopling, BW limit, sample rate, dan kondisi beban. Sumber: Rigol DS1054Z Specification Sheet (USB, LAN LXI, GPIB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standar metadata minimum: Siapa, Kapan, Alat, Pengaturan, Beban, Hasil, Batas Lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan 'Riak 5 V = 28 mVpp (DS1054Z, Ch1 10× spring ground, AC, BW Limit 20 MHz, 250 MSa/s, beban 1,0 A, 25 °C)' dapat langsung diverifikasi ulang oleh insinyur lain kapan saja. Latihan: (1) Mengapa tulisan singkat 'Riak = 28 mV' saja berisiko menimbulkan sengketa QA? (2) Sebutkan manfaat menyimpan berkas setup (.stp) di osiloskop untuk pengujian berulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dokumentasi teknik meja kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan budaya kerja rekayasa profesional. Bahasan ini dilanjutkan menuju Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melampirkan tangkapan layar terpotong yang menghilangkan skala vertikal, horizontal, dan info sample rate.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Komparatif Spesifikasi Instrumen Kelas Meja</h2></summary>

<p><strong>Catatan:</strong> Membaca datasheet multimeter, osiloskop, dan logic analyzer secara kritis agar terhindar dari jebakan pemasaran serta memilih spesifikasi tepat guna. Rujukan utama: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <details>
  <summary><h3>A. Membedakan spesifikasi terjamin (guaranteed) vs tipikal (typical)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai parameter mana yang dapat dipakai sebagai syarat lulus/gagal QA dan mana yang sekadar referensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Membedakan spesifikasi terjamin (guaranteed) vs tipikal (typical) pada Bab 18 (Studi Komparatif Spesifikasi Instrumen Kelas Meja) (melibatkan Fluke 87V, True-RMS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada membedakan spesifikasi terjamin (guaranteed) vs tipikal (typical)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada membedakan spesifikasi terjamin (guaranteed) vs tipikal (typical) (acuan numerik: 25 °C, 0,05%, 28 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait membedakan spesifikasi terjamin (guaranteed) vs tipikal (typical)</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi terjamin diuji pabrik pada rentang suhu dan umur kalibrasi tertentu. Angka tipikal mewakili rata-rata kinerja unit pada suhu ruang 25 °C tanpa jaminan batas penuh. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan spesifikasi batas maksimum/terjamin untuk toleransi produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Fluke 87V, akurasi DC ±(0,05% + 1) berlaku terjamin selama 1 tahun pada 18–28 °C. Umur baterai ~400 jam merupakan nilai tipikal tanpa backlight (akan berkurang bila backlight sering dinyalakan). Latihan: (1) Mengapa angka tipikal tidak boleh dijadikan satu-satunya syarat sertifikasi? (2) Sebutkan dua catatan kaki penting pada spesifikasi AC True-RMS Fluke 87V.</p>

  <h4>Batas Cakupan</h4>
  <p>Melanjutkan disiplin membaca datasheet dari Buku 31–32.</p>

  <h4>Keterkaitan</h4>
  <p>Keterampilan evaluasi kritis sebelum membeli peralatan laboratorium. Bahasan ini dilanjutkan menuju "Matriks perbandingan: Multimeter vs Osiloskop vs Logic Analyzer".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh klaim brosur pemasaran depan memiliki jaminan toleransi yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Matriks perbandingan: Multimeter vs Osiloskop vs Logic Analyzer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan ketiga instrumen pada tabel perbandingan kanal, bandwidth, resolusi vertikal, memori, isolasi, dan aplikasi utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Matriks perbandingan: Multimeter vs Osiloskop vs Logic Analyzer pada Bab 18 (Studi Komparatif Spesifikasi Instrumen Kelas Meja) (melibatkan CAT III, SPI, True-RMS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada matriks perbandingan: multimeter vs osiloskop vs logic analyzer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada matriks perbandingan: multimeter vs osiloskop vs logic analyzer (acuan numerik: 0,05%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait matriks perbandingan: multimeter vs osiloskop vs logic analyzer</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DMM unggul di akurasi DC/RMS (0,05%), portabilitas, dan isolasi CAT III/IV. Osiloskop unggul di bentuk gelombang analog, bandwidth MHz, dan rise time. Logic Analyzer unggul di jumlah kanal, kedalaman memori, dan decoding protokol panjang. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada satu instrumen tunggal yang menggantikan 100% peran dua instrumen lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel memilih alat: cek short VCC–GND → DMM; cek ripple buck 30 mVpp → DSO; cek 10.000 paket SPI → Logic Analyzer; cek tegangan fasa VFD 480 V → DMM CAT III True-RMS. Latihan: (1) Jelaskan mengapa Mixed-Signal Oscilloscope (MSO) mencoba menggabungkan DSO dan Logic Analyzer. (2) Sebutkan satu kekurangan MSO dibanding USB Logic Analyzer untuk rekam berdurasi jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tiga pilar instrumen cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis akhir perbandingan perangkat. Bahasan ini dilanjutkan menuju "Jebakan pemasaran: bandwidth setara vs real-time sample rate".</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu alat saja (misal DSO murah) untuk seluruh tugas pengukuran daya, protokol, dan isolasi tegangan tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Jebakan pemasaran: bandwidth setara vs real-time sample rate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi osiloskop berlabel bandwidth tinggi tetapi memiliki sample rate dan memori akuisisi terlalu kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Jebakan pemasaran: bandwidth setara vs real-time sample rate pada Bab 18 (Studi Komparatif Spesifikasi Instrumen Kelas Meja) (melibatkan Rigol DS1054Z)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada jebakan pemasaran: bandwidth setara vs real-time sample rate</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada jebakan pemasaran: bandwidth setara vs real-time sample rate (acuan numerik: 100 MHz, 50 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait jebakan pemasaran: bandwidth setara vs real-time sample rate</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Osiloskop 100 MHz dengan sample rate hanya 250 MSa/s tidak memenuhi aturan 5× (hanya 2,5 sampel/siklus pada frekuensi penuh). Periksa selalu rasio f_sample / BW dan memory depth saat semua kanal aktif! Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria sehat DSO: f_sample_all_ch ≥ 4×–5× BW dan memory depth ≥ 1–10 Mpts.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Rigol DS1054Z (50 MHz, 1 GSa/s 1 ch, 250 MSa/s 4 ch): di 1–2 kanal rasio mencapai 10×–20× BW (sangat sehat!); di 4 kanal rasio tepat 5× BW. Latihan: (1) Evaluasi apakah DSO 100 MHz dengan 200 MSa/s (4 ch) memadai untuk menangkap pulsa transien tunggal 100 MHz. (2) Apa arti klaim 'Equivalent Time Sampling 25 GSa/s' pada brosur alat murah?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kelas DSO pemula–menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi pembeli dari spesifikasi semu. Bahasan ini dilanjutkan menuju "Memahami biaya tersembunyi: probe, kalibrasi, dan aksesori".</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli osiloskop hanya berdasarkan angka MHz terbesar tanpa memeriksa sample rate per kanal saat semua kanal aktif.</p>

  </details>

  <details>
  <summary><h3>D. Memahami biaya tersembunyi: probe, kalibrasi, dan aksesori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperhitungkan kebutuhan probe diferensial, current probe, kabel silikon berkualitas, dan biaya kalibrasi berkala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Memahami biaya tersembunyi: probe, kalibrasi, dan aksesori pada Bab 18 (Studi Komparatif Spesifikasi Instrumen Kelas Meja) (melibatkan CAT III)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada memahami biaya tersembunyi: probe, kalibrasi, dan aksesori</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada memahami biaya tersembunyi: probe, kalibrasi, dan aksesori</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait memahami biaya tersembunyi: probe, kalibrasi, dan aksesori</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Osiloskop canggih menjadi terbatas bila hanya dilengkapi probe murah tak terkompensasi. Aksesori keselamatan (klip isolasi CAT III, sekering HRC cadangan) adalah bagian tak terpisahkan dari anggaran. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total Cost of Ownership (TCO) = Harga alat + Aksesori wajib + Kalibrasi tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laboratorium kecil yang membeli osiloskop sering kali perlu menyisihkan anggaran tambahan untuk probe cadangan 10× berkualitas, klip spring ground, dan 1 set kabel grabber logic analyzer berlapis silikon lentur. Latihan: (1) Mengapa probe diferensial tegangan tinggi kadang berharga hampir sama dengan osiloskopnya sendiri? (2) Sebutkan dua aksesori wajib yang langsung meningkatkan keamanan DMM.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan harga ritel aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Pendekatan realistis perencanaan laboratorium teknik. Bahasan ini dilanjutkan menuju "Evaluasi keausan dan kapan alat ukur harus diganti".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 100% anggaran pada unit utama sambil memakai kabel uji rapuh berisiko tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi keausan dan kapan alat ukur harus diganti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali indikator kerusakan struktural atau keusangan alat (misal BNC kendor, LCD buram, gagal kalibrasi, casing retak).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Evaluasi keausan dan kapan alat ukur harus diganti pada Bab 18 (Studi Komparatif Spesifikasi Instrumen Kelas Meja)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada evaluasi keausan dan kapan alat ukur harus diganti</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada evaluasi keausan dan kapan alat ukur harus diganti</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait evaluasi keausan dan kapan alat ukur harus diganti</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alat dengan retak casing dekat jack input atau isolasi probe terbuka wajib segera dihentikan pemakaiannya (tag-out) demi keselamatan pengguna, walaupun masih dapat menyala. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas tertinggi penggantian: kerusakan integritas keselamatan CAT III/IV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika multimeter yang pernah terjatuh keras mulai menampilkan nilai tegangan AC melompat tidak stabil atau gagal uji nol kalibrasi melebihi 3× batas datasheet, alat harus dikirim servis/kalibrasi ulang atau dipensiunkan. Latihan: (1) Mengapa konektor BNC yang aus dapat memicu pembacaan intermiten di osiloskop? (2) Sebutkan alasan mengapa kabel probe lama dengan retak isolasi tidak boleh ditambal lakban.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kriteria kelayakan operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan pemilihan dan perawatan instrumen. Bahasan ini dilanjutkan menuju Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menggunakan multimeter ber-casing retak untuk mengukur panel listrik tegangan tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Daftar Periksa Praktis dan Jembatan ke Instrumentasi Lanjut</h2></summary>

<p><strong>Catatan:</strong> Panduan alur kerja standar di meja kerja elektronika dari persiapan hingga pelaporan, serta transisi menuju spectrum analyzer dan VNA. Rujukan utama: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <details>
  <summary><h3>A. Daftar periksa keselamatan sebelum menyalakan rangkaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan verifikasi 5 poin wajib sebelum memberi tegangan pada prototipe atau panel uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Daftar periksa keselamatan sebelum menyalakan rangkaian pada Bab 19 (Daftar Periksa Praktis dan Jembatan ke Instrumentasi Lanjut)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada daftar periksa keselamatan sebelum menyalakan rangkaian</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada daftar periksa keselamatan sebelum menyalakan rangkaian (acuan numerik: 150 mA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait daftar periksa keselamatan sebelum menyalakan rangkaian</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periksa: (1) Batas tegangan/CAT alat sesuai sumber, (2) Posisi colokan kabel merah (V/Ω vs A/mA), (3) Kondisi isolasi kabel &amp; probe, (4) Kontinuitas VCC–GND (cold test), (5) Batas arus power supply sudah disetel rendah. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu verifikasi 30 detik dapat mencegah kerusakan komponen jutaan rupiah maupun cedera.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengujian papan prototipe motor baru, penerapan batas arus 150 mA menyelamatkan IC driver MOSFET seharga Rp 120.000 ketika ada 1 jalur kapasitor filter terpasang terbalik. Latihan: (1) Mengapa kabel merah DMM wajib dikembalikan ke jack V/Ω segera setelah selesai mengukur arus? (2) Apa risiko menyambungkan ground osiloskop sebelum memastikan referensi GND rangkaian?</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa umum laboratorium tegangan rendah dan panel distribusi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup praktis keselamatan lintas seluruh bab. Bahasan ini dilanjutkan menuju "Alur kerja 4 tahap pelacakan kerusakan (troubleshooting)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan power supply tanpa menyetel batas proteksi arus (current limit) pada pengujian perdana.</p>

  </details>

  <details>
  <summary><h3>B. Alur kerja 4 tahap pelacakan kerusakan (troubleshooting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode bagi-dua (divide and conquer) secara sistematis dari catu daya menuju sinyal digital dan analog.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Alur kerja 4 tahap pelacakan kerusakan (troubleshooting) pada Bab 19 (Daftar Periksa Praktis dan Jembatan ke Instrumentasi Lanjut) (melibatkan SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada alur kerja 4 tahap pelacakan kerusakan (troubleshooting)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada alur kerja 4 tahap pelacakan kerusakan (troubleshooting)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait alur kerja 4 tahap pelacakan kerusakan (troubleshooting)</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap 1: Observasi visual &amp; bau/panas (mati). Tahap 2: Ukur rel tegangan DC &amp; ground (DMM). Tahap 3: Verifikasi clock, reset, dan kualitas sinyal (DSO). Tahap 4: Dekode komunikasi &amp; urutan logika (Logic Analyzer). Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip bagi-dua: uji titik tengah rantai sinyal untuk langsung mengeliminasi 50% kemungkinan kerusakan tiap langkah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rantai 8 blok (Input → Penguat → Filter → ADC → MCU → SPI → Flash → Display), mengukur tepat di keluaran ADC langsung membuktikan apakah kerusakan berada di sisi analog (blok 1–4) atau sisi digital (blok 5–8) hanya dalam 1 pengukuran! Latihan: (1) Mengapa inspeksi visual (kaca pembesar) wajib dilakukan sebelum daya dinyalakan? (2) Kapan strategi mengganti IC secara acak justru memperparah kerusakan PCB?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi pemecahan masalah tingkat papan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan ketiga instrumen dalam satu pola pikir rekayasa terstruktur. Bahasan ini dilanjutkan menuju "Ringkasan parameter acuan cepat ketiga instrumen utama".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti banyak komponen secara bersamaan sehingga menghilangkan petunjuk akar masalah asli.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan parameter acuan cepat ketiga instrumen utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat dan menerapkan angka batas kritis dari Fluke 87V, Rigol DS1054Z, dan Saleae Logic Pro 8 tanpa salah pakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ringkasan parameter acuan cepat ketiga instrumen utama pada Bab 19 (Daftar Periksa Praktis dan Jembatan ke Instrumentasi Lanjut) (melibatkan Fluke 87V, True-RMS, CAT III, DS1054Z, Logic Pro 8)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ringkasan parameter acuan cepat ketiga instrumen utama</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ringkasan parameter acuan cepat ketiga instrumen utama (acuan numerik: 0,05%, 20 kHz, 1 kHz, 10 MΩ, 50 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ringkasan parameter acuan cepat ketiga instrumen utama</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluke 87V: 6.000 count, DC ±(0,05%+1), AC 20 kHz True-RMS (LPF 1 kHz), CAT III 1000 V / IV 600 V, 10 MΩ. DS1054Z: 4 ch, 50 MHz, 1 GSa/s (250 MSa/s 4 ch), 12 Mpts, 1 MΩ || 15 pF. Logic Pro 8: 8 ch, 500 MSPS (4 ch) / 100 MSPS (8 ch), 12-bit analog 50 MSPS (3 ch). Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan selalu rentang, impedansi, dan batas frekuensi sinyal target dengan tabel acuan ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal target: clock SPI 25 MHz @ 3,3 V. Tidak dapat diukur DMM (maks 200 kHz). Di DSO 50 MHz hanya terlihat tepi melengkung halus (cukup cek level &amp; ringing). Di Logic Pro 8 (500 MSPS, 4 ch) seluruh frame byte terbaca sempurna! Latihan: (1) Pilih instrumen terbaik untuk mengukur 220 Vrms AC panel utama. (2) Alat mana yang dipakai untuk melihat overshoot 30% pada tepi naik 5 ns?</p>

  <h4>Batas Cakupan</h4>
  <p>Angka mengacu pada model referensi spesifik yang dipelajari sepanjang buku.</p>

  <h4>Keterkaitan</h4>
  <p>Lembar pegangan ringkas di meja laboratorium. Bahasan ini dilanjutkan menuju "Daftar periksa penyiapan rekaman bukti teknis".</p>

  <h4>Kesalahan umum</h4>
  <p>Melampaui batas bandwidth atau rating CAT instrumen tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa penyiapan rekaman bukti teknis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan tangkapan layar osiloskop dan logic analyzer yang bersih, informatif, serta siap masuk ke laporan proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Daftar periksa penyiapan rekaman bukti teknis pada Bab 19 (Daftar Periksa Praktis dan Jembatan ke Instrumentasi Lanjut) (melibatkan I2C)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada daftar periksa penyiapan rekaman bukti teknis</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada daftar periksa penyiapan rekaman bukti teknis (acuan numerik: 240 ns, 300 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait daftar periksa penyiapan rekaman bukti teknis</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berikan label nama kanal jelas (SCK, MOSI, VCC, RST), atur trigger sehingga event penting berada di tengah layar, aktifkan kursor penunjuk selisih Δt/ΔV, dan simpan berkas data mentah beserta pengaturan. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu gambar rapi yang diberi anotasi menggantikan 10 paragraf penjelasan verbal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangkapan layar I2C diberi nama kanal 'SDA' dan 'SCL', skala 2 V/div, timebase 5 µs/div, plus kursor menyorot waktu naik SDA = 240 ns (lulus batas ≤ 300 ns). Rekan tim di kota lain langsung memahami hasil uji dalam 3 detik! Latihan: (1) Sebutkan 3 informasi wajib yang harus tampak di tangkapan layar osiloskop. (2) Mengapa latar belakang putih (inverted print mode) lebih hemat tinta untuk laporan cetak?</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan dokumentasi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan lulusan atau insinyur masuk ke standar pelaporan industri. Bahasan ini dilanjutkan menuju "Penutup dan jembatan ke cabang Telekomunikasi (Spectrum Analyzer)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim foto layar osiloskop miring buram dari kamera ponsel tanpa keterangan skala atau nama sinyal.</p>

  </details>

  <details>
  <summary><h3>E. Penutup dan jembatan ke cabang Telekomunikasi (Spectrum Analyzer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan pengukuran domain waktu/protokol buku ini dan mengarahkan kelanjutan studi instrumen RF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Penutup dan jembatan ke cabang Telekomunikasi (Spectrum Analyzer) pada Bab 19 (Daftar Periksa Praktis dan Jembatan ke Instrumentasi Lanjut)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada penutup dan jembatan ke cabang telekomunikasi (spectrum analyzer)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada penutup dan jembatan ke cabang telekomunikasi (spectrum analyzer) (acuan numerik: 2,4 GHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait penutup dan jembatan ke cabang telekomunikasi (spectrum analyzer)</li>
    <li>Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah menguasai Multimeter Digital, Osiloskop, dan Logic Analyzer, pembaca siap menangani hampir seluruh tantangan perakitan, verifikasi, dan perbaikan elektronika DC, analog audio/daya, hingga digital kecepatan menengah. Sumber: Fluke 87V; Rigol DS1054Z; Saleae Logic Pro 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta lanjut: domain waktu &amp; protokol (Buku 33) → domain frekuensi RF (Spectrum Analyzer &amp; VNA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengkarakterisasi penguat RF 2,4 GHz, mengukur daya pancar harmonisa pemancar LoRa dalam satuan dBm, atau menyetel impedansi antena 50 Ω, pengukuran beralih ke Spectrum Analyzer dan Vector Network Analyzer yang dibahas pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal. Latihan: (1) Sebutkan perbedaan utama domain tampilan antara osiloskop dan spectrum analyzer. (2) Kemampuan inti mana dari Buku 33 yang tetap dipakai saat merancang papan RF?</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan kembali Batas Cakupan: TIDAK membahas spectrum analyzer (dibahas di cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 19 bab Buku 33 secara tuntas dan terstruktur. Bahasan ini dilanjutkan menuju penutup evaluasi buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap osiloskop 50 MHz dan FFT 8-bit dapat menggantikan fungsi spectrum analyzer RF pada frekuensi gigahertz.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ul>
  <li>Fluke Corporation. Fluke 83V and 87V Digital Multimeter Detailed Specifications Sheet. https://docs.rs-online.com/11a2/0900766b815556a4.pdf</li>
  <li>IEC / EN 61010-1. Safety Requirements for Electrical Equipment for Measurement, Control, and Laboratory Use (CAT I–IV Overvoltage Categories).</li>
  <li>RIGOL Technologies. DS1054Z / DS1000Z Series Digital Oscilloscope Specification Sheet. https://assets.testequity.com/te1/Documents/pdf/rigol/Rigol-DS1054Z-Specification.pdf</li>
  <li>Saleae, Inc. Logic Pro 8 USB Logic Analyzer Product Fact Sheet. https://downloads.saleae.com/specs/Logic+Pro+8+Product+Fact+Sheet.pdf</li>
  <li>Tektronix, Inc. ABCs of Probes Primer (60W-6053-x). Prinsip kompensasi, kapasitansi beban, dan ground spring probe osiloskop.</li>
  <li>SCPI Consortium. Standard Commands for Programmable Instruments (SCPI-99), Volume 1: Syntax and Style.</li>
  <li>PyVISA Developers. PyVISA Documentation: Virtual Instrument Software Architecture wrapper for Python. https://pyvisa.readthedocs.io/</li>
  <li>ARM Limited. ARM Debug Interface Architecture Specification (ADIv5.0 to ADIv5.2) — Serial Wire Debug (SWD) &amp; JTAG.</li>
</ul>
</details>
