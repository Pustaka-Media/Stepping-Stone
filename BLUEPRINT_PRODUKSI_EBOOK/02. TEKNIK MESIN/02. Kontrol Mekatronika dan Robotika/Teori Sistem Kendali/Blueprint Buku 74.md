<h1>Blueprint Buku 74: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</h1>

<p><strong>Batas Cakupan:</strong> Buku 74 membahas teori praktis dan implementasi lapangan kontroler PID: aksi Proporsional (P), Integral (I), dan Derivatif (D), bentuk paralel vs standar/seri, offset keadaan tunak, metode penalaan klasik dan modern (Ziegler-Nichols open/closed-loop, Cohen-Coon, SIMC/IMC, relay autotuning), mitigasi implementasi nyata (integrator windup & anti-windup, filter derivatif orde-1, derivative-on-measurement, bumpless transfer manual-auto, deadband), diskretisasi PID pada mikrokontroler (Euler/Tustin, velocity form), serta dua studi kasus (pengendali suhu pemanas dan pengendali kecepatan motor DC). Tidak membahas analisis penuh domain frekuensi Bode/Nyquist (Buku 73), kontrol optimal LQR/MPC, atau perancangan PLC/SCADA pabrik (Buku 13-24).</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>Åström, K. J., & Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (ed. ke-2). Princeton University Press. ISBN <code>978-0-691-19398-4</code>. https://books.google.com/books/about/Feedback_Systems.html?hl=id&id=l50DEAAAQBAJ</li>
  <li>Ogata, K. (2010). <em>Modern Control Engineering</em> (ed. ke-5). Pearson. ISBN <code>978-0-13-615673-4</code>. https://www.pearson.com/en-us/subject-catalog/p/modern-control-engineering/P200000003521/9780136156734</li>
  <li>Nise, N. S. (2019). <em>Control Systems Engineering</em> (ed. ke-8). John Wiley & Sons. ISBN <code>978-1-119-47422-7</code>. https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/control-systems-engineering-8th-edition-p-9781119474227</li>
</ol>

<h2>Daftar Bab Buku 74</h2>

<details>
<summary><h2>Bab 1: Anatomi Kontroler PID dan Tanda Umpan Balik</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Anatomi Kontroler PID dan Tanda Umpan Balik: Memetakan empat sinyal dasar pada lup umpan balik negatif sebelum menyusun persamaan PID hingga Menentukan kombinasi suku paling sederhana yang sudah cukup memenuhi kebutuhan mesin tanpa menambah kerumitan tak perlu.</p>
<details>
<summary><h3>A. Pengertian error, setpoint, process variable, dan output kendali</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Memetakan empat sinyal dasar pada lup umpan balik negatif sebelum menyusun persamaan PID. Batas: Tidak membahas arsitektur kaskade multi-lup (dibahas di Bab 12.A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan empat sinyal dasar pada lup umpan balik negatif sebelum menyusun persamaan PID.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran setpoint ($r$ atau $SP$), process variable ($y$ atau $PV$), dan sinyal kendali ($u$ atau $CO$)</li>
    <li>Definisi error standar: $e(t) = r(t) - y(t)$</li>
    <li>Arti kontrol aksi-langsung (direct acting) vs aksi-terbalik (reverse acting)</li>
    <li>Risiko fatal jika tanda umpan balik terbalik (runaway)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontroler PID membaca selisih antara target ($SP$) dan pengukuran aktual ($PV$), lalu menghitung perintah aktuator ($CO$) agar selisih tersebut mengecil menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$e(t) = SP(t) - PV(t)$. Reverse-acting (pemanas): $e > 0 \Rightarrow u$ naik. Direct-acting (pendingin): $u$ naik saat $PV > SP$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tungku $SP = 80\,^\circ$C dan suhu aktual $PV = 72\,^\circ$C, error bernilai $e = +8\,^\circ$C sehingga pemanas harus menambah daya. Latihan: bila ruang ber-AC sedang bersuhu $28\,^\circ$C dengan target $22\,^\circ$C, apakah error positif atau negatif dan ke mana arah output kompresor? Jawaban: $e = -6\,^\circ$C, dan pendingin wajib menambah daya (direct-acting).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur kaskade multi-lup (dibahas di Bab 12.A).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh Bab 2 hingga Bab 18. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda error pada sistem pendingin sehingga suhu ruangan justru makin panas.</p>
</details>
<details>
<summary><h3>B. Tiga bentuk persamaan PID: paralel, standar (ISA), dan seri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Mengonversi parameter antara bentuk paralel ($K_p, K_i, K_d$) dan bentuk ISA ($K_p, T_i, T_d$) tanpa salah satuan. Batas: Tidak membahas rumus konversi seri ke paralel ketika $T_i < 4 T_d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi parameter antara bentuk paralel ($K_p, K_i, K_d$) dan bentuk ISA ($K_p, T_i, T_d$) tanpa salah satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk paralel: $u = K_p e + K_i \int e\,dt + K_d \dot{e}$</li>
    <li>Bentuk standar/ISA: $u = K_p \big(e + \frac{1}{T_i}\int e\,dt + T_d \dot{e}\big)$</li>
    <li>Bentuk seri (interacting): umum di instrumen PLC lama</li>
    <li>Satuan waktu integral $T_i$ (detik) dan waktu derivatif $T_d$ (detik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun secara matematis dapat diubah satu sama lain, bentuk paralel lebih mudah diprogram di kode C/Python sedangkan bentuk ISA lebih intuitif karena $K_p$ menskalakan ketiga aksi serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi paralel $\leftrightarrow$ ISA: $K_i = K_p / T_i$ dan $K_d = K_p \cdot T_d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontroler ISA dengan $K_p = 2,0$, $T_i = 4,0$ s, dan $T_d = 0,5$ s setara bentuk paralel dengan $K_p = 2,0$, $K_i = 2,0/4,0 = 0,5\,\text{s}^{-1}$, dan $K_d = 2,0 \times 0,5 = 1,0$ s. Latihan: jika pada sebuah PLC tertulis <code>Ti = 0</code> untuk mematikan integral, bagaimana mematikannya di bentuk paralel? Jawaban: set <code>Ki = 0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus konversi seri ke paralel ketika $T_i < 4 T_d$.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dikuasai saat membaca tabel penalaan Bab 6-7. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka $T_i$ (detik) langsung ke variabel $K_i$ pada rumus bentuk paralel.</p>
</details>
<details>
<summary><h3>C. Normalisasi rentang fisik, persentase (%), dan satuan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Menghindari pergeseran penguatan tak sengaja akibat mencampur satuan Celsius, kode ADC, dan duty cycle PWM. Batas: Tidak membahas kalibrasi sensor (sudah di Buku 61 Bab 12.E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari pergeseran penguatan tak sengaja akibat mencampur satuan Celsius, kode ADC, dan duty cycle PWM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skalakan $SP$ dan $PV$ dalam satuan fisik yang sama (°C, RPM, mm)</li>
    <li>Keluaran $CO$ dalam rentang standar $0\text{--}100\%$ atau $-100\text{--}+100\%$</li>
    <li>Pengaruh perubahan rentang sensor terhadap nilai efektif $K_p$</li>
    <li>Keuntungan menaruh batas saturasi $[u_{\text{min}}, u_{\text{maks}}]$ eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai numerik $K_p = 2$ pada pembacaan ADC mentah ($0\text{--}4095$) memiliki kekuatan jauh berbeda dibanding $K_p = 2$ pada satuan persen ($0\text{--}100\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi: $e_{\%} = \frac{SP - PV}{\text{Span}_{\text{PV}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor suhu $0\text{--}200\,^\circ$C memiliki span $200\,^\circ$C; selisih $10\,^\circ$C setara $e_{\%} = 5\%$. Dengan $K_p = 4$ (% per %), keluaran proporsional bertambah $20\%$. Latihan: apa yang terjadi bila sensor diganti dari 10-bit (1024) ke 12-bit (4096) tetapi PID memakai angka mentah ADC? Jawaban: penguatan efektif melonjak $4$ kali lipat sehingga sistem berisiko berosilasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi sensor (sudah di Buku 61 Bab 12.E).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah skala pada studi kasus Bab 14-15. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah resolusi ADC atau satuan suhu (°C ke °F) tanpa menyesuaikan nilai penguatan $K_p, K_i, K_d$.</p>
</details>
<details>
<summary><h3>D. Peran bias / feedforward $u_0$ pada titik kerja nominal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Memahami mengapa keluaran proporsional membutuhkan nilai dasar $u_0$ agar aktuator tidak mulai dari nol saat error nol. Batas: Tidak membahas model feedforward invers penuh (dibahas di Bab 12.B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa keluaran proporsional membutuhkan nilai dasar $u_0$ agar aktuator tidak mulai dari nol saat error nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan P dengan bias: $u(t) = u_0 + K_p e(t)$</li>
    <li>Arti fisik $u_0$: daya pemanas atau throttle yang menahan plant tepat di setpoint</li>
    <li>Dampak tidak adanya $u_0$ pada kontroler P murni (offset permanen)</li>
    <li>Pengenalan singkat kombinasi feedforward + PID</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bias $u_0$ adalah nilai output kondisi tunak yang dibutuhkan untuk melawan kehilangan panas, gravitasi, atau beban tetap saat error tepat bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanpa integral, saat $e = 0$, keluaran $u$ hanya sama dengan $u_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tungku membutuhkan daya $35\%$ agar stabil di $100\,^\circ$C. Menetapkan $u_0 = 35\%$ membuat kontroler P bekerja simetris di sekitar daya $35\%$ alih-alih turun ke $0\%$ tiap kali suhu menyentuh target. Latihan: mengapa kontroler PI secara otomatis menghilangkan keharusan menebak $u_0$ secara persis? Jawaban: karena suku integral akan menaikkan atau menurunkan nilainya sendiri sampai tepat sama dengan $u_0$ yang dibutuhkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model feedforward invers penuh (dibahas di Bab 12.B).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep offset Bab 2.B. Rujukan: Ogata (2010), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan kontroler P murni tanpa bias mampu menahan suhu $100\,^\circ$C dengan error $0,0\,^\circ$C.</p>
</details>
<details>
<summary><h3>E. Kriteria mutu respons kendali: rise time, overshoot, dan settling</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Menetapkan indikator kuantitatif terukur untuk menilai apakah hasil penalaan PID sudah baik atau belum. Batas: Tidak membahas rumus margin frekuensi GM/PM (fokus Buku 73).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan indikator kuantitatif terukur untuk menilai apakah hasil penalaan PID sudah baik atau belum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rise time ($t_r$): kecepatan mencapai target (10-90% atau 0-100%)</li>
    <li>Percent overshoot ($\%OS$): lonjakan puncak melampaui setpoint</li>
    <li>Settling time ($t_s$): waktu hingga keluaran diam di pita $\pm 2\%$ atau $\pm 5\%$</li>
    <li>Indeks kesalahan integral: IAE, ISE, dan ITAE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menilai penalaan PID hanya dari 'kelihatannya bagus' tidak cukup; metrik domain waktu dan indeks integral memungkinkan perbandingan objektif antar dua set parameter PID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{IAE} = \int_0^\infty |e(t)|\,dt$; $\text{ITAE} = \int_0^\infty t |e(t)|\,dt$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setpoint naik dari $0$ ke $100$ RPM, respons memuncak di $108$ RPM lalu tenang di $98\text{--}102$ RPM pada $1,2$ s; maka $\%OS = 8\%$ dan $t_s (2\%) = 1,2$ s. Latihan: indeks mana yang paling menghukum osilasi kecil yang berlangsung sangat lama? Jawaban: ITAE karena mengalikan besar error dengan waktu $t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus margin frekuensi GM/PM (fokus Buku 73).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengevaluasi hasil penalaan Bab 6-8. Rujukan: Nise (2019), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih parameter yang sedikit lebih cepat tetapi memperburuk keausan mekanis akibat overshoot besar dan dering berkepanjangan.</p>
</details>
<details>
<summary><h3>F. Perbandingan P, PI, PD, dan PID pada satu bagan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Menentukan kombinasi suku paling sederhana yang sudah cukup memenuhi kebutuhan mesin tanpa menambah kerumitan tak perlu. Batas: Tidak membahas kontrol adaptif atau fuzzy logic.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kombinasi suku paling sederhana yang sudah cukup memenuhi kebutuhan mesin tanpa menambah kerumitan tak perlu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P: cepat dan sangat sederhana, tetapi ada offset tunak</li>
    <li>PI: paling umum di industri (75-85% loop), menghapus offset tanpa peka noise</li>
    <li>PD: sangat cocok untuk posisi motor/servo yang sudah punya integrator alami</li>
    <li>PID: untuk plant lambat orde tinggi (termal) yang butuh cepat dan nol offset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip terbaik dalam rekayasa kendali adalah memakai suku paling sedikit yang memenuhi spesifikasi: jangan aktifkan suku D pada sensor bising bila PI sudah cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih: aliran/level/suhu bising $\rightarrow$ PI; posisi motor DC $\rightarrow$ PD (atau PID ringan); tungku lambat bebas noise $\rightarrow$ PID.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: loop kendali aliran air berisik turbulensi sebaiknya memakai kontroler PI karena suku D justru akan memperkuat getaran acak pada katup. Latihan: mengapa kontroler P/PD saja sering sudah cukup tanpa suku I untuk kendali posisi motor servo? Jawaban: karena motor posisi sudah memiliki integrator alami $1/s$ (selama tidak ada torsi gravitasi/beban tetap).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol adaptif atau fuzzy logic.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan seluruh Buku 74. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengaktifkan ketiga suku P, I, dan D secara default pada setiap loop.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Aksi Proporsional (P) dan Offset Keadaan Tunak</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Aksi Proporsional (P) dan Offset Keadaan Tunak: Memahami hubungan langsung antara besarnya penguatan $K_p$ dengan kecepatan reaksi dan kecenderungan berosilasi hingga Mengenali situasi praktis di mana kesederhanaan kontroler P lebih unggul daripada menambahkan I dan D.</p>
<details>
<summary><h3>A. Prinsip kerja aksi proporsional $u_P = K_p e(t)$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Memahami hubungan langsung antara besarnya penguatan $K_p$ dengan kecepatan reaksi dan kecenderungan berosilasi. Batas: Tidak membahas penalaan $K_u$ (Bab 6.B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami hubungan langsung antara besarnya penguatan $K_p$ dengan kecepatan reaksi dan kecenderungan berosilasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi seketika sebanding dengan besar error saat ini</li>
    <li>Pengertian pita proporsional ($PB = 100\% / K_p$)</li>
    <li>Efek menaikkan $K_p$: rise time lebih cepat, offset mengecil, risiko osilasi naik</li>
    <li>Batas atas $K_p$ akibat saturasi aktuator dan margin fasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan proporsional $K_p$ bertindak seperti pegas virtual: makin besar error, makin kuat dorongan pengembalian ke target. Pada instrumen proses, istilah pita proporsional ($PB$) sering dipakai sebagai kebalikan $K_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$PB(\%) = 100 / K_p$ (saat $K_p$ dalam satuan %/%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $K_p = 4$ setara pita proporsional $PB = 25\%$, artinya error sebesar $25\%$ sudah mendorong keluaran aktuator penuh $100\%$. Latihan: bila $PB = 50\%$, berapa nilai $K_p$ ekuivalennya? Jawaban: $K_p = 100 / 50 = 2,0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalaan $K_u$ (Bab 6.B).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi blok dasar PI dan PID pada Bab 3-4. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $PB$ besar berarti aksi kontrol lebih agresif (padahal sebaliknya: $PB$ kecil = $K_p$ besar = agresif).</p>
</details>
<details>
<summary><h3>B. Mengapa kontroler P murni selalu menyisakan offset tunak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Membuktikan secara aljabar bahwa pada plant Tipe 0, error tidak dapat menjadi nol selama keluaran dibutuhkan bukan nol. Batas: Tidak membahas plant ber-integrator (Tipe 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa pada plant Tipe 0, error tidak dapat menjadi nol selama keluaran dibutuhkan bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk plant $P(s) = K / (\tau s + 1)$, penguatan DC lup terbuka adalah $K_p K$</li>
    <li>Rumus kesalahan tunak: $e_{ss} = r_0 / (1 + K_p K)$</li>
    <li>Semakin besar $K_p$, semakin kecil offset tetapi tidak pernah tepat nol</li>
    <li>Alasan gangguan beban konstan juga memicu offset permanen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Offset (droop) adalah selisih tetap antara target dan keluaran aktual ketika sistem sudah tenang; hal ini tak terelakkan pada kontroler P murni tanpa bias sempurna karena dibutuhkan error tak nol agar $K_p e$ sanggup menyuplai daya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y_{\text{ss}} = \frac{K_p K}{1 + K_p K} r_0$; $e_{\text{ss}} = \frac{1}{1 + K_p K} r_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plant $K = 2$ dikendalikan P murni dengan $K_p = 4$ diberi target $r_0 = 100$; maka keluaran berhenti di $8/9 \times 100 = 88,89$ dengan offset tetap $11,11$. Menaikkan $K_p$ ke $19$ mengecilkan offset ke $1/39 \times 100 \approx 2,56$. Latihan: berapa nilai $K_p$ agar offset turun menjadi tepat $1\%$ pada plant $K = 2$? Jawaban: $1 + 2K_p = 100 \Rightarrow K_p = 49,5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plant ber-integrator (Tipe 1).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung penambahan suku integral pada Bab 3. Rujukan: Ogata (2010), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan $K_p$ demi menghapus 100% offset hingga mesin mulai bergetar dan tidak stabil.</p>
</details>
<details>
<summary><h3>C. Dampak penguatan P terhadap respons undak plant orde-2</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Melihat bagaimana $K_p$ menggeser rasio redaman $\zeta$ dan frekuensi alami lup tertutup pada beban mekanis. Batas: Tidak membahas nonlinieritas gesekan statis (stiction).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat bagaimana $K_p$ menggeser rasio redaman $\zeta$ dan frekuensi alami lup tertutup pada beban mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaikkan $K_p$ memperbesar $\omega_{n,\text{cl}}$ (respons lebih cepat)</li>
    <li>Menaikkan $K_p$ memperkecil $\zeta_{\text{cl}}$ (overshoot makin besar)</li>
    <li>Pengaitan antara konstanta kekakuan pegas virtual dan $K_p$</li>
    <li>Titik kompromi ideal sebelum mulai butuh redaman D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem massa-pegas-peredam atau motor posisi, aksi P menambah kekakuan tanpa menambah peredaman sehingga menaikkan $K_p$ selalu memperbesar kecenderungan memantul (overshoot).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $P(s) = \frac{1}{J s^2 + b s}$: polinomial lup tertutup $J s^2 + b s + K_p = 0 \Rightarrow \omega_n = \sqrt{K_p/J}$ dan $\zeta = \frac{b}{2\sqrt{J K_p}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor dengan $J = 0,01$, $b = 0,2$ diberi $K_p = 1$ memiliki $\omega_n = 10$ rad/s dan $\zeta = 1,0$ (critically damped). Jika $K_p$ dinaikkan ke $4$, $\omega_n = 20$ rad/s namun $\zeta$ turun menjadi $0,5$ (overshoot $\approx 16,3\%$). Latihan: apa yang harus dilakukan jika ingin tetap $\omega_n = 20$ rad/s tetapi $\zeta = 1,0$? Jawaban: tambahkan suku derivatif $K_d$ untuk menaikkan redaman efektif $b_{\text{eff}} = b + K_d$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nonlinieritas gesekan statis (stiction).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi redaman virtual pada Bab 4. Rujukan: Nise (2019), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan penaikan $K_p$ saja mampu membuat motor lebih cepat sekaligus mengurangi overshoot.</p>
</details>
<details>
<summary><h3>D. Penguatan proporsional tinggi dan saturasi aktuator</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Menghitung batas nilai error di mana keluaran proporsional langsung mentok ke 100%. Batas: Tidak membahas kontrol time-optimal bang-bang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas nilai error di mana keluaran proporsional langsung mentok ke 100%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi zona linier $|e| \le u_{\text{maks}} / K_p$</li>
    <li>Perilaku kontroler saat di luar zona linier (mirip bang-bang/on-off)</li>
    <li>Dampak lonjakan arus puncak saat setpoint melompat mendadak</li>
    <li>Pencegahan dengan setpoint ramping (rate limiter)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila error melampaui $u_{\text{maks}}/K_p$, keluaran P langsung jenuh di nilai maksimumnya sehingga menaikkan $K_p$ lebih tinggi lagi tidak mempercepat awal start tetapi membuat akhir pengereman jadi sangat kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas error jenuh: $e_{\text{sat}} = u_{\text{maks}} / K_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor berbatas $12$ V dengan $K_p = 2,4$ V/deg sudah jenuh penuh di error $12 / 2,4 = 5^\circ$. Jika target diubah langsung sebesar $90^\circ$, motor menerima $12$ V penuh selama $85^\circ$ pertama lalu baru melambat di $5^\circ$ terakhir. Latihan: bagaimana cara mengurangi hentakan mekanis tanpa menurunkan $K_p$? Jawaban: batasi kecepatan perubahan target (setpoint ramping).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol time-optimal bang-bang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan saturasi di Bab 8 (anti-windup). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan $K_p$ sepuluh kali lipat untuk mempercepat lonjakan besar saat motor sebenarnya sudah jenuh di 100%.</p>
</details>
<details>
<summary><h3>E. Kapan kontroler P saja sudah memadai</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Mengenali situasi praktis di mana kesederhanaan kontroler P lebih unggul daripada menambahkan I dan D. Batas: Tidak membahas kontrol rasio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali situasi praktis di mana kesederhanaan kontroler P lebih unggul daripada menambahkan I dan D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontrol level tangki penyangga (averaging level control)</li>
    <li>Indikator kasar yang mentoleransi offset kecil</li>
    <li>Sistem dengan integrator alami di dalam plant (misal posisi motor bebas beban)</li>
    <li>Keunggulan mutlak: nol risiko windup dan bebas penguatan noise derivatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tangki penyangga (buffer tank), kita tidak perlu menahan tinggi air tepat di 50,0%; membiarkannya naik-turun di sekitar 40-60% dengan kontroler P justru meratakan aliran keluar ke proses berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek toleransi offset maksimum. 2. Pastikan $K_p$ yang dibutuhkan masih stabil dan tidak jenuh. 3. Jika lolos, P saja sudah optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki penyangga 1000 L boleh bervariasi $\pm 10\%$ level; memakai kontroler P dengan $PB = 20\%$ menjaga pompa bekerja halus tanpa osilasi. Latihan: mengapa kontroler P aman dipakai pada pengisian tangki biasa tanpa takut integrator windup? Jawaban: karena tidak ada suku integrator yang bisa menumpuk nilai saat katup jenuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol rasio.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan murni P sebelum masuk ke aksi integral (Bab 3). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan offset $0,0$ mm pada tangki penyangga sehingga aliran keluar menjadi tersentak-sentak.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Aksi Integral (I) dan Penghapusan Offset</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Aksi Integral (I) dan Penghapusan Offset: Memahami bagaimana penjumlahan error terhadap waktu terus mendorong aktuator hingga selisih tepat menjadi nol hingga Menghitung penjumlahan integral waktu-diskrit pada periode sampling $T_s$ tetap dengan akurat.</p>
<details>
<summary><h3>A. Mekanisme memori masa lalu aksi integral $u_I = K_i \int e\,dt$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Memahami bagaimana penjumlahan error terhadap waktu terus mendorong aktuator hingga selisih tepat menjadi nol. Batas: Tidak membahas integrator windup saat saturasi (dibahas mendalam di Bab 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana penjumlahan error terhadap waktu terus mendorong aktuator hingga selisih tepat menjadi nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran suku I sebagai 'memori' dari akumulasi error masa lalu</li>
    <li>Kondisi tunak: agar $u_I$ berhenti berubah, wajib $e(t) = 0$</li>
    <li>Arti fisik waktu integral $T_i$: waktu yang dibutuhkan aksi I untuk menyamai aksi P pada error konstan</li>
    <li>Efek samping: memperlambat fasa (mengurangi margin fasa)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama masih tersisa error sekecil apapun (positif atau negatif), suku integral terus naik atau turun; akibatnya sistem hanya dapat berhenti diam ketika error benar-benar tepat nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u_I(t) = K_i \int_0^t e(\tau)\,d\tau = \frac{K_p}{T_i} \int_0^t e(\tau)\,d\tau$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada error tetap $e = 2$, $K_p = 3$ memberi $u_P = 6$. Dengan $T_i = 4$ s ($K_i = 0,75$), suku integral menambah $0,75 \times 2 = 1,5$ per detik sehingga tepat setelah $4$ detik $u_I = 6$ (menyamai $u_P$). Latihan: jika error tiba-tiba menjadi $0$ setelah lama positif, apakah nilai $u_I$ ikut langsung jatuh ke $0$? Jawaban: tidak, $u_I$ bertahan pada nilai akumulasi terakhir untuk menahan beban titik kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrator windup saat saturasi (dibahas mendalam di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab masalah offset Bab 2.B. Rujukan: Ogata (2010), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $T_i$ besar berarti aksi integral makin kuat (padahal sebaliknya: $T_i$ kecil = $K_i$ besar = makin kuat).</p>
</details>
<details>
<summary><h3>B. Penghapusan gangguan beban konstan oleh kontroler PI</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Menganalisis mengapa penambahan beban mendadak (step disturbance) akhirnya kembali pulih sempurna ke setpoint. Batas: Tidak membahas gangguan periodik cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa penambahan beban mendadak (step disturbance) akhirnya kembali pulih sempurna ke setpoint.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Respon awal sesaat setelah gangguan: PV turun sementara</li>
    <li>Aksi P segera bereaksi menahan penurunan</li>
    <li>Aksi I perlahan membangun bias baru hingga PV tepat kembali ke setpoint</li>
    <li>Pengaruh $K_i$ terhadap lamanya waktu pemulihan beban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontroler PI secara otomatis menemukan ulang nilai bias $u_0$ yang baru tiap kali beban mesin berubah (misal berat barang di konveyor bertambah atau suhu lingkungan turun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Zero PI berada di $\omega_z = 1 / T_i$ rad/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika pintu oven dibuka sebentar dan suhu anjlok $10\,^\circ$C, aksi P segera menaikkan daya, dan aksi I membiarkan daya rata-rata sedikit lebih tinggi bila pintu agak bocor sampai suhu kembali tepat $100,0\,^\circ$C. Latihan: mengapa menaikkan $K_i$ berlebihan membuat pemulihan gangguan justru berayun lama? Jawaban: karena suku I mengurangi margin fasa lup tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gangguan periodik cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.D. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecilkan $T_i$ ke angka mendekati nol untuk mempercepat pemulihan gangguan hingga lup berosilasi lambat.</p>
</details>
<details>
<summary><h3>C. Trade-off stabilitas saat menambahkan suku integral</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Memahami kerugian fasa $-90^\circ$ di frekuensi rendah dari integrator dan aturan memilih $T_i$ aman. Batas: Tidak membahas desain pole placement PI penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kerugian fasa $-90^\circ$ di frekuensi rendah dari integrator dan aturan memilih $T_i$ aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan margin fasa di dekat frekuensi crossover $\omega_{gc}$</li>
    <li>Munculnya overshoot lebih besar pada respons undak PI dibanding P</li>
    <li>Aturan praktis awal: letakkan $1/T_i \ll \omega_{gc}$ (sekitar 3-10x lebih lambat)</li>
    <li>Penyesuaian sedikit turun $K_p$ saat pertama kali mengaktifkan suku I</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrator menambah penguatan tak hingga di DC tetapi membawa beban fasa negatif; karena itu saat beralih dari P ke PI, $K_p$ umumnya sedikit diturunkan (misal 10%) agar margin fasa tetap nyaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerugian fasa PI di $\omega_{gc}$: $\Delta\phi_{\text{PI}} = -\arctan(1 / (\omega_{gc} T_i))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\omega_{gc} = 2$ rad/s dan dipilih $T_i = 2$ s ($1/T_i = 0,5$ rad/s), rugi fasa di crossover adalah $-\arctan(0,25) \approx -14,0^\circ$. Jika $T_i$ diperbesar ke $5$ s, rugi fasa turun menjadi $-\arctan(0,1) \approx -5,7^\circ$. Latihan: apa gejala utama jika $T_i$ diset terlalu kecil? Jawaban: muncul osilasi lembut berperiode panjang yang lamban mereda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pole placement PI penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 73 Bab 11.E dengan penalaan praktis. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai $K_p$ batas atas dari kontroler P lalu langsung menambahkan $K_i$ besar.</p>
</details>
<details>
<summary><h3>D. Perbedaan kebutuhan integral pada plant Tipe 0 vs Tipe 1</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Mengetahui kapan suku I wajib ada dan kapan kehadirannya justru perlu dihindari atau diperkecil. Batas: Tidak membahas kompensasi backlash lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kapan suku I wajib ada dan kapan kehadirannya justru perlu dihindari atau diperkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plant Tipe 0 (suhu, kecepatan motor, tekanan): suku I hampir selalu wajib</li>
    <li>Plant Tipe 1 (posisi motor tanpa beban berat): penguatan I kecil atau nol</li>
    <li>Bahaya menempatkan dua integrator berurutan ($1/s^2$) tanpa redaman D</li>
    <li>Fenomena osilasi <em>limit cycle</em> akibat gabungan integral + gesekan/backlash</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan suku I pada plant yang sudah memiliki integrator alami (seperti tangki atau posisi motor) menaikkan fase dasar menjadi $-180^\circ$ sehingga lebih mudah tidak stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada plant Tipe 1 dengan gesekan kering (stiction), kombinasi integral + stiction memicu osilasi berulang (<em>hunting</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendali posisi motor ber-backlash, error kecil $0,1^\circ$ di dalam zona mati gigi terus dijumlahkan oleh suku I sampai torsi melompat melewati gesekan, menabrak sisi gigi seberang, lalu berulang terus. Latihan: solusi sederhana apa untuk menghentikan hunting mikro akibat backlash? Jawaban: tambahkan deadband kecil di sekitar error nol atau matikan suku I saat sudah dalam pita toleransi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi backlash lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.F. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai integral besar pada motor posisi presisi ber-backlash mekanis.</p>
</details>
<details>
<summary><h3>E. Implementasi integral diskrit: persegi panjang vs trapesium</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Menghitung penjumlahan integral waktu-diskrit pada periode sampling $T_s$ tetap dengan akurat. Batas: Tidak membahas anti-windup (Bab 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penjumlahan integral waktu-diskrit pada periode sampling $T_s$ tetap dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Forward Euler: $I[k] = I[k-1] + K_i T_s e[k-1]$</li>
    <li>Backward Euler: $I[k] = I[k-1] + K_i T_s e[k]$</li>
    <li>Trapesium (Tustin): $I[k] = I[k-1] + \frac{K_i T_s}{2} (e[k] + e[k-1])$</li>
    <li>Kewajiban menggunakan $T_s$ yang terukur pasti (bukan <code>delay()</code> sembarang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam firmware mikrokontroler, integral berubah menjadi penjumlahan berulang dikalikan interval waktu sampling $T_s$; menggunakan trapesium mengurangi error fase pada laju sampling sedang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Trapesium: $I[k] = I[k-1] + 0,5 \cdot K_i T_s \cdot (e[k] + e[k-1])$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $K_i = 0,4$, $T_s = 0,05$ s, error lama $e[k-1] = 10$ dan baru $e[k] = 8$; metode trapesium menambah $0,5 \times 0,4 \times 0,05 \times 18 = +0,18$ ke akumulator integral. Latihan: apa yang terjadi jika $K_i$ ditala pada $T_s = 10$ ms lalu loop diubah ke $20$ ms tanpa mengalikan ulang $T_s$? Jawaban: laju integral menjadi dua kali lebih lambat atau cepat tergantung apakah $T_s$ ikut diperbarui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anti-windup (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar kode PID mikrokontroler Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor <code>dt</code> (<code>I += Ki * e</code>) sehingga seluruh penalaan rusak begitu frekuensi loop berubah.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Aksi Derivatif (D), Filter Noise, dan Derivative-on-Measurement</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Aksi Derivatif (D), Filter Noise, dan Derivative-on-Measurement: Memahami bagaimana kemiringan perubahan error membantu mengerem gerakan sistem sebelum melewati setpoint hingga Mengenali kondisi plant di mana suku D membawa lebih banyak masalah daripada manfaat.</p>
<details>
<summary><h3>A. Prinsip kerja aksi derivatif sebagai peredam prediktif</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Memahami bagaimana kemiringan perubahan error membantu mengerem gerakan sistem sebelum melewati setpoint. Batas: Tidak membahas observasi kecepatan lewat Kalman filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana kemiringan perubahan error membantu mengerem gerakan sistem sebelum melewati setpoint.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku D memprediksi arah error di masa depan berdasarkan laju perubahannya</li>
    <li>Efek fisik identik dengan peredam viskos (shock absorber)</li>
    <li>Menambah margin fasa dan menekan overshoot secara efektif</li>
    <li>Nilai $u_D = 0$ pada keadaan tunak ketika error konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi derivatif tidak peduli seberapa besar error saat ini, melainkan seberapa cepat error berubah; saat suhu atau posisi melaju terlalu cepat ke arah target, suku D segera menarik rem sebelum terjadi overshoot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u_D(t) = K_d \frac{de(t)}{dt} = K_p T_d \frac{de(t)}{dt}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat motor melesat cepat mendekati target sehingga error turun dari $+10^\circ$ ke $+8^\circ$ dalam $0,1$ s ($\dot{e} = -20^\circ$/s), suku D dengan $K_d = 0,5$ menyumbang perintah rem $-10$ untuk mencegah motor bablas melewati target. Latihan: apakah suku D mampu menghapus offset tunak konstan? Jawaban: tidak, karena turunan dari konstanta selalu nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas observasi kecepatan lewat Kalman filter.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan redaman motor dari Bab 2.C. Rujukan: Ogata (2010), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan suku D membantu memperbaiki kesalahan suhu tunak yang tidak bergerak.</p>
</details>
<details>
<summary><h3>B. Mengapa derivatif murni gagal: masalah amplifikasi noise</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Menghitung seberapa parah lonjakan kecil derau sensor diperbesar ketika diturunkan secara langsung. Batas: Tidak membahas filter FIR diferensiator Savitzky-Golay.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seberapa parah lonjakan kecil derau sensor diperbesar ketika diturunkan secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguatan frekuensi tinggi derivatif ideal naik $+20$ dB/dekade tanpa batas</li>
    <li>Contoh lonjakan 1 LSB pada $T_s$ pendek menghasilkan perintah aktuator liar</li>
    <li>Kerusakan mekanis dan pemanasan motor akibat chatter dari suku D</li>
    <li>Kebutuhan mutlak filter lolos rendah orde-1 pada suku D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung $(x[k] - x[k-1]) / T_s$ secara langsung memperkuat noise sensor sebesar $1 / T_s$; makin cepat laju sampling, makin besar lonjakan palsu yang keluar ke aktuator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Noise sinus $n(t) = A \sin(\omega t)$ setelah turunan murni memiliki amplitudo $\omega A$ (membesar linier terhadap frekuensi!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: derau sensor kecil $A = 0,1^\circ$ pada $f = 10$ Hz ($\omega = 62,8$ rad/s) setelah diturunkan menjadi $6,28^\circ$/s sehingga lebih besar $62,8\times$ lipat! Pada $T_s = 1$ ms, satu lompatan noise $0,1^\circ$ memberi lonjakan $100^\circ$/s. Latihan: apa dampak langsung ke aktuator jika kita menggandakan laju sampling PID tanpa memfilter suku D? Jawaban: lonjakan noise pada output derivatif ikut berlipat ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter FIR diferensiator Savitzky-Golay.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti roll-off frekuensi tinggi pada Buku 73 Bab 5.D. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengimplementasikan <code>(e - e_prev) / dt</code> murni tanpa filter pada sinyal sensor dunia nyata.</p>
</details>
<details>
<summary><h3>C. Filter derivatif orde-1 dan pemilihan konstanta $N$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Membatasi penguatan frekuensi tinggi suku D agar tetap efektif meredam gerak tanpa meneruskan noise. Batas: Tidak membahas filter orde-2 Butterworth.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membatasi penguatan frekuensi tinggi suku D agar tetap efektif meredam gerak tanpa meneruskan noise.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar terfilter: $D(s) = \frac{K_p T_d s}{1 + (T_d / N) s}$</li>
    <li>Penguatan maksimum frekuensi tinggi dibatasi sebesar $K_p \cdot N$</li>
    <li>Rentang nilai praktis $N$ antara $5$ dan $20$ (umumnya $N = 10$)</li>
    <li>Pemilihan konstanta waktu filter $\tau_f = T_d / N$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan satu pole cepat pada suku D membatasi kemiringan naik di frekuensi tinggi menjadi datar pada penguatan maksimum $K_p \cdot N$ sehingga noise berfrekuensi sangat tinggi tidak lagi membahayakan aktuator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cutoff filter derivatif: $\omega_f = N / T_d$ rad/s. Penguatan maks: $N \cdot K_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $T_d = 0,5$ s dan $N = 10$, maka $\tau_f = 0,05$ s ($\omega_f = 20$ rad/s $\approx 3,2$ Hz); gerakan lambat di bawah 1 Hz tetap diredam efektif sementara noise sensor 50 Hz tertahan di batas penguatan $10 K_p$. Latihan: apa yang terjadi bila $N$ dipilih terlalu kecil (misal $N = 1$)? Jawaban: fasa positif derivatif ikut menyusut sehingga fungsi peredamnya melemah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter orde-2 Butterworth.</p>
  <h4>Keterkaitan</h4>
  <p>Standar wajib implementasi PID industri. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel $N = 1000$ pada sensor bising sehingga filter hampir tidak berfungsi sama sekali.</p>
</details>
<details>
<summary><h3>D. Derivative kick dan solusi Derivative-on-Measurement ($-dPV/dt$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Menghapus lonjakan tajam aktuator saat operator mengubah setpoint secara mendadak. Batas: Tidak membahas pembobotan setpoint pada suku P ($b \cdot r - y$, dibahas di Bab 9.B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghapus lonjakan tajam aktuator saat operator mengubah setpoint secara mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab derivative kick: turunan dari lompatan tangga setpoint mendekati tak hingga</li>
    <li>Substitusi $de/dt = dr/dt - dy/dt \rightarrow$ buang $dr/dt$, pakai $-dy/dt$</li>
    <li>Sifat identik terhadap gangguan beban maupun respons alami plant</li>
    <li>Keunggulan mutlak pada sistem suhu, tekanan, dan kecepatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat target ($SP$) digeser mendadak dari $50$ ke $80$, error melompat $+30$ dalam satu tick sehingga $de/dt$ meledak (derivative kick); menggantinya dengan $-dPV/dt$ membuat aksi D hanya bereaksi pada gerak fisik plant.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u_D(s) = -\frac{K_p T_d s}{1 + (T_d/N)s} Y(s)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika operator menaikkan target suhu $20\,^\circ$C seketika pada $T_s = 0,1$ s dengan $K_d = 1$, derivative-on-error menembakkan pulsa $+200$ (saturasi instan), sedangkan derivative-on-measurement bernilai $0$ di tick pertama lalu bekerja halus saat suhu mulai naik. Latihan: apakah perubahan dari $de/dt$ ke $-dPV/dt$ mengubah kemampuan PID menolak gangguan beban? Jawaban: tidak, karena saat gangguan beban masuk nilai $SP$ konstan ($dSP/dt = 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembobotan setpoint pada suku P ($b \cdot r - y$, dibahas di Bab 9.B).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola baku kode PID di Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan variabel <code>error</code> alih-alih <code>measurement</code> pada antarmuka yang sering diubah operator.</p>
</details>
<details>
<summary><h3>E. Kapan mematikan suku derivatif sepenuhnya (cukup PI)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Mengenali kondisi plant di mana suku D membawa lebih banyak masalah daripada manfaat. Batas: Tidak membahas kontrol prediktif model (MPC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kondisi plant di mana suku D membawa lebih banyak masalah daripada manfaat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plant dengan waktu tunda murni dominan ($T > 0,5\tau$)</li>
    <li>Sensor dengan resolusi sangat kasar (kuantisasi besar) atau bising</li>
    <li>Loop aliran fluida yang sangat turbulen</li>
    <li>Bila target spesifikasi sudah tercapai nyaman oleh kontroler PI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada banyak proses industri seperti aliran pipa dan tekanan cepat, suku D justru menular-tularkan noise tanpa meningkatkan kinerja karena tidak ada inersia mekanis besar yang perlu direm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: bila $T_d / T_i$ hasil penalaan terlalu kecil atau noise tinggi, atur $K_d = 0$ dan rapikan ulang PI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pompa aliran air yang bergetar tiap 0,2 s akibat bilah impeler, mematikan D (memakai PI) menurunkan keausan katup drastis tanpa mengurangi ketepatan aliran. Latihan: pada sistem servo tanpa sensor kecepatan terpisah, kapan suku D terfilter tetap penting? Jawaban: ketika kita butuh mempercepat respons posisi sekaligus menjaga overshoot tetap kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol prediktif model (MPC).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan tiga aksi dasar sebelum metode penalaan (Bab 5-7). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan suku D aktif padahal sinyal keluarannya lebih banyak berisi noise acak daripada sinyal gerak.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Uji Langkah Terbuka (Step Test) dan Model FOPDT</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Uji Langkah Terbuka (Step Test) dan Model FOPDT: Mengambil kurva reaksi proses nyata ($K, L, \tau$) secara aman tanpa mendorong mesin melewati batas operasi hingga Memeriksa apakah kurva teoritis $y(t) = K\Delta u(1 - e^{-(t-L)/\tau})$ cukup berimpit dengan data pengukuran sebelum menala.</p>
<details>
<summary><h3>A. Pelaksanaan uji bump/step test lup terbuka yang aman</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Mengambil kurva reaksi proses nyata ($K, L, \tau$) secara aman tanpa mendorong mesin melewati batas operasi. Batas: Tidak membahas identifikasi PRBS multi-variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengambil kurva reaksi proses nyata ($K, L, \tau$) secara aman tanpa mendorong mesin melewati batas operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan plant berada dalam kondisi tunak pada mode manual sebelum uji</li>
    <li>Berikan kenaikan langkah kecil ($\Delta u = 5\text{--}10\%$)</li>
    <li>Rekam data PV sampai kembali datar stabil</li>
    <li>Pengulangan langkah naik dan turun untuk mengecek asimetri (misal pemanas vs pendingin)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji reaksi proses dilakukan pada mode manual (lup terbuka) untuk mendapatkan model FOPDT sederhana yang menjadi input bagi metode penalaan Ziegler-Nichols, Cohen-Coon, dan SIMC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat $(u_0, y_0)$ tunak. 2. Naikkan $u$ sebesar $\Delta u$. 3. Rekam $y(t)$ hingga mencapai nilai tunak baru $y_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tungku berada stabil di $60\,^\circ$C pada daya $25\%$. Daya dinaikkan ke $35\%$ ($\Delta u = +10\%$), dan suhu akhirnya tenang di $85\,^\circ$C ($\Delta y = +25\,^\circ$C), sehingga $K = 25/10 = 2,5\,^\circ$C/%. Latihan: mengapa uji langkah terlalu besar (misal $+50\%$) berbahaya di pabrik? Jawaban: dapat memicu alarm batas suhu tinggi atau merusak produk/mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi PRBS multi-variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penalaan Bab 6 dan Bab 7. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai uji bump test saat suhu plant masih sedang naik atau turun tajam.</p>
</details>
<details>
<summary><h3>B. Ekstraksi parameter $K, \tau,$ dan $L$ (metode dua titik 28,3% dan 63,2%)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Menghitung konstanta waktu $\tau$ dan waktu tunda $L$ secara objektif tanpa harus menggambar garis singgung yang rawan salah. Batas: Tidak membahas fitting kuadrat terkecil non-linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konstanta waktu $\tau$ dan waktu tunda $L$ secara objektif tanpa harus menggambar garis singgung yang rawan salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan waktu saat respons mencapai $28,3\%$ ($t_1$) dan $63,2\%$ ($t_2$) dari $\Delta y$</li>
    <li>Rumus $\tau = 1,5(t_2 - t_1)$ dan $L = t_2 - \tau$</li>
    <li>Perbandingan ketelitian terhadap metode garis singgung titik belok</li>
    <li>Pemeriksaan apakah hasil $L \ge 0$ masuk akal secara fisik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode dua titik 28,3% dan 63,2% jauh lebih konsisten dan tahan terhadap noise kecil dibanding menggambar garis singgung manual pada titik belok kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\tau = 1,5(t_{63,2\%} - t_{28,3\%})$; $L = t_{63,2\%} - \tau$; $K = \Delta y / \Delta u$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: respons mencapai $28,3\%$ pada $t_1 = 6$ s dan $63,2\%$ pada $t_2 = 14$ s. Maka $\tau = 1,5(14 - 6) = 12$ s dan waktu tunda $L = 14 - 12 = 2$ s. Latihan: mengapa kita tidak memakai nilai $t = 0$ langsung sebagai awal naiknya suhu? Jawaban: karena adanya noise pengukuran dan kelengkungan orde tinggi membuat titik awal sulit dilihat secara kasat mata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitting kuadrat terkecil non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada rumus Bab 6.A dan Bab 7.A. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $t_{63,2\%}$ langsung sama dengan $\tau$ tanpa mengurangkan waktu tunda $L$ terlebih dahulu.</p>
</details>
<details>
<summary><h3>C. Rasio tunda waktu ternormalisasi ($L / \tau$) dan tingkat kesulitan kontrol</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Menilai seberapa sulit sebuah proses dikendalikan hanya dari perbandingan waktu tunda $L$ terhadap konstanta waktu $\tau$. Batas: Tidak membahas kontrol adaptif prediktor Smith penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai seberapa sulit sebuah proses dikendalikan hanya dari perbandingan waktu tunda $L$ terhadap konstanta waktu $\tau$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$L/\tau < 0,1$: sangat mudah dikendalikan (bandwidth tinggi memungkinkan)</li>
    <li>$0,1 \le L/\tau \le 0,5$: sedang (umum pada pemanas, motor, dan proses)</li>
    <li>$L/\tau > 1,0$: didominasi tunda waktu (dead-time dominant, sulit bagi PID standar)</li>
    <li>Aturan kapan mulai mempertimbangkan prediktor Smith</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $L/\tau$ (controllability ratio) menunjukkan seberapa besar porsi waktu respons yang dihabiskan dalam 'kebutaan' sebelum keluaran mulai bergerak bereaksi terhadap perintah aktuator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio ketertundaan: $r = L / \tau$ (tak berdimensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proses dengan $L = 2$ s dan $\tau = 12$ s memiliki $L/\tau = 0,167$ (relatif mudah dikendalikan dengan PI/PID). Sebaliknya proses $L = 15$ s dan $\tau = 5$ s memiliki $L/\tau = 3,0$ (sangat sulit dan membutuhkan kontroler konservatif). Latihan: bagaimana cara memperbaiki rasio $L/\tau$ di lapangan secara fisik? Jawaban: pindahkan sensor suhu lebih dekat ke sumber panas atau percepat laju aliran pipa untuk memperkecil $L$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol adaptif prediktor Smith penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan batas fundamental Buku 73 Bab 11.C. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan penalaan agresif pada plant ber-rasio $L/\tau > 1$.</p>
</details>
<details>
<summary><h3>D. Plant pemanas non-simetris dan perbedaan pemanasan vs pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Mengenali mengapa laju kenaikan suhu sering jauh lebih cepat daripada laju pendinginan pasif. Batas: Tidak membahas kontrol split-range pemanas-pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali mengapa laju kenaikan suhu sering jauh lebih cepat daripada laju pendinginan pasif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya pemanas aktif tinggi vs pendinginan alami bergantung suhu ruang</li>
    <li>Efek perubahan penguatan $K$ pada titik kerja tinggi vs rendah</li>
    <li>Kebutuhan validasi model di sekitar suhu kerja normal</li>
    <li>Penyesuaian penguatan konservatif agar aman di kedua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak plant nyata bersifat non-linier; karena itu penalaan PID dari uji langkah hanya akurat secara lokal di sekitar titik operasi tempat uji dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji bump di sekitar $80\%$ dari target operasi normal untuk menangkap perilaku sesungguhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oven memanas $+5\,^\circ$C/menit saat daya penuh tetapi hanya mendingin $-1\,^\circ$C/menit secara pasif; jika terjadi overshoot besar, pemulihan turunnya jauh lebih lamban sehingga penalaan dengan overshoot minimal ($<5\%$) wajib diutamakan. Latihan: mengapa PID dengan target 25% decay ratio sering buruk untuk tungku pendinginan pasif? Jawaban: karena overshoot panas membutuhkan waktu sangat lama untuk turun kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol split-range pemanas-pendingin.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada Studi Kasus 1 (Bab 14). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji bump pada suhu kamar lalu mengharapkan parameter sama persis di suhu $250\,^\circ$C.</p>
</details>
<details>
<summary><h3>E. Validasi model FOPDT terhadap data eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Memeriksa apakah kurva teoritis $y(t) = K\Delta u(1 - e^{-(t-L)/\tau})$ cukup berimpit dengan data pengukuran sebelum menala. Batas: Tidak membahas identifikasi orde-2 SOPDT penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah kurva teoritis $y(t) = K\Delta u(1 - e^{-(t-L)/\tau})$ cukup berimpit dengan data pengukuran sebelum menala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji visual tumpang tindih kurva model dan data lapangan</li>
    <li>Pengecekan kesalahan puncak dan kemiringan tengah</li>
    <li>Penyebab ketidakcocokan: plant ternyata integrator (level tangki) atau berosilasi</li>
    <li>Alternatif uji lup tertutup bila uji terbuka tidak diizinkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika model FOPDT gagal mencocokkan kurva uji lapangan, seluruh rumus penalaan berbasis FOPDT di Bab 6 dan Bab 7 akan menghasilkan parameter yang meleset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model waktu: $y(t) = y_0 + K\Delta u (1 - e^{-(t-L)/\tau})$ untuk $t \ge L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji pengisian tangki dengan pompa konstan, tinggi air terus naik lurus tanpa pernah mendatar; ini adalah plant integrator (IPDT), bukan FOPDT, sehingga rumus $K, \tau$ FOPDT tidak boleh dipaksakan. Latihan: apa yang harus dilakukan bila plant memiliki banyak osilasi mekanis tajam sehingga kurva step tidak berbentuk huruf S halus? Jawaban: gunakan metode uji lup tertutup atau domain frekuensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi orde-2 SOPDT penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap pemodelan uji terbuka sebelum penalaan (Bab 6). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus FOPDT pada plant integrator murni seperti level tangki tertutup.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Metode Penalaan Klasik: Ziegler-Nichols dan Cohen-Coon</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Metode Penalaan Klasik: Ziegler-Nichols dan Cohen-Coon: Menghitung parameter awal P, PI, dan PID dari $(K, L, \tau)$ memakai tabel klasik 1942 beserta pemahaman batasannya hingga Memahami mengapa para praktisi modern lebih memilih metode berbasis parameter tunggal $\tau_c$ (seperti SIMC/IMC).</p>
<details>
<summary><h3>A. Ziegler-Nichols lup terbuka (kurva reaksi FOPDT)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Menghitung parameter awal P, PI, dan PID dari $(K, L, \tau)$ memakai tabel klasik 1942 beserta pemahaman batasannya. Batas: Tidak membahas metode Tyreus-Luyben penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter awal P, PI, dan PID dari $(K, L, \tau)$ memakai tabel klasik 1942 beserta pemahaman batasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus P: $K_p = \tau / (K L)$</li>
    <li>Rumus PI: $K_p = 0,9\,\tau / (K L)$, $T_i = 3,33 L$</li>
    <li>Rumus PID: $K_p = 1,2\,\tau / (K L)$, $T_i = 2 L$, $T_d = 0,5 L$</li>
    <li>Ciri khas: quarter-amplitude decay ratio (overshoot besar ~25-50%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ziegler-Nichols kurva reaksi memberi respons penolakan gangguan yang sangat cepat, tetapi terkenal terlalu agresif bagi mesin yang tidak mentoleransi overshoot tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PID ZN terbuka: $K_p = 1,2\tau/(KL)$, $T_i = 2L$, $T_d = 0,5L$ (rasio $T_d/T_i = 0,25$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk FOPDT dengan $K = 2,5, \tau = 12$ s, dan $L = 2$ s (Bab 5.B), aturan PI ZN memberi $K_p = 0,9 \times 12 / (2,5 \times 2) = 2,16$ dan $T_i = 6,66$ s; aturan PID ZN memberi $K_p = 2,88$, $T_i = 4$ s, dan $T_d = 1$ s. Latihan: mengapa parameter hasil ZN hampir selalu diperlunak lagi di lapangan? Jawaban: karena rasio peluruhan 1/4 terlalu agresif dan hanya menyisakan margin ketahanan kecil ($M_s$ bisa $> 2,5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Tyreus-Luyben penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan metode lebih halus SIMC pada Bab 7. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil Ziegler-Nichols mentah tanpa pemangkasan $K_p$ pada sistem yang peka terhadap overshoot.</p>
</details>
<details>
<summary><h3>B. Ziegler-Nichols lup tertutup (penguatan batas $K_u$ dan periode $P_u$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Menemukan batas osilasi kontinu pada mode P murni untuk menghitung parameter awal P, PI, dan PID. Batas: Tidak membahas bahaya osilasi pada peralatan tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan batas osilasi kontinu pada mode P murni untuk menghitung parameter awal P, PI, dan PID.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matikan I dan D, lalu naikkan $K_p$ perlahan hingga keluaran berosilasi sinus konstan</li>
    <li>Catat penguatan batas $K_u$ (ultimate gain) dan periode osilasi $P_u$ (ultimate period)</li>
    <li>Rumus PI: $K_p = 0,45 K_u$, $T_i = P_u / 1,2$</li>
    <li>Rumus PID: $K_p = 0,60 K_u$, $T_i = 0,5 P_u$, $T_d = 0,125 P_u$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode lup tertutup bekerja tanpa memerlukan model FOPDT terlebih dahulu; namun mendorong mesin nyata ke batas osilasi kontinu harus dilakukan sangat hati-hati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PID ZN tertutup: $K_p = 0,60 K_u$, $T_i = 0,5 P_u$, $T_d = 0,125 P_u$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor mulai berosilasi stabil saat $K_u = 8,0$ dengan periode $P_u = 0,8$ s. Maka PID ZN memberi $K_p = 4,8$, $T_i = 0,4$ s, dan $T_d = 0,1$ s. Latihan: berapa nilai $K_i$ dan $K_d$ paralel yang setara? Jawaban: $K_i = 4,8/0,4 = 12\,\text{s}^{-1}$ dan $K_d = 4,8 \times 0,1 = 0,48$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bahaya osilasi pada peralatan tekanan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pendahulu bagi relay autotuning yang jauh lebih aman (Bab 7.C). Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu osilasi membesar terus tanpa membatasi amplitudo sehingga mesin terhentak.</p>
</details>
<details>
<summary><h3>C. Metode Cohen-Coon untuk plant dengan rasio $L/\tau$ menengah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Menggunakan koreksi rasio $r = L/\tau$ agar penalaan lebih cocok untuk plant berwaktu tunda agak besar ($0,3 < L/\tau < 1$). Batas: Tidak membahas optimasi ITAE penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan koreksi rasio $r = L/\tau$ agar penalaan lebih cocok untuk plant berwaktu tunda agak besar ($0,3 < L/\tau < 1$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan faktor koreksi $(1 + r/3)$ dan $(1 + r/4)$</li>
    <li>Rumus PI Cohen-Coon dari $K, \tau, L$</li>
    <li>Rumus PID Cohen-Coon dari $K, \tau, L$</li>
    <li>Sifat tetap berorientasi pada penolakan gangguan yang agak agresif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cohen-Coon memperbaiki Ziegler-Nichols ketika waktu tunda $L$ tidak lagi sangat kecil dibanding $\tau$, tetapi tetap menghasilkan respons cukup agresif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PI Cohen-Coon ($r = L/\tau$): $K_p = \frac{\tau}{KL}\big(0,9 + \frac{r}{12}\big)$; $T_i = L \cdot \frac{30 + 3r}{9 + 20r}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $K = 2, \tau = 10$ s, $L = 4$ s ($r = 0,4$), PI Cohen-Coon memberi $K_p = (10/8)(0,9 + 0,033) \approx 1,17$ dan $T_i = 4 \times 31,2 / 17 \approx 7,34$ s. Latihan: kapan Cohen-Coon lebih baik dari ZN terbuka? Jawaban: saat rasio $L/\tau$ berada di rentang menengah ($0,3\text{--}1,0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi ITAE penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan SIMC Bab 7.A. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Cohen-Coon menjamin nol overshoot pada perubahan setpoint.</p>
</details>
<details>
<summary><h3>D. Varian lembut 'No Overshoot' dan 'Some Overshoot' dari ZN</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Menyesuaikan faktor pengali Ziegler-Nichols tertutup agar aman untuk beban rapuh dan suhu pemanas. Batas: Tidak membahas filter derivatif (tetap wajib dipasang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan faktor pengali Ziegler-Nichols tertutup agar aman untuk beban rapuh dan suhu pemanas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Some Overshoot PID: $K_p = 0,33 K_u$, $T_i = 0,5 P_u$, $T_d = 0,33 P_u$</li>
    <li>No Overshoot PID: $K_p = 0,20 K_u$, $T_i = 0,5 P_u$, $T_d = 0,33 P_u$</li>
    <li>Peningkatan stabilitas dan penurunan puncak sensitivitas $M_s$</li>
    <li>Trade-off: pemulihan gangguan agak lebih pelan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memangkas $K_p$ dari $0,60 K_u$ menjadi $0,20 K_u$ dan memperbesar porsi redaman $T_d$ mengubah karakter ZN yang liar menjadi respons tenang bebas lonjakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>No-Overshoot: $K_p = 0,20 K_u$, $T_i = 0,5 P_u$, $T_d = 0,33 P_u$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari data $K_u = 8,0$ dan $P_u = 0,8$ s (Bab 6.B), varian No Overshoot memberi $K_p = 1,6$, $T_i = 0,4$ s, dan $T_d = 0,264$ s. Latihan: berapa kali lipat penguatan proporsional diperkecil dari ZN standar ke No Overshoot? Jawaban: menjadi sepertiganya ($0,20/0,60 = 1/3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter derivatif (tetap wajib dipasang).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai alternatif aman pada pemanas Bab 14. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai varian No Overshoot tanpa memasang filter derivatif padahal $T_d$ naik lebih dari dua kali lipat.</p>
</details>
<details>
<summary><h3>E. Ringkasan kelemahan metode klasik dan alasan beralih ke SIMC</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Memahami mengapa para praktisi modern lebih memilih metode berbasis parameter tunggal $\tau_c$ (seperti SIMC/IMC). Batas: Tidak membahas penalaan adaptif AI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa para praktisi modern lebih memilih metode berbasis parameter tunggal $\tau_c$ (seperti SIMC/IMC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpastian margin ketahanan $M_s$ pada ZN klasik</li>
    <li>Tidak adanya tombol tunggal untuk mengatur kecepatan vs kelembutan</li>
    <li>Kualitas buruk saat $L/\tau$ sangat kecil maupun sangat besar</li>
    <li>Kesiapan melangkah ke penalaan modern Bab 7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ziegler-Nichols adalah tonggak sejarah berharga sebagai tebakan awal, tetapi tidak memberi desainer kendali langsung atas keseimbangan antara kecepatan dan ketahanan stabilitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai ZN hanya sebagai estimasi kasar jika tidak punya target $\tau_c$. 2. Untuk produksi industri, utamakan SIMC atau penalaan manual berbasis tren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dua proses berbeda, ZN bisa menghasilkan $M_s = 1,6$ di satu mesin namun $M_s = 3,5$ (nyaris berosilasi) di mesin lain. Latihan: kelebihan utama apa yang ditawarkan metode modern seperti SIMC dibanding ZN? Jawaban: memiliki satu parameter desain eksplisit ($\tau_c$) untuk menyetel seberapa cepat atau lembut respons yang diinginkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalaan adaptif AI.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 7 (SIMC dan relay autotuning). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup proses komisioning pabrik segera setelah memasukkan angka mentah tabel Ziegler-Nichols.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Penalaan Modern: SIMC/IMC, Relay Autotuning, dan Fine-Tuning</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Penalaan Modern: SIMC/IMC, Relay Autotuning, dan Fine-Tuning: Menghitung parameter PI tenang dan kokoh hanya dari model FOPDT $(K, \tau, L)$ dan satu pilihan kecepatan $\tau_c$ hingga Mengunci hasil penalaan terbaik dengan bukti rekaman uji setpoint step maupun uji gangguan beban.</p>
<details>
<summary><h3>A. Metode SIMC (Skogestad Internal Model Control) untuk PI/PID</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Menghitung parameter PI tenang dan kokoh hanya dari model FOPDT $(K, \tau, L)$ dan satu pilihan kecepatan $\tau_c$. Batas: Tidak membahas aturan SIMC untuk plant orde-2 SOPDT penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter PI tenang dan kokoh hanya dari model FOPDT $(K, \tau, L)$ dan satu pilihan kecepatan $\tau_c$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan default ketahanan tinggi: $\tau_c = L$</li>
    <li>Rumus $K_p = \frac{1}{K} \cdot \frac{\tau}{\tau_c + L}$</li>
    <li>Rumus $T_i = \min\big(\tau,\; 4(\tau_c + L)\big)$</li>
    <li>Kemudahan mengatur kehalusan cukup dengan membesarkan/mengecilkan $\tau_c$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan SIMC (Skogestad) menjadi standar favorit praktisi kontrol proses karena sederhana, mudah diingat, memberi respons mulus minim overshoot, serta selalu menjaga margin ketahanan ($M_s \approx 1,6\text{--}1,7$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pilihan default $\tau_c = L$: $K_p = \frac{\tau}{2 K L}$; $T_i = \min(\tau,\; 8L)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plant $K = 2,5, \tau = 12$ s, $L = 2$ s (Bab 5.B), memilih $\tau_c = L = 2$ s menghasilkan $K_p = 12 / (2 \times 2,5 \times 2) = 1,2$ dan $T_i = \min(12, 16) = 12$ s. Dibanding ZN ($K_p = 2,16$), SIMC jauh lebih tenang dan aman! Latihan: jika ingin respons lebih lembut lagi, naikkan $\tau_c$ menjadi $4$ s; berapa $K_p$ barunya? Jawaban: $K_p = 12 / (2,5 \times 6) = 0,8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan SIMC untuk plant orde-2 SOPDT penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada Studi Kasus 1 (Bab 14). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan $\tau_c$ jauh lebih kecil daripada waktu tunda $L$ sehingga margin ketahanan runtuh.</p>
</details>
<details>
<summary><h3>B. Penalaan SIMC untuk plant integrator (level tangki dan posisi)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Menala kontroler PI pada sistem tanpa peredaman sendiri ($P(s) = k' e^{-sL} / s$). Batas: Tidak membahas kompensasi feedforward aliran keluar tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menala kontroler PI pada sistem tanpa peredaman sendiri ($P(s) = k' e^{-sL} / s$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan kemiringan integrasi $k'$ dari uji step terbuka</li>
    <li>Rumus $K_p = \frac{1}{k' (\tau_c + L)}$</li>
    <li>Rumus $T_i = 4(\tau_c + L)$</li>
    <li>Keunggulan langsung bekerja pada sistem level tangki atau pemanas terisolasi sempurna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak proses seperti tangki air dan oven terisolasi sangat baik berperilaku mendekati integrator murni; aturan integrator SIMC memberi parameter langsung tanpa mencari $\tau = \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk default $\tau_c = L$: $K_p = \frac{1}{2 k' L}$; $T_i = 8 L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki dengan $k' = 0,05$ (cm/s per %) dan tunda $L = 2$ s memakai $\tau_c = 2$ s memberi $K_p = 1 / (0,05 \times 4) = 5,0$ dan $T_i = 16$ s. Latihan: mengapa $T_i$ tidak boleh diset $0$ pada plant integrator? Jawaban: menonaktifkan/terlalu mengecilkan $T_i$ menciptakan dua integrator berurutan yang membuat sistem berosilasi liar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi feedforward aliran keluar tangki.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab batasan FOPDT pada Bab 5.E. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $T_i$ kecil pada tangki level sehingga level terus mengayun naik-turun perlahan.</p>
</details>
<details>
<summary><h3>C. Relay autotuning Åström-Hägglund yang aman</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Menemukan $K_u$ dan $P_u$ secara otomatis tanpa mendorong mesin ke tepi ketidakstabilan menggunakan osilasi relay terbatas. Batas: Tidak membahas desain relay asimetris untuk identifikasi FOPDT lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan $K_u$ dan $P_u$ secara otomatis tanpa mendorong mesin ke tepi ketidakstabilan menggunakan osilasi relay terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti kontroler sementara dengan sakelar on-off beramplitudo kecil $d$ dan histeresis $\epsilon$</li>
    <li>Menghitung $K_u \approx \frac{4 d}{\pi \sqrt{a^2 - \epsilon^2}}$ dari amplitudo osilasi $a$</li>
    <li>Membaca langsung periode $P_u$ dari puncak ke puncak</li>
    <li>Kelebihan: amplitudo osilasi terkendali aman dan tidak pernah kabur tak hingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relay autotuning adalah algoritma yang ada di balik tombol 'Autotune' pada pengontrol suhu PID industri modern karena mampu mengukur $(K_u, P_u)$ dalam beberapa siklus secara otomatis dan aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanpa histeresis ($\epsilon = 0$): $K_u = \frac{4 d}{\pi a}$, di mana $d$ adalah amplitudo langkah daya relay dan $a$ adalah amplitudo osilasi PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: relay mengayun daya sebesar $d = \pm 10\%$ menghasilkan gelombang suhu lembut beramplitudo $a = \pm 2,0\,^\circ$C dengan periode $P_u = 30$ s; maka $K_u = 4(10) / (\pi \times 2,0) \approx 6,37$. Latihan: apa fungsi penambahan pita histeresis kecil $\epsilon$ pada relay? Jawaban: mencegah sakelar relay berbunyi/berkedip liar akibat noise kecil di sekitar titik tengah setpoint.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain relay asimetris untuk identifikasi FOPDT lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Penyempurnaan aman dari ZN tertutup Bab 6.B. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang amplitudo relay $d$ sebesar 100% yang dapat merusak plant saat autotune.</p>
</details>
<details>
<summary><h3>D. Panduan penalaan manual berurutan (fine-tuning di lapangan)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Menyempurnakan angka hasil tabel atau autotune berdasarkan pengamatan langsung grafik respons PV dan CO. Batas: Tidak membahas penalaan otomatis berbasis Bayesian optimization.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyempurnakan angka hasil tabel atau autotune berdasarkan pengamatan langsung grafik respons PV dan CO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: set I = 0, D = 0; naikkan $K_p$ hingga respons cukup cepat dengan sedikit ayunan</li>
    <li>Langkah 2: aktifkan $K_i$ bertahap sampai offset tunak hilang dalam waktu wajar</li>
    <li>Langkah 3: aktifkan $K_d$ (terfilter) kecil bila perlu menekan overshoot lebih jauh</li>
    <li>Ubah <strong>satu parameter saja</strong> per percobaan dan catat hasilnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penalaan lapangan yang disiplin selalu memisahkan efek masing-masing parameter dan mencatat perubahan agar tidak tersesat kembali ke setelan buruk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel gejala cepat: terlalu lambat -> naikkan $K_p$; offset sisa -> naikkan $K_i$; overshoot tajam -> naikkan $K_d$ atau kecilkan $K_p$; getar kasar -> kecilkan $K_d$ atau perbesar filter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah memasukkan parameter SIMC, respons bebas overshoot namun butuh 45 s menuju setpoint; menaikkan $K_p$ bertahap dari 1,2 ke 1,5 lalu ke 1,8 memangkas waktu ke 30 s sambil mempertahankan overshoot di bawah $3\%$. Latihan: mengapa berbahaya mengubah $K_p, K_i,$ dan $K_d$ serentak? Jawaban: jika respons membaik atau memburuk, kita tidak tahu parameter mana yang menyebabkannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalaan otomatis berbasis Bayesian optimization.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada tahap akhir kedua studi kasus (Bab 14-15). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah tiga parameter sekaligus berdasarkan tebakan tanpa menyimpan angka lama yang sudah bekerja.</p>
</details>
<details>
<summary><h3>E. Pencatatan baseline dan metrik keberhasilan sebelum selesai</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Mengunci hasil penalaan terbaik dengan bukti rekaman uji setpoint step maupun uji gangguan beban. Batas: Tidak membahas audit mutu ISO 9001.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengunci hasil penalaan terbaik dengan bukti rekaman uji setpoint step maupun uji gangguan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji step naik dan turun di area kerja utama</li>
    <li>Uji gangguan beban (buka pintu oven / beri beban poros motor)</li>
    <li>Catat nilai akhir $K_p, K_i, K_d, N, T_s,$ dan batas saturasi</li>
    <li>Simpan tangkapan grafik PV dan CO untuk arsip perawatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil penalaan baru sah dinyatakan tuntas apabila lolos uji pelacakan setpoint sekaligus uji penolakan gangguan beban tanpa menjenuhkan aktuator secara berlebihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasi minimal: <code>[K_p, K_i, K_d, N, T_s, u_min, u_maks, %OS, t_s, error_tunak]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dokumentasi mencatat <code>Kp=1.5, Ti=10s, Td=0, Ts=0.2s, %OS=2.5%, ts=28s</code> pada suhu $100\,^\circ$C beserta toleransi beban normal. Latihan: mengapa uji gangguan beban wajib dilakukan selain uji perubahan setpoint? Jawaban: karena banyak mesin industri berjalan hampir sepanjang hari pada setpoint tetap dan hanya terganggu oleh perubahan beban.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit mutu ISO 9001.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok penalaan sebelum membahas jebakan implementasi nyata (Bab 8-10). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat nilai akhir parameter dan periode sampling $T_s$ sehingga sulit direproduksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Saturasi Aktuator, Integrator Windup, dan Anti-Windup</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Saturasi Aktuator, Integrator Windup, dan Anti-Windup: Memahami bagaimana nilai akumulator integral terus membengkak saat aktuator sudah mentok di batas 0% atau 100% hingga Membuktikan perbedaan nyata kedua skenario pada satu uji pemanasan besar dari suhu ruang ke setpoint.</p>
<details>
<summary><h3>A. Fenomena integrator windup dan mengapa menyebabkan overshoot besar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Memahami bagaimana nilai akumulator integral terus membengkak saat aktuator sudah mentok di batas 0% atau 100%. Batas: Tidak membahas saturasi kecepatan (rate limit) aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana nilai akumulator integral terus membengkak saat aktuator sudah mentok di batas 0% atau 100%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saturasi fisik aktuator: motor 12 V tidak bisa mengeluarkan 25 V</li>
    <li>Error tetap positif lama selama pemanasan awal/lonjakan besar</li>
    <li>Suku I terisi nilai raksasa yang tidak terpakai oleh aktuator</li>
    <li>Akibat: pemanas tetap menyala 100% jauh setelah melewati setpoint</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrator windup terjadi karena umpan balik menjadi putus secara efektif selama aktuator jenuh; kontroler terus menumpuk error tanpa sadar bahwa keluaran fisiknya sudah mentok di batas maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat $u_{\text{raw}} > u_{\text{maks}}$, kelebihan $e_{\text{sat}} = u_{\text{raw}} - u_{\text{maks}}$ memicu keterlambatan keluar dari saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tungku dipanaskan dari $25\,^\circ$C ke $200\,^\circ$C; pemanas mentok 100% selama 5 menit sementara akumulator integral menumpuk hingga nilainya $400\%$. Saat suhu mencapai $200\,^\circ$C, error baru jadi nol tetapi pemanas tetap terkunci di 100% hingga suhu melambung jauh ke $235\,^\circ$C sebelum integral sempat terkuras kembali negatif! Latihan: mengapa aksi P murni tidak pernah mengalami windup? Jawaban: karena P tidak punya memori akumulator sehingga nilainya langsung nol begitu error nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas saturasi kecepatan (rate limit) aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masalah nomor 1 dalam implementasi PID nyata. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan perintah <code>clamp(u, 0, 100)</code> hanya di keluaran akhir tanpa menghentikan atau mengoreksi akumulator integral.</p>
</details>
<details>
<summary><h3>B. Anti-windup metode clamping (conditional integration)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Menghentikan penjumlahan integral secara cerdas hanya ketika keluaran sudah jenuh dan error masih mendorong makin dalam ke arah jenuh. Batas: Tidak membahas model anti-windup berbasis observer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghentikan penjumlahan integral secara cerdas hanya ketika keluaran sudah jenuh dan error masih mendorong makin dalam ke arah jenuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pembekuan: output jenuh DAN tanda <code>error</code> sama dengan tanda saturasi</li>
    <li>Keunggulan: sangat ringan dan mudah ditulis dalam 3 baris kode</li>
    <li>Kelemahan kecil: agak lambat saat setpoint diganti ke arah berlawanan ketika penuh</li>
    <li>Pengujian transisi keluar dari saturasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Conditional integration (clamping) membekukan pembaruan integral tepat saat perintah sudah mentok dan error masih mencoba mendorong lebih jauh, tetapi tetap mengizinkan integral bergerak turun begitu error berubah tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Update integral hanya jika <code>(not saturated) or (sign(e) != sign(u_raw - u_sat))</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemanas mentok di $100\%$ dan suhu masih di bawah target ($e > 0$): integral dibekukan. Begitu suhu sedikit melewati target ($e < 0$), tanda error berlawanan arah saturasi sehingga integral segera diizinkan turun kembali. Latihan: mengapa membekukan integral secara mutlak hanya dengan <code>if (u == 100) skip</code> bisa menyebabkan macet permanen? Jawaban: karena saat suhu melewati target, integral tidak boleh dibekukan agar bisa melepaskan daya pemanas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model anti-windup berbasis observer.</p>
  <h4>Keterkaitan</h4>
  <p>Metode paling populer untuk mikrokontroler. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan update integral saat output jenuh tanpa memeriksa apakah error sudah berbalik tanda.</p>
</details>
<details>
<summary><h3>C. Anti-windup metode back-calculation (tracking)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Menyalurkan balik selisih antara keluaran tak-terbatas ($u_{\text{raw}}$) dan keluaran tersaturasi ($u_{\text{sat}}$) untuk menguras integral secara mulus. Batas: Tidak membahas sintesis anti-windup LMI modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyalurkan balik selisih antara keluaran tak-terbatas ($u_{\text{raw}}$) dan keluaran tersaturasi ($u_{\text{sat}}$) untuk menguras integral secara mulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal koreksi: $e_s = u_{\text{sat}} - u_{\text{raw}}$</li>
    <li>Konstanta waktu pelacakan $T_t$ (umumnya $T_t = \sqrt{T_i T_d}$ untuk PID, atau $T_t \approx T_i$ untuk PI)</li>
    <li>Persamaan: $\dot{I} = K_i e + \frac{1}{T_t}(u_{\text{sat}} - u_{\text{raw}})$</li>
    <li>Keunggulan bekerja mulus bahkan saat gangguan eksternal atau override manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Back-calculation secara aktif menarik nilai akumulator integral menuju batas fisik yang benar melalui umpan balik proporsional terhadap besar kelebihan saturasi $u_{\text{sat}} - u_{\text{raw}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I[k] = I[k-1] + T_s \big(K_i e[k] + \frac{1}{T_t}(u_{\text{sat}} - u_{\text{raw}})\big)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $u_{\text{raw}} = 140\%$ dan batas fisik $u_{\text{sat}} = 100\%$, selisih $-40\%$ dikalikan $1/T_t$ terus menekan integral agar cepat kembali wajar sehingga pemanas turun dari 100% tepat saat mendekati target. Latihan: apa yang terjadi jika $T_t$ dipilih terlalu kecil mendekati $0$? Jawaban: umpan balik terlalu agresif sehingga nilai integral berfluktuasi akibat noise pada suku D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis anti-windup LMI modern.</p>
  <h4>Keterkaitan</h4>
  <p>Standar kontrol industri untuk loop multi-aktuator dan override. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda $(u_{\text{raw}} - u_{\text{sat}})$ yang justru memperparah windup menjadi ledakan tak terhingga.</p>
</details>
<details>
<summary><h3>D. Pembatasan akumulator integral dan skala aman</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Menambahkan pengaman sederhana batas atas-bawah khusus untuk suku integral $[I_{\text{min}}, I_{\text{maks}}]$. Batas: Tidak membahas proteksi hardware sekering termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan pengaman sederhana batas atas-bawah khusus untuk suku integral $[I_{\text{min}}, I_{\text{maks}}]$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan $I_{\text{maks}} \le u_{\text{maks}}$ dan $I_{\text{min}} \ge u_{\text{min}}$</li>
    <li>Penggunaan tipe <code>float</code> atau <code>double</code> tanpa risiko overflow integer</li>
    <li>Pencegahan pembagian nol saat <code>Ti == 0</code></li>
    <li>Kombinasi batas keras integral dengan back-calculation</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selain anti-windup dinamis, membatasi nilai absolut akumulator integral di dalam rentang kerja aktuator bertindak sebagai jaring pengaman terakhir terhadap kondisi anomali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaring pengaman: <code>I = clamp(I, u_min, u_max)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengendali pemanas 0-100%, nilai integral tidak pernah boleh menyimpan lebih dari $100\%$ atau kurang dari $0\%$ (karena pemanas tidak bisa mendinginkan aktif). Latihan: mengapa <code>I_min = 0</code> penting pada pemanas satu arah (tanpa pendingin)? Jawaban: agar suhu yang terlalu tinggi sesaat tidak menumpuk nilai integral negatif besar yang menghambat pemanas saat suhu kembali turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi hardware sekering termal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8.B dan Bab 8.C. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <code>I_min = -100</code> pada aktuator pemanas searah yang hanya bekerja pada rentang $0\text{--}100\%$.</p>
</details>
<details>
<summary><h3>E. Perbandingan visual respons dengan dan tanpa anti-windup</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Membuktikan perbedaan nyata kedua skenario pada satu uji pemanasan besar dari suhu ruang ke setpoint. Batas: Tidak membahas pengujian otomasi CI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan perbedaan nyata kedua skenario pada satu uji pemanasan besar dari suhu ruang ke setpoint.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tanpa anti-windup: overshoot tinggi dan settling lama</li>
    <li>Uji dengan clamping: pemulihan cepat tepat saat mendekati target</li>
    <li>Uji dengan back-calculation: transisi keluar saturasi halus</li>
    <li>Indikator verifikasi: grafik <code>I_term</code> tidak pernah melampaui <code>u_maks</code></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengamati plot terpisah dari <code>P_term</code>, <code>I_term</code>, <code>D_term</code>, dan <code>u_sat</code> adalah cara tercepat membuktikan bahwa anti-windup benar-benar berfungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus uji: pada lonjakan setpoint 50% rentang, <code>I_term</code> tetap berada di pita wajar $[u_{\text{min}}, u_{\text{maks}}]$ dan tidak ada ekor overshoot berkepanjangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penambahan clamping pada tungku memangkas overshoot lonjakan besar dari $+35\,^\circ$C menjadi hanya $+3\,^\circ$C dan mempercepat waktu tenang lebih dari setengahnya. Latihan: komponen log mana yang paling membantu mendiagnosis apakah overshoot disebabkan oleh windup atau oleh $K_p$ terlalu besar? Jawaban: plot nilai <code>I_term</code> terhadap waktu tepat saat PV melewati setpoint.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian otomasi CI.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok anti-windup sebelum masuk ke fitur praktis industri (Bab 9). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya merekam grafik PV tanpa mencatat kontribusi <code>P</code>, <code>I</code>, dan <code>D</code> terpisah saat melakukan debugging.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Fitur Industri: Setpoint Weighting, Bumpless Transfer, dan Deadband</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 5 subbab (A s.d. E) dengan fokus pada Fitur Industri: Setpoint Weighting, Bumpless Transfer, dan Deadband: Memisahkan respons penolakan gangguan dari respons perubahan setpoint menggunakan dua derajat kebebasan (2-DOF PID) hingga Mengendalikan proses yang memiliki dua aktuator berbeda arah atau membutuhkan nilai bias nominal.</p>
<details>
<summary><h3>A. Setpoint weighting ($b$ dan $c$) untuk meredam lonjakan respons target</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Memisahkan respons penolakan gangguan dari respons perubahan setpoint menggunakan dua derajat kebebasan (2-DOF PID). Batas: Tidak membahas gain scheduling multi-titik (lihat Bab 12.C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan respons penolakan gangguan dari respons perubahan setpoint menggunakan dua derajat kebebasan (2-DOF PID).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 2-DOF PID dengan bobot $b \in [0, 1]$ pada P dan $c \in [0, 1]$ pada D</li>
    <li>Memilih $c = 0$ (derivative-on-measurement) untuk menghindari tendangan derivatif</li>
    <li>Memilih $b < 1$ guna menekan overshoot saat setpoint berubah mendadak</li>
    <li>Keterkaitan bobot $b$ dengan metode penalaan SIMC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setpoint weighting memberi fleksibilitas agar kontroler tetap tangkas menolak gangguan beban tanpa mengayunkan keluaran secara berlebihan setiap kali operator mengubah nilai target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u(t) = K_p(b r - y) + K_i \int (r - y)\,dt + K_d \frac{d}{dt}(c r - y)$. Jika $b = 1, c = 1$ kembali ke PID standar 1-DOF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $K_p = 3$, $b = 0,5$, $c = 0$, kenaikan setpoint mendadak $\Delta r = +10$ hanya menghasilkan lonjakan proporsional $3 \times 0,5 \times 10 = 15$ (setengah dari $30$ bila $b = 1$). Latihan: gangguan beban memengaruhi $y$ atau $r$? Jawaban: memengaruhi $y$, sehingga penolakan gangguan tetap menggunakan $K_p$ penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gain scheduling multi-titik (lihat Bab 12.C).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi anti-windup Bab 8 dan filter derivatif Bab 4. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan nilai $K_p$ terlalu kecil demi meredam overshoot setpoint, padahal cukup menurunkan bobot $b$.</p>
</details>
<details>
<summary><h3>B. Bumpless transfer saat berpindah mode Manual ke Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Mencegah hentakan aktuator ketika operator mengembalikan kendali dari mode manual ke mode PID otomatis. Batas: Tidak membahas protokol komunikasi SCADA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hentakan aktuator ketika operator mengembalikan kendali dari mode manual ke mode PID otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa lonjakan output terjadi saat pindah ke Auto bila integral masih menyimpan nilai lama</li>
    <li>Rumus inisialisasi integral: $I = u_{\text{manual}} - P - D$</li>
    <li>Penyelarasan tracking mode saat PID berada di status Manual</li>
    <li>Uji verifikasi transisi mulus di panel HMI/PLC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bumpless transfer menjamin keluaran kontroler PID tepat sama dengan keluaran manual sesaat sebelum perpindahan mode, sehingga aktuator tidak melompat kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mode Manual: $I(k) \leftarrow u_{\text{manual}}(k) - K_p(b r(k) - y(k)) - D(k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mode manual, bukaan katup $u_{\text{manual}} = 45\%$, $P = 5\%$, $D = 0\%$. Sesaat sebelum pindah ke Auto, integral diinisialisasi ke $I = 45 - 5 - 0 = 40\%$. Latihan: apa yang terjadi jika pada kondisi tersebut $I$ dibiarkan nol? Jawaban: katup langsung melompat turun dari $45\%$ ke $5\%$ (bump $-40\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol komunikasi SCADA.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib diimplementasikan bersama velocity form Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mereset akumulator integral ke nol setiap kali operator menekan tombol Auto.</p>
</details>
<details>
<summary><h3>C. Deadband error dan pembatasan laju perubahan output (slew-rate limit)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Melindungi katup mekanis, relai, dan kontaktor dari keausan akibat osilasi kecil maupun perintah mendadak. Batas: Tidak membahas model gesekan statis Stribeck secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi katup mekanis, relai, dan kontaktor dari keausan akibat osilasi kecil maupun perintah mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deadband error: mengabaikan $|e| < e_{\text{db}}$ di sekitar setpoint</li>
    <li>Risiko osilasi siklus batas (limit cycle) jika deadband terlalu lebar</li>
    <li>Slew-rate limiter $|\Delta u| \le \Delta u_{\max}$ per siklus sampling</li>
    <li>Pemilihan hysteresis untuk keluaran on-off/relai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deadband mencegah aktuator terus bergerak karena derau sensor mikro, sementara pembatas laju menjaga agar perubahan daya tidak merusak motor, pemanas, atau katup pneumatik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deadband: $e_{\text{eff}} = 0$ jika $|e| \le e_{\text{db}}$. Slew limit: $u_k = u_{k-1} + \text{clip}(u^*_k - u_{k-1}, -\Delta u_{\max}, +\Delta u_{\max})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: termokopel memiliki noise $\pm 0,2\,^\circ$C. Memasang deadband $\pm 0,3\,^\circ$C mencegah SSR berbunyi terus di sekitar titik tunak. Latihan: bila katup hanya boleh bergerak maksimal $2\%$ per detik dan $T_s = 0,1$ s, berapa $\Delta u_{\max}$? Jawaban: $0,2\%$ per siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model gesekan statis Stribeck secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keawetan aktuator di studi kasus Bab 14-15. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deadband lebar untuk menyembunyikan masalah penalaan $K_p$ yang terlalu agresif.</p>
</details>
<details>
<summary><h3>D. Batas keluaran (clamping) dan pengamanan fail-safe sensor putus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Merancang logika pengaman bila sensor terlepas, bernilai NaN, atau keluar rentang pengukuran fisik. Batas: Tidak mencakup standar keselamatan fungsional SIL/IEC 61508.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang logika pengaman bila sensor terlepas, bernilai NaN, atau keluar rentang pengukuran fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi wire-break (misal arus 4-20 mA turun di bawah $3,6$ mA)</li>
    <li>Peralihan otomatis ke mode aman (fail-safe output, misal pemanas 0%)</li>
    <li>Mencegah propagasi nilai <code>NaN</code>/<code>Inf</code> ke dalam akumulator integral</li>
    <li>Alarm diagnostik dan prosedur pemulihan manual operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontroler PID di lapangan harus tahan terhadap kegagalan perangkat keras; jika sensor putus, PID tidak boleh menafsirkan suhu $0\,^\circ$C lalu memanaskan tungku pada daya $100\%$ tanpa henti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika <code>not isfinite(PV)</code> atau <code>PV < PV_min_fault</code>: set <code>mode = FAULT</code>, <code>u = u_safe</code>, bekukan <code>I</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor PT100 putus sehingga pembacaan melompat ke $999\,^\circ$C atau $-200\,^\circ$C. Rutin fail-safe langsung mematikan kontaktor pemanas (<code>u_safe = 0%</code>) dan menyalakan alarm. Latihan: mengapa pemeriksaan <code>isnan()</code> penting pada kode float C? Jawaban: satu nilai <code>NaN</code> akan meracuni variabel integral selamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar keselamatan fungsional SIL/IEC 61508.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi implementasi perangkat lunak Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membatasi nilai <code>u</code> di akhir fungsi PID tanpa memeriksa validitas pembacaan <code>PV</code>.</p>
</details>
<details>
<summary><h3>E. Penanganan asimetri pemanas-pendingin (split-range) dan kompensasi bias</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Mengendalikan proses yang memiliki dua aktuator berbeda arah atau membutuhkan nilai bias nominal. Batas: Tidak membahas katup tiga arah hidraulik khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengendalikan proses yang memiliki dua aktuator berbeda arah atau membutuhkan nilai bias nominal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Output bipolar $u \in [-100\%, +100\%]$ untuk pemanas (+) dan pendingin (-)</li>
    <li>Pemisahan rentang (split-range) dengan pita mati kecil di sekitar nol</li>
    <li>Nilai bias (feedforward manual $u_0$) saat $K_i = 0$ atau saat startup</li>
    <li>Penyetelan penguatan berbeda bila daya pemanas dan pendingin tidak simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak proses termal memakai elemen pemanas listrik dan kipas/pendingin terpisah sehingga kontroler harus memetakan satu sinyal PID menjadi dua perintah aktuator yang tidak saling melawan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $u > u_{\text{db}}$: pemanas $= u$, pendingin $= 0$. Untuk $u < -u_{\text{db}}$: pemanas $= 0$, pendingin $= |u|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaktor jaket air, saat $u = +30\%$ katup uap dibuka $30\%$ dan katup air dingin ditutup penuh ($0\%$). Saat $u = -20\%$, katup uap $0\%$ dan air dingin $20\%$. Latihan: apa akibatnya jika pemanas dan pendingin sama-sama aktif pada $u = 0$? Jawaban: pemborosan energi dan osilasi di sekitar nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas katup tiga arah hidraulik khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke arsitektur lanjutan Bab 12. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memberi jeda mati kecil di sekitar nol sehingga pemanas dan pendingin bertarung terus-menerus.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Diskretisasi PID: Euler, Backward Difference, dan Tustin</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Diskretisasi PID: Euler, Backward Difference, dan Tustin: Menentukan frekuensi eksekusi loop PID agar kinerja setara kontroler kontinu tanpa memboroskan CPU hingga Menganalisis bagaimana resolusi sensor dan aktuator membatasi kinerja loop PID digital.</p>
<details>
<summary><h3>A. Pemilihan periode sampling $T_s$ berdasarkan dinamika plant</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Menentukan frekuensi eksekusi loop PID agar kinerja setara kontroler kontinu tanpa memboroskan CPU. Batas: Tidak membahas teori aliasing filter anti-aliasing orde tinggi secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan frekuensi eksekusi loop PID agar kinerja setara kontroler kontinu tanpa memboroskan CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis: $f_s = 10$ hingga $20$ kali bandwidth loop tertutup</li>
    <li>Kaitan $T_s$ dengan konstanta waktu $\tau$ dan waktu tunda $L$</li>
    <li>Risiko $T_s$ terlalu lambat (keterlambatan fasa tambahan $T_s/2$)</li>
    <li>Risiko $T_s$ terlalu cepat (resolusi derivatif buruk dan noise teramplifikasi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontroler digital membaca sensor dan memperbarui aktuator secara periodik setiap $T_s$ detik; periode sampling yang tepat menyeimbangkan kestabilan fasa dan ketelitian numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan awal: $0,05\tau \le T_s \le 0,1\tau$ (atau minimal $T_s \le 0,1 L$ bila waktu tunda dominan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor DC dengan konstanta waktu mekanik $\tau = 0,2$ s sebaiknya disampel pada $T_s = 0,01$ s ($100$ Hz) hingga $0,02$ s ($50$ Hz). Latihan: jika sebuah oven lambat memiliki $\tau = 300$ s, apakah perlu disampel pada $1000$ Hz? Jawaban: tidak; $T_s = 1$ s hingga $5$ s sudah sangat memadai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori aliasing filter anti-aliasing orde tinggi secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi seluruh diskretisasi Bab 10 dan kode C Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>delay()</code> variabel atau sampling tidak teratur di loop utama mikrokontroler.</p>
</details>
<details>
<summary><h3>B. Aproksimasi integral: forward Euler, backward Euler, dan trapesium (Tustin)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Mengubah suku integral kontinu menjadi persamaan beda yang stabil dan akurat pada sistem digital. Batas: Tidak membahas metode integrasi Runge-Kutta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah suku integral kontinu menjadi persamaan beda yang stabil dan akurat pada sistem digital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Forward Euler: $I_k = I_{k-1} + K_i T_s e_{k-1}$</li>
    <li>Backward Euler: $I_k = I_{k-1} + K_i T_s e_k$</li>
    <li>Trapesium (Tustin): $I_k = I_{k-1} + K_i \frac{T_s}{2}(e_k + e_{k-1})$</li>
    <li>Perbandingan akurasi dan kestabilan numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi Tustin (bilinear) memiliki galat pemotongan lebih kecil dan memetakan bidang-s stabil tepat ke dalam lingkaran satuan bidang-z sehingga paling banyak direkomendasikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tustin: $I(k) = I(k-1) + \frac{K_i T_s}{2}[e(k) + e(k-1)]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $K_i = 0,5$, $T_s = 0,1$ s, $e_{k-1} = 2$, $e_k = 4$, nilai kenaikan integral Tustin adalah $0,5 \times 0,05 \times (2+4) = 0,15$. Latihan: bandingkan dengan backward Euler! Jawaban: $0,5 \times 0,1 \times 4 = 0,20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode integrasi Runge-Kutta.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada struktur kode Bab 11. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien integral dengan $T_s$, sehingga nilai integral bergantung pada kecepatan CPU.</p>
</details>
<details>
<summary><h3>C. Diskretisasi derivatif terfilter (Tustin dan backward difference)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Menghasilkan suku derivatif diskrit yang selalu stabil secara numerik dan tahan derau sensor. Batas: Tidak membahas filter notch digital untuk resonansi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan suku derivatif diskrit yang selalu stabil secara numerik dan tahan derau sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivatif murni $\frac{y_k - y_{k-1}}{T_s}$ sangat rentan lonjakan noise</li>
    <li>Backward difference pada filter $\frac{K_d s}{1 + T_f s}$</li>
    <li>Bentuk Tustin untuk filter derivatif orde-1</li>
    <li>Kestabilan koefisien rekursif $a = \frac{T_f}{T_f + T_s}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskretisasi derivatif harus selalu menyertakan filter lolos-rendah dengan konstanta waktu $T_f = T_d / N$ (umumnya $N = 8\text{--}20$) agar pole digital berada di dalam lingkaran satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Backward difference (derivative-on-measurement): $D_k = \frac{T_f}{T_f + T_s} D_{k-1} - \frac{K_d}{T_f + T_s}(y_k - y_{k-1})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $T_d = 0,5$ s, $N = 10$ ($T_f = 0,05$ s), $T_s = 0,01$ s, $K_d = 1,0$, maka $D_k = \frac{0,05}{0,06} D_{k-1} - \frac{1,0}{0,06}(y_k - y_{k-1}) \approx 0,833 D_{k-1} - 16,67(y_k - y_{k-1})$. Latihan: apa yang terjadi jika $T_f = 0$? Jawaban: kembali menjadi beda mundur tanpa filter yang sangat berisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter notch digital untuk resonansi mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep Bab 4.B dalam bentuk kode siap pakai. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>Tustin</code> dengan $T_f < T_s / 2$ tanpa memeriksa osilasi kutub negatif $z \approx -1$.</p>
</details>
<details>
<summary><h3>D. Menjaga waktu sampling deterministik menggunakan timer interrupt</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Memastikan jeda antar siklus PID tetap seragam (jitter rendah) agar hitungan integral dan derivatif akurat. Batas: Tidak membahas konfigurasi register timer spesifik satu seri chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan jeda antar siklus PID tetap seragam (jitter rendah) agar hitungan integral dan derivatif akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya jitter pada loop utama berbasis polling</li>
    <li>Pola arsitektur ISR timer menetapkan flag dan loop utama mengeksekusi PID</li>
    <li>Alternatif RTOS periodic task (<code>vTaskDelayUntil</code>)</li>
    <li>Pengukuran aktual <code>dt</code> dan batas pengaman jika terjadi overrun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas pengendalian digital bergantung pada keseragaman $T_s$; jika $T_s$ berubah-ubah karena komunikasi UART atau layar LCD, aksi D akan melonjak liar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur selisih timer perangkat keras: $T_{s,\text{aktual}} = (t_k - t_{k-1})$; aktifkan flag overrun bila $T_{s,\text{aktual}} > 1,2 T_{s,\text{target}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika mikrokontroler STM32 menjalankan PID $100$ Hz dari interrupt TIM6 ($10$ ms), fungsi PID tidak boleh memanggil <code>printf</code> blocking di dalam ISR. Latihan: mengapa <code>vTaskDelayUntil</code> lebih baik daripada <code>vTaskDelay</code>? Jawaban: <code>vTaskDelayUntil</code> menjaga jadwal periodik tetap tanpa tergeser durasi eksekusi tugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi register timer spesifik satu seri chip.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan implementasi C Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>HAL_Delay(10)</code> di akhir <code>while(1)</code> sehingga waktu eksekusi PID menambah panjang periode aktual.</p>
</details>
<details>
<summary><h3>E. Efek kuantisasi ADC/PWM dan presisi bilangan (float vs fixed-point)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Menganalisis bagaimana resolusi sensor dan aktuator membatasi kinerja loop PID digital. Batas: Tidak membahas arsitektur DSP SIMD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana resolusi sensor dan aktuator membatasi kinerja loop PID digital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar langkah kuantisasi $q = V_{\text{ref}} / 2^n$ pada ADC</li>
    <li>Amplifikasi noise kuantisasi oleh suku derivatif $K_d / T_s$</li>
    <li>Kelebihan <code>float</code> (IEEE-754 32-bit) vs <code>double</code> vs <code>fixed-point</code></li>
    <li>Kapan <code>fixed-point</code> masih diperlukan pada MCU tanpa FPU</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensor beresolusi rendah (misal 8-bit atau 10-bit) menghasilkan tangga diskrit kecil yang bila dibagi $T_s$ kecil akan memicu hentakan tajam pada sinyal derivatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat kuantisasi RMS $\approx q / \sqrt{12}$. Lonjakan D akibat 1 LSB $= K_d \cdot q / T_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 10-bit dengan rentang $0\text{--}100\,^\circ$C memiliki $q \approx 0,1\,^\circ$C. Jika $T_s = 0,01$ s dan $K_d = 0,5$, perubahan 1 LSB menghasilkan lonjakan $D = 0,5 \times 0,1 / 0,01 = 5\%$ pada daya pemanas. Latihan: bagaimana meredam lonjakan ini? Jawaban: perbesar $T_s$ sesuai dinamika termal atau tambahkan filter $T_f$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur DSP SIMD.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup landasan numerik sebelum menulis kode di Bab 11. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>int16_t</code> untuk akumulator integral tanpa memeriksa risiko overflow tanda (wrap-around).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Implementasi Kode PID: Positional Form dan Velocity Form</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Implementasi Kode PID: Positional Form dan Velocity Form: Menulis struktur data dan fungsi C/Python bersih untuk PID posisional standar industri hingga Memvalidasi skala satuan, orientasi aktuator, dan frekuensi PWM sebelum menutup umpan balik.</p>
<details>
<summary><h3>A. Bentuk posisional (positional form) lengkap dengan anti-windup</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Menulis struktur data dan fungsi C/Python bersih untuk PID posisional standar industri. Batas: Tidak membahas pustaka pihak ketiga CMSIS-DSP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis struktur data dan fungsi C/Python bersih untuk PID posisional standar industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel state: <code>integrator</code>, <code>prev_meas</code>, <code>prev_deriv</code>, <code>prev_error</code></li>
    <li>Urutan eksekusi: hitung <code>P</code>, <code>D</code> (filtered, derivative-on-measurement), <code>I</code> (Tustin)</li>
    <li>Penerapan clamping & back-calculation anti-windup</li>
    <li>Pengembalian nilai output terbatas <code>[u_min, u_max]</code></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PID posisional menghitung langsung nilai absolut perintah aktuator $u(k)$ dan mudah dipahami serta di-debug menggunakan log grafik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pseudokode: <code>u_unsat = P + I + D; u = clamp(u_unsat, u_min, u_max); I += Kb * Ts * (u - u_unsat);</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>typedef struct { float kp, ki, kd, tf, kb, ts, umin, umax, I, prev_y, D; } PID_t;</code>. Dengan satu struct per loop, kode yang sama dapat melayani banyak zona suhu sekaligus tanpa variabel global bertabrakan. Latihan: mengapa variabel state wajib diinisialisasi ke nol saat startup? Jawaban: memori stack/heap tidak terinisialisasi berisi angka acak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pustaka pihak ketiga CMSIS-DSP.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi template dasar studi kasus Bab 14 dan 15. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan variabel <code>prev_error</code> atau <code>integrator</code> sebagai <code>static</code> di dalam fungsi sehingga tidak bisa dipakai ulang untuk dua motor.</p>
</details>
<details>
<summary><h3>B. Bentuk inkremental (velocity form) untuk aktuator berintegrator</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Menulis persamaan beda $\Delta u(k)$ yang secara alami tahan terhadap windup dan mempermudah bumpless transfer. Batas: Tidak mencakup versi velocity form dengan filter derivatif orde-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis persamaan beda $\Delta u(k)$ yang secara alami tahan terhadap windup dan mempermudah bumpless transfer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi $\Delta u(k) = u(k) - u(k-1)$ dari PID posisional</li>
    <li>Keunggulan alami: tidak membutuhkan akumulator integral terpisah</li>
    <li>Penggunaan ideal untuk motor stepper, katup bermotor, dan sistem dengan batas laju</li>
    <li>Batasan: tidak bisa bekerja murni sebagai P-only tanpa bias eksternal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Velocity form hanya menghitung selisih perubahan keluaran per siklus sehingga keluaran cukup dijumlahkan dan dibatasi langsung pada posisi akhir aktuator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta u_k = K_p(e_k - e_{k-1}) + K_i T_s e_k + \frac{K_d}{T_s}(e_k - 2e_{k-1} + e_{k-2})$; lalu $u_k = \text{clamp}(u_{k-1} + \Delta u_k, u_{\min}, u_{\max})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika aktuator sudah jenuh di $u_{k-1} = 100\%$ dan $\Delta u_k = +2\%$, clamping menjaga $u_k = 100\%$ tanpa ada akumulator integral yang terus membengkak. Latihan: apa yang terjadi begitu $e_k$ berubah negatif? Jawaban: $\Delta u_k$ segera negatif dan $u_k$ langsung turun dari $100\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup versi velocity form dengan filter derivatif orde-2.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif langsung dari bentuk posisional Bab 11.A. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan perintah <code>clamp</code> pada <code>du</code> saja tetapi lupa membatasi total <code>u</code>.</p>
</details>
<details>
<summary><h3>C. Uji unit (unit test) dan verifikasi kode sebelum dihubungkan ke perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Membangun skenario uji otomatis pada PC agar bug tanda, pembagian nol, atau overflow tertangkap sebelum merusak mesin. Batas: Tidak membahas Hardware-in-the-Loop (HIL) berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun skenario uji otomatis pada PC agar bug tanda, pembagian nol, atau overflow tertangkap sebelum merusak mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji respons langkah P-only ($K_i = K_d = 0$)</li>
    <li>Uji ramp error untuk memverifikasi laju kenaikan integral</li>
    <li>Uji saturasi dan pemulihan anti-windup (windup recovery test)</li>
    <li>Uji perlindungan <code>NaN</code>, pembagian <code>Ts = 0</code>, dan transisi Manual-Auto</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghubungkan kode PID baru langsung ke pemanas kilowatt atau motor berdaya tinggi berisiko merusak alat jika terdapat bug tanda atau konversi satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skenario wajib: (1) <code>e = +10</code>, cek <code>u = Kp*10</code>; (2) <code>Ts = 0.1, e = +1</code> selama 10 langkah, cek <code>I = Ki*1.0</code>; (3) tahan <code>u > umax</code>, lalu balik <code>e = -1</code>, cek waktu keluar saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji unit Python, jika simulasi <code>pid.step(sp=10, y=10)</code> dengan <code>prev_y=10</code> tidak menghasilkan <code>u = I</code>, artinya ada bias atau error tanda pada suku derivatif. Latihan: mengapa uji <code>sp</code> loncat mendadak saat <code>Ki = 0, Kp = 0, Kd > 0</code> penting? Jawaban: untuk memastikan derivative-on-measurement bekerja (<code>D</code> harus tetap nol!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Hardware-in-the-Loop (HIL) berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas implementasi pada Bab 14 dan 15. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji simulasi di PC dan langsung menyalakan aktuator penuh saat debugging pertama.</p>
</details>
<details>
<summary><h3>D. Pencatatan data (data logging) dan visualisasi real-time</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Merekam sinyal penting ($SP, PV, P, I, D, u_{\text{unsat}}, u$) untuk diagnosis akurat di lapangan. Batas: Tidak membahas protokol telemetri MQTT/InfluxDB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekam sinyal penting ($SP, PV, P, I, D, u_{\text{unsat}}, u$) untuk diagnosis akurat di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format CSV/serial ringan berstempel waktu (<code>t, sp, pv, p, i, d, u</code>) tanpa memblokir loop</li>
    <li>Menghindari bottleneck baudrate UART pada $f_s$ tinggi</li>
    <li>Plot terpisah komponen $P, I, D$ untuk melihat siapa pemicu osilasi</li>
    <li>Indikator cepat: jika $I$ dan $u$ berlawanan arah, curigai windup/noise</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menala PID tanpa grafik bagaikan mengemudi dengan mata tertutup; memisahkan kontribusi $P, I,$ dan $D$ pada log membuat sumber masalah terlihat dalam hitungan detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Trafik serial minimal: jika $1$ baris CSV berukuran $40$ byte dan dikirim $20$ Hz, butuh $800$ B/s ($\ge 9600$ bps; disarankan $115200$ bps).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari log terlihat $P = +5\%$, $I = +35\%$, namun $D$ berosilasi liar $\pm 40\%$. Tanpa grafik, orang mungkin menyalahkan $K_p$; padahal masalah utamanya adalah $K_d$ dan kurangnya filter. Latihan: mengapa pengiriman log lebih baik dilakukan dengan DMA atau ring buffer? Jawaban: agar fungsi PID tidak tertunda menunggu transmisi UART selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol telemetri MQTT/InfluxDB.</p>
  <h4>Keterkaitan</h4>
  <p>Alat bantu utama diagnostik Bab 13. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencetak <code>PV</code> dan <code>SP</code> tanpa mencetak komponen <code>P</code>, <code>I</code>, <code>D</code>, dan <code>u</code>.</p>
</details>
<details>
<summary><h3>E. Daftar periksa integrasi antarmuka sensor dan aktuator</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Memvalidasi skala satuan, orientasi aktuator, dan frekuensi PWM sebelum menutup umpan balik. Batas: Tidak mencakup desain PCB EMC/EMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi skala satuan, orientasi aktuator, dan frekuensi PWM sebelum menutup umpan balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji gerak manual pada $10\%, 25\%, 50\%$ untuk memastikan arah respons benar</li>
    <li>Kalibrasi titik nol (offset) dan penguatan sensor terhadap alat ukur rujukan</li>
    <li>Pemilihan frekuensi PWM yang tepat bagi driver motor atau SSR</li>
    <li>Pemeriksaan isolasi listrik agar noise daya tidak masuk ke sinyal analog sensor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar kegagalan komisioning PID bukan berasal dari rumus kontroler, melainkan dari kabel sensor terbalik, skala ADC keliru, atau grounding bising.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 langkah: (1) pastikan <code>PV</code> naik saat sensor dipanaskan/motor diputar tangan; (2) pastikan aktuator merespons positif saat <code>u</code> manual dinaikkan; (3) baru aktifkan mode Auto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada driver motor DC 12 V, jika kabel encoder fase A dan B terbalik, pembacaan kecepatan bernilai negatif saat motor maju sehingga loop tertutup langsung mendorong motor ke kecepatan maksimum. Latihan: bagaimana mengecek ini dalam 5 detik? Jawaban: jalankan mode manual <code>u = +20%</code> dan periksa apakah tanda <code>PV</code> positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain PCB EMC/EMI.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kode Bab 11 ke studi kasus Bab 14-15. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan mode Auto tanpa melakukan uji manual singkat terlebih dahulu.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Arsitektur Lanjutan Berbasis PID: Cascade, Feedforward, dan Gain Scheduling</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Arsitektur Lanjutan Berbasis PID: Cascade, Feedforward, dan Gain Scheduling: Mempercepat penolakan gangguan lokal dengan memasang lup dalam (cepat) di dalam lup luar (lambat) hingga Mengambil keputusan rekayasa rasional berdasarkan kompleksitas interaksi multi-variabel dan batasan sistem.</p>
<details>
<summary><h3>A. Kontrol kaskade (cascade control) dua lup bersarang</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Mempercepat penolakan gangguan lokal dengan memasang lup dalam (cepat) di dalam lup luar (lambat). Batas: Tidak membahas arsitektur MPC multi-variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mempercepat penolakan gangguan lokal dengan memasang lup dalam (cepat) di dalam lup luar (lambat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur master (lup luar, misal suhu produk) dan slave (lup dalam, misal suhu pemanas/arus motor)</li>
    <li>Syarat mutlak: dinamika lup dalam minimal $3$ hingga $5$ kali lebih cepat dari lup luar</li>
    <li>Urutan penalaan: selalu tala lup dalam sampai stabil dahulu, baru lup luar</li>
    <li>Penerapan umum pada motor DC (arus $\rightarrow$ kecepatan $\rightarrow$ posisi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontrol kaskade meredam gangguan yang terjadi dekat aktuator (seperti fluktuasi tegangan listrik atau tekanan uap) sebelum gangguan tersebut sempat mengacaukan variabel utama proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$r_{\text{slave}}(t) = u_{\text{master}}(t)$; $u_{\text{aktual}}(t) = u_{\text{slave}}(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengendali posisi lengan robot, lup arus/torsi berjalan pada $10$ kHz, lup kecepatan $1$ kHz, dan lup posisi $200$ Hz. Gangguan gesekan atau fluktuasi tegangan baterai langsung diselesaikan oleh lup dalam. Latihan: bolehkah lup luar ditala lebih agresif sebelum lup dalam stabil? Jawaban: tidak, karena lup luar akan menganggap ketidakstabilan lup dalam sebagai bagian dari plant.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur MPC multi-variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk meningkatkan studi kasus Bab 14-15. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan kedua lup memiliki kecepatan serupa sehingga keduanya saling berosilasi (hunting).</p>
</details>
<details>
<summary><h3>B. Kombinasi PID dengan feedforward untuk gangguan terukur</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Memperbaiki respons terhadap perubahan beban yang dapat diukur sebelum error sempat membesar. Batas: Tidak membahas model adaptif real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki respons terhadap perubahan beban yang dapat diukur sebelum error sempat membesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip feedforward: $u = u_{\text{FB}} + u_{\text{FF}}$</li>
    <li>Keunggulan: memperbaiki respons tanpa mengubah kutub kestabilan lup tertutup</li>
    <li>Kebutuhan model terbalik sederhana $G_{\text{FF}} \approx -G_d / G_p$</li>
    <li>Contoh klasik: kompensasi laju aliran masuk pada pemanas air kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Umpan balik (PID) bersifat reaktif karena menunggu error muncul terlebih dahulu; menambahkan feedforward membuat sistem bersifat proaktif terhadap perubahan target maupun gangguan terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Feedforward statis: $u_{\text{FF}} = K_{\text{FF}} \cdot d(t)$ atau $K_{\text{FF,sp}} \cdot r(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada motor DC, untuk memutar poros dengan kecepatan $\omega$, feedforward sederhana $u_{\text{FF}} = k_v \omega_{\text{ref}}$ langsung memberi tegangan kira-kira yang diperlukan; PID tinggal mengoreksi selisih kecil akibat gesekan dan beban. Latihan: mengapa feedforward murni tanpa PID jarang dipakai? Jawaban: karena kesalahan model sekecil apa pun akan meninggalkan offset permanen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model adaptif real-time.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi setpoint weighting Bab 9.A. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang penguatan feedforward terlalu besar sehingga sistem selalu melewati target (overshoot).</p>
</details>
<details>
<summary><h3>C. Gain scheduling untuk plant nonlinier lintas titik operasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Menyesuaikan parameter $(K_p, T_i, T_d)$ secara halus ketika dinamika proses berubah menurut suhu, kecepatan, atau bukaan katup. Batas: Tidak membahas teori stabilitas LPV (Linear Parameter-Varying) formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan parameter $(K_p, T_i, T_d)$ secara halus ketika dinamika proses berubah menurut suhu, kecepatan, atau bukaan katup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi variabel penjadwal (scheduling variable, misal laju aliran atau sudut lengan)</li>
    <li>Pemetaan tabel parameter per zona operasi dengan interpolasi linier</li>
    <li>Mencegah lonjakan saat perpindahan tabel (bumpless parameter scheduling)</li>
    <li>Contoh: reaktor kimia, drone multi-ketinggian, katup air nonlinier</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu set parameter PID sering kali optimal hanya di sekitar satu titik operasi; gain scheduling menjembatani perubahan penguatan dan waktu tunda di seluruh rentang kerja mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpolasi linier antara titik $(x_1, K_1)$ dan $(x_2, K_2)$: $K(x) = K_1 + \frac{x - x_1}{x_2 - x_1}(K_2 - K_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tungku yang berubah dari $50\,^\circ$C hingga $400\,^\circ$C, kehilangan panas radiasi naik tajam di suhu tinggi sehingga dibutuhkan penguatan lebih besar. Dengan gain scheduling 3 zona ($50, 200, 400\,^\circ$C), waktu stabil merata di semua suhu. Latihan: mengapa perpindahan parameter harus diinterpolasi bukan melompat diskrit? Jawaban: lompatan mendadak $K_p$ memicu hentakan output aktuator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori stabilitas LPV (Linear Parameter-Varying) formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan batasan FOPDT Bab 5. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai variabel yang cepat berubah dan berisik sebagai variabel penjadwal tanpa memfilternya dulu.</p>
</details>
<details>
<summary><h3>D. Kontrol rasio dan override/selector control di industri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Memilih sinyal kendali teraman secara otomatis ketika dua sasaran operasi harus dipenuhi bersamaan. Batas: Tidak membahas koordinasi plantwide penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih sinyal kendali teraman secara otomatis ketika dua sasaran operasi harus dipenuhi bersamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip override selector: memilih <code>min(u1, u2)</code> atau <code>max(u1, u2)</code></li>
    <li>Menghindari windup pada kontroler yang sedang tidak terpilih (tracking/external reset)</li>
    <li>Konsep kontrol rasio bahan bakar-udara pada pembakaran</li>
    <li>Skenario proteksi suhu/tekanan berlebih tanpa mematikan sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada banyak instalasi industri, kontroler utama mengatur laju produksi, sementara kontroler kedua siap mengambil alih lewat pemilih minimum/maksimum jika batas keselamatan hampir terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selector: $u = \min(u_{\text{produksi}}, u_{\text{batas}})$; kedua kontroler menggunakan <code>u</code> aktual untuk anti-windup back-calculation.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa menjaga debit air $50$ L/menit, tetapi bila tekanan pipa melewati $4$ bar, kontroler tekanan mengambil alih melalui <code>min()</code> untuk mencegah pipa pecah. Latihan: apa yang terjadi pada integral kontroler yang sedang kalah bila tidak diberi tracking? Jawaban: mengalami windup berat dan terlambat kembali mengambil alih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinasi plantwide penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kembali back-calculation Bab 8. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan umpan balik status <code>u_terpilih</code> ke kontroler yang sedang tidak aktif.</p>
</details>
<details>
<summary><h3>E. Kapan PID cukup dan kapan harus beralih ke LQR atau MPC</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Mengambil keputusan rekayasa rasional berdasarkan kompleksitas interaksi multi-variabel dan batasan sistem. Batas: Tidak mengajarkan penurunan matematis persamaan Riccati LQR atau optimasi QP pada MPC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengambil keputusan rekayasa rasional berdasarkan kompleksitas interaksi multi-variabel dan batasan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan PID: sederhana, tahan banting, hanya 3 parameter inti</li>
    <li>Tanda PID mulai kewalahan: interaksi kuat MIMO, waktu tunda jauh lebih besar dari $\tau$, kendala ketat</li>
    <li>Pengenalan singkat Smith Predictor untuk waktu tunda besar ($L > \tau$)</li>
    <li>Pengenalan singkat LQR dan MPC sebagai langkah lanjutan pasca buku ini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebih dari $90\%$ lup kendali industri cukup diselesaikan dengan PID yang ditala baik beserta anti-windup dan feedforward; arsitektur lebih rumit hanya layak jika manfaatnya melebihi biaya pemodelan dan pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator waktu tunda dominan: rasio $L / \tau > 1$ menandakan PID standar mulai lambat dan layak mempertimbangkan Smith Predictor atau kontrol prediktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu ruangan atau kecepatan motor DC tunggal cukup diselesaikan dengan PID ($1$ input, $1$ output). Sebaliknya, pendaratan roket atau kolom distilasi multi-keluaran berinteraksi kuat lebih sesuai memakai LQR/MPC. Latihan: jika sebuah pemanas berosilasi karena kabel sensor longgar, apakah mengganti PID ke MPC akan memperbaiki masalah? Jawaban: tidak; perbaiki perangkat keras terlebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan penurunan matematis persamaan Riccati LQR atau optimasi QP pada MPC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup cakupan arsitektur lanjutan sebelum masuk ke diagnostik Bab 13. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kontroler kompleks pada sistem SISO sederhana yang belum selesai diidentifikasi dengan benar.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Diagnostik Gangguan Lapangan dan Daftar Periksa Komisioning</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Diagnostik Gangguan Lapangan dan Daftar Periksa Komisioning: Membedakan penyebab osilasi akibat salah tala, noise sensor, gesekan katup, atau gangguan periodik eksternal hingga Menyusun catatan parameter, batas aman, dan hasil uji agar mudah dipelihara oleh teknisi berikutnya.</p>
<details>
<summary><h3>A. Pohon keputusan diagnosis gejala osilasi pada lup PID</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Membedakan penyebab osilasi akibat salah tala, noise sensor, gesekan katup, atau gangguan periodik eksternal. Batas: Tidak membahas teknik analisis spektral FFT lintas pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penyebab osilasi akibat salah tala, noise sensor, gesekan katup, atau gangguan periodik eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Osilasi cepat bergerigi: biasanya $K_d$ terlalu tinggi atau kurang filter $T_f$</li>
    <li>Osilasi sinusoidal sedang: $K_p$ terlalu besar atau $T_i$ terlalu kecil</li>
    <li>Osilasi lambat berbentuk gergaji: gesekan statis (stiction) pada katup atau deadband terlalu lebar</li>
    <li>Osilasi yang hilang saat pindah ke mode Manual: masalah berada di dalam kontroler/loop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji pemutusan loop (berpindah sebentar ke Manual) adalah langkah pertama paling cepat untuk memastikan apakah osilasi diciptakan oleh PID itu sendiri atau berasal dari gangguan luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan uji cepat: Manual tenang & Auto berosilasi $\Rightarrow$ masalah internal lup (tuning/stiction). Manual tetap berosilasi $\Rightarrow$ gangguan eksternal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu reaktor berosilasi dengan periode $20$ menit. Saat dipindah ke Manual, suhu langsung datar dalam $5$ menit. Artinya PID perlu ditala ulang (kemungkinan $T_i$ terlalu kecil atau katup macet). Latihan: jika output <code>u</code> bergerak halus tetapi <code>PV</code> tetap diam lalu melompat tiba-tiba, apa penyebab paling mungkin? Jawaban: gesekan statis (stiction) atau backlash mekanis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik analisis spektral FFT lintas pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan log grafik Bab 11.D. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengecilkan $K_p$ tanpa membedakan apakah osilasi berasal dari gangguan beban atau stiction.</p>
</details>
<details>
<summary><h3>B. Mengatasi respons terlalu lambat atau offset yang tidak kunjung hilang</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Memeriksa akar masalah respons lamban maupun offset permanen secara sistematis. Batas: Tidak membahas perhitungan daya elemen pemanas termodinamika secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa akar masalah respons lamban maupun offset permanen secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa apakah aktuator sudah mentok di batas saturasi ($u = 100\%$)</li>
    <li>Periksa apakah $K_i$ terlalu kecil ($T_i$ terlalu besar) atau dimatikan</li>
    <li>Periksa apakah ada deadband berlebihan atau bias termal besar</li>
    <li>Periksa apakah sinyal <code>u</code> tertahan oleh slew-rate limiter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kontroler sudah memerintahkan $100\%$ tetapi <code>PV</code> tetap gagal mencapai <code>SP</code>, masalahnya adalah kekurangan kapasitas aktuator, bukan kelemahan algoritma PID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist offset: (1) cek saturasi aktuator; (2) cek nilai <code>I</code> bergerak; (3) cek <code>SP - PV</code> melampaui deadband; (4) cek arah tanda error.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemanas 200 W dipasang di tangki air 50 liter terbuka. Walaupun PID memacu daya $100\%$, suhu tertahan di $65\,^\circ$C padahal $SP = 80\,^\circ$C. Mengubah $K_p, K_i, K_d$ tidak akan menaikkan suhu. Latihan: tindakan apa yang benar? Jawaban: tambah daya pemanas atau perbaiki insulasi tangki.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan daya elemen pemanas termodinamika secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan studi kasus pemanas Bab 14. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan $K_i$ drastis saat aktuator sudah mentok di $100\%$, yang hanya memperparah windup.</p>
</details>
<details>
<summary><h3>C. Mengatasi lonjakan tajam saat perubahan setpoint atau gangguan mendadak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Memilih kombinasi penyesuaian paling tepat untuk memotong overshoot dan hentakan awal. Batas: Tidak membahas perancangan profil gerak S-curve penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi penyesuaian paling tepat untuk memotong overshoot dan hentakan awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa keberadaan derivative kick (pastikan derivative-on-measurement)</li>
    <li>Periksa efek integrator windup saat transien awal</li>
    <li>Kurangi setpoint weight $b$ (misal ke $0,5$) bila lonjakan hanya terjadi saat perubahan SP</li>
    <li>Tambahkan pembatas laju perubahan target (setpoint ramping)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah setpoint secara bertahap (ramp) sering kali menjadi solusi termudah dan paling aman di industri untuk menghindari lonjakan arus maupun tekanan tanpa mengorbankan ketangguhan penolakan gangguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ramp target: $r_k = r_{k-1} + \text{clip}(SP - r_{k-1}, -\Delta r_{\max}, +\Delta r_{\max})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tungku keramik diprogram naik $5\,^\circ$C/menit dari $30\,^\circ$C ke $500\,^\circ$C alih-alih langsung diberi step $+470\,^\circ$C. Tegangan termal berkurang drastis dan overshoot nyaris nol. Latihan: kapan <code>setpoint ramping</code> lebih tepat dibanding mengecilkan $K_p$? Jawaban: ketika kita tetap butuh penolakan gangguan yang sangat cepat saat proses sudah di target.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan profil gerak S-curve penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8 dan Bab 9.A. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan filter $PV$ terlalu berat sehingga memperkenalkan lag fasa besar dan justru memicu overshoot.</p>
</details>
<details>
<summary><h3>D. Indeks kinerja kuantitatif: IAE, ISE, ITAE, dan metrik transien</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Menilai apakah suatu setelan PID benar-benar lebih baik secara objektif daripada setelan sebelumnya. Batas: Tidak membahas optimasi numerik multi-objektif otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu setelan PID benar-benar lebih baik secara objektif daripada setelan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik waktu: rise time, settling time ($2\%$), overshoot (%), offset</li>
    <li>Indeks integral error: IAE ($\int |e|\,dt$), ISE ($\int e^2\,dt$), ITAE ($\int t|e|\,dt$)</li>
    <li>Metrik usaha kendali: Total Variation (TV) untuk mengukur keausan aktuator</li>
    <li>Kompromi Pareto antara kecepatan respons dan kehalusan sinyal kendali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan dua setelan PID memakai angka objektif (bukan sekadar perasaan mata) memastikan perbaikan kecepatan tidak diam-diam merusak motor atau katup lewat usaha kendali yang kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{IAE} = \sum |e_k| T_s$; $\text{ITAE} = \sum t_k |e_k| T_s$; $\text{TV} = \sum |u_k - u_{k-1}|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelan A menghasilkan $\text{IAE} = 12,4$ dengan $\text{TV} = 180$ (katup bergetar keras), sedangkan Setelan B menghasilkan $\text{IAE} = 13,1$ dengan $\text{TV} = 42$. Setelan B jauh lebih unggul untuk operasi tahunan. Latihan: indeks mana yang paling menghukum error yang bertahan lama? Jawaban: ITAE karena error dikalikan waktu $t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi numerik multi-objektif otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk mengevaluasi hasil studi kasus Bab 14 dan 15. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengejar waktu naik tercepat sambil mengabaikan nilai TV dan batas saturasi aktuator.</p>
</details>
<details>
<summary><h3>E. Daftar periksa komisioning dan dokumentasi akhir serah terima</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Menyusun catatan parameter, batas aman, dan hasil uji agar mudah dipelihara oleh teknisi berikutnya. Batas: Tidak membahas manajemen revisi PLC enterprise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun catatan parameter, batas aman, dan hasil uji agar mudah dipelihara oleh teknisi berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat bentuk persamaan PID (paralel vs ISA) dan satuan tiap parameter</li>
    <li>Simpan parameter akhir, nilai <code>Ts</code>, filter <code>Tf</code>, batas <code>u_min/u_max</code>, dan <code>b</code></li>
    <li>Dokumentasikan kurva step test asli serta grafik respons saat komisioning</li>
    <li>Tulis prosedur darurat untuk memindahkan sistem kembali ke mode Manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem kendali yang terdokumentasi rapi dapat dipulihkan dalam hitungan menit saat terjadi penggantian sensor atau pergantian teknisi, tanpa harus mengulang eksperimen dari nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Template arsip: <code>[Loop ID | Plant | Bentuk PID | Kp, Ti/Ki, Td/Kd, Tf | Ts | Batas u | Tanggal & Pelaksana]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencantumkan <code>Kp=2.5, Ki=0.2 s^-1, Kd=0.5 s, bentuk=PARALEL, Ts=0.05 s, Tf=0.05 s</code> menghindarkan teknisi berikutnya dari salah memasukkan <code>Ki</code> sebagai <code>Ti</code>. Latihan: mengapa mencantumkan tanggal dan suhu lingkungan saat uji penting? Jawaban: karena kinerja proses termal dapat berubah di musim atau beban produksi yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen revisi PLC enterprise.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke dua studi kasus nyata di Bab 14-15. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan parameter akhir hanya di memori RAM perangkat tanpa dicatat atau disimpan permanen.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus 1: Pengendali Suhu Pemanas (Thermal Plant)</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus 1: Pengendali Suhu Pemanas (Thermal Plant): Memodelkan sistem termal laboratorium lengkap dengan batas daya, sensor, dan jeda transportasi hingga Menguji ketangguhan loop suhu ketika terjadi gangguan kehilangan panas mendadak.</p>
<details>
<summary><h3>A. Deskripsi fisik sistem pemanas, sensor termokopel, dan SSR</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Memodelkan sistem termal laboratorium lengkap dengan batas daya, sensor, dan jeda transportasi. Batas: Tidak membahas perancangan mekanik tungku industri besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan sistem termal laboratorium lengkap dengan batas daya, sensor, dan jeda transportasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang pemanas aluminium 500 g dengan elemen cartridge heater 120 W (12 V PWM/SSR)</li>
    <li>Sensor PT100 atau termokopel tipe-K dengan pengondisi sinyal MAX31855</li>
    <li>Penggerak Solid-State Relay (SSR) mode zero-cross berbasis time-proportioning PWM</li>
    <li>Batas aman suhu maksimum 180 C dan fail-safe pemutusan daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plant termal bersifat lambat, selalu positif (hanya memanaskan aktif dan mendingin pasif ke udara ruang), serta memiliki waktu tunda nyata antara daya listrik dan pembacaan sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya rata-rata: $P_{\text{avg}} = (u / 100\%) \cdot P_{\max}$, dengan $u \in [0\%, 100\%]$ dan suhu ambien $T_{\text{amb}} = 25\,^\circ$C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada periode window SSR $T_w = 2$ s, perintah PID $u = 35\%$ berarti SSR menyala selama $0,70$ s dan mati selama $1,30$ s. Latihan: mengapa frekuensi PWM $20$ kHz tidak cocok untuk SSR zero-cross AC 50 Hz? Jawaban: satu setengah siklus AC saja berdurasi $10$ ms ($50$ Hz), sehingga SSR hanya bisa berubah kondisi setiap kelipatan $10$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanik tungku industri besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh teori Bab 1-13 pada studi kasus pertama. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan relai mekanik biasa dengan siklus pensaklaran cepat yang membuatnya aus dalam beberapa hari.</p>
</details>
<details>
<summary><h3>B. Ekstraksi model FOPDT dari uji langkah terbuka pemanas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Menurunkan nilai $K, \tau,$ dan $L$ dari data eksperimen step test pemanas secara langsung. Batas: Tidak membahas koreksi nonlinier radiasi Stefan-Boltzmann di atas 500 C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan nilai $K, \tau,$ dan $L$ dari data eksperimen step test pemanas secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilkan suhu awal pada $u_0 = 10\%$ ($y_0 = 40\,^\circ$C)</li>
    <li>Berikan langkah $\Delta u = +20\%$ hingga tunak baru $y_1 = 90\,^\circ$C</li>
    <li>Catat $t_{28,3\%} = 28$ s dan $t_{63,2\%} = 68$ s</li>
    <li>Hitung $K, \tau, L,$ serta rasio $L/\tau$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva reaksi pemanas nyata selalu memiliki keterlambatan awal ($L$) akibat perpindahan panas konduksi dari elemen pemanas menuju ujung sensor suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$K = (90 - 40)/20 = 2,5\,^\circ$C/%; $\tau = 1,5(68 - 28) = 60$ s; $L = 68 - 60 = 8$ s; $L/\tau = 0,133$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena rasio $L/\tau = 0,133 < 0,3$, proses ini sangat cocok dikendalikan dengan PID maupun PI menggunakan penalaan SIMC. Latihan: jika suhu awal $40\,^\circ$C dan target akhir $90\,^\circ$C, pada suhu berapa kita mencatat $t_{28,3\%}$ dan $t_{63,2\%}$? Jawaban: $40 + 0,283(50) = 54,15\,^\circ$C dan $40 + 0,632(50) = 71,6\,^\circ$C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi nonlinier radiasi Stefan-Boltzmann di atas 500 C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode dua titik Bab 5.B. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu tunda $L = 8$ s sehingga menala $K_p$ terlalu agresif dan memicu overshoot termal.</p>
</details>
<details>
<summary><h3>C. Perhitungan parameter PID awal (SIMC vs Ziegler-Nichols)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Membandingkan hasil penalaan lembut (SIMC) dengan agresif (Ziegler-Nichols) untuk pemanas yang sama. Batas: Tidak membahas optimasi otomatis auto-tuning di mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil penalaan lembut (SIMC) dengan agresif (Ziegler-Nichols) untuk pemanas yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penalaan SIMC untuk PI dengan pilihan $\tau_c = L = 8$ s</li>
    <li>Konversi parameter ISA ke bentuk paralel</li>
    <li>Perbandingan terhadap nilai Ziegler-Nichols reaksi proses</li>
    <li>Pemilihan periode sampling $T_s = 1$ s (cukup lambat dibanding $L = 8$ s)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem pemanas yang pendinginannya hanya pasif, penalaan SIMC lebih aman daripada Ziegler-Nichols karena mencegah overshoot besar yang sulit diturunkan kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>SIMC: $K_c = \frac{\tau}{K(\tau_c + L)} = \frac{60}{2,5(8 + 8)} = 1,5\,\%/^\circ$C; $T_i = \min(\tau, 4(\tau_c + L)) = \min(60, 64) = 60$ s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam bentuk paralel, $K_p = 1,5$, $K_i = 1,5/60 = 0,025\,\%/(^\circ\text{C}\cdot\text{s})$. Sebagai pembanding, ZN open-loop menghasilkan $K_c = 0,9 \cdot 60 / (2,5 \cdot 8) = 2,7$ (hampir dua kali lebih agresif) dan $T_i = 3,33(8) = 26,6$ s. Latihan: mengapa ZN berisiko overshoot pada pemanas? Jawaban: ZN menargetkan quarter-amplitude decay ($\%OS \approx 25\%$ atau lebih).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi otomatis auto-tuning di mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 6 dan Bab 7. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil ZN langsung pada pemanas produk sensitif panas tanpa mengecilkan $K_p$ terlebih dahulu.</p>
</details>
<details>
<summary><h3>D. Implementasi anti-windup, setpoint weighting, dan proteksi sensor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Melengkapi loop suhu dengan perlindungan praktis saat pemanasan awal (startup) dari suhu ruang. Batas: Tidak membahas kontrol PID pemanas-pendingin simultan (lihat Bab 9.E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi loop suhu dengan perlindungan praktis saat pemanasan awal (startup) dari suhu ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanasan awal dari $25\,^\circ$C ke $120\,^\circ$C akan langsung membuat $u$ jenuh di $100\%$</li>
    <li>Pengaktifan back-calculation anti-windup ($K_b = 1/T_i$ atau clamping)</li>
    <li>Pemilihan $b = 0,7$ dan $c = 0$ (derivative-on-measurement)</li>
    <li>Fail-safe <code>u = 0%</code> jika pembacaan sensor $< 0\,^\circ$C atau $> 200\,^\circ$C atau <code>NaN</code></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat pemanas dinyalakan dari dingin, selisih suhu sangat besar sehingga PID selalu jenuh di $100\%$ selama puluhan detik; tanpa anti-windup, suhu pasti melambung jauh melewati target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat <code>u_unsat > 100%</code> dan <code>e > 0</code>, hentikan penambahan akumulator integral (clamping) atau tarik mundur dengan $K_b \approx 1/T_i = 0,017\,\text{s}^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pemanasan $25\,^\circ$C $\rightarrow 120\,^\circ$C tanpa anti-windup, integral menumpuk hingga $+80\%$ dan menyebabkan overshoot $+18\,^\circ$C. Dengan anti-windup aktif, overshoot turun menjadi $< 2\,^\circ$C. Latihan: mengapa batas bawah <code>I_min = 0%</code> penting saat pendinginan aktif tidak tersedia? Jawaban: karena <code>u_min = 0%</code> tidak bisa bernilai negatif, suhu hanya turun akibat rugi panas ke udara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol PID pemanas-pendingin simultan (lihat Bab 9.E).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 dan Bab 9 secara nyata. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memasang batas deteksi kabel termokopel putus saat pengujian tanpa pengawasan.</p>
</details>
<details>
<summary><h3>E. Evaluasi respons gangguan pintu terbuka dan ringkasan metrik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Menguji ketangguhan loop suhu ketika terjadi gangguan kehilangan panas mendadak. Batas: Tidak membahas analisis energi kWh jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketangguhan loop suhu ketika terjadi gangguan kehilangan panas mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi/uji pembukaan pintu ruang pemanas selama $10$ detik</li>
    <li>Pengukuran penurunan suhu maksimum (peak dip) dan waktu pulih</li>
    <li>Perhitungan IAE dan Total Variation (TV) sebelum dan sesudah fine-tuning</li>
    <li>Dokumentasi tabel akhir parameter siap pakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas pengendali suhu yang baik tidak hanya dinilai saat pemanasan awal, tetapi terutama dari seberapa cepat ia memulihkan suhu ketika beban baru dimasukkan atau pintu dibuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target kinerja: overshoot startup $\le 2\,^\circ$C, offset tunak $< 0,3\,^\circ$C, pemulihan gangguan $< 45$ s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat pintu dibuka sehingga suhu anjlok $-6\,^\circ$C, kontroler menaikkan daya dari $28\%$ ke $42\%$ lalu pulih ke $120\,^\circ$C dalam $34$ s dengan $\text{IAE} = 112\,^\circ\text{C}\cdot\text{s}$. Latihan: jika waktu pulih masih terlalu lambat tetapi tidak ada osilasi, parameter mana yang boleh sedikit disesuaikan? Jawaban: kurangi $\tau_c$ sedikit (naikkan $K_p$ $15\text{--}20\%$) atau kecilkan $T_i$ perlahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis energi kWh jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai metrik Bab 13.D. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji perubahan setpoint tanpa menguji gangguan beban nyata.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus 2: Pengendali Kecepatan Motor DC dengan Encoder</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus 2: Pengendali Kecepatan Motor DC dengan Encoder: Memetakan sistem elektromekanik berdinamika cepat yang dikendalikan dengan PWM beresolusi tinggi hingga Menguji ketahanan kecepatan motor saat poros diberi beban gesekan atau torsi mendadak.</p>
<details>
<summary><h3>A. Deskripsi plant motor DC, driver H-bridge, dan quadrature encoder</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Memetakan sistem elektromekanik berdinamika cepat yang dikendalikan dengan PWM beresolusi tinggi. Batas: Tidak membahas kontrol medan FOC untuk motor BLDC tiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan sistem elektromekanik berdinamika cepat yang dikendalikan dengan PWM beresolusi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor DC 12 V dengan encoder kuadratur $600$ PPR (4x decoding $= 2400$ hitungan/putaran)</li>
    <li>Driver H-bridge PWM pada frekuensi $20$ kHz (di luar jangkauan dengar)</li>
    <li>Pengukuran kecepatan $\omega$ melalui perhitungan pulsa per $T_s = 10$ ms</li>
    <li>Batas aman arus dan tegangan suplai ($u \in [-100\%, +100\%]$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari pemanas, motor DC memiliki dinamika sangat cepat (puluhan hingga ratusan milidetik), bersifat dua arah (bipolar), serta rentan terhadap derau kuantisasi kecepatan encoder.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan (RPM) $= \frac{\Delta \text{count}}{2400} \cdot \frac{60}{T_s}$. Pada $T_s = 0,01$ s, $1$ hitungan $= 2,5$ RPM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dalam $10$ ms terbaca $40$ hitungan, kecepatan aktual adalah $(40/2400) \times (60/0,01) = 100$ RPM. Latihan: mengapa frekuensi PWM $20$ kHz dipilih untuk motor DC? Jawaban: agar arus kumparan mulus dan motor tidak mengeluarkan bunyi mendengung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol medan FOC untuk motor BLDC tiga fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 10-11 pada plant cepat. Rujukan: Nise (2019), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai turunan posisi mentah pada $T_s = 1$ ms sehingga 1 pulsa memicu lonjakan noise raksasa.</p>
</details>
<details>
<summary><h3>B. Identifikasi konstanta motor ($K, \tau, L$) dan filter kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Mengukur penguatan kecepatan, konstanta waktu mekanik, serta merancang filter lolos-rendah untuk sinyal RPM. Batas: Tidak membahas estimasi kecepatan berbasis observer Luenberger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur penguatan kecepatan, konstanta waktu mekanik, serta merancang filter lolos-rendah untuk sinyal RPM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji langkah manual dari PWM $20\%$ ke $40\%$ pada kondisi tanpa beban</li>
    <li>Ekstraksi $K = 3,0$ RPM/%, $\tau = 0,18$ s, dan $L \approx 0,015$ s</li>
    <li>Pemilihan filter ema ringan pada pembacaan RPM agar tetap responsif</li>
    <li>Pemeriksaan zona mati gesekan (deadzone PWM minimum saat mulai bergerak)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Motor DC murah hampir selalu memiliki gesekan statis sehingga tidak mulai berputar sebelum duty cycle melampaui nilai ambang (misal $8\%$–$12\%$ PWM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y_f(k) = \alpha y(k) + (1 - \alpha) y_f(k-1)$, misal $\alpha = 0,4$ pada $T_s = 10$ ms ($\tau_f \approx 15$ ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\Delta u = 20\%$, kecepatan naik dari $60$ RPM ke $120$ RPM ($\Delta y = 60$ RPM), sehingga $K = 3,0$ RPM/%. Waktu $t_{28,3\%} = 0,075$ s dan $t_{63,2\%} = 0,195$ s memberi $\tau = 1,5(0,12) = 0,18$ s dan $L = 0,015$ s. Latihan: mengapa filter kecepatan tidak boleh terlalu berat ($\alpha = 0,02$)? Jawaban: karena menambah keterlambatan fasa besar yang memperburuk margin kestabilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi kecepatan berbasis observer Luenberger.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.B dan Bab 10.E. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan deadzone gesekan awal sehingga integral harus menumpuk lama sebelum poros mulai berputar.</p>
</details>
<details>
<summary><h3>C. Penalaan PI + Feedforward untuk kecepatan motor DC</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Menggabungkan kompensasi feedforward linier dengan kontroler PI yang responsif dan mulus. Batas: Tidak membahas lup arus kaskade dengan sensor shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan kompensasi feedforward linier dengan kontroler PI yang responsif dan mulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa PI + Feedforward sering lebih unggul daripada PID penuh untuk kecepatan motor</li>
    <li>Feedforward kecepatan: $u_{\text{FF}} = \omega_{\text{ref}} / K$</li>
    <li>Penalaan PI SIMC dengan $\tau_c = 0,08$ s</li>
    <li>Kompensasi tanda deadzone $u_{\text{dz}} \cdot \text{sign}(\omega_{\text{ref}})$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Feedforward langsung menempatkan tegangan di dekat nilai kerja yang dibutuhkan, sehingga PI cukup mengoreksi perubahan beban gesekan dan fluktuasi tegangan baterai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u_{\text{FF}} = \frac{\omega_{\text{ref}}}{3,0}$; $K_p = \frac{\tau}{K(\tau_c + L)} = \frac{0,18}{3,0(0,08 + 0,015)} \approx 0,63\,\%/\text{RPM}$; $T_i = \min(0,18, 4(0,095)) = 0,18$ s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk target $150$ RPM, feedforward langsung memberi $u_{\text{FF}} = 50\%$ pada siklus pertama; PI tinggal menambahkan koreksi kecil bila ada beban tambahan. Latihan: berapa $K_i$ paralel dari nilai $K_p = 0,63$ dan $T_i = 0,18$ s? Jawaban: $K_i = 0,63 / 0,18 = 3,5\,\%/(\text{RPM}\cdot\text{s})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lup arus kaskade dengan sensor shunt.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan feedforward Bab 12.B dan SIMC Bab 7.A. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa suku derivatif besar pada sinyal encoder beresolusi rendah sehingga motor bergetar kasar.</p>
</details>
<details>
<summary><h3>D. Implementasi loop 100 Hz berbasis timer interrupt dan anti-windup</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Menyusun struktur eksekusi waktu nyata yang deterministik pada mikrokontroler. Batas: Tidak membahas kode driver HAL spesifik vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur eksekusi waktu nyata yang deterministik pada mikrokontroler.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Timer interrupt 100 Hz ($T_s = 0,01$ s) untuk baca delta encoder dan hitung PI</li>
    <li>Batas PWM <code>[-100%, +100%]</code> dengan pemetaan arah <code>DIR</code> dan magnitude <code>PWM</code></li>
    <li>Anti-windup back-calculation untuk mencegah overshoot saat pengereman mendadak</li>
    <li>Setpoint ramping saat perubahan arah (maju ke mundur) guna melindungi driver</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membalik target dari $+200$ RPM ke $-200$ RPM secara mendadak dapat menarik arus lonjakan tinggi yang memicu proteksi driver; pembatasan laju target menjaga umur H-bridge.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Limit perubahan target: $|\Delta r| \le 10$ RPM per siklus $10$ ms ($1000$ RPM/detik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perubahan target $+200 \rightarrow -200$ RPM dieksekusi bertahap selama $0,4$ s alih-alih $0$ s, menjaga arus puncak aman di bawah batas $5$ A. Latihan: mengapa perhitungan PID tidak boleh diletakkan bersamaan dengan update layar OLED di satu loop blocking? Jawaban: komunikasi I2C OLED dapat mengganggu ketepatan $T_s = 10$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode driver HAL spesifik vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10.D dan Bab 11.A. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan perubahan tanda <code>DIR</code> tanpa menurunkan PWM atau ramping saat motor berputar cepat.</p>
</details>
<details>
<summary><h3>E. Uji gangguan beban mendadak dan validasi akurasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Menguji ketahanan kecepatan motor saat poros diberi beban gesekan atau torsi mendadak. Batas: Tidak membahas pengujian termal jangka panjang lilitan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketahanan kecepatan motor saat poros diberi beban gesekan atau torsi mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji step setpoint $0 \rightarrow 150$ RPM dan $150 \rightarrow 80$ RPM</li>
    <li>Uji gangguan beban singkat pada poros selama $0,5$ detik</li>
    <li>Pemeriksaan pemulihan kecepatan tanpa overshoot berlebihan</li>
    <li>Pencatatan metrik rise time, settling time, droop maksimum, dan TV</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji beban singkat langsung memperlihatkan kekuatan aksi integral (yang menaikkan duty cycle secara otomatis) dan efektivitas anti-windup saat beban dilepas kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target kinerja: rise time $< 0,25$ s, overshoot $< 5\%$, droop beban pulih $< 0,3$ s, offset tunak $< 2$ RPM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat beban mendadak ditambahkan, kecepatan turun sementara $18$ RPM lalu pulih ke $150$ RPM dalam $0,22$ s sementara duty cycle naik dari $50\%$ ke $64\%$. Ketika beban dilepas, anti-windup memastikan kecepatan tidak melonjak melewati $156$ RPM. Latihan: jika kecepatan terus-menerus $10$ RPM di bawah target saat beban berat, apa yang pertama diperiksa? Jawaban: periksa apakah PWM sudah mentok di $100\%$ atau suplai daya turun (voltage sag).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian termal jangka panjang lilitan motor.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai metrik Bab 13.D. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji motor hanya tanpa beban di meja lalu berharap hasil identik saat terpasang pada roda robot berat.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Ringkasan Lintas Metode dan Panduan Memilih Strategi Penalaan</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Ringkasan Lintas Metode dan Panduan Memilih Strategi Penalaan: Membandingkan Ziegler-Nichols, Cohen-Coon, SIMC, dan Relay Autotuning pada satu tabel keputusan hingga Menunjukkan bagaimana pemahaman PID praktis mempersiapkan pembaca menuju metode kendali modern.</p>
<details>
<summary><h3>A. Matriks pemilihan metode penalaan berdasarkan sifat proses</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Membandingkan Ziegler-Nichols, Cohen-Coon, SIMC, dan Relay Autotuning pada satu tabel keputusan. Batas: Tidak membahas algoritma optimasi genetika atau machine learning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Ziegler-Nichols, Cohen-Coon, SIMC, dan Relay Autotuning pada satu tabel keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memakai SIMC/IMC (pilihan awal paling aman untuk mayoritas proses)</li>
    <li>Kapan memakai Ziegler-Nichols (perbandingan cepat atau plant toleran overshoot)</li>
    <li>Kapan memakai Cohen-Coon (rasio waktu tunda $L/\tau$ sedang hingga besar)</li>
    <li>Kapan memakai Relay Autotuning (tidak ingin atau sulit melakukan step test terbuka)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu aturan penalaan yang terbaik untuk segala kondisi; memilih metode sesuai sifat plant dan toleransi overshoot menghemat jam kerja komisioning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan cepat: $L/\tau < 0,3 \rightarrow$ SIMC/PI; $0,3 \le L/\tau \le 1 \rightarrow$ SIMC PID atau Cohen-Coon; proses berisiko $\rightarrow$ Relay Autotuning + Tyreus-Luyben.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ruang inkubator yang tidak boleh melebihi $+1\,^\circ$C dari target, SIMC dengan $\tau_c = 1,5 L$ dipilih alih-alih ZN. Latihan: jika sebuah mesin sudah berjalan stabil dan hanya butuh sedikit perbaikan tanpa mematikan produksi, uji apa yang lebih aman? Jawaban: relay autotuning beramplitudo kecil di sekitar titik kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimasi genetika atau machine learning.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh Bab 5-7. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan satu rumus penalaan klasik secara membabi buta pada proses berwaktu tunda dominan.</p>
</details>
<details>
<summary><h3>B. Aturan praktis fine-tuning 3 langkah di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Menyesuaikan parameter PID secara aman ketika respons awal belum memenuhi target. Batas: Tidak membahas metode autotuning adaptif terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan parameter PID secara aman ketika respons awal belum memenuhi target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: bereskan noise dan sinyal D (turunkan $K_d$ atau perbesar $T_f$)</li>
    <li>Langkah 2: atur ketegasan P dan redaman (overshoot vs rise time)</li>
    <li>Langkah 3: percepat atau perlambat penghapusan offset lewat $T_i$</li>
    <li>Prinsip emas: ubah satu parameter sekali waktu sebesar $20\text{--}30\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah dua atau tiga parameter sekaligus membuat kita kehilangan jejak sebab-akibat ketika respons membaik atau memburuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus: catat log $\rightarrow$ identifikasi 1 gejala utama $\rightarrow$ ubah 1 parameter $\pm 25\%$ $\rightarrow$ ulangi uji langkah yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: respons memiliki overshoot $15\%$ namun tidak berisik dan waktu naik sudah cepat. Cukup turunkan $K_p$ sekitar $20\%$ (atau naikkan $T_i$ $25\%$) sambil menyimpan nilai lama sebagai cadangan. Latihan: mengapa mengubah $K_d$ dan $K_p$ bersamaan menyulitkan analisis? Jawaban: jika overshoot turun, kita tidak tahu apakah karena penurunan $K_p$ atau kenaikan $K_d$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode autotuning adaptif terus-menerus.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pohon keputusan Bab 13.A. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter PID secara drastis (misal $10\times$) dalam satu langkah percobaan.</p>
</details>
<details>
<summary><h3>C. Mengenali batas fisik sebelum menyalahkan algoritma PID</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Membedakan keterbatasan perangkat keras dari kesalahan matematis kontroler. Batas: Tidak membahas hukum Bode integral secara matematis penuh (lihat Buku 73).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan keterbatasan perangkat keras dari kesalahan matematis kontroler.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas laju/daya aktuator (saturasi, slew rate)</li>
    <li>Batas waktu tunda transportasi murni ($L$)</li>
    <li>Batas resolusi dan keterlambatan sensor</li>
    <li>Pengaruh nonlinieritas mekanis (backlash, stiction, deadzone)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada algoritma kendali di dunia yang bisa menghilangkan waktu tunda fisik $L$ atau membuat pemanas 100 W mampu menyaingi pemanas 1000 W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan fundamental: waktu naik terbaik yang aman untuk loop tertutup selalu dibatasi bawah oleh waktu tunda $L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor suhu dipasang 30 cm di hilir pipa pemanas sehingga $L = 12$ s. Menuntut settling time $5$ s secara fisik mustahil; solusi sebenarnya adalah memindahkan sensor lebih dekat ke elemen pemanas. Latihan: jika aktuator sudah 100% tetapi suhu tetap kurang, apa solusinya? Jawaban: perbesar kapasitas aktuator atau kurangi beban panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum Bode integral secara matematis penuh (lihat Buku 73).</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan kembali Buku 74 ke Buku 73. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu berjam-jam menala PID pada instalasi mekanik yang sensor atau katupnya bermasalah.</p>
</details>
<details>
<summary><h3>D. Tabel konversi cepat bentuk PID dan satuan lintas perangkat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Memudahkan perpindahan parameter antara buku teks, PLC industri, dan kode C/Python. Batas: Tidak mencantumkan daftar register Modbus spesifik merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memudahkan perpindahan parameter antara buku teks, PLC industri, dan kode C/Python.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi ISA ($K_p, T_i, T_d$) ke paralel ($K_p, K_i, K_d$)</li>
    <li>Konversi proportional band ($PB\%$) ke $K_p = 100/PB$</li>
    <li>Konversi reset rate (repeats/min) ke $T_i$ (detik)</li>
    <li>Konversi menit ke detik pada pengendali suhu komersial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan konversi satuan (menit vs detik, atau $PB\%$ vs $K_p$) merupakan salah satu penyebab paling umum kegagalan komisioning PID saat memindahkan parameter antar merek perangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$K_p = 100 / PB$; $T_i\,(\text{s}) = 60 / (\text{repeats/min})$; $K_i = K_p / T_i$; $K_d = K_p T_d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengendali suhu komersial menampilkan <code>PB = 20%</code>, <code>Ti = 2 min</code>, <code>Td = 0,5 min</code>. Dalam bentuk paralel per detik: $K_p = 100/20 = 5$, $T_i = 120$ s, $K_i = 5/120 \approx 0,0417\,\text{s}^{-1}$, $T_d = 30$ s, $K_d = 5 \times 30 = 150$ s. Latihan: jika <code>Ti = 0</code> di menu PLC, apakah artinya integral tercepat atau mati? Jawaban: wajib cek manual vendor; pada banyak PLC angka 0 berarti integral dimatikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar register Modbus spesifik merek.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.B. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka $T_i$ dalam satuan menit langsung ke dalam kode C yang menggunakan $T_s$ dalam detik.</p>
</details>
<details>
<summary><h3>E. Peta jembatan ke materi kendali lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Menunjukkan bagaimana pemahaman PID praktis mempersiapkan pembaca menuju metode kendali modern. Batas: Tidak membahas kurikulum pascasarjana kontrol adaptif/robust.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pemahaman PID praktis mempersiapkan pembaca menuju metode kendali modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari PID ke domain frekuensi (Buku 73) untuk membuktikan margin kestabilan</li>
    <li>Dari PID ke desain kompensator lead-lag dan root locus</li>
    <li>Dari PID SISO ke state-space LQR dan pengamat (observer)</li>
    <li>Dari PID ke MPC untuk sistem multi-variabel berkendala ketat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PID bukan sekadar pengantar menuju metode modern, melainkan fondasi intuisi rekayasa kendali yang tetap dipakai bahkan sebagai pembanding dasar bagi sistem otonom modern.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur belajar: Pemodelan & Root Locus $\rightarrow$ Bode/Nyquist (Buku 73) $\rightarrow$ PID Praktis (Buku 74) $\rightarrow$ State-Space/LQR/MPC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang insinyur yang mahir anti-windup, filter derivatif, dan feedforward akan jauh lebih cepat memahami arsitektur pengatur pesawat nirawak atau kendaraan listrik. Latihan: fitur PID mana yang paling dekat dengan gagasan optimasi prediktif? Jawaban: kombinasi feedforward model terbalik dan setpoint ramping.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurikulum pascasarjana kontrol adaptif/robust.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sintesis teori sebelum latihan mandiri Bab 17-18. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap PID tidak lagi relevan karena kemunculan AI dan kontrol modern.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Bank Soal dan Latihan Terpadu PID</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Bank Soal dan Latihan Terpadu PID: Melatih ketelitian aritmetika konversi antar format kontroler tanpa salah skala hingga Melatih pengambilan keputusan cepat saat menghadapi masalah lup PID nyata.</p>
<details>
<summary><h3>A. Latihan konversi bentuk PID, PB%, dan satuan waktu</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Melatih ketelitian aritmetika konversi antar format kontroler tanpa salah skala. Batas: Tidak mencakup bentuk seri interacting pada soal tingkat dasar ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih ketelitian aritmetika konversi antar format kontroler tanpa salah skala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal konversi ISA ke paralel dan sebaliknya</li>
    <li>Soal konversi proportional band ($PB = 12,5\%$) ke $K_p$</li>
    <li>Soal konversi reset rate ($0,5$ repeats/min) ke $T_i$ (detik) dan $K_i$</li>
    <li>Soal pembacaan tanda error untuk aksi direct vs reverse</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian konversi satuan adalah keterampilan dasar wajib sebelum memasukkan satu angka pun ke PLC atau kode mikrokontroler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $K_p = 100/PB$, $K_i = K_p/T_i$, dan $K_d = K_p T_d$ secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diberikan <code>PB = 25%</code>, <code>reset = 3 repeats/min</code>, <code>Td = 0,2 min</code>. Hitung $K_p, K_i, K_d$ dalam satuan detik! Jawaban: $K_p = 100/25 = 4$; $T_i = 60/3 = 20$ s sehingga $K_i = 4/20 = 0,2\,\text{s}^{-1}$; $T_d = 12$ s sehingga $K_d = 4 \times 12 = 48$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bentuk seri interacting pada soal tingkat dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 1 dan Bab 16.D. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan menit dan detik dalam satu perhitungan $K_i$.</p>
</details>
<details>
<summary><h3>B. Latihan ekstraksi FOPDT dan perhitungan penalaan lengkap</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Melatih alur penuh dari data kurva reaksi hingga memperoleh parameter PID awal. Batas: Tidak menyertakan derau pengukuran besar pada data sintetis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih alur penuh dari data kurva reaksi hingga memperoleh parameter PID awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diberikan data step test tangki air: $u: 30\% \rightarrow 40\%$, $y: 50\,^\circ$C $\rightarrow 70\,^\circ$C</li>
    <li>Data waktu: $t_{28,3\%} = 18$ s, $t_{63,2\%} = 38$ s</li>
    <li>Hitung $K, \tau, L$ dengan metode dua titik</li>
    <li>Hitung PI menggunakan SIMC ($\tau_c = L$) dan bandingkan dengan ZN open-loop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meniru tugas nyata seorang insinyur proses saat pertama kali menerima log CSV dari sebuah tangki pemanas baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\tau = 1,5(t_2 - t_1)$, $L = t_2 - \tau$, lalu substitusikan ke rumus SIMC dan ZN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $K = (70-50)/10 = 2,0\,^\circ$C/%, $\tau = 1,5(38-18) = 30$ s, $L = 38 - 30 = 8$ s. SIMC ($\tau_c = 8$ s): $K_c = 30 / (2,0 \cdot 16) = 0,9375\,\%/^\circ$C, $T_i = \min(30, 64) = 30$ s. ZN open-loop (PI): $K_c = 0,9 \cdot 30 / (2,0 \cdot 8) = 1,6875$, $T_i = 3,33(8) = 26,64$ s. Latihan lanjutan: hitung $K_i$ paralel SIMC! Jawaban: $0,9375/30 = 0,03125$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan derau pengukuran besar pada data sintetis.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 5, Bab 6, dan Bab 7. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $t_1$ dan $t_2$ dari suhu mutlak ($^\circ$C) bukan dari kenaikan $\Delta y$.</p>
</details>
<details>
<summary><h3>C. Latihan diskretisasi Tustin dan perhitungan manual 3 siklus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Memastikan pembaca benar-benar memahami pembaruan state di dalam kode PID digital. Batas: Tidak mencakup implementasi assembly fixed-point.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan pembaca benar-benar memahami pembaruan state di dalam kode PID digital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diberikan $K_p = 2, K_i = 1, K_d = 0,5, T_f = 0,1, T_s = 0,1$ s</li>
    <li>Barisan error dan pengukuran untuk $k = 0, 1, 2$</li>
    <li>Hitung nilai $P, I, D,$ dan $u$ secara berurutan pada tiap siklus</li>
    <li>Verifikasi apakah output melewati batas saturasi $[0, 10]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung 3 siklus pertama dengan tangan adalah cara paling ampuh untuk menemukan bug indeks atau kesalahan tanda saat menulis kode PID pertama kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Tustin untuk $I$ dan backward difference terfilter (derivative-on-measurement) untuk $D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $e_0 = 1, e_1 = 2$ dan $I_0 = 0$, kenaikan integral siklus $k=1$ (Tustin) adalah $K_i \frac{T_s}{2}(e_1 + e_0) = 1 \times 0,05 \times (2+1) = 0,15$. Bila $y_0 = 0, y_1 = 0,2$, $D_1 = 0,5(0) - \frac{0,5}{0,2}(0,2) = -0,5$. Latihan: hitung $P_1$ dan total $u_1$! Jawaban: $P_1 = 4,0$; $u_1 = 4,0 + 0,15 - 0,5 = 3,65$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi assembly fixed-point.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 10 dan Bab 11. Rujukan: Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui <code>prev_y</code> dan <code>prev_e</code> di akhir setiap siklus perhitungan.</p>
</details>
<details>
<summary><h3>D. Latihan perhitungan back-calculation anti-windup dan bumpless transfer</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Melatih perhitungan stabilisasi akumulator integral pada kondisi batas. Batas: Tidak membahas anti-windup untuk struktur multi-variabel MIMO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan stabilisasi akumulator integral pada kondisi batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diberikan <code>u_min = 0, u_max = 100</code>, <code>P = 70, I_lama = 50, D = 0</code></li>
    <li>Hitung <code>u_unsat</code>, <code>u</code>, dan koreksi <code>Kb * Ts * (u - u_unsat)</code> dengan $K_b = 1, T_s = 0,1$ s</li>
    <li>Hitung nilai inisialisasi <code>I</code> untuk bumpless transfer bila <code>u_manual = 40, P = 12, D = -2</code></li>
    <li>Evaluasi dampak anti-windup pada siklus berikutnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghitung langsung nilai selisih saturasi $(u - u_{\text{unsat}})$, pembaca melihat dengan jelas bagaimana integral ditarik kembali agar tidak membengkak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Back-calculation: $I_{\text{baru}} = I_{\text{lama}} + K_b T_s (u - u_{\text{unsat}})$. Bumpless: $I = u_{\text{manual}} - P - D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>u_unsat = 70 + 50 + 0 = 120</code>, sehingga <code>u = 100</code> dan <code>u - u_unsat = -20</code>. Koreksi anti-windup $= 1 \times 0,1 \times (-20) = -2$, sehingga <code>I_baru = 48</code> (berkurang alih-alih naik). Latihan: hitung <code>I</code> untuk bumpless transfer! Jawaban: <code>I = 40 - 12 - (-2) = 30</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anti-windup untuk struktur multi-variabel MIMO.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 8 dan Bab 9.B. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada <code>(u - u_unsat)</code> menjadi <code>(u_unsat - u)</code> sehingga integral justru makin membengkak.</p>
</details>
<details>
<summary><h3>E. Latihan diagnosis studi kasus gangguan dari tabel gejala</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Melatih pengambilan keputusan cepat saat menghadapi masalah lup PID nyata. Batas: Tidak membahas diagnosis kerusakan perangkat keras tingkat komponen elektronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pengambilan keputusan cepat saat menghadapi masalah lup PID nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: suhu terus berosilasi lambat namun tenang saat Manual</li>
    <li>Skenario 2: output <code>u = 100%</code> terus tetapi suhu kurang $15\,^\circ$C dari target</li>
    <li>Skenario 3: aktuator bergetar cepat di frekuensi tinggi saat $K_d$ dinaikkan</li>
    <li>Skenario 4: lonjakan tajam terjadi tepat saat operator mengganti $SP$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mampu membaca gejala dengan cepat dan menyarankan satu langkah koreksi paling aman membedakan praktisi berpengalaman dari pemula.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta gejala: osilasi di Auto $\rightarrow$ kurangi gain/perbesar $T_i$ atau cek stiction; <code>u=100%</code> kurang panas $\rightarrow$ daya kurang; getar tinggi $\rightarrow$ filter $D$; lonjakan SP $\rightarrow$ turunkan $b$ atau $c=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Skenario 4, log menunjukkan <code>P</code> dan <code>D</code> sama-sama melonjak tepat di detik perubahan setpoint. Akar masalahnya adalah <code>derivative kick</code> ($c = 1$) dan <code>b = 1</code>. Latihan: perbaikan dua baris apa yang paling cepat? Jawaban: ubah derivatif menjadi derivative-on-measurement ($c = 0$) dan turunkan setpoint weight $b$ ke $0,5\text{--}0,7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosis kerusakan perangkat keras tingkat komponen elektronika.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 13 secara menyeluruh. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kode program untuk kasus Skenario 2 ketika kapasitas daya fisik tidak mencukupi.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Checklist Akhir Penguasaan dan Glosarium Ringkas PID</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Checklist Akhir Penguasaan dan Glosarium Ringkas PID: Memastikan seluruh konsep inti telah dikuasai secara menyeluruh sebelum produksi perangkat nyata hingga Mengarahkan pembaca pada proyek praktik mandiri setelah menamatkan seluruh bab Buku 74.</p>
<details>
<summary><h3>A. Daftar periksa kesiapan pembaca sebelum memprogram PID mandiri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Memastikan seluruh konsep inti telah dikuasai secara menyeluruh sebelum produksi perangkat nyata. Batas: Tidak menggantikan sertifikasi keselamatan listrik resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh konsep inti telah dikuasai secara menyeluruh sebelum produksi perangkat nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paham tanda error reverse vs direct acting dan risiko umpan balik positif</li>
    <li>Mampu mengonversi paralel $\leftrightarrow$ ISA $\leftrightarrow$ PB%</li>
    <li>Mampu mengekstrak FOPDT dari step test dan menghitung penalaan SIMC</li>
    <li>Sudah menerapkan filter derivatif, derivative-on-measurement, dan anti-windup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir berfungsi sebagai gerbang kualitas mandiri agar tidak ada aspek keamanan maupun kestabilan penting yang terlewat saat membangun prototipe atau produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimal 100% butir inti wajib terpenuhi sebelum menyambungkan aktuator berdaya di atas 24 V atau 50 W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum menyalakan pemanas AC 220 V pertama kali, verifikasi checklist (1) arah tanda error, (2) sensor fail-safe, (3) batas PWM <code>[0, 100%]</code>, dan (4) uji simulasi di PC. Latihan: butir mana yang paling sering dilupakan oleh pemula pada proyek motor? Jawaban: anti-windup dan perlindungan sampling deterministik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sertifikasi keselamatan listrik resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1-17. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke komisioning alat fisik tanpa menyelesaikan uji unit dasar.</p>
</details>
<details>
<summary><h3>B. Daftar periksa kode PID bebas bug untuk mikrokontroler dan PLC</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Menyediakan acuan tinjauan kode (code review) ringkas sebelum deployment. Batas: Tidak mencakup panduan MISRA-C lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan acuan tinjauan kode (code review) ringkas sebelum deployment.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh parameter dan state dikemas dalam <code>struct</code>/object (tanpa variabel <code>static</code> global)</li>
    <li>Pemeriksaan <code>Ts > 0</code> dan <code>isfinite(PV)</code> di awal fungsi</li>
    <li>Penggunaan <code>double</code> atau <code>float</code> dengan perhatian pada overflow</li>
    <li>Inisialisasi <code>integrator</code> mulus saat pindah dari mode Manual ke Auto</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kecil seperti variabel lokal <code>static</code> atau pembagian <code>Ts</code> nol dapat menyebabkan kegagalan fatal hanya ketika perangkat berjalan selama berjam-jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema ulas: <code>[Struct terisolasi | Validasi NaN & Ts | Filter D aktif | Anti-windup aktif | Bumpless transfer aktif]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengulas kode teman yang melayani dua zona ekstruder, ditemukan <code>static float prev_error;</code> di dalam fungsi <code>update_pid()</code>. Memindahkan variabel tersebut ke dalam struct menghilangkan interferensi silang antar zona. Latihan: mengapa <code>dt</code> perlu dijaga batas atasnya? Jawaban: jika debugger menjeda CPU 2 detik lalu lanjut, <code>I</code> tidak boleh melonjak raksasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup panduan MISRA-C lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kualitas kode Bab 11. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan inisialisasi nilai <code>prev_meas = PV</code> pada pemanggilan pertama sehingga siklus <code>k=0</code> memicu lonjakan D.</p>
</details>
<details>
<summary><h3>C. Glosarium istilah utama kontroler PID (Indonesia-Inggris)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Menyelaraskan istilah teknis lapangan berbahasa Inggris dengan padanan Bahasa Indonesia yang konsisten. Batas: Tidak menjadi kamus teknik kendali ensiklopedis lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan istilah teknis lapangan berbahasa Inggris dengan padanan Bahasa Indonesia yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setpoint (SP), Process Variable (PV), Control Output (CO)</li>
    <li>Offset / steady-state error, Overshoot, Settling time, Rise time</li>
    <li>Integrator windup, Anti-windup, Back-calculation, Clamping</li>
    <li>Derivative kick, Bumpless transfer, Setpoint weighting, Stiction</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memahami padanan Inggris dan Indonesia memudahkan pembaca membaca lembar data PLC, jurnal akademik, dan panduan operator tanpa salah tafsir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujukan notasi: $e = SP - PV$; $u = CO$; $T_i =$ waktu integral; $T_d =$ waktu derivatif; $T_f =$ konstanta waktu filter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: istilah <code>reset windup</code> pada dokumen PLC Amerika berarti sama dengan <code>integrator windup</code> pada literatur akademik modern. Latihan: apa arti <code>repeats per minute</code> pada menu PLC? Jawaban: kebalikan dari waktu integral $T_i$ dalam satuan menit ($1/T_i$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjadi kamus teknik kendali ensiklopedis lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu konsistensi terminologi lintas Buku 69-74. Rujukan: Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur makna <code>reset time</code> (detik) dengan <code>reset rate</code> (1/detik).</p>
</details>
<details>
<summary><h3>D. Tabel ringkas rumus penting Buku 74 untuk referensi cepat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Mengumpulkan seluruh rumus kerja utama dalam satu halaman acuan ringkas. Batas: Tidak memuat penurunan transformasi Laplace atau pembuktian teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengumpulkan seluruh rumus kerja utama dalam satu halaman acuan ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi paralel $\leftrightarrow$ ISA dan PB%</li>
    <li>Metode dua titik FOPDT ($28,3\%$ dan $63,2\%$)</li>
    <li>Tabel ringkas Ziegler-Nichols, Cohen-Coon, dan SIMC</li>
    <li>Persamaan diskrit Tustin, derivative-on-measurement, dan back-calculation</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu lembar acuan rumus terpadu mempersingkat waktu komisioning di lapangan tanpa harus membolak-balik ratusan halaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inti: $K_i = K_p/T_i$; $K_d = K_p T_d$; $\tau = 1,5(t_2 - t_1)$; SIMC: $K_c = \frac{\tau}{K(\tau_c + L)}$; $T_i = \min(\tau, 4(\tau_c + L))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mendapati $K = 2, \tau = 20, L = 5$ di lapangan, pembaca dapat langsung menghitung penalaan SIMC ($\tau_c = 5$ s): $K_c = 20/(2 \cdot 10) = 1,0$ dan $T_i = \min(20, 40) = 20$ s dalam 10 detik. Latihan: tuliskan rumus Total Variation (TV) dari ingatan! Jawaban: $\text{TV} = \sum |u_k - u_{k-1}|$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat penurunan transformasi Laplace atau pembuktian teorema.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1-17. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus tanpa memeriksa apakah bentuk PID yang digunakan paralel atau ISA.</p>
</details>
<details>
<summary><h3>E. Rencana eksperimen lanjutan dan penutup seri kendali dasar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Mengarahkan pembaca pada proyek praktik mandiri setelah menamatkan seluruh bab Buku 74. Batas: Tidak mencakup panduan pengadaan komponen elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca pada proyek praktik mandiri setelah menamatkan seluruh bab Buku 74.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek mini 1: pemanas air/aluminium PID dengan OLED dan log CSV</li>
    <li>Proyek mini 2: penyeimbang kecepatan dua roda robot diferensial dengan PI+FF</li>
    <li>Proyek mini 3: uji perbandingan IAE/TV antara ZN, SIMC, dan Relay Autotuning</li>
    <li>Langkah lanjut ke buku kendali frekuensi (Buku 73) dan kendali modern</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan PID menjadi permanen hanya ketika pembaca sendiri menjalankan siklus penuh: step test, penalaan awal, pemrograman anti-windup, pengujian gangguan, dan evaluasi metrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target mandiri: dokumentasikan 1 grafik respons sebelum dan sesudah fine-tuning lengkap dengan angka overshoot, settling time, IAE, dan TV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan grafik motor DC tanpa feedforward dan dengan feedforward pada target ramp akan langsung membuktikan pengurangan error pelacakan sebesar lebih dari $70\%$. Latihan: mengapa dokumentasi grafik akhir wajib disimpan? Jawaban: sebagai tolok ukur jika di masa depan motor atau catu daya diganti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup panduan pengadaan komponen elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 74 dengan orientasi praktik nyata. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada pemahaman teori tanpa pernah mencoba satu pun eksperimen simulasi atau perangkat keras.</p>
</details>
</details>
