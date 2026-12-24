<h1>Kompresor Piston, Screw, dan Sentrifugal</h1>

<h2>Daftar Bab Buku 79</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memandu insinyur mesin dan manajer utilitas memahami pemilihan, termodinamika, efisiensi, regulasi kapasitas, sistem pendinginan, kualitas udara ISO 8573-1, pengering, perawatan, dan forensik kegagalan kompresor piston (reciprocating), rotary screw, vane, scroll, dan sentrifugal multi-tingkat. Kompresor aksial dibahas pada Buku 80; kompresor refrigerasi khusus pada Buku 51; dan turbocharger mesin pada Buku 19.</p>

<p><strong>Rujukan Utama:</strong> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>); API 618 (6th ed., 2024, <em>Reciprocating Compressors</em>); API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>); API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>); ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

<details>
<summary><h2>Bab 1: Peta klasifikasi kompresor dan udara tekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peta klasifikasi kompresor dan udara tekan melalui rangkaian materi: Prinsip kompresi volumetrik versus kinetik (dinamik), Satuan kapasitas FAD, SCFM, dan kondisi referensi ISO 1217, Pengaruh elevasi, suhu, dan kelembapan terhadap kapasitas, Rasio tekanan dan batas suhu keluar kompresi adiabatik, Kriteria awal memilih piston, screw, vane, atau sentrifugal.</p>

  <details>
  <summary><h3>A. Prinsip kompresi volumetrik versus kinetik (dinamik)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan mekanisme kenaikan tekanan pada kompresor perpindahan positif dan sentrifugal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mekanisme kenaikan tekanan pada kompresor perpindahan positif dan sentrifugal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kompresor volumetrik (piston, screw, vane, scroll) memperkecil volume gas; kompresor kinetik (sentrifugal) mempercepat gas lalu memperlambatnya di diffuser.</li><li>Langkah analisis utama: tentukan rasio tekanan $r_p = P_2 / P_1$ dan kapasitas aliran FAD.</li><li>Titik kendali dan verifikasi: gunakan sentrifugal untuk debit sangat besar kontinu bebas oli.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor volumetrik (piston, screw, vane, scroll) memperkecil volume gas; kompresor kinetik (sentrifugal) mempercepat gas lalu memperlambatnya di diffuser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio tekanan $r_p = P_2 / P_1$ dan kapasitas aliran FAD; 2. Gunakan volumetrik untuk tekanan tinggi atau debit kecil-menengah; 3. Gunakan sentrifugal untuk debit sangat besar kontinu bebas oli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik membutuhkan udara bebas oli $Q=120\ \text{m}^3/\text{menit}$ pada $7$ bar gauge ($8$ bar abs). Jenis kompresor mana yang paling tepat? <em>Kunci singkat:</em> Kompresor sentrifugal multi-tingkat dengan intercooler (kapasitas besar, bebas oli, kontinu).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kompresor aksial yang dibahas pada Buku 80 atau turbocharger pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Satuan kapasitas FAD, SCFM, dan kondisi referensi ISO 1217</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kompresor piston kecil berderet banyak untuk menggantikan satu kompresor sentrifugal atau screw besar.</p>

  </details>

  <details>
  <summary><h3>B. Satuan kapasitas FAD, SCFM, dan kondisi referensi ISO 1217</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengonversi aliran udara bebas (FAD) ke aliran massa dan aliran terkompresi aktual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi aliran udara bebas (FAD) ke aliran massa dan aliran terkompresi aktual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Menurut ISO 1217, FAD (Free Air Delivery) adalah laju alir volume udara yang keluar, dikonversi kembali ke kondisi suhu dan tekanan masuk kompresor (standar: 1 bar abs, $20^\circ\text{C}$, RH 0%).</li><li>Langkah analisis utama: pastikan basis pengukuran ($P_1, T_1$) pada lembar data vendor.</li><li>Titik kendali dan verifikasi: jangan mencampur satuan Nm³/menit ($0^\circ\text{C}$) dengan m³/menit FAD ($20^\circ\text{C}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut ISO 1217, FAD (Free Air Delivery) adalah laju alir volume udara yang keluar, dikonversi kembali ke kondisi suhu dan tekanan masuk kompresor (standar: 1 bar abs, $20^\circ\text{C}$, RH 0%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan basis pengukuran ($P_1, T_1$) pada lembar data vendor; 2. Hitung laju alir pada tekanan keluar memakai hukum gas ideal $Q_2 = Q_1 (P_1/P_2)(T_2/T_1)$; 3. Jangan mencampur satuan Nm³/menit ($0^\circ\text{C}$) dengan m³/menit FAD ($20^\circ\text{C}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor menghasilkan FAD $Q_1=10\ \text{m}^3/\text{menit}$ ($P_1=1$ bar abs, $T_1=293$ K). Hitung volume udara terkompresi per menit di tangki $P_2=8$ bar abs pada $T_2=313$ K. <em>Kunci singkat:</em> $Q_2 = 10 \times (1/8) \times (313/293) \approx 1{,}34\ \text{m}^3/\text{menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur uji gas alam basah dengan faktor kompresibilitas $Z$ tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip kompresi volumetrik versus kinetik (dinamik)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh elevasi, suhu, dan kelembapan terhadap kapasitas</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ukuran pipa udara terkompresi langsung memakai nilai FAD atmosferik tanpa dibagi rasio tekanan absolut.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh elevasi, suhu, dan kelembapan terhadap kapasitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan koreksi kerapatan udara masuk saat kompresor dipasang di dataran tinggi atau ruang panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan koreksi kerapatan udara masuk saat kompresor dipasang di dataran tinggi atau ruang panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kenaikan suhu masuk menurunkan rapat massa udara ($\rho = P/(RT)$), sehingga daya spesifik memburuk dan kapasitas massa turun.</li><li>Langkah analisis utama: ukur tekanan barometrik lokal lokasi pemasangan.</li><li>Titik kendali dan verifikasi: perhitungkan kondensasi uap air setelah intercooler/aftercooler.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu masuk menurunkan rapat massa udara ($\rho = P/(RT)$), sehingga daya spesifik memburuk dan kapasitas massa turun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tekanan barometrik lokal lokasi pemasangan; 2. Pastikan udara hisap diambil dari ruang sejuk berventilasi baik (hindari udara panas buangan kompresor); 3. Perhitungkan kondensasi uap air setelah intercooler/aftercooler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu udara masuk naik dari $20^\circ\text{C}$ ($293$ K) ke $40^\circ\text{C}$ ($313$ K) pada tekanan sama, hitung persen penurunan massa udara yang masuk per putaran. <em>Kunci singkat:</em> $1 - (293/313) \approx 6{,}4\%$ (kapasitas massa turun $6{,}4\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan sistem pengering udara (refrigerant/desiccant dryer) lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Satuan kapasitas FAD, SCFM, dan kondisi referensi ISO 1217</em>, subbab ini menjadi fondasi langsung untuk <em>Rasio tekanan dan batas suhu keluar kompresi adiabatik</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang udara panas radiator kompresor ke dalam ruang mesin tertutup yang sama dengan saluran hisap.</p>

  </details>

  <details>
  <summary><h3>D. Rasio tekanan dan batas suhu keluar kompresi adiabatik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung suhu akhir gas setelah kompresi satu tingkat untuk mencegah bahaya pengapian oli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu akhir gas setelah kompresi satu tingkat untuk mencegah bahaya pengapian oli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $T_2 = T_1 \left(\frac{P_2}{P_1}\right)^{(\gamma - 1)/\gamma}$ dengan $\gamma = 1{,}4$ untuk udara kering ($\frac{\gamma-1}{\gamma} = 0{,}2857$).</li><li>Langkah analisis utama: ubah seluruh tekanan dan suhu ke satuan absolut (bar abs, Kelvin).</li><li>Titik kendali dan verifikasi: bagi kenaikan suhu $(\Delta T_{\text{s}})$ dengan efisiensi isentropik $\eta_s$ untuk suhu aktual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_2 = T_1 \left(\frac{P_2}{P_1}\right)^{(\gamma - 1)/\gamma}$ dengan $\gamma = 1{,}4$ untuk udara kering ($\frac{\gamma-1}{\gamma} = 0{,}2857$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah seluruh tekanan dan suhu ke satuan absolut (bar abs, Kelvin); 2. Hitung $T_2$ teoretis isentropik; 3. Bagi kenaikan suhu $(\Delta T_{\text{s}})$ dengan efisiensi isentropik $\eta_s$ untuk suhu aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara ($T_1=300$ K, $P_1=1$ bar abs) dikompresi satu tingkat hingga $P_2=8$ bar abs ($\gamma=1{,}4$). Hitung suhu akhir isentropik $T_{2s}$. <em>Kunci singkat:</em> $T_{2s} = 300 \times 8^{0{,}2857} \approx 543{,}4$ K ($270{,}3^\circ\text{C}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan sifat gas hidrokarbon campuran non-ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh elevasi, suhu, dan kelembapan terhadap kapasitas</em>, subbab ini menjadi fondasi langsung untuk <em>Kriteria awal memilih piston, screw, vane, atau sentrifugal</em>. <em>Sumber:</em> ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tekanan gauge (mis. 7 bar) langsung ke dalam rumus rasio tekanan tanpa ditambah 1 bar atmosfer.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria awal memilih piston, screw, vane, atau sentrifugal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan rentang daya, tekanan, dan pola beban ke jenis kompresor paling ekonomis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rentang daya, tekanan, dan pola beban ke jenis kompresor paling ekonomis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Piston cocok untuk beban terputus kecil/tekanan tinggi; screw cocok untuk operasi kontinu 24/7 (15–300 kW); sentrifugal untuk kapasitas sangat besar stabil.</li><li>Langkah analisis utama: evaluasi profil kerja harian (siklik vs kontinu 24/7).</li><li>Titik kendali dan verifikasi: bandingkan efisiensi energi spesifik ($\text{kW}/(\text{m}^3/\text{menit})$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Piston cocok untuk beban terputus kecil/tekanan tinggi; screw cocok untuk operasi kontinu 24/7 (15–300 kW); sentrifugal untuk kapasitas sangat besar stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi profil kerja harian (siklik vs kontinu 24/7); 2. Tetapkan kebutuhan udara bebas oli (Kelas 0) atau berpelumas; 3. Bandingkan efisiensi energi spesifik ($\text{kW}/(\text{m}^3/\text{menit})$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel kecil hanya menggunakan udara tekan $20\%$ waktu pada $8$ bar, sementara pabrik botol beroperasi $24$ jam kontinu di $7$ bar. Tentukan jenis kompresor ideal keduanya. <em>Kunci singkat:</em> Bengkel = piston tangki besar; pabrik botol = rotary screw (atau VSD screw).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kompresor refrigerasi hermetik yang menjadi cakupan Buku 51.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rasio tekanan dan batas suhu keluar kompresi adiabatik</em>, subbab ini menjadi fondasi langsung untuk <em>Konstruksi aksi tunggal, aksi ganda, dan crosshead</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kompresor piston berpendingin udara untuk pabrik manufaktur kontinu 24 jam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kompresor reciprocating (piston)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompresor reciprocating (piston) melalui rangkaian materi: Konstruksi aksi tunggal, aksi ganda, dan crosshead, Volume clearance dan efisiensi volumetrik ($\eta_v$), Kompresi bertingkat dengan intercooling optimal, Katup hisap/buang tipe plate, reed, dan pemeliharaannya, Penyeimbangan inersia dan peredaman pulsasi pipa.</p>

  <details>
  <summary><h3>A. Konstruksi aksi tunggal, aksi ganda, dan crosshead</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan kompresor piston kecil trunk-piston dari kompresor industri berat bercrosshead.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kompresor piston kecil trunk-piston dari kompresor industri berat bercrosshead.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Aksi ganda menekan gas di kedua sisi piston dalam satu langkah penuh; crosshead memisahkan silinder proses dari karter oli agar udara lebih bersih.</li><li>Langkah analisis utama: identifikasi kebutuhan bebas oli dan jam kerja tahunan.</li><li>Titik kendali dan verifikasi: wajib pakai desain crosshead API 618 untuk industri proses kontinu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksi ganda menekan gas di kedua sisi piston dalam satu langkah penuh; crosshead memisahkan silinder proses dari karter oli agar udara lebih bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kebutuhan bebas oli dan jam kerja tahunan; 2. Gunakan trunk-piston (aksi tunggal) untuk daya kecil $<15$ kW; 3. Wajib pakai desain crosshead API 618 untuk industri proses kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor aksi ganda berdiameter $d=0{,}20$ m ($A_p=0{,}0314\ \text{m}^2$), batang $d_r=0{,}04$ m ($A_r=0{,}00126\ \text{m}^2$), langkah $S=0{,}15$ m, $n=600$ rpm. Hitung kapasitas sapuan teoretis. <em>Kunci singkat:</em> $V_{\text{swept}} = (2A_p - A_r) S n \approx 5{,}54\ \text{m}^3/\text{menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis elemen hingga tegangan batang piston.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kriteria awal memilih piston, screw, vane, atau sentrifugal</em>, subbab ini menjadi fondasi langsung untuk <em>Volume clearance dan efisiensi volumetrik ($\eta_v$)</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan luas batang piston $A_r$ pada sisi crank-end kompresor aksi ganda.</p>

  </details>

  <details>
  <summary><h3>B. Volume clearance dan efisiensi volumetrik ($\eta_v$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penurunan kapasitas aktual akibat ekspansi kembali gas sisa di ruang rugi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan kapasitas aktual akibat ekspansi kembali gas sisa di ruang rugi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $\eta_v = 1 - c \left[ \left(\frac{P_2}{P_1}\right)^{1/n} - 1 \right]$ dengan $c = V_c / V_s$ rasio volume clearance dan $n$ indeks politropik.</li><li>Langkah analisis utama: ukur atau baca rasio ruang rugi $c$ (umumnya $3$–$8\%$).</li><li>Titik kendali dan verifikasi: evaluasi mengapa tekanan buang berlebih memotong efisiensi volumetrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_v = 1 - c \left[ \left(\frac{P_2}{P_1}\right)^{1/n} - 1 \right]$ dengan $c = V_c / V_s$ rasio volume clearance dan $n$ indeks politropik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur atau baca rasio ruang rugi $c$ (umumnya $3$–$8\%$); 2. Substitusi rasio tekanan absolut dan eksponen politropik $n$; 3. Evaluasi mengapa tekanan buang berlebih memotong efisiensi volumetrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor memiliki clearance $c=0{,}05$, rasio tekanan $r_p=6$, dan $n=1{,}3$. Hitung efisiensi volumetrik teoretis. <em>Kunci singkat:</em> $6^{1/1{,}3}\approx 3{,}97$; $\eta_v = 1 - 0{,}05(2{,}97) \approx 85{,}2\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rugi kebocoran dinamis cincin piston dan katup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konstruksi aksi tunggal, aksi ganda, dan crosshead</em>, subbab ini menjadi fondasi langsung untuk <em>Kompresi bertingkat dengan intercooling optimal</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar volume ruang rugi (clearance pocket) hanya mengubah suhu tanpa memangkas kapasitas udara masuk.</p>

  </details>

  <details>
  <summary><h3>C. Kompresi bertingkat dengan intercooling optimal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan rasio tekanan antar-tingkat yang meminimalkan kerja total dan suhu gas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio tekanan antar-tingkat yang meminimalkan kerja total dan suhu gas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Untuk $m$ tingkat dengan pendinginan sempurna kembali ke $T_1$, rasio optimal tiap tingkat identik: $r_{\text{stage}} = (P_{\text{akhir}} / P_{\text{awal}})^{1/m}$.</li><li>Langkah analisis utama: hitung tekanan antara ideal $P_i = \sqrt{P_1 P_2}$ (untuk 2 tingkat).</li><li>Titik kendali dan verifikasi: tambahkan pemisah kondensat (KO drum) setelah intercooler.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $m$ tingkat dengan pendinginan sempurna kembali ke $T_1$, rasio optimal tiap tingkat identik: $r_{\text{stage}} = (P_{\text{akhir}} / P_{\text{awal}})^{1/m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tekanan antara ideal $P_i = \sqrt{P_1 P_2}$ (untuk 2 tingkat); 2. Periksa suhu keluar tiap tingkat agar tetap di bawah batas aman (umumnya $<150$–$170^\circ\text{C}$); 3. Tambahkan pemisah kondensat (KO drum) setelah intercooler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara dikompresi dari $P_1=1$ bar abs ke $P_3=16$ bar abs memakai 2 tingkat ber-intercooling. Hitung tekanan antara ideal $P_2$ dan rasio tiap tingkat. <em>Kunci singkat:</em> $P_2 = \sqrt{1 \times 16} = 4$ bar abs ($r=4$ per tingkat).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan termal penukar panas shell-and-tube intercooler penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Volume clearance dan efisiensi volumetrik ($\eta_v$)</em>, subbab ini menjadi fondasi langsung untuk <em>Katup hisap/buang tipe plate, reed, dan pemeliharaannya</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio tekanan tidak seimbang antar-tingkat sehingga suhu keluar satu tingkat melonjak berbahaya.</p>

  </details>

  <details>
  <summary><h3>D. Katup hisap/buang tipe plate, reed, dan pemeliharaannya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami cara kerja katup otomatis kompresor piston dan tanda kegagalannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara kerja katup otomatis kompresor piston dan tanda kegagalannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Katup piston bekerja murni dari beda tekanan (self-actuating); pegas patah atau kerak karbon menyebabkan kebocoran balik dan panas berlebih.</li><li>Langkah analisis utama: pantau suhu tutup katup hisap dan buang (katup bocor akan terasa jauh lebih panas).</li><li>Titik kendali dan verifikasi: lakukan inspeksi katup tiap 2.000–4.000 jam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katup piston bekerja murni dari beda tekanan (self-actuating); pegas patah atau kerak karbon menyebabkan kebocoran balik dan panas berlebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau suhu tutup katup hisap dan buang (katup bocor akan terasa jauh lebih panas); 2. Jaga kualitas oli dan suhu keluar rendah agar tidak terbentuk deposit karbon (coking); 3. Lakukan inspeksi katup tiap 2.000–4.000 jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suhu pipa hisap normalnya $30^\circ\text{C}$ tetapi penutup katup hisap silinder 2 terukur $95^\circ\text{C}$. Apa dugaan kerusakan paling pasti? <em>Kunci singkat:</em> Katup hisap silinder 2 bocor sehingga gas panas bertekanan menyembur balik ke sisi hisap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika perancangan pegas katup frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompresi bertingkat dengan intercooling optimal</em>, subbab ini menjadi fondasi langsung untuk <em>Penyeimbangan inersia dan peredaman pulsasi pipa</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan oli pelumas mesin otomotif biasa pada kompresor piston yang memicu deposit karbon cepat.</p>

  </details>

  <details>
  <summary><h3>E. Penyeimbangan inersia dan peredaman pulsasi pipa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurangi getaran fondasi dan resonansi pipa pada kompresor reciprocating.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi getaran fondasi dan resonansi pipa pada kompresor reciprocating.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Langkah piston periodik memicu gaya inersia primer/sekunder dan gelombang pulsasi tekanan di pipa hisap/buang.</li><li>Langkah analisis utama: gunakan botol peredam pulsasi (pulsation dampener/volume bottle) tepat di nosel silinder.</li><li>Titik kendali dan verifikasi: evaluasi pemisahan frekuensi alami pipa dari harmonisa rpm.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah piston periodik memicu gaya inersia primer/sekunder dan gelombang pulsasi tekanan di pipa hisap/buang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan botol peredam pulsasi (pulsation dampener/volume bottle) tepat di nosel silinder; 2. Gunakan penyangga pipa kuat yang tahan getaran siklik; 3. Evaluasi pemisahan frekuensi alami pipa dari harmonisa rpm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor berputar pada $n=900$ rpm ($15$ Hz). Sebutkan frekuensi dasar dan harmonisa kedua eksitasi pulsasi silinder aksi tunggal. <em>Kunci singkat:</em> Dasar $15$ Hz; harmonisa kedua $30$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup studi akustik API 618 Approach 3 skala kilang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Katup hisap/buang tipe plate, reed, dan pemeliharaannya</em>, subbab ini menjadi fondasi langsung untuk <em>Geometri rotor heliks jantan/betina dan rasio volume internal ($V_i$)</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggantung pipa buang kompresor piston panjang memakai klem tipis ringan hingga retak lelah di dekat las flens.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kompresor rotary screw (oil-injected dan oil-free)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompresor rotary screw (oil-injected dan oil-free) melalui rangkaian materi: Geometri rotor heliks jantan/betina dan rasio volume internal ($V_i$), Kompresor screw injeksi oli (oil-flooded) dan separator, Kompresor screw bebas oli (oil-free) dua tingkat, Regulasi kapasitas slide valve, inlet throttling, dan VSD, Perlindungan katup termostatik oli dan tekanan minimum.</p>

  <details>
  <summary><h3>A. Geometri rotor heliks jantan/betina dan rasio volume internal ($V_i$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan prinsip kompresi kontinu tanpa katup serta konsep under/over-compression.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip kompresi kontinu tanpa katup serta konsep under/over-compression.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Profil asimetris rotor male (biasanya 4–5 lobus) dan female (5–6 alur) membentuk ruang kompresi ber-rasio volume tetap $V_i = V_{\text{in}}/V_{\text{out}}$.</li><li>Langkah analisis utama: cocokkan $V_i$ kompresor terhadap rasio tekanan operasi pabrik ($P_i = P_1 V_i^n$).</li><li>Titik kendali dan verifikasi: pilih tipe screw ber-$V_i$ variabel (slide valve) jika tekanan kerja sering berubah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil asimetris rotor male (biasanya 4–5 lobus) dan female (5–6 alur) membentuk ruang kompresi ber-rasio volume tetap $V_i = V_{\text{in}}/V_{\text{out}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan $V_i$ kompresor terhadap rasio tekanan operasi pabrik ($P_i = P_1 V_i^n$); 2. Hindari operasi jauh di bawah atau di atas $P_i$ untuk menekan rugi daya; 3. Pilih tipe screw ber-$V_i$ variabel (slide valve) jika tekanan kerja sering berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor screw ber-$V_i=4{,}5$ dijalankan pada $P_1=1$ bar abs ($\gamma=1{,}4$ pendekatan kering). Hitung tekanan desain internal $P_i$ yang paling cocok. <em>Kunci singkat:</em> $P_i = 1 \times 4{,}5^{1{,}4} \approx 8{,}2$ bar abs ($7{,}2$ bar gauge).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manufaktur CNC gerinda profil rotor heliks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penyeimbangan inersia dan peredaman pulsasi pipa</em>, subbab ini menjadi fondasi langsung untuk <em>Kompresor screw injeksi oli (oil-flooded) dan separator</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kompresor screw $V_i$ tetap 10 bar untuk beroperasi permanen di jaringan pabrik 6 bar (rugi over-compression).</p>

  </details>

  <details>
  <summary><h3>B. Kompresor screw injeksi oli (oil-flooded) dan separator</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami tiga fungsi oli injeksi serta sistem pemisahan oli dari udara tekan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami tiga fungsi oli injeksi serta sistem pemisahan oli dari udara tekan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Oli di dalam ruang rotor berfungsi sebagai: (1) pendingin langsung gas, (2) perapat celah internal, dan (3) pelumas rotor.</li><li>Langkah analisis utama: pastikan suhu keluar dijaga di atas titik embun tekan ($\sim 75$–$85^\circ\text{C}$) agar air tak mengemulsi oli.</li><li>Titik kendali dan verifikasi: pantau carry-over oli sisa (umumnya $1$–$3$ ppm).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Oli di dalam ruang rotor berfungsi sebagai: (1) pendingin langsung gas, (2) perapat celah internal, dan (3) pelumas rotor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan suhu keluar dijaga di atas titik embun tekan ($\sim 75$–$85^\circ\text{C}$) agar air tak mengemulsi oli; 2. Ganti filter oil separator saat jatuh tekanan melewati $0{,}8$–$1{,}0$ bar; 3. Pantau carry-over oli sisa (umumnya $1$–$3$ ppm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah filter oil separator yang tersumbat menaikkan jatuh tekan internal sebesar $1{,}0$ bar pada kompresor $7$ bar. Perkiraan kenaikan daya listrik akibat 1 bar ekstra ini adalah? <em>Kunci singkat:</em> Sekitar $6$–$7\%$ tambahan konsumsi daya motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kimia aditif oli sintetik PAO/ester.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Geometri rotor heliks jantan/betina dan rasio volume internal ($V_i$)</em>, subbab ini menjadi fondasi langsung untuk <em>Kompresor screw bebas oli (oil-free) dua tingkat</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan kompresor oil-injected pada beban sangat dingin berulang kali sehingga uap air mengembun mencemari oli.</p>

  </details>

  <details>
  <summary><h3>C. Kompresor screw bebas oli (oil-free) dua tingkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi alasan aplikasi makanan, farmasi, dan semikonduktor mewajibkan ruang kompresi kering.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi alasan aplikasi makanan, farmasi, dan semikonduktor mewajibkan ruang kompresi kering.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Timing gear menjaga celah mikroskopis antar-rotor sehingga tidak terjadi kontak logam dan tidak perlu oli di ruang gas (ISO 8573-1 Kelas 0).</li><li>Langkah analisis utama: gunakan pendinginan jaket dan intercooler antar-tingkat karena tanpa oli pendingin suhu gas naik tajam.</li><li>Titik kendali dan verifikasi: pastikan filter udara masuk sangat bersih dari debu halus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Timing gear menjaga celah mikroskopis antar-rotor sehingga tidak terjadi kontak logam dan tidak perlu oli di ruang gas (ISO 8573-1 Kelas 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pendinginan jaket dan intercooler antar-tingkat karena tanpa oli pendingin suhu gas naik tajam; 2. Periksa kondisi pelapis PTFE/MoS2 rotor secara berkala; 3. Pastikan filter udara masuk sangat bersih dari debu halus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa kompresor screw bebas oli bertekanan $8$ bar hampir selalu dibuat dua tingkat ber-intercooler dibanding satu tingkat pada tipe oil-injected? <em>Kunci singkat:</em> Tanpa oli penyerap panas, kompresi satu tingkat mencapai $>200^\circ\text{C}$ yang merusak rotor dan bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian validasi laboratorium ISO 8573-1 Kelas 0.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompresor screw injeksi oli (oil-flooded) dan separator</em>, subbab ini menjadi fondasi langsung untuk <em>Regulasi kapasitas slide valve, inlet throttling, dan VSD</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap filter coalescing biasa saja pada screw berpelumas sudah setara aman terhadap kebocoran oli seperti screw bebas oli.</p>

  </details>

  <details>
  <summary><h3>D. Regulasi kapasitas slide valve, inlet throttling, dan VSD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan efisiensi beban parsial ketiga metode pengendalian kapasitas screw.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efisiensi beban parsial ketiga metode pengendalian kapasitas screw.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Inlet throttling (load/unload) kurang efisien di beban parsial; VSD mengatur putaran rotor linier mengikuti kebutuhan udara aktual.</li><li>Langkah analisis utama: gunakan mode load/unload hanya untuk profil beban stabil $>80\%$.</li><li>Titik kendali dan verifikasi: hindari menjalankan VSD di bawah kecepatan minimum pelumasan ($25$–$30\%$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inlet throttling (load/unload) kurang efisien di beban parsial; VSD mengatur putaran rotor linier mengikuti kebutuhan udara aktual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan mode load/unload hanya untuk profil beban stabil $>80\%$; 2. Pilih VSD screw untuk beban fluktuatif (umumnya rentang efisien $35$–$85\%$); 3. Hindari menjalankan VSD di bawah kecepatan minimum pelumasan ($25$–$30\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor 75 kW beroperasi pada $55\%$ beban rata-rata selama 6.000 jam/tahun. Jika load/unload menarik $75\%$ daya ($56{,}25$ kW) dibanding VSD $58\%$ daya ($43{,}5$ kW), hitung penghematan per tahun (Rp1.500/kWh). <em>Kunci singkat:</em> Hemat $12{,}75 \times 6.000 \times 1.500 =$ Rp114,75 juta/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman controller PLC sekuensing multi-kompresor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompresor screw bebas oli (oil-free) dua tingkat</em>, subbab ini menjadi fondasi langsung untuk <em>Perlindungan katup termostatik oli dan tekanan minimum</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang VSD pada kompresor screw base-load yang 100% waktunya berjalan penuh di 50 Hz.</p>

  </details>

  <details>
  <summary><h3>E. Perlindungan katup termostatik oli dan tekanan minimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga kestabilan pelumasan dan mencegah kondensasi saat kompresor baru menyala.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kestabilan pelumasan dan mencegah kondensasi saat kompresor baru menyala.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Minimum Pressure Valve (MPV) mempertahankan tekanan tangki separator $\ge 4$ bar agar oli tetap bersirkulasi dan mencegah aliran balik dari jaringan.</li><li>Langkah analisis utama: pastikan katup termostatik mengarahkan oli bypass cooler saat dingin hingga mencapai suhu kerja ($\sim 70^\circ\text{C}$).</li><li>Titik kendali dan verifikasi: bersihkan sirip oil cooler secara rutin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimum Pressure Valve (MPV) mempertahankan tekanan tangki separator $\ge 4$ bar agar oli tetap bersirkulasi dan mencegah aliran balik dari jaringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan katup termostatik mengarahkan oli bypass cooler saat dingin hingga mencapai suhu kerja ($\sim 70^\circ\text{C}$); 2. Periksa fungsi check valve terintegrasi di dalam MPV; 3. Bersihkan sirip oil cooler secara rutin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa tekanan tangki separator wajib tetap di atas $4$ bar walau jaringan pabrik sementara sedang kosong saat start-up? <em>Kunci singkat:</em> Tekanan internal separator adalah pendorong sirkulasi oli pelumas dan kecepatan aliran terlalu tinggi akan menarik oli keluar melalui elemen separator.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pendingin air eksternal menara.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Regulasi kapasitas slide valve, inlet throttling, dan VSD</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip kompresor rotary vane eksentrik</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan atau mengunci terbuka MPV sehingga tekanan tangki separator jatuh dan oli terbawa keluar ke jaringan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kompresor rotary vane dan scroll</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompresor rotary vane dan scroll melalui rangkaian materi: Prinsip kompresor rotary vane eksentrik, Kompresor scroll bebas oli untuk aplikasi medis dan lab, Perbandingan efisiensi dan kebisingan vane, scroll, dan piston, Regulasi dan kontrol pengeringan udara skala kompak, Interval penggantian seal tip dan pelumasan ringan.</p>

  <details>
  <summary><h3>A. Prinsip kompresor rotary vane eksentrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan mekanisme bilah geser sentrifugal dalam casing silinder eksentrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme bilah geser sentrifugal dalam casing silinder eksentrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Rotor dipasang eksentrik terhadap casing; gaya sentrifugal mendorong bilah (vane) merapat ke dinding sehingga membentuk ruang kantong yang menyempit.</li><li>Langkah analisis utama: pastikan kecepatan putar minimum memadai agar gaya sentrifugal menjaga kontak vane.</li><li>Titik kendali dan verifikasi: pantau panjang sisa vane saat overhaul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rotor dipasang eksentrik terhadap casing; gaya sentrifugal mendorong bilah (vane) merapat ke dinding sehingga membentuk ruang kantong yang menyempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kecepatan putar minimum memadai agar gaya sentrifugal menjaga kontak vane; 2. Cek material vane (grafit/resin komposit untuk bebas oli atau baja/fenolik untuk berpelumas); 3. Pantau panjang sisa vane saat overhaul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila ketebalan/panjang bilah vane aus sebesar $10\%$ melewati batas pabrikan, apa risiko mekanik terbesarnya? <em>Kunci singkat:</em> Kebocoran internal melonjak tajam atau bilah keluar terlalu jauh dari alur lalu patah menghancurkan casing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pompa vakum rotary vane laboratorium bertekanan ultra-rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perlindungan katup termostatik oli dan tekanan minimum</em>, subbab ini menjadi fondasi langsung untuk <em>Kompresor scroll bebas oli untuk aplikasi medis dan lab</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kecepatan VFD terlalu rendah pada rotary vane sehingga bilah tidak menekan dinding casing dengan baik.</p>

  </details>

  <details>
  <summary><h3>B. Kompresor scroll bebas oli untuk aplikasi medis dan lab</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan keunggulan getaran rendah dan udara bersih pada kompresor dua spiral.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keunggulan getaran rendah dan udara bersih pada kompresor dua spiral.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Satu spiral diam dan satu spiral mengorbit tanpa berputar, menggeser kantong udara dari tepi luar ke pusat hingga keluar bertekanan.</li><li>Langkah analisis utama: pilih scroll bebas oli untuk rumah sakit, klinik gigi, dan laboratorium kecil ($2$–$15$ kW).</li><li>Titik kendali dan verifikasi: susun modul multi-scroll paralel untuk redundansi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu spiral diam dan satu spiral mengorbit tanpa berputar, menggeser kantong udara dari tepi luar ke pusat hingga keluar bertekanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih scroll bebas oli untuk rumah sakit, klinik gigi, dan laboratorium kecil ($2$–$15$ kW); 2. Manfaatkan suara rendah ($50$–$65$ dBA) untuk penempatan dekat area kerja; 3. Susun modul multi-scroll paralel untuk redundansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klinik gigi memerlukan udara bebas oli $400$ L/menit dengan batas kebisingan $<60$ dBA. Mengapa kompresor scroll lebih disukai dibanding piston? <em>Kunci singkat:</em> Bebas oli alami, nyaris tanpa getaran, bebas katup pegas, dan tingkat kebisingan jauh lebih rendah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresor scroll refrigerasi AC gedung yang ada di Buku 51.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip kompresor rotary vane eksentrik</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan efisiensi dan kebisingan vane, scroll, dan piston</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kompresor scroll untuk tekanan industri sangat tinggi ($>15$ bar) di luar desain batas rasio volumenya.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan efisiensi dan kebisingan vane, scroll, dan piston</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai trade-off daya spesifik, biaya awal, dan interval perawatan untuk skala kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai trade-off daya spesifik, biaya awal, dan interval perawatan untuk skala kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada skala daya $2$–$15$ kW, efisiensi spesifik berada pada kisaran dekat ($6$–$8\ \text{kW}/(\text{m}^3/\text{menit})$ di 7–8 bar), tetapi scroll dan vane unggul drastis dalam hal getaran dan bising.</li><li>Langkah analisis utama: bandingkan nilai $\text{kW}/(\text{m}^3/\text{menit})$ pada tekanan operasi sama.</li><li>Titik kendali dan verifikasi: pertimbangkan batas kebisingan ruang kerja sekitar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada skala daya $2$–$15$ kW, efisiensi spesifik berada pada kisaran dekat ($6$–$8\ \text{kW}/(\text{m}^3/\text{menit})$ di 7–8 bar), tetapi scroll dan vane unggul drastis dalam hal getaran dan bising.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai $\text{kW}/(\text{m}^3/\text{menit})$ pada tekanan operasi sama; 2. Perhitungkan biaya penggantian vane/seal tip vs ring piston; 3. Pertimbangkan batas kebisingan ruang kerja sekitar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor A menarik $11$ kW untuk $1{,}6\ \text{m}^3/\text{menit}$ dan Kompresor B menarik $11$ kW untuk $1{,}35\ \text{m}^3/\text{menit}$. Hitung daya spesifik keduanya. <em>Kunci singkat:</em> A $= 6{,}88$; B $= 8{,}15\ \text{kW}/(\text{m}^3/\text{menit})$ (A lebih hemat $15{,}6\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ruang kedap suara akustik eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompresor scroll bebas oli untuk aplikasi medis dan lab</em>, subbab ini menjadi fondasi langsung untuk <em>Regulasi dan kontrol pengeringan udara skala kompak</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi dua kompresor pada tekanan buang berbeda (mis. 7 bar vs 10 bar) tanpa normalisasi.</p>

  </details>

  <details>
  <summary><h3>D. Regulasi dan kontrol pengeringan udara skala kompak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan tangki penerima dan pengering agar kualitas udara alat medis/pneumatik terjaga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan tangki penerima dan pengering agar kualitas udara alat medis/pneumatik terjaga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Paket kompresor kecil sering memadukan tangki penerima dan refrigerated dryer untuk menekan titik embun (PDP) hingga $+3^\circ\text{C}$.</li><li>Langkah analisis utama: pasang auto-drain elektronik di dasar tangki penerima dan pengering.</li><li>Titik kendali dan verifikasi: cek fungsi katup pelepas pengaman tangki.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket kompresor kecil sering memadukan tangki penerima dan refrigerated dryer untuk menekan titik embun (PDP) hingga $+3^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang auto-drain elektronik di dasar tangki penerima dan pengering; 2. Gunakan filter partikulat dan karbon aktif sesuai standar kualitas udara ISO 8573-1; 3. Cek fungsi katup pelepas pengaman tangki.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangki udara berkapasitas 300 L menerima udara basah dari lingkungan tropis lembap. Mengapa auto-drain wajib diperiksa setiap minggu? <em>Kunci singkat:</em> Jika tersumbat, air menumpuk memperkecil volume tangki aktif dan terbawa masuk merusak alat pneumatik/medis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan kapasitas pengering desikan suhu $-40^\circ\text{C}$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan efisiensi dan kebisingan vane, scroll, dan piston</em>, subbab ini menjadi fondasi langsung untuk <em>Interval penggantian seal tip dan pelumasan ringan</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan keran drain manual yang sering terlupa dibuka berhari-hari.</p>

  </details>

  <details>
  <summary><h3>E. Interval penggantian seal tip dan pelumasan ringan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan daftar perawatan preventif bagi kompresor vane dan scroll berbeban harian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daftar perawatan preventif bagi kompresor vane dan scroll berbeban harian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Tip seal pada scroll dan bilah pada vane adalah suku cadang habis pakai yang perlu diganti terencana tiap $8.000$–$16.000$ jam.</li><li>Langkah analisis utama: pantau tren kenaikan suhu kepala scroll atau turunnya waktu pengisian tangki (pump-up test).</li><li>Titik kendali dan verifikasi: ganti belt penggerak bila sudah retak atau selip.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tip seal pada scroll dan bilah pada vane adalah suku cadang habis pakai yang perlu diganti terencana tiap $8.000$–$16.000$ jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau tren kenaikan suhu kepala scroll atau turunnya waktu pengisian tangki (pump-up test); 2. Bersihkan filter udara masuk secara berkala; 3. Ganti belt penggerak bila sudah retak atau selip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu pengisian tangki 500 L dari 6 ke 8 bar meningkat dari 45 detik (baru) menjadi 62 detik ($+38\%$). Apa arti diagnostiknya? <em>Kunci singkat:</em> Penurunan kapasitas volumetrik akibat keausan tip seal/vane atau kebocoran internal/filter masuk buntu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian pabrik ISO 1217.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Regulasi dan kontrol pengeringan udara skala kompak</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip kompresi dinamik, impeller, dan diffuser</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu unit berhenti karena overheat sebelum mengganti tip seal yang sudah melewati umur pakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kompresor sentrifugal multi-tingkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompresor sentrifugal multi-tingkat melalui rangkaian materi: Prinsip kompresi dinamik, impeller, dan diffuser, Peta kinerja sentrifugal: surge line dan choke/stonewall, Pengaturan kapasitas IGV (inlet guide vane) dan BOV, Intercooler, aftercooler, dan pemisahan kondensat antar-tingkat, Bantalan tilt-pad, seal labirin, dan sistem oli pelumas.</p>

  <details>
  <summary><h3>A. Prinsip kompresi dinamik, impeller, dan diffuser</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan kecepatan ujung impeller ($u_2$) dengan kenaikan entalpi dan tekanan tiap tingkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kecepatan ujung impeller ($u_2$) dengan kenaikan entalpi dan tekanan tiap tingkat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kenaikan head politropik Euler: $H_p \approx \psi u_2^2$ dengan $\psi$ koefisien head dan $u_2 = \pi D_2 n / 60$.</li><li>Langkah analisis utama: hitung kecepatan keliling ujung impeller $u_2$ (batas material titanium/baja umumnya $300$–$450$ m/s).</li><li>Titik kendali dan verifikasi: gunakan beberapa tingkat seri dengan intercooler untuk tekanan tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan head politropik Euler: $H_p \approx \psi u_2^2$ dengan $\psi$ koefisien head dan $u_2 = \pi D_2 n / 60$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kecepatan keliling ujung impeller $u_2$ (batas material titanium/baja umumnya $300$–$450$ m/s); 2. Evaluasi kenaikan tekanan per tingkat untuk gas berberat molekul rendah vs udara; 3. Gunakan beberapa tingkat seri dengan intercooler untuk tekanan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Impeller sentrifugal $D_2=0{,}30$ m berputar pada $n=24.000$ rpm. Hitung kecepatan ujung impeller $u_2$. <em>Kunci singkat:</em> $u_2 = \pi \times 0{,}30 \times 24.000 / 60 \approx 377$ m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan bilah aerodinamik 3D CFD.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Interval penggantian seal tip dan pelumasan ringan</em>, subbab ini menjadi fondasi langsung untuk <em>Peta kinerja sentrifugal: surge line dan choke/stonewall</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kompresor sentrifugal tekanan rendah untuk gas sangat ringan (hidrogen) tanpa menambah banyak tingkat impeller.</p>

  </details>

  <details>
  <summary><h3>B. Peta kinerja sentrifugal: surge line dan choke/stonewall</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca batas stabilitas operasi kiri (surge) dan batas kapasitas kanan (choke) kompresor dinamik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca batas stabilitas operasi kiri (surge) dan batas kapasitas kanan (choke) kompresor dinamik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Di kiri surge line terjadi aliran balik siklik dahsyat; di kanan choke/stonewall aliran mencapai kecepatan sonik di tenggorokan saluran sehingga debit berhenti naik.</li><li>Langkah analisis utama: jaga titik operasi selalu di sebelah kanan garis kontrol anti-surge (biasanya margin $10\%$ di atas surge flow).</li><li>Titik kendali dan verifikasi: cek efek suhu udara masuk dingin terhadap pergeseran surge.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di kiri surge line terjadi aliran balik siklik dahsyat; di kanan choke/stonewall aliran mencapai kecepatan sonik di tenggorokan saluran sehingga debit berhenti naik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jaga titik operasi selalu di sebelah kanan garis kontrol anti-surge (biasanya margin $10\%$ di atas surge flow); 2. Gunakan katup blow-off/recycle otomatis bila konsumsi udara turun tajam; 3. Cek efek suhu udara masuk dingin terhadap pergeseran surge.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor sentrifugal memiliki aliran surge $60\ \text{m}^3/\text{menit}$ pada tekanan desain. Dengan margin keamanan anti-surge $10\%$, pada debit minimum berapa katup blow-off wajib mulai membuka? <em>Kunci singkat:</em> Sekitar $66\ \text{m}^3/\text{menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup algoritma kontrol anti-surge PLC berkecepatan milidetik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip kompresi dinamik, impeller, dan diffuser</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaturan kapasitas IGV (inlet guide vane) dan BOV</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup rapat katup keluaran kompresor sentrifugal seperti pada pompa radial sehingga terjadi surge merusak bantalan.</p>

  </details>

  <details>
  <summary><h3>C. Pengaturan kapasitas IGV (inlet guide vane) dan BOV</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan penghematan energi pra-pusaran IGV dibanding pembuangan udara lewat BOV.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan penghematan energi pra-pusaran IGV dibanding pembuangan udara lewat BOV.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: IGV mengatur sudut udara masuk sehingga mampu menurunkan kapasitas hingga $\sim 70\%$ dengan penurunan daya hampir proporsional; BOV membuang udara yang sudah terkompresi.</li><li>Langkah analisis utama: manfaatkan rentang turndown IGV terlebih dahulu sebelum BOV membuka.</li><li>Titik kendali dan verifikasi: hindari menjalankan kompresor sentrifugal terus-menerus dalam kondisi BOV terbuka lebar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGV mengatur sudut udara masuk sehingga mampu menurunkan kapasitas hingga $\sim 70\%$ dengan penurunan daya hampir proporsional; BOV membuang udara yang sudah terkompresi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Manfaatkan rentang turndown IGV terlebih dahulu sebelum BOV membuka; 2. Integrasikan pengendali tekanan buang terhadap aktuator IGV; 3. Hindari menjalankan kompresor sentrifugal terus-menerus dalam kondisi BOV terbuka lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor sentrifugal 500 kW hanya dibutuhkan $60\%$ aliran ($300$ kW ideal) tetapi IGV minimumnya di $70\%$. Sisa $10\%$ dibuang lewat BOV. Mengapa biaya operasional melonjak? <em>Kunci singkat:</em> Udara $10\%$ yang sudah memakan energi kompresi (~50 kW) terbuang percuma ke atmosfer.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan peredam suara (silencer) cerobong BOV.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peta kinerja sentrifugal: surge line dan choke/stonewall</em>, subbab ini menjadi fondasi langsung untuk <em>Intercooler, aftercooler, dan pemisahan kondensat antar-tingkat</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kompresor sentrifugal terus-menerus membuang udara lewat BOV untuk mengikuti beban pabrik kecil.</p>

  </details>

  <details>
  <summary><h3>D. Intercooler, aftercooler, dan pemisahan kondensat antar-tingkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penghematan daya kompresi dan volume air kondensat yang harus dibuang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan daya kompresi dan volume air kondensat yang harus dibuang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pendinginan antar-tingkat mendekatkan proses kompresi ke kurva isotermal yang membutuhkan kerja jauh lebih kecil dibanding adiabatik murni.</li><li>Langkah analisis utama: pastikan selisih suhu udara keluar intercooler terhadap air masuk (approach temperature) tetap kecil ($\sim 5$–$10$ K).</li><li>Titik kendali dan verifikasi: bersihkan tabung cooler jika fouling menaikkan suhu masuk tingkat berikutnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan antar-tingkat mendekatkan proses kompresi ke kurva isotermal yang membutuhkan kerja jauh lebih kecil dibanding adiabatik murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan selisih suhu udara keluar intercooler terhadap air masuk (approach temperature) tetap kecil ($\sim 5$–$10$ K); 2. Pasang pemisah air dan auto-drain di setiap tingkat; 3. Bersihkan tabung cooler jika fouling menaikkan suhu masuk tingkat berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor sentrifugal 3 tingkat mendinginkan udara kembali ke $35^\circ\text{C}$ setelah setiap tingkat. Mengapa fouling kerak di intercooler tingkat 1 langsung menaikkan daya motor? <em>Kunci singkat:</em> Suhu masuk tingkat 2 naik sehingga volume spesifik gas membesar dan kerja kompresi melonjak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan sistem menara pendingin tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaturan kapasitas IGV (inlet guide vane) dan BOV</em>, subbab ini menjadi fondasi langsung untuk <em>Bantalan tilt-pad, seal labirin, dan sistem oli pelumas</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan air kondensat dari intercooler terbawa masuk ke impeller tingkat 2 hingga menimbulkan erosi kecepatan tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Bantalan tilt-pad, seal labirin, dan sistem oli pelumas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami komponen keandalan utama pada poros berkecepatan puluhan ribu rpm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami komponen keandalan utama pada poros berkecepatan puluhan ribu rpm.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Putaran tinggi ($15.000$–$50.000$ rpm) menuntut bantalan hidrodinamik (tilt-pad journal & thrust) dan seal gas kering atau labirin karbon.</li><li>Langkah analisis utama: pastikan sistem pompa oli bantu (auxiliary oil pump) aktif sebelum poros mulai berputar dan saat coast-down.</li><li>Titik kendali dan verifikasi: jaga kebersihan oli lewat filter dupleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Putaran tinggi ($15.000$–$50.000$ rpm) menuntut bantalan hidrodinamik (tilt-pad journal & thrust) dan seal gas kering atau labirin karbon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sistem pompa oli bantu (auxiliary oil pump) aktif sebelum poros mulai berputar dan saat coast-down; 2. Pantau suhu bantalan RTD dan vibrasi poros X-Y proximitor; 3. Jaga kebersihan oli lewat filter dupleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompresor sentrifugal $30.000$ rpm, apa bahaya terbesar jika pasokan oli terputus hanya beberapa detik saat rotor sedang melambat berhenti (coast-down)? <em>Kunci singkat:</em> Lapisan film hidrodinamik hilang sehingga poros menggesek logam bantalan dan merusak seluruh rotor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis rotordinamik Campbell diagram penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Intercooler, aftercooler, dan pemisahan kondensat antar-tingkat</em>, subbab ini menjadi fondasi langsung untuk <em>Kerja kompresi isotermal sebagai batas ideal minimum</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan pompa oli bantu bersamaan dengan tombol stop motor utama tanpa menunggu rotor berhenti total.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Efisiensi adiabatik, isotermal, dan politropik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Efisiensi adiabatik, isotermal, dan politropik melalui rangkaian materi: Kerja kompresi isotermal sebagai batas ideal minimum, Kerja kompresi isentropik (adiabatik reversibel), Efisiensi politropik pada kompresor multi-tingkat, Specific Power (kW per m³/menit) menurut ISO 1217, Potensi penghematan energi penurunan tekanan buang.</p>

  <details>
  <summary><h3>A. Kerja kompresi isotermal sebagai batas ideal minimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kerja teoritis terkecil yang mungkin dicapai untuk menaikkan tekanan gas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja teoritis terkecil yang mungkin dicapai untuk menaikkan tekanan gas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $W_{\text{iso}} = P_1 Q_1 \ln\left(\frac{P_2}{P_1}\right) = \dot{m} R T_1 \ln\left(\frac{P_2}{P_1}\right)$.</li><li>Langkah analisis utama: masukkan tekanan dan aliran dalam satuan SI ($\text{Pa}$ dan $\text{m}^3/\text{s}$).</li><li>Titik kendali dan verifikasi: gunakan $W_{\text{iso}}$ sebagai tolok ukur dasar untuk efisiensi isotermal $\eta_{\text{iso}} = W_{\text{iso}} / P_{\text{shaft}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$W_{\text{iso}} = P_1 Q_1 \ln\left(\frac{P_2}{P_1}\right) = \dot{m} R T_1 \ln\left(\frac{P_2}{P_1}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan tekanan dan aliran dalam satuan SI ($\text{Pa}$ dan $\text{m}^3/\text{s}$); 2. Evaluasi logaritma alami rasio tekanan absolut; 3. Gunakan $W_{\text{iso}}$ sebagai tolok ukur dasar untuk efisiensi isotermal $\eta_{\text{iso}} = W_{\text{iso}} / P_{\text{shaft}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara masuk $P_1=100$ kPa abs, $Q_1=0{,}10\ \text{m}^3/\text{s}$ dikompresi ke $P_2=800$ kPa abs ($r_p=8$). Hitung daya kompresi isotermal idealnya. <em>Kunci singkat:</em> $P_{\text{iso}} = 100 \times 0{,}10 \times \ln(8) \approx 20{,}79$ kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyimpangan faktor kompresibilitas gas nyata $Z$ pada tekanan ultra-tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Bantalan tilt-pad, seal labirin, dan sistem oli pelumas</em>, subbab ini menjadi fondasi langsung untuk <em>Kerja kompresi isentropik (adiabatik reversibel)</em>. <em>Sumber:</em> ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma basis 10 ($\log_{10}$) alih-alih logaritma alami ($\ln$) dalam rumus kerja isotermal.</p>

  </details>

  <details>
  <summary><h3>B. Kerja kompresi isentropik (adiabatik reversibel)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung daya ideal tanpa perpindahan panas dan membandingkannya terhadap isotermal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya ideal tanpa perpindahan panas dan membandingkannya terhadap isotermal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $P_s = \frac{\gamma}{\gamma - 1} P_1 Q_1 \left[ \left(\frac{P_2}{P_1}\right)^{(\gamma-1)/\gamma} - 1 \right]$.</li><li>Langkah analisis utama: substitusi $\gamma = 1{,}4$ untuk udara kering ($\frac{\gamma}{\gamma-1} = 3{,}5$).</li><li>Titik kendali dan verifikasi: bandingkan hasil terhadap $P_{\text{iso}}$ untuk melihat potensi hemat intercooling.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$P_s = \frac{\gamma}{\gamma - 1} P_1 Q_1 \left[ \left(\frac{P_2}{P_1}\right)^{(\gamma-1)/\gamma} - 1 \right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi $\gamma = 1{,}4$ untuk udara kering ($\frac{\gamma}{\gamma-1} = 3{,}5$); 2. Evaluasi faktor $(r_p^{0{,}2857} - 1)$; 3. Bandingkan hasil terhadap $P_{\text{iso}}$ untuk melihat potensi hemat intercooling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data yang sama ($P_1=100$ kPa, $Q_1=0{,}10\ \text{m}^3/\text{s}$, $r_p=8$), hitung daya isentropik satu tingkat. <em>Kunci singkat:</em> $P_s = 3{,}5 \times 10 \times (8^{0{,}2857} - 1) \approx 28{,}40$ kW ($36{,}6\%$ lebih boros dibanding isotermal!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi kalor jenis variabel gas pada suhu sangat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kerja kompresi isotermal sebagai batas ideal minimum</em>, subbab ini menjadi fondasi langsung untuk <em>Efisiensi politropik pada kompresor multi-tingkat</em>. <em>Sumber:</em> ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi adiabatik satu mesin terhadap efisiensi isotermal mesin lain secara tidak adil.</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi politropik pada kompresor multi-tingkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa insinyur ASME PTC 10 memilih efisiensi politropik untuk membandingkan tahapan kompresi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa insinyur ASME PTC 10 memilih efisiensi politropik untuk membandingkan tahapan kompresi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Eksponen politropik $n$ memenuhi $\frac{n-1}{n} = \frac{\gamma - 1}{\gamma \cdot \eta_p}$; efisiensi politropik bebas dari pengaruh rasio tekanan total.</li><li>Langkah analisis utama: ukur suhu masuk $T_1$, suhu keluar $T_2$, dan rasio tekanan $r_p$.</li><li>Titik kendali dan verifikasi: evaluasi $\eta_p = \frac{(\gamma-1)/\gamma}{(n-1)/n}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksponen politropik $n$ memenuhi $\frac{n-1}{n} = \frac{\gamma - 1}{\gamma \cdot \eta_p}$; efisiensi politropik bebas dari pengaruh rasio tekanan total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur suhu masuk $T_1$, suhu keluar $T_2$, dan rasio tekanan $r_p$; 2. Hitung rasio $\frac{n-1}{n} = \frac{\ln(T_2/T_1)}{\ln(P_2/P_1)}$; 3. Evaluasi $\eta_p = \frac{(\gamma-1)/\gamma}{(n-1)/n}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara ($\gamma=1{,}4$) masuk $300$ K ($1$ bar) dan keluar $480$ K ($5$ bar abs). Hitung $\frac{n-1}{n}$ dan efisiensi politropik $\eta_p$. <em>Kunci singkat:</em> $\ln(1{,}6)/\ln(5)\approx 0{,}292$; $\eta_p = 0{,}2857/0{,}292 \approx 97{,}8\%$ (mengindikasikan pendinginan inter/oli aktif atau data uji perlu dicek).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian gas ekuivalen ASME PTC 10 Tipe 2 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kerja kompresi isentropik (adiabatik reversibel)</em>, subbab ini menjadi fondasi langsung untuk <em>Specific Power (kW per m³/menit) menurut ISO 1217</em>. <em>Sumber:</em> ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan efisiensi adiabatik tetap sama ketika rasio tekanan tingkat diperbesar.</p>

  </details>

  <details>
  <summary><h3>D. Specific Power (kW per m³/menit) menurut ISO 1217</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan konsumsi energi paket kompresor lengkap (wire-to-air) secara objektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan konsumsi energi paket kompresor lengkap (wire-to-air) secara objektif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Daya spesifik paket $= \frac{P_{\text{listrik total motor+kipas}}}{Q_{\text{FAD}}}$ ($\text{kW}/(\text{m}^3/\text{menit})$ atau $\text{W}/(\text{L/s})$).</li><li>Langkah analisis utama: gunakan daya paket TOTAL (termasuk motor utama, kipas pendingin, dan rugi panel/VFD).</li><li>Titik kendali dan verifikasi: bandingkan angka ISO 1217 Annex C/E.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya spesifik paket $= \frac{P_{\text{listrik total motor+kipas}}}{Q_{\text{FAD}}}$ ($\text{kW}/(\text{m}^3/\text{menit})$ atau $\text{W}/(\text{L/s})$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan daya paket TOTAL (termasuk motor utama, kipas pendingin, dan rugi panel/VFD); 2. Pastikan kedua kompresor diuji pada tekanan buang penuh yang sama (mis. 7,0 bar); 3. Bandingkan angka ISO 1217 Annex C/E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket kompresor 37 kW (total daya 41 kW) menghasilkan FAD $6{,}2\ \text{m}^3/\text{menit}$ pada 7,5 bar. Hitung daya spesifik paketnya. <em>Kunci singkat:</em> $41 / 6{,}2 \approx 6{,}61\ \text{kW}/(\text{m}^3/\text{menit})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi nosel orifice laboratorium pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Efisiensi politropik pada kompresor multi-tingkat</em>, subbab ini menjadi fondasi langsung untuk <em>Potensi penghematan energi penurunan tekanan buang</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan hanya daya poros motor katalog tanpa menghitung konsumsi daya kipas pendingin dan rugi drive.</p>

  </details>

  <details>
  <summary><h3>E. Potensi penghematan energi penurunan tekanan buang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan aturan praktis: tiap penurunan 1 bar tekanan buang menghemat listrik sekitar 6–7%.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan praktis: tiap penurunan 1 bar tekanan buang menghemat listrik sekitar 6–7%.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Menaikkan setpoint tekanan kompresor sekadar untuk mengatasi pipa sempit atau kebocoran memaksa seluruh volume udara dikompresi lebih tinggi.</li><li>Langkah analisis utama: cek berapa tekanan minimum aktual di titik pemakaian terjauh.</li><li>Titik kendali dan verifikasi: evaluasi penghematan kWh tahunan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan setpoint tekanan kompresor sekadar untuk mengatasi pipa sempit atau kebocoran memaksa seluruh volume udara dikompresi lebih tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek berapa tekanan minimum aktual di titik pemakaian terjauh; 2. Turunkan setpoint tekanan kompresor secara bertahap per $0{,}2$ bar sambil memantau alat produksi; 3. Evaluasi penghematan kWh tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor 100 kW bekerja 7.000 jam/tahun (tarif Rp1.500/kWh) diturunkan setpointnya dari 8,0 bar menjadi 7,0 bar (hemat $\sim 6{,}5\%$). Hitung penghematan rupiah per tahun. <em>Kunci singkat:</em> $6{,}5 \times 7.000 \times 1.500 =$ Rp68.250.000/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan jaringan pipa header pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Specific Power (kW per m³/menit) menurut ISO 1217</em>, subbab ini menjadi fondasi langsung untuk <em>Kontrol start/stop otomatis dan ukuran tangki penerima</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel kompresor di 8,5 bar padahal seluruh mesin produksi hanya butuh 6,0 bar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem kontrol load/unload, start/stop, dan VSD</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem kontrol load/unload, start/stop, dan VSD melalui rangkaian materi: Kontrol start/stop otomatis dan ukuran tangki penerima, Kontrol load/unload dan rugi daya tanpa beban (idle), Strategi kontrol trim VSD bersama kompresor base-load, Ukuran tangki udara (air receiver) sebagai penyangga tekanan, Pencegahan kebocoran udara tekan sebagai penghematan termurah.</p>

  <details>
  <summary><h3>A. Kontrol start/stop otomatis dan ukuran tangki penerima</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung volume tangki agar kompresor piston kecil tidak sering start-stop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume tangki agar kompresor piston kecil tidak sering start-stop.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Batas start motor besar umumnya 6–10 kali/jam; volume tangki $V = \frac{Q_c \cdot t_{\text{siklus}} \cdot P_{\text{atm}}}{\Delta P}$ (pendekatan kasar).</li><li>Langkah analisis utama: tentukan beda tekanan cut-in/cut-out ($\Delta P$, mis. 1,0–1,5 bar).</li><li>Titik kendali dan verifikasi: pastikan motor sempat mendingin antar-start.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas start motor besar umumnya 6–10 kali/jam; volume tangki $V = \frac{Q_c \cdot t_{\text{siklus}} \cdot P_{\text{atm}}}{\Delta P}$ (pendekatan kasar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan beda tekanan cut-in/cut-out ($\Delta P$, mis. 1,0–1,5 bar); 2. Pilih volume tangki agar durasi pengisian dan pengosongan cukup panjang; 3. Pastikan motor sempat mendingin antar-start.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor $Q=2\ \text{m}^3/\text{menit}$ (FAD) mengisi tangki $V=1{,}0\ \text{m}^3$ dari $6{,}5$ ke $8{,}0$ bar ($\Delta P=1{,}5$ bar) saat pemakaian pabrik nol. Hitung waktu pengisiannya. <em>Kunci singkat:</em> $t = (1{,}0 \times 1{,}5)/(2{,}0 \times 1) = 0{,}75$ menit ($45$ detik).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan bejana tekan tangki udara ASME VIII.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Potensi penghematan energi penurunan tekanan buang</em>, subbab ini menjadi fondasi langsung untuk <em>Kontrol load/unload dan rugi daya tanpa beban (idle)</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pita tekanan $\Delta P$ terlalu sempit (0,2 bar) sehingga motor terbakar karena cycling terlalu cepat.</p>

  </details>

  <details>
  <summary><h3>B. Kontrol load/unload dan rugi daya tanpa beban (idle)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur pemborosan listrik saat kompresor screw tetap berputar namun tidak memproduksi udara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur pemborosan listrik saat kompresor screw tetap berputar namun tidak memproduksi udara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Saat unloaded, kompresor screw masih menarik sekitar $25$–$35\%$ daya nominal motor untuk memutar rotor dan mengatasi gesekan oli.</li><li>Langkah analisis utama: rekam persentase waktu load vs unload selama satu shift penuh.</li><li>Titik kendali dan verifikasi: evaluasi pemotongan waktu tunggu auto-stop atau retrofit VSD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat unloaded, kompresor screw masih menarik sekitar $25$–$35\%$ daya nominal motor untuk memutar rotor dan mengatasi gesekan oli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam persentase waktu load vs unload selama satu shift penuh; 2. Hitung energi idle $E_{\text{idle}} = 0{,}30\,P_n \cdot t_{\text{unload}}$; 3. Evaluasi pemotongan waktu tunggu auto-stop atau retrofit VSD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor screw 55 kW menghabiskan 2.500 jam/tahun dalam kondisi unload (daya idle $30\%$). Hitung biaya listrik terbuang (tarif Rp1.500/kWh). <em>Kunci singkat:</em> $0{,}30 \times 55 \times 2.500 \times 1.500 =$ Rp61.875.000/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi katup inlet internal pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kontrol start/stop otomatis dan ukuran tangki penerima</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi kontrol trim VSD bersama kompresor base-load</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketika lampu indikator 'Unload' menyala, kompresor tidak memakan energi listrik.</p>

  </details>

  <details>
  <summary><h3>C. Strategi kontrol trim VSD bersama kompresor base-load</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan kompresor fixed-speed efisien untuk beban dasar dan satu unit VSD sebagai penyesuai puncak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan kompresor fixed-speed efisien untuk beban dasar dan satu unit VSD sebagai penyesuai puncak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kompresor fixed-speed bekerja paling efisien di 100% beban; unit VSD menyerap seluruh fluktuasi puncak sehingga tidak ada unit yang berputar idle.</li><li>Langkah analisis utama: setel unit fixed-speed sebagai base-load (pita tekanan sedikit lebih rendah atau dikontrol sequencer).</li><li>Titik kendali dan verifikasi: jaga VSD bekerja di rentang $40$–$85\%$ putaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor fixed-speed bekerja paling efisien di 100% beban; unit VSD menyerap seluruh fluktuasi puncak sehingga tidak ada unit yang berputar idle.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setel unit fixed-speed sebagai base-load (pita tekanan sedikit lebih rendah atau dikontrol sequencer); 2. Pilih kapasitas unit VSD sedikit lebih besar dari kapasitas satu unit base-load (menghindari celah kapasitas); 3. Jaga VSD bekerja di rentang $40$–$85\%$ putaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik membutuhkan udara $12$–$22\ \text{m}^3/\text{menit}$. Konfigurasi mana yang lebih hemat: dua unit 55 kW fixed-speed, atau satu base-load $12\ \text{m}^3/\text{menit}$ + satu VSD $12\ \text{m}^3/\text{menit}$? <em>Kunci singkat:</em> Base-load + VSD (fixed-speed penuh 100%, VSD menyerap fluktuasi $0$–$10\ \text{m}^3/\text{menit}$ tanpa idle).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur perangkat lunak master sequencer Modbus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kontrol load/unload dan rugi daya tanpa beban (idle)</em>, subbab ini menjadi fondasi langsung untuk <em>Ukuran tangki udara (air receiver) sebagai penyangga tekanan</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kapasitas VSD terlalu kecil dibanding selisih beban sehingga unit fixed-speed tetap sering load/unload.</p>

  </details>

  <details>
  <summary><h3>D. Ukuran tangki udara (air receiver) sebagai penyangga tekanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung volume tangki penyimpan untuk meredam lonjakan permintaan singkat dan menstabilkan PID.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume tangki penyimpan untuk meredam lonjakan permintaan singkat dan menstabilkan PID.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Aturan praktis industri: $3$–$5$ liter volume tangki per $1$ L/s kapasitas FAD (atau $150$–$300$ L per m³/menit) untuk load/unload.</li><li>Langkah analisis utama: hitung volume tangki basah (sebelum pengering) untuk memisahkan kondensat dan meredam pulsasi.</li><li>Titik kendali dan verifikasi: evaluasi penurunan $\Delta P$ dengan menambah tangki.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis industri: $3$–$5$ liter volume tangki per $1$ L/s kapasitas FAD (atau $150$–$300$ L per m³/menit) untuk load/unload.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume tangki basah (sebelum pengering) untuk memisahkan kondensat dan meredam pulsasi; 2. Hitung tangki kering (sesudah pengering) bila ada beban puncak singkat besar; 3. Evaluasi penurunan $\Delta P$ dengan menambah tangki.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik dengan kompresor FAD $10\ \text{m}^3/\text{menit}$ mengalami lonjakan permintaan singkat $4\ \text{m}^3/\text{menit}$ ekstra selama 30 detik. Berapa volume tangki minimum agar tekanan hanya turun $0{,}5$ bar? <em>Kunci singkat:</em> $V = (\Delta Q \cdot t \cdot P_{\text{atm}})/\Delta P = (4\times 0{,}5 \times 1)/0{,}5 = 4{,}0\ \text{m}^3$ ($4.000$ L).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tebal dinding tangki baja.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi kontrol trim VSD bersama kompresor base-load</em>, subbab ini menjadi fondasi langsung untuk <em>Pencegahan kebocoran udara tekan sebagai penghematan termurah</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang tangki terlalu kecil untuk memangkas biaya ruangan lalu terpaksa menaikkan tekanan sistem 1 bar.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan kebocoran udara tekan sebagai penghematan termurah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung laju kebocoran melalui lubang kecil dan biaya listrik tahunannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju kebocoran melalui lubang kecil dan biaya listrik tahunannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Satu lubang bocor berdiameter 3 mm pada tekanan 7 bar membuang udara sekitar $0{,}36\ \text{m}^3/\text{menit}$ ($\sim 2{,}5$ kW daya listrik kontinu).</li><li>Langkah analisis utama: lakukan uji leak-down di akhir pekan saat produksi mati (catat waktu load vs siklus).</li><li>Titik kendali dan verifikasi: perbaiki sambungan quick-coupler, selang retak, dan drain valve macet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu lubang bocor berdiameter 3 mm pada tekanan 7 bar membuang udara sekitar $0{,}36\ \text{m}^3/\text{menit}$ ($\sim 2{,}5$ kW daya listrik kontinu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji leak-down di akhir pekan saat produksi mati (catat waktu load vs siklus); 2. Deteksi titik bocor memakai kamera ultrasonik atau air sabun; 3. Perbaiki sambungan quick-coupler, selang retak, dan drain valve macet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji akhir pekan menunjukkan kompresor 75 kW masih menyala load 20% waktu saat semua mesin mati (daya beban rata-rata 15 kW). Hitung biaya kebocoran per tahun (8.000 jam, Rp1.500/kWh). <em>Kunci singkat:</em> $15 \times 8.000 \times 1.500 =$ Rp180.000.000/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ulang sistem fitting udara anti-bocor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ukuran tangki udara (air receiver) sebagai penyangga tekanan</em>, subbab ini menjadi fondasi langsung untuk <em>Pendingin udara (air-cooled) vs air (water-cooled)</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli kompresor baru berkapasitas lebih besar padahal 20–30% produksi udara terbuang lewat kebocoran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendinginan, kualitas udara ISO 8573-1, dan pemipaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pendinginan, kualitas udara ISO 8573-1, dan pemipaan melalui rangkaian materi: Pendingin udara (air-cooled) vs air (water-cooled), Pemulihan panas buangan (heat recovery) kompresor, Kelas kualitas udara tekan ISO 8573-1, Ukuran pipa distribusi utama dan batas kecepatan aliran, Pemisahan pemakaian udara tak tepat (inappropriate use).</p>

  <details>
  <summary><h3>A. Pendingin udara (air-cooled) vs air (water-cooled)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih sistem pendinginan kompresor berdasarkan suhu ambien dan ketersediaan air pendingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sistem pendinginan kompresor berdasarkan suhu ambien dan ketersediaan air pendingin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Air-cooled sederhana dan bebas risiko kerak air tetapi butuh ventilasi ruang besar; water-cooled kompak dan tahan suhu ambien panas namun butuh menara pendingin.</li><li>Langkah analisis utama: hitung aliran udara ventilasi ruang kompresor untuk membuang ~80–90% daya motor sebagai panas.</li><li>Titik kendali dan verifikasi: cek kualitas air pendingin pada tipe water-cooled.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Air-cooled sederhana dan bebas risiko kerak air tetapi butuh ventilasi ruang besar; water-cooled kompak dan tahan suhu ambien panas namun butuh menara pendingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung aliran udara ventilasi ruang kompresor untuk membuang ~80–90% daya motor sebagai panas; 2. Pasang saluran buang (exhaust duct) langsung ke luar ruangan; 3. Cek kualitas air pendingin pada tipe water-cooled.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor 55 kW air-cooled melepas panas sekitar $50$ kW ke udara ruang. Jika kenaikan suhu udara ruang dibatasi $\Delta T=10$ K ($\rho=1{,}2$, $c_p=1{,}005$ kJ/(kg·K)), hitung debit udara ventilasi minimum. <em>Kunci singkat:</em> $\dot{m}=50/10{,}05\approx 4{,}98$ kg/s $\Rightarrow Q \approx 4{,}15\ \text{m}^3/\text{s}$ ($14.940\ \text{m}^3/\text{jam}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan termodinamika menara pendingin penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pencegahan kebocoran udara tekan sebagai penghematan termurah</em>, subbab ini menjadi fondasi langsung untuk <em>Pemulihan panas buangan (heat recovery) kompresor</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kompresor air-cooled di ruang sempit tertutup tanpa saluran exhaust keluar hingga trip overheat setiap siang.</p>

  </details>

  <details>
  <summary><h3>B. Pemulihan panas buangan (heat recovery) kompresor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan hingga 70–85% energi listrik kompresor yang berubah menjadi panas untuk proses lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan hingga 70–85% energi listrik kompresor yang berubah menjadi panas untuk proses lain.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada kompresor oil-injected, panas oli dapat dipulihkan lewat heat exchanger oli-ke-air untuk memanaskan air umpan boiler atau pencucian ($50$–$70^\circ\text{C}$).</li><li>Langkah analisis utama: identifikasi kebutuhan air hangat kontinu di dekat ruang kompresor.</li><li>Titik kendali dan verifikasi: bandingkan penghematan gas/solar boiler terhadap investasi penukar panas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kompresor oil-injected, panas oli dapat dipulihkan lewat heat exchanger oli-ke-air untuk memanaskan air umpan boiler atau pencucian ($50$–$70^\circ\text{C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kebutuhan air hangat kontinu di dekat ruang kompresor; 2. Hitung potensi kW termal terpulihkan ($\sim 0{,}75\,P_{\text{motor}}$); 3. Bandingkan penghematan gas/solar boiler terhadap investasi penukar panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor 75 kW beroperasi 6.000 jam/tahun dengan potensi heat recovery $70\%$ ($52{,}5$ kW termal). Hitung total energi panas terpulihkan per tahun. <em>Kunci singkat:</em> $315.000$ kWh termal/tahun ($\approx 1.134$ GJ/thn).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem jaringan pemanas sentral gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pendingin udara (air-cooled) vs air (water-cooled)</em>, subbab ini menjadi fondasi langsung untuk <em>Kelas kualitas udara tekan ISO 8573-1</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh panas kompresor ke atmosfer luar sembari membeli bahan bakar gas untuk memanaskan air proses.</p>

  </details>

  <details>
  <summary><h3>C. Kelas kualitas udara tekan ISO 8573-1</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menafsirkan tiga angka kelas [Partikulat : Air/PDP : Oli] sesuai tuntutan mesin hilir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tiga angka kelas [Partikulat : Air/PDP : Oli] sesuai tuntutan mesin hilir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Contoh: Kelas 1.4.1 berarti partikel halus tinggi, titik embun $+3^\circ\text{C}$ (refrigerated dryer), dan kandungan oli $\le 0{,}01\ \text{mg/m}^3$.</li><li>Langkah analisis utama: tetapkan kelas kualitas minimum tiap area (udara alat biasa vs instrumentasi vs farmasi/makanan).</li><li>Titik kendali dan verifikasi: ganti elemen filter tiap $\Delta P$ naik $0{,}5$ bar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: Kelas 1.4.1 berarti partikel halus tinggi, titik embun $+3^\circ\text{C}$ (refrigerated dryer), dan kandungan oli $\le 0{,}01\ \text{mg/m}^3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan kelas kualitas minimum tiap area (udara alat biasa vs instrumentasi vs farmasi/makanan); 2. Pasang filter berjenjang sesuai kebutuhan saja (hindari over-filtration yang menambah rugi tekan); 3. Ganti elemen filter tiap $\Delta P$ naik $0{,}5$ bar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memasang filter sangat halus 0,01 mikron di seluruh jalur udara untuk mesin tembak paku biasa yang hanya butuh 40 mikron. Apa kerugian operasional utamanya? <em>Kunci singkat:</em> Jatuh tekan tambahan terus-menerus memaksa kompresor bekerja lebih tinggi dan biaya ganti filter membengkak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian partikel laser laboratorium ISO 8573-4.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemulihan panas buangan (heat recovery) kompresor</em>, subbab ini menjadi fondasi langsung untuk <em>Ukuran pipa distribusi utama dan batas kecepatan aliran</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan filter halus langsung setelah kompresor tanpa pra-filter kasar sehingga cepat buntu.</p>

  </details>

  <details>
  <summary><h3>D. Ukuran pipa distribusi utama dan batas kecepatan aliran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan diameter header udara tekan agar jatuh tekan total $<0{,}3$–$0{,}5$ bar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan diameter header udara tekan agar jatuh tekan total $<0{,}3$–$0{,}5$ bar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kecepatan udara tekan yang disarankan di pipa utama adalah $6$–$10$ m/s (maks $15$ m/s di pipa cabang pendek).</li><li>Langkah analisis utama: ubah laju alir FAD menjadi laju alir aktual pada tekanan kerja absolut.</li><li>Titik kendali dan verifikasi: bentuk header utama sebagai loop tertutup dengan kemiringan drain $1\%$ ke bawah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan udara tekan yang disarankan di pipa utama adalah $6$–$10$ m/s (maks $15$ m/s di pipa cabang pendek).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah laju alir FAD menjadi laju alir aktual pada tekanan kerja absolut; 2. Pilih diameter pipa yang menjaga $v \le 8$ m/s; 3. Bentuk header utama sebagai loop tertutup dengan kemiringan drain $1\%$ ke bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara FAD $15\ \text{m}^3/\text{menit}$ pada $8$ bar abs ($\approx 1{,}875\ \text{m}^3/\text{menit} = 0{,}03125\ \text{m}^3/\text{s}$ aktual). Jika kecepatan target $v \le 8$ m/s, hitung diameter dalam pipa minimum. <em>Kunci singkat:</em> $A \ge 0{,}0039\ \text{m}^2 \Rightarrow D \ge 70{,}5$ mm (pilih pipa DN80).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis rugi pipa kompleks yang dibahas pada Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kelas kualitas udara tekan ISO 8573-1</em>, subbab ini menjadi fondasi langsung untuk <em>Pemisahan pemakaian udara tak tepat (inappropriate use)</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pipa utama DN40 kecil untuk aliran besar sehingga jatuh tekan 1,5 bar di ujung pabrik.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan pemakaian udara tak tepat (inappropriate use)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi penggunaan udara tekan mahal untuk pendinginan ruang atau pembersihan terbuka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penggunaan udara tekan mahal untuk pendinginan ruang atau pembersihan terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Udara tekan memiliki efisiensi konversi listrik-ke-kerja hanya sekitar $10$–$15\%$, menjadikannya utilitas paling mahal di pabrik.</li><li>Langkah analisis utama: audit penggunaan blower pendingin panel, nosel tiup terbuka, dan agitasi cairan berbasis udara tekan.</li><li>Titik kendali dan verifikasi: pasang sakelar penutup otomatis saat mesin idle.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Udara tekan memiliki efisiensi konversi listrik-ke-kerja hanya sekitar $10$–$15\%$, menjadikannya utilitas paling mahal di pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit penggunaan blower pendingin panel, nosel tiup terbuka, dan agitasi cairan berbasis udara tekan; 2. Ganti dengan blower listrik langsung atau air knife berefisiensi tinggi; 3. Pasang sakelar penutup otomatis saat mesin idle.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator memakai selang terbuka untuk meniup debu ruang ($1{,}5\ \text{m}^3/\text{menit} \approx 10$ kW) dibanding blower listrik $0{,}75$ kW. Berapa kali lipat pemborosan daya listriknya? <em>Kunci singkat:</em> Lebih dari $13\times$ lipat lebih boros!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain nosel pneumatik khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ukuran pipa distribusi utama dan batas kecepatan aliran</em>, subbab ini menjadi fondasi langsung untuk <em>Komponen lengkap paket kompresor udara siap pasang</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap udara tekan 'gratis' karena udara luar tidak berbayar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Paket kompresor industri dan keselamatan bejana</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Paket kompresor industri dan keselamatan bejana melalui rangkaian materi: Komponen lengkap paket kompresor udara siap pasang, Pengujian keselamatan katup pelepas tekanan (PSV) dan tangki, Risiko kebakaran oli dan ledakan kabut oli (oil mist), Kebisingan akustik, getaran, dan ruang kompresor, Penandaan, jalur evakuasi, dan Lockout-Tagout (LOTO).</p>

  <details>
  <summary><h3>A. Komponen lengkap paket kompresor udara siap pasang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan elemen mulai dari filter hisap, blok kompresor, separator, cooler, hingga dryer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan elemen mulai dari filter hisap, blok kompresor, separator, cooler, hingga dryer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Paket industri standar mencakup: filter masuk, katup hisap, airend/silinder, motor, separator oli, cooler, MPV, tangki penerima, dryer, dan filter lini.</li><li>Langkah analisis utama: periksa kemudahan akses pintu panel untuk penggantian filter dan oli.</li><li>Titik kendali dan verifikasi: integrasikan sinyal alarm utama ke ruang kontrol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket industri standar mencakup: filter masuk, katup hisap, airend/silinder, motor, separator oli, cooler, MPV, tangki penerima, dryer, dan filter lini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kemudahan akses pintu panel untuk penggantian filter dan oli; 2. Pastikan indikator $\Delta P$ filter dan tekanan separator terbaca jelas; 3. Integrasikan sinyal alarm utama ke ruang kontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu meteran jatuh tekan filter masuk (air intake filter) menunjukkan $-0{,}05$ bar ($-5$ kPa), apa dampaknya terhadap konsumsi daya kompresor? <em>Kunci singkat:</em> Rasio tekanan absolut naik sekitar $5\%$, menambah daya kompresi beberapa persen dan menurunkan FAD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem kelistrikan panel bintang-segitiga lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemisahan pemakaian udara tak tepat (inappropriate use)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengujian keselamatan katup pelepas tekanan (PSV) dan tangki</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli kompresor kapasitas besar tanpa memperhitungkan ukuran dryer dan filter lini yang sepadan.</p>

  </details>

  <details>
  <summary><h3>B. Pengujian keselamatan katup pelepas tekanan (PSV) dan tangki</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan bejana penerima dan separator terlindungi dari tekanan berlebih sesuai regulasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bejana penerima dan separator terlindungi dari tekanan berlebih sesuai regulasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: PSV wajib memiliki kapasitas buang $\ge 100\%$ output maksimum kompresor dan disetel di atau sedikit di bawah MAWP tangki.</li><li>Langkah analisis utama: periksa segel kalibrasi dan tanggal uji PSV setiap tahun.</li><li>Titik kendali dan verifikasi: lakukan uji ketebalan dinding tangki (UT) berkala untuk memantau korosi dalam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PSV wajib memiliki kapasitas buang $\ge 100\%$ output maksimum kompresor dan disetel di atau sedikit di bawah MAWP tangki.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa segel kalibrasi dan tanggal uji PSV setiap tahun; 2. Jangan pernah memasang keran penutup di antara tangki dan PSV; 3. Lakukan uji ketebalan dinding tangki (UT) berkala untuk memantau korosi dalam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor disetel cut-out di 8,0 bar dengan tangki ber-MAWP 10,0 bar. Tentukan setelan aman PSV tangki udara tersebut. <em>Kunci singkat:</em> Disetel di $9{,}5$–$10{,}0$ bar (tidak boleh melebihi MAWP 10,0 bar).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur uji hidrostatik resmi K3/Disnaker.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Komponen lengkap paket kompresor udara siap pasang</em>, subbab ini menjadi fondasi langsung untuk <em>Risiko kebakaran oli dan ledakan kabut oli (oil mist)</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecat atau menyumbat lubang buang PSV karena dianggap mengeluarkan suara bising saat uji.</p>

  </details>

  <details>
  <summary><h3>C. Risiko kebakaran oli dan ledakan kabut oli (oil mist)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan batas suhu keluar dan pencegahan penyalaan pada jalur buang kompresor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan batas suhu keluar dan pencegahan penyalaan pada jalur buang kompresor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Endapan karbon (coking) pada pipa panas beroksigen bertekanan tinggi dapat memicu penyalaan spontan (auto-ignition) bila suhu melampaui batas aman.</li><li>Langkah analisis utama: pastikan sakelar trip suhu tinggi (umumnya $105$–$110^\circ\text{C}$ untuk oil-injected, $<160$–$180^\circ\text{C}$ untuk piston kering) aktif diuji berkala.</li><li>Titik kendali dan verifikasi: gunakan oli sintetik khusus kompresor bertitik nyala tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Endapan karbon (coking) pada pipa panas beroksigen bertekanan tinggi dapat memicu penyalaan spontan (auto-ignition) bila suhu melampaui batas aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sakelar trip suhu tinggi (umumnya $105$–$110^\circ\text{C}$ untuk oil-injected, $<160$–$180^\circ\text{C}$ untuk piston kering) aktif diuji berkala; 2. Bersihkan kerak pipa buang secara terjadwal; 3. Gunakan oli sintetik khusus kompresor bertitik nyala tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa mengabaikan alarm suhu tinggi $108^\circ\text{C}$ pada kompresor oil-injected dapat berujung pada kebakaran tangki separator? <em>Kunci singkat:</em> Oli mulai teroksidasi cepat dan membentuk uap/kabut panas yang bisa terbakar spontan di lingkungan udara bertekanan tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pemadam kebakaran ruangan CO2/FM200.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengujian keselamatan katup pelepas tekanan (PSV) dan tangki</em>, subbab ini menjadi fondasi langsung untuk <em>Kebisingan akustik, getaran, dan ruang kompresor</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang jumper bypass pada sensor suhu tinggi airend karena kompresor sering trip saat cuaca panas.</p>

  </details>

  <details>
  <summary><h3>D. Kebisingan akustik, getaran, dan ruang kompresor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memenuhi batas aman kebisingan kerja (<85 dBA) dan isolasi getaran lantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memenuhi batas aman kebisingan kerja (<85 dBA) dan isolasi getaran lantai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kompresor tanpa enclosure dapat mencapai 85–95 dBA; kanopi kedap suara modern menurunkannya hingga 65–72 dBA pada jarak 1 meter.</li><li>Langkah analisis utama: gunakan bantalan anti-getar (rubber mount) di bawah rangka kompresor.</li><li>Titik kendali dan verifikasi: sediakan ruang bebas minimal 1 m di sekeliling unit untuk servis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor tanpa enclosure dapat mencapai 85–95 dBA; kanopi kedap suara modern menurunkannya hingga 65–72 dBA pada jarak 1 meter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan bantalan anti-getar (rubber mount) di bawah rangka kompresor; 2. Sambungkan pipa keluar memakai selang fleksibel (bellows/braided hose) agar getaran tidak merambat ke header; 3. Sediakan ruang bebas minimal 1 m di sekeliling unit untuk servis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua kompresor identik berbunyi masing-masing $75$ dBA dinyalakan berdampingan, hitung total tingkat kebisingan gabungannya. <em>Kunci singkat:</em> Penjumlahan logaritmik dua sumber identik menambah $+3$ dB $\Rightarrow 78$ dBA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan dinding akustik studio penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Risiko kebakaran oli dan ledakan kabut oli (oil mist)</em>, subbab ini menjadi fondasi langsung untuk <em>Penandaan, jalur evakuasi, dan Lockout-Tagout (LOTO)</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan kompresor langsung ke dinding kantor produksi tanpa dudukan karet dan sambungan fleksibel.</p>

  </details>

  <details>
  <summary><h3>E. Penandaan, jalur evakuasi, dan Lockout-Tagout (LOTO)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun prosedur isolasi energi listrik dan udara tekan sebelum teknisi membuka casing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun prosedur isolasi energi listrik dan udara tekan sebelum teknisi membuka casing.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Bahaya ganda pada kompresor adalah energi listrik tegangan tinggi dan energi udara bertekanan yang tersimpan di dalam tangki separator.</li><li>Langkah analisis utama: putus daya utama dan pasang gembok LOTO di panel.</li><li>Titik kendali dan verifikasi: tunggu suhu oli/casing mendingin sebelum membuka tutup filter.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya ganda pada kompresor adalah energi listrik tegangan tinggi dan energi udara bertekanan yang tersimpan di dalam tangki separator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Putus daya utama dan pasang gembok LOTO di panel; 2. Buka katup pembuang tekanan (blowdown) dan verifikasi manometer menunjukkan tepat $0$ bar; 3. Tunggu suhu oli/casing mendingin sebelum membuka tutup filter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi sudah mematikan MCB listrik namun belum mengecek tekanan tangki separator saat hendak mengganti elemen oil separator. Bahaya apa yang mengancam? <em>Kunci singkat:</em> Udara bertekanan $7$ bar dan oli panas $80^\circ\text{C}$ langsung menyembur meledakkan tutup tangki.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pelatihan keselamatan listrik umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kebisingan akustik, getaran, dan ruang kompresor</em>, subbab ini menjadi fondasi langsung untuk <em>Kompresor booster dan kompresor gas bertekanan tinggi</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka tutup pengisi oli kompresor sebelum memastikan tekanan internal benar-benar nol bar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Karakteristik tekanan tinggi dan gas proses</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Karakteristik tekanan tinggi dan gas proses melalui rangkaian materi: Kompresor booster dan kompresor gas bertekanan tinggi, Pengaruh berat molekul ($M$) dan rasio panas spesifik ($\gamma$), Pengelolaan gas lembap, korosif, dan kondensasi antar-tingkat, Pertimbangan seal gas kering (dry gas seal) pada sentrifugal, Penentuan daya penggerak motor dan margin API.</p>

  <details>
  <summary><h3>A. Kompresor booster dan kompresor gas bertekanan tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami pembagian rasio tekanan untuk aplikasi PET blowing, CNG, atau nitrogen tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pembagian rasio tekanan untuk aplikasi PET blowing, CNG, atau nitrogen tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Untuk tekanan $30$–$250$ bar, kompresi dibagi menjadi $3$–$5$ tingkat ber-intercooler dengan rasio tiap tingkat sekitar $2{,}5$–$3{,}5$.</li><li>Langkah analisis utama: hitung rasio total $r_{\text{tot}} = P_{\text{out}} / P_{\text{in}}$ (absolut).</li><li>Titik kendali dan verifikasi: evaluasi suhu akhir dan kekuatan dinding silinder.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tekanan $30$–$250$ bar, kompresi dibagi menjadi $3$–$5$ tingkat ber-intercooler dengan rasio tiap tingkat sekitar $2{,}5$–$3{,}5$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio total $r_{\text{tot}} = P_{\text{out}} / P_{\text{in}}$ (absolut); 2. Pilih jumlah tingkat $m$ agar rasio per tingkat $r_s = r_{\text{tot}}^{1/m} \le 3{,}5$; 3. Evaluasi suhu akhir dan kekuatan dinding silinder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara bertekanan $1$ bar abs dinaikkan ke $40$ bar abs untuk blowing botol PET memakai 3 tingkat. Hitung rasio per tingkat ideal. <em>Kunci singkat:</em> $r_s = 40^{1/3} \approx 3{,}42$ per tingkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan fasilitas pengisian bahan bakar hidrogen 700 bar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penandaan, jalur evakuasi, dan Lockout-Tagout (LOTO)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh berat molekul ($M$) dan rasio panas spesifik ($\gamma$)</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa 2 tingkat untuk rasio tekanan 40 bar sehingga suhu antar-tingkat melampaui $200^\circ\text{C}$.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh berat molekul ($M$) dan rasio panas spesifik ($\gamma$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung perubahan head politropik dan suhu keluar saat mengompresi gas selain udara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan head politropik dan suhu keluar saat mengompresi gas selain udara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Gas ringan (hidrogen, $M=2$) butuh head politropik jauh lebih besar daripada gas berat (CO₂, $M=44$) pada rasio tekanan yang sama.</li><li>Langkah analisis utama: tentukan konstanta gas spesifik $R = R_u / M$.</li><li>Titik kendali dan verifikasi: gunakan koreksi faktor kompresibilitas $Z$ untuk gas hidrokarbon bertekanan tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gas ringan (hidrogen, $M=2$) butuh head politropik jauh lebih besar daripada gas berat (CO₂, $M=44$) pada rasio tekanan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan konstanta gas spesifik $R = R_u / M$; 2. Evaluasi nilai $\gamma = c_p / c_v$ gas kerja; 3. Gunakan koreksi faktor kompresibilitas $Z$ untuk gas hidrokarbon bertekanan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_1=300$ K dan rasio tekanan $r_p=3$, bandingkan kenaikan head udara ($R=287$ J/kg·K) terhadap CO₂ ($R=189$ J/kg·K) pada proses isotermal. <em>Kunci singkat:</em> Udara memerlukan kerja per kg $287/189 \approx 1{,}52\times$ lebih besar dari CO₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup persamaan keadaan gas nyata Peng-Robinson penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kompresor booster dan kompresor gas bertekanan tinggi</em>, subbab ini menjadi fondasi langsung untuk <em>Pengelolaan gas lembap, korosif, dan kondensasi antar-tingkat</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji kompresor gas proses ringan memakai udara lalu menyimpulkan tekanan akhir gas proses akan sama.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan gas lembap, korosif, dan kondensasi antar-tingkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah kerusakan katup dan impeller akibat cairan asam atau uap air mengembun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kerusakan katup dan impeller akibat cairan asam atau uap air mengembun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Setiap tahap intercooler mendinginkan gas melewati titik embunnya sehingga cairan wajib dibuang di separator sebelum masuk tingkat berikutnya.</li><li>Langkah analisis utama: tentukan titik embun gas setelah intercooler.</li><li>Titik kendali dan verifikasi: pilih material tahan H₂S/CO₂ bila mengompresi biogas atau gas asam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tahap intercooler mendinginkan gas melewati titik embunnya sehingga cairan wajib dibuang di separator sebelum masuk tingkat berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan titik embun gas setelah intercooler; 2. Pasang pemisah kabut (demister) dan KO drum sebelum suction tingkat selanjutnya; 3. Pilih material tahan H₂S/CO₂ bila mengompresi biogas atau gas asam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara masuk $30^\circ\text{C}$ RH $80\%$ mengandung uap air jenuh tinggi. Pada debit $10\ \text{m}^3/\text{menit}$ (7 bar), air kondensat bisa mencapai $\sim 120$–$150$ L/hari. Mengapa separator wajib bekerja sempurna? <em>Kunci singkat:</em> Jika air terbawa masuk ke tingkat berikutnya, muncul liquid slugging pada piston atau erosi berat pada impeller sentrifugal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas unit amina pemurni gas asam kilang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh berat molekul ($M$) dan rasio panas spesifik ($\gamma$)</em>, subbab ini menjadi fondasi langsung untuk <em>Pertimbangan seal gas kering (dry gas seal) pada sentrifugal</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang air kondensat berminyak langsung ke saluran drainase hujan tanpa oil-water separator.</p>

  </details>

  <details>
  <summary><h3>D. Pertimbangan seal gas kering (dry gas seal) pada sentrifugal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami prinsip lapisan tipis gas yang menjaga nol kontak poros pada gas berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip lapisan tipis gas yang menjaga nol kontak poros pada gas berbahaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Dry gas seal memakai alur spiral mikro pada cincin putar untuk menghasilkan bantalan gas tipis ($\sim 3$–$5\ \mu$m) bertekanan tinggi.</li><li>Langkah analisis utama: pastikan pasokan gas seal bersih dan kering (bebas cairan/oli).</li><li>Titik kendali dan verifikasi: siapkan sistem nitrogen cadangan untuk kondisi start/stop.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dry gas seal memakai alur spiral mikro pada cincin putar untuk menghasilkan bantalan gas tipis ($\sim 3$–$5\ \mu$m) bertekanan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pasokan gas seal bersih dan kering (bebas cairan/oli); 2. Pantau aliran gas bocor primer ke jalur flare/vent; 3. Siapkan sistem nitrogen cadangan untuk kondisi start/stop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa partikel oli atau tetesan air kondensat di jalur suplai dapat langsung merusak dry gas seal kompresor sentrifugal? <em>Kunci singkat:</em> Cairan menempel di alur mikro spiral dan menghilangkan film gas pengangkat sehingga wajah seal beradu pada kecepatan tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem panel gas seal API 692 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengelolaan gas lembap, korosif, dan kondensasi antar-tingkat</em>, subbab ini menjadi fondasi langsung untuk <em>Penentuan daya penggerak motor dan margin API</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan dry gas seal sama seperti mechanical seal pompa basah yang butuh cairan bilas.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan daya penggerak motor dan margin API</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menambahkan cadangan daya motor agar tidak overload saat suhu udara dingin atau berat molekul berubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan cadangan daya motor agar tidak overload saat suhu udara dingin atau berat molekul berubah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: API 617/618 mensyaratkan margin daya penggerak sekitar $10\%$ di atas daya poros terburuk pada titik operasi bersertifikat.</li><li>Langkah analisis utama: hitung daya poros pada kondisi terberat (termasuk gas dingin berkerapatan tinggi dan fouling).</li><li>Titik kendali dan verifikasi: pilih ukuran rangka motor standar terdekat di atasnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>API 617/618 mensyaratkan margin daya penggerak sekitar $10\%$ di atas daya poros terburuk pada titik operasi bersertifikat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya poros pada kondisi terberat (termasuk gas dingin berkerapatan tinggi dan fouling); 2. Tambahkan margin $10\%$; 3. Pilih ukuran rangka motor standar terdekat di atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya poros kompresor titik desain adalah $180$ kW. Dengan margin daya penggerak $10\%$, berapa daya motor minimum yang wajib dipasang? <em>Kunci singkat:</em> $180 \times 1{,}10 = 198$ kW (pilih motor standar $200$ kW atau $225$ kW).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup seleksi turbin uap atau mesin gas penggerak kompresor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pertimbangan seal gas kering (dry gas seal) pada sentrifugal</em>, subbab ini menjadi fondasi langsung untuk <em>Pemantauan getaran airend screw dan poros sentrifugal</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih motor tepat 180 kW tanpa margin sehingga trip setiap kali suhu udara pagi lebih dingin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pemantauan kondisi, getaran, dan analisis oli</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemantauan kondisi, getaran, dan analisis oli melalui rangkaian materi: Pemantauan getaran airend screw dan poros sentrifugal, Analisis laboratorium oli pelumas kompresor, Pengukuran suhu bantalan, airend, dan delta-T cooler, Deteksi kebocoran udara dan drop tekanan jaringan, Uji efisiensi cepat pump-up test di lapangan.</p>

  <details>
  <summary><h3>A. Pemantauan getaran airend screw dan poros sentrifugal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih jenis sensor getaran yang tepat sesuai kecepatan putar dan jenis bantalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis sensor getaran yang tepat sesuai kecepatan putar dan jenis bantalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Bantalan bola/rol (screw, piston) memakai akselerometer casing; bantalan hidrodinamik (sentrifugal) memakai eddy-current proximity probe pengukur poros langsung.</li><li>Langkah analisis utama: catat baseline getaran RMS dan spektrum saat unit sehat.</li><li>Titik kendali dan verifikasi: jadwalkan inspeksi bantalan saat lonjakan getaran $>2\times$ baseline.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bantalan bola/rol (screw, piston) memakai akselerometer casing; bantalan hidrodinamik (sentrifugal) memakai eddy-current proximity probe pengukur poros langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat baseline getaran RMS dan spektrum saat unit sehat; 2. Periksa frekuensi lolos lobus rotor screw ($z_m \cdot n/60$); 3. Jadwalkan inspeksi bantalan saat lonjakan getaran $>2\times$ baseline.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotor jantan screw memiliki $z_m=5$ lobus dan berputar $3.000$ rpm ($50$ Hz). Hitung frekuensi lolos lobus dasarnya. <em>Kunci singkat:</em> $5 \times 50 = 250$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis orbit poros dua sumbu lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penentuan daya penggerak motor dan margin API</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis laboratorium oli pelumas kompresor</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur getaran bantalan hidrodinamik sentrifugal hanya di luar casing tebal tanpa proximity probe.</p>

  </details>

  <details>
  <summary><h3>B. Analisis laboratorium oli pelumas kompresor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan uji viskositas, TAN (keasaman), dan kadar air untuk mendeteksi degradasi oli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan uji viskositas, TAN (keasaman), dan kadar air untuk mendeteksi degradasi oli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kenaikan Total Acid Number (TAN) menandakan oksidasi termal; kandungan air $>200$–$500$ ppm merusak pelumasan bantalan rol.</li><li>Langkah analisis utama: ambil sampel oli hangat dari titik sirkulasi aktif (bukan endapan dasar tangki).</li><li>Titik kendali dan verifikasi: ganti oli berdasar kondisi nyata, bukan tebak-tebakan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan Total Acid Number (TAN) menandakan oksidasi termal; kandungan air $>200$–$500$ ppm merusak pelumasan bantalan rol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sampel oli hangat dari titik sirkulasi aktif (bukan endapan dasar tangki); 2. Pantau perubahan viskositas ($\pm 10\%$), kadar air, dan logam aus (Fe, Cu, Al); 3. Ganti oli berdasar kondisi nyata, bukan tebak-tebakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil lab oli kompresor screw menunjukkan TAN melonjak $2\times$ dan kadar air $1.200$ ppm. Apa penyebab utama dan tindakan yang wajib dilakukan? <em>Kunci singkat:</em> Suhu kerja terlalu rendah (kondensasi) atau katup termostatik macet; kuras oli, perbaiki suhu kerja, dan ganti filter.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian kromatografi gas internal laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemantauan getaran airend screw dan poros sentrifugal</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran suhu bantalan, airend, dan delta-T cooler</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah oli baru tanpa menguras oli lama yang sudah asam dan teroksidasi.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran suhu bantalan, airend, dan delta-T cooler</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan tren suhu untuk mendeteksi penyumbatan cooler dan keausan bantalan dini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan tren suhu untuk mendeteksi penyumbatan cooler dan keausan bantalan dini.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Penurunan $\Delta T$ di sisi udara/oli pada oil cooler dengan suhu masuk tinggi menandakan sirip pendingin kotor atau kerak pipa.</li><li>Langkah analisis utama: catat suhu udara masuk, suhu keluar airend, dan suhu oli sesudah cooler tiap shift.</li><li>Titik kendali dan verifikasi: bersihkan sirip pendingin udara sebelum suhu airend mendekati alarm $105^\circ\text{C}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan $\Delta T$ di sisi udara/oli pada oil cooler dengan suhu masuk tinggi menandakan sirip pendingin kotor atau kerak pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat suhu udara masuk, suhu keluar airend, dan suhu oli sesudah cooler tiap shift; 2. Bandingkan approach temperature terhadap data baru; 3. Bersihkan sirip pendingin udara sebelum suhu airend mendekati alarm $105^\circ\text{C}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suhu oli masuk oil cooler $95^\circ\text{C}$ dan keluar $82^\circ\text{C}$ (normalnya keluar $68^\circ\text{C}$). Apa indikasi utama pada sistem pendingin? <em>Kunci singkat:</em> Penurunan kapasitas perpindahan panas cooler akibat debu/oli lengket pada sirip atau aliran air pendingin terhambat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan kimia pencuci kerak heat exchanger.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis laboratorium oli pelumas kompresor</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi kebocoran udara dan drop tekanan jaringan</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan batas suhu trip alarm alih-alih membersihkan radiator cooler yang penuh debu.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi kebocoran udara dan drop tekanan jaringan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai efisiensi distribusi dengan membandingkan tekanan ruang kompresor dan ujung pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai efisiensi distribusi dengan membandingkan tekanan ruang kompresor dan ujung pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Jatuh tekanan normal dari keluar kompresor hingga mesin terjauh maksimal $0{,}3$–$0{,}5$ bar.</li><li>Langkah analisis utama: ukur tekanan di header utama, setelah pengering/filter, dan di ujung jalur produksi.</li><li>Titik kendali dan verifikasi: jadwalkan survei kebocoran ultrasonik tiap kuartal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jatuh tekanan normal dari keluar kompresor hingga mesin terjauh maksimal $0{,}3$–$0{,}5$ bar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tekanan di header utama, setelah pengering/filter, dan di ujung jalur produksi; 2. Tandai segmen dengan $\Delta P$ terbesar (sering kali filter buntu atau pipa kecil); 3. Jadwalkan survei kebocoran ultrasonik tiap kuartal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tekanan keluar kompresor $8{,}0$ bar, tetapi setelah dryer & filter turun ke $6{,}4$ bar ($\Delta P=1{,}6$ bar). Berapa potensi penghematan jika $\Delta P$ diperbaiki ke $0{,}4$ bar? <em>Kunci singkat:</em> Selisih $1{,}2$ bar $\approx 7{,}5$–$8{,}4\%$ penghematan listrik total kompresor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem sensor aliran gas nirkabel IoT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran suhu bantalan, airend, dan delta-T cooler</em>, subbab ini menjadi fondasi langsung untuk <em>Uji efisiensi cepat pump-up test di lapangan</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan setpoint kompresor setiap kali filter kotor sehingga memboroskan listrik di seluruh pabrik.</p>

  </details>

  <details>
  <summary><h3>E. Uji efisiensi cepat pump-up test di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur kapasitas FAD aktual kompresor tua memakai tangki bervolume diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kapasitas FAD aktual kompresor tua memakai tangki bervolume diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $Q_{\text{FAD}} = \frac{V_{\text{tangki}} \cdot (P_2 - P_1)}{t \cdot P_{\text{atm}}} \cdot \frac{T_{\text{amb}}}{T_{\text{tangki}}}$ (semua katup ke pabrik tertutup!).</li><li>Langkah analisis utama: tutup katup isolasi keluar tangki menuju pabrik.</li><li>Titik kendali dan verifikasi: bandingkan hasil $Q_{\text{FAD}}$ terhadap spesifikasi baru pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{FAD}} = \frac{V_{\text{tangki}} \cdot (P_2 - P_1)}{t \cdot P_{\text{atm}}} \cdot \frac{T_{\text{amb}}}{T_{\text{tangki}}}$ (semua katup ke pabrik tertutup!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tutup katup isolasi keluar tangki menuju pabrik; 2. Catat waktu $t$ untuk menaikkan tekanan tangki dari $P_1$ ke $P_2$; 3. Bandingkan hasil $Q_{\text{FAD}}$ terhadap spesifikasi baru pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangki $V=2{,}0\ \text{m}^3$ terisi dari $P_1=6{,}0$ bar ke $P_2=8{,}0$ bar dalam $t=0{,}5$ menit ($30$ s) pada suhu sebanding. Hitung estimasi FAD aktualnya. <em>Kunci singkat:</em> $Q_{\text{FAD}} = (2{,}0 \times 2{,}0) / (0{,}5 \times 1{,}0) = 8{,}0\ \text{m}^3/\text{menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji penerimaan penuh ISO 1217 dengan nosel kalibrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi kebocoran udara dan drop tekanan jaringan</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus overheating berulang pada screw oil-injected</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pump-up test saat jalur pabrik masih terbuka sehingga kebocoran jaringan ikut mengurangi hasil ukur.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Forensik kegagalan kompresor lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Forensik kegagalan kompresor lapangan melalui rangkaian materi: Forensik kasus overheating berulang pada screw oil-injected, Forensik kasus carry-over oli tinggi ke jalur produksi, Forensik kasus patah katup dan carbon deposit pada piston, Forensik kasus kerusakan surge pada kompresor sentrifugal, Forensik kasus motor trip overload pada start dingin.</p>

  <details>
  <summary><h3>A. Forensik kasus overheating berulang pada screw oil-injected</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurai penyebab suhu airend menembus $105^\circ\text{C}$ melalui pemeriksaan sistematis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurai penyebab suhu airend menembus $105^\circ\text{C}$ melalui pemeriksaan sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pemicu umum: katup termostatik oli macet di posisi bypass, oil cooler buntu, level oli kurang, atau udara buang terhisap ulang.</li><li>Langkah analisis utama: raba/ukur perbedaan suhu masuk dan keluar oil cooler.</li><li>Titik kendali dan verifikasi: periksa fungsi katup bypass termostatik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemicu umum: katup termostatik oli macet di posisi bypass, oil cooler buntu, level oli kurang, atau udara buang terhisap ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Raba/ukur perbedaan suhu masuk dan keluar oil cooler; 2. Cek apakah suhu ruang melebihi $40^\circ\text{C}$; 3. Periksa fungsi katup bypass termostatik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suhu airend naik ke $106^\circ\text{C}$, tetapi kedua pipa masuk dan keluar oil cooler terasa hanya hangat ($50^\circ\text{C}$). Komponen apa yang hampir pasti macet? <em>Kunci singkat:</em> Katup termostatik oli macet pada posisi bypass sehingga oli panas tidak melewati cooler.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur overhaul total airend di pabrik vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji efisiensi cepat pump-up test di lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus carry-over oli tinggi ke jalur produksi</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti sensor suhu RTD baru tanpa memeriksa aliran oli melewati cooler.</p>

  </details>

  <details>
  <summary><h3>B. Forensik kasus carry-over oli tinggi ke jalur produksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melacak sumber terbawanya oli ke mesin pengemas meski filter luar baru diganti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak sumber terbawanya oli ke mesin pengemas meski filter luar baru diganti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Penyebab klasik: elemen oil separator robek, pipa scavenge return tersumbat, tekanan tangki terlalu rendah, atau level oli berlebih.</li><li>Langkah analisis utama: cek tinggi level oli pada kaca intip saat berhenti.</li><li>Titik kendali dan verifikasi: ukur $\Delta P$ elemen separator.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebab klasik: elemen oil separator robek, pipa scavenge return tersumbat, tekanan tangki terlalu rendah, atau level oli berlebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tinggi level oli pada kaca intip saat berhenti; 2. Periksa aliran balik pada pipa scavenge (kaca intip kecil); 3. Ukur $\Delta P$ elemen separator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Oli menumpuk di tangki udara pabrik padahal elemen separator baru 1 bulan. Apa dua pemeriksaan tercepat? <em>Kunci singkat:</em> Cek apakah pipa scavenge (pengembali oli) tersumbat dan pastikan level oli tidak diisi melebihi batas atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan kontaminasi cat produk akibat oli.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus overheating berulang pada screw oil-injected</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus patah katup dan carbon deposit pada piston</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah oli setiap minggu akibat carry-over tanpa mencari kebocoran elemen separator.</p>

  </details>

  <details>
  <summary><h3>C. Forensik kasus patah katup dan carbon deposit pada piston</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi dampak panas tinggi dan oli tidak sesuai pada silinder reciprocating.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dampak panas tinggi dan oli tidak sesuai pada silinder reciprocating.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Oli mineral bertitik nyala rendah meninggalkan kerak keras karbon di dudukan katup yang membuat katup gagal menutup rapat.</li><li>Langkah analisis utama: dokumentasikan ketebalan kerak pada katup buang.</li><li>Titik kendali dan verifikasi: ukur suhu udara keluar tiap tingkat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Oli mineral bertitik nyala rendah meninggalkan kerak keras karbon di dudukan katup yang membuat katup gagal menutup rapat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dokumentasikan ketebalan kerak pada katup buang; 2. Audit jenis oli pelumas yang dipakai selama setahun terakhir; 3. Ukur suhu udara keluar tiap tingkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor piston mengalami katup buang retak 3 kali dalam setahun dengan lapisan kerak hitam keras. Langkah korektif permanen apa yang wajib? <em>Kunci singkat:</em> Beralih ke oli sintetik kompresor rendah karbon, bersihkan aftercooler/intercooler, dan cek rasio tekanan antar-tingkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metalurgi patah getas pelat baja katup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus carry-over oli tinggi ke jalur produksi</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus kerusakan surge pada kompresor sentrifugal</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti pelat katup baru di atas dudukan berkerak tanpa membersihkannya.</p>

  </details>

  <details>
  <summary><h3>D. Forensik kasus kerusakan surge pada kompresor sentrifugal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali tanda bantalan aksial aus dan getaran ekstrem akibat kejadian surge berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda bantalan aksial aus dan getaran ekstrem akibat kejadian surge berulang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Surge membalik arah aliran gas dalam hitungan milidetik, menimbulkan beban aksial kejut maju-mundur yang menghancurkan bantalan thrust.</li><li>Langkah analisis utama: periksa log peristiwa apakah katup BOV gagal membuka saat beban turun.</li><li>Titik kendali dan verifikasi: pastikan kalibrasi transmitter aliran dan tekanan di jalur anti-surge.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Surge membalik arah aliran gas dalam hitungan milidetik, menimbulkan beban aksial kejut maju-mundur yang menghancurkan bantalan thrust.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa log peristiwa apakah katup BOV gagal membuka saat beban turun; 2. Cek keausan pad bantalan thrust kedua sisi; 3. Pastikan kalibrasi transmitter aliran dan tekanan di jalur anti-surge.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor sentrifugal trip setelah mengeluarkan bunyi dentuman keras berirama setiap 2 detik saat pabrik mengurangi beban ke 40%. Kejadian apa itu? <em>Kunci singkat:</em> Surge berat akibat katup blow-off/recycle terlambat membuka atau salah setelan garis anti-surge.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ulang diffuser anti-surge pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus patah katup dan carbon deposit pada piston</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus motor trip overload pada start dingin</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang ulang bantalan rusak tanpa memperbaiki kalibrasi katup anti-surge.</p>

  </details>

  <details>
  <summary><h3>E. Forensik kasus motor trip overload pada start dingin</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memecahkan kegagalan start akibat viskositas oli tinggi dan tekanan tangki belum terbuang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan kegagalan start akibat viskositas oli tinggi dan tekanan tangki belum terbuang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kompresor yang langsung di-start melawan tekanan sisa di tangki separator menarik torsi jauh di atas kemampuan motor saat star-delta.</li><li>Langkah analisis utama: pastikan katup blowdown membuang tekanan tangki separator hingga mendekati 0–1 bar sebelum start ulang.</li><li>Titik kendali dan verifikasi: periksa waktu transisi timer star-delta.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor yang langsung di-start melawan tekanan sisa di tangki separator menarik torsi jauh di atas kemampuan motor saat star-delta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan katup blowdown membuang tekanan tangki separator hingga mendekati 0–1 bar sebelum start ulang; 2. Cek kekentalan oli pada suhu pagi dingin; 3. Periksa waktu transisi timer star-delta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat start pagi di suhu $18^\circ\text{C}$, motor langsung trip overload tepat saat perpindahan dari bintang ke segitiga. Apa dua penyebab utamanya? <em>Kunci singkat:</em> Tekanan internal tangki separator belum habis ter-blowdown atau katup inlet gagal menutup rapat saat start.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian soft starter atau VFD motor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus kerusakan surge pada kompresor sentrifugal</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan menghitung kapasitas FAD kebutuhan pabrik</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan setelan arus overload relay untuk memaksa motor menanggung tekanan start berlebih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan sizing dan efisiensi kompresor terhitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan sizing dan efisiensi kompresor terhitung melalui rangkaian materi: Latihan menghitung kapasitas FAD kebutuhan pabrik, Latihan membandingkan daya 1 tingkat vs 2 tingkat intercooling, Latihan menghitung penghematan daya dari penurunan tekanan, Latihan menghitung ukuran tangki udara dan payback kebocoran, Latihan seleksi paket kompresor dari datasheet ISO 1217.</p>

  <details>
  <summary><h3>A. Latihan menghitung kapasitas FAD kebutuhan pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjumlahkan konsumsi alat pneumatik dengan faktor pemakaian simultan dan cadangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan konsumsi alat pneumatik dengan faktor pemakaian simultan dan cadangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $Q_{\text{total}} = (1 + f_{\text{leak}} + f_{\text{margin}}) \sum (Q_i \cdot u_i)$ dengan $u_i$ faktor utilisasi (duty cycle) tiap alat.</li><li>Langkah analisis utama: daftar semua mesin pengguna udara, tekanan kerja, dan konsumsi FAD maksimum.</li><li>Titik kendali dan verifikasi: tambahkan toleransi kebocoran wajar ($10\%$) dan pertumbuhan masa depan ($15$–$20\%$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{total}} = (1 + f_{\text{leak}} + f_{\text{margin}}) \sum (Q_i \cdot u_i)$ dengan $u_i$ faktor utilisasi (duty cycle) tiap alat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua mesin pengguna udara, tekanan kerja, dan konsumsi FAD maksimum; 2. Kalikan masing-masing dengan faktor utilisasi $u_i$; 3. Tambahkan toleransi kebocoran wajar ($10\%$) dan pertumbuhan masa depan ($15$–$20\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga mesin: A ($4\ \text{m}^3/\text{menit}$, $u=0{,}8$), B ($5\ \text{m}^3/\text{menit}$, $u=0{,}5$), C ($3\ \text{m}^3/\text{menit}$, $u=0{,}4$). Hitung kebutuhan rata-rata dan kebutuhan desain (+25% total margin). <em>Kunci singkat:</em> Rata-rata $=3{,}2+2{,}5+1{,}2=6{,}9\ \text{m}^3/\text{menit}$; desain $\approx 8{,}63\ \text{m}^3/\text{menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pneumatik per mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus motor trip overload pada start dingin</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan membandingkan daya 1 tingkat vs 2 tingkat intercooling</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh kebutuhan puncak mesin seolah semua alat menyala 100% di detik yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Latihan membandingkan daya 1 tingkat vs 2 tingkat intercooling</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan penghematan termodinamika dari pembagian rasio tekanan dengan pendinginan antara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan penghematan termodinamika dari pembagian rasio tekanan dengan pendinginan antara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Dua tingkat optimal ($P_i = \sqrt{P_1 P_2}$): $P_{s,2} = 2 \cdot \frac{\gamma}{\gamma-1} P_1 Q_1 \left[ (r_p^{0{,}5})^{(\gamma-1)/\gamma} - 1 \right]$.</li><li>Langkah analisis utama: hitung daya isentropik satu tingkat pada $r_p$ penuh.</li><li>Titik kendali dan verifikasi: bandingkan selisih daya dan suhu keluar maksimum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua tingkat optimal ($P_i = \sqrt{P_1 P_2}$): $P_{s,2} = 2 \cdot \frac{\gamma}{\gamma-1} P_1 Q_1 \left[ (r_p^{0{,}5})^{(\gamma-1)/\gamma} - 1 \right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya isentropik satu tingkat pada $r_p$ penuh; 2. Hitung daya dua tingkat optimal dengan pendinginan sempurna kembali ke $T_1$; 3. Bandingkan selisih daya dan suhu keluar maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara $P_1=100$ kPa, $Q_1=0{,}1\ \text{m}^3/\text{s}$ dikompresi ke $900$ kPa ($r_p=9$, $\gamma=1{,}4$). Bandingkan daya isentropik 1 tingkat vs 2 tingkat optimal. <em>Kunci singkat:</em> 1 tingkat $\approx 30{,}57$ kW; 2 tingkat $\approx 25{,}85$ kW (hemat $15{,}4\%$ daya!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup jatuh tekan di dalam tabung intercooler aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan menghitung kapasitas FAD kebutuhan pabrik</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan menghitung penghematan daya dari penurunan tekanan</em>. <em>Sumber:</em> ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan jumlah tingkat ($2\times$) saat menghitung total daya kompresi bertingkat.</p>

  </details>

  <details>
  <summary><h3>C. Latihan menghitung penghematan daya dari penurunan tekanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah selisih bar berlebih menjadi kWh dan rupiah per tahun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah selisih bar berlebih menjadi kWh dan rupiah per tahun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Aturan industri terukur: penurunan tekanan $1$ bar pada kisaran $6$–$9$ bar menghemat daya $\approx 6$–$7\%$ (evaluasi eksak memakai rumus isentropik).</li><li>Langkah analisis utama: hitung rasio daya isentropik pada $P_{\text{awal}}$ dan $P_{\text{baru}}$ (absolut).</li><li>Titik kendali dan verifikasi: kalikan dengan tarif listrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan industri terukur: penurunan tekanan $1$ bar pada kisaran $6$–$9$ bar menghemat daya $\approx 6$–$7\%$ (evaluasi eksak memakai rumus isentropik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio daya isentropik pada $P_{\text{awal}}$ dan $P_{\text{baru}}$ (absolut); 2. Kalikan persentase penurunan dengan daya beban rata-rata dan jam kerja/tahun; 3. Kalikan dengan tarif listrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara dikompresi dari $1$ bar abs ke $9$ bar abs (8 bar g) vs $7{,}5$ bar abs (6,5 bar g). Hitung persen penghematan daya isentropik satu tingkat. <em>Kunci singkat:</em> $[(7{,}5^{0{,}2857}-1)/(9^{0{,}2857}-1)] = 0{,}778/0{,}873 \approx 0{,}891$ (hemat $\approx 10{,}9\%$!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tambahan volume udara yang tidak terbuang oleh kebocoran (bonus penghematan ekstra).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan membandingkan daya 1 tingkat vs 2 tingkat intercooling</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan menghitung ukuran tangki udara dan payback kebocoran</em>. <em>Sumber:</em> ASME PTC 10-2022 (<em>Performance Test Code on Compressors and Exhausters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tekanan gauge langsung di dalam rumus rasio tekanan eksponen.</p>

  </details>

  <details>
  <summary><h3>D. Latihan menghitung ukuran tangki udara dan payback kebocoran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan sizing buffer tekanan dengan nilai finansial perbaikan kebocoran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan sizing buffer tekanan dengan nilai finansial perbaikan kebocoran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Energi kebocoran $E_{\text{leak}} = P_{\text{leak}} \cdot t_{\text{operasi}}$; payback perbaikan $= C_{\text{perbaikan}} / (E_{\text{leak}} \cdot \text{tarif})$.</li><li>Langkah analisis utama: jumlahkan laju kebocoran hasil survei ultrasonik (L/s atau m³/menit).</li><li>Titik kendali dan verifikasi: bandingkan biaya tahunan terhadap biaya beli fitting/selang baru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi kebocoran $E_{\text{leak}} = P_{\text{leak}} \cdot t_{\text{operasi}}$; payback perbaikan $= C_{\text{perbaikan}} / (E_{\text{leak}} \cdot \text{tarif})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan laju kebocoran hasil survei ultrasonik (L/s atau m³/menit); 2. Kalikan dengan daya spesifik kompresor ($\text{kW}/(\text{m}^3/\text{menit})$); 3. Bandingkan biaya tahunan terhadap biaya beli fitting/selang baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei menemukan 8 titik bocor total $1{,}8\ \text{m}^3/\text{menit}$ pada kompresor berdaya spesifik $6{,}5\ \text{kW}/(\text{m}^3/\text{menit})$ (8.000 jam/thn, Rp1.500/kWh). Jika biaya perbaikan Rp12 juta, hitung payback. <em>Kunci singkat:</em> Daya bocor $11{,}7$ kW (Rp140,4 juta/thn); $PB \approx 1$ bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem monitoring aliran otomatis zona.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan menghitung penghematan daya dari penurunan tekanan</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan seleksi paket kompresor dari datasheet ISO 1217</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap desisan kecil di quick-coupler tidak layak diperbaiki karena terlihat sepele.</p>

  </details>

  <details>
  <summary><h3>E. Latihan seleksi paket kompresor dari datasheet ISO 1217</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan dua penawaran vendor berdasarkan Total Cost of Ownership (TCO) 5 tahun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua penawaran vendor berdasarkan Total Cost of Ownership (TCO) 5 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $\text{TCO}_5 = \text{CAPEX} + (P_{\text{spesifik}} \cdot Q_{\text{avg}} \cdot t_{\text{thn}} \cdot \text{tarif} \cdot 5) + C_{\text{servis,5}}$.</li><li>Langkah analisis utama: normalisasi kedua penawaran ke tekanan dan suhu referensi yang sama.</li><li>Titik kendali dan verifikasi: pilih vendor dengan TCO terendah, bukan harga beli termurah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{TCO}_5 = \text{CAPEX} + (P_{\text{spesifik}} \cdot Q_{\text{avg}} \cdot t_{\text{thn}} \cdot \text{tarif} \cdot 5) + C_{\text{servis,5}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi kedua penawaran ke tekanan dan suhu referensi yang sama; 2. Hitung biaya listrik 5 tahun masing-masing; 3. Pilih vendor dengan TCO terendah, bukan harga beli termurah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Vendor A: CAPEX Rp220 jt, daya 45 kW; Vendor B: CAPEX Rp260 jt, daya 41 kW (7.000 jam/thn, Rp1.500/kWh). Hitung selisih TCO 5 tahun (abaikan servis sama). <em>Kunci singkat:</em> B hemat $4\text{ kW}\times 35.000\text{ jam}\times 1.500 =$ Rp210 jt; selisih bersih B unggul Rp170 jt!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup negosiasi garansi dan kontrak servis vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan menghitung ukuran tangki udara dan payback kebocoran</em>, subbab ini menjadi fondasi langsung untuk <em>Pemetaan beban 24 jam dan konfigurasi eksisting</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih penawaran harga awal terendah yang memakan daya 10% lebih tinggi selama 10 tahun ke depan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kajian kasus optimasi ruang kompresor screw</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus optimasi ruang kompresor screw melalui rangkaian materi: Pemetaan beban 24 jam dan konfigurasi eksisting, Strategi penggantian satu unit dengan VSD dan penurunan setpoint, Perbaikan ventilasi ruang dan pemulihan panas air hangat, Audit perbaikan kebocoran dan eliminasi titik pemborosan, Ringkasan hasil finansial dan KPI ruang kompresor baru.</p>

  <details>
  <summary><h3>A. Pemetaan beban 24 jam dan konfigurasi eksisting</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencatat profil tekanan, daya, dan jam unload tiga unit kompresor screw pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat profil tekanan, daya, dan jam unload tiga unit kompresor screw pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pabrik umumnya memiliki dua masalah klasik sekaligus: tekanan berlebih dan dua unit berputar unload bersamaan.</li><li>Langkah analisis utama: pasang data logger arus/daya pada seluruh unit selama 7 hari.</li><li>Titik kendali dan verifikasi: tentukan tekanan minimum nyata di ujung lini produksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pabrik umumnya memiliki dua masalah klasik sekaligus: tekanan berlebih dan dua unit berputar unload bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang data logger arus/daya pada seluruh unit selama 7 hari; 2. Hitung rata-rata konsumsi FAD dan persentase waktu unload; 3. Tentukan tekanan minimum nyata di ujung lini produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua unit 55 kW beroperasi bergantian/bersamaan pada rata-rata $65\%$ beban total ($110$ kW terpasang). Berapa kW beban udara produktif sebenarnya? <em>Kunci singkat:</em> Sekitar $71{,}5$ kW (selebihnya rugi unload dan kebocoran yang perlu diukur).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem distribusi pipa cabang di dalam mesin produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan seleksi paket kompresor dari datasheet ISO 1217</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi penggantian satu unit dengan VSD dan penurunan setpoint</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Merencanakan tambahan unit kompresor baru tanpa terlebih dahulu mengukur jam beban unit eksisting.</p>

  </details>

  <details>
  <summary><h3>B. Strategi penggantian satu unit dengan VSD dan penurunan setpoint</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah arsitektur dari dua fixed-speed menjadi satu base-load + satu trim VSD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah arsitektur dari dua fixed-speed menjadi satu base-load + satu trim VSD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Penggabungan 1 base-load dan 1 VSD menghilangkan siklus load/unload sekaligus meratakan pita tekanan jaringan (menghemat 0,8–1,0 bar).</li><li>Langkah analisis utama: pertahankan satu unit fixed-speed terbaik untuk base-load 100%.</li><li>Titik kendali dan verifikasi: turunkan pita tekanan sistem dari 7,5–8,5 bar menjadi 7,0 bar stabil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan 1 base-load dan 1 VSD menghilangkan siklus load/unload sekaligus meratakan pita tekanan jaringan (menghemat 0,8–1,0 bar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan satu unit fixed-speed terbaik untuk base-load 100%; 2. Ganti atau tambah satu unit VSD untuk menyerap fluktuasi; 3. Turunkan pita tekanan sistem dari 7,5–8,5 bar menjadi 7,0 bar stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghilangkan pita ayun tekanan $1{,}0$ bar ($8{,}0 \to 7{,}0$ bar) dan memangkas daya unload $12$ kW menghemat total $\sim 18$ kW rata-rata selama 6.000 jam/thn (Rp1.500/kWh). Hitung penghematan per tahun. <em>Kunci singkat:</em> $18 \times 6.000 \times 1.500 =$ Rp162.000.000/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkabelan Modbus antar-panel kompresor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemetaan beban 24 jam dan konfigurasi eksisting</em>, subbab ini menjadi fondasi langsung untuk <em>Perbaikan ventilasi ruang dan pemulihan panas air hangat</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel pita tekanan unit VSD lebih rendah dari base-load sehingga keduanya berebut beban.</p>

  </details>

  <details>
  <summary><h3>C. Perbaikan ventilasi ruang dan pemulihan panas air hangat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan suhu ruang mesin dari $45^\circ\text{C}$ ke $32^\circ\text{C}$ dan memanfaatkan panas oli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan suhu ruang mesin dari $45^\circ\text{C}$ ke $32^\circ\text{C}$ dan memanfaatkan panas oli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Saluran pembuangan udara panas (ducting exhaust) langsung ke luar ruangan langsung memulihkan kapasitas udara masuk.</li><li>Langkah analisis utama: hitung luas kisi-kisi udara masuk (louver) agar kecepatan masuk $<2$ m/s.</li><li>Titik kendali dan verifikasi: pastikan tidak ada resirkulasi angin panas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saluran pembuangan udara panas (ducting exhaust) langsung ke luar ruangan langsung memulihkan kapasitas udara masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas kisi-kisi udara masuk (louver) agar kecepatan masuk $<2$ m/s; 2. Pasang ducting exhaust terisolasi dari unit ke luar gedung; 3. Pastikan tidak ada resirkulasi angin panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan suhu hisap dari $45^\circ\text{C}$ ($318$ K) ke $32^\circ\text{C}$ ($305$ K) meningkatkan kerapatan massa udara masuk sekitar berapa persen? <em>Kunci singkat:</em> $(318/305) - 1 \approx 4{,}3\%$ (kapasitas kompresor naik gratis tanpa tambah kW!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan struktur gantungan ducting besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi penggantian satu unit dengan VSD dan penurunan setpoint</em>, subbab ini menjadi fondasi langsung untuk <em>Audit perbaikan kebocoran dan eliminasi titik pemborosan</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kipas exhaust kecil tanpa membuka cukup kisi-kisi udara segar masuk.</p>

  </details>

  <details>
  <summary><h3>D. Audit perbaikan kebocoran dan eliminasi titik pemborosan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan permintaan dasar pabrik sebesar 15–20% melalui penutupan kebocoran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan permintaan dasar pabrik sebesar 15–20% melalui penutupan kebocoran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Setiap perbaikan kebocoran langsung mengurangi jam kerja VSD secara proporsional tanpa risiko ke proses produksi.</li><li>Langkah analisis utama: beri label fisik pada setiap titik bocor saat produksi berhenti.</li><li>Titik kendali dan verifikasi: ukur ulang konsumsi malam hari setelah perbaikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perbaikan kebocoran langsung mengurangi jam kerja VSD secara proporsional tanpa risiko ke proses produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri label fisik pada setiap titik bocor saat produksi berhenti; 2. Prioritaskan perbaikan lubang besar di sambungan quick-coupler dan katup auto-drain; 3. Ukur ulang konsumsi malam hari setelah perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 35 titik bocor ditutup, beban malam turun dari $22$ kW ke $9$ kW (hemat $13$ kW kontinu). Hitung penghematan listrik bulanan (720 jam, Rp1.500/kWh). <em>Kunci singkat:</em> $13 \times 720 \times 1.500 =$ Rp14.040.000/bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen perawatan gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbaikan ventilasi ruang dan pemulihan panas air hangat</em>, subbab ini menjadi fondasi langsung untuk <em>Ringkasan hasil finansial dan KPI ruang kompresor baru</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan perbaikan kebocoran sekali tanpa program survei rutin semesteran.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan hasil finansial dan KPI ruang kompresor baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memvalidasi seluruh paket optimasi terhadap proyeksi payback awal manajemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi seluruh paket optimasi terhadap proyeksi payback awal manajemen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: KPI ruang kompresor: daya spesifik (kW per m³/menit), tekanan header stabil, suhu ruang, dan persentase beban bocor.</li><li>Langkah analisis utama: bandingkan kWh total ruang kompresor sebelum dan sesudah optimasi.</li><li>Titik kendali dan verifikasi: jadwalkan audit ulang ringan setiap tahun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>KPI ruang kompresor: daya spesifik (kW per m³/menit), tekanan header stabil, suhu ruang, dan persentase beban bocor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan kWh total ruang kompresor sebelum dan sesudah optimasi; 2. Laporkan penghematan tahunan dan periode balik modal aktual; 3. Jadwalkan audit ulang ringan setiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total investasi (VSD + ducting + perbaikan bocor) Rp320 juta menghasilkan penghematan gabungan Rp260 juta/tahun. Hitung simple payback gabungan proyek. <em>Kunci singkat:</em> $320/260 \approx 1{,}23$ tahun (~14,8 bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pendanaan sewa guna usaha kompresor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Audit perbaikan kebocoran dan eliminasi titik pemborosan</em>, subbab ini menjadi fondasi langsung untuk <em>Persyaratan udara bebas oli Kelas 0 kapasitas besar</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat meteran kWh terpisah untuk ruang kompresor sehingga penghematan sulit dibuktikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kajian kasus kompresor sentrifugal bebas oli</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus kompresor sentrifugal bebas oli melalui rangkaian materi: Persyaratan udara bebas oli Kelas 0 kapasitas besar, Analisis kurva surge terhadap suhu udara tropis-malam, Pengelolaan sistem air pendingin intercooler dan oil cooler, Evaluasi keandalan bantalan, sensor vibrasi, dan coast-down, Komitmen energi tahunan dan jadwal overhaul terencana.</p>

  <details>
  <summary><h3>A. Persyaratan udara bebas oli Kelas 0 kapasitas besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merumuskan kebutuhan aliran stabil, tekanan, dan keandalan pada pabrik farmasi atau elektronik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kebutuhan aliran stabil, tekanan, dan keandalan pada pabrik farmasi atau elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pabrik proses besar membutuhkan pasokan udara kering bebas oli kontinu ($>8.000$ jam/tahun) dengan efisiensi tertinggi di titik beban penuh.</li><li>Langkah analisis utama: tentukan aliran rata-rata, puncak, dan minimum untuk memeriksa jendela turndown.</li><li>Titik kendali dan verifikasi: siapkan satu unit screw bebas oli sebagai cadangan/trim.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pabrik proses besar membutuhkan pasokan udara kering bebas oli kontinu ($>8.000$ jam/tahun) dengan efisiensi tertinggi di titik beban penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan aliran rata-rata, puncak, dan minimum untuk memeriksa jendela turndown; 2. Pastikan sertifikasi ISO 8573-1 Kelas 0 bebas oli total; 3. Siapkan satu unit screw bebas oli sebagai cadangan/trim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas puncak pabrik $150\ \text{m}^3/\text{menit}$ (8 bar) dengan beban minimum malam $95\ \text{m}^3/\text{menit}$ ($63\%$). Apakah satu unit sentrifugal tunggal cukup fleksibel tanpa membuang udara? <em>Kunci singkat:</em> Berisiko blow-off di malam hari jika batas IGV $70\%$; padukan dengan 1 unit trim VSD atau dua unit lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pengering desikan panas buang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ringkasan hasil finansial dan KPI ruang kompresor baru</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis kurva surge terhadap suhu udara tropis-malam</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih satu kompresor sentrifugal raksasa tanpa memeriksa apakah beban minimum malam melewati garis surge.</p>

  </details>

  <details>
  <summary><h3>B. Analisis kurva surge terhadap suhu udara tropis-malam</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung pergeseran kurva kerja antara siang hari panas dan malam hari sejuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran kurva kerja antara siang hari panas dan malam hari sejuk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada udara dingin (lebih rapat), rasio tekanan yang dihasilkan impeller pada rpm tetap meningkat sehingga menggeser titik kerja lebih dekat ke surge atau choke.</li><li>Langkah analisis utama: plot peta kinerja vendor pada suhu masuk ekstrem (terdingin $22^\circ\text{C}$ dan terpanas $38^\circ\text{C}$).</li><li>Titik kendali dan verifikasi: uji buka katup BOV otomatis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada udara dingin (lebih rapat), rasio tekanan yang dihasilkan impeller pada rpm tetap meningkat sehingga menggeser titik kerja lebih dekat ke surge atau choke.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot peta kinerja vendor pada suhu masuk ekstrem (terdingin $22^\circ\text{C}$ dan terpanas $38^\circ\text{C}$); 2. Pastikan margin surge tetap $\ge 10\%$ di seluruh musim; 3. Uji buka katup BOV otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu udara masuk turun dari $35^\circ\text{C}$ ($308$ K) ke $22^\circ\text{C}$ ($295$ K), bagaimana perubahan massa udara dan daya motor? <em>Kunci singkat:</em> Kerapatan naik $4{,}4\%$ sehingga aliran massa dan daya motor ikut meningkat bila IGV tak ditutup sedikit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan faktor kompresibilitas uap air rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Persyaratan udara bebas oli Kelas 0 kapasitas besar</em>, subbab ini menjadi fondasi langsung untuk <em>Pengelolaan sistem air pendingin intercooler dan oil cooler</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel batas anti-surge hanya pada suhu siang panas tanpa mengecek risiko beban dingin.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan sistem air pendingin intercooler dan oil cooler</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga pendekatan suhu kecil agar daya listrik tidak naik saat musim panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga pendekatan suhu kecil agar daya listrik tidak naik saat musim panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kenaikan suhu air pendingin menara sebesar $5^\circ\text{C}$ langsung memicu kenaikan suhu masuk tingkat 2–3 dan memangkas efisiensi.</li><li>Langkah analisis utama: pantau $\Delta T$ dan jatuh tekan sisi air tiap intercooler.</li><li>Titik kendali dan verifikasi: verifikasi kualitas air agar tidak menimbulkan kerak kapur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu air pendingin menara sebesar $5^\circ\text{C}$ langsung memicu kenaikan suhu masuk tingkat 2–3 dan memangkas efisiensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau $\Delta T$ dan jatuh tekan sisi air tiap intercooler; 2. Jadwalkan pembersihan tabung bila suhu keluar gas naik $>5^\circ\text{C}$ dari data awal; 3. Verifikasi kualitas air agar tidak menimbulkan kerak kapur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Intercooler tingkat 1–2 yang kotor menaikkan daya kompresor sentrifugal 600 kW sebesar $4\%$ selama 8.000 jam/thn (Rp1.500/kWh). Hitung rugi listrik per tahun. <em>Kunci singkat:</em> $24 \times 8.000 \times 1.500 =$ Rp288.000.000/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengolahan kimia air menara pendingin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis kurva surge terhadap suhu udara tropis-malam</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi keandalan bantalan, sensor vibrasi, dan coast-down</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembersihan intercooler karena menganggap kompresor masih mampu mencapai tekanan 8 bar.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi keandalan bantalan, sensor vibrasi, dan coast-down</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjamin keselamatan rotor kecepatan tinggi pada kondisi pemadaman listrik mendadak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjamin keselamatan rotor kecepatan tinggi pada kondisi pemadaman listrik mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Saat listrik padam, tangki oli gravitasi atas atau pompa oli DC cadangan wajib menjaga aliran pelumasan selama seluruh waktu coast-down rotor.</li><li>Langkah analisis utama: uji fungsi pompa oli DC cadangan tiap kuartal.</li><li>Titik kendali dan verifikasi: pantau sinyal getaran proximitor secara kontinu di ruang kontrol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat listrik padam, tangki oli gravitasi atas atau pompa oli DC cadangan wajib menjaga aliran pelumasan selama seluruh waktu coast-down rotor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji fungsi pompa oli DC cadangan tiap kuartal; 2. Catat waktu coast-down rotor sebagai indikator gesekan bantalan; 3. Pantau sinyal getaran proximitor secara kontinu di ruang kontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu melambat berhenti (coast-down) rotor sentrifugal memendek tajam dari 90 detik menjadi 55 detik. Apa petunjuk mekanik awalnya? <em>Kunci singkat:</em> Peningkatan gesekan internal pada bantalan hidrodinamik atau gesekan ringan pada seal labirin.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan presisi rotor pada kecepatan puluhan ribu rpm.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengelolaan sistem air pendingin intercooler dan oil cooler</em>, subbab ini menjadi fondasi langsung untuk <em>Komitmen energi tahunan dan jadwal overhaul terencana</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengujian baterai pompa oli DC cadangan selama bertahun-tahun.</p>

  </details>

  <details>
  <summary><h3>E. Komitmen energi tahunan dan jadwal overhaul terencana</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun perencanaan overhaul 5–10 tahun untuk meminimalkan waktu henti lini produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perencanaan overhaul 5–10 tahun untuk meminimalkan waktu henti lini produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Inspeksi rutin: filter oli/udara bulanan, analisis oli semesteran, borescope impeller tahunan, overhaul seal/bantalan tiap 40.000 jam.</li><li>Langkah analisis utama: simpan laporan borescope visual impeller untuk memantau erosi atau deposit debu.</li><li>Titik kendali dan verifikasi: dokumentasikan setiap nilai celah clearance baru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi rutin: filter oli/udara bulanan, analisis oli semesteran, borescope impeller tahunan, overhaul seal/bantalan tiap 40.000 jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan laporan borescope visual impeller untuk memantau erosi atau deposit debu; 2. Pesan suku cadang seal dan bantalan berbulan-bulan sebelum shutdown besar; 3. Dokumentasikan setiap nilai celah clearance baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jam operasi kompresor sentrifugal adalah 8.000 jam/tahun, kira-kira berapa tahun sekali jadwal overhaul besar 40.000 jam harus dianggarkan? <em>Kunci singkat:</em> Setiap 5 tahun sekali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan anggaran modal overhaul korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi keandalan bantalan, sensor vibrasi, dan coast-down</em>, subbab ini menjadi fondasi langsung untuk <em>Spesifikasi gas, komposisi, dan bahaya ledakan/racun</em>. <em>Sumber:</em> API 617 (9th ed., 2022, <em>Axial and Centrifugal Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan unit bebas oli besar melewati batas inspeksi bantalan tanpa cadangan jadwal shutdown.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kajian kasus kompresor piston gas proses</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus kompresor piston gas proses melalui rangkaian materi: Spesifikasi gas, komposisi, dan bahaya ledakan/racun, Penentuan jumlah tingkat, clearance, dan beban batang, Pengendalian kapasitas bypass, clearance pocket, dan unloader, Sistem pelumasan silinder vs operasi kering (non-lubricated), Daftar inspeksi mekanik dan pengujian API 618.</p>

  <details>
  <summary><h3>A. Spesifikasi gas, komposisi, dan bahaya ledakan/racun</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan klasifikasi area berbahaya dan batasan desain API 618.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan klasifikasi area berbahaya dan batasan desain API 618.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Berbeda dari udara tekan biasa, gas proses (metana, hidrogen, nitrogen, CO₂) menuntut kepatuhan ketat terhadap kebocoran seal dan material tahan korosi.</li><li>Langkah analisis utama: periksa komposisi gas, berat molekul $M$, $\gamma$, suhu, dan tekanan hisap/buang.</li><li>Titik kendali dan verifikasi: rancang sistem purge nitrogen pada distance piece crosshead.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari udara tekan biasa, gas proses (metana, hidrogen, nitrogen, CO₂) menuntut kepatuhan ketat terhadap kebocoran seal dan material tahan korosi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa komposisi gas, berat molekul $M$, $\gamma$, suhu, dan tekanan hisap/buang; 2. Tetapkan klasifikasi area berbahaya listrik (Zone 1/2); 3. Rancang sistem purge nitrogen pada distance piece crosshead.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas metana ($M=16$) memiliki batas suhu keluar maksimum lebih ketat dibanding udara untuk mencegah kerusakan polimer seal dan cracking. Mengapa kebocoran kecil packing batang piston wajib dibuang ke jalur flare? <em>Kunci singkat:</em> Mencegah akumulasi gas mudah terbakar di dalam gedung ruang kompresor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain penuh sistem flare dan scrubber kilang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Komitmen energi tahunan dan jadwal overhaul terencana</em>, subbab ini menjadi fondasi langsung untuk <em>Penentuan jumlah tingkat, clearance, dan beban batang</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai seal karet atau oli mineral sembarangan untuk gas oksigen murni (risiko ledakan hebat).</p>

  </details>

  <details>
  <summary><h3>B. Penentuan jumlah tingkat, clearance, dan beban batang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan kekuatan mekanik batang piston (rod load) aman dalam kondisi kompresi dan tarik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kekuatan mekanik batang piston (rod load) aman dalam kondisi kompresi dan tarik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Beban batang piston terdiri atas gaya tekanan gas $(P_d A_p - P_s A_p)$ ditambah gaya inersia massa bolak-balik.</li><li>Langkah analisis utama: hitung beban tekan dan tarik maksimum di seluruh kasus operasi.</li><li>Titik kendali dan verifikasi: pastikan pembalikan beban (load reversal) terjadi untuk pelumasan pin crosshead.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban batang piston terdiri atas gaya tekanan gas $(P_d A_p - P_s A_p)$ ditambah gaya inersia massa bolak-balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beban tekan dan tarik maksimum di seluruh kasus operasi; 2. Bandingkan terhadap batas maksimum katalog frame (API 618); 3. Pastikan pembalikan beban (load reversal) terjadi untuk pelumasan pin crosshead.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Piston berdiameter $d=0{,}25$ m ($A_p=0{,}0491\ \text{m}^2$) mengalami beda tekanan gas $\Delta P=15$ bar ($1{,}5\times 10^6$ Pa). Hitung gaya gas murni pada batang piston. <em>Kunci singkat:</em> $F = 0{,}0491 \times 1{,}5\times 10^6 \approx 73{,}6$ kN.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi torsi flywheel dan analisis getaran torsional crankshaft.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Spesifikasi gas, komposisi, dan bahaya ledakan/racun</em>, subbab ini menjadi fondasi langsung untuk <em>Pengendalian kapasitas bypass, clearance pocket, dan unloader</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan tekanan buang melampaui rating frame tanpa menghitung ulang batas rod load maksimum.</p>

  </details>

  <details>
  <summary><h3>C. Pengendalian kapasitas bypass, clearance pocket, dan unloader</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih metode penurunan kapasitas bertahap yang paling hemat energi pada piston.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode penurunan kapasitas bertahap yang paling hemat energi pada piston.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Unloader katup isap (menahan katup terbuka) atau clearance pocket menurunkan kapasitas jauh lebih hemat dibanding recycle/bypass penuh.</li><li>Langkah analisis utama: gunakan clearance pocket untuk penyesuaian bertahap kecil (mis. 75–100%).</li><li>Titik kendali dan verifikasi: gunakan bypass hanya untuk transisi start-up atau pengendalian halus terakhir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unloader katup isap (menahan katup terbuka) atau clearance pocket menurunkan kapasitas jauh lebih hemat dibanding recycle/bypass penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan clearance pocket untuk penyesuaian bertahap kecil (mis. 75–100%); 2. Gunakan valve unloader untuk langkah 0%, 50%, 100%; 3. Gunakan bypass hanya untuk transisi start-up atau pengendalian halus terakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompresor aksi ganda, membuka unloader penuh di satu sisi silinder (crank-end) menurunkan kapasitas nominal kira-kira menjadi berapa persen? <em>Kunci singkat:</em> Turun menjadi sekitar $50\%$ kapasitas (sisi head-end tetap bekerja normal).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem unloader stepless hidraulik berkecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penentuan jumlah tingkat, clearance, dan beban batang</em>, subbab ini menjadi fondasi langsung untuk <em>Sistem pelumasan silinder vs operasi kering (non-lubricated)</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kompresor gas proses berputar penuh dengan katup recycle terbuka lebar sepanjang waktu.</p>

  </details>

  <details>
  <summary><h3>D. Sistem pelumasan silinder vs operasi kering (non-lubricated)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih cincin piston PTFE berpelumas sendiri bila gas tidak boleh tercemar oli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih cincin piston PTFE berpelumas sendiri bila gas tidak boleh tercemar oli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kompresor kering memakai cincin piston dan rider ring berbahan PTFE berisi karbon/perunggu tanpa oli di silinder.</li><li>Langkah analisis utama: pantau keausan rider ring melalui drop indicator (pengukur penurunan posisi batang piston).</li><li>Titik kendali dan verifikasi: evaluasi umur pakai cincin kering (umumnya lebih pendek dari cincin berpelumas).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor kering memakai cincin piston dan rider ring berbahan PTFE berisi karbon/perunggu tanpa oli di silinder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau keausan rider ring melalui drop indicator (pengukur penurunan posisi batang piston); 2. Jaga gas masuk bersih dari debu dan tetesan cairan; 3. Evaluasi umur pakai cincin kering (umumnya lebih pendek dari cincin berpelumas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa posisi jatuh batang piston (rod drop) wajib diukur berkala pada kompresor piston kering? <em>Kunci singkat:</em> Mengukur seberapa tipis rider ring telah aus sebelum piston logam menyentuh dan menggores dinding silinder.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formulasi polimer PTFE tahan suhu ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengendalian kapasitas bypass, clearance pocket, dan unloader</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar inspeksi mekanik dan pengujian API 618</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda suara ketukan ringan piston atau debu PTFE hitam di filter buang.</p>

  </details>

  <details>
  <summary><h3>E. Daftar inspeksi mekanik dan pengujian API 618</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjalankan verifikasi kebocoran gas, vibrasi pipa, dan suhu tutup katup secara berkala.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan verifikasi kebocoran gas, vibrasi pipa, dan suhu tutup katup secara berkala.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Inspeksi harian meliputi suhu tiap tutup katup, tekanan oli frame, laju kebocoran vent packing, dan suhu air pendingin silinder.</li><li>Langkah analisis utama: gunakan detektor gas portabel di area packing dan flens.</li><li>Titik kendali dan verifikasi: catat tren tekanan tiap tingkat (naiknya tekanan antar-tingkat tanda katup tingkat berikutnya bocor!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi harian meliputi suhu tiap tutup katup, tekanan oli frame, laju kebocoran vent packing, dan suhu air pendingin silinder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan detektor gas portabel di area packing dan flens; 2. Bandingkan suhu tutup katup antar-silinder identik; 3. Catat tren tekanan tiap tingkat (naiknya tekanan antar-tingkat tanda katup tingkat berikutnya bocor!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompresor 2 tingkat, tekanan antar-tingkat tiba-tiba naik dari 4 bar menjadi 6 bar sementara tekanan buang akhir tetap 16 bar. Katup tingkat mana yang diduga bocor? <em>Kunci singkat:</em> Katup tingkat 2 (gagal memompa penuh sehingga gas menumpuk di antara tingkat 1 dan 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup inspeksi NDT retak magnetik crankshaft tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sistem pelumasan silinder vs operasi kering (non-lubricated)</em>, subbab ini menjadi fondasi langsung untuk <em>Refrigerated dryer vs desiccant dryer (titik embun)</em>. <em>Sumber:</em> API 618 (6th ed., 2024, <em>Reciprocating Compressors for Petroleum, Chemical, and Gas Industry Services</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu alarm suhu tinggi trip sebelum memeriksa perbedaan suhu antar-katup silinder.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sistem pengering, filter, dan manajemen kondensat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem pengering, filter, dan manajemen kondensat melalui rangkaian materi: Refrigerated dryer vs desiccant dryer (titik embun), Penataan filter partikulat, coalescing, dan karbon aktif, Estimasi volume air kondensat harian dari udara lembap, Zero-loss drain vs timer solenoid drain, Pemisahan oli dari kondensat ramah lingkungan.</p>

  <details>
  <summary><h3>A. Refrigerated dryer vs desiccant dryer (titik embun)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih teknologi pengering udara tekan berdasarkan kebutuhan titik embun tekanan (PDP).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teknologi pengering udara tekan berdasarkan kebutuhan titik embun tekanan (PDP).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Refrigerated dryer menurunkan PDP hingga $+3^\circ\text{C}$ (cukup untuk industri umum); desiccant dryer mencapai $-40^\circ\text{C}$ hingga $-70^\circ\text{C}$ (ruang dingin, farmasi, instrumentasi luar ruangan).</li><li>Langkah analisis utama: cek suhu terendah pipa udara pabrik (PDP wajib di bawah suhu pipa terdingin agar tak mengembun).</li><li>Titik kendali dan verifikasi: pilih tipe heated/blower-purge jika kapasitas besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Refrigerated dryer menurunkan PDP hingga $+3^\circ\text{C}$ (cukup untuk industri umum); desiccant dryer mencapai $-40^\circ\text{C}$ hingga $-70^\circ\text{C}$ (ruang dingin, farmasi, instrumentasi luar ruangan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek suhu terendah pipa udara pabrik (PDP wajib di bawah suhu pipa terdingin agar tak mengembun); 2. Evaluasi rugi udara purge pada desiccant heatless ($\sim 15$–$20\%$ FAD!); 3. Pilih tipe heated/blower-purge jika kapasitas besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor $10\ \text{m}^3/\text{menit}$ memakai desiccant dryer heatless yang memakan purge air $15\%$. Berapa kapasitas udara bersih yang tersisa untuk produksi? <em>Kunci singkat:</em> $8{,}5\ \text{m}^3/\text{menit}$ ($1{,}5\ \text{m}^3/\text{menit}$ terpakai untuk regenerasi pengering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan termodinamika siklus pendingin internal dryer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar inspeksi mekanik dan pengujian API 618</em>, subbab ini menjadi fondasi langsung untuk <em>Penataan filter partikulat, coalescing, dan karbon aktif</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang refrigerated dryer untuk pipa udara yang melewati ruang pendingin beku $-20^\circ\text{C}$ sehingga air membeku menyumbat pipa.</p>

  </details>

  <details>
  <summary><h3>B. Penataan filter partikulat, coalescing, dan karbon aktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun urutan filter yang benar agar elemen halus tidak cepat tersumbat oli atau air.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan filter yang benar agar elemen halus tidak cepat tersumbat oli atau air.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Urutan baku: Pra-filter partikulat kasar (5 mikron) → Coalescing sedang (1 mikron) → Dryer → Coalescing halus (0,01 mikron) → Karbon aktif (uap oli).</li><li>Langkah analisis utama: pasang filter sesuai arah panah aliran.</li><li>Titik kendali dan verifikasi: ganti elemen saat $\Delta P$ mencapai batas ($0{,}5$–$0{,}7$ bar) atau minimal setahun sekali.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan baku: Pra-filter partikulat kasar (5 mikron) → Coalescing sedang (1 mikron) → Dryer → Coalescing halus (0,01 mikron) → Karbon aktif (uap oli).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang filter sesuai arah panah aliran; 2. Pastikan indikator $\Delta P$ berfungsi di setiap rumah filter; 3. Ganti elemen saat $\Delta P$ mencapai batas ($0{,}5$–$0{,}7$ bar) atau minimal setahun sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa elemen filter karbon aktif wajib dipasang paling akhir (setelah filter coalescing oli cair)? <em>Kunci singkat:</em> Karbon aktif hanya menyerap uap oli; jika terkena tetesan oli cair langsung, porinya langsung jenuh dalam hitungan jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji laboratorium kadar uap hidrokarbon udara.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Refrigerated dryer vs desiccant dryer (titik embun)</em>, subbab ini menjadi fondasi langsung untuk <em>Estimasi volume air kondensat harian dari udara lembap</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang filter udara halus secara terbalik arah aliran sehingga media filter robek terlepas ke mesin.</p>

  </details>

  <details>
  <summary><h3>C. Estimasi volume air kondensat harian dari udara lembap</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kapasitas drain valve dan oil-water separator untuk iklim tropis lembap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas drain valve dan oil-water separator untuk iklim tropis lembap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Udara tropis $32^\circ\text{C}$ RH $80\%$ mengandung sekitar $27$ gram uap air per $\text{m}^3$ udara bebas.</li><li>Langkah analisis utama: hitung total volume udara bebas yang dikompresi per hari ($Q_{\text{FAD}} \times 60 \times t_{\text{jam}}$).</li><li>Titik kendali dan verifikasi: size kapasitas oil-water separator sesuai volume kondensat + margin $30\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Udara tropis $32^\circ\text{C}$ RH $80\%$ mengandung sekitar $27$ gram uap air per $\text{m}^3$ udara bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total volume udara bebas yang dikompresi per hari ($Q_{\text{FAD}} \times 60 \times t_{\text{jam}}$); 2. Kurangi sisa uap air pada titik embun dryer; 3. Size kapasitas oil-water separator sesuai volume kondensat + margin $30\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memproses $10\ \text{m}^3/\text{menit}$ udara ($32^\circ\text{C}$, RH $80\%$, $\sim 27\ \text{g/m}^3$) selama 10 jam/hari ($6.000\ \text{m}^3$/hari) dengan sisa uap keluar dryer $\sim 6\ \text{g/m}^3$. Hitung volume air kondensat harian. <em>Kunci singkat:</em> $6.000 \times (27 - 6) = 126.000$ g $\approx 126$ L air/hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel psikrometri udara basah lengkap (dibahas pada Buku 53).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penataan filter partikulat, coalescing, dan karbon aktif</em>, subbab ini menjadi fondasi langsung untuk <em>Zero-loss drain vs timer solenoid drain</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai drain tipe timer manual yang terus membuang udara tekan mahal meski tidak ada air.</p>

  </details>

  <details>
  <summary><h3>D. Zero-loss drain vs timer solenoid drain</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghemat energi udara tekan dengan membuang air hanya saat sensor level mendeteksi penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghemat energi udara tekan dengan membuang air hanya saat sensor level mendeteksi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Timer drain membuka periodik tetap sehingga sering membuang udara tekan berharga; zero-loss drain memakai sensor kapasitif yang menutup tepat sebelum udara lolos.</li><li>Langkah analisis utama: hitung jumlah titik drain di tangki, cooler, filter, dan dryer.</li><li>Titik kendali dan verifikasi: lakukan uji tombol test bulanan untuk memastikan tidak macet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Timer drain membuka periodik tetap sehingga sering membuang udara tekan berharga; zero-loss drain memakai sensor kapasitif yang menutup tepat sebelum udara lolos.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah titik drain di tangki, cooler, filter, dan dryer; 2. Ganti timer drain boros menjadi zero-loss drain elektronik pada unit utama; 3. Lakukan uji tombol test bulanan untuk memastikan tidak macet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ruang kompresor memiliki 10 titik timer drain yang tiap hari total membuang udara setara $2{,}0$ kW kontinu ($16.000$ kWh/thn, Rp1.500/kWh). Berapa penghematan per tahun dengan beralih ke zero-loss drain? <em>Kunci singkat:</em> Rp24.000.000/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian listrik internal sensor kapasitif drain.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Estimasi volume air kondensat harian dari udara lembap</em>, subbab ini menjadi fondasi langsung untuk <em>Pemisahan oli dari kondensat ramah lingkungan</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan saluran kondensat tersumbat lumpur oli hingga air meluap masuk ke jaringan udara.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan oli dari kondensat ramah lingkungan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memenuhi baku mutu pembuangan air limbah dengan memisahkan emulsi oli kompresor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memenuhi baku mutu pembuangan air limbah dengan memisahkan emulsi oli kompresor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kondensat kompresor berpelumas mengandung emulsi oli yang wajib diproses lewat oil-water separator hingga kadar oli $<10$–$20$ ppm sebelum dibuang.</li><li>Langkah analisis utama: arahkan seluruh pipa drain bertekanan ke tangki depressurisasi oil-water separator.</li><li>Titik kendali dan verifikasi: uji kekeruhan air buang memakai botol sampel referensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondensat kompresor berpelumas mengandung emulsi oli yang wajib diproses lewat oil-water separator hingga kadar oli $<10$–$20$ ppm sebelum dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arahkan seluruh pipa drain bertekanan ke tangki depressurisasi oil-water separator; 2. Ganti kartrid karbon/polipropilena separator secara berkala; 3. Uji kekeruhan air buang memakai botol sampel referensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pipa drain langsung dari 8 bar tidak boleh menyembur kencang langsung ke kolam filter gravitasi oil-water separator? <em>Kunci singkat:</em> Semburan berkecepatan tinggi mengaduk air dan oli menjadi emulsi stabil yang sulit dipisahkan gravitasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instalasi pengolahan air limbah industri (IPAL) penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Zero-loss drain vs timer solenoid drain</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar periksa instalasi ruang dan start-up perdana</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang kondensat oli kompresor langsung ke parit umum melanggar regulasi lingkungan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Commissioning, uji ISO 1217, dan perawatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Commissioning, uji ISO 1217, dan perawatan melalui rangkaian materi: Daftar periksa instalasi ruang dan start-up perdana, Verifikasi daya dan kapasitas uji penerimaan ISO 1217, Pengukuran baseline suhu, getaran, dan tingkat kebisingan, Jadwal perawatan preventif berbasis jam kerja, Audit berkala kebocoran dan drop tekanan seluruh pabrik, Penyusunan kartu aset, riwayat gangguan, dan stok kritis.</p>

  <details>
  <summary><h3>A. Daftar periksa instalasi ruang dan start-up perdana</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi ruang bebas servis, arah putaran, ventilasi, dan keamanan PSV sebelum operasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ruang bebas servis, arah putaran, ventilasi, dan keamanan PSV sebelum operasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Checklist awal memastikan tidak ada sumbat transportasi tertinggal, katup isolasi terbuka, baut pondasi kencang, dan grounding terpasang.</li><li>Langkah analisis utama: periksa level oli dan lepaskan pengaman pengiriman airend/frame.</li><li>Titik kendali dan verifikasi: nyalakan tanpa beban beberapa menit sambil memeriksa tidak ada bunyi atau bocor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist awal memastikan tidak ada sumbat transportasi tertinggal, katup isolasi terbuka, baut pondasi kencang, dan grounding terpasang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa level oli dan lepaskan pengaman pengiriman airend/frame; 2. Lakukan uji putaran sesaat (jog test) untuk memastikan arah putar sesuai panah; 3. Nyalakan tanpa beban beberapa menit sambil memeriksa tidak ada bunyi atau bocor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor screw berputar terbalik selama 30 detik saat commissioning tanpa dicek arah fasanya. Apa risiko utamanya? <em>Kunci singkat:</em> Pompa oli/tekanan internal gagal terbentuk sehingga rotor mengalami kontak kering dan aus parah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian isolasi motor listrik (dibahas di Buku 45).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemisahan oli dari kondensat ramah lingkungan</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi daya dan kapasitas uji penerimaan ISO 1217</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menekan start otomatis penuh tanpa mengecek arah fasa RST listrik terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi daya dan kapasitas uji penerimaan ISO 1217</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan unit baru memenuhi janji efisiensi dan FAD pabrikan pada batas toleransi standar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan unit baru memenuhi janji efisiensi dan FAD pabrikan pada batas toleransi standar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: ISO 1217 menetapkan toleransi deviasi daya spesifik dan FAD (umumnya $\pm 4$–$7\%$ tergantung kelas ukuran kompresor).</li><li>Langkah analisis utama: catat suhu, kelembapan, dan tekanan atmosfer ruang uji.</li><li>Titik kendali dan verifikasi: konversi hasil ke kondisi referensi standar untuk dibandingkan terhadap lembar data.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISO 1217 menetapkan toleransi deviasi daya spesifik dan FAD (umumnya $\pm 4$–$7\%$ tergantung kelas ukuran kompresor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat suhu, kelembapan, dan tekanan atmosfer ruang uji; 2. Ukur daya listrik total paket (wire-to-air) dan aliran keluaran; 3. Konversi hasil ke kondisi referensi standar untuk dibandingkan terhadap lembar data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lembar data menjanjikan FAD $10{,}0\ \text{m}^3/\text{menit}$ pada daya $65$ kW. Uji lapangan terkoreksi menunjukkan FAD $9{,}3\ \text{m}^3/\text{menit}$ ($-7\%$) dan daya $69$ kW ($+6{,}2\%$). Apa langkah tindak lanjut? <em>Kunci singkat:</em> Laporkan deviasi resmi ke vendor untuk inspeksi kalibrasi/garansi karena daya spesifik memburuk $>14\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ketidakpastian instrumen ukur ASME PTC 10.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar periksa instalasi ruang dan start-up perdana</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran baseline suhu, getaran, dan tingkat kebisingan</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima serah terima kompresor baru tanpa mencatat data baseline FAD dan daya spesifik.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran baseline suhu, getaran, dan tingkat kebisingan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merekam kondisi awal sehat sebagai acuan pemeliharaan prediktif tahun-tahun berikutnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekam kondisi awal sehat sebagai acuan pemeliharaan prediktif tahun-tahun berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Baseline meliputi suhu airend/discharge, suhu oli, $\Delta P$ separator, arus tiga fasa, getaran RMS, dan tekanan oli.</li><li>Langkah analisis utama: operasikan unit minimal 1 jam pada beban penuh hingga suhu stabil.</li><li>Titik kendali dan verifikasi: simpan laporan hasil analisis oli awal setelah 500 jam pertama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baseline meliputi suhu airend/discharge, suhu oli, $\Delta P$ separator, arus tiga fasa, getaran RMS, dan tekanan oli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Operasikan unit minimal 1 jam pada beban penuh hingga suhu stabil; 2. Catat seluruh pembacaan di log aset digital; 3. Simpan laporan hasil analisis oli awal setelah 500 jam pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pengambilan sampel oli awal pada 500 jam pertama unit baru sangat bermanfaat? <em>Kunci singkat:</em> Mengidentifikasi adanya sisa partikel perakitan atau kontaminasi awal sebelum merusak bantalan presisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi ulang sensor suhu controller PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi daya dan kapasitas uji penerimaan ISO 1217</em>, subbab ini menjadi fondasi langsung untuk <em>Jadwal perawatan preventif berbasis jam kerja</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang buku manual commissioning setelah instalasi selesai.</p>

  </details>

  <details>
  <summary><h3>D. Jadwal perawatan preventif berbasis jam kerja</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun interval ganti filter udara, filter oli, separator, oli, dan overhaul airend.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun interval ganti filter udara, filter oli, separator, oli, dan overhaul airend.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Interval tipikal screw: filter udara/oli tiap $2.000$–$4.000$ jam; separator tiap $4.000$–$8.000$ jam; oli sintetik tiap $4.000$–$8.000$ jam; bantalan airend tiap $30.000$–$40.000$ jam.</li><li>Langkah analisis utama: sesuaikan interval lebih pendek untuk lingkungan panas atau berdebu berat.</li><li>Titik kendali dan verifikasi: gunakan suku cadang filter asli/setara berperingkat jatuh tekan rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval tipikal screw: filter udara/oli tiap $2.000$–$4.000$ jam; separator tiap $4.000$–$8.000$ jam; oli sintetik tiap $4.000$–$8.000$ jam; bantalan airend tiap $30.000$–$40.000$ jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sesuaikan interval lebih pendek untuk lingkungan panas atau berdebu berat; 2. Catat jam operasi kumulatif dan jam load; 3. Gunakan suku cadang filter asli/setara berperingkat jatuh tekan rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor beroperasi di pabrik semen berdebu berat. Jika interval normal filter udara adalah 4.000 jam, langkah perawatan mana yang paling tepat? <em>Kunci singkat:</em> Periksa $\Delta P$ filter mingguan dan perpendek jadwal penggantian sesuai kondisi nyata (mis. tiap 1.000–1.500 jam).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen stok gudang ERP perusahaan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran baseline suhu, getaran, dan tingkat kebisingan</em>, subbab ini menjadi fondasi langsung untuk <em>Audit berkala kebocoran dan drop tekanan seluruh pabrik</em>. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda penggantian oil separator hingga pecah demi menghemat biaya suku cadang kecil.</p>

  </details>

  <details>
  <summary><h3>E. Audit berkala kebocoran dan drop tekanan seluruh pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga efisiensi energi pasca-commissioning tetap optimal sepanjang umur aset.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga efisiensi energi pasca-commissioning tetap optimal sepanjang umur aset.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Jaringan udara tekan cenderung mengalami penambahan titik bocor sekitar $5$–$10\%$ per tahun bila tidak diaudit rutin.</li><li>Langkah analisis utama: jadwalkan survei ultrasonik kebocoran setiap 6 bulan saat pabrik sepi.</li><li>Titik kendali dan verifikasi: verifikasi kembali $\Delta P$ di seluruh filter pengering dan pipa utama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan udara tekan cenderung mengalami penambahan titik bocor sekitar $5$–$10\%$ per tahun bila tidak diaudit rutin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jadwalkan survei ultrasonik kebocoran setiap 6 bulan saat pabrik sepi; 2. Catat dan tutup seluruh titik bocor bertag; 3. Verifikasi kembali $\Delta P$ di seluruh filter pengering dan pipa utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jaringan yang awalnya rapat kembali bocor $10\%$ kapasitas tiap tahun pada kompresor 75 kW, berapa biaya ekstra tahunan yang menumpuk pada tahun pertama saja (7.000 jam, Rp1.500/kWh)? <em>Kunci singkat:</em> $7{,}5 \times 7.000 \times 1.500 =$ Rp78.750.000/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ulang layout pipa mesin baru.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Jadwal perawatan preventif berbasis jam kerja</em>, subbab ini menjadi fondasi langsung untuk <em>Penyusunan kartu aset, riwayat gangguan, dan stok kritis</em>. <em>Sumber:</em> ISO 1217:2009/Amd 1:2016 (<em>Displacement compressors — Acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan perbaikan kompresor di ruang mesin sambil membiarkan kebocoran di lantai produksi.</p>

  </details>

  <details>
  <summary><h3>F. Penyusunan kartu aset, riwayat gangguan, dan stok kritis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan teknisi shift mampu memulihkan gangguan kompresor secara cepat dan aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan teknisi shift mampu memulihkan gangguan kompresor secara cepat dan aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Stok kritis mencakup filter udara, filter oli, oil separator, oli cadangan, kit katup termostatik, dan sensor suhu/tekanan.</li><li>Langkah analisis utama: simpan spesifikasi lengkap kode filter, jenis oli, tekanan kerja, dan diagram kelistrikan di pintu panel.</li><li>Titik kendali dan verifikasi: tinjau ketersediaan kompresor cadangan sebelum overhaul besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stok kritis mencakup filter udara, filter oli, oil separator, oli cadangan, kit katup termostatik, dan sensor suhu/tekanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan spesifikasi lengkap kode filter, jenis oli, tekanan kerja, dan diagram kelistrikan di pintu panel; 2. Catat setiap alarm trip dan perbaikan ke kartu aset; 3. Tinjau ketersediaan kompresor cadangan sebelum overhaul besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa mencantumkan merek dan jenis oli sintetik (PAO vs ester vs mineral) secara permanen di bodi tangki sangat krusial? <em>Kunci singkat:</em> Mencampur dua oli kompresor berbeda bahan dasar dapat memicu pembentukan gel/lumpur yang langsung menyumbat oil cooler dan merusak airend.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit finansial penyusutan aset mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Audit berkala kebocoran dan drop tekanan seluruh pabrik</em> sebagai panduan aplikasi lapangan. <em>Sumber:</em> API 619 (5th ed., R2024, <em>Rotary-Type Positive-Displacement Compressors</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan oli kompresor terbuka di udara lembap hingga menyerap uap air sebelum digunakan.</p>

  </details>

</details>
