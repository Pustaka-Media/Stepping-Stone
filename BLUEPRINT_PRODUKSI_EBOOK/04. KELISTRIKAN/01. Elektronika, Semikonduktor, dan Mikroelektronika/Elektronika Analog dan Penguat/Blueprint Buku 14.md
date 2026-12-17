<h1>Penguat Instrumentasi dan Isolasi untuk Sensor</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>04. KELISTRIKAN</code> &rsaquo; Cabang <code>01. Elektronika, Semikonduktor, dan Mikroelektronika</code> &rsaquo; Rumpun <code>Elektronika Analog dan Penguat</code> &rsaquo; <code>Blueprint Buku 14.md</code>.</p>
<p><strong>Ringkasan &amp; Batas Cakupan:</strong> Panduan komprehensif mengenai penguat instrumentasi (In-Amp) dan penguat isolasi galvanik untuk antarmuka sensor presisi tinggi: arsitektur tiga op-amp, dua op-amp, zero-drift, dan ICF, bedah datasheet primer TI INA128, ADI AD620, ADI AD8421, dan TI ISO124, analisis derau/drift/bias return, proteksi input & filter RFI tiga kapasitor, operasi single-supply, layout PCB presisi, standar creepage/clearance isolasi, catudaya terisolasi, pengujian CMRR/IMR, hingga anggaran galat (error budget) dan studi kasus terpadu.</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Insinyur instrumentasi dan elektronika analog, perancang sistem akuisisi data industri dan medis, teknisi otomasi, serta mahasiswa tingkat akhir teknik elektro yang telah memahami dasar op-amp, umpan balik negatif, dan stabilitas Bode plot.</p>

<h2>Daftar Bab Buku 14</h2>
<ul>
  <li>Bab 1: Fondasi Penguat Instrumentasi dan Tantangan Sinyal Sensor (5 subbab)</li>
  <li>Bab 2: Arsitektur Tiga Op-Amp Penguat Instrumentasi Klasik (5 subbab)</li>
  <li>Bab 3: Arsitektur Alternatif: Dua Op-Amp, Zero-Drift, dan Current-Feedback In-Amp (5 subbab)</li>
  <li>Bab 4: Analisis Datasheet IC Nyata: INA128, AD620, dan AD8421 (5 subbab)</li>
  <li>Bab 5: Analisis Derau, Drift, dan Arus Bias pada In-Amp (5 subbab)</li>
  <li>Bab 6: Aplikasi Antarmuka Sensor: Load Cell, Termokopel, RTD, dan Biopotensial (5 subbab)</li>
  <li>Bab 7: Proteksi Input Sensor dan Ketahanan ESD / Overvoltage (5 subbab)</li>
  <li>Bab 8: Filter RFI Input dan Preservasi CMRR pada Frekuensi Tinggi (5 subbab)</li>
  <li>Bab 9: Operasi Single-Supply, Level Shifting, dan Antarmuka ADC (5 subbab)</li>
  <li>Bab 10: Layout PCB Presisi untuk Penguat Instrumentasi (5 subbab)</li>
  <li>Bab 11: Fondasi Penguat Isolasi Galvanik dan Barrier Kapasitif/Induktif (6 subbab)</li>
  <li>Bab 12: Bedah Datasheet TI ISO124 dan Desain Rangkaian Dasar (5 subbab)</li>
  <li>Bab 13: Anggaran Galat Total (Error Budget) Sistem In-Amp + Isolasi (5 subbab)</li>
  <li>Bab 14: Desain Catudaya Terisolasi untuk Sisi Sensor (Isolated Power) (5 subbab)</li>
  <li>Bab 15: Standar Keselamatan Isolasi, Creepage, Clearance, dan Layout PCB (5 subbab)</li>
  <li>Bab 16: Filter Pasca-Isolasi dan Kondisi Sinyal Hilir (5 subbab)</li>
  <li>Bab 17: Pengukuran dan Verifikasi CMRR, IMR, Derau, serta Linearitas (6 subbab)</li>
  <li>Bab 18: Troubleshooting Gangguan Umum pada In-Amp dan Penguat Isolasi (5 subbab)</li>
  <li>Bab 19: Studi Kasus Desain Terpadu: Jembatan Sensor Industri Terisolasi (5 subbab)</li>
  <li>Bab 20: Daftar Periksa Produksi dan Peta Jalan Menuju Buku Berikutnya (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Penguat Instrumentasi dan Tantangan Sinyal Sensor</h2></summary>
<p><strong>Catatan:</strong> Memahami alasan sinyal sensor mikrovolt tidak dapat dikuatkan oleh op-amp tunggal biasa.</p>
  <details>
  <summary><h3>A. Karakteristik Sinyal Sensor Diferensial dan Gangguan Common-Mode</h3></summary>
  <p><strong>Catatan:</strong> Sinyal jembatan dan termokopel selalu menumpang di atas tegangan derau *common-mode* yang jauh lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan komponen sinyal diferensial berguna $V_{diff}$ dari tegangan *common-mode* $V_{cm}$ pada berbagai sensor industri.</p>
  <h4>Poin bahasan</h4><p>Rentang sinyal mV pada *load cell*, RTD, dan ECG; interferensi jala listrik $50\text{ Hz}/60\text{ Hz}$; mengapa penguat *single-ended* gagal membuang derau kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan diferensial $V_{diff} = V_+ - V_-$ dan tegangan *common-mode* $V_{cm} = (V_+ + V_-)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal masukan aktual: $V_+ = V_{cm} + \frac{V_{diff}}{2}$ dan $V_- = V_{cm} - \frac{V_{diff}}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jembatan *load cell* eksitasi $5\text{ V}$ menghasilkan $V_{diff}=10\text{ mV}$ yang menumpang di atas $V_{cm}=2{,}5\text{ V}$ DC plus induksi jala $1\text{ V}_{pp}$ di $50\text{ Hz}$. Penguat wajib memperbesar $10\text{ mV}$ sambil menekan $1\text{ V}_{pp}$ *common-mode*. Latihan: Hitung $V_+$ dan $V_-$ saat $V_{cm}=2{,}5\text{ V}$ dan $V_{diff}=20\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama $V_+$ dan $V_-$ tetap berada di dalam rentang tegangan masukan linier IC.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pengantar Buku 14 dari Bab 20 Buku 13. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penguat *inverting* tunggal untuk menguatkan sensor diferensial jarak jauh.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan Penguat Diferensial Satu Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Impedansi input rendah dan ketidakseimbangan resistor menghancurkan CMRR pada penguat diferensial sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan mengapa arsitektur *diff-amp* empat resistor tidak ideal sebagai antarmuka sensor langsung.</p>
  <h4>Poin bahasan</h4><p>Impedansi input tidak simetris antara pin <code>+IN</code> dan <code>-IN</code>; syarat rasio resistor $R_4/R_3 = R_2/R_1$; degradasi CMRR akibat toleransi resistor $1\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor-mismatch CMRR limit: batas atas penolakan *common-mode* yang ditentukan oleh toleransi relatif empat resistor eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{CMRR}_{\text{dB}} \approx 20\log_{10}\left(\frac{1 + A_d}{4 \cdot t_R}\right)$, di mana $t_R$ adalah toleransi fraksional resistor (mis. $0{,}01$ untuk $1\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat diferensial *gain* $A_d=1$ dengan resistor $1\%$ ($t_R=0{,}01$) hanya menghasilkan CMRR terburuk sekitar $20\log_{10}(2/0{,}04) \approx 34\text{ dB}$, jauh di bawah standar sensor industri $>90\text{ dB}$. Latihan: Hitung CMRR terburuk jika resistor diganti ke presisi $0{,}1\%$.</p>
  <h4>Batas Cakupan</h4><p>Solusi satu op-amp hanya memadai bila memakai array resistor *laser-trimmed* terintegrasi di dalam IC.</p>
  <h4>Keterkaitan</h4><p>Melatarbelakangi lahirnya topologi tiga op-amp pada Bab 2. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengira penguatan besar otomatis menutup kekurangan pencocokan resistor eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Definisi dan Pengukuran CMRR (DC dan AC)</h3></summary>
  <p><strong>Catatan:</strong> Common-Mode Rejection Ratio bukan angka statis, melainkan turun tajam saat frekuensi naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat tegangan keluaran akibat kebocoran *common-mode* pada frekuensi $50\text{ Hz}/60\text{ Hz}$ maupun harmoniknya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan penguatan diferensial $A_d$ terhadap *common-mode* $A_{cm}$; spesifikasi CMRR minimum <code>INA128</code> ($120\text{ dB}$ min), <code>AD620</code> ($100\text{ dB}$ min G=10), dan <code>AD8421</code> ($94\text{ dB}$ min G=1; $80\text{ dB}$ @ $20\text{ kHz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>CMRR (Common-Mode Rejection Ratio): rasio kemampuan penguat menolak sinyal yang hadir serentak pada kedua pin input.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{CMRR}_{\text{dB}} = 20\log_{10}\left|\frac{A_d}{A_{cm}}\right|$, dengan galat terujuk ke input $V_{e,\text{RTI}} = \frac{V_{cm}}{10^{\text{CMRR}/20}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bila <code>INA128</code> memiliki CMRR $120\text{ dB}$ ($10^6$), sinyal gangguan $V_{cm}=1\text{ V}_{pp}$ hanya menghasilkan galat terujuk input $1\ \mu\text{V}_{pp}$. Bila CMRR turun ke $80\text{ dB}$ di frekuensi tinggi, galat melonjak menjadi $100\ \mu\text{V}_{pp}$. Latihan: Hitung galat keluaran pada *gain* $G=100$ jika $V_{cm}=2\text{ V}_{pp}$ dan CMRR $=100\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>CMRR datasheet diukur dengan impedansi sumber seimbang sempurna ($R_s=0\ \Omega$ atau simetris).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke efek ketidakseimbangan filter RFI pada Bab 8. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca nilai CMRR DC pada datasheet tanpa memeriksa grafik CMRR vs Frekuensi.</p>
  </details>
  <details>
  <summary><h3>D. Konsep RTI (Referred-to-Input) vs RTO (Referred-to-Output)</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan perbandingan adil antara derau, offset, dan drift pada berbagai setelan gain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi seluruh parameter galat IC ke satuan RTI dan RTO agar dapat dijumlahkan dalam *error budget*.</p>
  <h4>Poin bahasan</h4><p>Pemisahan sumber galat tahap input ($V_{osi}$, $e_{ni}$) dan tahap output ($V_{oso}$, $e_{no}$); efek penguatan $G$ pada rasio sinyal terhadap galat.</p>
  <h4>Definisi &amp; notasi</h4><p>RTI (Referred-to-Input): pernyataan nilai galat atau derau yang dibagi oleh penguatan penguat seolah-olah masuk di pin input.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{os,\text{RTI}} = V_{osi} + \frac{V_{oso}}{G}$ dan $V_{os,\text{RTO}} = G \cdot V_{osi} + V_{oso}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat memiliki $V_{osi}=25\ \mu\text{V}$ dan $V_{oso}=250\ \mu\text{V}$. Pada *gain* $G=1$, total offset RTI adalah $275\ \mu\text{V}$. Pada $G=100$, kontribusi output menyusut menjadi $2{,}5\ \mu\text{V}$ sehingga offset RTI total hanya $27{,}5\ \mu\text{V}$. Latihan: Hitung $V_{os,\text{RTO}}$ untuk *gain* $G=10$ dan $G=500$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh analisis DC dan derau kuadrat rata-rata (RMS).</p>
  <h4>Keterkaitan</h4><p>Dipakai penuh dalam penyusunan *error budget* Bab 13. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $V_{osi}$ dan $V_{oso}$ secara langsung tanpa mengalikan atau membaginya dengan *gain* $G$.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Penguat Instrumentasi (In-Amp) vs Penguat Isolasi</h3></summary>
  <p><strong>Catatan:</strong> In-Amp menolak *common-mode* di dalam rentang suplai, sedangkan *isolation amp* memutus jalur DC ratusan hingga ribuan volt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas keputusan kapan cukup memakai In-Amp standar dan kapan wajib menambahkan penghalang isolasi galvanik.</p>
  <h4>Poin bahasan</h4><p>Batas tegangan *common-mode* In-Amp (terikat rel suplai $\pm 15\text{ V}$); bahaya *ground loop* dan tegangan jala; rating isolasi <code>ISO124</code> (<code>1500 Vrms</code> kontinu AC 60 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi galvanik: pemisahan fisik tanpa lintasan konduksi arus searah antara sirkuit sensor dan sirkuit pemrosesan hilir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan praktis: bila $|V_{cm,\text{puncak}}| > V_{\text{suplai}} - 2\text{ V}$ atau disyaratkan keselamatan medis/industri, gunakan penguat isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor arus *shunt* di sisi tegangan tinggi $230\text{ V}_{ac}$ (puncak $325\text{ V}$) mustahil diukur langsung oleh <code>INA128</code> (maksimum $\pm 18\text{ V}$). Diperlukan penguat isolasi seperti <code>ISO124</code> dengan rating kontinu <code>1500 Vrms</code> (uji produksi <code>2400 Vac</code> 1 detik). Latihan: Identifikasi tiga aplikasi medis atau otomasi yang wajib memakai isolasi galvanik.</p>
  <h4>Batas Cakupan</h4><p>Penguat isolasi memiliki offset drift dan non-linearitas lebih tinggi dibanding In-Amp presisi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bagian In-Amp (Bab 2–10) dengan Bagian Isolasi (Bab 11–18). Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor pembagi tegangan besar untuk menurunkan $230\text{ V}_{ac}$ ke In-Amp tanpa perlindungan keselamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Tiga Op-Amp Penguat Instrumentasi Klasik</h2></summary>
<p><strong>Catatan:</strong> Menganalisis fungsi dua tahap internal, persamaan gain tunggal $R_G$, dan batasan ayunan internal.</p>
  <details>
  <summary><h3>A. Struktur Tahap Input Diferensial Ganda (A1 dan A2)</h3></summary>
  <p><strong>Catatan:</strong> Tahap pertama memberikan impedansi input gigaohm dan penguatan diferensial tanpa memperkuat *common-mode*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan penguatan diferensial dan *common-mode* tahap input tiga op-amp.</p>
  <h4>Poin bahasan</h4><p>Impedansi input tinggi langsung ke pin non-inversi; arus yang sama mengalir pada $R_1$, $R_G$, dan $R_2$; mengapa penguatan *common-mode* tahap input selalu tepat $1$ ($0\text{ dB}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain stage simetris: pasangan dua penguat A1 dan A2 yang terhubung melalui resistor eksternal tunggal $R_G$ untuk menyetel penguatan diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>$G_1 = 1 + \frac{2 R_1}{R_G}$ dan $A_{cm,1} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada <code>INA128</code>, resistor internal total $2 R_1 = 50\text{ k}\Omega$. Untuk mendapatkan *gain* $G=101$, dibutuhkan $R_G = 50\text{ k}\Omega / 100 = 500\ \Omega$ (standar terdekat $499\ \Omega$). Latihan: Hitung nilai $R_G$ yang dibutuhkan untuk *gain* $G=100$ pada <code>AD620</code> ($2R_1=49{,}4\text{ k}\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Pada <code>INA128</code>/<code>AD620</code>, pin $R_G$ sangat sensitif terhadap kapasitansi parasitik dan ketidakcocokan koefisien suhu.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan gain Bab 3. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor $R_G$ berkoefisien suhu buruk ($200\text{ ppm}/^\circ\text{C}$) sehingga *gain drift* keseluruhan melonjak drastis.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Pengurang Diferensial (A3) dan Peran Pin REF</h3></summary>
  <p><strong>Catatan:</strong> Tahap kedua mengonversi sinyal diferensial menjadi *single-ended* sekaligus membuang sisa tegangan *common-mode*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami interaksi pin referensi <code>REF</code> dengan impedansi keluaran penggerak dan penolakan *common-mode*.</p>
  <h4>Poin bahasan</h4><p>Fungsi resistor *laser-trimmed* di A3; pergeseran level keluaran DC melalui pin <code>REF</code> (mis. ke $V_{DD}/2$ untuk ADC *single-supply*); larangan memberi impedansi sumber tinggi pada pin <code>REF</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pin REF (Reference): terminal masukan referensi tegangan yang menambahkan offset DC presisi ke keluaran akhir: $V_{\text{out}} = G(V_+ - V_-) + V_{\text{REF}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Impedansi sumber pin <code>REF</code> ($R_{\text{ref}}$) merusak pencocokan resistor internal A3 sebesar $\Delta R / R \approx R_{\text{ref}} / R_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika resistor internal A3 bernilai $25\text{ k}\Omega$, menyambungkan pembagi tegangan berimpedansi $1\text{ k}\Omega$ langsung ke pin <code>REF</code> merusak CMRR menjadi sekitar $20\log_{10}(25000/1000) \approx 28\text{ dB}$. Pin <code>REF</code> wajib digerakkan oleh op-amp *buffer* berimpedansi rendah. Latihan: Tentukan berapa CMRR maksimum bila $R_{\text{ref}}=10\ \Omega$ terhadap $25\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tegangan <code>REF</code> harus berada di dalam rentang ayunan linier keluaran A3.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perancangan antarmuka ADC *single-supply* pada Bab 9. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin <code>REF</code> langsung ke resistor pembagi tegangan tanpa penyangga op-amp.</p>
  </details>
  <details>
  <summary><h3>C. Diagram Heksagon Input-Common-Mode vs Output-Voltage (Diamond Plot)</h3></summary>
  <p><strong>Catatan:</strong> Penguat tiga op-amp dapat mengalami saturasi internal di A1 atau A2 meskipun pin keluaran akhir tampak normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menggambar batas *diamond plot* untuk menjamin tidak ada simpul internal yang terpotong (*clipping*).</p>
  <h4>Poin bahasan</h4><p>Persamaan tegangan keluaran A1 dan A2: $V_{o1} = V_{cm} + G V_{diff}/2$, $V_{o2} = V_{cm} - G V_{diff}/2$; bentuk poligon batas heksagonal; perbedaan perilaku suplai tunggal vs ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Diamond plot: grafik dua dimensi yang memetakan kombinasi sah tegangan *common-mode* input ($V_{cm}$) terhadap ayunan tegangan output ($V_{\text{out}}$) untuk suatu *gain* dan suplai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bebas saturasi tahap input: $|V_{cm} \pm \frac{G \cdot V_{diff}}{2}| \le V_{\text{sat}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: In-Amp disuplai $\pm 5\text{ V}$ (batas saturasi $\pm 4\text{ V}$), $V_{cm}=3\text{ V}$, dan *gain* $G=100$. Saat $V_{diff}=30\text{ mV}$, keluaran akhir hanya $3\text{ V}$ (tampak aman), tetapi keluaran internal A1 mencapai $3 + 1{,}5 = 4{,}5\text{ V}$ sehingga terpotong dan merusak linearitas. Latihan: Cari tegangan $V_{cm}$ maksimum aman pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pada arsitektur dua op-amp (seperti beberapa varian *low-power*), bentuk poligon *diamond plot* lebih asimetris lagi.</p>
  <h4>Keterkaitan</h4><p>Penting untuk verifikasi *single-supply* di Bab 9. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek apakah $V_{\text{out}}$ berada di dalam rel suplai tanpa memeriksa saturasi internal A1/A2.</p>
  </details>
  <details>
  <summary><h3>D. Trade-Off Gain, Bandwidth, dan Settling Time pada In-Amp</h3></summary>
  <p><strong>Catatan:</strong> Meski tahap input memberikan *gain* tinggi, produk *gain-bandwidth* op-amp internal tetap membatasi pita frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kurva *bandwidth* dan *settling time* antara <code>INA128</code>, <code>AD620</code>, dan <code>AD8421</code>.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi <code>INA128</code> (<code>1.3 MHz</code> BW @ G=1), <code>AD620</code> (<code>120 kHz</code> BW @ G=100, <code>15 µs</code> settling to <code>0.01%</code>), dan <code>AD8421</code> (<code>10 MHz</code> BW @ G=1, <code>2 MHz</code> BW @ G=100, <code>0.6 µs</code> settling to <code>0.001%</code> @ G=10, <code>35 V/µs</code> SR).</p>
  <h4>Definisi &amp; notasi</h4><p>Settling time In-Amp: durasi dari transien langkah masukan hingga keluaran menetap di dalam pita presisi ($0{,}01\%$ atau $0{,}001\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal ter-multiplex dengan periode pergantian kanal $T_{\text{mux}}$, wajib terpenuhi $t_{\text{settle}} \ll T_{\text{mux}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem pemindaian 8 kanal bekerja pada $100\text{ kSPS}$ ($10\ \mu\text{s}$ per kanal). <code>AD620</code> dengan *settling time* <code>15 µs</code> (ke <code>0.01%</code>) tidak mampu mengejar laju tersebut, sedangkan <code>AD8421</code> dengan *settling time* <code>0.6 µs</code> (ke <code>0.001%</code> pada G=10) memenuhi kebutuhan dengan margin sangat lega. Latihan: Bandingkan arus statis (<code>IQ</code>) ketiga IC untuk menentukan kompromi daya.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur *zero-drift* memiliki *settling* pulsa dan *aliasing* internal yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria pemilihan IC di Bab 4. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih In-Amp berkecepatan lambat untuk sistem akuisisi data ter-multiplex berresolusi 16-bit.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Kapasitansi Parasitik pada Pin $R_G$ dan Kompensasi</h3></summary>
  <p><strong>Catatan:</strong> Jejak panjang menuju resistor eksternal $R_G$ menambah kapasitansi liar yang menyebabkan peaking dan menurunkan CMRR AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan degradasi kestabilan akibat *layout* pin $R_G$ pada aplikasi *gain* tinggi.</p>
  <h4>Poin bahasan</h4><p>Panjang jejak maksimum $<5\text{ mm}$; ketidakseimbangan kapasitansi ke ground antara dua pin $R_G$; penolakan jalur *test point* panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain-resistor parasitic pole: pergeseran respons frekuensi yang ditimbulkan kapasitansi pad $R_G$ terhadap resistansi internal $R_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio frekuensi *peaking* memburuk bila $C_{\text{stray,RG}} \cdot R_1$ sebanding dengan konstanta waktu internal tahap input.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada *gain* $G=100$, menempatkan resistor $R_G$ melalui *via* dan saklar analog berkapasitansi $15\text{ pF}$ pada jalur <code>AD8421</code> dapat menimbulkan *peaking* frekuensi tinggi dan menggerus CMRR di $20\text{ kHz}$ dari <code>80 dB</code> turun menjadi $<55\text{ dB}$. Latihan: Sarankan topologi penempatan jika dibutuhkan *programmable gain* dengan *multiplexer*.</p>
  <h4>Batas Cakupan</h4><p>Untuk *programmable gain* presisi tinggi, gunakan IC *PGA* terintegrasi dibanding *mux* eksternal di pin $R_G$.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 10 tentang layout PCB presisi. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan potensiometer trim *through-hole* pada pin $R_G$ penguat instrumentasi pita lebar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Alternatif: Dua Op-Amp, Zero-Drift, dan Current-Feedback In-Amp</h2></summary>
<p><strong>Catatan:</strong> Mengenal keunggulan dan batasan varian arsitektur selain klasik tiga op-amp.</p>
  <details>
  <summary><h3>A. Topologi Dua Op-Amp dan Trade-Off pada Suplai Rendah</h3></summary>
  <p><strong>Catatan:</strong> Hemat ruang dan arus statis, namun memiliki perbedaan keterlambatan fasa antar kedua jalur input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan CMRR AC pada topologi dua op-amp turun lebih cepat dibanding tiga op-amp.</p>
  <h4>Poin bahasan</h4><p>Persamaan penguatan $G = 1 + R_2/R_1 + 2R_2/R_G$; ketiadaan simetri jalur input (*delay mismatch* sebesar satu op-amp); keunggulan ayunan tegangan *low-voltage*.</p>
  <h4>Definisi &amp; notasi</h4><p>Two op-amp In-Amp: arsitektur ringkas yang mengorbankan kesimetrian waktu tunda kedua masukan demi efisiensi daya dan luas silikon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal $V_+$ melewati 2 op-amp sedangkan $V_-$ hanya 1 op-amp, sehingga selisih fasa memburuk seiring kenaikan frekuensi $f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $50\text{ Hz}$, kedua jalur masih sefasa sehingga CMRR tinggi ($>90\text{ dB}$). Namun pada $10\text{ kHz}$, beda fasa satu kutub op-amp memangkas CMRR topologi dua op-amp hingga $20\text{--}30\text{ dB}$ lebih rendah daripada <code>AD8421</code> (<code>80 dB</code> @ 20 kHz G=1). Latihan: Sebutkan kondisi sensor yang tetap aman memakai dua op-amp.</p>
  <h4>Batas Cakupan</h4><p>Tidak disarankan untuk pengukuran sinyal AC frekuensi tinggi atau *common-mode* switching cepat.</p>
  <h4>Keterkaitan</h4><p>Pelengkap dari Bab 2. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih In-Amp dua op-amp untuk menolak derau PWM motor pada frekuensi $20\text{ kHz}$.</p>
  </details>
  <details>
  <summary><h3>B. Penguat Instrumentasi Zero-Drift (Chopper / Auto-Zero)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan offset DC hingga satuan mikrovolt dan menekan *drift* suhu nyaris nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja *auto-zero* dan mengenali konsekuensi derau *charge injection* serta *aliasing*.</p>
  <h4>Poin bahasan</h4><p>Contoh referensi <code>INA333</code> (*zero-drift*, daya mikroampere); pembersihan derau $1/f$ (*flicker noise*); frekuensi *chopping* dan perlunya filter *anti-aliasing* ringan di keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero-drift amplifier: penguat yang secara berkala menyampling dan mengoreksi tegangan offset internalnya pada frekuensi *clock* internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Offset residu tipikal berada di kisaran $1\text{--}25\ \mu\text{V}$ dengan *drift* $<0{,}1\ \mu\text{V}/^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada pengukur suhu termokopel tipe-K ($41\ \mu\text{V}/^\circ\text{C}$), *drift* suhu <code>0.5 µV/°C</code> pada In-Amp klasik menyumbang galat $0{,}012^\circ\text{C}/^\circ\text{C}$ (atau $0{,}6^\circ\text{C}$ pada perubahan ruang $50^\circ\text{C}$). Memakai In-Amp *zero-drift* menekan galat tersebut di bawah $0{,}1^\circ\text{C}$. Latihan: Identifikasi mengapa arus *bias* input *chopper* bergantung pada frekuensi *clock* dan impedansi sumber.</p>
  <h4>Batas Cakupan</h4><p>Waspadai *aliasing* sinyal input yang berdekatan dengan frekuensi *chopping* internal.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke penguat sensor lambat presisi tinggi Bab 6. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan In-Amp *zero-drift* ke sensor berimpedansi megaohm tanpa memikirkan lonjakan arus *charge injection*.</p>
  </details>
  <details>
  <summary><h3>C. Penguat Instrumentasi Arus-Umpan-Balik (Indirect Current Feedback)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur *indirect current feedback* (ICF) mempertahankan *diamond plot* yang sangat lebar hingga mendekati rel suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan ruang ayunan *common-mode* ICF terhadap tiga op-amp klasik pada *single-supply*.</p>
  <h4>Poin bahasan</h4><p>Pemisahan *transconductance input stage* dari resistor pengatur *gain*; kemampuan *rail-to-rail* masukan termasuk tegangan *ground* (<code>0 V</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Indirect current-feedback In-Amp: arsitektur di mana arus keluaran dari tahap input diferensial diteruskan secara internal ke tahap penjumlah yang memiliki umpan balik resistif terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan dasar tetap $G = 1 + R_2/R_1$ dengan penolakan *common-mode* tinggi dari DC hingga ratusan kHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada sistem baterai tunggal $3{,}3\text{ V}$, tiga op-amp klasik kehilangan ruang kerja saat $V_{cm}$ turun ke $0\text{ V}$. Arsitektur *indirect current feedback* memungkinkan pembacaan sinyal jembatan dengan $V_{cm}$ hingga tepat $0\text{ V}$ tanpa saturasi internal. Latihan: Bandingkan keunggulan tiga op-amp vs ICF untuk aplikasi catudaya $\pm 15\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Cek spesifikasi *noise* arus dan batas *settling* pada varian daya rendah.</p>
  <h4>Keterkaitan</h4><p>Mendukung aplikasi *single-supply* di Bab 9. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh IC In-Amp komersial memakai topologi tiga op-amp klasik.</p>
  </details>
  <details>
  <summary><h3>D. Programmable Gain Instrumentation Amplifier (PGIA)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan saklar solid-state dan array resistor presisi untuk mengganti gain secara digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara In-Amp diskrit + *mux* eksternal vs PGIA terintegrasi untuk sistem multi-rentang sensor.</p>
  <h4>Poin bahasan</h4><p>Penyelarasan *on-resistance* saklar ($R_{on}$) di dalam rasio resistor internal; pengendalian SPI/pin paralel; pemotongan parasitik jalur $R_G$.</p>
  <h4>Definisi &amp; notasi</h4><p>PGIA: penguat instrumentasi dengan beberapa nilai penguatan tetap (mis. 1, 2, 4, 8, 16, 128) yang dapat diprogram secara digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang dinamis total meningkat sekitar $20\log_{10}(G_{\max}/G_{\min})$ dB di atas resolusi statis ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menggunakan PGIA dengan *gain* $1$ hingga $128$ menambahkan rentang dinamis efektif $\approx 42\text{ dB}$ (setara 7 bit) untuk menangkap baik sinyal kecil $1\text{ mV}$ maupun sinyal besar $1\text{ V}$ tanpa menukar resistor fisik. Latihan: Hitung waktu *settling* transisi *gain* saat berpindah kanal sensor.</p>
  <h4>Batas Cakupan</h4><p>Pilihan *gain* terbatas pada langkah biner/dekade yang ditetapkan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke penguat antarmuka sensor Bab 6. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai *analog switch* murah di luar IC pada pin $R_G$ tanpa memperhitungkan *drift* $R_{on}$ terhadap suhu.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Arsitektur Berdasarkan Pita Frekuensi, Daya, dan Presisi</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan ringkas untuk menentukan arsitektur paling tepat dalam satu menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria seleksi antara tiga op-amp presisi, *zero-drift*, dan ICF.</p>
  <h4>Poin bahasan</h4><p>Skor prioritas: DC drift terendah $\to$ *zero-drift*; derau tegangan terendah + pita lebar $\to$ <code>AD8421</code> (<code>3.2 nV/√Hz</code>); serbaguna industri $\to$ <code>INA128</code>/<code>AD620</code>; baterai mikroampere $\to$ <code>INA333</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision matrix arsitektur: pemetaan langsung kebutuhan sinyal sensor ke pilihan keluarga IC In-Amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Angka pembanding daya-derau: bandingkan *current consumption* ($I_Q$) terhadap *noise density* ($e_n$) dan *drift* ($\text{µV}/^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: <code>AD8421</code> (<code>3.2 nV/√Hz</code>, <code>2.3 mA</code> max, <code>0.2 µV/°C</code> max) unggul mutlak untuk sensor seismik pita lebar, sementara <code>INA128</code> (<code>8 nV/√Hz</code>, <code>700 µA</code>, <code>0.5 µV/°C</code> max, proteksi input $\pm 40\text{ V}$) seimbang untuk instrumen industri umum. Latihan: Tentukan arsitektur terbaik untuk timbangan portabel bertenaga baterai koin.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangkan ketersediaan *second-source* dan paket SMD dalam keputusan akhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pembuka Bab 4. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih In-Amp *zero-drift* berdaya rendah untuk aplikasi audio atau ultrasonik berderau sangat rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analisis Datasheet IC Nyata: INA128, AD620, dan AD8421</h2></summary>
<p><strong>Catatan:</strong> Membaca angka spesifikasi primer langsung dari datasheet pabrikan secara presisi.</p>
  <details>
  <summary><h3>A. Bedah Spesifikasi TI INA128 / INA129</h3></summary>
  <p><strong>Catatan:</strong> Standar industri klasik dengan proteksi input $\pm 40\text{ V}$ dan rasio presisi terhadap daya yang seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi setiap parameter kunci <code>INA128</code> untuk perancangan *error budget* yang jujur.</p>
  <h4>Poin bahasan</h4><p>Persamaan *gain* $G = 1 + 50\text{ k}\Omega / R_G$; offset input $V_{os}$ <code>50 µV</code> max; drift <code>0.5 µV/°C</code> max; $I_B$ <code>5 nA</code> max; derau <code>8 nV/√Hz</code>; CMR <code>120 dB</code> min; suplai $\pm 2{,}25$ hingga $\pm 18\text{ V}$; $I_Q$ <code>700 µA</code>; BW <code>1.3 MHz</code> G=1.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrated input protection: rangkaian klem arus internal yang menahan lonjakan tegangan kontinu hingga $\pm 40\text{ V}$ tanpa merusak silikon meski catudaya mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_G = \frac{50\text{ k}\Omega}{G - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk merancang <code>INA128</code> pada *gain* $G=50$, dibutuhkan $R_G = 50\text{ k}\Omega / 49 \approx 1{,}02\text{ k}\Omega$. Pada kondisi *power-off*, proteksi internal $\pm 40\text{ V}$ melindungi antarmuka terhadap korsleting rel $24\text{ V}$ PLC. Latihan: Hitung offset maksimum RTI akibat perubahan suhu $+25^\circ\text{C}$ ke $+85^\circ\text{C}$ ($\Delta T=60^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Pada arus bias <code>5 nA</code> max, hindari impedansi sumber tidak seimbang di atas puluhan kiloohm.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama dengan <code>AD620</code> di Subbab B. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus <code>49.4 kΩ</code> milik <code>AD620</code> saat menyusun BOM untuk <code>INA128</code> (dan sebaliknya).</p>
  </details>
  <details>
  <summary><h3>B. Bedah Spesifikasi ADI AD620 (B-Grade)</h3></summary>
  <p><strong>Catatan:</strong> Penguat instrumentasi ekonomis populer dengan rentang *gain* sangat lebar ($1$ hingga $10\,000$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelas standar (A-grade) vs presisi (B-grade) pada datasheet <code>AD620</code>.</p>
  <h4>Poin bahasan</h4><p>Persamaan $G = 1 + 49{,}4\text{ k}\Omega / R_G$; suplai $\pm 2{,}3$ hingga $\pm 18\text{ V}$; $I_Q$ <code>1.3 mA</code> max; B-grade: <code>50 µV</code> max $V_{os}$, <code>0.6 µV/°C</code> max drift, <code>1.0 nA</code> max $I_B$, <code>100 dB</code> min CMRR G=10, <code>9 nV/√Hz</code> @ 1 kHz, <code>120 kHz</code> BW G=100, <code>15 µs</code> settling to <code>0.01%</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Laser-trimmed grade binning: pemisahan chip dari wafer yang sama berdasarkan toleransi offset, drift, dan CMRR terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_G = \frac{49{,}4\text{ k}\Omega}{G - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memilih <code>AD620B</code> pada *gain* $G=100$ memerlukan $R_G = 49{,}4\text{ k}\Omega / 99 \approx 499\ \Omega$. Dengan $I_B=1{,}0\text{ nA}$ max, galat tegangan input pada ketidakseimbangan sumber $1\text{ k}\Omega$ hanyalah $1\ \mu\text{V}$ — lima kali lebih kecil daripada <code>INA128</code>. Latihan: Hitung kesalahan *gain* jika resistor $499\ \Omega$ bertoleransi $1\%$ diganti ke $0{,}1\%$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan perlindungan input eksternal ditambahkan karena proteksi internal tidak seluas $\pm 40\text{ V}$ pada <code>INA128</code>.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan input Bab 7. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spesifikasi B-grade di dokumen desain namun memesan nomor komponen A-grade di BOM.</p>
  </details>
  <details>
  <summary><h3>C. Bedah Spesifikasi ADI AD8421 (Ultra-Low Noise, High Speed)</h3></summary>
  <p><strong>Catatan:</strong> Pilihan unggulan untuk akuisisi data presisi tinggi, pita lebar, dan waktu *settling* sub-mikrodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan derau tegangan <code>3.2 nV/√Hz</code> dan CMRR frekuensi tinggi <code>AD8421</code>.</p>
  <h4>Poin bahasan</h4><p>Derau <code>3.2 nV/√Hz</code> max @ 1 kHz; derau arus <code>200 fA/√Hz</code>; $I_Q$ <code>2.3 mA</code> max; <code>10 MHz</code> BW G=1; <code>2 MHz</code> BW G=100; <code>0.6 µs</code> settling to <code>0.001%</code> G=10; <code>35 V/µs</code> SR; CMRR <code>94 dB</code> min G=1 dan <code>80 dB</code> @ 20 kHz G=1; drift <code>0.2 µV/°C</code> max; $I_B$ <code>500 pA</code> max; suplai $\pm 2{,}5$ hingga $\pm 18\text{ V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Current-noise corner resistance: nilai impedansi sumber di mana derau arus input ($i_n R_s$) menyamai derau tegangan input ($e_n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{s,\text{corner}} = \frac{e_n}{i_n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk <code>AD8421</code>, rasio $3{,}2\text{ nV} / 200\text{ fA} = 16\text{ k}\Omega$. Artinya untuk sensor berimpedansi di bawah $16\text{ k}\Omega$ (seperti *load cell* $350\ \Omega$ atau geofon), derau tegangan internal yang sangat rendah mendominasi dengan performa SNR luar biasa. Latihan: Hitung total densitas derau RTI pada $R_s=1\text{ k}\Omega$ (memasukkan derau termal $4\text{ nV}/\sqrt{\text{Hz}}$).</p>
  <h4>Batas Cakupan</h4><p>Konsumsi arus <code>2.3 mA</code> max lebih tinggi dibanding IC *low-power* baterai.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan derau Bab 5. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>AD8421</code> untuk sensor piezo berimpedansi $10\text{ M}\Omega$ tanpa memeriksa kontribusi derau arus input.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Head-to-Head Tiga Kandidat Industri</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan perbedaan presisi DC, kecepatan AC, derau, dan daya dalam satu acuan objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih IC terbaik berdasarkan kasus penggunaan nyata tanpa terjebak satu merek.</p>
  <h4>Poin bahasan</h4><p>Perbandingan side-by-side <code>INA128</code> vs <code>AD620B</code> vs <code>AD8421</code> pada $V_{os}$, drift, $I_B$, derau, BW, *settling*, $I_Q$, dan rentang suplai.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameterized benchmark: metode perbandingan perangkat menggunakan kondisi uji setara (mis. $G=100$, $+25^\circ\text{C}$, $V_S=\pm 15\text{ V}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi *total RTI error* = $\sqrt{(V_{os} + \Delta T \cdot \text{drift})^2 + (I_B \cdot \Delta R_s)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada *gain* $G=100$ dan $\Delta T=40^\circ\text{C}$, drift termal maksimum menyumbang <code>20 µV</code> (<code>INA128</code>), <code>24 µV</code> (<code>AD620B</code>), dan hanya <code>8 µV</code> (<code>AD8421</code>). Namun bila dibutuhkan proteksi input $\pm 40\text{ V}$ bawaan, <code>INA128</code> tetap menonjol. Latihan: Pilih IC paling ekonomis dan tepat untuk proyek *strain gauge* $50\text{ Hz}$ dengan suplai $\pm 5\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai harga dan stok pasar berubah sewaktu-waktu; periksa status siklus hidup IC sebelum produksi.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke studi kasus sensor Bab 6. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka *typical* dari satu datasheet terhadap angka *max* dari datasheet kompetitor.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Catatan Kaki Datasheet dan Kondisi Uji Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Angka utama di halaman 1 sering diukur pada kondisi ideal yang berbeda dari aplikasi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari jebakan membaca *headline specs* tanpa memeriksa kondisi uji (<code>VS</code>, <code>G</code>, <code>RL</code>, <code>T_A</code>).</p>
  <h4>Poin bahasan</h4><p>Perbedaan nilai *min/max* terjamin vs *typical*; suhu uji $+25^\circ\text{C}$ vs rentang penuh $-40^\circ\text{C}$ hingga $+85^\circ\text{C}$; efek *gain* terhadap <code>VOS</code> dan <code>CMRR</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Guaranteed maximum specification: batas terburuk yang diuji 100% di lini produksi atau dijamin melalui karakterisasi statistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konservatif desain: gunakan selalu kolom <strong>Max</strong> (atau <strong>Min</strong> untuk CMRR) saat menghitung batas aman produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Halaman depan datasheet sering menampilkan CMRR di *gain* $G=1000$ ($130\text{ dB}$), padahal aplikasi Anda menggunakan *gain* $G=1$ di mana CMRR turun menjadi $94\text{ dB}$ (<code>AD8421</code>). Membaca tabel lengkap menghindarkan galat sebesar lebih dari $60\times$. Latihan: Periksa nilai $I_{os}$ (arus *offset*) vs $I_B$ (arus *bias*) pada <code>INA128</code>.</p>
  <h4>Batas Cakupan</h4><p>Kurva grafik tipikal tetap berguna untuk memahami tren frekuensi dan suhu.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebiasaan wajib sebelum menyusun *error budget* Bab 13. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka *typical* pada halaman depan langsung ke laporan toleransi desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Analisis Derau, Drift, dan Arus Bias pada In-Amp</h2></summary>
<p><strong>Catatan:</strong> Menghitung lantai derau total agar resolusi sistem sensor benar-benar tercapai.</p>
  <details>
  <summary><h3>A. Pemodelan Derau Tegangan Input ($e_{ni}$), Output ($e_{no}$), dan $R_G$</h3></summary>
  <p><strong>Catatan:</strong> Pada *gain* tinggi, $e_{ni}$ dan derau termal $R_G$ mendominasi; pada *gain* rendah, $e_{no}$ yang menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total densitas derau spektral RTI dari sebuah penguat instrumentasi.</p>
  <h4>Poin bahasan</h4><p>Komponen tak berkorelasi yang dijumlahkan secara kuadratik (*root-sum-square*); kontribusi derau Johnson resistor $R_G$ ($\sqrt{4kTR_G}$) dan resistansi sumber sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Total RTI noise density $e_{n,\text{RTI}}$: akar jumlah kuadrat dari seluruh sumber derau tegangan dan arus yang dirujuk ke pin input.</p>
  <h4>Rumus &amp; prosedur</h4><p>$e_{n,\text{RTI}} = \sqrt{e_{ni}^2 + \left(\frac{e_{no}}{G}\right)^2 + 4kT(R_G + R_{s+} + R_{s-}) + i_{n+}^2 R_{s+}^2 + i_{n-}^2 R_{s-}^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: <code>AD8421</code> ($e_{ni}=3{,}2\text{ nV}/\sqrt{\text{Hz}}$) disetel pada $G=100$ ($R_G \approx 100\ \Omega$, derau termal $1{,}29\text{ nV}/\sqrt{\text{Hz}}$). Dengan sensor jembatan $350\ \Omega$ ($e_{R}=2{,}4\text{ nV}/\sqrt{\text{Hz}}$), kontribusi $e_{no}/G$ sangat kecil sehingga total derau RTI mendekati $\sqrt{3{,}2^2 + 1{,}29^2 + 2{,}4^2} \approx 4{,}2\text{ nV}/\sqrt{\text{Hz}}$. Latihan: Hitung kembali jika *gain* diturunkan ke $G=1$ (menggunakan $e_{no}=60\text{ nV}/\sqrt{\text{Hz}}$).</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi di bawah $10\text{ Hz}$, derau $1/f$ (*flicker*) harus diintegrasikan secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pengurangan derau pita dengan filter RC Bab 8. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Melupakan derau termal resistor $R_G$ dan sumber sensor saat menghitung SNR.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Derau Pita Lebar dan Konversi ke Peak-to-Peak</h3></summary>
  <p><strong>Catatan:</strong> Nilai RMS dikonversi menjadi *peak-to-peak* menggunakan faktor puncak statistik (*crest factor* $6{,}6$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan ayunan derau nyata di layar osiloskop atau kode *flicker* pada pembacaan ADC.</p>
  <h4>Poin bahasan</h4><p>Bandwidth derau ekuivalen (*ENBW* = $1{,}57 \cdot f_{-3\text{dB}}$ untuk filter orde satu); faktor konversi $6{,}6\times$ untuk probabilitas $99{,}9\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>ENBW (Equivalent Noise Bandwidth): lebar pita persegi ideal yang meloloskan daya derau sama dengan filter analog aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{n,\text{rms}} = e_{n,\text{RTI}} \cdot \sqrt{1{,}57 \cdot f_{-3\text{dB}}}$ dan $V_{n,\text{pp}} \approx 6{,}6 \cdot V_{n,\text{rms}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Densitas derau <code>4.2 nV/√Hz</code> melewati filter RC *low-pass* $f_{-3\text{dB}}=100\text{ Hz}$. Diperoleh $V_{n,\text{rms}} = 4{,}2 \cdot \sqrt{157} \approx 52{,}6\text{ nV}_{\text{rms}}$, atau $V_{n,\text{pp}} \approx 0{,}35\ \mu\text{V}_{\text{pp}}$. Latihan: Hitung lonjakan $V_{n,\text{pp}}$ bila filter dinaikkan ke $10\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan lonjakan impulsif *burst/popcorn noise* atau interferensi eksternal.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan resolusi efektif ENOB pada Bab 19. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan densitas derau langsung dengan $f_{-3\text{dB}}$ tanpa akar kuadrat dan faktor ENBW.</p>
  </details>
  <details>
  <summary><h3>C. Jalur Return Arus Bias Input ($I_B$) dan Bahaya Sensor Mengambang</h3></summary>
  <p><strong>Catatan:</strong> In-Amp tanpa jalur arus balik DC menuju ground akan cepat jenuh (*rail out*) meskipun sinyal input nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan jalur *bias current return* pada termokopel mengambang, sensor piezo, dan masukan *AC-coupled*.</p>
  <h4>Poin bahasan</h4><p>Penyebab saturasi keluaran akibat akumulasi $I_B$ pada kapasitor kopling; penempatan resistor *pull-down* simetris $R_B$ ke ground; keseimbangan offset $I_{os} \cdot R_B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias return resistor $R_B$: resistor bernilai tinggi ($10\text{ k}\Omega$ hingga $10\text{ M}\Omega$) yang menyediakan lintasan arus DC kecil bagi transistor input In-Amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat offset tegangan DC akibat $I_B$: $V_{e,IB} = I_B \cdot (R_{s+} - R_{s-}) + I_{os} \cdot \frac{R_{s+} + R_{s-}}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Termokopel terisolasi mengambang dihubungkan ke <code>INA128</code> ($I_B=5\text{ nA}$ max). Memasang resistor $R_B=100\text{ k}\Omega$ dari pin <code>-IN</code> ke ground membuat tegangan bias hanya $0{,}5\text{ mV}$ ($V_{cm}$ aman) dan mencegah keluaran menempel di rel suplai. Latihan: Mengapa lebih baik memasang dua resistor $R_B$ simetris di <code>+IN</code> dan <code>-IN</code> pada input *AC-coupled*?</p>
  <h4>Batas Cakupan</h4><p>Pada input *AC-coupled*, $R_B$ dan $C_c$ membentuk filter *high-pass* $f_{hp} = 1/(2\pi R_B C_c)$.</p>
  <h4>Keterkaitan</h4><p>Sangat kritis pada studi kasus termokopel dan ECG di Bab 6. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sensor piezo atau kapasitor kopling langsung ke input In-Amp tanpa resistor jalur arus bias ke ground.</p>
  </details>
  <details>
  <summary><h3>D. Drift Suhu Total: Offset Drift vs Gain Drift</h3></summary>
  <p><strong>Catatan:</strong> Dua komponen utama yang menentukan akurasi jangka panjang di luar ruang ber-AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan galat aditif (*offset drift*) dari galat multiplikatif (*gain drift*) dan kontribusi koefisien suhu $R_G$.</p>
  <h4>Poin bahasan</h4><p>Pengaruh *tempco* $R_G$ ($5\text{ ppm}/^\circ\text{C}$ thin-film vs $100\text{ ppm}/^\circ\text{C}$ thick-film) yang langsung menambah *gain drift* IC; kalibrasi dua titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain drift total: penjumlahan pergeseran koefisien suhu internal In-Amp dan koefisien suhu resistor eksternal $R_G$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{TC}_{G,\text{total}} \approx \text{TC}_{G,\text{IC}} + \text{TC}_{R_G}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor menghasilkan skala penuh $10\text{ mV}$ di suhu kerja $+25^\circ\text{C} \pm 30^\circ\text{C}$. Jika <code>INA128</code> memiliki drift offset <code>0.5 µV/°C</code> ($15\ \mu\text{V}$ atau $0{,}15\%$ FS) dan $R_G$ memiliki *tempco* $100\text{ ppm}/^\circ\text{C}$ ($0{,}3\%$ FS), total *drift* mencapai $0{,}45\%$. Mengganti $R_G$ ke *thin-film* $10\text{ ppm}/^\circ\text{C}$ memangkas porsi *gain drift* sepuluh kali lipat. Latihan: Tentukan berapa *tempco* $R_G$ maksimum agar galat $<0{,}1\%$ di $\Delta T=50^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan *self-heating* termal dari daya statis IC sendiri.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke anggaran galat Bab 13. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membeli IC presisi mahal ber-*drift* $0{,}2\ \mu\text{V}/^\circ\text{C}$ namun memasang $R_G$ murah $200\text{ ppm}/^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Efek Self-Heating dan Tegangan Thermoelectric (EMF)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan suhu kecil di antara dua kaki resistor input mampu menciptakan tegangan termokopel mikrovolt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan tegangan galat *Seebeck* pada jalur tembaga-solder-komponen presisi.</p>
  <h4>Poin bahasan</h4><p>Pasangan solder-tembaga menghasilkan $\sim 1\text{--}3\ \mu\text{V}/^\circ\text{C}$; penempatan jalur <code>+IN</code> dan <code>-IN</code> simetris jauh dari sumber panas (regulator/MCU); orientasi resistor seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermoelectric EMF (efek Seebeck): tegangan DC tak diinginkan yang timbul akibat perbedaan suhu di antara dua sambungan logam berbeda pada lintasan sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\text{emf}} = S \cdot (T_1 - T_2)$, di mana $S$ adalah koefisien Seebeck sambungan ($\mu\text{V}/^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Satu kaki resistor input berjarak dekat regulator daya sehingga $2^\circ\text{C}$ lebih panas dari kaki sebelahnya. Dengan sambungan $3\ \mu\text{V}/^\circ\text{C}$, muncul tegangan offset palsu sebesar $6\ \mu\text{V}$ — melampaui spesifikasi *zero-drift*. Latihan: Sebutkan dua aturan tata letak PCB untuk menyeimbangkan gradien suhu input.</p>
  <h4>Batas Cakupan</h4><p>Berlaku kritis untuk pengukuran presisi DC di bawah $100\ \mu\text{V}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke praktik layout presisi Bab 10. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan In-Amp presisi tepat di samping LDO panas atau kipas pendingin asimetris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aplikasi Antarmuka Sensor: Load Cell, Termokopel, RTD, dan Biopotensial</h2></summary>
<p><strong>Catatan:</strong> Pola desain siap pakai untuk empat jenis sensor paling umum di industri dan medis.</p>
  <details>
  <summary><h3>A. Pengkondisi Sinyal Jembatan Wheatstone (Load Cell & Strain Gauge)</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran rasio-metrik menghilangkan kebutuhan referensi tegangan absolut ultra-presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian eksitasi dan penguatan untuk *load cell* $350\ \Omega$ dengan sensitivitas $2\text{ mV/V}$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tegangan eksitasi yang sama sebagai referensi ADC (*ratiometric measurement*); perhitungan *gain* optimal untuk skala penuh; eliminasi galat jatuh tegangan kabel (*remote sense*).</p>
  <h4>Definisi &amp; notasi</h4><p>Ratiometric measurement: metode di mana keluaran sensor dan rentang penuh ADC sama-sama proporsional terhadap tegangan eksitasi sehingga perubahan suplai saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran jembatan: $V_{diff} = S_{\text{load}} \cdot V_{\text{exc}} \cdot \frac{W}{W_{\max}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: *Load cell* $2\text{ mV/V}$ dieksitasi $5\text{ V}$ menghasilkan $V_{diff}=10\text{ mV}$ pada beban penuh. Menggunakan <code>INA128</code> dengan *gain* $G=250$ ($R_G \approx 200\ \Omega$) menaikkan sinyal menjadi $2{,}5\text{ V}$ yang ideal bagi ADC. Latihan: Hitung pengaruh perubahan tegangan eksitasi $-2\%$ terhadap pembacaan rasio-metrik vs non-rasio-metrik.</p>
  <h4>Batas Cakupan</h4><p>Pastikan tegangan *common-mode* jembatan $V_{\text{exc}}/2$ nyaman di dalam *diamond plot* In-Amp.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pengantar *diamond plot* Bab 2. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai catudaya $5\text{ V}$ berderau untuk jembatan sementara ADC memakai referensi internal $2{,}5\text{ V}$ terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Antarmuka Termokopel dan Cold-Junction Compensation (CJC)</h3></summary>
  <p><strong>Catatan:</strong> Sinyal mikrovolt sangat lemah membutuhkan filter RF dan sensor suhu referensi lokal di terminal konektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang antarmuka termokopel tipe-K lengkap dengan jalur arus bias dan kompensasi sambungan dingin.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tipe-K ($\approx 41\ \mu\text{V}/^\circ\text{C}$); pemasangan resistor *bias return* ke ground; penempatan sensor suhu CJC menempel di blok terminal konektor; *open-thermocouple detection*.</p>
  <h4>Definisi &amp; notasi</h4><p>Cold-junction compensation (CJC): pengukuran suhu aktual di titik sambungan kabel termokopel ke tembaga PCB untuk mengoreksi tegangan referensi absolut.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\text{total}} = V_{\text{TC}}(T_{\text{ukur}}) - V_{\text{TC}}(T_{\text{CJC}})$, sehingga $T_{\text{ukur}}$ dihitung dari penjumlahan tegangan ekivalen $T_{\text{CJC}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Termokopel tipe-K mengukur tungku $500^\circ\text{C}$ dengan suhu blok terminal $25^\circ\text{C}$ ($\Delta T=475^\circ\text{C}$), menghasilkan sekitar $19{,}6\text{ mV}$. Dengan <code>INA128</code> di *gain* $G=100$, sinyal menjadi $1{,}96\text{ V}$ di ADC. Latihan: Hitung kesalahan suhu yang muncul bila sensor CJC meleset $2^\circ\text{C}$ dari suhu blok terminal sebenarnya.</p>
  <h4>Batas Cakupan</h4><p>Untuk rentang suhu luas, gunakan tabel polinomial NIST ITS-90 di mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip *bias return* Bab 5 dan proteksi input Bab 7. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kedua pin termokopel terputus dari referensi DC sehingga In-Amp cepat jenuh.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka Sensor RTD (PT100 / PT1000) Tiga dan Empat Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan eksitasi sumber arus konstan presisi untuk mengonversi resistansi menjadi tegangan linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeliminasi galat resistansi kawat panjang menggunakan konfigurasi 3-kawat atau 4-kawat (*Kelvin*).</p>
  <h4>Poin bahasan</h4><p>Pencegahan *self-heating* RTD (arus eksitasi rendah $100\ \mu\text{A}$ hingga $1\text{ mA}$); pembatalan resistansi kawat $R_w$ dengan pembacaan *sense* berimpedansi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran Kelvin (4-kawat): pemisahan sepasang kabel pengantar arus eksitasi dari sepasang kabel pembaca tegangan In-Amp agar arus pada kabel *sense* mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\text{RTD}} = I_{\text{exc}} \cdot R_{\text{RTD}}(T)$, dan disipasi daya sensor $P = I_{\text{exc}}^2 R_{\text{RTD}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: RTD PT100 ($100\ \Omega$ @ $0^\circ\text{C}$) dieksitasi arus $I_{\text{exc}}=1\text{ mA}$ menghasilkan $100\text{ mV}$ @ $0^\circ\text{C}$ dan perubahan $0{,}385\text{ mV}/^\circ\text{C}$. Daya *self-heating* hanya $0{,}1\text{ mW}$ (sangat aman). Dengan <code>AD620B</code> di *gain* $G=10$, sensitivitas menjadi $3{,}85\text{ mV}/^\circ\text{C}$. Latihan: Hitung galat suhu jika kawat sepanjang $20\text{ m}$ ($1\ \Omega$) digunakan dalam konfigurasi 2-kawat.</p>
  <h4>Batas Cakupan</h4><p>Pastikan tegangan jatuh total $I_{\text{exc}}(R_{\text{RTD}} + 2R_w)$ tidak melampaui *compliance voltage* sumber arus.</p>
  <h4>Keterkaitan</h4><p>Pelengkap pengukuran suhu Subbab B. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus eksitasi $10\text{ mA}$ pada PT1000 sehingga memanaskan elemen sensor $0{,}1\text{ W}$ dan merusak pembacaan.</p>
  </details>
  <details>
  <summary><h3>D. Penguat Biopotensial (ECG / EMG) dan Driven Right Leg (DRL)</h3></summary>
  <p><strong>Catatan:</strong> Sinyal tubuh manusia beramplitudo sangat kecil ($0{,}5\text{--}2\text{ mV}$) dan dikepung interferensi $50\text{ Hz}/60\text{ Hz}$ puluhan volt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian depan biopotensial dengan penolakan jala tinggi dan keselamatan arus bocor pasien.</p>
  <h4>Poin bahasan</h4><p>Penggunaan *right-leg drive* (RLD/DRL) untuk mengumpan balik invers tegangan *common-mode* ke tubuh; pembatasan arus batas pasien ($<10\ \mu\text{A}$ sesuai standar medis); filter *high-pass* $0{,}05\text{--}0{,}5\text{ Hz}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Driven Right Leg (DRL): sirkuit umpan balik negatif aktif yang menurunkan tegangan *common-mode* pada tubuh pasien dengan menyuntikkan sinyal kebalikannya melalui resistor proteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi tegangan *common-mode* tambahan: $\text{CMRR}_{\text{DRL}} = 1 + A_{\text{DRL}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian DRL dengan penguatan invert $39\times$ meningkatkan penolakan gangguan $50\text{ Hz}$ tambahan sekitar $32\text{ dB}$ di atas CMRR intrinsik In-Amp (<code>INA128</code> atau <code>AD620B</code>). Resistor seri proteksi $390\text{ k}\Omega$ membatasi arus gangguan ke pasien tetap di bawah batas aman. Latihan: Mengapa *gain* tahap pertama ECG biasanya dibatasi di $G=5\text{--}10$ sebelum filter *high-pass*?</p>
  <h4>Batas Cakupan</h4><p>Untuk perangkat medis produksi nyata, wajib dilengkapi isolasi galvanik teruji standar IEC 60601-1 (dibahas di Bab 11–18).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan input (Bab 7) dan penguat isolasi (Bab 11). Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan *gain* $G=1000$ langsung di In-Amp tahap pertama sehingga *half-cell potential* elektroda ($\pm 300\text{ mV}$) langsung membuat keluaran jenuh.</p>
  </details>
  <details>
  <summary><h3>E. Sensing Arus Shunt Sisi Rendah dan Sisi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara *current-sense amplifier* khusus atau In-Amp presisi berdasarkan tegangan *common-mode* rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur arus beban DC/AC menggunakan resistor *shunt* berohm kecil tanpa mengganggu tegangan suplai.</p>
  <h4>Poin bahasan</h4><p>Perbedaan *low-side* (dekat ground) vs *high-side* (pada rel positif $+12\text{ V}/+24\text{ V}$); batas $V_{cm}$ In-Amp; *Kelvin routing* pad resistor *shunt*.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-side vs High-side sensing: penempatan resistor *shunt* di jalur balik ground (sisi rendah) vs di jalur suplai beban (sisi tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan *shunt*: $V_{\text{shunt}} = I_{\text{load}} \cdot R_{\text{shunt}}$, dengan disipasi $P = I_{\text{load}}^2 R_{\text{shunt}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk mengukur arus beban $0\text{--}5\text{ A}$ pada rel $+12\text{ V}$ dengan batas jatuh tegangan $50\text{ mV}$, digunakan resistor *shunt* $10\text{ m}\Omega$ ($0{,}25\text{ W}$). Dengan suplai In-Amp $\pm 15\text{ V}$, <code>INA128</code> atau <code>AD8421</code> mampu membaca tegangan *common-mode* $+12\text{ V}$ langsung pada *gain* $G=50$ ($0\text{--}2{,}5\text{ V}$). Latihan: Mengapa rel $+24\text{ V}$ memerlukan *high-side current sense amp* atau penguat isolasi?</p>
  <h4>Batas Cakupan</h4><p>Untuk tegangan rel di atas batas suplai In-Amp, beralihlah ke IC *current-sense* khusus atau <code>ISO124</code>.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke penguat isolasi untuk *grid/motor* Bab 17. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur pembacaan *shunt* di sisi luar pad solder daya tinggi sehingga resistansi jejak tembaga menambah galat puluhan persen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Proteksi Input Sensor dan Ketahanan ESD / Overvoltage</h2></summary>
<p><strong>Catatan:</strong> Melindungi penguat presisi dari lonjakan industri tanpa merusak CMRR dan derau.</p>
  <details>
  <summary><h3>A. Resistor Pembatas Arus Seri dan Trade-Off Derau / CMRR</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan resistor proteksi sebesar $10\text{ k}\Omega$ juga menambahkan derau termal $12{,}8\text{ nV}/\sqrt{\text{Hz}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai resistor seri pembatas arus ($R_{\text{prot}}$) agar dioda internal tetap aman pada lonjakan tegangan.</p>
  <h4>Poin bahasan</h4><p>Batas arus klem internal (umumnya $5\text{--}10\text{ mA}$); pencocokan toleransi resistor antara <code>+IN</code> dan <code>-IN</code>; perbandingan daya disipasi kontinu pada kondisi hubung singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Overvoltage current limiting: pembatasan arus gangguan maksimum yang mengalir ke sambungan dioda proteksi ESD internal IC.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\text{prot}} \ge \frac{V_{\text{fault,max}} - V_{\text{supply}}}{I_{\text{clamp,max}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk melindungi <code>AD620B</code> ($\pm 15\text{ V}$) dari kesalahan sambung kabel $+24\text{ V}$ (atau $+48\text{ V}$ PLC) dengan batas arus klem $5\text{ mA}$, dibutuhkan $R_{\text{prot}} = (48-15)/0{,}005 = 6{,}6\text{ k}\Omega$ (pilih $6{,}8\text{ k}\Omega$ atau $10\text{ k}\Omega$). Perhatikan bahwa <code>INA128</code> sudah memiliki proteksi $\pm 40\text{ V}$ internal sehingga mengurangi beban komponen luar. Latihan: Hitung daya disipasi pada $R_{\text{prot}}=10\text{ k}\Omega$ saat tersambung ke $+48\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Jangan melampaui *voltage rating* fisik resistor SMD (biasanya $50\text{--}150\text{ V}$).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke spesifikasi proteksi <code>INA128</code> pada Bab 4. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor *fusible* atau resistor bertoleransi longgar $5\%$ yang merusak keseimbangan impedansi input.</p>
  </details>
  <details>
  <summary><h3>B. Dioda Klem Eksternal, TVS, dan Efek Arus Bocor</h3></summary>
  <p><strong>Catatan:</strong> Dioda Schottky memiliki arus bocor mikroampere di suhu panas yang bisa merusak pembacaan sensor impedansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dioda klem berarus bocor rendah (*low-leakage*) dan TVS yang tidak mengganggu presisi DC.</p>
  <h4>Poin bahasan</h4><p>Perbandingan arus bocor dioda <code>1N4148</code> vs dioda *picoamp* (<code>BAV199</code>) vs *Schottky*; kapasitansi parasitik TVS dan efeknya pada CMRR AC.</p>
  <h4>Definisi &amp; notasi</h4><p>Leakage-induced offset: tegangan galat DC yang dihasilkan oleh arus bocor terbalik dioda proteksi saat melewati resistor sumber/proteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{e,\text{leak}} = I_{\text{leak}}(T) \cdot R_{\text{prot}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dioda Schottky standar memiliki arus bocor $I_{\text{leak}} = 5\ \mu\text{A}$ pada $+85^\circ\text{C}$. Melewati $R_{\text{prot}}=10\text{ k}\Omega$, muncul galat DC tak terduga sebesar $50\text{ mV}$. Menggantinya dengan <code>BAV199</code> ($I_{\text{leak}} < 5\text{ nA}$ @ $+85^\circ\text{C}$) menekan galat menjadi $<50\ \mu\text{V}$. Latihan: Evaluasi dampak ketidakseimbangan kapasitansi TVS sebesar $20\text{ pF}$ pada frekuensi $10\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Dioda *low-leakage* standar memiliki kapasitas lonjakan arus lebih kecil daripada TVS daya.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan filter RFI Bab 8. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda zener atau Schottky murah tepat di jalur sensor presisi mikrovolt.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi ESD (IEC 61000-4-2) dan Surge (IEC 61000-4-5)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pulsa cepat berenergi rendah (ESD) dari lonjakan lambat berenergi besar (petir/induktif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun proteksi bertingkat (*multi-stage*) pada terminal kabel sensor luar ruang.</p>
  <h4>Poin bahasan</h4><p>Tahap primer (GDT/TVS besar di konektor) untuk menyerap energi *surge*; resistor pembatas perantara; tahap sekunder (dioda klem cepat di dekat IC).</p>
  <h4>Definisi &amp; notasi</h4><p>Coordinated surge protection: strategi dua tahap di mana komponen penyerap energi tinggi berada di pintu masuk papan dan klem presisi cepat melindungi pin IC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinasi tegangan: tegangan klem tahap primer harus memicu sebelum resistor seri atau klem sekunder rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saluran *load cell* luar ruang dipasang TVS *bidirectional* <code>30 V</code> di konektor (menyerap *surge*), diikuti resistor *pulse-rated* $1\text{ k}\Omega$, lalu klem <code>BAV199</code> ke rel suplai $\pm 15\text{ V}$. Saat terjadi lonjakan ESD <code>8 kV</code>, TVS primer membuang mayoritas muatan ke *chassis ground*. Latihan: Mengapa jalur ground TVS tidak boleh melewati bidang ground analog presisi?</p>
  <h4>Batas Cakupan</h4><p>Untuk sertifikasi EMC resmi, lakukan uji injeksi langsung sesuai standar produk akhir.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan isolasi Bab 15. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan jalur balik arus ESD dari konektor melewati pin ground IC In-Amp.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Power Sequencing dan Kondisi Input Hidup Saat IC Mati</h3></summary>
  <p><strong>Catatan:</strong> Sensor aktif yang terus mengirim tegangan saat catudaya In-Amp mati dapat mengalirkan arus *back-powering* lewat dioda ESD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan *latch-up* dan *phantom powering* ketika tegangan input mendahului catudaya.</p>
  <h4>Poin bahasan</h4><p>Jalur konduksi dioda internal dari pin input ke rel <code>VDD</code>; resistor seri pembatas arus kontinu; penggunaan *zero-power* isolator bila diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Back-powering (phantom powering): kondisi di mana sinyal masukan menghidupkan sebagian sirkuit IC secara tak disengaja melalui dioda ESD internal saat suplai utama nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arus masukan *power-off* $I_{\text{in,off}} = (V_{\text{in}} - V_D)/R_{\text{prot}} \le I_{\text{max,spec}}$ (umumnya $\le 1\text{ mA}$ kontinu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor eksternal aktif mengeluarkan $10\text{ V}$ sementara papan akuisisi masih mati ($V_{DD}=0\text{ V}$). Dengan <code>INA128</code> yang tahan $\pm 40\text{ V}$, kondisi ini aman secara fisik; namun pada IC lain tanpa fitur *power-off*, diperlukan $R_{\text{prot}} \ge 10\text{ k}\Omega$. Latihan: Jelaskan gejala mikrokontroler yang tampak menyala redup saat saklar daya utama dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Beberapa IC *overvoltage-protected* (OVP) modern menghilangkan dioda ESD ke rel <code>VDD</code> sepenuhnya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan catudaya Bab 9. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran sistem berdaya independen langsung ke In-Amp tanpa membatasi arus saat mati.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Proteksi Input terhadap Total Impedansi dan Waktu Settling</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi resistor proteksi seri dan kapasitor TVS menciptakan filter RC tak disengaja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa rangkaian proteksi tidak memangkas *bandwidth* sinyal atau merusak *settling* ADC.</p>
  <h4>Poin bahasan</h4><p>Perhitungan kutub $f_p = 1/(2\pi R_{\text{prot}} C_{\text{TVS}})$; pengaruh toleransi $C_{\text{TVS}}$ terhadap penurunan CMRR AC.</p>
  <h4>Definisi &amp; notasi</h4><p>Unintended RC roll-off: penurunan pita frekuensi sinyal berguna akibat interaksi resistansi proteksi dan kapasitansi parasitik komponen klem.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{p,\text{prot}} = \frac{1}{2\pi R_{\text{prot}} (C_{\text{TVS}} + C_{\text{in}})}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memasang $R_{\text{prot}}=10\text{ k}\Omega$ dengan dioda TVS berkapasitansi $100\text{ pF}$ membentuk filter *low-pass* di $159\text{ kHz}$ — cukup aman untuk sensor suhu lambat, namun memangkas sinyal ultrasonik atau *settling* cepat <code>AD8421</code> (<code>2 MHz</code>). Latihan: Hitung kapasitansi TVS maksimum yang diizinkan jika dibutuhkan $f_p \ge 1\text{ MHz}$ dengan $R_{\text{prot}}=1\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Pada aplikasi frekuensi tinggi, pilih dioda ESD ultra-rendah kapasitansi ($<1\text{ pF}$).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan desain filter RFI Bab 8. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan TVS berkapasitansi $1\text{ nF}$ pada jalur penguat instrumentasi pita lebar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Filter RFI Input dan Preservasi CMRR pada Frekuensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Mencegah rektifikasi gelombang radio (EMI) menjadi pergeseran offset DC permanen.</p>
  <details>
  <summary><h3>A. Fenomena Rektifikasi RFI pada Input Penguat Presisi</h3></summary>
  <p><strong>Catatan:</strong> Sinyal ponsel atau pemancar radio di luar pita penguat akan disearahkan oleh sambungan semikonduktor input menjadi tegangan DC palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan mengapa filter *low-pass* digital setelah ADC tidak dapat memperbaiki offset akibat rektifikasi RFI di input analog.</p>
  <h4>Poin bahasan</h4><p>Non-linearitas sambungan PN basis-emiter input; konversi sinyal MHz menjadi offset DC stabil; keharusan memfilter RFI <strong>sebelum</strong> pin input In-Amp.</p>
  <h4>Definisi &amp; notasi</h4><p>RFI rectification: efek non-linear di mana energi frekuensi radio amplitudo tinggi terdeteksi oleh transistor input dan muncul sebagai pergeseran tegangan DC palsu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar: potong energi RF setidaknya 1–2 dekade di bawah batas *bandwidth* *open-loop* tahap input IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sinyal radio $900\text{ MHz}$ beramplitudo $50\text{ mV}$ yang menembus kabel *load cell* tanpa filter RFI dapat memicu lonjakan offset keluaran puluhan milivolt meski CMRR DC IC sangat tinggi. Filter RFI RC pasif tepat di depan pin input menekan energi RF $>40\text{ dB}$ dan memulihkan stabilitas. Latihan: Mengapa filter perangkat lunak (*moving average*) gagal mengatasi rektifikasi RFI?</p>
  <h4>Batas Cakupan</h4><p>Filter RFI pasif wajib diletakkan sedekat mungkin dengan pin fisik IC In-Amp.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke teknik layout EMC Bab 10. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan kapasitor filter RFI jauh dari IC sehingga jejak PCB di antara kapasitor dan pin IC tetap menjadi antena.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Filter RFI Tiga Kapasitor ($C_D$ dan $C_{CM}$)</h3></summary>
  <p><strong>Catatan:</strong> Rasio $C_D \ge 10 \cdot C_{CM}$ adalah kunci menjaga CMRR AC tetap tinggi meskipun toleransi kapasitor $C_{CM}$ meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter RFI pasif diferensial dan *common-mode* tanpa merusak penolakan *common-mode* IC.</p>
  <h4>Poin bahasan</h4><p>Peran $C_D$ (kapasitor diferensial antar <code>+IN</code> dan <code>-IN</code>) sebagai penyama fasa; perhitungan frekuensi potong *common-mode* ($f_{cm}$) dan diferensial ($f_{diff}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter RFI tiga kapasitor: jaringan simetris terdiri dari dua resistor $R_f$, dua kapasitor ke ground $C_{CM}$, dan satu kapasitor lintas input $C_D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{cm} = \frac{1}{2\pi R_f C_{CM}}$ dan $f_{diff} = \frac{1}{2\pi R_f (2 C_D + C_{CM})}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memilih $R_f=1\text{ k}\Omega$, $C_{CM}=1\text{ nF}$ (C0G $5\%$), dan $C_D=10\text{ nF}$ (rasio $10\times$). Diperoleh $f_{cm} \approx 159\text{ kHz}$ dan $f_{diff} \approx 7{,}58\text{ kHz}$. Ketidakcocokan kapasitor $C_{CM}$ ditekan lebih dari $20\text{ dB}$ oleh kehadiran $C_D$ yang lebih besar. Latihan: Hitung kembali $f_{diff}$ jika $C_D$ dinaikkan menjadi $22\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Gunakan selalu dielektrik C0G/NP0 untuk $C_{CM}$ dan $C_D$ agar bebas perubahan kapasitansi terhadap bias tegangan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keunggulan CMRR AC <code>AD8421</code> (<code>80 dB</code> @ 20 kHz) dari Bab 4. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang hanya dua kapasitor $C_{CM}$ ke ground tanpa kapasitor diferensial $C_D$ yang lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Degradasi CMRR Akibat Ketidakseimbangan $R_f$ dan $C_{CM}$</h3></summary>
  <p><strong>Catatan:</strong> Bahkan toleransi $5\%$ pada kapasitor $C_{CM}$ dapat meruntuhkan CMRR In-Amp di frekuensi $60\text{ Hz}$ hingga puluhan dB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa ketidakseimbangan filter pasif tidak melebihi batas spesifikasi CMRR sistem.</p>
  <h4>Poin bahasan</h4><p>Konversi tegangan *common-mode* ke diferensial akibat beda konstanta waktu $\tau_1 \ne \tau_2$; pemilihan toleransi $0{,}1\%$ untuk $R_f$ dan $1\%\text{--}2\%$ untuk $C_{CM}$ pada aplikasi presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>CM-to-DM conversion: pembentukan sinyal diferensial palsu dari gangguan *common-mode* akibat ketidaksimetrisan impedansi dua jalur masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas kasar penurunan CMRR pada frekuensi $f$: $\text{CMRR}_{\text{filter}} \approx \frac{1}{2\pi f \cdot \Delta(R_f C_{CM})}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua resistor $R_f=1\text{ k}\Omega$ bertoleransi $1\%$ dengan dua kapasitor $C_{CM}=10\text{ nF}$ ($5\%$) memiliki potensi ketidakseimbangan maksimum sekitar $6\%$. Pada $1\text{ kHz}$, filter saja membatasi CMRR hingga sekitar $20\log_{10}(1/(2\pi \cdot 1000 \cdot 6\times 10^{-7})) \approx 48\text{ dB}$ — menghancurkan kinerja IC <code>120 dB</code>! Latihan: Hitung perbaikan CMRR bila $C_{CM}$ diturunkan ke $1\text{ nF}$ dan $C_D=10\text{ nF}$ ditambahkan.</p>
  <h4>Batas Cakupan</h4><p>Semakin tinggi impedansi sumber sensor yang tidak seimbang, semakin parah efek CM-to-DM.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung konsep CMRR Bab 1. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor keramik X7R ($\pm 10\%$ hingga $\pm 15\%$) sebagai $C_{CM}$ pada jalur masukan presisi.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Ferrite Bead dan Common-Mode Choke untuk Filter GHz</h3></summary>
  <p><strong>Catatan:</strong> Kapasitor SMD mulai kehilangan efektivitas penyaringan di ratusan MHz akibat induktansi parasitik ESL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan filter RC dengan *common-mode choke* (CMC) untuk meredam interferensi GSM/Wi-Fi pada kabel panjang.</p>
  <h4>Poin bahasan</h4><p>Impedansi tinggi CMC terhadap arus *common-mode* sambil nyaris nol terhadap sinyal diferensial; risiko kopling induktif bila diletakkan terlalu dekat transformator daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Common-mode choke (CMC): dua gulungan kawat identik pada satu inti ferit yang saling menghilangkan fluks sinyal diferensial namun menahan kuat arus gangguan *common-mode*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: pilih CMC dengan impedansi $>500\ \Omega$ pada pita interferensi target (mis. $100\text{ MHz}\text{--}1\text{ GHz}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kabel *strain gauge* $5\text{ m}$ di pabrik dekat inverter motor dilengkapi CMC $1000\ \Omega$ @ $100\text{ MHz}$ tepat di konektor, diikuti filter RFI RC ($R_f=1\text{ k}\Omega$, $C_{CM}=470\text{ pF}$, $C_D=10\text{ nF}$) di dekat pin <code>INA128</code>. Hasilnya *noise floor* turun $25\text{ dB}$ di area RF. Latihan: Mengapa CMC lebih aman daripada dua *ferrite bead* terpisah untuk menjaga keseimbangan impedansi?</p>
  <h4>Batas Cakupan</h4><p>Pastikan resistansi DC (DCR) kedua belah lilitan CMC simetris dan kecil.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke proteksi EMC Bab 7. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua induktor diskrit terpisah yang berbeda toleransi sehingga merusak simetri jalur.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Filter RFI Menggunakan Simulasi AC dan Transient</h3></summary>
  <p><strong>Catatan:</strong> Menguji fungsi transfer diferensial serta penolakan *common-mode* sebelum tata letak papan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat simulasi SPICE dengan variasi Monte Carlo untuk mengecek CMRR terburuk akibat toleransi komponen.</p>
  <h4>Poin bahasan</h4><p>Uji respons diferensial ($V_{cm}=0$); uji *common-mode* ($V_+=V_-$) dengan toleransi $R_f$ $+1\%/-1\%$ dan $C_{CM}$ $+5\%/-5\%$; pemeriksaan *settling time* langkah input.</p>
  <h4>Definisi &amp; notasi</h4><p>Worst-case mismatch simulation: simulasi di mana komponen cabang atas disetel ke batas atas toleransi dan cabang bawah ke batas bawah secara berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat lulus desain: $\text{CMRR}_{\text{total}}(f_{\text{jala}}) \ge \text{CMRR}_{\text{target}}$ pada skenario ketidakseimbangan terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Simulasi <code>AD8421</code> dengan <code>Rf</code> $+0{,}1\%/-0{,}1\%$ dan <code>Ccm</code> $+2\%/-2\%$ memperlihatkan CMRR pada $60\text{ Hz}$ tetap di atas $100\text{ dB}$ dan pada $20\text{ kHz}$ di atas $78\text{ dB}$. Latihan: Jalankan uji pembanding bila <code>C_D</code> dihapus dari skematik SPICE.</p>
  <h4>Batas Cakupan</h4><p>Tambahkan kapasitansi parasitik pad PCB ($\approx 0{,}5\text{ pF}$) untuk hasil simulasi yang lebih jujur.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke verifikasi *error budget* Bab 13. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menguji simulasi filter RFI dengan nilai resistor dan kapasitor ideal identik sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Operasi Single-Supply, Level Shifting, dan Antarmuka ADC</h2></summary>
<p><strong>Catatan:</strong> Menangani sensor diferensial di lingkungan catudaya tunggal $+3{,}3\text{ V}$ atau $+5\text{ V}$ modern.</p>
  <details>
  <summary><h3>A. Menetapkan Tegangan Virtual Ground untuk Pin REF</h3></summary>
  <p><strong>Catatan:</strong> Menggeser titik tengah sinyal keluaran agar ayunan negatif tidak terpotong di $0\text{ V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian penyangga tegangan referensi <code>VREF/2</code> berimpedansi keluaran sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pembagi resistor presisi + op-amp *buffer* *rail-to-rail*; pemanfaatan IC referensi presisi terintegrasi; bahaya *offset* pembagi tanpa *buffer*.</p>
  <h4>Definisi &amp; notasi</h4><p>Buffered virtual ground: sumber tegangan DC tengah (mis. $2{,}5\text{ V}$ atau $1{,}65\text{ V}$) dengan impedansi keluaran $<1\ \Omega$ di pita kerja untuk menggerakkan pin <code>REF</code> In-Amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\text{out}} = G \cdot (V_+ - V_-) + V_{\text{REF}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC *single-supply* $0\text{--}5\text{ V}$ dihubungkan ke <code>INA128</code> (disuplai $+5\text{ V}/0\text{ V}$) dengan sinyal sensor bipolar $\pm 2\text{ V}$ setelah penguatan. Pin <code>REF</code> digerakkan oleh buffer <code>2.5 V</code>, sehingga keluaran berayun rapi di rentang $0{,}5\text{ V}$ hingga $4{,}5\text{ V}$. Latihan: Pilih nilai kapasitor isolasi jika op-amp buffer <code>REF</code> mengemudikan beban kapasitif $10\ \mu\text{F}$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan op-amp buffer <code>REF</code> mampu menyerap (*sink*) maupun menyuplai (*source*) arus dari pin <code>REF</code>.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke peran pin <code>REF</code> di Bab 2. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin <code>REF</code> ke pembagi resistor $10\text{ k}\Omega/10\text{ k}\Omega$ tanpa op-amp penyangga.</p>
  </details>
  <details>
  <summary><h3>B. Mengamankan Batas Input-Common-Mode dan Diamond Plot Single-Supply</h3></summary>
  <p><strong>Catatan:</strong> Sinyal mendekati <code>0 V</code> sering membuat In-Amp klasik keluar dari rentang kerja liniernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi ketersediaan *headroom* atas dan bawah pada rel suplai $+3{,}3\text{ V}$ atau $+5\text{ V}$.</p>
  <h4>Poin bahasan</h4><p>Batas *headroom* <code>INA128</code> ($\pm 2{,}25\text{ V}$ min, input tidak *rail-to-rail*) vs <code>INA333</code> (*rail-to-rail* keluaran); pengangkatan $V_{cm}$ input ke $V_{DD}/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Input common-mode headroom: jarak tegangan wajib antara tegangan masukan aktual dan rel suplai positif/negatif agar transistor tahap input tetap berada di daerah aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{EE} + V_{\text{hr,low}} \le V_{cm} \pm \frac{G V_{diff}}{2} \le V_{CC} - V_{\text{hr,high}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada suplai tunggal $+5\text{ V}$/$0\text{ V}$, <code>INA128</code> membutuhkan *headroom* sekitar $1{,}7\text{ V}$–$2\text{ V}$ dari tiap rel sehingga rentang ayunan sangat sempit ($\sim 1{,}5\text{ V}$–$3{,}2\text{ V}$). Untuk sensor berayun lebar pada $+5\text{ V}$, pilih In-Amp *rail-to-rail* atau tambahkan konverter rel negatif kecil ($-5\text{ V}$). Latihan: Gambarkan *diamond plot* <code>AD620</code> pada suplai tunggal $+5\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Pada beberapa aplikasi industri, menambahkan *charge pump* mini $-2{,}5\text{ V}$ sering lebih sederhana dan linier.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 2 Subbab C. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>INA128</code> atau <code>AD620</code> pada suplai tunggal $+3{,}3\text{ V}$ untuk mengukur sinyal *ground-referenced* $0\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka Langsung In-Amp ke Input ADC SAR vs Sigma-Delta</h3></summary>
  <p><strong>Catatan:</strong> In-Amp presisi umumnya memiliki *bandwidth* lebih sempit dan tidak selalu dirancang memakan pulsa *kickback* ADC SAR secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tahap *RC charge bucket* atau *buffer* perantara di antara keluaran In-Amp dan masukan ADC.</p>
  <h4>Poin bahasan</h4><p>Perbedaan beban *switched-capacitor* SAR berkecepatan tinggi vs input berpenyangga *sigma-delta*; rumus filter RC anti-aliasing dan isolasi *kickback*.</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-aliasing & kickback filter: jaringan resistor-kapasitor di antara penguat dan ADC yang membatasi pita derau sekaligus menyerap pulsa arus sampling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ADC $N$-bit, waktu *settling* $\tau = R C$ harus memenuhi $t_{acq} \ge \ln(2^{N+1}) \cdot \tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Keluaran <code>AD8421</code> (<code>0.6 µs</code> settling) disambungkan ke ADC SAR 16-bit melalui $R=22\ \Omega$ dan $C=1\text{ nF}$ C0G ($\tau=22\text{ ns}$, $11{,}8\tau \approx 260\text{ ns}$). Kombinasi ini memuluskan tegangan selama jendela akuisisi $500\text{ ns}$. Latihan: Tentukan nilai $C$ maksimum agar <code>INA128</code> tetap stabil tanpa *driver* tambahan.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kapasitas beban tidak melampaui batas stabilitas beban kapasitif In-Amp di datasheet.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pembahasan *driver* ADC Bab 16 Buku 13. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran In-Amp lambat langsung ke input ADC SAR berkecepatan $1\text{ MSPS}$ tanpa kapasitor *charge bucket*.</p>
  </details>
  <details>
  <summary><h3>D. Pengemudian Input ADC Diferensial Penuh (Fully-Differential Conversion)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluaran *single-ended* In-Amp menjadi pasangan diferensial seimbang untuk memaksimalkan rentang dinamis ADC 18–24 bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan *Fully-Differential Amplifier* (FDA) atau pasangan op-amp terbalik untuk menggerakkan ADC diferensial.</p>
  <h4>Poin bahasan</h4><p>Peningkatan rentang dinamis $+6\text{ dB}$ pada sinyal diferensial penuh; penolakan derau *common-mode* genap (*second harmonic cancellation*); penyetelan pin <code>VOCM</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>VOCM (Output Common-Mode Voltage): tegangan DC tengah yang dijaga bersama oleh kedua keluaran penguat diferensial penuh agar tepat di tengah rentang masukan ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{out+} = V_{OCM} + \frac{V_{diff,out}}{2}$ dan $V_{out-} = V_{OCM} - \frac{V_{diff,out}}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC diferensial 24-bit memiliki rentang referensi $4{,}096\text{ V}$ dengan <code>VOCM</code> $2{,}048\text{ V}$. Keluaran <code>AD8421</code> dikonversi menjadi pasangan diferensial $\pm 4{,}096\text{ V}_{diff}$ ($8{,}192\text{ V}_{pp}$ efektif) yang meningkatkan margin SNR $6\text{ dB}$ dibanding *single-ended*. Latihan: Hitung jumlah bit efektif tambahan yang diperoleh dari peningkatan SNR $6\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi rendah untuk sensor lambat, konfigurasi *pseudo-differential* kadang sudah memadai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain *front-end* presisi Bab 19. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan setengah rentang penuh ADC diferensial dengan mengikat pin <code>AIN-</code> langsung ke ground.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Input Over-Range terhadap Pin ADC</h3></summary>
  <p><strong>Catatan:</strong> In-Amp ber-suplai $\pm 15\text{ V}$ dapat dengan mudah merusak pin ADC $3{,}3\text{ V}$ saat terjadi kondisi sensor putus atau hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi tegangan keluaran In-Amp agar tidak melampaui rating maksimum absolut ($V_{DD} + 0{,}3\text{ V}$) ADC.</p>
  <h4>Poin bahasan</h4><p>Pemakaian resistor pembatas seri ditambah dioda klem Schottky ke rel <code>VDD_ADC</code>/<code>GND</code>; pemanfaatan *single-supply* ADC dengan *clamp* terintegrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ADC input over-range protection: jaringan pembatas yang menjaga arus masuk ke pin input ADC di bawah batas rating (biasanya $1\text{--}10\text{ mA}$) saat penguat jenuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\text{lim}} \ge \frac{V_{\text{out,max}} - (V_{DD,\text{ADC}} + 0{,}3)}{I_{\text{max,ADC}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Keluaran <code>INA128</code> ($\pm 15\text{ V}$) dapat menyentuh $+13{,}5\text{ V}$ ketika sensor putus. Menambahkan resistor seri $1\text{ k}\Omega$ ditambah klem Schottky ke rel ADC $+3{,}3\text{ V}$ membatasi arus klem di sekitar $9{,}9\text{ mA}$ (atau pilih $3{,}3\text{ k}\Omega$ agar $<3{,}1\text{ mA}$). Latihan: Cek dampak resistor $3{,}3\text{ k}\Omega$ pada *settling time* kapasitor *sampling* ADC.</p>
  <h4>Batas Cakupan</h4><p>Periksa arus bocor dioda Schottky agar tidak mengganggu akurasi pembacaan sebelum titik klem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip proteksi input sensor Bab 7. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran In-Amp $\pm 15\text{ V}$ langsung ke pin ADC $3{,}3\text{ V}$ tanpa resistor pembatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Layout PCB Presisi untuk Penguat Instrumentasi</h2></summary>
<p><strong>Catatan:</strong> Menjaga CMRR, derau rendah, dan akurasi DC di atas papan cetak fisik.</p>
  <details>
  <summary><h3>A. Routing Pasangan Diferensial Simetris untuk Input Sensor</h3></summary>
  <p><strong>Catatan:</strong> Selisih panjang dan kapasitansi antara jalur <code>+IN</code> dan <code>-IN</code> langsung menurunkan CMRR AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lintasan tembaga <code>+IN</code> dan <code>-IN</code> yang paralel, berdekatan, dan sama panjang dari konektor hingga pin IC.</p>
  <h4>Poin bahasan</h4><p>Pasangan terkopel rapat agar derau eksternal diterima sebagai sinyal *common-mode* murni; kesamaan jumlah *via*; pemisahan dari jalur switching digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Matched differential routing: tata letak fisik identik pada kedua konduktor input untuk menjamin keseimbangan kapasitansi parasitik, induktansi, dan kopling medan elektromagnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih kapasitansi parasitik $\Delta C$ di bawah $0{,}1\text{ pF}$ sangat penting agar CMRR $20\text{ kHz}$ tidak merosot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memisahkan jalur <code>+IN</code> dan <code>-IN</code> mengelilingi konektor menciptakan area loop besar yang menangkap medan magnet $50\text{ Hz}$ berbeda antara kedua kabel. Merutekan kedua jalur berdampingan dengan jarak $0{,}25\text{ mm}$ meniadakan induksi diferensial secara drastis. Latihan: Tunjukkan cara meletakkan resistor filter $R_f$ secara cermin di PCB.</p>
  <h4>Batas Cakupan</h4><p>Bila terdapat tegangan *high-voltage* atau isolasi, patuhi jarak *clearance* dan *creepage* standar.</p>
  <h4>Keterkaitan</h4><p>Meneruskan disiplin layout Bab 18 Buku 13. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur <code>+IN</code> lurus dan memutar jalur <code>-IN</code> melewati sisi lain papan untuk menghindari *via*.</p>
  </details>
  <details>
  <summary><h3>B. Tata Letak Resistor $R_G$, Pin <code>REF</code>, dan Decoupling Catudaya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan komponen penentu penguatan dan *bypass* menempel erat pada kaki IC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari osilasi, peaking AC, dan kebocoran *common-mode* akibat parasitik jalur lokal.</p>
  <h4>Poin bahasan</h4><p>Jarak $R_G$ $<3\text{ mm}$ tanpa *ground plane* berlebih di bawah pad; *decoupling* $100\text{ nF}$ SMD sedekat mungkin ke <code>VS+</code>/<code>VS-</code> dengan *bulk* $10\ \mu\text{F}$; jalur pendek pin <code>REF</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Local star bypassing: penyediaan kapasitor keramik bernilai kecil tepat di masing-masing pin suplai IC menuju *ground plane* melalui *via* ganda pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Induktansi jalur *bypass* dijaga $<2\text{ nH}$ agar impedansi suplai tetap rendah hingga di atas $10\text{ MHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada <code>AD8421</code> (<code>10 MHz</code> BW), meletakkan kapasitor $100\text{ nF}$ sejauh $15\text{ mm}$ memunculkan *ringing* di keluaran saat langkah cepat. Memindahkan kedua kapasitor hingga $1{,}5\text{ mm}$ dari pin daya membersihkan gelombang *step response*. Latihan: Tandai tiga jalur terpendek wajib pada desain PCB <code>INA128</code>.</p>
  <h4>Batas Cakupan</h4><p>Gunakan *solid ground plane* utuh di lapisan referensi bawah untuk arus balik frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip *decoupling* Bab 18 Buku 13. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kapasitor *bypass* jauh di tepi konektor daya dan membiarkan pin suplai In-Amp telanjang.</p>
  </details>
  <details>
  <summary><h3>C. Shield Driving dan Guard Ring untuk Kabel Sensor Panjang</h3></summary>
  <p><strong>Catatan:</strong> Kapasitansi kabel koaksial yang besar memangkas CMRR AC bila *shield* diikat langsung ke ground.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian *active shield driver* dari tegangan *common-mode* rata-rata untuk menetralkan kapasitansi kabel.</p>
  <h4>Poin bahasan</h4><p>Pemisahan *shield* kabel ke tegangan *common-mode* $(V_+ + V_-)/2$ melalui op-amp penyangga; pengurangan efek pembebanan kapasitif pada sensor berimpedansi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Active shield driving (bootstrapped shield): pengemudian selubung pelindung kabel pada potensial *common-mode* input sehingga tegangan AC melintasi dielektrik kabel mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitansi *common-mode* efektif kabel turun mendekati $C_{\text{eff}} \approx C_{\text{kabel}} (1 - A_{\text{shield}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kabel biopotensial $3\text{ m}$ ($300\text{ pF}$ ke *shield*) yang di-*ground* langsung membuat ketidakseimbangan impedansi elektroda $10\text{ k}\Omega$ mengonversi gangguan $50\text{ Hz}$ menjadi sinyal diferensial besar. Menggerakkan *shield* dari titik tengah resistor $R_G$ melalui *buffer* menaikkan CMRR sistem hingga $>20\text{ dB}$. Latihan: Jelaskan mengapa resistor seri kecil wajib dipasang pada keluaran *shield driver*.</p>
  <h4>Batas Cakupan</h4><p>Pastikan *shield driver* stabil terhadap kapasitansi besar kabel (tambahkan $R_{iso}$!).</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis isolasi beban kapasitif dari Buku 13. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengikat *shield* kabel sensor langsung ke *analog ground* di kedua ujung kabel (menciptakan *ground loop*!).</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Arus Balik Ground dan Pemisahan Domain Analog/Digital</h3></summary>
  <p><strong>Catatan:</strong> Bidang ground tunggal terpadu dengan partisi tata letak fisik jauh lebih aman daripada membelah *plane* sembarangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah arus pulsa digital MCU atau *switching regulator* melintasi bawah IC In-Amp presisi.</p>
  <h4>Poin bahasan</h4><p>Konsep *floor planning* (zona sensor $\to$ zona analog $\to$ ADC $\to$ zona digital); larangan merutekan jalur *clock* SPI melintasi bawah jalur input sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground partitioning: pemisahan penempatan fisik komponen analog berpresisi tinggi dan digital berarus tinggi di atas satu bidang ground utuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus balik AC frekuensi tinggi memilih jalur di tepat bawah jejak sinyalnya untuk meminimalkan luas loop ($L_{\text{loop}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menggeser *buck converter* sejauh $3\text{ cm}$ ke sudut kanan papan dan menaruh In-Amp + konektor sensor di sudut kiri menjaga arus balik *switching* terlokalisasi di sisi kanan tanpa mencemari referensi <code>REF</code> maupun <code>RG</code>. Latihan: Tinjau apakah pemotongan *split plane* di bawah ADC benar-benar diperlukan atau justru menambah emisi EMI.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian mutlak adalah batas isolasi galvanik (Bab 15), di mana *ground plane* <strong>wajib</strong> terpisah total tanpa jembatan tembaga.</p>
  <h4>Keterkaitan</h4><p>Menjembatani tata letak In-Amp ke aturan *creepage/clearance* isolasi Bab 15. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jalur PWM motor atau bus SPI melintas tepat di bawah pin input <code>INA128</code>.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Termal dan Pembersihan Fluks pada Produksi PCB</h3></summary>
  <p><strong>Catatan:</strong> Sisa fluks solder yang bersifat higroskopis menurunkan resistansi permukaan papan dari $10^{12}\ \Omega$ ke $10^7\ \Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin reliabilitas DC jangka panjang pada lingkungan lembap atau bersuhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Tata letak simetris komponen pemanas di dekat input; spesifikasi *no-clean* vs pencucian ultrasonik; aplikasi *conformal coating* untuk industri lembap.</p>
  <h4>Definisi &amp; notasi</h4><p>Surface insulation resistance (SIR): resistansi listrik melintasi permukaan dielektrik PCB di antara dua jalur tembaga berdampingan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus bocor permukaan: $I_{\text{surf}} = \frac{\Delta V}{R_{\text{SIR}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada kelembapan $85\%$ dengan sisa fluks aktif, $R_{\text{SIR}}$ bisa turun ke $10\text{ M}\Omega$. Selisih tegangan $5\text{ V}$ di dekat jalur input berimpedansi $100\text{ k}\Omega$ menginjeksikan arus bocor $0{,}5\ \mu\text{A}$ dan menggeser offset sebesar $50\text{ mV}$. Pencucian menyeluruh memulihkan presisi penuh. Latihan: Tulis satu klausul prosedur QA pembersihan PCB untuk papan sensor presisi.</p>
  <h4>Batas Cakupan</h4><p>Lapisan *conformal coating* tertentu harus dijaga tipis agar tidak merubah kapasitansi parasitik terlalu jauh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis *Seebeck EMF* Bab 5. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menguji papan *hand-soldered* yang penuh sisa fluks dan menyimpulkan IC In-Amp rusak akibat *drift*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fondasi Penguat Isolasi Galvanik dan Barrier Kapasitif/Induktif</h2></summary>
<p><strong>Catatan:</strong> Memahami alasan dan mekanisme pemutusan lintasan arus searah antara sisi sensor dan sisi pemroses.</p>
  <details>
  <summary><h3>A. Mengapa Isolasi Galvanik Wajib pada Tegangan Common-Mode Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Saat selisih potensial ground mencapai ratusan atau ribuan volt, In-Amp biasa langsung hancur atau membahayakan jiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga tujuan utama isolasi: keselamatan manusia, pemutusan *ground loop*, dan perlindungan sirkuit digital terhadap lonjakan industri.</p>
  <h4>Poin bahasan</h4><p>Batas keselamatan sengatan listrik; tegangan diferensial ground pabrik antar panel ($10\text{--}100\text{ V}$); pengukuran *floating* di atas rel $230\text{ V}_{ac}$ atau DC bus $600\text{ V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop: lintasan arus tertutup antara dua titik ground berbeda potensial yang menginjeksikan dengung $50\text{ Hz}/60\text{ Hz}$ langsung ke jalur sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus gangguan *ground loop*: $I_{\text{loop}} = \frac{\Delta V_{\text{ground}}}{R_{\text{kabel}} + R_{\text{ground}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua gedung berjarak $50\text{ m}$ memiliki beda potensial tanah $2\text{ V}_{rms}$ di $50\text{ Hz}$. Jika dihubungkan kabel *shield* $1\ \Omega$, muncul arus *loop* $2\text{ A}_{rms}$ yang merusak seluruh sinyal mV. Memasang penghalang isolasi galvanik memutus lintasan arus DC dan frekuensi rendah secara mutlak. Latihan: Sebutkan dua perbedaan fungsi *basic insulation* dan *reinforced insulation*.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perlindungan sekering arus lebih di sisi beban utama.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 1 Subbab E. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan ground sisi sensor tegangan tinggi langsung ke ground USB laptop saat melakukan pengujian.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Teknologi Barrier: Kapasitif, Induktif, dan Optocoupler</h3></summary>
  <p><strong>Catatan:</strong> Setiap media isolasi memiliki pertukaran antara linearitas analog, umur pakai, kecepatan, dan kekebalan CMTI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penghalang kapasitif (<code>ISO124</code>), induktif/transformator, dan optocoupler linier untuk sinyal analog.</p>
  <h4>Poin bahasan</h4><p>Kapasitif diferensial (<code>ISO124</code> memakai <code>2-pF</code> *capacitive barrier* dengan $10^{14}\ \Omega \parallel 2\text{ pF}$); transformator magnetik (efisiensi daya namun sensitif medan luar); optocoupler (degradasi LED seiring suhu & waktu).</p>
  <h4>Definisi &amp; notasi</h4><p>CMTI (Common-Mode Transient Immunity): laju perubahan tegangan maksimum per satuan waktu ($\text{kV}/\mu\text{s}$) yang dapat ditahan penghalang isolasi tanpa merusak sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus perpindahan kapasitif melintasi *barrier*: $I_{\text{disp}} = C_{\text{barrier}} \cdot \frac{dV_{cm}}{dt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penghalang kapasitif <code>ISO124</code> sebesar <code>2 pF</code> memiliki arus bocor tipikal hanya <code>0.18 µA</code> pada <code>240 Vrms</code> ($60\text{ Hz}$). Namun pada transien inverter motor $10\text{ kV}/\mu\text{s}$, arus sesaat $I = 2\text{ pF} \cdot 10^{10}\text{ V/s} = 20\text{ mA}$, sehingga tata letak simetris diferensial sangat penting. Latihan: Bandingkan keandalan jangka panjang optocoupler vs *capacitive barrier* di suhu $+85^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Kelebihan dan kekurangan spesifik bergantung pada keluarga IC generasi terbaru.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bedah datasheet <code>ISO124</code> pada Bab 12. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan optocoupler digital standar untuk mentransmisikan sinyal analog presisi tanpa modulasi.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Working Voltage, Test Voltage, dan Isolation-Mode Rejection (IMR)</h3></summary>
  <p><strong>Catatan:</strong> Nilai uji tegangan tinggi 1 detik (<code>2400 Vac</code>) tidak sama dengan tegangan kerja kontinu seumur hidup (<code>1500 Vrms</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca spesifikasi keselamatan isolasi dengan tepat agar tidak melanggar margin tegangan.</p>
  <h4>Poin bahasan</h4><p>Rating <code>ISO124</code>: <code>1500 Vrms</code> kontinu AC 60 Hz vs <code>2400 Vac</code> uji produksi 1 detik 100%; *Isolation-Mode Rejection* (IMR) <code>140 dB</code> @ 60 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>IMR (Isolation-Mode Rejection Ratio): kemampuan penguat isolasi menolak tegangan AC/DC yang muncul melintasi penghalang isolasi antara sisi input dan output.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat keluaran akibat tegangan isolasi: $V_{e,\text{ISO}} = \frac{V_{\text{iso}}}{10^{\text{IMR}/20}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan IMR <code>140 dB</code> ($10^7$) pada <code>60 Hz</code>, tegangan *common-mode* <code>1000 Vrms</code> melintasi <code>ISO124</code> hanya membocorkan sinyal galat sebesar $1000 / 10^7 = 100\ \mu\text{V}_{rms}$ ke keluaran. Latihan: Hitung galat kebocoran bila tegangan isolasi <code>240 Vrms</code> dan IMR turun ke <code>110 dB</code> di frekuensi harmonik lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Selalu verifikasi sertifikasi UL/CSA/IEC resmi sebelum merilis produk komersial tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep CMRR dari Bab 1. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengira IC ber-rating uji <code>2400 Vac</code> aman dioperasikan kontinu setiap hari pada tegangan <code>2200 Vrms</code>.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Modulasi Duty-Cycle (PWM) pada Penguat Isolasi Analog</h3></summary>
  <p><strong>Catatan:</strong> Sinyal analog diubah menjadi pulsa digital berfrekuensi tinggi sebelum menyeberangi penghalang kapasitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara *carrier oscillator* internal menghilangkan ketergantungan linearitas pada perubahan kapasitansi penghalang.</p>
  <h4>Poin bahasan</h4><p>Blok modulator *input-side* ($500\text{ kHz}$), barrier diferensial <code>2-pF</code>, demodulator dan *sample-hold* *output-side*; mengapa *carrier ripple* dapat muncul di keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty-cycle modulation: pengkodean amplitudo sinyal analog DC/AC ke dalam rasio lebar pulsa gelombang persegi berfrekuensi konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan keluaran terpulihkan: $V_{\text{out}} \propto (D - 0{,}5) \cdot V_{\text{ref}}$, di mana $D$ adalah *duty cycle* ($0 < D < 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada <code>ISO124</code>, perubahan sinyal melintasi barrier diferensial hanya bergantung pada transisi tepi waktu pulsa, sehingga non-linearitas dapat ditekan hingga <code>0.010%</code> max dan impedansi isolasi mencapai $10^{14}\ \Omega$. Latihan: Sebutkan jenis filter yang diperlukan di keluaran bila ada sisa riak *carrier* ratusan kHz.</p>
  <h4>Batas Cakupan</h4><p>Modulasi membatasi *bandwidth* sinyal berguna (mis. <code>50 kHz</code> pada <code>ISO124</code>).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 12 dan filter pasca-isolasi Bab 16. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan penguat isolasi analog ber-modulator memiliki *bandwidth* puluhan MHz seperti <code>AD8421</code>.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Modern: Isolated Delta-Sigma Modulator vs Analog Isolation Amp</h3></summary>
  <p><strong>Catatan:</strong> Sistem akuisisi digital modern sering langsung mendigitalkan sinyal di sisi panas menggunakan *isolated ADC*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara *analog-in/analog-out* (<code>ISO124</code>) vs *isolated delta-sigma modulator* (digital bitstream).</p>
  <h4>Poin bahasan</h4><p>Keuntungan *bitstream* digital (bebas drift demodulator analog, kekebalan EMI lebih tinggi); keuntungan <code>ISO124</code> (kompatibel langsung dengan sirkuit analog murni tanpa FPGA/sinc filter).</p>
  <h4>Definisi &amp; notasi</h4><p>Isolated modulator: ADC *sigma-delta* satu bit dengan penghalang isolasi terintegrasi yang mengeluarkan aliran data sinkron terisolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju keluaran digital *sinc filter* ditentukan oleh rasio *oversampling*: $f_{\text{out}} = f_{\text{clk}} / \text{OSR}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada antarmuka sensor arus inverter motor modern, *isolated modulator* langsung terhubung ke filter <code>DFSDM</code>/<code>SINC3</code> di dalam MCU, sedangkan pada sistem kendali analog lawas atau pembacaan cepat *oscilloscope probe*, <code>ISO124</code> lebih praktis karena menghasilkan tegangan analog murni $\pm 10\text{ V}$. Latihan: Identifikasi dua kelebihan *analog isolation amp* saat terhubung langsung ke panel meter analog.</p>
  <h4>Batas Cakupan</h4><p>Fokus utama Buku 14 tetap pada penguat isolasi analog; detail filter digital *sinc3* berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks perbandingan arsitektur sistem Bab 17. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memaksa penggunaan *isolated modulator* pada mikrokontroler sederhana yang tidak memiliki antarmuka *clock/sinc filter*.</p>
  </details>
  <details>
  <summary><h3>F. Menggabungkan In-Amp (Gain) di Sisi Depan dengan Isolation Amp</h3></summary>
  <p><strong>Catatan:</strong> Penguat isolasi seperti <code>ISO124</code> umumnya memiliki *gain* tetap $G=1$ dan drift lebih besar, sehingga sinyal kecil wajib dikuatkan terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan menempatkan In-Amp presisi (<code>INA128</code>/<code>AD620</code>) <strong>sebelum</strong> penghalang isolasi.</p>
  <h4>Poin bahasan</h4><p>Menekan dampak <code>200 µV/°C</code> *drift* <code>ISO124</code> sebesar faktor *gain* $G$; tata letak suplai terisolasi bersama di sisi *hot*.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-isolation amplification: strategi menempatkan penguatan diferensial presisi tinggi di sisi sensor sebelum sinyal menyeberangi penghalang isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Drift input efektif: $\text{Drift}_{\text{RTI,total}} = \text{Drift}_{\text{InAmp}} + \frac{\text{Drift}_{\text{ISO}}}{G}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika <code>ISO124</code> (<code>200 µV/°C</code> drift) menerima sinyal *load cell* <code>10 mV</code> langsung ($G=1$), *drift* suhu $20^\circ\text{C}$ menciptakan galat <code>4 mV</code> ($40\%$ FS!). Dengan menaruh <code>INA128</code> (<code>0.5 µV/°C</code>, $G=200$) di depan <code>ISO124</code>, galat *drift* isolasi terujuk input menyusut menjadi hanya <code>1 µV/°C</code> ($0{,}2\%$ FS). Latihan: Hitung kembali jika *gain* depan <code>INA128</code> dinaikkan ke $G=500$.</p>
  <h4>Batas Cakupan</h4><p>Tahap In-Amp sisi panas tetap memerlukan catudaya terisolasi tersendiri (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Pola desain inti studi kasus terpadu Bab 19. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sinyal termokopel mikrovolt langsung ke masukan <code>ISO124</code> tanpa tahap penguatan awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bedah Datasheet TI ISO124 dan Desain Rangkaian Dasar</h2></summary>
<p><strong>Catatan:</strong> Mempelajari setiap parameter dan batasan operasional penguat isolasi kapasitif klasik.</p>
  <details>
  <summary><h3>A. Spesifikasi Kunci TI ISO124 (Rev. E)</h3></summary>
  <p><strong>Catatan:</strong> Rujukan industri untuk isolasi analog *fixed gain* <code>1 V/V</code> dengan penghalang kapasitif <code>2-pF</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas operasional listrik dan isolasi <code>ISO124</code> sebelum mendesain skematik.</p>
  <h4>Poin bahasan</h4><p>Rating isolasi: <code>1500 Vrms</code> kontinu AC 60 Hz, <code>2400 Vac</code> uji 1s; IMR <code>140 dB</code> @ 60 Hz; non-linearitas <code>0.010%</code> max; BW <code>50 kHz</code>; drift <code>200 µV/°C</code>; barrier $10^{14}\ \Omega \parallel 2\text{ pF}$; kebocoran <code>0.18 µA</code> typ @ <code>240 Vrms</code>; *fixed gain* $G=1$; suplai $\pm 4{,}5$ hingga $\pm 18\text{ V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Precision unity-gain barrier: arsitektur terkalibrasi laser yang memberikan penguatan tetap $1{,}000\text{ V/V}$ tanpa komponen resistor eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan keluaran ideal: $V_{\text{out}} = 1{,}000 \cdot V_{\text{in}} \pm V_{os}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ayunan sinyal $\pm 10\text{ V}$ dengan suplai $\pm 15\text{ V}$, non-linearitas <code>0.010%</code> max setara dengan simpangan maksimum hanya $\pm 1\text{ mV}$ di seluruh rentang skala penuh. Latihan: Hitung kesalahan akibat drift <code>200 µV/°C</code> pada kenaikan suhu $+30^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendukung *gain* internal lain selain $G=1$; penguatan harus diberikan oleh tahap eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pola *pre-isolation amp* Bab 11 Subbab F. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasang resistor umpan balik di luar pin <code>ISO124</code> untuk menaikkan *gain*.</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan Dua Catudaya Terpisah dan Arus Statis ISO124</h3></summary>
  <p><strong>Catatan:</strong> Sisi input dan sisi output harus disuplai oleh sumber daya yang benar-benar terisolasi satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang catudaya ganda $\pm V_{S1}$ (sisi panas) dan $\pm V_{S2}$ (sisi dingin) tanpa merusak penghalang isolasi.</p>
  <h4>Poin bahasan</h4><p>Masing-masing sisi memiliki pin <code>COM1</code> dan <code>COM2</code> terpisah; larangan menghubungkan <code>COM1</code> ke <code>COM2</code>; dampak riak catudaya switching pada *noise floor* keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolated dual supply: sepasang catudaya bipolar independen yang tidak berbagi lintasan ground maupun kopling transformator berkapasitansi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang suplai kerja: $\pm 4{,}5\text{ V} \le \pm V_{S1}, \pm V_{S2} \le \pm 18\text{ V}$ (umumnya $\pm 15\text{ V}$ untuk ayunan penuh $\pm 10\text{ V}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bila sinyal masukan berada di $\pm 10\text{ V}$, wajib memakai minimal $\pm 12\text{ V}$ hingga $\pm 15\text{ V}$ di sisi input maupun output. Penggunaan suplai $\pm 5\text{ V}$ membatasi ayunan linier sekitar $\pm 2{,}5\text{ V}$ saja. Latihan: Tinjau mengapa menghubungkan <code>COM1</code> ke <code>COM2</code> lewat probe osiloskop ber-ground menggagalkan isolasi.</p>
  <h4>Batas Cakupan</h4><p>Periksa rating isolasi konverter DC/DC terisolasi yang dipakai untuk menyuplai <code>VS1</code> (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke desain catudaya terisolasi Bab 14. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu catudaya $\pm 15\text{ V}$ yang sama untuk kedua sisi <code>ISO124</code>.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor Decoupling dan Penekanan Riak Carrier 500 kHz</h3></summary>
  <p><strong>Catatan:</strong> Modulator internal menghasilkan riak berfrekuensi sekitar $500\text{ kHz}$ yang perlu disaring ringan di keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang *bypass capacitor* dekat pin suplai dan filter *low-pass* pasca-isolasi agar sinyal keluaran bersih.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi datasheet: kapasitor $1\ \mu\text{F}$ tantalum/elektrolitik paralel keramik $0{,}1\ \mu\text{F}$ di masing-masing rel suplai sisi 1 dan sisi 2; filter RC/Sallen-Key $50\text{ kHz}$ di output.</p>
  <h4>Definisi &amp; notasi</h4><p>Carrier feedthrough ripple: sisa komponen gelombang pembawa modulasi internal yang masih tampak sebagai pulsa kecil (beberapa mVpp) di pin keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Filter *low-pass* orde satu di $f_c = 10\text{ kHz}$ meredam riak *carrier* $500\text{ kHz}$ sebesar $20\log_{10}(50) \approx 34\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memasang filter RC sederhana $R=1\text{ k}\Omega$, $C=15\text{ nF}$ ($f_c \approx 10{,}6\text{ kHz}$) di keluaran <code>ISO124</code> memangkas riak *carrier* $500\text{ kHz}$ dari sekitar $20\text{ mV}_{pp}$ turun di bawah $0{,}5\text{ mV}_{pp}$ tanpa mengganggu sinyal sensor $0\text{--}1\text{ kHz}$. Latihan: Hitung nilai $C$ jika sinyal berguna mencapai $5\text{ kHz}$ dan Anda memilih filter *cutoff* $20\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Jangan melebihi kapasitas beban kapasitif keluaran langsung tanpa resistor seri filter.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik filter pasca-isolasi Bab 16. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kapasitor *bypass* jauh dari kaki <code>ISO124</code> sehingga lonjakan arus modulator mengopel ke sinyal output.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi Offset dan Penanganan Drift Tinggi pada ISO124</h3></summary>
  <p><strong>Catatan:</strong> Nilai drift <code>200 µV/°C</code> adalah kelemahan terbesar <code>ISO124</code> yang wajib dikelola secara sadar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun strategi mitigasi offset awal dan *drift* suhu untuk aplikasi DC presisi.</p>
  <h4>Poin bahasan</h4><p>Pemberian *pre-gain* lewat <code>INA128</code>/<code>AD620</code> di sisi depan; koreksi offset *trim* perangkat lunak di ADC; kalibrasi periodik nol-titik (*auto-zero* eksternal).</p>
  <h4>Definisi &amp; notasi</h4><p>System-level zero calibration: pengukuran kondisi input nol secara berkala melalui saklar analog atau *tare* perangkat lunak untuk membatalkan offset dan *drift* lambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisa offset terujuk input setelah *pre-gain* $G$: $V_{os,\text{eff}} = V_{os,\text{InAmp}} + \frac{V_{os,\text{ISO}}}{G}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan *pre-gain* $G=100$ di depan <code>ISO124</code>, offset awal <code>ISO124</code> sebesar <code>20 mV</code> tampak hanya <code>200 µV</code> terujuk input, dan *drift* <code>200 µV/°C</code> turun menjadi <code>2 µV/°C</code>. Ditambah fitur *tare* tombol nol di jembatan *load cell*, akurasi produksi tetap sangat baik. Latihan: Tentukan *gain* minimum agar *drift* efektif <code>ISO124</code> $\le 0{,}5\ \mu\text{V}/^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Jika suhu kerja sangat liar tanpa ruang kalibrasi, pertimbangkan *isolated delta-sigma modulator* digital.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perhitungan *error budget* Bab 13. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>ISO124</code> pada *gain* total $1$ untuk membaca sensor milivolt di lingkungan $-20^\circ\text{C}$ hingga $+70^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Paket Dual-in-Line vs SMD dan Batas Termal</h3></summary>
  <p><strong>Catatan:</strong> Dimensi fisik paket menentukan jarak *creepage* alami antar pin sisi input dan output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih opsi kemasan <code>ISO124</code> (<code>DIP-16</code> lebar vs <code>SOIC-28</code> lebar) agar lolos aturan jarak isolasi PCB.</p>
  <h4>Poin bahasan</h4><p>Pengukuran *pin-to-pin spacing* melintasi penghalang; manajemen panas daya statis kedua sisi; pemenuhan standar IEC jarak rambat udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Package creepage distance: jarak fisik terpendek di sepanjang permukaan bodi plastik IC antara kaki logam sisi tegangan tinggi dan sisi tegangan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan suhu *junction*: $\Delta T_J = P_{\text{total}} \cdot \theta_{JA}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kedua sisi <code>ISO124</code> yang disuplai $\pm 15\text{ V}$ mendisipasikan daya statis total sekitar ratusan mW. Paket dengan *wide-body* memberikan jarak *creepage* melampaui standar isolasi dasar untuk <code>240 Vrms</code>–<code>600 Vrms</code>. Latihan: Periksa kebutuhan *slot* potong PCB di antara barisan pin kiri dan kanan IC.</p>
  <h4>Batas Cakupan</h4><p>Ikuti selalu dimensi *recommended land pattern* dan panduan *creepage* dari datasheet terbaru.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke standar layout keselamatan Bab 15. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jalur sinyal atau tulisan *silkscreen* tembaga di lorong kosong di bawah perut paket <code>ISO124</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Anggaran Galat Total (Error Budget) Sistem In-Amp + Isolasi</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh galat DC, suhu, CMRR, dan derau secara matematis dan terukur.</p>
  <details>
  <summary><h3>A. Klasifikasi Sumber Galat: Deterministik vs Acak (Worst-Case vs RSS)</h3></summary>
  <p><strong>Catatan:</strong> Tidak semua galat memuncak pada saat yang bersamaan; pahami kapan memakai penjumlahan linier vs RSS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel *error budget* terstruktur yang memisahkan galat yang bisa dikalibrasi dari yang tidak bisa dikalibrasi.</p>
  <h4>Poin bahasan</h4><p>Galat *offset* dan *gain* statis (dapat dikalibrasi 2 titik); *drift* suhu, non-linearitas, dan derau acak (tidak mudah dikalibrasi); penjumlahan *worst-case* vs *Root-Sum-Square* (RSS).</p>
  <h4>Definisi &amp; notasi</h4><p>RSS (Root-Sum-Square): metode penjumlahan statistik $\sqrt{\sum e_i^2}$ untuk sumber galat independen yang tidak berkorelasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E_{\text{WC}} = \sum |e_i|$ dan $E_{\text{RSS}} = \sqrt{\sum e_i^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tiga galat independen masing-masing <code>100 µV</code>, <code>60 µV</code>, dan <code>80 µV</code> memberikan batas *worst-case* <code>240 µV</code> dan perkiraan realistis RSS $\sqrt{100^2+60^2+80^2} \approx 141{,}4\ \mu\text{V}$. Latihan: Kelompokkan parameter <code>VOS</code>, <code>INL</code>, <code>TCVOS</code>, dan <code>CMRR</code> ke dalam kategori terkalibrasi vs tak terkalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Gunakan *worst-case* untuk aplikasi keselamatan kritis (medis/penerbangan) dan RSS untuk instrumen umum.</p>
  <h4>Keterkaitan</h4><p>Menyatukan angka dari Bab 4, Bab 5, dan Bab 12. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan angka *peak-to-peak* dengan angka RMS secara langsung di dalam satu penjumlahan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Lengkap Error Budget Rantai INA128 (G=100) + ISO124</h3></summary>
  <p><strong>Catatan:</strong> Menghitung angka nyata seluruh sumber galat dirujuk ke input (RTI) dalam satuan mikrovolt dan persen skala penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat templat perhitungan *error budget* yang dapat dipakai ulang untuk setiap proyek sensor.</p>
  <h4>Poin bahasan</h4><p>Kontribusi <code>INA128</code>: <code>VOS</code> <code>50 µV</code> max, drift <code>0.5 µV/°C</code>, <code>IB</code> <code>5 nA</code>, <code>CMRR</code> <code>120 dB</code> min; kontribusi <code>ISO124</code> (dibagi $G=100$): non-linearitas <code>0.010%</code> max, drift <code>200 µV/°C</code> (<code>2 µV/°C</code> RTI), <code>IMR</code> <code>140 dB</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Full-scale relative error (%FS): rasio total galat RTI terhadap sinyal masukan maksimum sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total galat persen FS: $\%\text{FS} = \frac{E_{\text{RTI,total}}}{V_{\text{FS,in}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sensor $V_{\text{FS}}=50\text{ mV}$, $\Delta T=30^\circ\text{C}$, $V_{cm}=5\text{ V}$, dan $G=100$ (<code>INA128</code> + <code>ISO124</code>): <code>VOS</code> <code>INA128</code> = <code>50 µV</code>; drift <code>INA128</code> = <code>15 µV</code>; drift <code>ISO124</code> RTI = <code>60 µV</code>; non-linearitas <code>ISO124</code> (<code>0.010%</code> dari $5\text{ V}$ = <code>500 µV</code> RTO $\to$ <code>5 µV</code> RTI); <code>CMRR</code> <code>INA128</code> = <code>5 µV</code>. Total RSS $\approx 80\ \mu\text{V}$ atau <code>0.16% FS</code>. Latihan: Hitung ulang total persen FS bila $V_{\text{FS}}$ turun ke $10\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan galat resistor $R_G$ dan galat ADC hilir.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 11 Subbab F. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian galat <code>ISO124</code> oleh *gain* tahap depan $G$ saat merujuk ke input.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Pengaruh Toleransi dan Drift Resistor $R_G$</h3></summary>
  <p><strong>Catatan:</strong> Ketidakakuratan $R_G$ adalah sumber galat *gain* terbesar pada sistem yang tidak dikalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi toleransi dan *tempco* $R_G$ agar sesuai dengan target presisi sistem.</p>
  <h4>Poin bahasan</h4><p>Pengaruh toleransi awal ($0{,}1\%$ vs $1\%$) terhadap galat *gain* absolut; interaksi dengan toleransi internal resistor <code>INA128</code> (<code>50 kΩ</code>); kontribusi *tempco* $R_G$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain error sensitivity: faktor perambatan galat nilai resistor $R_G$ ke penguatan total: $\frac{\Delta G}{G} \approx -\frac{G-1}{G} \cdot \frac{\Delta R_G}{R_G}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $G \gg 1$, galat persen $R_G$ langsung berubah $1:1$ menjadi galat persen skala penuh penguat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $G=100$, resistor $R_G=499\ \Omega$ bertoleransi $1\%$ menyumbang galat *gain* awal sebesar hampir $1\%$ ($\pm 10\,000\text{ ppm}$). Menggantinya ke *thin-film* $0{,}1\%$ ($10\text{ ppm}/^\circ\text{C}$) memangkas galat awal menjadi $0{,}1\%$ dan *drift* per $30^\circ\text{C}$ hanya $0{,}03\%$. Latihan: Hitung pengaruh toleransi $R_G$ sebesar $0{,}5\%$ pada *gain* $G=2$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kalibrasi akhir mempertimbangkan toleransi resistor internal IC juga.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 5 Subbab D. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghitung *error budget* hingga skala mikrovolt tetapi lupa memasukkan toleransi $R_G$ $1\%$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Resolusi Efektif (ENOB) dari Noise-Free Bits</h3></summary>
  <p><strong>Catatan:</strong> Membeli ADC 24-bit tidak berarti sistem Anda benar-benar memiliki akurasi 24-bit bila lantai derau In-Amp terlalu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan *noise* *peak-to-peak* sistem analog ke jumlah bit bebas derau (*noise-free resolution*) aktual.</p>
  <h4>Poin bahasan</h4><p>Rumus *dynamic range* (DR) dalam dB; perbandingan RMS bits vs *peak-to-peak noise-free bits* (dikurangi $2{,}7$ bit untuk faktor $6{,}6$).</p>
  <h4>Definisi &amp; notasi</h4><p>Noise-free bits: jumlah bit pembacaan ADC yang angkanya benar-benar stabil tanpa berkedip akibat derau elektronik analog.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{NFR (bits)} = \log_2\left(\frac{V_{\text{FS,pp}}}{V_{n,\text{pp}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rantai sensor menghasilkan skala penuh <code>50 mV</code> dengan total derau $V_{n,\text{pp}} = 1{,}5\ \mu\text{V}_{pp}$ (termasuk <code>INA128</code> + filter $100\text{ Hz}$). Resolusi bebas derau maksimum yang mungkin dicapai hanyalah $\log_2(50000 / 1{,}5) \approx 15{,}0\text{ bit}$. Latihan: Tentukan berapa banyak *bit* hilang jika *cutoff* filter dinaikkan $16\times$ ke $1{,}6\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hanya mencakup derau acak, belum memasukkan distorsi non-linearitas (THD).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 5 Subbab B. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menentukan resolusi sistem hanya dari jumlah bit ADC pada judul datasheet.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Optimasi: Memilih Titik Kritis untuk Meningkatkan Presisi</h3></summary>
  <p><strong>Catatan:</strong> Analisis sensitivitas membantu memfokuskan anggaran biaya komponen hanya pada kontributor galat terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan 2 kontributor galat teratas (*Pareto*) sebelum mengganti IC ke varian lebih mahal.</p>
  <h4>Poin bahasan</h4><p>Visualisasi persentase sumbangan tiap blok; keputusan mengganti $R_G$ atau menambah *pre-gain* dibanding mengganti ADC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pareto error optimization: proses menurunkan total galat sistem dengan memperbaiki kontributor yang menyumbang $>50\%$ variansi terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontribusi variansi komponen ke-$i$: $p_i = \frac{e_i^2}{\sum e_k^2} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam contoh Subbab B (<code>INA128</code> + <code>ISO124</code>), *drift* <code>ISO124</code> (<code>60 µV</code>) menyumbang $60^2 / 80^2 \approx 56\%$ variansi total. Menaikkan *gain* <code>INA128</code> dari $100$ ke $200$ memangkas kontribusi tersebut menjadi $30\ \mu\text{V}$ RTI (total RSS menjadi $\sqrt{50^2 + 15^2 + 30^2 + 5^2 + 5^2} = \sqrt{3675} \approx 60{,}6\ \mu\text{V}$), sedangkan menaikkannya menjadi $400$ memangkasnya lebih jauh ke $15\ \mu\text{V}$ RTI (total RSS $\sqrt{3000} \approx 54{,}8\ \mu\text{V}$) tanpa biaya tambahan komponen! Latihan: Hitung persentase variansi kontribusi <code>ISO124</code> pada $G=200$ dan $G=400$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan sinyal keluaran tahap depan tidak jenuh saat *gain* diperbesar.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan praktis studi kasus Bab 19. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengganti In-Amp presisi mahal padahal kontributor galat utama adalah resistor $R_G$ murah atau *drift* <code>ISO124</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Desain Catudaya Terisolasi untuk Sisi Sensor (Isolated Power)</h2></summary>
<p><strong>Catatan:</strong> Penghalang isolasi sinyal tidak ada gunanya tanpa catudaya sisi sensor yang juga terisolasi dan rendah kapasitansi.</p>
  <details>
  <summary><h3>A. Pilihan Topologi: Modul DC/DC Terisolasi vs Flyback Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kesederhanaan PCB, biaya, kapasitansi kopling, dan regulasi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sumber daya terisolasi $\pm 15\text{ V}$ atau $\pm 5\text{ V}$ yang sesuai dengan konsumsi daya <code>INA128</code> + <code>ISO124</code>.</p>
  <h4>Poin bahasan</h4><p>Modul DC/DC *unregulated* ($1\text{ W}$–$2\text{ W}$) + LDO pasca-regulasi; *push-pull transformer driver* (SN6501/SN6505); *flyback* untuk rentang input lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Inter-winding capacitance $C_{io}$: kapasitansi parasitik di antara gulungan primer dan sekunder transformator daya yang dapat meloloskan arus derau *common-mode*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan kebutuhan arus minimum sisi panas: $I_{\text{iso}} = 1{,}3 \cdot (I_{Q,\text{InAmp}} + I_{Q,\text{ISO,in}} + I_{\text{sensor}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Beban sisi sensor terdiri dari eksitasi *load cell* $14\text{ mA}$ (<code>5 V / 350 Ω</code>), <code>INA128</code> (<code>0.7 mA</code>), dan sisi input <code>ISO124</code> (<code>5 mA</code>). Modul DC/DC $1\text{ W}$ ($\pm 15\text{ V}$ / $33\text{ mA}$ per rel) dengan LDO penstabil menyediakan margin daya yang sangat aman. Latihan: Mengapa modul DC/DC *unregulated* wajib diberi beban minimum atau LDO?</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi medis, wajib memakai konverter daya bersertifikasi IEC 60601-1 dengan $C_{io} < 5\text{ pF}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke kebutuhan dua suplai <code>ISO124</code> di Bab 12. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih konverter DC/DC terisolasi dengan kapasitansi kopling besar ($>50\text{ pF}$) yang meruntuhkan IMR sistem.</p>
  </details>
  <details>
  <summary><h3>B. Menekan Riak Switching dan Derau EMI dari Konverter DC/DC</h3></summary>
  <p><strong>Catatan:</strong> Konverter daya *isolated* sering memiliki riak $100\text{ mV}_{pp}$ yang dengan mudah menembus PSRR penguat pada puluhan kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penyaringan pasca-konverter (*LC/ferrite filter* + LDO) agar suplai analog sebersih baterai.</p>
  <h4>Poin bahasan</h4><p>Filter Pi (*C-FB-C*) di keluaran DC/DC; penambahan LDO *low-noise* ber-PSRR tinggi; sinkronisasi *clock* switching di luar pita sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-regulation LDO: penggunaan regulator linier tepat setelah modul DC/DC terisolasi untuk meredam riak *switching* sekaligus menstabilkan tegangan terhadap beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Redaman riak total: $\Delta V_{\text{sisa}} = \Delta V_{\text{DC/DC}} \cdot 10^{-\text{PSRR}_{\text{LDO}}(f_{sw})/20}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Modul DC/DC memiliki riak $80\text{ mV}_{pp}$ di frekuensi $100\text{ kHz}$. Menambahkan LDO dengan PSRR <code>40 dB</code> @ <code>100 kHz</code> (plus *ferrite bead* $1\text{ k}\Omega$) menekan riak menjadi $<0{,}8\text{ mV}_{pp}$ — jauh lebih tenang untuk <code>INA128</code> dan <code>ISO124</code>. Latihan: Hitung penurunan tegangan minimum yang diperlukan LDO agar tetap dalam regulasi.</p>
  <h4>Batas Cakupan</h4><p>Periksa stabilitas ESR kapasitor keluaran LDO sesuai kaidah Bab 14 Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 14 Buku 13. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran *switching* DC/DC *unregulated* langsung ke pin suplai <code>AD8421</code> tanpa filter.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Arus Bocor Common-Mode Lintas Transformator</h3></summary>
  <p><strong>Catatan:</strong> Arus bolak-balik $50\text{ Hz}/60\text{ Hz}$ yang menembus $C_{io}$ trafo dapat menciptakan tegangan offset di seluruh jalur sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan kopling *common-mode* dari sisi daya listrik utama ke sisi sensor terisolasi.</p>
  <h4>Poin bahasan</h4><p>Pemilihan trafo *split-bobbin* atau *toroid* berkapasitansi rendah ($<10\text{ pF}$); penggunaan *Faraday shield* di antara gulungan primer dan sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>Faraday shield trafo: lapisan foil tembaga terbuka di antara lilitan primer dan sekunder yang mengalihkan arus kopling kapasitif kembali ke ground sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_{\text{leak,AC}} = 2\pi f \cdot C_{io} \cdot V_{cm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada tegangan <code>240 Vrms</code> (<code>60 Hz</code>), modul DC/DC ber-$C_{io}=10\text{ pF}$ mengalirkan arus bocor $I = 2\pi \cdot 60 \cdot 10^{-11} \cdot 240 \approx 0{,}9\ \mu\text{A}$ — masih jauh di bawah batas medis <code>10 µA</code>. Namun jika $C_{io}=200\text{ pF}$, arus bocor melonjak ke <code>18 µA</code> (tidak lolos!). Latihan: Hitung batas maksimum $C_{io}$ agar arus bocor tetap $<5\ \mu\text{A}$ pada <code>240 Vrms</code> <code>50 Hz</code>.</p>
  <h4>Batas Cakupan</h4><p>Angka bocor aktual juga dipengaruhi kapasitansi parasitik PCB antara kedua bidang ground.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke analisis arus bocor barrier <code>ISO124</code> (<code>0.18 µA</code> typ). Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai <code>C_io</code> transformator saat merancang sistem sensor medis atau tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Start-Up Sequencing dan Inrush Current</h3></summary>
  <p><strong>Catatan:</strong> Sisi sensor dan sisi pemroses dapat hidup pada waktu yang berbeda selama beberapa milidetik saat daya dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kondisi keluaran *glitch* atau *latch-up* selama transisi *power-up* dan *power-down*.</p>
  <h4>Poin bahasan</h4><p>Penundaan waktu *settle* DC/DC terisolasi; proteksi input ADC sisi dingin; pemakaian *supervisor/watchdog* bila sisi panas kehilangan daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Power-up transient glitch: pulsa tegangan sementara tak valid yang muncul di keluaran penguat isolasi sebelum kedua rel catudaya mencapai regulasi nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan *firmware*: abaikan sampel ADC selama minimal $t_{\text{startup,DC/DC}} + t_{\text{settle,ISO}}$ setelah menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika modul DC/DC terisolasi membutuhkan $5\text{ ms}$ untuk naik stabil dan <code>ISO124</code> memerlukan beberapa milidetik untuk mengunci osilator *carrier*, maka pembacaan *control loop* otomatis wajib ditunda selama minimal $20\text{ ms}$. Latihan: Sarankan proteksi perangkat keras agar pin input ADC tidak rusak bila sisi output hidup duluan.</p>
  <h4>Batas Cakupan</h4><p>Kapasitor beban terlalu besar di keluaran DC/DC bisa memicu proteksi *short-circuit* saat *start-up*.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis *power sequencing* Bab 7. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan *safety trip* relay segera pada milidetik ke-0 saat catudaya baru dinyalakan.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Tanpa DC/DC Terpisah: Isolated Power Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Beberapa IC modern menggabungkan penghalang sinyal dan transfer daya dalam satu kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan ukuran kecil vs emisi EMI pada solusi *integrated isolated power*.</p>
  <h4>Poin bahasan</h4><p>Efisiensi daya lebih rendah ($30\text{--}50\%$) dan emisi radiasi MHz yang lebih menantang; kepatuhan aturan *layout stitched capacitor*.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrated isoPower: pengintegrasian mikro-transformator inti udara di dalam paket IC untuk memindahkan daya sekaligus data melewati penghalang isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasan daya keluaran tipikal berkisar antara $100\text{ mW}$ hingga $650\text{ mW}$ tergantung suhu ambien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kanal sensor kompak yang hanya menyedot arus $<15\text{ mA}$ di $+5\text{ V}$, IC *isoPower* menghemat hampir $50\%$ luas papan PCB. Namun untuk penguatan *load cell* ganda dengan suplai $\pm 15\text{ V}$ <code>ISO124</code>, modul DC/DC terpisah tetap lebih dingin dan rendah EMI. Latihan: Identifikasi dua tantangan EMC utama dari transformator inti udara frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Periksa kurva *thermal derating* di atas $+55^\circ\text{C}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan catudaya Subbab A. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai catudaya terintegrasi di dekat antena RF tanpa perisai atau filter *ferrite* tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Standar Keselamatan Isolasi, Creepage, Clearance, dan Layout PCB</h2></summary>
<p><strong>Catatan:</strong> Mewujudkan penghalang tegangan tinggi yang benar-benar lolos uji sertifikasi fisik.</p>
  <details>
  <summary><h3>A. Perbedaan Jarak Clearance (Udara) dan Creepage (Permukaan)</h3></summary>
  <p><strong>Catatan:</strong> Keduanya adalah dua syarat geometris terpisah yang wajib dipenuhi sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme loncatan bunga api udara (*arcing*) dari rambatan arus permukaan akibat debu/kelembapan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh *Pollution Degree* (PD1–PD3), *Material Group* (CTI FR-4), dan ketinggian lokasi ($>2000\text{ m}$ membutuhkan faktor koreksi udara tipis).</p>
  <h4>Definisi &amp; notasi</h4><p>Clearance: jarak garis lurus terpendek melalui udara bebas. Creepage: jarak terpendek menyusuri permukaan isolator PCB antara dua konduktor berbeda domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan umum konservatif: untuk <code>250 Vrms</code> isolasi dasar (PD2, FR-4 CTI IIIa), dibutuhkan *clearance* dan *creepage* minimal sekitar $2{,}5\text{--}3\text{ mm}$ (dan $5\text{--}8\text{ mm}$ untuk *reinforced*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di antara sisi panas (<code>COM1</code>) dan sisi dingin (<code>COM2</code>) pada papan industri <code>400 Vrms</code>, disediakan lorong bebas tembaga selebar $6\text{ mm}$ di semua lapisan PCB untuk memenuhi standar keselamatan. Latihan: Apa dampak pemasangan di stasiun gunung berketinggian $3000\text{ m}$ terhadap syarat jarak *clearance*?</p>
  <h4>Batas Cakupan</h4><p>Untuk sertifikasi resmi, rujuk langsung tabel standar IEC 62368-1 atau IEC 60601-1 edisi berlaku.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke dimensi fisik <code>ISO124</code> pada Bab 12. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur jarak *clearance* udara tanpa memperhitungkan jalur *silkscreen* atau residu debu di permukaan PCB.</p>
  </details>
  <details>
  <summary><h3>B. Pembuatan Slot Potong PCB (Milling Slot) untuk Menambah Creepage</h3></summary>
  <p><strong>Catatan:</strong> Memotong celah tembus di papan FR-4 memaksa arus rambat mengambil jalan memutar atau melompati udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan *isolation slot* selebar $\ge 1{,}0\text{--}1{,}5\text{ mm}$ saat ruang papan sangat sempit.</p>
  <h4>Poin bahasan</h4><p>Lebar minimum *slot* agar tidak tersumbat debu (*bridge*); peletakan *slot* di antara barisan pin transformator dan <code>ISO124</code>; pemeliharaan kekuatan mekanik papan.</p>
  <h4>Definisi &amp; notasi</h4><p>Milled isolation slot: bukaan fisik tembus pandang yang dipotong melalui seluruh ketebalan papan PCB di bawah komponen isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efektivitas penambahan *creepage* hanya berlaku bila lebar *slot* memenuhi syarat minimum *Pollution Degree* (umumnya $\ge 1\text{ mm}$ untuk PD2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika jarak lurus antar pad hanya $4\text{ mm}$ sedangkan standar menuntut *creepage* $6\text{ mm}$, memotong celah *routing* selebar $1{,}5\text{ mm}$ di tengah menghentikan rambatan permukaan dan memperpanjang jalur efektif melewati ujung *slot*. Latihan: Sebutkan satu risiko mekanis bila *slot* dipotong terlalu panjang di papan tipis.</p>
  <h4>Batas Cakupan</h4><p>Pastikan *board house* mendukung toleransi *slot milling* tanpa menyisakan serpihan serat kaca kasar.</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis aturan Subbab A. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan *slot* sempit $0{,}2\text{ mm}$ yang mudah terjembatani debu lembap.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Keep-Out Semua Lapisan dan Penghindaran Via Jembatan</h3></summary>
  <p><strong>Catatan:</strong> Satu jalur tembaga di lapisan dalam (*inner layer*) yang menyelinap melintasi batas isolasi meruntuhkan seluruh proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan desain *keep-out zone* otomatis di CAD PCB untuk semua lapisan tembaga.</p>
  <h4>Poin bahasan</h4><p>Penetapan *polygon keep-out* pada L1, L2, L3, L4+; larangan *mounting hole* logam di dalam koridor isolasi; pemisahan *test point* domain panas vs dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Full-stack keep-out zone: area larangan absolut bagi seluruh tembaga, *via*, dan *silkscreen* konduktif di setiap lapisan PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target kapasitansi parasitik antar *ground plane* terpisah: $C_{\text{plane-plane}} < 1\text{ pF}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada PCB 4-lapis, tumpang tindih (*overlap*) bidang <code>COM1</code> dan <code>COM2</code> seluas $1\text{ cm}^2$ di lapisan dalam menambah kapasitansi kopling besar yang menghancurkan IMR AC dan membahayakan tegangan tinggi. Pengosongan seluruh lapisan menjaga isolasi $>10^{14}\ \Omega$. Latihan: Tambahkan satu aturan DRC di software PCB untuk mendeteksi pelanggaran jarak antar dua *net class* isolasi.</p>
  <h4>Batas Cakupan</h4><p>Jarak aman tepi papan juga berlaku terhadap kotak logam (*chassis*).</p>
  <h4>Keterkaitan</h4><p>Pengecualian eksplisit dari aturan *solid ground plane* Bab 10. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan baut *standoff* logam dekat batas isolasi sehingga menyentuh jalur tembaga kedua sisi.</p>
  </details>
  <details>
  <summary><h3>D. Pemasangan Y-Capacitor untuk Menekan Emisi Radiasi EMI</h3></summary>
  <p><strong>Catatan:</strong> Bidang ground yang mengambang di frekuensi MHz bekerja seperti antena dipol yang memancarkan derau *switching* DC/DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai dan rating keselamatan *Y-capacitor* (*Y1/Y2*) melintasi batas isolasi bila diperlukan untuk lulus uji EMI.</p>
  <h4>Poin bahasan</h4><p>Kompromi penekanan emisi radiasi (MHz) vs kenaikan arus bocor <code>60 Hz</code> dan penurunan IMR AC; batas nilai untuk peralatan medis vs industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Safety Y-capacitor: kapasitor khusus berdesain gagal-terbuka (*fail-open*) yang tersertifikasi aman dipasang melintasi penghalang isolasi tegangan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus bocor akibat kapasitor *Y*: $I_{\text{leak,Y}} = 2\pi f \cdot C_Y \cdot V_{\text{iso}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menambahkan kapasitor *Y1* bernilai <code>470 pF</code> menekan emisi EMI di <code>50 MHz</code> sebesar $15\text{ dB}$, namun pada <code>240 Vrms</code> (<code>60 Hz</code>) arus bocor naik menjadi $42{,}5\ \mu\text{A}$ (terlalu besar untuk kontak pasien medis, namun masih diperbolehkan pada instrumen industri ter-ground). Latihan: Mengapa kapasitor keramik MLCC biasa dilarang menggantikan kapasitor *Y1/Y2*?</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi *reinforced insulation* memerlukan kapasitor kelas <code>Y1</code> atau dua buah <code>Y2</code> seri.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik arus bocor Bab 14 Subbab C. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor keramik SMD biasa melintasi celah isolasi untuk meredam EMI.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Uji Hi-Pot (Dielectric Withstand Test) di Lini Produksi</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi fisik 100% bahwa tidak ada cacat serat FR-4, jembatan solder, atau kontaminasi di sepanjang penghalang isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan uji tegangan tinggi produksi tanpa merusak semikonduktor sisi rendah.</p>
  <h4>Poin bahasan</h4><p>Menghubung-singkatkan sementara seluruh pin sisi panas bersama-sama dan seluruh pin sisi dingin bersama-sama saat uji; durasi ramp-up dan batas arus *trip*.</p>
  <h4>Definisi &amp; notasi</h4><p>Hi-Pot test: penerapan tegangan AC/DC jauh di atas tegangan kerja (mis. <code>2400 Vac</code> 1 detik pada <code>ISO124</code>) melintasi penghalang untuk membuktikan tidak terjadi tembus dielektrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus *leakage trip* produksi umumnya disetel di kisaran $100\ \mu\text{A}$ hingga $1\text{ mA}$ (memperhitungkan kapasitansi *Y* bila terpasang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat menguji <code>ISO124</code> terpasang di papan tanpa kapasitor *Y*, arus bocor pada <code>1500 Vrms</code> (<code>60 Hz</code>) berada di kisaran mikroampere rendah; jika muncul arus $>500\ \mu\text{A}$, menandakan adanya jembatan fluks atau jarak *clearance* yang dilanggar. Latihan: Mengapa seluruh pin dalam satu domain wajib di-*short* bersama saat tes Hi-Pot?</p>
  <h4>Batas Cakupan</h4><p>Uji produksi berulang tidak boleh dilakukan terlalu lama agar tidak menua dielektrik secara prematur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian keselamatan Bab 18. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan probe Hi-Pot di antara pin input sinyal dan <code>COM1</code> (langsung merusak IC!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Filter Pasca-Isolasi dan Kondisi Sinyal Hilir</h2></summary>
<p><strong>Catatan:</strong> Membersihkan sisa modulasi dan menyambungkan sinyal terisolasi secara aman ke ADC atau kontroler.</p>
  <details>
  <summary><h3>A. Filter Aktif Sallen-Key Orde Dua untuk Riak Carrier ISO124</h3></summary>
  <p><strong>Catatan:</strong> Menekan riak <code>500 kHz</code> lebih tajam dibanding filter RC orde satu sambil mempertahankan lebar pita sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter *low-pass* Butterworth orde dua di keluaran penguat isolasi.</p>
  <h4>Poin bahasan</h4><p>Kemiringan redaman <code>-40 dB/dec</code>; penentuan frekuensi potong $f_c$ (mis. $10\text{ kHz}$–$25\text{ kHz}$); pemilihan op-amp berderau rendah ber-suplai sama dengan sisi dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-isolation reconstruction filter: filter *low-pass* aktif yang menghilangkan artefak modulasi internal sekaligus bertindak sebagai filter *anti-aliasing* bagi ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Sallen-Key Butterworth unity-gain ($Q=0{,}707$): $R_1=R_2=R$, $C_1 = 2 C_2$, dan $f_c = \frac{1}{2\pi R \sqrt{C_1 C_2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memilih $f_c = 20\text{ kHz}$ dengan $R=10\text{ k}\Omega$, diperoleh $C_2 \approx 560\text{ pF}$ dan $C_1 \approx 1{,}1\text{ nF}$ (C0G). Pada frekuensi *carrier* <code>500 kHz</code> ($25\times$ di atas $f_c$), filter meredam riak hingga $40\log_{10}(25) \approx 56\text{ dB}$. Latihan: Hitung redaman pada <code>500 kHz</code> jika $f_c$ diturunkan menjadi <code>5 kHz</code>.</p>
  <h4>Batas Cakupan</h4><p>Gunakan op-amp yang stabil di gain $+1$ dan tidak berosilasi akibat beban kapasitif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 12 (*Filter Aktif*) dengan keluaran <code>ISO124</code>. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor X7R pada filter aktif keluaran sehingga menimbulkan distorsi harmonik.</p>
  </details>
  <details>
  <summary><h3>B. Skala Ulang Tegangan ($\pm 10\text{ V}$ ke $0\text{--}3{,}3\text{ V}$ atau $0\text{--}5\text{ V}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi keluaran bipolar standar industri dari <code>ISO124</code> menjadi tegangan unipolar aman bagi ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian *attenuator + level shifter* tiga resistor presisi untuk ADC *single-supply*.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pembagi tegangan dengan acuan <code>VREF</code>; perhitungan impedansi ekuivalen Thevenin; penggunaan resistor *matched array* <code>0.1%</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Bipolar-to-unipolar scaling: pemetaan linier rentang sinyal simetris (mis. $-10\text{ V}$ hingga $+10\text{ V}$) ke rentang positif ADC (mis. $0\text{ V}$ hingga $3{,}3\text{ V}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\text{ADC}} = V_{\text{mid}} + k \cdot V_{\text{out,ISO}}$, dengan $k = \frac{V_{\text{FS,ADC}}}{20\text{ V}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk memetakan $\pm 10\text{ V}$ ke $0{,}15\text{ V}$–$3{,}15\text{ V}$ ($V_{\text{mid}}=1{,}65\text{ V}$, rentang $3\text{ V}$), dibutuhkan atenuasi $k = 0{,}15$. Rasio resistor penjumlah dirancang presisi agar tidak pernah memotong rel ADC di suhu ekstrem. Latihan: Tentukan nilai resistor standar E96 untuk pemetaan $\pm 10\text{ V} \to 0{,}5\text{ V}$–$4{,}5\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan sumber tegangan <code>VREF</code> disangga op-amp berimpedansi rendah.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik antarmuka ADC Bab 9. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai pembagi resistor $1\%$ tanpa kalibrasi yang merusak keunggulan presisi <code>0.010%</code> <code>ISO124</code>.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Antarmuka Digital Setelah Pengkondisi Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Alternatif arsitektur: meletakkan ADC di sisi panas lalu mengisolasi bus SPI/I2C menggunakan *digital isolator*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya, akurasi, dan kerumitan antara *analog isolation* (<code>ISO124</code>) vs *digital isolation* (ADC + <code>ISO7741</code>).</p>
  <h4>Poin bahasan</h4><p>Keuntungan isolasi digital (bebas *drift* <code>200 µV/°C</code>, bebas non-linearitas analog, multi-kanal lewat satu bus SPI); kebutuhan catudaya terisolasi di sisi panas tetap berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Digital isolation boundary: penempatan penghalang isolasi pada sinyal biner (CLK, MOSI, MISO, CS) setelah tahap konversi analog-ke-digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>Error *drift* penghalang isolasi digital = $0\ \mu\text{V}/^\circ\text{C}$ (tidak ada galat analog yang ditambahkan!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem sensor presisi 4-kanal membutuhkan presisi $0{,}01\%$ penuh. Menggunakan 1 buah <code>INA128</code> per kanal + ADC 16-bit + 1 *digital isolator* SPI seringkali lebih murah dan jauh lebih stabil secara suhu dibanding memakai 4 buah <code>ISO124</code> terpisah. Latihan: Sebutkan satu skenario di mana isolasi analog murni tetap lebih disukai daripada isolasi digital.</p>
  <h4>Batas Cakupan</h4><p>Pastikan *propagation delay* isolator digital kompatibel dengan frekuensi *clock* SPI tertinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan arsitektur Bab 11 Subbab E. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa bus *clock* digital terisolasi juga berpotensi memancarkan derau EMI ke sisi analog panas.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Kegagalan Sisi Sensor (Wire-Break & Loss of Power)</h3></summary>
  <p><strong>Catatan:</strong> Saat sisi sensor kehilangan daya atau kabel putus, keluaran sisi dingin harus menunjukkan status kesalahan yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan indikator *out-of-range* atau kanal pemantau suplai agar sistem kendali tidak bertindak atas data palsu.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan *live-zero* (<code>4–20 mA</code> atau rentang <code>0.5–4.5 V</code>); resistor *pull-up/down* lemah pada masukan In-Amp untuk memaksa saturasi saat kabel putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Open-sensor detection: mekanisme perangkat keras yang memaksa sinyal keluar dari jendela normal saat konektor sensor terlepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang deteksi kesalahan *live-zero*: $V < 0{,}25\text{ V}$ atau $V > 4{,}75\text{ V}$ untuk skala normal $0{,}5\text{--}4{,}5\text{ V}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada termokopel industri, memasang resistor *pull-up* $10\text{ M}\Omega$ ke $+5\text{ V}$ pada salah satu pin membuat keluaran melompat ke batas atas rel segera saat elemen termokopel putus, memicu alarm otomatis di mikrokontroler. Latihan: Hitung pengaruh resistor $10\text{ M}\Omega$ terhadap offset normal saat termokopel terhubung sehat ($R_s \approx 20\ \Omega$).</p>
  <h4>Batas Cakupan</h4><p>Resistor *pull-up* terlalu kecil akan menciptakan offset DC permanen yang mengganggu presisi.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung pada aplikasi termokopel Bab 6. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan input terputus mengambang di sekitar <code>0 V</code> sehingga pengontrol mengira suhu ruangan normal.</p>
  </details>
  <details>
  <summary><h3>E. Kabel Output Panjang dan Penggerak Sinyal 4–20 mA Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Mengirimkan hasil pengukuran dari ruang panel ke ruang kendali jarak jauh tanpa rugi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi keluaran terisolasi menjadi arus *loop* industri <code>4–20 mA</code> yang kebal terhadap resistansi kabel dan derau.</p>
  <h4>Poin bahasan</h4><p>Pemakaian konverter tegangan-ke-arus (*V-to-I*) di sisi dingin; keuntungan deteksi kabel putus (<code>0 mA</code>); *compliance voltage* terhadap beban <code>250 Ω</code> atau <code>500 Ω</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Current-loop transmission: pengiriman besaran analog menggunakan arus konstan (4–20 mA) yang tidak berkurang meskipun melewati ratusan meter kabel tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_{\text{out}} = 4\text{ mA} + 16\text{ mA} \cdot \frac{V_{\text{in}} - V_{\min}}{V_{\max} - V_{\min}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Keluaran <code>ISO124</code> <code>0–10 V</code> dihubungkan ke pemancar <code>4–20 mA</code> menuju beban penerima <code>250 Ω</code> (menghasilkan <code>1–5 V</code> di ujung PLC). Jatuh tegangan pada kabel sepanjang <code>200 m</code> ($10\ \Omega$) tidak memengaruhi arus sama sekali selama *compliance voltage* pemancar mencukupi. Latihan: Hitung tegangan *compliance* minimum untuk beban total <code>500 Ω</code> + kabel <code>20 Ω</code> pada <code>20 mA</code>.</p>
  <h4>Batas Cakupan</h4><p>Periksa disipasi daya resistor beban penerima pada <code>20 mA</code>.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aplikasi industri terpadu Bab 19. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor beban terlalu besar sehingga tegangan *loop* mentok sebelum mencapai <code>20 mA</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran dan Verifikasi CMRR, IMR, Derau, serta Linearitas</h2></summary>
<p><strong>Catatan:</strong> Prosedur uji laboratorium yang aman untuk memvalidasi kinerja aktual prototipe terhadap lembar data.</p>
  <details>
  <summary><h3>A. Metode Pengukuran CMRR DC dan AC pada In-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keamanan alat ukur dan akurasi pembacaan saat menguji penolakan di atas <code>100 dB</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur CMRR aktual papan prototipe dengan menginjeksi sinyal *common-mode* langsung ke kedua input yang diikat bersama.</p>
  <h4>Poin bahasan</h4><p>Pengikatan <code>+IN</code> dan <code>-IN</code> ke generator sinus; pengukuran perubahan keluaran $\Delta V_{\text{out}}$ menggunakan *lock-in* atau rata-rata FFT osiloskop; perhitungan $\text{CMRR} = 20\log_{10}(G \cdot V_{cm} / \Delta V_{\text{out}})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Common-mode injection test: pengujian di mana kedua masukan diferensial diberi sinyal identik sehingga keluaran idealnya nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{CMRR}_{\text{dB}} = 20\log_{10}\left|\frac{G \cdot V_{cm}}{V_{\text{out,sisa}}}\right|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: <code>AD8421</code> disetel pada $G=100$ diberi <code>1 Vrms</code> *common-mode* di <code>20 kHz</code>. Bila sisa sinyal di keluaran terbaca <code>10 mVrms</code>, maka CMRR aktual sistem adalah $20\log_{10}(100 / 0{,}01) = 80\text{ dB}$ — sesuai spesifikasi <code>AD8421</code>. Latihan: Hitung sisa sinyal keluaran yang diharapkan pada <code>60 Hz</code> bila CMRR sistem mencapai <code>110 dB</code> dan $G=100$.</p>
  <h4>Batas Cakupan</h4><p>Jangan melupakan ketidakseimbangan impedansi kabel uji; gunakan *splitter* simetris atau sambung tepat di konektor papan.</p>
  <h4>Keterkaitan</h4><p>Verifikasi langsung spesifikasi Bab 1 dan Bab 4. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sinyal kebocoran mikrovolt dengan *noise floor* osiloskop 8-bit standar tanpa *averaging* atau *pre-amp*.</p>
  </details>
  <details>
  <summary><h3>B. Menguji Penguat Isolasi Secara Aman di Laboratorium (Differential Probe)</h3></summary>
  <p><strong>Catatan:</strong> Jepitan ground osiloskop meja terhubung ke *earth ground* gedung — kelalaian bisa meledakkan papan atau osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur keselamatan mutlak saat mengamati sinyal sisi panas dan sisi dingin secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan *high-voltage differential probe* aktif; larangan keras teknik *floating scope* (melepas pin ground colokan listrik osiloskop!); penggunaan *isolation transformer* bila perlu.</p>
  <h4>Definisi &amp; notasi</h4><p>Safe differential probing: pengukuran tegangan melintasi dua titik mengambang tanpa menghubungkan salah satunya ke *earth ground* keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pastikan *voltage rating* probe diferensial (mis. CAT III <code>1000 V</code>) melampaui tegangan puncak uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat menguji <code>ISO124</code> pada tegangan isolasi <code>240 Vrms</code> (<code>340 Vpk</code>), kanal 1 osiloskop menggunakan probe diferensial aktif di sisi panas sementara kanal 2 menggunakan probe pasif standar di sisi dingin yang ter-ground aman. Latihan: Jelaskan bahaya mematikan bila dua klip ground osiloskop dijepitkan ke <code>COM1</code> dan <code>COM2</code> secara serentak.</p>
  <h4>Batas Cakupan</h4><p>Periksa batas frekuensi *common-mode* probe diferensial agar hasil tidak terdistorsi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kaidah keselamatan Bab 11 dan Bab 15. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mematahkan pin ketiga (ground) steker osiloskop untuk mengukur rangkaian bertegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Lantai Derau RTI dan Spektrum Interferensi 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menemukan puncak dengung jala atau *switching* DC/DC tersembunyi melalui analisis FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur *integrated noise* RMS dan membedakan derau intrinsik IC dari kopling elektromagnetik eksternal.</p>
  <h4>Poin bahasan</h4><p>Menghubung-singkatkan input <code>+IN</code> dan <code>-IN</code> melalui resistor bernilai sama dengan sensor aktual; perekaman FFT di pita $0{,}1\text{ Hz}$ hingga $10\text{ kHz}$; konversi balik ke RTI.</p>
  <h4>Definisi &amp; notasi</h4><p>Shorted-input noise test: pengukuran lantai derau sistem dengan sinyal masukan nol untuk memisahkan derau elektronik dari fluktuasi sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>$e_{n,\text{RTI}} = \frac{V_{n,\text{out,rms}}}{G \cdot \sqrt{\text{ENBW}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Perekaman FFT <code>AD8421</code> pada $G=100$ menunjukkan puncak tajam di <code>50 Hz</code> dan <code>100 kHz</code> (dari konverter DC/DC). Setelah menempatkan papan di dalam kotak logam ter-ground dan menambah *ferrite* di rel suplai, lantai derau turun mendekati angka datasheet <code>3.2 nV/√Hz</code>. Latihan: Mengapa input lebih baik ditutup dengan resistor setara sensor dibanding kawat pendek nol ohm?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran derau <code>nV/√Hz</code> sering memerlukan kotak perisai (*Faraday cage*) sederhana.</p>
  <h4>Keterkaitan</h4><p>Verifikasi langsung perhitungan derau Bab 5. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan IC In-Amp berderau padahal puncak FFT utama berasal dari lampu LED atau adaptor laptop di meja kerja.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Non-Linearitas (INL) dan Drift Termal</h3></summary>
  <p><strong>Catatan:</strong> Menguji penyimpangan kurva transfer dari garis lurus ideal pada seluruh rentang tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penyapuan tegangan presisi dengan kalibrator multi-titik untuk menghitung %FS *non-linearity*.</p>
  <h4>Poin bahasan</h4><p>Pengambilan minimal 11 titik dari $-V_{\text{FS}}$ hingga $+V_{\text{FS}}$; pencocokan garis lurus terbaik (*best-fit straight line* atau *endpoint*); uji *thermal chamber* atau *hot-air* terkontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Best-fit INL: simpangan vertikal maksimum kurva keluaran terukur terhadap garis regresi linier terbaik, dinyatakan dalam %FS atau ppm.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{INL} = \frac{\max |V_{\text{ukur}} - V_{\text{linier}}|}{V_{\text{FS}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penyapuan masukan <code>ISO124</code> dari $-10\text{ V}$ hingga $+10\text{ V}$ dengan *source-measure unit* presisi menampilkan simpangan maksimum <code>0.8 mV</code> di titik $+5\text{ V}$ (<code>0.004%</code> FS), jauh lebih baik daripada batas maksimum datasheet <code>0.010%</code>. Latihan: Catat minimal tiga langkah pencegahan arus bocor saat melakukan uji *drift* suhu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pastikan akurasi alat kalibrator minimal $5\text{--}10\times$ lebih baik daripada target presisi DUT.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus validasi *error budget* Bab 13. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menguji linearitas hanya di 2 titik (<code>0 V</code> dan <code>+10 V</code>), sehingga kelengkungan tengah tidak pernah terlihat.</p>
  </details>
  <details>
  <summary><h3>E. Uji Kekebalan EMI dan Suntikan RFI Sederhana di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Pengujian awal (*pre-compliance*) menemukan kerentanan rektifikasi RF sebelum biaya uji lab EMC resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek apakah filter RFI tiga kapasitor bekerja baik terhadap sumber RF sekitar.</p>
  <h4>Poin bahasan</h4><p>Uji kedekatan *walkie-talkie*/ponsel atau generator RF berantena dekat; pengamatan pergeseran offset DC keluaran; penyetelan ulang nilai $C_{CM}$ dan $C_D$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-compliance RFI sweep: pemeriksaan cepat pergeseran titik nol DC saat papan disinari medan elektromagnetik terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selisih offset $\Delta V_{\text{dc}}$ saat sumber RF dinyalakan vs dimatikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ketika sumber RF dinyalakan di dekat kabel jembatan *load cell*, keluaran <code>INA128</code> tanpa filter RFI melonjak <code>18 mV</code>. Setelah filter RFI tiga kapasitor (<code>Rf=1k</code>, <code>Ccm=1nF</code>, <code>Cd=10nF</code>) dipasang, lonjakan turun di bawah <code>0.1 mV</code>. Latihan: Dokumentasikan posisi kabel paling sensitif saat uji *pre-compliance*.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi ruang anechoic resmi bila produk wajib berlabel CE/FCC.</p>
  <h4>Keterkaitan</h4><p>Verifikasi lapangan langsung untuk Bab 8. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji prototipe dengan kabel pendek $10\text{ cm}$ tanpa memasang panjang kabel asli aplikasi lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Checklist Kalibrasi Awal Produksi dan Pencatatan Serial Unit</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan data koreksi offset dan gain tiap papan memastikan konsistensi antar unit produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan uji kalibrasi otomatis 2-titik di pabrik untuk mengompensasi <code>VOS</code> dan toleransi $R_G$.</p>
  <h4>Poin bahasan</h4><p>Pengukuran <code>V_zero</code> (input <code>0 V</code>) dan <code>V_span</code> (input referensi stabil); penyimpanan koefisien <code>offset</code> dan <code>gain</code> ke EEPROM/Flash; penandaan batas lulus/gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Factory two-point trim: koreksi matematis linear $V_{\text{cal}} = m \cdot V_{\text{raw}} + b$ yang disimpan secara unik untuk setiap papan fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>$m = \frac{V_{\text{ref}}}{V_{\text{span}} - V_{\text{zero}}}$ dan $b = -m \cdot V_{\text{zero}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada unit produksi #104, <code>V_zero = 0.0021 V</code> dan <code>V_span</code> untuk acuan <code>10.000 V</code> terbaca <code>9.942 V</code>. Penyimpanan <code>m = 1.0060</code> dan <code>b = -0.0021 V</code> menghapus hampir seluruh galat awal <code>INA128</code> + <code>ISO124</code> + $R_G$. Latihan: Tetapkan jendela batas toleransi <code>m</code> dan <code>b</code> untuk menolak papan yang cacat perakitan.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi 2-titik tidak menghilangkan *drift* suhu atau non-linearitas lengkung.</p>
  <h4>Keterkaitan</h4><p>Menjembatani *error budget* Bab 13 ke produksi massal. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu pasang nilai kalibrasi global untuk seluruh batch produksi papan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Troubleshooting Gangguan Umum pada In-Amp dan Penguat Isolasi</h2></summary>
<p><strong>Catatan:</strong> Panduan diagnosa cepat berdasarkan gejala nyata di osiloskop dan pembacaan ADC.</p>
  <details>
  <summary><h3>A. Gejala 1: Keluaran Mentok ke Rel Suplai (+VS atau -VS)</h3></summary>
  <p><strong>Catatan:</strong> Akar masalah paling umum bukanlah IC rusak, melainkan jalur arus bias input terputus atau *diamond plot* terlampaui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pohon keputusan diagnosa 3 langkah saat keluaran In-Amp selalu jenuh.</p>
  <h4>Poin bahasan</h4><p>Cek kontinuitas resistor *bias return* ke ground; ukur tegangan DC <code>+IN</code> dan <code>-IN</code> relatif terhadap <code>VS-</code>/<code>VS+</code>; verifikasi pin <code>REF</code> dan koneksi *supply* ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Input floating rail-out: saturasi keluaran yang terjadi akibat arus bias input mengisi kapasitansi parasitik hingga melampaui batas tegangan *common-mode*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu bahwa $|V_{cm}| + |G V_{diff}/2| < V_{\text{sat}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pembacaan termokopel selalu mentok di <code>+13.5 V</code>. Pengukuran multimeter menemukan tegangan di pin <code>+IN</code> melayang di <code>+14 V</code> karena resistor *bias return* $100\text{ k}\Omega$ lupa disolder. Penyolderan ulang langsung memulihkan tegangan keluaran normal. Latihan: Sebutkan dua kemungkinan lain apabila pin <code>+IN</code> dan <code>-IN</code> terbaca <code>0 V</code> namun keluaran tetap mentok.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kabel multimeter berimpedansi tinggi ($\ge 10\text{ M}\Omega$) saat mengukur node sensitif.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung ke Bab 2 Subbab C dan Bab 5 Subbab C. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti IC <code>INA128</code> baru tanpa memeriksa apakah pin sensor memiliki referensi DC.</p>
  </details>
  <details>
  <summary><h3>B. Gejala 2: Dengung 50 Hz / 60 Hz Beramplitudo Besar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah gangguan masuk melalui CMRR yang rusak, *ground loop*, atau ketidakseimbangan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi penyebab dengung jala dengan metode substitusi cepat.</p>
  <h4>Poin bahasan</h4><p>Tes *short* input lokal (jika hilang, sumber di kabel/sensor); pengecekan nilai dan toleransi $C_{CM}$ vs $C_D$; pemeriksaan adanya *ground loop* antara *shield* dan bumi.</p>
  <h4>Definisi &amp; notasi</h4><p>Hum isolation test: pengujian bertahap dari pin IC ke arah konektor kabel untuk melokalisasi titik masuknya interferensi frekuensi jala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan FFT untuk melihat apakah frekuensi dominan tepat <code>50 Hz</code> (kopling induktif/ground) atau <code>100 Hz</code> (riak penyearah catudaya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada pembacaan *load cell*, muncul dengung <code>50 Hz</code> sebesar <code>120 mVpp</code>. Saat input di-*short* langsung di konektor PCB, dengung turun menjadi <code><1 mVpp</code>, membuktikan masalahnya berada di kabel *shield* yang terhubung ground di dua sisi. Memutus koneksi *shield* sisi sensor menghilangkan dengung. Latihan: Jelaskan arti munculnya puncak tajam di <code>100 Hz</code>.</p>
  <h4>Batas Cakupan</h4><p>Di area dekat trafo daya besar, perisai mu-metal atau *twisted-pair* rapat tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip Bab 8 dan Bab 10. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambahkan filter digital *notch* <code>50 Hz</code> untuk menutupi *ground loop* parah yang juga membawa *clipping*.</p>
  </details>
  <details>
  <summary><h3>C. Gejala 3: Drift Titik Nol Lambat Setelah Perangkat Dinyalakan</h3></summary>
  <p><strong>Catatan:</strong> Perubahan bertahap beberapa menit pertama sering berasal dari *warm-up* termal dan efek Seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *warm-up drift* wajar dari kontaminasi fluks atau masalah *self-heating* sensor.</p>
  <h4>Poin bahasan</h4><p>Pemantauan kurva suhu papan selama 15 menit pertama; pemeriksaan sisa fluks higroskopis di sekitar resistor <code>RG</code> dan input; evaluasi tegangan Seebeck.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal soak stabilization: durasi waktu yang dibutuhkan seluruh komponen PCB untuk mencapai kesetimbangan suhu setelah *power-on*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstanta waktu termal papan standar berkisar $3\text{--}10$ menit tergantung aliran udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Timbangan presisi bergeser naik <code>15 µV</code> RTI selama 8 menit pertama setiap dinyalakan. Penelusuran kamera termal menemukan panas regulator meluas tidak simetris ke salah satu kaki resistor input <code>AD620B</code>. Menggeser regulator dan menyamakan orientasi resistor menurunkan *drift* *warm-up* hingga $<3\ \mu\text{V}$. Latihan: Tulis prosedur uji *warm-up* 30 menit untuk produk presisi DC.</p>
  <h4>Batas Cakupan</h4><p>Beberapa aplikasi menuntut spesifikasi waktu *warm-up* eksplisit di panduan pengguna.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5 Subbab E dan Bab 10 Subbab E. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi *zero-trim* pabrik tepat 2 detik setelah papan diberi daya saat suhu IC belum stabil.</p>
  </details>
  <details>
  <summary><h3>D. Gejala 4: Riak Frekuensi Tinggi atau Osilasi pada Keluaran ISO124</h3></summary>
  <p><strong>Catatan:</strong> Keluaran *isolation amp* tampak tebal/kabur di osiloskop meskipun input DC murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan riak *carrier* <code>500 kHz</code> normal dari osilasi parasitik atau ketidakstabilan filter aktif hilir.</p>
  <h4>Poin bahasan</h4><p>Pengukuran frekuensi riak di osiloskop (<code>500 kHz</code> = *carrier*, frekuensi berbeda = osilasi/DC-DC); pemeriksaan kapasitor *decoupling* <code>1 µF</code> + <code>0.1 µF</code>; penambahan filter Sallen-Key.</p>
  <h4>Definisi &amp; notasi</h4><p>Ripple vs Oscillation differentiation: pemilahan antara sisa gelombang pembawa deterministik beramplitudo kecil vs osilasi liar yang bergantung pada beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi *carrier* <code>ISO124</code> terukur tetap di kisaran $\approx 500\text{ kHz}$ dan tidak bergantung pada perubahan kapasitansi beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Keluaran <code>ISO124</code> menampilkan pita tebal <code>25 mVpp</code> pada <code>500 kHz</code>. Pemasangan filter *low-pass* pasif <code>1 kΩ + 15 nF</code> merapikannya menjadi <code><0.5 mVpp</code> tanpa memengaruhi pengukuran DC. Latihan: Apa penyebab bila riak berubah menjadi gelombang acak di <code>120 kHz</code>?</p>
  <h4>Batas Cakupan</h4><p>Pastikan *ground spring* digunakan saat mengukur pita frekuensi tinggi agar bebas *ringing* probe.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 12 Subbab C dan Bab 16 Subbab A. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menambah beban kapasitor <code>100 nF</code> langsung ke pin output <code>ISO124</code> untuk menekan riak (berisiko memicu ketidakstabilan).</p>
  </details>
  <details>
  <summary><h3>E. Gejala 5: Error Gain Mendadak atau Pembacaan Non-Linier di Skala Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Sering disebabkan oleh saturasi internal tahap input (*diamond plot*) atau kesalahan nilai $R_G$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran nilai resistor <code>RG</code> terpasang dan ruang ayunan internal tahap A1/A2.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan nilai <code>RG</code> dengan multimeter pada posisi *power-off*; perbandingan <code>INA128</code> (<code>50 kΩ</code>) vs <code>AD620</code> (<code>49.4 kΩ</code>); pengujian penurunan *gain* sementara untuk melihat apakah kelengkungan hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hidden internal clipping: distorsi atau pemotongan puncak gelombang yang terjadi di dalam tahap penguat A1/A2 sebelum sinyal mencapai pin keluaran akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih *gain* antara <code>50 kΩ</code> (<code>INA128</code>) dan <code>49.4 kΩ</code> (<code>AD620</code>) menghasilkan kesalahan sekitar <code>1.2%</code> bila IC ditukar sembarangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat revisi BOM mengganti <code>INA128</code> dengan <code>AD620B</code> tanpa mengubah resistor <code>RG=500 Ω</code>, penguatan bergeser dari <code>101</code> menjadi <code>99.8</code> (<code>-1.2%</code> galat skala!). Menyesuaikan <code>RG</code> menjadi <code>499 Ω</code> untuk <code>G=100</code> mengembalikan akurasi penuh. Latihan: Periksa nilai <code>RG</code> untuk <code>AD8421</code> bila *gain* target adalah <code>100</code>.</p>
  <h4>Batas Cakupan</h4><p>Periksa juga batas tegangan keluaran maksimum <code>ISO124</code> terhadap catudaya terpasang.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 4 Subbab D. Sumber: <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a> dan <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua In-Amp tiga op-amp yang *pin-compatible* memakai konstanta resistor internal $2R_1$ yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Desain Terpadu: Jembatan Sensor Industri Terisolasi</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh teori Buku 14 menjadi satu desain produksi lengkap dari sensor hingga ADC.</p>
  <details>
  <summary><h3>A. Spesifikasi Sistem dan Diagram Blok Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Merancang modul pengukur beban industri <code>4-kanal</code> bertegangan *common-mode* tinggi hingga <code>400 Vrms</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan spesifikasi sistem akhir menjadi persyaratan blok demi blok (In-Amp, RFI, Isolasi, Daya, Filter).</p>
  <h4>Poin bahasan</h4><p>Sensor *load cell* $350\ \Omega$, $2\text{ mV/V}$, eksitasi $5\text{ V}$ ($V_{\text{FS}}=10\text{ mV}$); target akurasi $\le 0{,}25\%$ FS pada $0\text{--}60^\circ\text{C}$; isolasi kontinu $\ge 1000\text{ Vrms}$.</p>
  <h4>Definisi &amp; notasi</h4><p>System block partitioning: pembagian arsitektur menjadi domain panas (Eksitasi + RFI + <code>INA128</code>) dan domain dingin (<code>ISO124</code> + Filter + ADC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penguatan total rantai: $G_{\text{total}} = \frac{V_{\text{ADC,FS}}}{V_{\text{sensor,FS}}} = \frac{5\text{ V}}{10\text{ mV}} = 500$ (atau $250\times$ di <code>INA128</code> + penyesuaian akhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memasang <code>INA128</code> pada $G=250$ ($R_G=200\ \Omega$ *thin-film* $0{,}1\%$, $10\text{ ppm}/^\circ\text{C}$) mengangkat sinyal <code>10 mV</code> menjadi <code>2.5 V</code> yang sangat kokoh terhadap *drift* <code>ISO124</code> (<code>200 µV/°C</code> menjadi hanya <code>0.8 µV/°C</code> RTI). Latihan: Tentukan nilai *cutoff* filter RFI untuk pita beban mekanis <code>0–50 Hz</code>.</p>
  <h4>Batas Cakupan</h4><p>Jika hanya dibutuhkan isolasi digital per modul, bandingkan biaya dengan opsi ADC di sisi panas (Bab 16 Subbab C).</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh konsep Bab 1 hingga Bab 16. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menentukan nilai resistor dan kapasitor tiap blok sebelum menyusun target akurasi dan isolasi menyeluruh.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Nilai Komponen Input, Filter RFI, dan Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan CMRR sekaligus ketahanan terhadap lonjakan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai eksak <code>R_f</code>, <code>C_CM</code>, <code>C_D</code>, dan <code>R_G</code> dengan toleransi terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan proteksi internal $\pm 40\text{ V}$ <code>INA128</code>; filter RFI <code>Rf=1 kΩ</code> (<code>0.1%</code>), <code>Ccm=1 nF</code> (C0G <code>2%</code>), <code>Cd=22 nF</code> (C0G <code>2%</code>); *drift* termal $R_G$ rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Component bill locking: penguncian toleransi, dielektrik, dan koefisien suhu pada komponen penentu akurasi utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{cm} = \frac{1}{2\pi \cdot 1000 \cdot 10^{-9}} \approx 159\text{ kHz}$ dan $f_{diff} = \frac{1}{2\pi \cdot 1000 \cdot 45\times 10^{-9}} \approx 3{,}54\text{ kHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rasio $C_D / C_{CM} = 22\times$ menekan efek ketidakseimbangan kapasitor C0G lebih dari $26\text{ dB}$, mempertahankan CMRR di atas $100\text{ dB}$ pada frekuensi jala <code>50 Hz</code>/<code>60 Hz</code>. Sementara <code>Rf=1 kΩ</code> hanya menambah derau termal kecil <code>5.7 nV/√Hz</code> gabungan kedua jalur. Latihan: Hitung pengaruh perubahan <code>Rf</code> menjadi <code>10 kΩ</code> terhadap lantai derau total.</p>
  <h4>Batas Cakupan</h4><p>Pastikan tegangan kerja kapasitor C0G dan rating lonjakan resistor sesuai standar industri.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 7 dan Bab 8. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor X7R pada <code>Cd</code> dan <code>Ccm</code> yang merusak simetri penolakan gangguan AC.</p>
  </details>
  <details>
  <summary><h3>C. Implementasi Tahap Isolasi ISO124, Daya, dan Filter Hilir</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sinyal menyeberangi barrier tanpa riak berlebih dan dengan jarak keselamatan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci catudaya terisolasi $\pm 15\text{ V}$, *decoupling*, dan filter Sallen-Key keluaran.</p>
  <h4>Poin bahasan</h4><p>Modul DC/DC $1\text{ W}$ terisolasi (<code>C_io < 10 pF</code>) + LDO rendah derau; <code>ISO124</code> *wide-body* dengan *slot* PCB $1{,}5\text{ mm}$; filter *low-pass* Butterworth $f_c=500\text{ Hz}$ untuk meredam riak *carrier* <code>500 kHz</code> dan <code>50 Hz</code> di tahap lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>End-to-end isolation corridor: kesinambungan penghalang bebas tembaga melintasi baik komponen sinyal (<code>ISO124</code>) maupun komponen daya (DC/DC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Redaman riak <code>500 kHz</code> oleh filter orde dua $f_c=500\text{ Hz}$ mencapai $>100\text{ dB}$ secara teoritis (dibatasi *feedthrough* PCB di kisaran $60\text{--}70\text{ dB}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan <code>ISO124</code> ber-IMR <code>140 dB</code> @ <code>60 Hz</code>, tegangan gangguan <code>400 Vrms</code> antar panel hanya menyumbang kebocoran <code>40 µV</code> RTO (setara <code>0.16 µV</code> RTI!). Riak <code>500 kHz</code> dipangkas tuntas sebelum masuk ke ADC 16-bit. Latihan: Tentukan nilai <code>R</code> dan <code>C</code> standar E96 untuk filter Sallen-Key $f_c=500\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Jangan lupa menyediakan *guard* keselamatan mekanis di dalam kotak instrumen.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 12, Bab 14, Bab 15, dan Bab 16. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membuat celah isolasi lebar di bawah <code>ISO124</code> tetapi lupa memisahkan ground di bawah modul DC/DC.</p>
  </details>
  <details>
  <summary><h3>D. Rekapitulasi Anggaran Galat Akhir Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif bahwa target akurasi $\le 0{,}25\%$ FS tercapai di seluruh rentang suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan neraca galat akhir dari sensor hingga ADC setelah kalibrasi titik nol.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\Delta T = 35^\circ\text{C}$ ($+25^\circ\text{C}$ hingga $+60^\circ\text{C}$): *drift* <code>INA128</code> (<code>17.5 µV</code>), *drift* <code>ISO124</code> RTI (<code>28 µV</code>), *gain drift* $R_G$ (<code>3.5 µV</code>), *non-linearity* <code>ISO124</code> (<code>1 µV</code> RTI), *noise* (<code><1 µV</code> pp).</p>
  <h4>Definisi &amp; notasi</h4><p>Verified accuracy margin: selisih aman antara batas spesifikasi sistem ($0{,}25\%$) dan total galat RSS terhitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total RSS = $\sqrt{17{,}5^2 + 28^2 + 3{,}5^2 + 1^2} \approx 33{,}2\ \mu\text{V}$ RTI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dibanding skala penuh <code>10 mV</code>, total galat RSS sebesar <code>33.2 µV</code> sama dengan <code>0.33%</code> (melampaui sedikit target <code>0.25%</code> jika tanpa kompensasi!). Jika *gain* <code>INA128</code> dinaikkan menjadi <code>400</code> ($R_G=125\ \Omega$), *drift* <code>ISO124</code> RTI menyusut ke <code>17.5 µV</code>, sehingga total RSS turun menjadi <code>25 µV</code> atau tepat <code>0.25%</code> FS — menunjukkan pentingnya iterasi desain berbasis angka! Latihan: Hitung total galat RSS jika <code>INA128</code> diganti <code>AD8421</code> (<code>0.2 µV/°C</code> max).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan *drift* internal dari *load cell* mekanis itu sendiri.</p>
  <h4>Keterkaitan</h4><p>Penerapan penuh metode optimasi Pareto Bab 13. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan target desain tercapai tanpa benar-benar menghitung ulang efek $\Delta T$ maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Validasi Prototipe di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Lima pengujian wajib sebelum revisi PCB ini disetujui untuk produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi akurasi, CMRR, keamanan isolasi, riak, dan *drift* suhu pada unit sampel pertama.</p>
  <h4>Poin bahasan</h4><p>Uji Hi-Pot <code>1500 Vrms</code> 1 menit (atau <code>2400 Vac</code> 1 detik); uji linearitas 11-titik; uji CMRR <code>50 Hz</code>/<code>60 Hz</code>; uji riak *carrier* dengan *ground spring*; uji *thermal soak* $+60^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Design Verification Test (DVT): rangkaian uji terstandar pada sampel prototipe untuk membuktikan pemenuhan seluruh spesifikasi target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap tes wajib memiliki kriteria kuantitatif lulus/gagal (mis. CMRR $\ge 100\text{ dB}$ @ <code>50 Hz</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat pengujian DVT, prototipe menunjukkan *gain* akurat <code>0.08%</code> pasca kalibrasi, riak keluaran <code><0.4 mVpp</code>, tidak ada lompatan offset saat disinari RF ponsel, dan lolos Hi-Pot dengan arus bocor <code><5 µA</code>. Latihan: Tulis tiga parameter kritis yang harus dicatat pada lembar inspeksi QA produksi.</p>
  <h4>Batas Cakupan</h4><p>Jika produk dipasarkan secara komersial, lanjutkan ke laboratorium uji EMC dan keselamatan terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prosedur uji Bab 17. Sumber: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke produksi massal tanpa pernah menjalankan uji suhu ruang panas dan Hi-Pot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar Periksa Produksi dan Peta Jalan Menuju Buku Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh kaidah kunci penguat instrumentasi & isolasi sebelum melangkah ke modul berikutnya.</p>
  <details>
  <summary><h3>A. Daftar Periksa Audit Skematik In-Amp & Penguat Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Menyaring seluruh kesalahan fatal desain sebelum layout PCB dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan *checklist* lulus/gagal untuk meninjau skematik penguat sensor presisi.</p>
  <h4>Poin bahasan</h4><p>Keberadaan jalur *bias return* DC; kesesuaian *diamond plot* (terutama *single-supply*); buffer impedansi rendah pin <code>REF</code>; toleransi $R_G$ (<code>0.1%</code> *thin-film*); filter RFI <code>Cd >= 10*Ccm</code> C0G; dua catudaya terpisah untuk isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-layout schematic gate: gerbang pemeriksaan wajib yang memverifikasi seluruh koneksi kritis sensor sebelum masuk tahap perutean papan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh komponen penentu presisi sudah menyertakan spesifikasi toleransi, *tempco*, dan jenis dielektrik pada BOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat audit skematik ditemukan bahwa pin <code>REF</code> <code>AD620B</code> masih tersambung langsung ke pembagi resistor <code>10 kΩ/10 kΩ</code> tanpa buffer, sehingga diperbaiki tepat waktu sebelum PCB dicetak. Latihan: Tinjau satu skematik lama Anda menggunakan enam poin daftar periksa ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi perangkat lunak simulasi SPICE.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 hingga Bab 16. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan nilai kapasitor tanpa keterangan dielektrik (<code>C0G</code> vs <code>X7R</code>) di skematik.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Layout PCB dan Keselamatan Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan realisasi fisik mempertahankan presisi dan rating keselamatan tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemeriksaan akhir berkas Gerber dan aturan DRC sebelum dikirim ke pabrikasi PCB.</p>
  <h4>Poin bahasan</h4><p>Pasangan input <code>+IN</code>/<code>-IN</code> simetris berdekatan; jarak <code>RG</code> <code><3 mm</code>; *decoupling* lokal <code><2 mm</code>; koridor *keep-out* isolasi di semua lapisan; verifikasi *creepage/clearance* + *slot milling*; pemisahan *chassis ground* TVS.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolation DRC sign-off: persetujuan formal bahwa tidak ada pelanggaran jarak tembaga lintas domain tegangan tinggi di seluruh lapisan PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jarak *clearance* dan *creepage* memenuhi standar aplikasi ditambah margin desain minimal <code>20%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pemeriksaan lapisan dalam (<code>L2 Ground</code>) menemukan sebuah *polygon pour* kecil masih menyelinap di bawah <code>ISO124</code> sehingga mengurangi jarak isolasi dari <code>6 mm</code> menjadi <code>1.2 mm</code>. Koreksi sebelum fabrikasi menyelamatkan satu *batch* papan dari kegagalan uji Hi-Pot. Latihan: Periksa selalu lapisan *inner* secara terpisah dalam tampilan *Gerber viewer*.</p>
  <h4>Batas Cakupan</h4><p>Pastikan catatan *board fabrication* mencantumkan persyaratan *milled slot* dan pembersihan fluks.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 10 dan Bab 15. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya meninjau lapisan atas (<code>Top Layer</code>) tanpa memeriksa lapisan daya/ground bagian dalam.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Emas Pemilihan IC Substitusi (Second-Sourcing) yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan CMRR, *gain*, atau *drift* saat mengganti komponen akibat kelangkaan stok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar parameter kompatibilitas yang wajib setara selain susunan kaki (*pin-out*).</p>
  <h4>Poin bahasan</h4><p>Konstanta rumus <code>RG</code> (<code>50 kΩ</code> <code>INA128</code> vs <code>49.4 kΩ</code> <code>AD620</code> vs <code>9.9 kΩ</code> <code>AD8421</code>); batas proteksi input (<code>±40 V</code> <code>INA128</code>); kelas grade (<code>A</code> vs <code>B</code>); *working voltage* dan jarak *creepage* paket isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Functional pin-compatibility matrix: tabel perbandingan spesifikasi kritis antara IC utama dan kandidat pengganti yang tidak terlihat dari diagram kaki semata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung ulang nilai <code>RG</code> dan *error budget* penuh untuk setiap IC substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Mengganti <code>INA128</code> (<code>50 kΩ</code>) dengan <code>AD620B</code> (<code>49.4 kΩ</code>) tetap bisa memakai papan yang sama namun membutuhkan pembaruan *gain* (<code>1.2%</code>) dan evaluasi proteksi input eksternal jika kabel berpotensi menyentuh <code>+24 V</code>. Latihan: Catat tiga parameter yang paling berbahaya jika berbeda pada IC *isolation amp* substitusi.</p>
  <h4>Batas Cakupan</h4><p>Lakukan uji sampel minimal 3 unit papan untuk setiap pergantian IC substitusi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembelajaran Bab 4 dan Bab 18. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui IC substitusi semata-mata berdasarkan kesamaan kemasan <code>SOIC-8</code>.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Pengujian Keselamatan dan Rekam Jejak Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga bukti objektif mutu desain untuk audit pelanggan dan revisi produk jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menstandarkan pencatatan data Hi-Pot, CMRR, *drift*, dan koefisien kalibrasi tiap unit.</p>
  <h4>Poin bahasan</h4><p>Format log uji berbasis nomor seri; pencatatan suhu ruang dan versi *firmware*; arsip gambar skematik dan PDF *datasheet* revisi referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Traceable calibration record: arsip digital yang mengaitkan setiap perangkat terjual dengan hasil uji akhir keselamatan dan kurva presisinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan parameter minimum: <code>S/N</code>, <code>V_zero</code>, <code>V_span</code>, <code>CMRR_60Hz</code>, <code>HiPot_leak_uA</code>, <code>Pass/Fail</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat pelanggan melaporkan *drift* pembacaan setahun kemudian, log pabrik membantu tim segera memastikan apakah unit tersebut memang memiliki *baseline* berbeda atau baru saja mengalami lonjakan tegangan lapangan. Latihan: Rancang templat CSV 8 kolom untuk mencatat hasil uji DVT unit Anda.</p>
  <h4>Batas Cakupan</h4><p>Untuk perangkat medis/otomotif, ikuti format dokumentasi ISO 13485 atau IATF 16949.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 17 Subbab F. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Membuang catatan hasil uji prototipe segera setelah desain masuk tahap produksi.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Menuju Topik Lanjutan Rumpun Elektronika Analog dan Penguat</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan penguat instrumentasi & isolasi sebagai jembatan menuju sistem akuisisi data, filter khusus, dan manajemen derau lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara Buku 14 dengan materi berikutnya dalam rumpun <code>Elektronika Analog dan Penguat</code>.</p>
  <h4>Poin bahasan</h4><p>Integrasi In-Amp dengan *switched-capacitor* / filter *anti-aliasing* (Buku 12), analisis stabilitas *feedback* (Buku 13), hingga penguatan sinyal radio/RF dan arsitektur konverter data terintegrasi di buku lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Analog front-end (AFE) mastery: penguasaan terpadu mulai dari sensor fisik, proteksi, penguatan diferensial, isolasi, stabilitas loop, hingga antarmuka ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kualitas data digital akhir selalu dibatasi oleh rantai analog paling lemah sebelum bit pertama dikonversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem akuisisi sensor industri yang memadukan filter aktif Butterworth (Buku 12), margin fasa $>55^\circ$ (Buku 13), serta <code>INA128</code> + <code>ISO124</code> terkalibrasi (Buku 14) mampu mencapai akurasi <code>0.1%</code>–<code>0.25%</code> secara andal di lingkungan pabrik penuh derau. Latihan: Identifikasi satu blok analog berikutnya yang paling ingin Anda perdalam untuk proyek Anda sendiri.</p>
  <h4>Batas Cakupan</h4><p>Materi penguatan frekuensi gelombang mikro (>100 MHz) dan desain IC CMOS dibahas di cabang/rumpun tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus Buku 12–14 pada rumpun <code>Elektronika Analog dan Penguat</code> Bidang <code>04. KELISTRIKAN</code>. Sumber: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">TI INA128 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">ADI AD620 Datasheet</a>, <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">ADI AD8421 Datasheet</a>, dan <a href="https://www.ti.com/lit/gpn/ISO124">TI ISO124 Datasheet</a>.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari teori op-amp, filter, stabilitas, dan In-Amp secara terpisah tanpa pernah mengintegrasikannya dalam satu *error budget* nyata.</p>
  </details>
</details>

<h2>Daftar Pustaka Kunci &amp; Sumber Datasheet Primer</h2>
<ol>
  <li>Texas Instruments, <em>INA12x Precision, Low-Power Instrumentation Amplifiers (INA128 / INA129 Datasheet)</em>: <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">https://www.ti.com/lit/ds/symlink/ina128.pdf</a></li>
  <li>Texas Instruments, <em>ISO124 Precision Lowest Cost Isolation Amplifier (Rev. E)</em>: <a href="https://www.ti.com/lit/gpn/ISO124">https://www.ti.com/lit/gpn/ISO124</a></li>
  <li>Analog Devices, <em>AD620 Low Cost Low Power Instrumentation Amplifier (Rev. H)</em>: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf">https://www.analog.com/media/en/technical-documentation/data-sheets/ad620.pdf</a></li>
  <li>Analog Devices, <em>AD8421 3 nV/√Hz, Low Power Instrumentation Amplifier (Rev. A)</em>: <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf">https://www.analog.com/media/en/technical-documentation/data-sheets/ad8421.pdf</a></li>
</ol>
