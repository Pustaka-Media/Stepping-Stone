<h1>Noise: Johnson, Shot, dan Flicker (1/f)</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>04. KELISTRIKAN</code> &rsaquo; Cabang <code>01. Elektronika, Semikonduktor, dan Mikroelektronika</code> &rsaquo; Rumpun <code>Elektronika Analog dan Penguat</code> &rsaquo; <code>Blueprint Buku 15.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Johnson-Nyquist noise (thermal); shot noise; flicker noise 1/f; burst/popcorn dan avalanche noise; model dua-port (e_n, i_n, R_opt); derau dioda, BJT, JFET/MOSFET, penguat satu tingkat, pasangan diferensial, op-amp, dan TIA fotodioda; noise figure (NF), suhu derau (T_e), kaskade Friis; optimasi SNR, DR, MDS, dan ENOB; teknik perisai/pentanahan/guard ring; simulasi SPICE .noise; serta pengukuran laboratorium (osiloskop 0,1-10 Hz, SA/FFT, Y-factor, dan cross-correlation). TIDAK membahas noise di digital seperti noise margin CMOS, crosstalk PCB digital, dan jitter clock (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Digital dan Sistem Logika). Demarkasi ketat dijaga terhadap buku tetangga: filter aktif dan osilator di Buku 12, stabilitas Bode di Buku 13, penguat instrumentasi dan isolasi sensor di Buku 14, serta penguat RF LNA 50 ohm, Smith Chart, dan mixer di Buku 16.</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa teknik elektro/elektronika, perancang sirkuit analog, dan insinyur pengujian yang telah memahami analisis rangkaian AC, dasar semikonduktor (dioda, BJT, MOSFET), dan op-amp dasar.</p>

<h2>Daftar Bab Buku 15</h2>
<ul>
  <li>Bab 1: Hakikat Derau Elektronik dan Statistika Stokastik Sinyal Acak (5 subbab)</li>
  <li>Bab 2: Kerapatan Daya Spektral (PSD) dan Lebar Pita Derau Ekuivalen (ENBW) (5 subbab)</li>
  <li>Bab 3: Derau Termal (Johnson-Nyquist): Fisika dan Formulasi (6 subbab)</li>
  <li>Bab 4: Derau pada Jaringan Resistor dan Komponen Reaktif (RC, RL, RLC) (5 subbab)</li>
  <li>Bab 5: Derau Tembak (Shot Noise): Diskritisasi Muatan dan Faktor Fano (6 subbab)</li>
  <li>Bab 6: Derau Flicker (1/f): Model Fisika, Hooge, dan Frekuensi Sudut (5 subbab)</li>
  <li>Bab 7: Derau Ledakan (Burst/Popcorn) dan Derau Avalanche (5 subbab)</li>
  <li>Bab 8: Kombinasi Kuadratur dan Korelasi Sumber Derau (5 subbab)</li>
  <li>Bab 9: Model Derau Dua-Port (e_n, i_n) dan Resistansi Sumber Optimal (R_opt) (5 subbab)</li>
  <li>Bab 10: Derau pada Dioda: PN, Schottky, dan Zener (6 subbab)</li>
  <li>Bab 11: Derau pada Transistor BJT dan Arus Kolektor Optimal (I_C,opt) (6 subbab)</li>
  <li>Bab 12: Derau pada Transistor JFET dan MOSFET (5 subbab)</li>
  <li>Bab 13: Derau pada Penguat Satu Tingkat (CE/CS, CB/CG, CC/CD, dan Cascode) (5 subbab)</li>
  <li>Bab 14: Derau pada Pasangan Diferensial dan Penguat Operasional (Op-Amp) (5 subbab)</li>
  <li>Bab 15: Derau pada Penguat Transimpedansi (TIA) dan Sistem Fotodioda (5 subbab)</li>
  <li>Bab 16: Noise Factor (F), Noise Figure (NF), Suhu Derau (T_e), dan Kaskade Friis (5 subbab)</li>
  <li>Bab 17: Optimasi SNR, Dynamic Range (DR), MDS, dan ENOB ADC (5 subbab)</li>
  <li>Bab 18: Teknik Desain Rangkaian Rendah Derau dan Pemilihan Komponen (5 subbab)</li>
  <li>Bab 19: Perisai (Shielding), Pentanahan (Grounding), dan Guard Ring (5 subbab)</li>
  <li>Bab 20: Simulasi Derau di SPICE (Analisis .noise di LTspice / ngspice) (5 subbab)</li>
  <li>Bab 21: Teknik Pengukuran Derau di Laboratorium (6 subbab)</li>
  <li>Bab 22: Studi Kasus Terintegrasi dan Transisi ke Penguat RF LNA (Buku 16) (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Hakikat Derau Elektronik dan Statistika Stokastik Sinyal Acak</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini membedakan derau intrinsik fisik dari interferensi eksternal, memetakan kedudukan Buku 15 terhadap buku tetangga (Buku 14 isolasi sensor, Buku 16 LNA RF, dan rumpun Elektronika Digital), serta membekali pembaca dengan statistika proses acak Gaussian.</p>
  <details>
  <summary><h3>A. Klasifikasi Derau Intrinsik vs. Interferensi Eksternal dan Peta Demarkasi Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan batas fisik derau stokastik dari gangguan deterministik agar strategi mitigasi tidak salah sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan derau termal, shot, flicker, burst, dan avalanche dari interferensi EMI/RFI serta menjelaskan batas cakupan Buku 15 dalam rumpun Elektronika Analog dan Penguat.</p>
  <h4>Poin bahasan</h4><p>Derau acak fundamental yang muncul dari gerak termal dan sifat diskrit muatan; interferensi eksternal kopling kapasitif, induktif, atau ground loop; perbedaan strategi peredaman (optimasi bias vs. perisai); demarkasi terhadap Buku 12 (filter aktif), Buku 13 (stabilitas Bode), Buku 14 (In-Amp isolasi), Buku 16 (LNA 50 ohm RF), dan rumpun digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Derau intrinsik e_n(t) bersifat stokastik dan tak terprediksi secara deterministik; interferensi v_int(t) berasal dari sumber kopling eksternal yang dapat dihilangkan dengan perisai atau penataan ulang jalur balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_tot^2 = V_noise^2 + V_int^2 bila kedua komponen tidak berkorelasi; SNR_dB = 20 log10(V_sig,rms / V_tot,rms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika sinyal sensor V_sig,rms = 1,0 mV, derau intrinsik 10 uV rms, dan hum jala-jala 50 Hz sebesar 100 uV rms, maka V_tot,rms = sqrt(10^2 + 100^2) = 100,50 uV rms sehingga SNR turun dari 40,00 dB menjadi 19,96 dB. Menghilangkan hum 50 Hz memulihkan 20,04 dB SNR tanpa mengganti op-amp. Latihan: Hitung SNR awal dan akhir jika hum dikurangi menjadi 5 uV rms.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada derau analog kontinu dan perangkat semikonduktor; noise margin CMOS, crosstalk PCB digital, dan jitter clock dibahas di rumpun Elektronika Digital dan Sistem Logika.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual seluruh bab Buku 15 dan memperjelas batas terhadap Buku 14 dan Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 1; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan op-amp sebagai sumber derau tinggi padahal kontributor dominan di laboratorium adalah interferensi jala-jala 50 Hz akibat loop massa.</p>
  </details>

  <details>
  <summary><h3>B. Variabel Acak, Nilai Rata-Rata, Varians, dan Nilai RMS Derau</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan eksak antara deviasi standar, varians, dan tegangan RMS untuk sinyal acak berata-rata nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai rata-rata, daya rata-rata, varians, dan nilai RMS dari proses derau acak stasioner.</p>
  <h4>Poin bahasan</h4><p>Fungsi kepadatan probabilitas (PDF) p(v); momen pertama (rata-rata DC); momen kedua (mean-square) dan varians sigma^2; identitas V_rms = sigma untuk derau tanpa komponen DC; interpretasi daya derau pada beban R.</p>
  <h4>Definisi &amp; notasi</h4><p>mu = E[v(t)] (V); varians sigma^2 = E[(v(t)-mu)^2] (V^2); V_rms = sqrt(E[v(t)^2]) (V); P_n = V_rms^2 / R (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proses ergodic berata-rata nol: V_rms = lim(T-&gt;inf) sqrt((1/T) integral_0^T v^2(t) dt) = sigma. Jika ada offset DC V_dc, maka V_rms,total = sqrt(V_dc^2 + sigma^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sinyal keluaran penguat memiliki offset DC 2,0 mV dan derau acak dengan deviasi standar sigma = 150 uV. Nilai RMS totalnya V_rms,total = sqrt(2000^2 + 150^2) = 2005,6 uV, sedangkan komponen AC-coupled murni tepat 150 uV rms. Latihan: Tentukan varians tegangan (dalam nV^2) dan daya derau pada beban 1 kohm untuk sigma = 45 uV.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan proses acak stasioner dalam arti luas (WSS) dan ergodic terhadap waktu; derau non-stasioner transien perangkat switching di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk kalkulasi kombinasi kuadratur Bab 8 dan analisis kerapatan daya spektral Bab 2. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 1; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan tegangan RMS secara aljabar linier alih-alih menjumlahkan varians (kuadrat) ketika menganalisis dua komponen AC tidak berkorelasi.</p>
  </details>

  <details>
  <summary><h3>C. Distribusi Gaussian dan Konversi RMS ke Peak-to-Peak (Faktor Krest)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan deviasi standar Gaussian dengan probabilitas pelampauan puncak pada tampilan osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi tegangan derau RMS menjadi tegangan puncak-ke-puncak (V_pp) menggunakan ambang probabilitas statistik yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>PDF normal/Gaussian; fungsi kesalahan erfc(x); tabel faktor pengali 3,3x (10%), 4,0x (4,55%), 6,0x (0,27%), dan 6,6x (0,1%); alasan konvensi 6,0x hingga 6,6x di datasheet op-amp.</p>
  <h4>Definisi &amp; notasi</h4><p>p(v) = (1 / (sigma*sqrt(2*pi))) * exp(-v^2 / (2*sigma^2)); k = V_pp / V_rms (faktor krest puncak-ke-puncak).</p>
  <h4>Rumus &amp; prosedur</h4><p>P(|v| &gt; n*sigma) = erfc(n / sqrt(2)). Untuk 6,6*sigma puncak-ke-puncak (plus/minus 3,3*sigma), probabilitas sampel melampaui batas adalah 0,0967% (sekitar 1 dari 1034 sampel).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Datasheet op-amp presisi mencantumkan derau pita 0,1-10 Hz sebesar 120 nVpp. Menggunakan konvensi 6,6*sigma, nilai RMS setaranya adalah 120 / 6,6 = 18,18 nV rms; memakai 6,0*sigma memberi 20,00 nV rms (perbedaan 10%). Latihan: Tentukan batas V_pp untuk 4,0*sigma dan 6,6*sigma bila V_rms = 2,5 uV.</p>
  <h4>Batas Cakupan</h4><p>Konversi k*sigma hanya berlaku untuk derau Gaussian murni; derau burst/popcorn (Bab 7) memiliki ekor distribusi berat sehingga V_pp jauh melampaui 6,6*sigma.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali saat membaca spesifikasi 0,1-10 Hz datasheet pada Bab 14 dan pengukuran osiloskop Bab 21. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 1; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim angka 6,6*V_rms sebagai batas mutlak yang tidak pernah dilampaui; secara statistik sinyal Gaussian tidak berbatas (unbounded).</p>
  </details>

  <details>
  <summary><h3>D. Fungsi Autokorelasi dan Keterkaitannya dengan Ketergantungan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ukuran matematis seberapa cepat sampel derau melupakan nilai sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan fungsi autokorelasi R_xx(tau) untuk proses stasioner dan menafsirkan bentuknya untuk derau putih versus derau tersaring pita sempit.</p>
  <h4>Poin bahasan</h4><p>Definisi R_xx(tau) = E[x(t)x(t+tau)]; sifat simetri genap dan nilai puncak pada tau = 0; fungsi delta Dirac untuk derau putih ideal; peluruhan eksponensial pada derau melalui filter RC orde-1.</p>
  <h4>Definisi &amp; notasi</h4><p>R_xx(tau) = E[x(t) * x(t + tau)] (V^2); R_xx(0) = V_rms^2; koefisien korelasi ternormalisasi rho(tau) = R_xx(tau) / R_xx(0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk derau putih tersaring low-pass RC dengan frekuensi potong f_c = 1/(2*pi*R*C): R_xx(tau) = V_rms^2 * exp(-|tau| / (R*C)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada filter RC dengan R = 10 kohm dan C = 10 nF (tau_c = 100 us, f_c = 1591,5 Hz), korelasi dua sampel berjarak tau = 50 us adalah exp(-0,5) = 0,6065; pada tau = 500 us turun menjadi exp(-5) = 0,0067. Latihan: Tentukan jarak waktu minimum agar rho(tau) &lt;= 0,05.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada proses stasioner arti luas satu variabel; korelasi silang antar-dua sumber (e_n dan i_n) dibahas mendalam pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjembatani domain waktu menuju teorema Wiener-Khinchin di Bab 2. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 1; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sampel derau berurutan setelah filter low-pass saling bebas secara statistik padahal masih berkorelasi kuat selama beberapa kali tau_c.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria Stasioneritas, Ergodisitas, dan Batas Model Gaussian dalam Praktik</h3></summary>
  <p><strong>Catatan:</strong> Menguji kapan rata-rata waktu pengukuran tunggal benar-benar mewakili ansambel statistik perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai syarat stasioneritas dan ergodisitas pada pengukuran derau elektronik serta mengenali kasus pelanggaran praktis seperti derau 1/f pada jendela sangat panjang.</p>
  <h4>Poin bahasan</h4><p>Stasioneritas ketat vs. arti luas; hipotesis ergodisitas; isu non-stasioneritas akibat drift suhu atau penuaan; waktu pengamatan minimum terhadap konstanta waktu terpanjang; implikasi pada pengukuran berfrekuensi sub-Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Stasioner WSS: E[x(t)] = konstan dan R_xx(t1, t2) = R_xx(t2 - t1). Waktu rata-rata konvergen jika tau_obs &gt;&gt; tau_korelasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidakpastian relatif estimasi varians derau putih: sigma_est / sigma_true ~ 1 / sqrt(2 * B * T_obs), dengan B adalah lebar pita dan T_obs waktu pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Mengukur derau putih pita B = 10 Hz selama T_obs = 1,0 s menghasilkan ketidakpastian relatif 1 / sqrt(20) = 22,36%. Untuk menekan ketidakpastian menjadi 5%, dibutuhkan T_obs = 1 / (2 * 10 * 0,05^2) = 20,0 s. Latihan: Hitung T_obs untuk ketidakpastian 2% pada pita 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk analisis statistik pengamatan tunggal pada rangkaian analog linear; drift DC termal di bawah 0,01 Hz dianalisis sebagai pergeseran perlahan pada Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman akurasi waktu tangkap osiloskop dan penganalisis spektrum di Bab 21. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 1; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan derau pita 0,1-10 Hz dari satu tangkapan layar 1 detik lalu mengklaim angkanya presisi hingga tiga angka penting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kerapatan Daya Spektral (PSD) dan Lebar Pita Derau Ekuivalen (ENBW)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa analisis derau dari domain waktu ke domain frekuensi melalui teorema Wiener-Khinchin, membedakan PSD satu-sisi dari dua-sisi, dan menghitung ENBW berbagai orde filter.</p>
  <details>
  <summary><h3>A. Teorema Wiener-Khinchin serta PSD Satu-Sisi dan Dua-Sisi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan autokorelasi domain waktu dengan kerapatan daya spektral domain frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi PSD dua-sisi S_xx(f) menjadi PSD satu-sisi e_n^2(f) untuk frekuensi positif serta memverifikasi satuan fisik.</p>
  <h4>Poin bahasan</h4><p>Pasangan transformasi Fourier antara R_xx(tau) dan S_xx(f); faktor 2 pada konversi dua-sisi ke satu-sisi; konvensi rekayasa analog (nV/sqrt(Hz) dan pA/sqrt(Hz)); hukum Parseval untuk daya total.</p>
  <h4>Definisi &amp; notasi</h4><p>S_xx(f) dalam V^2/Hz (dua-sisi, -inf &lt; f &lt; inf); S_1s(f) = 2*S_xx(f) untuk f &gt;= 0; kerapatan tegangan e_n(f) = sqrt(S_1s(f)) (V/sqrt(Hz)).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_rms^2 = integral_{-inf}^{inf} S_xx(f) df = integral_0^{inf} e_n^2(f) df.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika PSD dua-sisi tegangan bernilai konstan 8,28e-18 V^2/Hz, maka PSD satu-sisinya 1,656e-17 V^2/Hz sehingga e_n = sqrt(1,656e-17) = 4,07 nV/sqrt(Hz) (setara resistor 1 kohm pada 300 K). Latihan: Tentukan PSD dua-sisi dan satu-sisi dari arus derau 1,8 pA/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Seluruh bab berikutnya memakai konvensi PSD satu-sisi e_n(f) dan i_n(f) sesuai standar datasheet industri analog.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada seluruh model komponen Bab 3 hingga Bab 15. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Analog Devices (2009), Tutorial MT-047: Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor 2 saat beralih dari buku fisika (dua-sisi) ke rumus desain op-amp (satu-sisi), menyebabkan kesalahan daya derau 3 dB.</p>
  </details>

  <details>
  <summary><h3>B. Warna Spektrum Derau: Putih, Pink (1/f), dan Merah/Brown (1/f^2)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kemiringan spektrum log-log sebagai petunjuk mekanisme fisik sumber derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan spektrum derau berdasarkan eksponen frekuensi alpha pada e_n^2(f) sebanding dengan 1/f^alpha.</p>
  <h4>Poin bahasan</h4><p>Derau putih (alpha = 0, kemiringan 0 dB/dekade); derau pink/flicker (alpha = 1, daya sama per dekade, -10 dB/dekade pada kurva tegangan); derau merah/Brownian (alpha = 2, -20 dB/dekade pada kurva tegangan); implikasi energi integrasi pada frekuensi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>S_v(f) = K / f^alpha; pada skala tegangan e_n(f) = sqrt(K) / f^(alpha/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Derau putih: V_rms = e_0 * sqrt(f_H - f_L). Derau 1/f: V_rms = e_1Hz * sqrt(ln(f_H / f_L)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk derau 1/f dengan e_n(1 Hz) = 100 nV/sqrt(Hz), kontribusi RMS pada dekade 0,1-1 Hz adalah 100 * sqrt(ln 10) = 151,74 nV rms. Kontribusi dekade 1-10 Hz dan 10-100 Hz identik tepat 151,74 nV rms per dekade. Latihan: Hitung kontribusi RMS derau putih 10 nV/sqrt(Hz) pada kedua dekade 1-10 Hz dan 10-100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Kemiringan spektrum hanya berlaku dalam rentang frekuensi terukur; ekstrapolasi derau 1/f menuju f = 0 secara matematis divergen sehingga dibatasi waktu pengamatan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis derau termal (Bab 3), shot (Bab 5), dan flicker 1/f (Bab 6). Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth.</p>
  <h4>Kesalahan umum</h4><p>Mengira derau 1/f memiliki kemiringan -20 dB/dekade pada grafik e_n(f) dalam nV/sqrt(Hz); kemiringan -20 dB/dekade adalah pada grafik daya S_v(f) (V^2/Hz), sedangkan tegangan e_n(f) turun -10 dB/dekade.</p>
  </details>

  <details>
  <summary><h3>C. Definisi dan Penurunan Lebar Pita Derau Ekuivalen (ENBW)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti fungsi alih filter riil dengan filter brick-wall ideal agar integrasi derau putih menjadi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai ENBW dari magnitudo fungsi alih |H(jf)| sembarang filter analog linear.</p>
  <h4>Poin bahasan</h4><p>Definisi filter kotak (brick-wall) ekuivalen; integral daya normalisasi terhadap penguatan puncak H_0; kasus praktis penguat RC orde-1, LPF orde-2, dan BPF; hubungan ENBW terhadap frekuensi -3 dB.</p>
  <h4>Definisi &amp; notasi</h4><p>ENBW = (1 / |H_0|^2) * integral_0^{inf} |H(jf)|^2 df (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk LPF RC orde-1 dengan frekuensi potong f_c: |H(jf)|^2 = 1 / (1 + (f/f_c)^2), menghasilkan ENBW = (pi/2) * f_c = 1,5708 * f_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: LPF RC orde-1 dengan f_c = 10 kHz meloloskan derau putih setara filter kotak selebar ENBW = 1,5708 * 10 kHz = 15,71 kHz. Bila e_n = 5 nV/sqrt(Hz), tegangan keluaran derau adalah 5 * sqrt(15708) = 626,7 nV rms (bukan 500 nV rms). Latihan: Hitung ENBW untuk sistem dengan f_c = 2,5 kHz.</p>
  <h4>Batas Cakupan</h4><p>Rumus pengali ENBW hanya eksak untuk kerapatan daya derau putih yang datar di sepanjang pita lolos dan pita henti dekat.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada kalkulasi tegangan keluaran penguat Bab 14, TIA Bab 15, dan kalibrasi osiloskop Bab 21. Sumber: Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 2; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan langsung frekuensi potong -3 dB (f_c) sebagai lebar pita integrasi derau putih pada filter orde-1, sehingga mengabaikan kelebihan energi sebesar 57,1% (25,3% dalam tegangan RMS).</p>
  </details>

  <details>
  <summary><h3>D. Tabel Pengali ENBW Filter Butterworth Orde 1 hingga 4 dan Kaskade Orde-1</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan faktor koreksi praktis untuk arsitektur filter anti-aliasing dan pembatas pita penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ENBW filter Butterworth orde n serta kaskade m tingkat filter RC identik tanpa mengulang integral kompleks.</p>
  <h4>Poin bahasan</h4><p>Faktor pengali Butterworth: orde-1 = 1,571, orde-2 = 1,111, orde-3 = 1,047, orde-4 = 1,026, orde-inf = 1,000; sifat asimtotik menuju brick-wall; penurunan konstanta filter RC kaskade tak terbebani.</p>
  <h4>Definisi &amp; notasi</h4><p>ENBW_n = k_n * f_c, dengan k_n = (pi / (2*n)) / sin(pi / (2*n)) untuk Butterworth orde-n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk orde-1: k_1 = pi/2 = 1,5708; orde-2: k_2 = pi/(2*sqrt(2)) = 1,1107; orde-3: k_3 = pi/3 = 1,0472; orde-4: k_4 = 1,0262.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika derau putih e_n = 8 nV/sqrt(Hz) melewati filter Butterworth f_c = 50 kHz, orde-1 menghasilkan V_rms = 8 * sqrt(1,5708 * 50000) = 2241,9 nV rms, sedangkan orde-4 menghasilkan 8 * sqrt(1,0262 * 50000) = 1812,1 nV rms (hemat 19,2%). Latihan: Hitung pengurangan derau (dalam dB) dari orde-1 ke orde-2 pada f_c yang sama.</p>
  <h4>Batas Cakupan</h4><p>Filter Chebyshev atau Bessel memiliki faktor pengali berbeda karena riak passband dan kemiringan roll-off yang tidak identik dengan Butterworth.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke fungsi anti-aliasing pada Buku 12 dan penganggaran derau ADC Bab 17. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor 1,57 pada filter Butterworth orde-2 atau orde-4 sehingga melebih-lebihkan prediksi derau total.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi PSD Melalui Fungsi Alih Penguat dan Estimasi Integrasi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi spektrum campuran (1/f + putih) dan filter non-standar dengan integrasi numerik trapesium atau Simpson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau RMS keluaran dari kurva e_n(f) sembarang dan respons frekuensi |H(jf)| menggunakan pembagian pita logaritmik.</p>
  <h4>Poin bahasan</h4><p>Pembagian integral menjadi wilayah 1/f dan wilayah putih; kombinasi kuadratur hasil tiap pita; prosedur integrasi numerik log-spaced di Python/SPICE; penanganan pita potong bawah f_L dan atas f_H.</p>
  <h4>Definisi &amp; notasi</h4><p>V_no,rms = sqrt( integral_{f_L}^{f_H} e_ni^2(f) * |H(jf)|^2 df ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode numerik pada kisi logaritmik f_k: V_no^2 ~ sum (0,5 * (S_k + S_{k+1}) * (f_{k+1} - f_k)) dengan S_k = e_ni^2(f_k) * |H(jf_k)|^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat penguatan G = 100 dengan derau masukan putih 4 nV/sqrt(Hz) dan sudut 1/f f_nc = 20 Hz dioperasikan pada pita 0,1 Hz hingga 1 kHz (ENBW = 1,571 kHz). Kontribusi 1/f: 4*sqrt(20*ln(10000)) = 54,27 nV rms; putih: 4*sqrt(1571) = 158,54 nV rms; RTI total = sqrt(54,27^2+158,54^2) = 167,57 nV rms; keluaran = 16,76 uV rms. Latihan: Ulangi jika f_H turun menjadi 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada penguat linear tak jenuh; integrasi numerik di atas 10x f_c tetap diperlukan jika ada nol frekuensi tinggi pada respons op-amp.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur standar simulasi .noise Bab 20 dan verifikasi datasheet Bab 14. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 3; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rentang kisi linear (bukan logaritmik) saat mengintegrasikan derau 1/f dari 0,1 Hz ke 100 kHz sehingga melewatkan seluruh kontribusi pita rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Derau Termal (Johnson-Nyquist): Fisika dan Formulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme fisika derau termal pada konduktor setimbang termodinamika, penurunan batas kuantum Planck, parameter praktis 4kTR, dan ketergantungan terhadap jenis material resistor.</p>
  <details>
  <summary><h3>A. Asal Fisika Gerak Termal Elektron dan Sejarah Eksperimen Johnson-Nyquist (1928)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri bagaimana fluktuasi Brown pembawa muatan menghasilkan tegangan acak di ujung resistor tanpa arus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme fisik derau termal serta hubungan teorema fluktuasi-disipasi antara resistansi R dan suhu mutlak T.</p>
  <h4>Poin bahasan</h4><p>Eksperimen J. B. Johnson (1928) di Bell Labs; penurunan termodinamika saluran transmisi oleh H. Nyquist (1928); ketergantungan terhadap suhu T dan bagian riil impedansi Re(Z); kebebasan terhadap tegangan/arus DC dalam batas kesetimbangan.</p>
  <h4>Definisi &amp; notasi</h4><p>k_B = 1,380649e-23 J/K (konstanta Boltzmann); T dalam Kelvin (T_K = T_C + 273,15); R dalam ohm.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_v(f) = 4 * k_B * T * R (V^2/Hz); e_t = sqrt(4 * k_B * T * R) (V/sqrt(Hz)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada suhu ruang standar T = 290 K (16,85 C), 4*k_B*T = 1,6016e-20 J. Resistor R = 1 kohm menghasilkan e_t = 4,002 nV/sqrt(Hz). Pada T = 300 K (26,85 C), 4*k_B*T = 1,6568e-20 J sehingga R = 1 kohm memberi 4,070 nV/sqrt(Hz). Latihan: Hitung e_t untuk R = 10 kohm pada T = 300 K.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada komponen resistif dalam kesetimbangan termal dan frekuensi f &lt;&lt; k_B*T/h (~6,25 THz pada 300 K).</p>
  <h4>Keterkaitan</h4><p>Landasan bagi analisis jaringan resistor Bab 4 dan definisi NF Bab 16. Sumber: Johnson (1928) &amp; Nyquist (1928), Physical Review 32, 97-113; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira resistor berpresisi lebih mahal atau berdaya lebih besar otomatis memiliki derau termal Johnson lebih rendah pada nilai R dan T yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Model Sumber Ekuivalen Thevenin vs. Norton dan Daya Derau Tersedia</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi transformasi sumber tegangan seri dan sumber arus paralel untuk derau termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah model Thevenin e_t menjadi Norton i_t serta menghitung daya derau maksimum yang dapat disalurkan ke beban sepadan.</p>
  <h4>Poin bahasan</h4><p>Sumber tegangan seri e_t dengan resistor tanpa derau R; sumber arus paralel i_t dengan konduktansi G = 1/R; kondisi penyesuaian impedansi R_L = R; konsep daya derau tersedia k_B*T*B yang bebas dari nilai R.</p>
  <h4>Definisi &amp; notasi</h4><p>i_t = e_t / R = sqrt(4 * k_B * T / R) = sqrt(4 * k_B * T * G) (A/sqrt(Hz)). Daya tersedia: P_av = e_t^2 / (4*R) = k_B * T * B (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada T = 290 K dan B = 1 Hz: P_av = 4,004e-21 W (-173,98 dBm/Hz). Pada T = 300 K: P_av = 4,142e-21 W (-173,83 dBm/Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk R = 50 ohm pada T = 290 K, e_t = sqrt(4 * 1,380649e-23 * 290 * 50) = 0,8949 nV/sqrt(Hz) dan i_t = 17,90 pA/sqrt(Hz). Daya derau tersedia pada lebar pita 1 MHz adalah P_av = 4,004e-15 W = -113,98 dBm. Latihan: Verifikasi P_av tidak berubah saat R diganti menjadi 300 ohm.</p>
  <h4>Batas Cakupan</h4><p>Konsep daya tersedia -174 dBm/Hz mengasumsikan suhu referensi standar IEEE T_0 = 290 K dan beban resistif sepadan sempurna.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan definisi Noise Factor F dan Noise Figure NF pada Bab 16 serta penyesuaian impedansi LNA Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan dua sumber sekaligus (seri e_t dan paralel i_t) pada satu resistor sehingga menghitung ganda daya derau termal.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi Kuantum Nyquist pada Frekuensi Terahertz dan Suhu Kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas keabsahan aproksimasi klasik Rayleigh-Jeans pada energi foton h*f yang sebanding dengan k_B*T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor koreksi kuantum pada kerapatan spektral derau termal untuk kondisi kriogenik atau frekuensi sub-milimeter.</p>
  <h4>Poin bahasan</h4><p>Rumus lengkap Nyquist dengan distribusi Bose-Einstein; parameter tak berdimensi x = (h*f) / (k_B*T); ekspansi Taylor saat x &lt;&lt; 1; frekuensi sudut kuantum pada 300 K dan 4,2 K.</p>
  <h4>Definisi &amp; notasi</h4><p>h = 6,62607015e-34 J*s (konstanta Planck); S_v(f) = 4*R * (h*f) / (exp(h*f/(k_B*T)) - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor koreksi K_q(f,T) = x / (exp(x) - 1). Pada x = 0,01, K_q = 0,9950 (-0,5%); pada x = 1, K_q = 0,5820.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada suhu kriogenik helium cair T = 4,2 K, rasio x = 1 terjadi pada f = k_B*T/h = 87,5 GHz; pada 10 GHz (x = 0,1143), faktor koreksi adalah K_q = 0,9439 (-5,61%). Pada suhu ruang 300 K dan f = 100 GHz, x = 0,0160 sehingga K_q = 0,9920 (error klasik &lt; 0,8%). Latihan: Hitung f saat x = 0,1 pada T = 77 K (nitrogen cair).</p>
  <h4>Batas Cakupan</h4><p>Batas termal ini tidak memasukkan suku energi titik-nol kuantum (0,5*h*f) yang dibahas pada fisika kuantum lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mempertegas batas model klasik pada seluruh rangkaian analog di bawah 100 GHz. Sumber: Johnson (1928) &amp; Nyquist (1928), Physical Review 32, 97-113; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira derau termal tetap datar sampai tak terhingga sehingga energi total resistor menjadi tak hingga (bencana ultraviolet klasik).</p>
  </details>

  <details>
  <summary><h3>D. Tabel Cepat Nilai Derau Termal Resistor (1 ohm hingga 10 Mohm) dan Pengaruh Suhu</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi numerik aturan jempol 1 kohm = 4 nV/sqrt(Hz) untuk evaluasi rangkaian cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi cepat tegangan derau termal resistor berdasarkan hukum akar kuadrat dan skala suhu absolut.</p>
  <h4>Poin bahasan</h4><p>Aturan jempol T = 300 K: 1 kohm ~ 4,07 nV/sqrt(Hz); penskalaan 100x resistansi menaikkan e_t sebesar 10x (+20 dB); tabel nilai standar E12/E24 dari 10 ohm sampai 10 Mohm; dampak kenaikan suhu operasi dari 25 C ke 125 C.</p>
  <h4>Definisi &amp; notasi</h4><p>e_t(R2) = e_t(R1) * sqrt(R2/R1); e_t(T2) = e_t(T1) * sqrt(T2_K / T1_K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada T = 300 K: R = 10 ohm -&gt; 0,407 nV/sqrt(Hz); 100 ohm -&gt; 1,287; 1 kohm -&gt; 4,070; 10 kohm -&gt; 12,87; 100 kohm -&gt; 40,70; 1 Mohm -&gt; 128,7; 10 Mohm -&gt; 407,0 nV/sqrt(Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memanaskan resistor 10 kohm dari 25 C (298,15 K) ke 125 C (398,15 K) menaikkan e_t sebesar faktor sqrt(398,15/298,15) = 1,1556 (+1,26 dB), yakni dari 12,83 nV/sqrt(Hz) menjadi 14,83 nV/sqrt(Hz). Latihan: Hitung e_t resistor 4,7 kohm pada 85 C.</p>
  <h4>Batas Cakupan</h4><p>Rumus murni mengasumsikan nilai resistansi R konstan terhadap suhu (TCR = 0) dan tanpa derau arus lebih.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat estimasi awal cepat sebelum melakukan simulasi .noise Bab 20. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 1; Analog Devices (2009), Tutorial MT-047: Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu derajat Celcius dalam rasio sqrt(T2/T1) alih-alih Kelvin, menghasilkan galat besar.</p>
  </details>

  <details>
  <summary><h3>E. Derau Lebih (Excess Noise) pada Resistor Nyata: Carbon Comp, Thick Film, Thin Film, Metal Foil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa resistor nyata di bawah bias DC menghasilkan derau 1/f tambahan melampaui batas Johnson-Nyquist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknologi resistor berdasarkan Indeks Derau (Noise Index, NI) dalam uV/V per dekade dan tegangan DC melintasinya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme kontak butir pada carbon composition dan thick film; struktur seragam metal film, thin film, dan foil; definisi Noise Index NI (dB) sesuai standar MIL-STD-202 Method 308; perhitungan tegangan derau lebih dalam satu dekade.</p>
  <h4>Definisi &amp; notasi</h4><p>NI = 20 * log10(V_ex,rms / V_dc) (dB), dengan V_ex,rms dalam mikrovolt dan V_dc dalam volt untuk pita 1 dekade frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ex,rms = V_dc * 10^(NI/20) * sqrt(ln(f_H/f_L) / ln(10)) (satuan uV rms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Resistor 10 kohm diberi tegangan DC 5,0 V pada dekade 10-100 Hz. Jika dipakai thick film (NI = -10 dB), V_ex = 5 * 0,3162 = 1,581 uV rms (jauh di atas derau termal pita itu ~0,122 uV rms!). Jika diganti thin film / metal foil (NI = -40 dB), V_ex turun menjadi 0,050 uV rms. Latihan: Hitung total derau RMS (termal + excess) untuk kedua resistor pada pita 10-100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Nilai NI spesifik sangat bergantung pada nilai resistansi, ukuran paket (misalnya 0402 vs 1206), dan manufaktur; verifikasi dengan datasheet aktual wajib sebelum produksi.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada pemilihan resistor umpan balik dan pembagi tegangan rendah derau di Bab 18. Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor thick film 0402 di jalur tegangan bias tinggi pada penguat 1/f presisi tanpa memeriksa spesifikasi current noise index.</p>
  </details>

  <details>
  <summary><h3>F. Batas Termal Kritis: Impedansi Sumber R_s dan Konsekuensi bagi Penguat Depan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa derau termal impedansi sumber merupakan lantai dasar mutlak yang tidak dapat diturunkan oleh penguat terbaik sekalipun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas minimum tegangan derau yang tak terelakkan pada terminal masukan penguat untuk sensor berimpedansi tinggi.</p>
  <h4>Poin bahasan</h4><p>Batas e_s = sqrt(4*k_B*T*R_s) untuk sensor jembatan, mikrofon kondensor, fotodioda, dan elektrode biopotensial; perbandingan derau penguat e_n terhadap e_s; kriteria dominansi derau sumber (e_n &lt;= e_s/3).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dominansi derau sumber: e_tot = e_s * sqrt(1 + (e_n/e_s)^2). Bila e_n = e_s/3, kenaikan derau total hanya sqrt(1 + 1/9) = 1,054 (+5,4%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penalti derau &lt;= 0,5 dB (faktor 1,059), disyaratkan e_n &lt;= 0,35 * e_s (dan i_n * R_s &lt;= 0,35 * e_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor pH atau elektrode berimpedansi 100 kohm pada 300 K memiliki derau termal e_s = 40,70 nV/sqrt(Hz). Memilih op-amp ultra-low e_n = 1 nV/sqrt(Hz) (biasanya BJT dengan i_n besar!) justru buruk; op-amp JFET dengan e_n = 8 nV/sqrt(Hz) hanya menambah derau menjadi 41,48 nV/sqrt(Hz) (+0,16 dB). Latihan: Tentukan batas maksimum i_n agar i_n*R_s &lt;= 0,35*e_s pada R_s = 100 kohm.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini mengasumsikan sumber murni resistif tanpa bagian reaktif; sumber kapasitif dianalisis pada Bab 4 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar alami pemilihan penguat berbasis R_opt pada Bab 9. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 3; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Mengejar spesifikasi e_n terkecil di katalog untuk sensor berimpedansi ratusan kiloohm tanpa mempedulikan produk i_n * R_s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Derau pada Jaringan Resistor dan Komponen Reaktif (RC, RL, RLC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas derau termal ke jaringan pasif kombinasi, menunjukkan bahwa komponen reaktif ideal bebas derau namun membentuk spektrum melalui fungsi alih, serta menurunkan identitas fundamental kT/C.</p>
  <details>
  <summary><h3>A. Kombinasi Resistor Seri, Paralel, dan Teorema Resistansi Ekuivalen Thevenin</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kombinasi pasif resistor pada suhu seragam menghasilkan derau termal tepat sama dengan resistansi ekuivalennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau termal total pada jaringan resistor seri, paralel, dan pembagi tegangan pada suhu yang sama maupun berbeda.</p>
  <h4>Poin bahasan</h4><p>Hukum superposisi varians pada rangkaian seri (R1 + R2) dan paralel (R1 || R2); pembuktian teorema Thevenin termal; jebakan suhu tidak seragam (misalnya beban kriogenik dan resistor ruang); penurunan SNR pembagi tegangan resistif.</p>
  <h4>Definisi &amp; notasi</h4><p>Seri suhu sama: e_eq = sqrt(4*k_B*T*(R1+R2)). Paralel suhu sama: e_eq = sqrt(4*k_B*T*(R1||R2)). Suhu berbeda seri: e_eq = sqrt(4*k_B*(T1*R1 + T2*R2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagi tegangan R1 (atas) dan R2 (bawah): e_o = sqrt(4*k_B*T*(R1 || R2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua resistor R1 = 10 kohm dan R2 = 10 kohm dipasang paralel pada 300 K; resistansi ekuivalen R_p = 5 kohm memberi e_o = sqrt(4*k_B*300*5000) = 9,10 nV/sqrt(Hz). Jika R1 berada pada 300 K dan R2 didinginkan ke 77 K dalam rangkaian seri, e_eq = sqrt(4*k_B*(300*10k + 77*10k)) = 14,43 nV/sqrt(Hz) (bukan 18,20 nV/sqrt(Hz)). Latihan: Hitung e_o pembagi tegangan 9 kohm dan 1 kohm pada 300 K.</p>
  <h4>Batas Cakupan</h4><p>Penerapan teorema Thevenin sederhana menuntut seluruh komponen berada dalam kesetimbangan termal suhu seragam T.</p>
  <h4>Keterkaitan</h4><p>Dipakai saat menghitung resistansi sumber efektif pada penguat inverting/non-inverting Bab 14. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan derau paralel secara kuadratur langsung e1^2 + e2^2 tanpa mengalikan fungsi pembagi tegangan masing-masing.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Fundamental Derau kT/C pada Rangkaian RC Orde-1</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa kapasitas C membatasi tegangan derau total menjadi k_B*T/C tanpa bergantung pada nilai resistor R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tegangan RMS derau terintegrasi pada kapasitor C melalui resistansi R dan memverifikasi kebebasannya terhadap R.</p>
  <h4>Poin bahasan</h4><p>Integral kerapatan daya spektral e_t^2(f) * |H_RC(jf)|^2 dari 0 hingga tak terhingga; pembatalan aljabar antara 4*k_B*T*R dan ENBW = 1/(4*R*C); interpretasi teorema ekipartisi energi 0,5*C*V^2 = 0,5*k_B*T.</p>
  <h4>Definisi &amp; notasi</h4><p>V_n,rms^2 = integral_0^{inf} (4*k_B*T*R) / (1 + (2*pi*f*R*C)^2) df = (4*k_B*T*R) * (1/(4*R*C)) = k_B*T / C.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_n,rms = sqrt(k_B * T / C) (V rms), bebas dari nilai R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kapasitor C = 10 pF pada T = 300 K memiliki derau kT/C sebesar V_n,rms = sqrt(4,142e-21 / 1e-11) = 20,35 uV rms. Untuk menekan derau kT/C menjadi di bawah 2 uV rms (misalnya syarat sampel-dan-tahan ADC 16-bit), diperlukan C &gt;= k_B*T / (2e-6)^2 = 1,035 nF. Latihan: Hitung derau kT/C untuk C = 100 fF dan C = 1 nF pada 300 K.</p>
  <h4>Batas Cakupan</h4><p>Hasil kT/C mengasumsikan lebar pita sistem tidak dibatasi oleh kutub lain di bawah 1/(2*pi*R*C) dan hanya ada satu resistor termal dominan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar anggaran derau filter pasif dan tahap sampling ADC di Bab 17. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan nilai R akan memperkecil derau total kapasitor C; R mempersempit ENBW sebesar 1/R namun menaikkan PSD sebesar R sehingga saling meniadakan.</p>
  </details>

  <details>
  <summary><h3>C. Derau Termal pada Jaringan RL dan Resonansi RLC (Seri dan Paralel)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana induktor ideal dan kapasitor ideal tidak membangkitkan derau namun membentuk puncak spektral tajam di sekitar frekuensi resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau total terintegrasi pada rangkaian RLC paralel (tangki) dan menjelaskan prinsip energi ekipartisi 0,5*L*I^2 = 0,5*k_B*T.</p>
  <h4>Poin bahasan</h4><p>Induktor ideal bebas derau dengan resistansi belitan ESR R_w; energi tersimpan pada kapasitor (kT/C) dan induktor (kT/L); kerapatan derau puncak pada f_0 = 1/(2*pi*sqrt(LC)) yang ditentukan oleh R_p = Q*omega_0*L; ketidaktergantungan V_rms total terhadap faktor Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Tangki RLC paralel: V_n,rms = sqrt(k_B * T / C); RLC seri arus derau: I_n,rms = sqrt(k_B * T / L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi resonansi f_0, bagian reaktif saling meniadakan sehingga S_v(f_0) = 4 * k_B * T * R_p, dengan ENBW = pi*f_0 / (2*Q) = 1/(4*R_p*C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tangki RLC paralel dengan L = 1 uH, C = 100 pF (f_0 = 15,92 MHz), dan R_p = 1 kohm (Q = 10) pada T = 300 K menghasilkan kerapatan derau puncak 4,07 nV/sqrt(Hz) dengan ENBW = 2,50 MHz. Tegangan total terintegrasi: V_n,rms = 4,07e-9 * sqrt(2,50e6) = 6,435 uV rms, tepat sama dengan sqrt(k_B*300/100e-12) = 6,436 uV rms! Latihan: Hitung I_n,rms pada RLC seri untuk L = 10 uH pada 300 K.</p>
  <h4>Batas Cakupan</h4><p>Komponen reaktif nyata memiliki kerugian dielektrik (tan delta) dan efek kulit (skin effect) yang menaikkan Re(Z(f)) pada frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi resonansi derau masukan penguat RF pada Buku 16 dan filter LC pasif. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitor atau induktor lossless ikut menyumbangkan daya derau termal sendiri di atas batas kT/C dan kT/L.</p>
  </details>

  <details>
  <summary><h3>D. Impedansi Kompleks Umum Z(f) = R(f) + jX(f) dan Hukum Nyquist Tergeneralisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengeneralisasikan rumus derau termal ke jaringan impedansi dua-terminal sembarang yang bergantung frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum Nyquist pada bagian riil impedansi Re[Z(jf)] atau bagian riil admitansi Re[Y(jf)] untuk menghitung PSD derau.</p>
  <h4>Poin bahasan</h4><p>Hanya bagian disipatif Re[Z(jf)] yang menghasilkan derau termal; bagian imajiner X(f) tidak membangkitkan derau; kasus paralel R||C di mana Re[Z(jf)] = R / (1 + (omega*R*C)^2); kasus seri R+L/C.</p>
  <h4>Definisi &amp; notasi</h4><p>S_v(f) = 4 * k_B * T * Re[Z(jf)] (V^2/Hz); S_i(f) = 4 * k_B * T * Re[Y(jf)] (A^2/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jaringan R paralel C: Z(jf) = R / (1 + j*omega*R*C), maka Re[Z(jf)] = R / (1 + (omega*R*C)^2), identik dengan hasil filter RC pada Subbab B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian seri R = 100 ohm dengan kapasitor C = 1 uF pada frekuensi f = 1 kHz (X_C = -159,15 ohm) tetap memiliki Re[Z] = 100 ohm sehingga e_t = 1,287 nV/sqrt(Hz) (bukan dihitung dari |Z| = 188,0 ohm). Latihan: Hitung Re[Z] dan e_t pada f = 10 kHz untuk R = 1 kohm paralel C = 10 nF.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk jaringan linear pasif tanpa sumber daya internal atau devais semikonduktor aktif terbias DC.</p>
  <h4>Keterkaitan</h4><p>Dipakai saat menganalisis derau sensor piezoelektrik dan antena loop pasif di Bab 15 dan Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan magnitudo impedansi |Z(jf)| ke dalam sqrt(4*k_B*T*|Z|) alih-alih bagian riil Re[Z(jf)].</p>
  </details>

  <details>
  <summary><h3>E. Efek Kerugian Dielektrik Kapasitor (ESR dan tan delta) serta Derau Termal Mikrofonik</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti sumber derau non-ideal kapasitor keramik kelas 2 (X7R/Y5V) pada jalur sinyal analog impedansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis dielektrik kapasitor (C0G/NP0, film polypropylene, vs. X7R) berdasarkan kerugian dielektrik dan sifat piezoelektrik.</p>
  <h4>Poin bahasan</h4><p>Resistansi seri ekuivalen ESR = tan(delta) / (2*pi*f*C); kontribusi derau termal ESR terhadap rangkaian arus besar; efek piezoelektrik/mikrofonik pada kapasitor keramik X7R terhadap getaran mekanis; kebocoran DC kapasitor elektrolit.</p>
  <h4>Definisi &amp; notasi</h4><p>ESR(f) = D / (2*pi*f*C), dengan D = tan(delta) adalah faktor disipasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>e_ESR(f) = sqrt(4 * k_B * T * ESR(f)). Pada C = 10 nF, f = 1 kHz: untuk C0G (D ~ 0,0005), ESR = 7,96 ohm; untuk X7R (D ~ 0,025), ESR = 397,9 ohm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada C = 10 nF dan f = 1 kHz pada 300 K, derau termal ESR untuk C0G adalah sqrt(4*k_B*300*7,96) = 0,363 nV/sqrt(Hz), sedangkan X7R mencapai 2,567 nV/sqrt(Hz) (7,1x lebih tinggi atau +17,0 dB). Latihan: Hitung ESR dan e_ESR pada f = 100 Hz untuk C0G 100 nF.</p>
  <h4>Batas Cakupan</h4><p>Efek mikrofonik mekanis tidak termasuk derau termal murni tetapi muncul sebagai lonjakan voltase nyata pada jalur penguat sensitivitas tinggi.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan pemilihan komponen pasif di Bab 18. Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor keramik X7R di jalur input penguat tegangan tinggi atau integrator TIA yang rentan terhadap getaran papan PCB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Derau Tembak (Shot Noise): Diskritisasi Muatan dan Faktor Fano</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat kuantum arus listrik yang terdiri atas elektron diskrit, penurunan rumus Schottky 2qI, hubungan statistik Poisson, dan modifikasi sub-Poisson oleh faktor Fano.</p>
  <details>
  <summary><h3>A. Asal Fisika Diskritisasi Muatan dan Penurunan Rumus Schottky (1918)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa aliran arus DC melewati penghalang potensial memunculkan fluktuasi acak meskipun suhu diturunkan mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kerapatan daya spektral arus derau shot i_sh = sqrt(2*q*I_dc) dan membedakan syarat kemunculannya dari derau termal.</p>
  <h4>Poin bahasan</h4><p>Fluktuasi emisi termionik Walter Schottky (1918); syarat melewati penghalang potensial (dioda, BJT, fotodioda) secara bebas; mengapa kawat logam biasa tidak memiliki shot noise penuh; independensi terhadap suhu T secara eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>q = 1,602176634e-19 C (muatan elementer); I_dc adalah arus searah rata-rata (A); i_sh dalam A/sqrt(Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_i(f) = 2 * q * I_dc (A^2/Hz); i_sh = sqrt(2 * q * I_dc) (A/sqrt(Hz)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk arus dioda I_dc = 1,0 mA, i_sh = sqrt(2 * 1,6022e-19 * 1e-3) = 17,90 pA/sqrt(Hz). Jika arus diperkecil menjadi 1,0 uA, i_sh = 0,5661 pA/sqrt(Hz); pada arus gelap fotodioda 10 nA, i_sh = 56,61 fA/sqrt(Hz). Latihan: Hitung arus DC yang menghasilkan shot noise tepat 1,0 pA/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Rumus 2*q*I_dc berlaku untuk peristiwa lintas penghalang independen (Poisson) pada frekuensi jauh di bawah kebalikan waktu transit pembawa (1/tau_tr).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada model derau dioda (Bab 10), BJT (Bab 11), dan fotodioda TIA (Bab 15). Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan sumber shot noise penuh 2*q*I_dc pada resistor logam murni yang mengalirkan arus DC padahal tidak ada penghalang potensial diskrit.</p>
  </details>

  <details>
  <summary><h3>B. Statistik Poisson dan Hubungan terhadap Jumlah Elektron per Jendela Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derau shot melalui pendekatan pencacahan partikel dalam sensor optik dan detektor radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rasio sinyal terhadap derau (SNR) Poisson dengan jumlah rata-rata foton atau elektron N yang terdeteksi.</p>
  <h4>Poin bahasan</h4><p>Distribusi Poisson P(k; N); sifat varians sama dengan rata-rata (sigma_N^2 = N); batas shot-noise-limited pada deteksi optik; penskalaan SNR sebanding dengan sqrt(N) atau sqrt(I_dc).</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata N = I_dc * T_int / q; deviasi standar jumlah elektron sigma_N = sqrt(N); arus RMS setara I_sh = sigma_N * q / T_int.</p>
  <h4>Rumus &amp; prosedur</h4><p>SNR_shot = N / sqrt(N) = sqrt(N) = sqrt(I_dc / (2 * q * B)) dalam domain frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor fotodioda mengumpulkan N = 10.000 elektron selama waktu integrasi T_int = 1 ms (arus rata-rata I = 1,602 pA). Deviasi standar Poisson adalah sqrt(10.000) = 100 elektron sehingga SNR = 100 (40,0 dB). Untuk mencapai SNR = 60 dB (rasio 1.000), dibutuhkan N = 1.000.000 elektron (+100x daya sinyal). Latihan: Tentukan N minimum agar SNR_shot &gt;= 50 dB.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan derau latar belakang gelap (dark current) dan derau pembacaan (read noise) penguat depan yang dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika detektor ke optimasi SNR dan dynamic range di Bab 17. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan menaikkan daya optik 2x lipat akan menaikkan SNR shot-noise-limited sebesar +6 dB; kenyataannya hanya naik +3 dB karena derau juga naik faktor sqrt(2).</p>
  </details>

  <details>
  <summary><h3>C. Hubungan Derau Termal dan Shot Noise pada Sambungan PN (r_d = V_T / I_D)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsistensi termodinamika antara derau termal 4kT/r_d dan shot noise 2qI_D pada dioda terbias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa impedansi diferensial r_d = V_T / I_D menghasilkan kesetaraan matematis 2*q*I_D = 2*k_B*T / r_d pada bias maju.</p>
  <h4>Poin bahasan</h4><p>Persamaan Shockley I_D = I_s * (exp(V_D/V_T) - 1); penurunan tegangan termal V_T = k_B*T/q (~25,85 mV pada 300 K); penjumlahan dua arus balik dan maju pada bias nol menghasilkan tepat 4*k_B*T/r_d0 (bukan 2x lebih kecil!).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada V_D = 0: I_maju = I_s dan I_balik = I_s, sehingga S_i(0) = 2*q*(I_s + I_s) = 4*q*I_s = 4*k_B*T / r_d0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada bias maju V_D &gt;&gt; V_T: I_balik diabaikan, sehingga S_i = 2*q*I_D = 2*k_B*T / r_d (setengah dari nilai termal resistor biasa bernilai r_d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dioda silikon ideal pada T = 300 K (V_T = 25,852 mV) diberi bias maju I_D = 1,0 mA sehingga r_d = 25,852 ohm. Shot noise dioda adalah i_sh = sqrt(2*q*1e-3) = 17,90 pA/sqrt(Hz). Sebagai pembanding, resistor murni 25,852 ohm pada 300 K memiliki derau termal sqrt(4*k_B*300/25,852) = 25,31 pA/sqrt(Hz) (tepat sqrt(2) kali lebih besar). Latihan: Verifikasi kesetaraan pada I_D = 100 uA.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada faktor idealitas dioda n = 1; pada n &gt; 1 akibat rekombinasi, relasi r_d = n*V_T/I_D menggeser koefisien.</p>
  <h4>Keterkaitan</h4><p>Kunci pemahaman derau basis/kolektor BJT (Bab 11) dan dioda Schottky/PN (Bab 10). Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan resistansi diferensial r_e = V_T/I_C pada BJT seolah-olah membangkitkan derau termal penuh 4*k_B*T/r_e sekaligus menambahkan shot noise 2*q*I_C.</p>
  </details>

  <details>
  <summary><h3>D. Faktor Fano (F &lt; 1 dan F &gt; 1): Penekanan Sub-Poisson dan Multiplikasi Super-Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyimpangan dari proses Poisson ideal akibat korelasi ruang muatan atau proses multiplikasi longsoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan faktor Fano F untuk menyesuaikan kerapatan spektral shot noise pada struktur mesoskopik, tabung ruang muatan, atau APD.</p>
  <h4>Poin bahasan</h4><p>Definisi F = S_i / (2*q*I_dc); penekanan sub-Poisson (F &lt; 1) oleh prinsip eksklusi Pauli dan ruang muatan; peningkatan super-Poisson (F &gt; 1) pada penggandaan avalans fotodioda APD (excess noise factor); nilai F = 1 pada Poisson ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>S_i(f) = 2 * q * I_dc * F; dengan F = varians / rata-rata jumlah pembawa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada fotodioda longsoran (APD) dengan gain M: S_i = 2 * q * I_p * M^2 * F_ex(M), dengan F_ex ~ k_eff*M + (1 - k_eff)*(2 - 1/M).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Detektor APD silikon memiliki k_eff = 0,02 dan gain M = 100. Faktor derau lebih F_ex = 0,02*100 + 0,98*(2 - 0,01) = 2,00 + 1,95 = 3,95 (5,97 dB). Untuk arus foto primer I_p = 10 nA, i_sh keluaran menjadi sqrt(2*q*1e-8*100^2*3,95) = 11,25 pA/sqrt(Hz). Latihan: Hitung F_ex untuk M = 50.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan faktor Fano kuantum mesoskopik dibatasi pada konsep pengali F praktis bagi perancang rangkaian semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke derau dioda avalanche Bab 7 dan fotodioda sensitivitas tinggi Bab 15. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua fenomena arus melewati sambungan selalu memiliki faktor Fano tepat 1,0 termasuk pada fotodioda APD atau tabung vakum ruang-muatan.</p>
  </details>

  <details>
  <summary><h3>E. Efek Waktu Transit Pembawa (Roll-Off Shot Noise Frekuensi Tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa derau shot tidak benar-benar putih sampai frekuensi tak terhingga karena waktu lintasan elektron melintasi daerah deplesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi mulai terjadinya pelemahan spektrum shot noise akibat waktu transit finite tau_tr.</p>
  <h4>Poin bahasan</h4><p>Denyut arus berdurasi hingga tau_tr alih-alih fungsi delta Dirac ideal; transformasi Fourier pulsa segitiga/persegi memberikan faktor sinc^2(pi*f*tau_tr); frekuensi potong tipikal pada dioda modern (GHz).</p>
  <h4>Definisi &amp; notasi</h4><p>S_i(f) = 2 * q * I_dc * (sin(pi * f * tau_tr) / (pi * f * tau_tr))^2 (untuk pulsa seragam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelemahan -3 dB terjadi di sekitar f ~ 0,443 / tau_tr. Untuk tau_tr = 10 ps, f_{-3dB} ~ 44,3 GHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dioda lambat dengan waktu transit tau_tr = 5 ns mengalami pelemahan shot noise -3 dB pada f ~ 0,443 / 5e-9 = 88,6 MHz. Pada f = 100 MHz, pi*f*tau_tr = 1,571 rad sehingga sinc^2 = (2/pi)^2 = 0,4053 (-3,92 dB). Latihan: Hitung frekuensi -3 dB jika tau_tr = 500 ps.</p>
  <h4>Batas Cakupan</h4><p>Pada penguat analog audio dan instrumentasi di bawah 10 MHz, roll-off waktu transit dapat diabaikan sepenuhnya.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas putih shot noise saat memasuki domain RF Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek waktu transit pada dioda PIN area besar berkapasitansi tinggi yang dipakai di atas puluhan MHz.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan Langsung Derau Termal vs. Shot Noise pada Berbagai Skala Arus Bias</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta keputusan kapan shot noise mendominasi derau termal dalam rangkaian sensor dan bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang arus bias I_c atau jatuh tegangan DC I*R agar derau shot melampaui derau termal pada resistor beban R.</p>
  <h4>Poin bahasan</h4><p>Persamaan kesetimbangan 2*q*I = 4*k_B*T/R; penyederhanaan luar biasa I*R = 2*V_T (~51,7 mV pada 300 K); makna praktis aturan 52 mV dalam perancangan penguat transimpedansi dan beban resistif.</p>
  <h4>Definisi &amp; notasi</h4><p>2 * q * I * R = 4 * k_B * T -&gt; V_drop = I * R = 2 * (k_B * T / q) = 2 * V_T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada T = 300 K (V_T = 25,85 mV): V_drop = 51,7 mV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika foto-arus mengalir melewati resistor umpan balik TIA R_f = 100 kohm pada 300 K, derau termal R_f adalah 0,407 pA/sqrt(Hz). Shot noise arus foto menyamainya tepat saat V_out = I_p * R_f = 51,7 mV (I_p = 517 nA)! Di atas 51,7 mV keluaran DC, shot noise foto-arus mendominasi. Latihan: Tentukan ambang V_drop pada suhu 85 C.</p>
  <h4>Batas Cakupan</h4><p>Aturan 51,7 mV berlaku untuk arus foto searah yang tidak difilter dan mengasumsikan penguat memiliki derau arus masukan jauh lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat desain cepat TIA fotodioda pada Bab 15 dan penguat bias Bab 11. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Terus memperbesar nilai R_f pada TIA untuk mengalahkan shot noise padahal kedua komponen berskala terhadap V_drop saat arus sinyal tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Derau Flicker (1/f): Model Fisika, Hooge, dan Frekuensi Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas derau frekuensi rendah 1/f pada perangkat semikonduktor, mekanisme perangkap antarmuka oksida (McWhorter) vs. fluktuasi mobilitas (Hooge), serta cara menghitung frekuensi sudut f_nc.</p>
  <details>
  <summary><h3>A. Mekanisme Fisika Derau 1/f: Model Perangkap McWhorter vs. Mobilitas Hooge</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana superposisi proses relaksasi Lorentzian menghasilkan spektrum 1/f di rentang frekuensi luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan model fluktuasi jumlah pembawa (McWhorter) pada MOSFET dari model fluktuasi mobilitas (Hooge) pada resistor dan BJT.</p>
  <h4>Poin bahasan</h4><p>Derau Lorentzian tunggal 1/(1+(2*pi*f*tau)^2); penjumlahan distribusi log-seragam konstanta waktu tau membentuk spektrum 1/f; perangkap oksida antarmuka Si-SiO2 pada MOSFET (McWhorter); hamburan kisi dan parameter empiris Hooge alpha_H.</p>
  <h4>Definisi &amp; notasi</h4><p>Lorentzian: S(f) ~ tau / (1 + (2*pi*f*tau)^2). Integral bobot 1/tau dari tau_1 ke tau_2 menghasilkan S(f) ~ 1/f untuk 1/(2*pi*tau_2) &lt;&lt; f &lt;&lt; 1/(2*pi*tau_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus empiris Hooge: S_I(f) / I^2 = alpha_H / (N * f), dengan N adalah jumlah pembawa bebas total dalam volume devais.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika sebuah konduktor memiliki N = 1e12 pembawa dan konstanta Hooge alpha_H = 1e-4, maka pada f = 1 Hz kerapatan spektral relatifnya S_I/I^2 = 1e-16 Hz^-1 (setara -160 dB/Hz). Mengecilkan volume devais 10x menurunkan N menjadi 1e11 dan menaikkan derau 1/f sebesar +10 dB. Latihan: Tentukan rasio S_I/I^2 pada f = 100 Hz untuk contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Nilai parameter empiris alpha_H sangat bervariasi (1e-7 hingga 1e-3) bergantung mutu kristal dan proses fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa MOSFET modern berdimensi kecil memiliki derau 1/f tinggi di Bab 12. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira derau 1/f adalah kesalahan isolasi papan PCB semata; pada semikonduktor, ini adalah sifat intrinsik antarmuka material.</p>
  </details>

  <details>
  <summary><h3>B. Spektrum 1/f^gamma, Hukum Penskalaan Area (1/WL), dan Ketergantungan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri tata letak IC dan bias DC terhadap besar derau flicker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh perubahan luas kanal W*L MOSFET dan arus bias DC terhadap tingkat kerapatan derau 1/f.</p>
  <h4>Poin bahasan</h4><p>Model umum S_I(f) = K_F * I^AF / (C_ox * W * L * f^gamma); rentang eksponen gamma praktis (0,8 hingga 1,2); alasan transistor pasangan input op-amp dibuat berukuran raksasa; hubungan ketergantungan kuadrat daya vs. linier tegangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan e_n(f) MOSFET pada daerah 1/f: e_n^2(f) = K_F / (C_ox * W * L * f^gamma) (V^2/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Melipatgandakan luas kanal (W * L) sebesar 4x menurunkan daya derau 1/f sebesar 4x (-6,02 dB), atau menurunkan tegangan e_n sebesar 2x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Transistor input CMOS memiliki e_n(10 Hz) = 40 nV/sqrt(Hz) pada luas W*L = 100 um^2. Jika perancang menaikkan luas menjadi W*L = 1600 um^2 (16x lebih besar dengan rasio W/L tetap), maka e_n(10 Hz) turun menjadi 40 / sqrt(16) = 10 nV/sqrt(Hz). Latihan: Berapa peningkatan luas yang diperlukan untuk menurunkan e_n(1 Hz) dari 100 ke 25 nV/sqrt(Hz)?</p>
  <h4>Batas Cakupan</h4><p>Memperbesar W*L secara berlebihan menaikkan kapasitansi masukan C_gs sehingga menurunkan bandwidth dan margin fasa penguat.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait optimasi tata letak IC pada Bab 12 dan pemilihan op-amp Bab 14. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan rasio W/L saja tanpa memperbesar produk W*L saat mencoba menekan derau flicker tegangan input MOSFET.</p>
  </details>

  <details>
  <summary><h3>C. Frekuensi Sudut (Corner Frequency, f_nc) dan Dekomposisi Spektrum Gabungan</h3></summary>
  <p><strong>Catatan:</strong> Memadukan lantai derau putih e_nw dengan kurva 1/f menggunakan satu parameter ringkas yang mudah dibaca pada datasheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi sudut f_nc dari kurva e_n(f) dan menuliskan rumus spektrum gabungan e_n(f) untuk sembarang frekuensi.</p>
  <h4>Poin bahasan</h4><p>Definisi f_nc sebagai titik potong asimtot 1/f dan lantai putih (bukan titik +3 dB!); pada f = f_nc nilai total sebenarnya adalah sqrt(2) * e_nw (+3,01 dB); nilai tipikal f_nc (BJT 1-50 Hz, JFET 10-500 Hz, CMOS 100 Hz-100 kHz, chopper ~0 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>e_n(f) = e_nw * sqrt(1 + f_nc / f) (V/sqrt(Hz)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari dua titik data (f_1 pada zona 1/f dan lantai putih e_nw): f_nc = f_1 * ((e_n(f_1)/e_nw)^2 - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp presisi memiliki e_nw = 5,0 nV/sqrt(Hz) dan e_n(10 Hz) = 12,0 nV/sqrt(Hz). Frekuensi sudutnya f_nc = 10 * ((12/5)^2 - 1) = 10 * (5,76 - 1) = 47,6 Hz. Pada f = 47,6 Hz, e_n total adalah 5 * sqrt(2) = 7,07 nV/sqrt(Hz). Latihan: Hitung e_n(1 Hz) dan e_n(1 kHz) untuk op-amp tersebut.</p>
  <h4>Batas Cakupan</h4><p>Persamaan sqrt(1 + f_nc/f) mengasumsikan eksponen murni gamma = 1,0; jika kemiringan riil berbeda, gunakan bentuk umum (f_nc/f)^gamma.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh analisis op-amp Bab 14, SPICE Bab 20, dan verifikasi spektrum Bab 21. Sumber: Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 2.</p>
  <h4>Kesalahan umum</h4><p>Membaca titik e_n = 1,414*e_nw sebagai setengah f_nc atau sebaliknya mencampuradukkan nilai +3 dB dengan perpotongan asimtot.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Pita Rendah 0,1-10 Hz dan Konversi ke Tegangan Puncak-ke-Puncak</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja penguat DC/sensor lambat yang umumnya dilaporkan industri dalam satuan nVpp atau uVpp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau RMS dan puncak-ke-puncak gabungan (1/f + putih) dalam jendela standar 0,1 Hz hingga 10 Hz.</p>
  <h4>Poin bahasan</h4><p>Rumus integral eksak V_n = e_nw * sqrt(f_nc * ln(f_H/f_L) + (f_H - f_L)); konversi 6,6*sigma untuk standar datasheet; dampak memperpanjang pengamatan ke 0,01 Hz; perbandingan op-amp BJT vs. chopper/auto-zero.</p>
  <h4>Definisi &amp; notasi</h4><p>V_n,rms(f_L, f_H) = e_nw * sqrt( f_nc * ln(f_H / f_L) + (f_H - f_L) ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jendela 0,1-10 Hz: ln(10/0,1) = ln(100) = 4,6052; f_H - f_L = 9,9 Hz. Jadi V_n,rms = e_nw * sqrt(4,6052*f_nc + 9,9).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp dengan e_nw = 3,0 nV/sqrt(Hz) dan f_nc = 2,7 Hz menghasilkan V_n,rms(0,1-10 Hz) = 3,0 * sqrt(4,6052*2,7 + 9,9) = 3,0 * sqrt(22,334) = 14,18 nV rms. Dengan faktor 6,6, nilainya 93,6 nVpp (sejalan dengan spesifikasi kelas OP27/AD797). Latihan: Bandingkan jika f_nc = 200 Hz (tipikal CMOS tanpa chopper) pada e_nw yang sama.</p>
  <h4>Batas Cakupan</h4><p>Angka 6,6*sigma mengasumsikan ketiadaan derau burst/popcorn di pita 0,1-10 Hz.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke desain filter pengukuran laboratorium Bab 21 dan penguat sensor lambat Bab 14. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 3; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengintegrasikan lantai putih (e_nw * sqrt(9,9)) pada penguat pita 0,1-10 Hz dan melupakan suku 1/f yang justru mendominasi.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Menekan Derau 1/f: Chopper Stabilization dan Auto-Zeroing</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik modulasi aktif yang memindahkan pita sinyal sensor ke atas frekuensi sudut f_nc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja modulasi chopper dan korelasi double sampling (CDS)/auto-zero untuk menghilangkan derau 1/f secara efektif.</p>
  <h4>Poin bahasan</h4><p>Modulasi sinyal input pada f_chop &gt;&gt; f_nc; penguatan pada domain frekuensi tinggi yang hanya berderau putih; demodulasi balik ke DC sembari mendorong derau 1/f ke harmonik f_chop; trade-off riak chopper (ripple) dan injeksi muatan switching.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat modulasi bersih: f_chop &gt;= 2 * f_nc (praktik industri 10 kHz hingga ratusan kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Derau pita dasar pasca-demodulasi mendekati e_nw datar tanpa sudut 1/f hingga 0,01 Hz, disertai lonjakan sempit energi riak di sekitar kelipatan ganjil f_chop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp CMOS tanpa chopper memiliki e_nw = 15 nV/sqrt(Hz) dan f_nc = 10 kHz sehingga pada 1 Hz deraunya mencapai 1,50 uV/sqrt(Hz). Dengan modulasi chopper pada f_chop = 100 kHz, derau pada pita 0,1-10 Hz turun kembali mendekati lantai 15 nV/sqrt(Hz) (hemat faktor 100x atau 40 dB pada 1 Hz!). Latihan: Hitung V_n,rms(0,1-10 Hz) sebelum dan sesudah chopper aktif.</p>
  <h4>Batas Cakupan</h4><p>Injeksi muatan switching dan efek aliasing spektrum pita lebar pada arsitektur auto-zero perlu difilter dan dibahas pada tingkat arsitektur, bukan desain PCB digital.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada pemilihan penguat DC presisi Bab 14 dan desain sistem sensor Bab 18. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 11; Analog Devices (2009), Tutorial MT-047: Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Memasang op-amp auto-zero pada rangkaian pita lebar tanpa menyadari bahwa derau termal putih tetap naik tipis akibat lipatan (folding) aliasing clock internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Derau Ledakan (Burst/Popcorn) dan Derau Avalanche</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua mekanisme derau non-Gaussian atau pita lebar berenergi tinggi: Random Telegraph Signal (burst/popcorn) akibat cacat kristal tunggal, serta derau multiplikasi avalanche pada dioda Zener.</p>
  <details>
  <summary><h3>A. Mekanisme Random Telegraph Signal (RTS) / Derau Popcorn</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lompatan arus dua-level diskrit yang memunculkan bunyi letupan khas pada penguat audio dan melanggar statistik Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi ciri fisik dan domain waktu derau burst/popcorn serta membedakannya dari derau flicker 1/f dan interferensi luar.</p>
  <h4>Poin bahasan</h4><p>Perangkap cacat kristal tunggal di dekat sambungan emiter-basis BJT atau antarmuka oksida MOSFET; modulasi penghalang potensial secara biner (loncatan tegangan mikrovolt hingga milivolt); durasi pulsa acak milidetik hingga detik; dampak kontaminasi logam berat saat fabrikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo lompatan delta_I dengan konstanta waktu tangkap tau_c dan emisi tau_e; konstanta waktu efektif 1/tau_eff = 1/tau_c + 1/tau_e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi autokorelasi derau RTS simetris: R(tau) = (delta_I / 2)^2 * exp(-2*|tau|/tau_eff).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika transistor menunjukkan lompatan arus kolektor delta_I = 100 nA dengan frekuensi loncatan rata-rata f_k = 1/(pi*tau_eff) = 5 Hz (tau_eff = 63,66 ms), maka pada f = 1 Hz nilai PSD mendekati plateau datar dan pada f &gt;&gt; 5 Hz meluruh -20 dB/dekade (1/f^2). Latihan: Bandingkan amplitudo lompatan tegangan pada resistor kolektor 10 kohm (delta_V = 1,0 mV) terhadap derau termal pita 0,1-10 Hz (~40 nV rms).</p>
  <h4>Batas Cakupan</h4><p>Derau popcorn bukan mekanisme universal; hanya terjadi pada sebagian kecil populasi unit IC/transistor cacat.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan skrining kualitas komponen dan uji pita 0,1-10 Hz Bab 21. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi V_pp derau popcorn menjadi V_rms memakai pembagi 6,6 sehingga menghasilkan angka estimasi RMS yang salah jauh.</p>
  </details>

  <details>
  <summary><h3>B. Spektrum Lorentzian Derau Burst (1/f^2) dan Deteksi pada Skala Waktu Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan transformasi Fourier pada autokorelasi RTS untuk mengenali tanda khas lutut Lorentzian pada penganalisis spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi lutut f_k dari kurva spektrum Lorentzian serta merancang durasi tangkap minimum agar kejadian RTS tertangkap.</p>
  <h4>Poin bahasan</h4><p>Bentuk Lorentzian S(f) = K / (1 + (f/f_k)^2); kemiringan datar di bawah f_k dan -20 dB/dekade di atas f_k pada S(f) (-10 dB/dekade pada e_n(f)); mengapa jendela tangkap 1 detik sering melewatkan popcorn berfrekuensi 0,2 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>S_I(f) = ((delta_I)^2 * tau_eff) / (1 + (2 * pi * f * tau_eff)^2) (untuk dua keadaan simetris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi lutut f_k = 1 / (2 * pi * tau_eff). Untuk menangkap &gt;= 5 peristiwa loncatan dengan keyakinan tinggi, T_obs &gt;= 5 * tau_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Cacat perangkap dengan tau_eff = 0,5 s menghasilkan frekuensi lutut f_k = 1/(2*pi*0,5) = 0,318 Hz. Untuk mengamati rata-rata 10 transisi acak di osiloskop, waktu pengamatan minimum adalah 10 * 0,5 = 5,0 s (praktik industri memakai 10-60 s pada pengujian 0,1-10 Hz). Latihan: Hitung f_k untuk tau_eff = 20 ms.</p>
  <h4>Batas Cakupan</h4><p>Penurunan di atas mengasumsikan perangkap tunggal simetris (tau_c = tau_e); multi-perangkap asimetris menghasilkan superposisi beberapa lutut Lorentzian.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam prosedur uji laboratorium osiloskop pita 0,1-10 Hz pada Bab 21. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan op-amp bebas derau popcorn hanya dari satu rekaman spektrum cepat di atas 10 Hz.</p>
  </details>

  <details>
  <summary><h3>C. Derau Avalanche pada Dioda Zener dan Mekanisme Ionisasi Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dioda Zener &gt; 6 V sangat bising sehingga sering dimanfaatkan sebagai generator derau putih pita lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme tembusan Zener (&lt; 5 V) dari multiplikasi avalanche (&gt; 6 V) serta memodelkan spektrum derau putih intensitas tinggi.</p>
  <h4>Poin bahasan</h4><p>Ionisasi tumbukan pembawa oleh medan listrik tinggi; lonjakan acak arus lokal (mikroplasma) pada tegangan tembus; perbandingan densitas derau Zener (~uV/sqrt(Hz)) vs. derau termal (~nV/sqrt(Hz)); efek suhu koefisien positif vs. negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Dioda Zener standar &gt; 6,2 V dalam mode tembusan avalanche membangkitkan e_n typ. 0,1 hingga 5 uV/sqrt(Hz) (hingga ratusan ribu kali lebih besar dari resistor setara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengaturan arus bias sangat penting: di dekat lutut tembusan (knee current I_ZK), mikroplasma tidak stabil dan derau melonjak ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Referensi tegangan Zener 6,8 V dengan derau 1,0 uV/sqrt(Hz) pada pita 10 Hz-100 kHz menghasilkan V_rms = 1e-6 * sqrt(99990) = 316,2 uV rms. Jika dipakai langsung untuk ADC 16-bit berentang 5 V (LSB = 76,3 uV), derau ini mencapai 4,14 LSB rms dan menghancurkan 2-3 bit resolusi efektif! Latihan: Tentukan frekuensi potong LPF RC agar derau referensi turun di bawah 10 uV rms.</p>
  <h4>Batas Cakupan</h4><p>Model kuantitatif avalanche spesifik bergantung geometri doping wafer; gunakan kurva karakteristik di datasheet referensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan referensi Zener vs. bandgap/buried-Zener di Bab 10 dan Bab 18. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dioda Zener biasa langsung sebagai referensi tegangan ADC presisi tanpa filter RC pasif berkonstanta waktu besar.</p>
  </details>

  <details>
  <summary><h3>D. Dioda Zener Terbenam (Buried Zener) vs. Referensi Bandgap dan Peredaman Derau</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi arsitektur IC untuk menekan derau referensi tegangan DC presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara referensi Zener permukaan, buried Zener, dan bandgap berdasarkan target kerapatan derau pita 0,1-10 Hz dan pita lebar.</p>
  <h4>Poin bahasan</h4><p>Struktur buried Zener (misalnya kelas LM399/LTZ1000) yang menjauhkan daerah tembusan dari permukaan Si-SiO2; derau tipikal referensi bandgap (e_n rendah pita lebar namun rentan 1/f); pemakaian kapasitor bypass pin NR (Noise Reduction).</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman filter RC pada pin NR: f_c = 1 / (2 * pi * R_int * C_NR). Pada C_NR = 1 uF dan R_int = 15 kohm, f_c = 10,6 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penekanan derau pita lebar pada f &gt;&gt; f_c: V_out(f) = V_ref(f) * (f_c / f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Referensi tegangan dengan derau pita lebar 100 nV/sqrt(Hz) difilter LPF RC orde-1 pada f_c = 1 Hz (ENBW = 1,571 Hz) menghasilkan tegangan derau pita lebar hanya 125,3 nV rms. Bandingkan tanpa filter pada pita 10 kHz: 10,0 uV rms (perbaikan 38,0 dB). Latihan: Hitung kapasitor C_NR untuk mendapatkan f_c = 0,5 Hz jika R_int = 20 kohm.</p>
  <h4>Batas Cakupan</h4><p>Kapasitor bypass besar memperpanjang waktu settle saat dinyalakan (turn-on settling time) dan membutuhkan kebocoran arus sangat rendah (film/C0G).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke optimasi catu daya rendah derau dan referensi ADC di Bab 18. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor elektrolit bocor tinggi pada pin Noise Reduction sehingga arus bocor menggeser tegangan referensi DC.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Skrining Komponen dan Identifikasi Dini Derau Non-Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur pengujian penerimaan komponen saat merakit penguat presisi kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria seleksi visual dan statistik (kurtosis) untuk memisahkan komponen yang berderau popcorn dari populasi normal.</p>
  <h4>Poin bahasan</h4><p>Faktor kurtosis K = E[(x - mu)^4] / sigma^4 (nilai K = 3 untuk Gaussian murni); lonjakan kurtosis saat ada RTS; alasan pengujian pada suhu berbeda untuk mempercepat transisi cacat; skrining burn-in dan uji batch.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor krest puncak-ke-puncak &gt; 8*sigma pada rekaman &gt;= 10 detik merupakan indikasi kuat adanya RTS/burst noise atau gangguan eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Excess kurtosis: gamma_2 = K - 3. Distribusi Gaussian murni memiliki gamma_2 ~ 0; populasi popcorn ekstrem dapat memiliki gamma_2 &gt; 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada rekaman 10.000 sampel derau penguat dengan sigma = 50 uV rms, ambang 6,6*sigma adalah 330 uVpp. Bila muncul lompatan berulang tepat sebesar 600 uVpp (12*sigma) pada skala 50 ms, kemungkinan besar komponen mengalami derau burst/popcorn dan harus diganti. Latihan: Jelaskan cara membedakan lonjakan RTS internal dari pulsa switching eksternal.</p>
  <h4>Batas Cakupan</h4><p>Uji kurtosis harus dilakukan pada lingkungan terperisai Faraday agar lonjakan EMI eksternal tidak terbaca keliru sebagai derau popcorn.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke teknik perisai Bab 19 dan verifikasi osiloskop Bab 21. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan derau popcorn internal IC dengan menambah kapasitor decoupling catu daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kombinasi Kuadratur dan Korelasi Sumber Derau</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan aljabar penjumlahan beberapa sumber derau, baik yang saling bebas (tak berkorelasi) maupun yang berkorelasi sebagian atau penuh dengan koefisien korelasi rho.</p>
  <details>
  <summary><h3>A. Aturan Penjumlahan Kuadratur (RSS) untuk Sumber Tak Berkorelasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum jumlah akar kuadrat (root-sum-square) dan membuktikan dominansi sumber terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan n sumber tegangan atau arus derau yang saling bebas secara statistik menjadi satu nilai RMS total.</p>
  <h4>Poin bahasan</h4><p>Penghilangan suku silang E[e1*e2] = 0 untuk proses independen; aturan jempol 3x (sumber kedua &lt; 1/3 sumber pertama menambah &lt; 5,4% derau total); rasio dB penambahan dua sumber sama besar (+3,01 dB).</p>
  <h4>Definisi &amp; notasi</h4><p>e_tot = sqrt(e_1^2 + e_2^2 + ... + e_n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika e_2 = k * e_1, maka e_tot = e_1 * sqrt(1 + k^2). Kenaikan persen = (sqrt(1 + k^2) - 1) * 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat memiliki tiga sumber tak berkorelasi: e_n = 4,0 nV/sqrt(Hz), e_R = 3,0 nV/sqrt(Hz), dan i_n*R_s = 1,0 nV/sqrt(Hz). Totalnya e_tot = sqrt(16 + 9 + 1) = sqrt(26) = 5,10 nV/sqrt(Hz). Menghapus sepenuhnya i_n*R_s hanya menurunkan total menjadi 5,00 nV/sqrt(Hz) (hemat 1,96%), sedangkan menurunkan e_n ke 1,0 nV/sqrt(Hz) memangkas total menjadi 3,32 nV/sqrt(Hz). Latihan: Tentukan batas k agar penambahan derau tepat 1,0 dB.</p>
  <h4>Batas Cakupan</h4><p>Aturan RSS hanya valid jika tidak ada lintasan umpan balik atau mekanisme fisik bersama yang menciptakan korelasi antar-sumber.</p>
  <h4>Keterkaitan</h4><p>Dipakai di setiap perhitungan anggaran derau dari Bab 9 hingga Bab 22. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 1; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 1.</p>
  <h4>Kesalahan umum</h4><p>Berusaha keras menekan sumber derau terkecil (misalnya mengganti resistor dari 1,0 menjadi 0,2 nV/sqrt(Hz)) sambil membiarkan sumber dominan 10 nV/sqrt(Hz) tidak berubah.</p>
  </details>

  <details>
  <summary><h3>B. Penjumlahan Sumber Berkorelasi dan Koefisien Korelasi Kompleks (rho)</h3></summary>
  <p><strong>Catatan:</strong> Menangani dua sumber derau yang berasal dari peristiwa fisik yang sama, misalnya arus basis dan kolektor BJT atau e_n dan i_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerapatan spektral total dari dua sumber derau dengan koefisien korelasi rho = c + j*d.</p>
  <h4>Poin bahasan</h4><p>Definisi kerapatan spektral silang S_12(f); koefisien korelasi riil (-1 &lt;= c &lt;= 1) dan kompleks (|rho| &lt;= 1); batas konstruktif (rho = +1, e_tot = e_1 + e_2) dan destruktif (rho = -1, e_tot = |e_1 - e_2|).</p>
  <h4>Definisi &amp; notasi</h4><p>e_tot^2 = e_1^2 + e_2^2 + 2 * Re[rho] * e_1 * e_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rho = +1: e_tot = e_1 + e_2. Untuk rho = 0: e_tot = sqrt(e_1^2 + e_2^2). Untuk rho = -1: e_tot = |e_1 - e_2|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua sumber derau bernilai sama e_1 = e_2 = 5,0 nV/sqrt(Hz). Jika tak berkorelasi (rho = 0), e_tot = 7,07 nV/sqrt(Hz). Jika berkorelasi penuh positif (rho = +1), e_tot = 10,0 nV/sqrt(Hz) (+3,01 dB lebih buruk dari RSS!). Jika berkorelasi sebagian rho = +0,5, e_tot = sqrt(25 + 25 + 25) = 8,66 nV/sqrt(Hz). Latihan: Hitung e_tot jika e_1 = 6, e_2 = 4, dan rho = -0,5.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi rendah (&lt; 1 MHz) sebagian besar sumber semikonduktor dapat dimodelkan dengan korelasi mendekati nol kecuali dalam analisis RF/LNA (Buku 16).</p>
  <h4>Keterkaitan</h4><p>Landasan teoretis model dua-port berkorelasi Bab 9 dan noise figure minimum RF Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 1; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua sumber selalu tak berkorelasi pada frekuensi tinggi ketika kapasitansi gate-drain C_gd menyuntikkan arus korelasi ke masukan MOSFET.</p>
  </details>

  <details>
  <summary><h3>C. Korelasi Derau pada Rangkaian Jembatan dan Pembatalan Mode Bersama</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan korelasi penuh dari derau catu daya atau interferensi eksternal melalui penguatan diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa derau mode bersama yang lolos ke keluaran berdasarkan nilai CMRR dan PSRR penguat.</p>
  <h4>Poin bahasan</h4><p>Dua sumber berawal dari satu rel catu atau medan interferensi -&gt; rho = +1; pemisahan mode diferensial vs. mode bersama; rumus CMRR_dB dan PSRR_dB dalam meredam komponen berkorelasi; pergeseran fasa kapasitif yang menurunkan pembatalan pada frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>V_no,cm = V_cm * A_d / 10^(CMRR_dB / 20); V_no,ps = V_ps * A_d / 10^(PSRR_dB / 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila dua resistor penguat mempunyai derau catu daya V_ps = 1 mV rms dan PSRR(1 kHz) = 80 dB (faktor 10.000), maka derau setara masukan (RTI) adalah 100 nV rms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Catu daya switching meninggalkan riak 10 mV rms pada 100 kHz. Jika op-amp memiliki PSRR hanya 40 dB (faktor 100) pada 100 kHz, maka derau masukan setaranya mencapai 100 uV rms — jauh melebihi seluruh derau intrinsik penguat! Menambahkan filter LC pasif 40 dB sebelum pin catu menurunkannya ke 1 uV rms. Latihan: Tentukan PSRR minimum pada 10 kHz agar riak 2 mV rms menghasilkan RTI &lt;= 50 nV rms.</p>
  <h4>Batas Cakupan</h4><p>Penurunan PSRR op-amp terhadap frekuensi biasanya -20 dB/dekade; verifikasi kurva datasheet pada frekuensi interferensi spesifik.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 14 (CMRR/PSRR op-amp) dan Bab 19 (decoupling catu daya). Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai PSRR DC (misalnya 120 dB) lalu mengira catu daya switching 100 kHz juga diredam sebesar 120 dB.</p>
  </details>

  <details>
  <summary><h3>D. Derau Rata-Rata Paralel (N Penguat Identik) dan Hukum Pengurangan sqrt(N)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik klasik teknik rendah derau dengan memparalelkan N penguat identik atau sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan perbaikan tegangan derau e_n sebesar 1/sqrt(N) dan kenaikan arus derau i_n sebesar sqrt(N) pada array paralel.</p>
  <h4>Poin bahasan</h4><p>Menjumlahkan N sinyal koheren (penguatan N kali) dan N derau tak berkorelasi (akar N kali) sehingga SNR naik sqrt(N); efek samping kenaikan arus derau masukan i_n menjadi i_n*sqrt(N); dampak pada impedansi sumber optimal R_opt = (e_n / i_n) / N.</p>
  <h4>Definisi &amp; notasi</h4><p>e_n,par = e_n / sqrt(N); i_n,par = i_n * sqrt(N); R_opt,par = R_opt / N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan tegangan SNR (dengan e_n dominan): delta_SNR = 10 * log10(N) (dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memparalelkan N = 4 op-amp rendah derau dengan e_n = 2,0 nV/sqrt(Hz) dan i_n = 1,0 pA/sqrt(Hz) menghasilkan e_n,par = 1,0 nV/sqrt(Hz) (-6,02 dB), namun arus derau naik menjadi i_n,par = 2,0 pA/sqrt(Hz). R_opt turun dari 2,0 kohm menjadi 500 ohm, sangat cocok untuk hidrofon atau kumparan impedansi rendah. Latihan: Tentukan N agar e_n turun dari 4,0 menjadi 1,0 nV/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Hanya menguntungkan ketika e_n*R_s &gt;&gt; i_n*R_s^2 (daerah didominasi derau tegangan) dan memerlukan resistor penyeimbang keluaran kecil.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada desain front-end sensor ultra-low-noise di Bab 18. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memparalelkan op-amp untuk sensor berimpedansi tinggi (misalnya 100 kohm); kenaikan arus derau sqrt(N) justru memperburuk derau total.</p>
  </details>

  <details>
  <summary><h3>E. Merujuk Sumber Derau ke Masukan (Input-Referred Noise / RTI)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perbandingan antar-topologi penguat yang berbeda gain dengan mengembalikan seluruh derau ke titik referensi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi tegangan derau keluaran (RTO) ke masukan (RTI) untuk dibandingkan langsung dengan amplitudo sinyal sensor.</p>
  <h4>Poin bahasan</h4><p>Definisi RTI = RTO / A_v; alasan membandingkan penguat menggunakan RTI alih-alih RTO; metode menghitung RTI untuk rangkaian umpan balik jamak; perbedaan noise gain (NG) dan signal gain (G_s) pada penguat inverting.</p>
  <h4>Definisi &amp; notasi</h4><p>e_ni = e_no / |A_v,sig| (RTI); e_no = e_ni * |A_v,sig| (RTO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada penguat inverting dengan gain sinyal -R_f/R_in: Noise Gain NG = 1 + R_f/R_in, sehingga e_no = e_n * (1 + R_f/R_in).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat inverting dengan R_in = 1 kohm dan R_f = 1 kohm memiliki gain sinyal |G_s| = 1, tetapi Noise Gain NG = 2. Jika e_n op-amp = 4 nV/sqrt(Hz), maka derau op-amp di keluaran (RTO) adalah 8 nV/sqrt(Hz), sehingga derau setara masukan (RTI) terhadap sinyal menjadi 8 nV/sqrt(Hz) (dua kali lipat dari dugaan naif!). Latihan: Hitung RTI untuk gain inverting -10.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada wilayah frekuensi passband di mana |A_v,sig| tidak mendekati nol.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan seluruh perhitungan Bab 13, 14, 15, dan 16. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 2.</p>
  <h4>Kesalahan umum</h4><p>Membagi derau keluaran penguat inverting dengan noise gain (1 + R_f/R_in) saat mencari SNR terhadap sinyal masukan, bukannya dengan signal gain (R_f/R_in).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Model Derau Dua-Port (e_n, i_n) dan Resistansi Sumber Optimal (R_opt)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan representasi universal kotak hitam penguat rendah derau menggunakan pasangan sumber tegangan e_n dan arus i_n di masukan, serta menurunkan syarat minimum Noise Factor melalui R_opt.</p>
  <details>
  <summary><h3>A. Representasi Universal Kotak Hitam Dua-Port dengan Sumber e_n dan i_n</h3></summary>
  <p><strong>Catatan:</strong> Mengganti seluruh sumber derau internal penguat yang rumit menjadi hanya dua parameter datasheet yang mudah diukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan penguat sembarang menjadi blok bebas derau yang didahului oleh sumber tegangan seri e_n dan arus paralel i_n.</p>
  <h4>Poin bahasan</h4><p>Penurunan model e_n-i_n oleh Rothe dan Dahlke (1956); arti fisik e_n (diukur saat masukan dihubung singkat, Z_s = 0); arti fisik i_n (diukur saat masukan terbuka, Z_s -&gt; inf); syarat validitas linearitas dan tanpa korelasi silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Total tegangan derau setara masukan (tak berkorelasi): e_ni = sqrt(4*k_B*T*R_s + e_n^2 + (i_n * R_s)^2) (V/sqrt(Hz)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk impedansi kompleks Z_s = R_s + jX_s: e_ni^2 = 4*k_B*T*R_s + e_n^2 + i_n^2 * |Z_s|^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat memiliki e_n = 3,0 nV/sqrt(Hz) dan i_n = 1,5 pA/sqrt(Hz), dihubungkan ke sensor R_s = 10 kohm pada 300 K (e_s = 12,87 nV/sqrt(Hz)). Nilai i_n*R_s = 15,0 nV/sqrt(Hz). Total RTI e_ni = sqrt(12,87^2 + 3^2 + 15^2) = 19,99 nV/sqrt(Hz). Di sini arus derau i_n justru menjadi kontributor utama! Latihan: Ulangi perhitungan jika R_s = 1 kohm.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan koefisien korelasi rho antara e_n dan i_n sama dengan nol; korelasi silang dijelaskan pada Subbab E.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka standar untuk semua tahap aktif Bab 11 hingga Bab 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Menilai sebuah penguat hanya dari parameter e_n pada lembar data tanpa menguji besaran produk i_n * R_s.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Resistansi Sumber Optimal (R_opt) dan Noise Factor Minimum (F_min)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan nilai resistansi sumber yang meminimalkan rasio daya derau penguat terhadap daya derau sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai R_opt = e_n / i_n dan NF_min serta menafsirkan grafik kurva NF vs. R_s (lembah NF).</p>
  <h4>Poin bahasan</h4><p>Penurunan dF/dR_s = 0 menghasilkan R_opt = e_n / i_n; bentuk kurva NF simetris pada sumbu logaritmik R_s; perbandingan R_opt BJT (ratusan ohm hingga kohm) vs. JFET/CMOS (ratusan kohm hingga Gohm); perbedaan R_opt derau vs. penyesuaian daya (power match).</p>
  <h4>Definisi &amp; notasi</h4><p>F = 1 + (e_n^2 + i_n^2 * R_s^2) / (4 * k_B * T * R_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_opt = e_n / i_n; F_min = 1 + (e_n * i_n) / (2 * k_B * T); NF_min = 10 * log10(F_min) (dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp BJT memiliki e_n = 1,0 nV/sqrt(Hz) dan i_n = 2,0 pA/sqrt(Hz) pada T = 290 K (2*k_B*T = 8,008e-21 J). Diperoleh R_opt = 1e-9 / 2e-12 = 500 ohm, dan F_min = 1 + (2e-21)/(8,008e-21) = 1,2498 sehingga NF_min = 0,97 dB! Pada R_s = 50 kohm (100x R_opt), NF melonjak menjadi 11,3 dB. Latihan: Hitung R_opt dan NF_min untuk op-amp JFET dengan e_n = 8 nV/sqrt(Hz) dan i_n = 1 fA/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Penurunan F_min mengasumsikan sumber resistif murni dan T = T_0 = 290 K tanpa korelasi silang e_n-i_n.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada pemilihan pasangan transistor BJT/JFET/MOSFET di Bab 11-12 dan RF LNA di Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyesuaian daya maksimum (R_s = R_in) selalu sama dengan penyesuaian derau minimum (R_s = R_opt); keduanya umumnya berbeda drastis.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Kontur Derau (Noise Contours) pada Bidang R_s - Arus Bias</h3></summary>
  <p><strong>Catatan:</strong> Memetakan area operasi aman di mana Noise Figure tetap berada di bawah ambang desain (misalnya &lt; 1 dB atau &lt; 3 dB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan memanfaatkan peta kontur NF terhadap impedansi sumber R_s dan arus kolektor I_C dalam perancangan penguat diskrit.</p>
  <h4>Poin bahasan</h4><p>Pergerakan R_opt ke kiri saat I_C dinaikkan (e_n turun, i_n naik); lebar pita impedansi sumber di mana NF &lt;= NF_min + 1 dB; alasan transistor JFET unggul pada sensor berimpedansi megaohm; perbandingan tiga keluarga (BJT, JFET, CMOS).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rho = 0, menaikkan atau menurunkan R_s sebesar 1 dekade dari R_opt akan menaikkan suku rasio (R_s/R_opt + R_opt/R_s) dari 2 menjadi 10,1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat menjaga kelebihan F-1 tetap &lt;= 2x dari (F_min - 1) adalah 0,268 * R_opt &lt;= R_s &lt;= 3,732 * R_opt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk penguat dengan R_opt = 2,0 kohm dan NF_min = 0,5 dB (F_min - 1 = 0,122), rentang impedansi sumber agar kelebihan derau tidak lebih dari dua kali lipat (F &lt;= 1,244, NF &lt;= 0,95 dB) adalah dari 536 ohm hingga 7,46 kohm. Latihan: Tentukan NF bila R_s = 20 kohm pada penguat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Kurva kontur bergantung pada frekuensi karena derau 1/f mengubah baik e_n maupun i_n di bawah f_nc.</p>
  <h4>Keterkaitan</h4><p>Memandu pemilihan topologi front-end di Bab 11, 12, dan 18. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta kontur NF frekuensi 1 kHz untuk memprediksi derau pada frekuensi 10 Hz di daerah 1/f.</p>
  </details>

  <details>
  <summary><h3>D. Transformator Penyesuai Derau (Noise-Matching Transformer) untuk Sensor Impedansi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan transformator rasio lilitan 1:N untuk menggeser impedansi sumber sangat rendah menuju R_opt penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio lilitan optimal N agar sensor berimpedansi beberapa ohm cocok dengan penguat ber-R_opt beberapa kiloohm.</p>
  <h4>Poin bahasan</h4><p>Penskalaan impedansi N^2*R_s; penskalaan sinyal N*V_s dan derau termal sumber N*e_s; syarat lilitan primer sangat rendah resistansi (ESR_p &lt;&lt; R_s); keterbatasan respons frekuensi rendah dan kerentanan medan magnet 50/60 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio lilitan optimal: N_opt = sqrt(R_opt / R_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dampak resistansi belitan transformator: e_s,eff = sqrt(4 * k_B * T * (R_s + R_wp + R_ws / N^2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Mikrofon pita (ribbon mic) memiliki R_s = 150 ohm dan dihubungkan ke penguat ber-R_opt = 6,0 kohm. Rasio lilitan optimal adalah N_opt = sqrt(6000 / 150) = 6,32 (praktis 1:6 atau 1:7). Jika R_wp = 5 ohm dan R_ws = 120 ohm pada N = 6, resistansi efektif bertambah 5 + 120/36 = 8,33 ohm (+0,23 dB penalti termal). Latihan: Tentukan N_opt untuk sensor R_s = 5 ohm dan penguat R_opt = 500 ohm.</p>
  <h4>Batas Cakupan</h4><p>Transformator pasif tidak berlaku untuk sinyal DC dan rentan kopling magnetik; selalu butuh perisai mumetal.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke teknik perisai magnetik Bab 19 dan front-end audio/akustik. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 6; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai transformator audio murahan dengan resistansi belitan primer R_wp mendekati R_s sehingga kehilangan 3 dB SNR sebelum sinyal sampai ke transistor.</p>
  </details>

  <details>
  <summary><h3>E. Efek Korelasi Silang Kompleks (rho) pada Model Dua-Port</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi model dua-port untuk situasi frekuensi tinggi ketika e_n dan i_n terhubung melalui impedansi umpan balik internal (mis. C_bc/C_gd).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspresi lengkap F(Z_s) dengan suku korelasi kompleks c + j*d dan memahami pergeseran menuju Z_opt kompleks.</p>
  <h4>Poin bahasan</h4><p>Parameter korelasi silang c = Re(rho) dan d = Im(rho); syarat impedansi sumber optimal reaktif (X_opt = -d / ...); jembatan menuju lingkaran derau konstan (noise circles) pada Smith Chart di Buku 16.</p>
  <h4>Definisi &amp; notasi</h4><p>e_ni^2 = 4*k_B*T*R_s + e_n^2 + i_n^2 * |Z_s|^2 + 2 * e_n * i_n * (c * R_s - d * X_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyesuaian reaktif X_s dapat membatalkan sebagian suku korelasi imajiner (d*X_s) ketika d != 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika e_n = 2 nV/sqrt(Hz), i_n = 2 pA/sqrt(Hz), Z_s = 1000 + j0 ohm, dan korelasi riil c = +0,4, maka suku silang menyumbang 2*(2e-9)*(2e-12)*(0,4*1000) = 3,2e-18 V^2/Hz, menaikkan (e_n^2 + i_n^2*R_s^2) dari 8,0e-18 menjadi 11,2e-18 V^2/Hz (+18,3% pada tegangan derau penguat). Latihan: Hitung pengaruh jika c = -0,4.</p>
  <h4>Batas Cakupan</h4><p>Optimasi Smith Chart dan perancangan jaringan penyesuai L/C frekuensi GHz merupakan bahasan utama Buku 16 (Penguat RF LNA).</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi konseptual langsung menuju Buku 16 (Penguat RF LNA dan Mixer). Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan korelasi silang imajiner saat merancang penguat di atas puluhan MHz dengan impedansi sumber induktif/kapasitif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Derau pada Dioda: PN, Schottky, dan Zener</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan model termal, shot, dan 1/f ke perangkat semikonduktor dua-terminal paling dasar sebelum beralih ke transistor BJT dan FET.</p>
  <details>
  <summary><h3>A. Model Derau Dioda Sambungan PN Bias Maju (Shot + Termal r_s + 1/f)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rangkaian ekuivalen derau lengkap dioda PN terbias maju pada arus I_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi tegangan derau total pada dioda PN yang menggabungkan shot noise, resistansi seri parasit r_s, dan derau 1/f.</p>
  <h4>Poin bahasan</h4><p>Shot noise i_sh = sqrt(2*q*I_D) paralel resistansi diferensial r_d = n*V_T/I_D; derau termal resistansi bulk kontak r_s; derau flicker K_F*I_D^AF/f; dominansi masing-masing komponen berdasarkan besar arus I_D.</p>
  <h4>Definisi &amp; notasi</h4><p>e_d^2(f) = 4*k_B*T*r_s + (2*q*I_D + K_F * I_D^AF / f) * r_d^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada arus besar di mana r_d menjadi sangat kecil (&lt; r_s), derau termal bulk 4*k_B*T*r_s mulai melampaui kontribusi shot noise 2*q*I_D*r_d^2 = 2*k_B*T*r_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dioda PN (n = 1, r_s = 2 ohm, T = 300 K) dibias maju I_D = 10 mA sehingga r_d = 2,585 ohm. Komponen shot memberi 2*k_B*300*2,585 = 2,141e-20 V^2/Hz (0,146 nV/sqrt(Hz)), sedangkan bulk r_s memberi 4*k_B*300*2 = 3,314e-20 V^2/Hz (0,182 nV/sqrt(Hz)). Total e_d = 0,234 nV/sqrt(Hz). Latihan: Ulangi untuk I_D = 0,1 mA.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi paket dan kapasitansi difusi pada frekuensi di atas ratusan MHz.</p>
  <h4>Keterkaitan</h4><p>Prasyarat model derau sambungan basis-emiter BJT pada Bab 11. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan resistansi seri bulk r_s ketika memodelkan dioda pada arus bias maju puluhan miliampere.</p>
  </details>

  <details>
  <summary><h3>B. Derau Dioda Bias Nol dan Bias Balik (Arus Bocor dan Arus Gelap)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan besar antara mode fotovoltaik (V_D = 0) dan mode fotokonduktif (bias balik) pada dioda sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan derau total dioda pada bias nol (termal shunt R_sh) terhadap bias balik (shot arus gelap I_dark).</p>
  <h4>Poin bahasan</h4><p>Resistansi shunt R_sh pada V_D = 0; ketiadaan shot noise bersih pada kesetimbangan termodinamika (hanya 4*k_B*T/R_sh); munculnya arus gelap I_dark dan shot noise 2*q*I_dark saat diberi bias balik; kompromi penurunan kapasitansi sambungan C_j.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode bias nol: i_n = sqrt(4*k_B*T / R_sh). Mode bias balik: i_n = sqrt(4*k_B*T/R_sh + 2*q*I_dark).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus gelap setara derau shunt terjadi saat I_dark = 2*V_T / R_sh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Fotodioda memiliki R_sh = 100 Mohm dan arus gelap pada bias balik 5 V sebesar I_dark = 1,0 nA (300 K). Pada bias nol, derau termal shunt adalah sqrt(4*k_B*300/1e8) = 12,87 fA/sqrt(Hz). Pada bias balik 5 V, shot noise arus gelap adalah sqrt(2*q*1e-9) = 17,90 fA/sqrt(Hz), menaikkan total menjadi 22,05 fA/sqrt(Hz) (+4,68 dB). Latihan: Hitung suhu agar I_dark turun hingga setengah nilai.</p>
  <h4>Batas Cakupan</h4><p>Bias balik menaikkan arus gelap secara eksponensial terhadap suhu (kira-kira berlipat dua setiap +8 sampai +10 C pada silikon).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam desain penguat transimpedansi fotodioda di Bab 15. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memberi bias balik besar pada fotodioda berkecepatan rendah tanpa menyadari lonjakan arus gelap dan derau 1/f tambahan.</p>
  </details>

  <details>
  <summary><h3>C. Derau Dioda Schottky vs. Dioda PN</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik derau sambungan logam-semikonduktor pembawa mayoritas terhadap sambungan PN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa dioda Schottky memiliki derau 1/f lebih rendah pada pita tertentu namun rentan terhadap arus bocor bias balik yang lebih besar.</p>
  <h4>Poin bahasan</h4><p>Mekanisme emisi termionik dioda Schottky; ketiadaan injeksi pembawa minoritas; penurunan derau rekombinasi 1/f; arus saturasi I_s Schottky jauh lebih besar daripada silikon PN sehingga shot noise bias balik lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor idealitas n ~ 1,02-1,08; spektrum shot bias maju tetap i_sh = sqrt(2*q*I_D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan jatuh maju rendah (~0,2-0,4 V) memengaruhi disipasi daya dan suhu operasi sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dioda Schottky dengan arus bocor balik 10 uA (pada 25 C) menghasilkan shot noise arus balik i_sh = sqrt(2*q*10e-6) = 1,79 pA/sqrt(Hz), sedangkan dioda PN kecil dengan arus bocor 10 nA hanya 56,6 fA/sqrt(Hz) (31,6x lebih rendah!). Latihan: Hitung rasio dB perbedaan shot noise keduanya.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan antara Schottky dan PN pada mixer RF frekuensi tinggi dibahas lebih lanjut pada Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan pemakaian Schottky sebagai mixer RF pada Buku 16 dan proteksi masukan di Bab 18. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda Schottky bocor tinggi sebagai dioda klem proteksi ESD pada masukan TIA berimpedansi gigaohm.</p>
  </details>

  <details>
  <summary><h3>D. Derau pada Dioda Proteksi ESD dan Pengaruh Arus Bocor terhadap Masukan TIA</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perangkat proteksi yang tampak pasif dapat mendominasi derau penguat sensor arus sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi arus derau shot dan kapasitansi parasit dari dioda proteksi ESD pada simpul masukan penguat.</p>
  <h4>Poin bahasan</h4><p>Arus bocor reverse leakage dioda ESD (picoampere hingga mikroampere); efek tegangan bias diferensial nol untuk menekan kebocoran; trade-off kapasitansi dioda ESD (pF) terhadap noise gain puncak pada TIA.</p>
  <h4>Definisi &amp; notasi</h4><p>i_esd = sqrt(2 * q * I_leak_total) untuk semua dioda yang tersambung ke simpul input.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dioda dihubungkan ke tegangan referensi bias nol (misalnya bootstrap), tegangan balik mendekati nol sehingga arus bocor turun tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sepasang dioda proteksi standar 1N4148 di masukan op-amp memiliki arus bocor 25 nA pada suhu ruang. Kontribusi shot noise-nya i_sh = sqrt(2*q*25e-9) = 89,4 fA/sqrt(Hz), merusak keunggulan op-amp FET yang memiliki i_n = 1 fA/sqrt(Hz)! Menggantinya dengan sambungan B-C transistor bocor rendah (~1 pA) memangkas i_sh ke 0,566 fA/sqrt(Hz). Latihan: Hitung kenaikan arus bocor pada 75 C bila berlipat dua setiap 10 C.</p>
  <h4>Batas Cakupan</h4><p>Untuk proteksi ESD tingkat tinggi pada sirkuit medis atau industri, rujuk standar IEC 61000-4-2 di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke teknik guard ring Bab 19 dan penguat TIA Bab 15. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dioda switching umum 1N4148 atau TVS arus bocor besar langsung pada simpul penjumlah elektrometer.</p>
  </details>

  <details>
  <summary><h3>E. Dioda Varaktor dan Pengaruh Resistansi Seri terhadap Derau Fasa</h3></summary>
  <p><strong>Catatan:</strong> Meninjau secara ringkas sumber derau termal pada dioda varaktor penyetel frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau termal resistansi seri varaktor r_s serta pengaruh faktor kualitas Q pada rangkaian resonansi analog.</p>
  <h4>Poin bahasan</h4><p>Model C_j(V_R) seri dengan r_s; hanya r_s yang memancarkan derau termal; perubahan Q terhadap tegangan balik; sensitivitas modulasi frekuensi terhadap derau 1/f pada tegangan tuning DC.</p>
  <h4>Definisi &amp; notasi</h4><p>e_var = sqrt(4 * k_B * T * r_s); perubahan frekuensi delta_f = K_vco * e_tuning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan faktor Q = 1 / (2*pi*f*C_j*r_s) menurunkan daya derau termal terinjeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Varaktor dengan r_s = 1,5 ohm pada 300 K menghasilkan derau termal 0,158 nV/sqrt(Hz). Jika tegangan tuning DC dari regulator memiliki derau 100 nV/sqrt(Hz) dan sensitivitas K_vco = 10 MHz/V, maka deviasi derau frekuensi adalah 1,0 Hz/sqrt(Hz). Latihan: Hitung e_var jika r_s = 4 ohm.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap derau fasa (phase noise) osilator LC/PLL termasuk dalam ranah osilator RF Buku 12 dan Buku 16.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan derau komponen tuning ke bahasan osilator Buku 12 dan front-end RF Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan peredaman derau hanya pada dioda varaktor namun lupa memfilter tegangan bias tuning DC.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan Karakteristik Derau Dioda dan Panduan Pemilihan Praktis</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks keputusan cepat jenis dioda sesuai kebutuhan rangkaian rendah derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe dioda optimal untuk deteksi cahaya, pembatasan tegangan, referensi DC, dan pencampuran sinyal.</p>
  <h4>Poin bahasan</h4><p>Ringkasan perbandingan PN, PIN, APD, Schottky, Zener, buried Zener, dan varaktor berdasarkan parameter dominan (shot, termal, 1/f, avalanche, arus bocor, dan kapasitansi).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter penentu: R_sh (nol bias), I_dark (bias balik), r_s (arus besar), f_nc (1/f), dan M*F_ex (APD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 3 langkah: identifikasi titik bias DC, hitung rasio shot vs. termal (aturan 51,7 mV), dan periksa apakah kebocoran/kapasitansi menggeser R_opt sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk detektor optik 10 nW pada pita 1 kHz, fotodioda PIN bias nol dengan R_sh = 500 Mohm menghasilkan i_n = 5,76 fA/sqrt(Hz) (0,182 pA rms pada ENBW 1 kHz), jauh lebih tenang daripada APD ber-gain berlebih yang menambah derau gelap berlipat ganda. Latihan: Tentukan jenis dioda terbaik untuk klem masukan sensor pH 100 Mohm.</p>
  <h4>Batas Cakupan</h4><p>Nilai parameter komersial harus diverifikasi ulang pada lembar data pabrikan terbaru untuk suhu kerja aktual.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis komponen dua-terminal sebelum memasuki transistor BJT pada Bab 11. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih dioda tanpa memperhatikan kenaikan arus bocor pada suhu operasi maksimum kotak perangkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Derau pada Transistor BJT dan Arus Kolektor Optimal (I_C,opt)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan sumber derau internal transistor bipolar (r_bb', shot basis, shot kolektor, dan flicker 1/f) serta menurunkan arus kolektor optimal untuk meminimalkan Noise Figure.</p>
  <details>
  <summary><h3>A. Model Hibrida-Pi Derau BJT Lengkap: r_bb', i_nb, i_nc, dan 1/f</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model kecil-sinyal lengkap transistor bipolar beserta empat sumber derau fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan setiap sumber derau BJT pada model hibrida-pi dan menjelaskan asal fisiknya.</p>
  <h4>Poin bahasan</h4><p>Derau termal resistansi sebaran basis r_bb' (parameter paling penting pada BJT ultra-low-noise); shot noise arus basis i_nb = sqrt(2*q*I_B); shot noise arus kolektor i_nc = sqrt(2*q*I_C); derau flicker arus basis K_F*I_B^AF/f.</p>
  <h4>Definisi &amp; notasi</h4><p>e_b = sqrt(4*k_B*T*r_bb'); i_nb = sqrt(2*q*I_B + K_F*I_B^AF/f); i_nc = sqrt(2*q*I_C); g_m = I_C / V_T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi menengah, proyeksi shot kolektor ke tegangan masukan adalah i_nc / g_m = V_T * sqrt(2*q / I_C) = sqrt(2*k_B*T / g_m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Transistor BJT rendah derau memiliki r_bb' = 20 ohm, beta = 200, dan dibias I_C = 1,0 mA (T = 300 K, V_T = 25,85 mV, g_m = 38,68 mS, I_B = 5 uA). Didapat e_b = 0,576 nV/sqrt(Hz), proyeksi i_nc/g_m = sqrt(2*k_B*300/0,03868) = 0,463 nV/sqrt(Hz), dan i_nb = 1,266 pA/sqrt(Hz). Latihan: Hitung ulang ketika I_C diturunkan ke 100 uA.</p>
  <h4>Batas Cakupan</h4><p>Model berlaku di wilayah aktif maju dan frekuensi jauh di bawah f_T.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada analisis penguat CE/CB/CC Bab 13 dan pasangan diferensial BJT Bab 14. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi basis r_bb' saat memodelkan transistor daya atau BJT umum (r_bb' bisa mencapai 100-500 ohm) sebagai penguat depan sensor impedansi rendah.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Tegangan e_n dan Arus i_n Ekuivalen Masukan BJT</h3></summary>
  <p><strong>Catatan:</strong> Meringkas model empat-sumber hibrida-pi menjadi pasangan dua-port e_n dan i_n yang langsung dapat dibandingkan dengan datasheet op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup e_n(I_C) dan i_n(I_C) pada frekuensi menengah pita putih.</p>
  <h4>Poin bahasan</h4><p>Merujuk i_nc ke masukan melalui g_m; mengabaikan efek kecil r_pi dan C_pi pada frekuensi rendah; bentuk akhir e_n^2 = 4*k_B*T*(r_bb' + 1/(2*g_m)); bentuk akhir i_n^2 = 2*q*I_B = 2*q*I_C/beta; sifat trade-off berlawanan arah saat I_C diubah.</p>
  <h4>Definisi &amp; notasi</h4><p>e_n = sqrt(4 * k_B * T * (r_bb' + V_T / (2 * I_C))); i_n = sqrt(2 * q * I_C / beta) (tanpa 1/f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada I_C sangat besar sehingga V_T/(2*I_C) &lt;&lt; r_bb', e_n mencapai batas lantai termal r_bb'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk BJT pada Subbab A (r_bb' = 20 ohm, beta = 200, T = 300 K) dengan I_C = 1,0 mA, V_T/(2*I_C) = 12,93 ohm sehingga e_n = sqrt(4*k_B*300*(20 + 12,93)) = 0,739 nV/sqrt(Hz). Menaikkan I_C ke 5,0 mA hanya menurunkan e_n ke 0,611 nV/sqrt(Hz), namun menaikkan i_n dari 1,266 menjadi 2,830 pA/sqrt(Hz)! Latihan: Hitung e_n dan i_n pada I_C = 20 uA.</p>
  <h4>Batas Cakupan</h4><p>Persamaan sederhana mengabaikan efek pembagi arus akibat C_pi pada frekuensi di atas f_beta = f_T / beta.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan model dua-port Bab 9 dan optimasi op-amp BJT Bab 14. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan arus kolektor terus-menerus dengan harapan e_n akan turun mendekati nol; r_bb' menjadi batas keras.</p>
  </details>

  <details>
  <summary><h3>C. Arus Kolektor Optimal (I_C,opt) untuk Meminimalkan Noise Figure</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus desain paling klasik dalam perancangan penguat BJT rendah derau untuk impedansi sumber R_s tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus bias kolektor optimal I_C,opt guna mencapai NF minimum pada resistansi sumber R_s dan penguatan beta yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Penurunan dF/dI_C = 0 pada ekspresi F(R_s, I_C); rumus klasik I_C,opt = (V_T / R_s) * sqrt(beta); independensi I_C,opt terhadap nilai r_bb' pada frekuensi menengah; syarat beta tinggi untuk menekan i_n.</p>
  <h4>Definisi &amp; notasi</h4><p>I_C,opt = (V_T / R_s) * sqrt(beta) (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada T = 300 K (V_T = 25,85 mV): untuk beta = 100, I_C,opt = 258,5 mV / R_s; untuk beta = 400, I_C,opt = 517,0 mV / R_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sensor memiliki R_s = 10 kohm dan BJT memiliki beta = 200 (T = 300 K, V_T = 25,85 mV). Arus optimalnya adalah I_C,opt = (0,02585 / 10000) * sqrt(200) = 36,56 uA. Pada I_C = 36,56 uA, e_n = 2,50 nV/sqrt(Hz) dan i_n = 0,242 pA/sqrt(Hz), menghasilkan NF = 0,32 dB! Bila dipaksa I_C = 1 mA, NF melompat ke 1,92 dB. Latihan: Tentukan I_C,opt untuk R_s = 1 kohm dan beta = 150.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi sangat tinggi (&gt; f_T/sqrt(beta)), kapasitansi C_pi menaikkan arus derau efektif sehingga I_C,opt bergeser lebih rendah.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam studi kasus desain penguat rendah derau Bab 22. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membias semua penguat BJT rendah derau pada arus tetap 1 mA tanpa menyesuaikan dengan impedansi sumber R_s.</p>
  </details>

  <details>
  <summary><h3>D. Derau 1/f pada BJT dan Pengaruh Penguatan Arus beta terhadap f_nc</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa transistor BJT umumnya memiliki sudut derau 1/f jauh lebih rendah dibanding MOSFET namun masih sangat sensitif terhadap mutu sambungan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi sudut arus derau f_nci dan tegangan derau f_ncv pada transistor bipolar.</p>
  <h4>Poin bahasan</h4><p>Asal dominan derau 1/f BJT adalah rekombinasi pembawa pada permukaan emiter-basis (sebanding dengan I_B); alasan pemakaian arus kolektor kecil atau transistor super-beta menurunkan derau 1/f arus; perbandingan f_nc BJT (1-50 Hz) vs. MOSFET (kHz).</p>
  <h4>Definisi &amp; notasi</h4><p>PSD arus basis total: i_nb^2(f) = 2 * q * I_B * (1 + f_nci / f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi sudut arus basis berbanding lurus dengan faktor I_B^(AF - 1) (tipikal AF ~ 1 hingga 1,5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika BJT memiliki i_nb putih 0,5 pA/sqrt(Hz) dan f_nci = 50 Hz, pada f = 1 Hz kerapatan arus derau mencapai 0,5 * sqrt(51) = 3,57 pA/sqrt(Hz). Dengan R_s = 10 kohm, kontribusi i_nb*R_s mencapai 35,7 nV/sqrt(Hz) (mengalahkan derau termal R_s 12,87 nV/sqrt(Hz)!). Latihan: Hitung f saat i_nb = 2 * i_nb,putih.</p>
  <h4>Batas Cakupan</h4><p>Nilai parameter K_F dan AF sangat bervariasi antar-batch dan jarang dicantumkan lengkap pada datasheet transistor diskrit murah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan BJT super-beta pada penguat sensor DC/audio Bab 14. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan derau 1/f BJT dapat diabaikan pada sensor impedansi tinggi hanya karena sudut f_nc tegangan e_n-nya sangat rendah.</p>
  </details>

  <details>
  <summary><h3>E. Efek Frekuensi Tinggi: Penguatan beta Menurun dan Kenaikan i_n</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa arus derau masukan BJT naik secara linier terhadap frekuensi setelah melewati f_beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi sudut kenaikan arus derau i_n akibat penurunan penguatan arus AC beta(f) menuju f_T.</p>
  <h4>Poin bahasan</h4><p>Penurunan |beta(jf)| ~ f_T / f di atas f_beta; proyeksi shot kolektor i_nc ke masukan sebagai i_nc / |beta(jf)| = i_nc * (f / f_T); kenaikan kemiringan +20 dB/dekade pada kurva i_n(f); konsekuensi bagi BJT RF di Buku 16.</p>
  <h4>Definisi &amp; notasi</h4><p>i_n^2(f) = 2*q*I_B + 2*q*I_C / |beta(jf)|^2 ~ 2*q*I_B * (1 + beta * (f / f_T)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi sudut kenaikan i_n terjadi pada f_i = f_T / sqrt(beta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: BJT dengan beta_0 = 200 dan f_T = 300 MHz memiliki f_beta = 1,5 MHz, sedangkan arus derau masukan mulai menanjak +3 dB pada f_i = 300 / sqrt(200) = 21,21 MHz. Pada frekuensi 100 MHz, kontribusi proyeksi kolektor telah melebihi shot basis sebesar (100/21,21)^2 = 22,2x daya (+13,5 dB). Latihan: Hitung f_i untuk BJT RF dengan beta = 100 dan f_T = 10 GHz.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap S-parameter dan noise matching pada pita GHz dirinci dalam Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjembatani model BJT audio/analog ke domain LNA RF pada Buku 16. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai arus derau DC i_n(1 kHz) untuk memprediksi derau penguat BJT pada frekuensi 50 MHz.</p>
  </details>

  <details>
  <summary><h3>F. BJT Rendah Derau Spesifik (Ultra-Low r_bb') dan Teknik Paralelisasi Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji strategi desain IC dan diskrit untuk mencapai e_n di bawah 1 nV/sqrt(Hz) menggunakan transistor bipolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana struktur multi-stripe emiter dan paralelisasi N transistor BJT menekan r_bb' sebesar 1/N.</p>
  <h4>Poin bahasan</h4><p>Penggunaan geometri jari emiter panjang (interdigitated) untuk memangkas r_bb'; contoh kelas transistor rendah derau (mis. MAT02/SSM2210, 2SA1083/BC847); kompensasi arus bias masukan dengan rangkaian pembatal arus (bias cancellation) beserta efek penalti sqrt(2) pada i_n!</p>
  <h4>Definisi &amp; notasi</h4><p>Paralel N transistor identik pada arus total I_tot = N*I_C: r_bb',eq = r_bb'/N; e_n,eq = e_n / sqrt(N); i_n,eq = i_n * sqrt(N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hati-hati pada rangkaian pembatal arus bias internal op-amp: menurunkan I_B DC secara drastis tetapi menaikkan derau shot i_n sebesar faktor sqrt(2) hingga 2x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Satu BJT memiliki r_bb' = 16 ohm dan e_n = 0,7 nV/sqrt(Hz) pada I_C = 1 mA. Dengan memparalelkan N = 4 BJT (total I_C = 4 mA), r_bb' turun menjadi 4 ohm dan e_n menjadi 0,35 nV/sqrt(Hz) (-6,02 dB). Latihan: Hitung kenaikan arus derau i_n dan pergeseran R_opt pada konfigurasi 4 transistor tersebut.</p>
  <h4>Batas Cakupan</h4><p>Paralelisasi menambah kapasitansi masukan C_pi dan C_mu sebesar N kali sehingga membatasi bandwidth pada sumber berimpedansi tinggi.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke topologi front-end mikrofon/hidrofon Bab 18. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira op-amp BJT berfitur input bias current cancellation otomatis memiliki derau arus i_n yang juga kecil; kenyataannya i_n justru membesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Derau pada Transistor JFET dan MOSFET</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas derau pada transistor efek medan (FET), menekankan keunggulan arus derau ultra-rendah JFET/MOSFET pada sensor berimpedansi tinggi serta kelemahan derau 1/f pada CMOS.</p>
  <details>
  <summary><h3>A. Model Derau Kanal Termal FET: Koefisien gamma dan Faktor Kanal Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kerapatan arus derau kanal i_nd^2 = 4*k_B*T*gamma*g_m dan menunjukkan perbedaan devais kanal panjang vs. submikron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau tegangan ekuivalen masukan e_n = sqrt(4*k_B*T*gamma/g_m) pada JFET dan MOSFET di daerah saturasi.</p>
  <h4>Poin bahasan</h4><p>Konduktansi kanal di daerah trioda vs. saturasi; faktor gamma klasik van der Ziel (= 2/3 untuk MOSFET/JFET kanal panjang); kenaikan gamma pada kanal pendek (1,0 hingga 2,5) akibat pemanasan pembawa (hot electrons); keunggulan g_m/I_D tinggi pada operasi subthreshold.</p>
  <h4>Definisi &amp; notasi</h4><p>i_nd^2 = 4 * k_B * T * gamma * g_m (A^2/Hz); e_n^2 = i_nd^2 / g_m^2 = 4 * k_B * T * gamma / g_m (V^2/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kanal panjang (gamma = 2/3): e_n = sqrt(8 * k_B * T / (3 * g_m)). Pada T = 300 K, g_m = 10 mS memberi e_n = 1,05 nV/sqrt(Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: MOSFET kanal panjang (gamma = 2/3, T = 300 K) memiliki transkonduktansi g_m = 2,0 mS, menghasilkan e_n = sqrt(8*k_B*300/(3*0,002)) = 2,35 nV/sqrt(Hz). Jika pada proses submikron hot-electron menaikkan gamma menjadi 1,5, e_n naik menjadi 3,52 nV/sqrt(Hz) (+3,52 dB). Latihan: Tentukan g_m minimum agar e_n &lt;= 1,5 nV/sqrt(Hz) pada gamma = 2/3.</p>
  <h4>Batas Cakupan</h4><p>Untuk pemodelan derau sub-threshold (weak inversion), koefisien derau berubah mengikuti sifat shot noise: i_nd^2 = 2*q*I_D.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perbandingan BJT vs. FET dan tahap input op-amp CMOS Bab 14. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan selalu gamma = 2/3 pada simulasi atau prediksi awal MOSFET kanal pendek &lt; 180 nm.</p>
  </details>

  <details>
  <summary><h3>B. Derau Arus Gate: Shot Arus Bocor JFET vs. Induced Gate Noise Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua mekanisme arus derau masukan FET yang dominan pada frekuensi rendah dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi arus derau i_n pada JFET/MOSFET di daerah audio maupun saat memasuki pita MHz.</p>
  <h4>Poin bahasan</h4><p>Shot noise arus bocor sambungan gate JFET i_g = sqrt(2*q*I_G) (tipikal fA/sqrt(Hz)); arus bocor oksida MOSFET sangat kecil (sub-fA); munculnya induced gate noise akibat kopling kapasitif C_gs antara fluktuasi kanal dan gate pada frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi rendah: i_ng,dc = sqrt(2 * q * I_G). Frekuensi tinggi (induced gate noise): S_ig(f) ~ (16/15) * k_B * T * (omega * C_gs)^2 / g_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selain itu, e_n pada gate yang terhubung melalui C_gs menghasilkan arus derau efektif i_n,eff(f) = 2*pi*f*C_iss*e_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: JFET berarus bocor gate I_G = 10 pA memiliki shot noise DC i_ng = sqrt(2*q*10e-12) = 1,79 fA/sqrt(Hz). Namun bila kapasitansi masukan C_iss = 10 pF dan e_n = 4 nV/sqrt(Hz), pada frekuensi f = 1 MHz arus derau terinduksi lewat kapasitansi masukan mencapai 2*pi*1e6*10e-12*4e-9 = 251 pA/sqrt(Hz) (jauh lebih besar dari i_ng DC!). Latihan: Hitung f ketika arus derau kapasitif mencapai 100 fA/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Pada penguat sensor piezo atau fotodioda frekuensi tinggi, arus derau kapasitif e_n*2*pi*f*C_in ini yang menjadi batas utama, bukan I_G.</p>
  <h4>Keterkaitan</h4><p>Langsung muncul sebagai fenomena noise gain peaking pada TIA fotodioda Bab 15. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus derau masukan op-amp CMOS tetap sebesar 1 fA/sqrt(Hz) sampai frekuensi 10 MHz.</p>
  </details>

  <details>
  <summary><h3>C. Derau Flicker (1/f) pada JFET vs. MOSFET (NMOS vs. PMOS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa JFET dan PMOS jauh lebih tenang daripada NMOS pada pita frekuensi audio dan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tingkat derau 1/f JFET, PMOS, dan NMOS serta merancang geometri kanal untuk menekan derau flicker.</p>
  <h4>Poin bahasan</h4><p>Aliran arus JFET terjadi di dalam bulk kristal (jauh dari permukaan oksida) sehingga f_nc rendah (10-200 Hz); MOSFET mengalir tepat di antarmuka Si-SiO2 sehingga f_nc tinggi (ratusan Hz hingga puluhan kHz); perbedaan lubang (PMOS) vs. elektron (NMOS) dalam interaksi perangkap oksida; keunggulan luas kanal W*L besar.</p>
  <h4>Definisi &amp; notasi</h4><p>MOSFET: e_n^2(f) = 4*k_B*T*gamma/g_m + K_F / (C_ox * W * L * f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi frekuensi sudut: f_nc = (K_F * g_m) / (4 * k_B * T * gamma * C_ox * W * L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika proses CMOS memiliki K_F(PMOS) 5x lebih kecil daripada K_F(NMOS) dan transkonduktansi g_m dibuat sama dengan memperbesar W PMOS 2x pada L yang sama, maka daya derau 1/f PMOS menjadi 1/(5*2) = 1/10 (-10 dB), menurunkan e_n(1/f) sebesar faktor 3,16x. Latihan: Tentukan rasio f_nc antara desain awal dan desain baru.</p>
  <h4>Batas Cakupan</h4><p>Keunggulan PMOS terhadap NMOS bergantung pada nodus teknologi fabrikasi; pada node mutakhir tertentu perbedaannya bisa menyempit.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan banyak op-amp presisi CMOS menggunakan pasangan diferensial input PMOS (Bab 14). Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pasangan input NMOS berukuran minimum pada penguat sensor biomedis 0,5-100 Hz.</p>
  </details>

  <details>
  <summary><h3>D. Resistansi Gerbang (R_G) dan Efek Derau Termal Substrate (R_sub)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti sumber derau parasit pada MOSFET IC modern yang tidak tampak pada model tiga-terminal sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan derau tegangan akibat resistansi polisilikon gate R_G dan kopling body-effect dari resistansi substrat.</p>
  <h4>Poin bahasan</h4><p>Resistansi lembaran polisilikon gate R_G (teknik tata letak multi-finger untuk menekan R_G); efek body transkonduktansi g_mb yang meneruskan derau termal resistansi substrat R_sub ke arus drain; kenaikan faktor (1 + g_mb/g_m).</p>
  <h4>Definisi &amp; notasi</h4><p>e_n,tot^2 = e_n,ch^2 + 4*k_B*T*R_G + 4*k_B*T*R_sub*(g_mb / g_m)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Membagi transistor lebar W menjadi M jari paralel (multi-finger) memangkas resistansi gate R_G sebesar faktor 1/M^2 bila dikontak kedua sisi (1/(3*M^2) vs satu sisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah transistor MOSFET RF memiliki R_G = 15 ohm dan e_n,ch = 1,2 nV/sqrt(Hz) (T = 300 K). Tambahan derau termal dari R_G adalah sqrt(4*k_B*300*15) = 0,498 nV/sqrt(Hz), menaikkan total menjadi 1,30 nV/sqrt(Hz). Membagi menjadi 4 finger menurunkan R_G ke ~1 ohm (0,129 nV/sqrt(Hz)). Latihan: Hitung kontribusi jika g_mb/g_m = 0,25 dan R_sub = 200 ohm.</p>
  <h4>Batas Cakupan</h4><p>Teknik tata letak IC tingkat lanjut seperti guard ring substrat dibahas khusus dari sudut pandang PCB pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk perancangan IC analog dan penguat RF LNA pada Buku 16. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Merancang transistor berlebar ratusan mikrometer sebagai satu jari tunggal sehingga R_G merusak Noise Figure.</p>
  </details>

  <details>
  <summary><h3>E. Matriks Pemilihan BJT vs. JFET vs. CMOS Berdasarkan Impedansi Sumber R_s</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan tiga keluarga transistor ke dalam satu panduan desain berbasis R_s dan frekuensi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknologi transistor input paling optimal berdasarkan impedansi sumber sensor R_s dan pita frekuensi sinyal.</p>
  <h4>Poin bahasan</h4><p>Wilayah dominansi BJT (R_s &lt; 1-10 kohm, f_nc rendah, e_n terendah); wilayah JFET (10 kohm &lt; R_s &lt; 1 Gohm, I_G kecil, f_nc moderat); wilayah CMOS/MOSFET (impedansi sangat tinggi &gt; 100 Mohm atau integrasi IC berdaya rendah, butuh chopper untuk DC).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang lintas derau e_n/i_n: gunakan BJT bila R_s &lt;= ~5 kohm; JFET/CMOS bila R_s &gt;= ~50 kohm; daerah abu-abu 5-50 kohm wajib dibandingkan langsung menggunakan rumus e_ni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai tipikal: BJT e_n ~ 0,5-2 nV/sqrt(Hz), i_n ~ 0,5-3 pA/sqrt(Hz); JFET e_n ~ 2-8 nV/sqrt(Hz), i_n ~ 1-10 fA/sqrt(Hz); CMOS e_n ~ 5-30 nV/sqrt(Hz), i_n ~ 0,1-1 fA/sqrt(Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sensor koil akustik R_s = 300 ohm (e_s = 2,23 nV/sqrt(Hz)), BJT (e_n = 1,0, i_n = 1,5 pA) memberi e_ni = 2,48 nV/sqrt(Hz) (NF = 0,94 dB), sedangkan JFET (e_n = 6,0, i_n = 2 fA) memberi 6,40 nV/sqrt(Hz) (NF = 9,16 dB!). Sebaliknya pada R_s = 1 Mohm (e_s = 128,7 nV/sqrt(Hz)), BJT memberi 1505 nV/sqrt(Hz) (NF = 21,4 dB!), sedangkan JFET hanya 128,9 nV/sqrt(Hz) (NF = 0,01 dB!). Latihan: Tentukan titik potong R_s di mana keduanya memiliki e_ni identik.</p>
  <h4>Batas Cakupan</h4><p>Kandidat khusus seperti BJT super-beta atau JFET berkapasitansi tinggi dapat menggeser batas transisi hingga satu dekade.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan konfigurasi penguat Bab 13 dan op-amp komersial Bab 14. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 3; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Memilih teknologi transistor semata-mata karena kebiasaan atau ketersediaan tanpa menghitung crossover e_n vs. i_n*R_s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Derau pada Penguat Satu Tingkat (CE/CS, CB/CG, CC/CD, dan Cascode)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana topologi penguat satu tingkat memengaruhi kontribusi derau transistor beban, degenerasi emiter/sumber, dan isolasi cascode terhadap total RTI.</p>
  <details>
  <summary><h3>A. Penguat Common-Emitter (CE) dan Common-Source (CS) dengan Beban Resistif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi derau transistor utama dan resistor beban R_L/R_D yang dirujuk ke masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tegangan derau ekuivalen masukan e_ni untuk penguat CE dan CS berbeban resistor serta memaksimalkan g_m*R_D.</p>
  <h4>Poin bahasan</h4><p>Pemetaan arus derau beban i_RD = sqrt(4*k_B*T/R_D) ke masukan melalui 1/g_m; persamaan lengkap e_ni^2(CS) = 4*k_B*T*(gamma/g_m + 1/(g_m^2*R_D)); alasan perancang memperbesar R_D atau memakai beban aktif; pengaruh penguatan tegangan A_v = g_m*R_D.</p>
  <h4>Definisi &amp; notasi</h4><p>e_ni^2(CS) = 4 * k_B * T * (gamma / g_m) * (1 + 1 / (gamma * A_v)), dengan A_v = g_m * R_D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar derau beban R_D menyumbang &lt; 10% daya derau kanal transistor utama, dibutuhkan A_v &gt;= 10 / gamma (~15 untuk gamma = 2/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat CS dengan g_m = 5 mS, gamma = 2/3, dan beban R_D = 1 kohm (A_v = 5) pada 300 K memiliki derau kanal e_ch = 1,49 nV/sqrt(Hz). Beban R_D menyumbang sqrt(4*k_B*300/1000)/0,005 = 0,814 nV/sqrt(Hz), menaikkan total RTI menjadi 1,70 nV/sqrt(Hz) (+1,13 dB). Menaikkan R_D menjadi 4 kohm (A_v = 20) memangkas kontribusi beban ke 0,407 nV/sqrt(Hz). Latihan: Ulangi analisis untuk CE BJT dengan I_C = 1 mA dan R_C = 2 kohm.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan frekuensi kerja di bawah kutub dominan keluaran sehingga penguatan A_v bernilai konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan untuk pasangan diferensial dan op-amp Bab 14. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor beban kecil untuk mendapatkan bandwidth lebar tanpa menyadari lonjakan derau RTI akibat pembagi 1/(g_m^2*R_D).</p>
  </details>

  <details>
  <summary><h3>B. Dampak Degenerasi Emiter/Sumber (R_E / R_S) terhadap Derau Masukan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa menambahkan resistor degenerasi umpan balik lokal tidak mengubah e_n/i_n transistor utama secara ajaib tetapi menambahkan derau termal 4kTR_E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti derau termal yang disumbangkan oleh resistor degenerasi R_E/R_S dalam penguat CE dan CS.</p>
  <h4>Poin bahasan</h4><p>Hukum invarian umpan balik seri tak berderau (R_E tak berderau tidak mengubah SNR); derau termal nyata 4*k_B*T*R_E yang terhubung langsung seri dengan tegangan sinyal masukan; penurunan penguatan efektif G_m = g_m / (1 + g_m*R_E) yang memperburuk proyeksi derau beban R_D.</p>
  <h4>Definisi &amp; notasi</h4><p>e_ni^2(CS+R_S) = 4*k_B*T*R_S + 4*k_B*T*gamma/g_m + 4*k_B*T / (G_m^2 * R_D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mempertahankan derau rendah sambil meningkatkan linearitas, nilai R_S harus tetap jauh lebih kecil daripada resistansi sumber sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat CE (r_bb' = 20 ohm, I_C = 1 mA, e_n = 0,74 nV/sqrt(Hz)) diberi resistor degenerasi R_E = 100 ohm untuk linearitas. Resistor R_E langsung menambahkan e_RE = sqrt(4*k_B*300*100) = 1,287 nV/sqrt(Hz) seri di masukan! Derau RTI melonjak dari 0,74 menjadi 1,48 nV/sqrt(Hz) (+6,04 dB!). Jika dipakai degenerasi induktif lossless (RF), penalti termal tidak muncul. Latihan: Hitung penalti bila R_E = 10 ohm.</p>
  <h4>Batas Cakupan</h4><p>Degenerasi induktif untuk LNA RF 50 ohm dibahas mendalam pada Buku 16.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke teknik desain rendah derau Bab 18 dan penguat RF Buku 16. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor degenerasi R_E bernilai besar guna meningkatkan impedansi masukan dan mengabaikan derau 4*k_B*T*R_E yang langsung merusak lantai derau.</p>
  </details>

  <details>
  <summary><h3>C. Penguat Common-Base (CB) dan Common-Gate (CG): Mengapa Lebih Bising dari CE/CS</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji penguat impedansi masukan rendah CB/CG dan menunjukkan alasan kontribusi arus derau kanal langsung terhubung ke sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan derau masukan CB/CG terhadap CE/CS serta mengenali kondisi khusus penyesuaian impedansi 50 ohm.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan penyangga tegangan antara emiter/sumber dan sinyal; proyeksi penuh arus derau kolektor/drain ke impedansi sumber R_s; rumus NF untuk kondisi match R_in = 1/g_m = R_s (NF_CG = 1 + gamma/alpha = 2,2 dB untuk kanal panjang!).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi penyesuaian impedansi R_s = 1/g_m: F_CG = 1 + gamma + (R_s / R_D) (untuk MOSFET).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kanal panjang (gamma = 2/3, R_D &gt;&gt; R_s): F_CG = 1 + 2/3 = 1,667 -&gt; NF_CG = 2,22 dB (batas bawah CG tanpa transformator!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat CG MOSFET (gamma = 2/3) disepadankan ke antena 50 ohm (g_m = 20 mS) dengan beban R_D = 500 ohm pada 300 K. Kelebihan derau kanal adalah gamma = 0,667 dan beban R_D menambah 50/500 = 0,100 sehingga F = 1,767 (NF = 2,47 dB). Untuk node submikron dengan gamma = 1,5, NF melonjak menjadi 4,15 dB. Latihan: Hitung F jika R_D diperkecil menjadi 200 ohm.</p>
  <h4>Batas Cakupan</h4><p>Topologi CB/CG tetap berharga pada tahap kedua cascode atau penyesuaian pita sangat lebar.</p>
  <h4>Keterkaitan</h4><p>Langsung menjadi prasyarat analisis cascode Subbab E dan LNA RF Buku 16. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih tahap input CG murni untuk target NF &lt; 1,5 dB tanpa menggunakan arsitektur CE/CS atau teknik noise cancelling.</p>
  </details>

  <details>
  <summary><h3>D. Penguat Pengikut Tegangan Common-Collector (CC) dan Common-Drain (CD)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa meskipun penguatan tegangan mendekati 1, pengikut emiter/sumber tetap menghasilkan e_n dan membiarkan tahap berikutnya ikut menentukan NF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau RTI pengikut emiter/sumber dan mengevaluasi aturan penekanan kontribusi derau tahap beban.</p>
  <h4>Poin bahasan</h4><p>Gain tegangan A_v &lt;= 1 sehingga derau tahap berikutnya tidak diredam oleh A_v^2; persamaan e_ni hampir identik dengan CE/CS pada tahap pertama; peran CC/CD sebagai penyangga arus (buffer) untuk sensor impedansi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>e_ni^2(CD) ~ 4*k_B*T*gamma/g_m + e_next^2 / A_v^2 (dengan A_v ~ 0,85-0,99).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila A_v = 0,95, derau tegangan tahap kedua e_next hanya dibagi 0,95 (justru tampak lebih besar 5,3% saat dirujuk ke masukan!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sumber R_s = 100 kohm diberi buffer CD JFET (g_m = 2 mS, gamma = 2/3, e_n = 2,35 nV/sqrt(Hz)) dengan gain A_v = 0,95 sebelum masuk ke op-amp berderau tinggi e_op = 15 nV/sqrt(Hz). Derau RTI akibat op-amp tetap 15/0,95 = 15,79 nV/sqrt(Hz) (tidak berkurang!), namun buffer menyelamatkan rangkaian dari arus derau i_n op-amp yang sebelumnya dikali 100 kohm. Latihan: Hitung SNR pada R_s = 100 kohm bila op-amp BJT memiliki i_n = 2 pA/sqrt(Hz) tanpa vs. dengan buffer.</p>
  <h4>Batas Cakupan</h4><p>Buffer tetap menguntungkan secara sistem saat menurunkan impedansi sumber efektif di hadapan penguat berarus derau besar.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konsep kaskade Friis Bab 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 5; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang buffer gain-1 rendah derau di depan op-amp berderau tegangan tinggi sambil berharap derau tegangan tahap kedua ikut turun.</p>
  </details>

  <details>
  <summary><h3>E. Penguat Cascode: Isolasi Miller dan Kontribusi Derau Transistor Atas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa transistor cascode atas (Q2) hampir tidak menyumbangkan derau pada frekuensi menengah namun mulai bocor di frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi derau transistor cascode Q2 berdasarkan kapasitansi simpul tengah C_p dan transkonduktansi g_m1.</p>
  <h4>Poin bahasan</h4><p>Resistansi sumber sangat tinggi yang dilihat Q2 (r_o1) meredam hampir sempurna arus derau kanal Q2 pada frekuensi rendah; kemunculan kutub internal pada simpul cascode (omega_p = g_m2 / C_p) yang meloloskan derau Q2 pada frekuensi tinggi; manfaat penekanan efek Miller dan stabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio daya derau Q2 terhadap Q1 dirujuk ke masukan: (i_n2^2 / i_n1^2) ~ ((1 / (g_m1 * r_o1))^2) + (omega * C_p / g_m1)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi rendah (f &lt;&lt; g_m1/(2*pi*C_p)), kontribusi Q2 &lt;&lt; Q1 sehingga NF cascode nyaris identik dengan CE/CS tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Cascode CMOS memiliki g_m1 = 10 mS, r_o1 = 20 kohm (g_m1*r_o1 = 200), dan kapasitansi parasit simpul tengah C_p = 1 pF. Pada DC/frekuensi rendah, kontribusi daya Q2 hanya (1/200)^2 = 2,5e-5 (-46 dB). Pada f = 500 MHz, omega*C_p/g_m1 = 0,314 sehingga kontribusi Q2 naik menjadi 9,9% dari Q1 (+0,41 dB). Latihan: Hitung frekuensi di mana daya derau Q2 mencapai 25% dari Q1.</p>
  <h4>Batas Cakupan</h4><p>Batas RF dan induktansi degenerasi cascode diselesaikan lengkap pada Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menutup transisi ke pasangan diferensial dan op-amp Bab 14 serta LNA cascode Buku 16. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi parasit C_p pada simpul tengah cascode saat mendesain penguat pita lebar puluhan hingga ratusan MHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Derau pada Pasangan Diferensial dan Penguat Operasional (Op-Amp)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penalti faktor sqrt(2) pada pasangan diferensial, memetakan seluruh sumber derau rangkaian op-amp (non-inverting, inverting, dan noise gain), serta memandu pembacaan datasheet secara kritis.</p>
  <details>
  <summary><h3>A. Faktor Penalti sqrt(2) pada Pasangan Diferensial dan Efek Beban Cermin Arus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pasangan input dua transistor selalu lebih bising daripada satu transistor tunggal pada bias yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerapatan e_n total pasangan diferensial dengan beban resistif maupun beban aktif cermin arus (current mirror).</p>
  <h4>Poin bahasan</h4><p>Dua transistor Q1 dan Q2 tak berkorelasi menaikkan varians tegangan masukan 2x (tegangan naik sqrt(2) = +3,01 dB); kontribusi derau pasangan cermin arus beban Q3/Q4 sebesar g_m3/g_m1; kontribusi sumber arus ekor (tail current source) yang saling meniadakan dalam mode diferensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban aktif cermin arus (MOSFET): e_ni^2 = 8 * k_B * T * gamma * (1/g_m1 + g_m3/g_m1^2) = (8*k_B*T*gamma/g_m1) * (1 + g_m3/g_m1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar cermin arus beban tidak mendominasi derau, perancang membuat rasio g_m3/g_m1 &lt;&lt; 1 (dengan memperpanjang kanal L3 pada MOSFET atau degenerasi emiter pada BJT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pasangan diferensial CMOS simetris memiliki g_m1 = g_m2 = 4 mS dan beban aktif dengan g_m3 = g_m4 = 1 mS (gamma = 2/3, T = 300 K). Satu transistor saja memberi e_n1 = sqrt(8*k_B*300/(3*0,004)) = 1,66 nV/sqrt(Hz). Pasangan penuh dengan beban memberi sqrt(2 * 1,66^2 * (1 + 1/4)) = 2,63 nV/sqrt(Hz) (+3,98 dB). Latihan: Hitung e_ni bila g_m3 = g_m1.</p>
  <h4>Batas Cakupan</h4><p>Asimetri beban atau tegangan offset DC besar membuka jalur kebocoran derau sumber arus ekor ke keluaran diferensial.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan mengapa op-amp e_n selalu &gt;= sqrt(2)*e_n satu transistor. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Merancang cermin arus beban dengan g_m3 &gt; g_m1 demi head-room tegangan kecil, yang justru membuat derau cermin arus mendominasi seluruh op-amp.</p>
  </details>

  <details>
  <summary><h3>B. Model Lengkap Derau Op-Amp: Rangkaian Non-Inverting dan Inverting</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model 5 sumber (e_n, i_n+, i_n-, e_Rs, dan e_R1||R2) pada konfigurasi penguat op-amp standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerapatan derau keluaran (RTO) dan masukan (RTI) untuk topologi non-inverting dan inverting secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Definisi Noise Gain NG = 1 + R_f/R_1; resistansi paralel umpan balik R_p = R_f || R_1; efek simetri impedansi (R_3 = R_1||R_f di pin non-inverting untuk offset DC justru MENAMBAH derau termal bila tidak di-bypass!); perbedaan rasio NG vs. |G_s| pada inverting.</p>
  <h4>Definisi &amp; notasi</h4><p>e_no^2 = NG^2 * [ e_n^2 + (i_n+ * R_+)^2 + 4*k_B*T*R_+ + (i_n- * R_p)^2 + 4*k_B*T*R_p ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada penguat inverting: R_+ = 0 (atau R_3), R_p = R_f || R_in, dan e_ni = e_no / (R_f / R_in).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp non-inverting (e_n = 3,0 nV/sqrt(Hz), i_n = 0,5 pA/sqrt(Hz)) dengan R_s = 1 kohm (e_s = 4,07 nV), R_1 = 1 kohm, R_f = 9 kohm (NG = 10, R_p = 900 ohm, e_Rp = 3,86 nV). Nilai i_n+*R_+ = 0,5 nV, i_n-*R_p = 0,45 nV. Total RTI e_ni = sqrt(3^2 + 0,5^2 + 4,07^2 + 0,45^2 + 3,86^2) = 6,40 nV/sqrt(Hz); RTO = 64,0 nV/sqrt(Hz). Latihan: Bandingkan jika R_1 = 10 kohm dan R_f = 90 kohm.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan i_n+ dan i_n- tidak berkorelasi serta lebar pita dibatasi oleh filter eksternal atau GBW op-amp.</p>
  <h4>Keterkaitan</h4><p>Merujuk standar industri Texas Instruments dan Analog Devices. Sumber: Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 3; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor kompensasi arus bias R_3 = R_f||R_in pada pin (+) tanpa kapasitor bypass paralel; R_3 memang menekan offset DC tetapi menambah 4*k_B*T*R_3 dan (i_n+*R_3)^2.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan Noise Gain dan Integrasi Pita Lebar hingga Bandwidth Loop Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derau total RMS op-amp dengan mengintegrasikan kerapatan spektral hingga frekuensi potong loop tertutup f_cl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas integrasi efektif ENBW = 1,57 * f_cl pada op-amp berespons kutub tunggal dan memprediksi pengaruh peaking.</p>
  <h4>Poin bahasan</h4><p>Hubungan f_cl = GBW / NG; aturan ENBW = 1,5708 * f_cl untuk respons orde-1; mengapa penguat gain tinggi (NG besar) memiliki f_cl kecil tetapi RTO tetap bisa lebih besar akibat NG; dampak kapasitor umpan balik C_f.</p>
  <h4>Definisi &amp; notasi</h4><p>V_no,rms = e_no(putih) * sqrt(1,5708 * GBW / NG) (jika pita tidak dibatasi filter luar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa V_ni,rms = e_ni * sqrt(1,5708 * GBW / NG), sehingga menaikkan NG justru memperkecil RTI terintegrasi jika tanpa filter eksternal!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp dengan GBW = 10 MHz dan e_ni = 5,0 nV/sqrt(Hz) dirangkai tanpa filter luar pada NG = 1 (f_cl = 10 MHz). ENBW = 15,71 MHz sehingga V_no,rms = 5e-9 * sqrt(15,71e6) = 19,82 uV rms. Pada NG = 10 (f_cl = 1 MHz, ENBW = 1,571 MHz), V_no,rms = 10 * 5e-9 * sqrt(1,571e6) = 62,67 uV rms (RTI = 6,27 uV rms). Latihan: Hitung V_no,rms bila dipasang filter LPF 10 kHz setelah keluaran.</p>
  <h4>Batas Cakupan</h4><p>Jika op-amp memiliki kompensasi non-dominan atau kapasitansi beban besar yang memunculkan peaking Bode, integrasi harus memakai simulasi SPICE (Bab 20).</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan analisis stabilitas Bode di Buku 13 dan pengukuran osiloskop Bab 21. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 3; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan lebar pita op-amp penuh (puluhan MHz) masuk ke ADC pita rendah 1 kHz sehingga seluruh derau putih terlipat (aliasing) ke passband.</p>
  </details>

  <details>
  <summary><h3>D. Membaca dan Mengaudit Spesifikasi Derau di Datasheet Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Membekali pembaca dengan kemampuan kritis saat membandingkan lembar data antar-produsen semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi parameter wajib, satuan tersembunyi, kondisi uji (tipikal vs. maksimum), dan grafik derau pada datasheet op-amp.</p>
  <h4>Poin bahasan</h4><p>Tiga grafik utama: e_n vs. frekuensi, i_n vs. frekuensi, dan gelombang 0,1-10 Hz; jebakan angka 'typ.' tanpa jaminan 'max.'; periksa apakah e_n dihitung per saluran pada dual/quad op-amp; periksa pengaruh tegangan mode bersama terhadap perubahan tahap input (rail-to-rail crossover!).</p>
  <h4>Definisi &amp; notasi</h4><p>Op-amp rail-to-rail input (RRIO) sering memakai dua pasangan input paralel (NMOS + PMOS) sehingga e_n dan V_os melompat di titik transisi 1-2 V di bawah V_CC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah satuan arus derau tercantum dalam pA/sqrt(Hz) atau fA/sqrt(Hz) serta pada suhu berapa (25 C vs. 125 C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Datasheet op-amp A mencantumkan e_n = 2,8 nV/sqrt(Hz) @ 1 kHz (typ.) tetapi tidak menjamin nilai 0,1-10 Hz dan memiliki f_nc = 50 Hz. Datasheet B mencantumkan e_n = 3,5 nV/sqrt(Hz) @ 1 kHz, f_nc = 3 Hz, dan 100% teruji 0,1-10 Hz &lt;= 120 nVpp. Untuk sensor DC 0,1-10 Hz, op-amp B menang telak (V_rms 18 nV vs. 43 nV untuk A). Latihan: Verifikasi konsistensi antara e_n(1 kHz), f_nc, dan V_pp(0,1-10 Hz) pada lembar data pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan spesifikasi khusus 3-op-amp In-Amp dan isolasi medis berada di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif aplikasi penguat instrumentasi pada Buku 14. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 4; Analog Devices (2009), Tutorial MT-047: Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp berlabel ultra-low-noise berdasarkan satu angka headline 1 kHz saja untuk aplikasi frekuensi sub-Hz.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Penguat Instrumentasi (In-Amp) dari Sudut Pandang Derau</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan model derau dua-tingkat e_ni dan e_no yang unik pada arsitektur penguat instrumentasi tanpa mengulang isi Buku 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau setara masukan total penguat instrumentasi menggunakan spesifikasi e_ni (input stage) dan e_no (output stage) datasheet.</p>
  <h4>Poin bahasan</h4><p>Kontribusi tahap masukan e_ni independen terhadap gain G; kontribusi tahap keluaran e_no dibagi gain G saat dirujuk ke masukan; pengaruh resistansi gain-set R_G (e_RG = sqrt(4*k_B*T*R_G)); alasan gain tinggi selalu menekan peran e_no.</p>
  <h4>Definisi &amp; notasi</h4><p>e_n,tot(RTI) = sqrt( e_ni^2 + (e_no / G)^2 + 4*k_B*T*R_G + 4*k_B*T*R_s + (i_n*R_s)^2 ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila R_G tidak tersedia pada rumus, masukkan sebagai bagian dari e_ni sesuai konvensi datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: In-Amp memiliki e_ni = 8 nV/sqrt(Hz) dan e_no = 90 nV/sqrt(Hz). Pada gain G = 1, total RTI adalah sqrt(8^2 + 90^2) = 90,35 nV/sqrt(Hz) (didominasi output stage!). Pada gain G = 100, e_no/G turun menjadi 0,9 nV/sqrt(Hz) sehingga RTI = sqrt(8^2 + 0,9^2) = 8,05 nV/sqrt(Hz). Latihan: Tentukan gain minimum G agar kontribusi e_no/G &lt;= e_ni/3.</p>
  <h4>Batas Cakupan</h4><p>Desain proteksi, isolasi galvanik, dan CMRR jembatan sensor dibahas tuntas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Merupakan jembatan batas cakupan yang tegas antara Buku 15 dan Buku 14. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 7; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan In-Amp pada gain G = 1 atau G = 2 sambil mengira derau masukan totalnya hanyalah angka e_ni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Derau pada Penguat Transimpedansi (TIA) dan Sistem Fotodioda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas secara mendalam arsitektur penguat arus-ke-tegangan (TIA) untuk fotodioda dan sensor arus kecil, termasuk fenomena krusial noise gain peaking akibat kapasitansi input C_in.</p>
  <details>
  <summary><h3>A. Topologi Dasar TIA dan Enam Sumber Derau Dominan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh sumber derau pada penguat transimpedansi menjadi keluaran tegangan atau arus masukan setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan arus derau ekuivalen masukan (input-referred current noise) untuk penguat TIA fotodioda.</p>
  <h4>Poin bahasan</h4><p>Enam sumber: termal R_f, arus derau op-amp i_n, shot noise arus gelap I_dark, termal resistansi shunt R_sh, shot noise foto-arus sinyal I_p, serta proyeksi tegangan derau e_n op-amp melalui impedansi masukan; alasan R_f sebesar mungkin memperbaiki SNR selama masih diizinkan bandwidth.</p>
  <h4>Definisi &amp; notasi</h4><p>i_n,tot(DC/rendah) = sqrt( 4*k_B*T/R_f + 4*k_B*T/R_sh + 2*q*(I_dark + I_p) + i_n^2 + (e_n / (R_f || R_sh))^2 ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus keluaran tegangan: e_no(DC) = i_n,tot * R_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: TIA memakai R_f = 1 Mohm (300 K, i_Rf = 128,7 fA/sqrt(Hz)) dan op-amp JFET (e_n = 8 nV/sqrt(Hz), i_n = 1 fA/sqrt(Hz)) dengan fotodioda R_sh = 100 Mohm dan I_dark = 1 nA (i_sh = 17,9 fA/sqrt(Hz)). Suku e_n/R_f = 8 fA/sqrt(Hz). Total arus derau frekuensi rendah adalah sqrt(128,7^2 + 12,9^2 + 17,9^2 + 1^2 + 8^2) = 130,8 fA/sqrt(Hz), jelas didominasi R_f! Latihan: Hitung SNR jika arus foto sinyal I_p = 10 nA pada pita 1 kHz.</p>
  <h4>Batas Cakupan</h4><p>Analisis frekuensi rendah di atas belum memasukkan peaking kapasitif yang mendominasi pada frekuensi tinggi (Subbab B).</p>
  <h4>Keterkaitan</h4><p>Langsung memanfaatkan model fotodioda Bab 10 dan aturan 51,7 mV Bab 5. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan R_f ke ratusan megaohm lalu lupa menstabilkan loop dengan kapasitor kompensasi C_f.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Noise Gain Peaking akibat Kapasitansi Total Masukan C_in</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan derau dramatis pada frekuensi menengah-tinggi akibat interaksi C_in dengan e_n op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih noise gain NG(s) TIA dan menghitung frekuensi nol f_z serta frekuensi kutub f_p.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi total C_in = C_dioda + C_cm + C_diff + C_stray; pembentukan nol pada f_z = 1 / (2*pi*R_f*C_in); kenaikan noise gain +20 dB/dekade dari f_z sampai kutub f_p = 1 / (2*pi*R_f*C_f); batas atas oleh kurva A_ol op-amp.</p>
  <h4>Definisi &amp; notasi</h4><p>NG(jf) = (1 + j*f / f_z) / (1 + j*f / f_p), dengan f_z = 1/(2*pi*(R_f||R_sh)*(C_in+C_f)) dan f_p = 1/(2*pi*R_f*C_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di wilayah datar puncak (f_p &lt; f &lt;&lt; f_cl), noise gain mencapai nilai puncak sebesar NG_max = 1 + C_in / C_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada TIA R_f = 1 Mohm, C_in = 100 pF, dan kapasitor stabilisasi C_f = 1 pF: frekuensi nol muncul sangat dini pada f_z = 1/(2*pi*1e6*101e-12) = 1,576 kHz, sementara kutub berada di f_p = 1/(2*pi*1e6*1e-12) = 159,2 kHz. Puncak noise gain mencapai NG_max = 101 (+40,1 dB)! Jika e_n = 8 nV/sqrt(Hz), maka di daerah puncak keluaran derau melonjak ke 808 nV/sqrt(Hz). Latihan: Tentukan penurunan e_no jika C_in ditekan menjadi 20 pF.</p>
  <h4>Batas Cakupan</h4><p>Peaking dihitung pada kondisi stabil; syarat stabilitas fasa Butterworth dijelaskan pada Subbab C.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan stabilitas Bode Buku 13 dan pemilihan fotodioda berkapasitansi kecil. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Memakai op-amp berkapasitansi masukan rendah namun meletakkan fotodioda jauh melalui kabel koaksial panjang (menambah 100 pF/m pada C_in!).</p>
  </details>

  <details>
  <summary><h3>C. Optimasi Kapasitor Umpan Balik C_f dan Daerah Integrasi Derau f^2</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai C_f ideal agar TIA stabil secara Butterworth (margin fasa 65 derajat) sekaligus menekan noise gain peaking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung C_f optimal dan komponen derau tegangan terintegrasi e_n*2*pi*f*C_in pada lebar pita sinyal B.</p>
  <h4>Poin bahasan</h4><p>Rumus praktis stabilitas C_f = sqrt(C_in / (2*pi*R_f*GBW)); konversi keluaran menjadi arus masukan ekuivalen i_n,e(f) = 2*pi*f*C_in*e_n; integrasi kuadratik sebanding dengan B^3/2 sehingga derau melonjak tajam pada TIA pita lebar!</p>
  <h4>Definisi &amp; notasi</h4><p>C_f,opt ~ sqrt( C_in / (2 * pi * R_f * GBW) ) (F); V_ne,rms(0 hingga B) ~ e_n * 2 * pi * C_in * R_f * sqrt(B^3 / 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan termal R_f yang naik sebagai sqrt(B) dengan komponen e_n*C_in yang naik sebagai B^(3/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk R_f = 1 Mohm, C_in = 50 pF, dan GBW = 10 MHz, kapasitor kompensasi optimalnya C_f = sqrt(50e-12 / (2*pi*1e6*10e6)) = 0,892 pF (~1,0 pF). Lebar pita sinyal -3 dB menjadi f_p = 1/(2*pi*1e6*1e-12) = 159,2 kHz. Pada batas pita 100 kHz dengan e_n = 5 nV/sqrt(Hz), kontribusi i_n,e = 2*pi*1e5*50e-12*5e-9 = 157 fA/sqrt(Hz). Latihan: Hitung e_n maksimum agar komponen ini &lt;= 50 fA/sqrt(Hz) pada f = 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Nilai C_f praktis termasuk kapasitansi parasit papan PCB (~0,2 hingga 0,5 pF pada tata letak standar).</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur wajib sebelum simulasi SPICE TIA Bab 20. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan GBW op-amp terlalu tinggi (misalnya 1 GHz untuk sinyal 10 kHz) tanpa filter pasif keluar, sehingga menaikkan daerah integrasi puncak derau.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan TIA Bias Nol vs. Bias Balik dan Teknik Bootstrapping Fotodioda</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kompromi antara menekan arus gelap (bias nol) dan menekan kapasitansi C_j (bias balik) melalui teknik bootstrapping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan mode bias optimal bagi fotodioda area besar dan menghitung pengurangan kapasitansi efektif menggunakan bootstrap.</p>
  <h4>Poin bahasan</h4><p>Bias nol (fotovoltaik) menekan arus gelap I_dark ~ 0 namun C_j besar; bias balik (fotokonduktif) memangkas C_j namun memunculkan I_dark dan shot noise; teknik bootstrap menjaga tegangan AC di kedua kaki fotodioda hampir identik sehingga arus pengisian C_j mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi efektif dengan bootstrap gain A_b (mendekati 1): C_eff = C_j * (1 - A_b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila A_b = 0,95, maka C_eff turun 20x lipat, menurunkan komponen derau i_n,e secara drastis!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Fotodioda area besar memiliki C_j = 1000 pF. Tanpa bootstrap pada 50 kHz dengan e_n = 4 nV/sqrt(Hz), i_n,e = 2*pi*50e3*1e-9*4e-9 = 1,257 pA/sqrt(Hz). Dengan bootstrap JFET (A_b = 0,95), C_eff turun menjadi 50 pF sehingga komponen e_n*C_eff turun menjadi 62,8 fA/sqrt(Hz) (tambah derau e_n bootstrap sendiri yang kecil). Latihan: Bandingkan pada f = 10 kHz.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian bootstrap harus dijaga tetap stabil pada frekuensi tinggi dan tidak melebihi batas linearitas tegangan balik dioda.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan fisika dioda Bab 10 dengan pengurangan kapasitansi parasit Bab 19. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 6; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan bootstrap pada fotodioda yang sudah berkapasitansi sangat kecil (&lt; 5 pF) sehingga derau transistor bootstrap justru memperburuk sistem.</p>
  </details>

  <details>
  <summary><h3>E. Alternatif TIA: Arsitektur Jaringan-T (T-Network) dan Penalti Derau Tersembunyinya</h3></summary>
  <p><strong>Catatan:</strong> Membongkar mitos bahwa jaringan umpan balik T memungkinkan penguatan tinggi tanpa derau termal besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jaringan T memberikan penguatan sinyal besar sekaligus menaikkan noise gain dan derau termal sebesar faktor pengali M.</p>
  <h4>Poin bahasan</h4><p>Analisis penguatan transimpedansi efektif R_eff = R_1 * (1 + R_2/R_3) + R_2; alasan industri kadang memakainya untuk menghindari resistor gigaohm yang langka dan mahal; penalti noise gain M = (1 + R_2/R_3) terhadap e_n op-amp dan derau termal R_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan efektif ~ M * R_1; namun noise gain terhadap e_n op-amp juga berlipat sebesar M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dibandingkan resistor tunggal bernilai R_eff = M*R_1, jaringan-T memiliki derau termal arus lebih buruk sebesar faktor sqrt(M)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk mencapai R_eff = 100 Mohm, memakai resistor tunggal 100 Mohm (300 K) memberi arus derau termal 12,87 fA/sqrt(Hz). Bila diganti jaringan-T dengan R_1 = 1 Mohm dan rasio pembagi M = 100, resistor R_1 memiliki arus derau termal 128,7 fA/sqrt(Hz) — tepat 10x (+20 dB) lebih bising, dan e_n op-amp ikut diperkuat 100x! Latihan: Hitung penalti jika dipakai M = 10.</p>
  <h4>Batas Cakupan</h4><p>Jaringan-T hanya dipilih bila ukuran fisik/ketersediaan resistor &gt; 1 Gohm atau kapasitansi parasit ujung-ke-ujung tidak bisa diatasi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan TIA dan memperkuat alasan kehati-hatian pada umpan balik multi-resistor. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jaringan-T untuk menggantikan resistor 10 Mohm dengan keyakinan bahwa derau termalnya sama saja dengan resistor 10 Mohm tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Noise Factor (F), Noise Figure (NF), Suhu Derau (T_e), dan Kaskade Friis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan metrik derau berbasis daya (F, NF, dan suhu derau ekuivalen T_e) serta menurunkan rumus kaskade Friis untuk sistem multi-tahap.</p>
  <details>
  <summary><h3>A. Definisi Eksak Noise Factor (F), Noise Figure (NF), dan Syarat Suhu Standar 290 K</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan F dan NF berdasarkan rasio SNR masukan terhadap keluaran pada suhu standar IEEE T_0 = 290 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F dan NF dari data kerapatan daya derau maupun dari tegangan RMS e_ni dan resistansi sumber R_s.</p>
  <h4>Poin bahasan</h4><p>Definisi F = SNR_in / SNR_out = (N_out / (G * N_in)); suhu referensi resmi IEEE T_0 = 290 K (bukan 300 K atau 298 K!); hubungan logaritmik NF = 10*log10(F); peringatan penting: NF tidak selalu cocok untuk sensor berimpedansi reaktif murni atau sistem non-matched.</p>
  <h4>Definisi &amp; notasi</h4><p>F = (e_s^2 + e_n^2 + i_n^2 * R_s^2) / e_s^2 = 1 + (e_n^2 + i_n^2 * R_s^2) / (4 * k_B * T_0 * R_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>NF (dB) = 10 * log10(F). Pada NF = 3,01 dB, F = 2,0 artinya penguat menambahkan derau tepat sama besar dengan derau termal sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat memiliki e_n = 0,895 nV/sqrt(Hz) dan i_n = 1,0 pA/sqrt(Hz) pada sumber R_s = 50 ohm (T_0 = 290 K, e_s = 0,895 nV/sqrt(Hz)). Didapat F = 1 + (0,895^2 + 0,05^2) / 0,895^2 = 2,003, sehingga NF = 3,02 dB. Latihan: Hitung NF bila e_n turun menjadi 0,3 nV/sqrt(Hz) pada R_s yang sama.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan NF paling akurat pada sistem berimpedansi terdefinisi; untuk op-amp impedansi tinggi umumnya e_n dan i_n lebih informatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bab perangkat analog ke standar telekomunikasi RF pada Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung NF pada suhu ruang 300 K atau memakai 20*log10(F) alih-alih 10*log10(F) (karena F adalah rasio daya!).</p>
  </details>

  <details>
  <summary><h3>B. Suhu Derau Ekuivalen (T_e) dan Keterkaitannya dengan F dan NF</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skala Kelvin untuk memperjelas resolusi pada sistem ultra-low-noise di mana NF mendekati 0,1 dB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara bolak-balik antara Noise Factor F, Noise Figure NF, dan suhu derau ekuivalen T_e.</p>
  <h4>Poin bahasan</h4><p>Definisi T_e sebagai suhu tambahan sumber R_s yang menghasilkan daya derau sama dengan penguat ideal tak berderau; alasan astronomi radio dan satelit memilih T_e dibanding NF; interpretasi fisik T_e &lt; 290 K pada penguat berderau rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>T_e = T_0 * (F - 1) (K); F = 1 + T_e / T_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada T_0 = 290 K: NF = 0,1 dB (F = 1,0233) -&gt; T_e = 6,76 K; NF = 0,5 dB -&gt; T_e = 35,4 K; NF = 1,0 dB -&gt; T_e = 75,1 K; NF = 3,0 dB -&gt; T_e = 288,7 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penerima radio memiliki NF = 0,8 dB (F = 10^0,08 = 1,2023). Suhu derau ekuivalennya adalah T_e = 290 * (1,2023 - 1) = 58,66 K. Jika antena diarahkan ke langit dingin (T_ant = 20 K), suhu sistem total menjadi T_sys = 20 + 58,66 = 78,66 K (jauh lebih sensitif daripada anggapan T_0 = 290 K!). Latihan: Tentukan NF bila T_e = 100 K.</p>
  <h4>Batas Cakupan</h4><p>Satuan T_e hanya mempermudah perhitungan daya termal ekuivalen dan tidak berarti suhu fisik transistor turun menjadi 58 K.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada perhitungan metode pengukuran Y-factor Bab 21. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira penguat dengan NF = 0,5 dB selalu memberikan rasio SNR yang sama ketika dihubungkan ke antena ruang angkasa dingin (20 K) vs. resistor suhu ruang (290 K).</p>
  </details>

  <details>
  <summary><h3>C. Noise Factor Atenuator Pasif (L = F pada Suhu T_0)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa memasang kabel rugi-rugi, filter pasif, atau switch analog sebelum penguat pertama secara langsung merusak NF sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Noise Figure komponen pasif disipatif dengan rugi penyisipan L (dB) pada suhu T_0 maupun suhu sembarang T_phys.</p>
  <h4>Poin bahasan</h4><p>Penurunan termodinamika: attenuator yang dijaga pada T_0 meredam sinyal dan derau sumber sebesar 1/L tetapi menginjeksikan derau termal sendiri (1 - 1/L)*k*T_0*B; kesetaraan eksak F = L (NF = Loss_dB) pada T_phys = T_0; rumus umum saat suhu attenuator berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada T_phys = T_0: F_pasif = L = 10^(Loss_dB / 10). Suhu umum: F_pasif = 1 + (L - 1) * (T_phys / T_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>NF_pasif(dB) = Loss_dB pada suhu 290 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kabel koaksial dengan rugi 2,5 dB berada sebelum penguat pertama yang memiliki NF = 1,0 dB (pada 290 K). Karena kabel adalah tahap 1, NF sistem total minimum langsung menjadi 2,5 + 1,0 = 3,5 dB (F_tot = L*F_amp = 1,778 * 1,259 = 2,239)! Memindahkan LNA ke depan kabel memangkas NF sistem kembali ke ~1,0 dB. Latihan: Hitung T_e attenuator 3 dB yang didinginkan ke 77 K.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk jaringan pasif dalam kesetimbangan termal tanpa komponen semikonduktor aktif.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada penempatan filter/switch front-end Bab 18 dan desain LNA Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter bandpass rugi 4 dB di depan penguat pertama untuk 'menghilangkan derau luar', padahal justru menaikkan lantai derau sistem sebesar +4 dB.</p>
  </details>

  <details>
  <summary><h3>D. Rumus Kaskade Friis untuk Sistem Penguat Multi-Tahap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan prinsip emas arsitektur penerima: tahap pertama mendominasi derau sistem selama penguatannya cukup tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Noise Factor total, suhu derau total, dan NF gabungan untuk rantai N blok kaskade dengan gain daya G_k dan faktor derau F_k.</p>
  <h4>Poin bahasan</h4><p>Penurunan rumus Harald T. Friis (1944); bentuk dalam suhu derau T_e,tot; syarat penggunaan Gain Daya Tersedia (available power gain) bukan sekadar gain tegangan saat impedansi antar-tahap berbeda; implikasi pemilihan komponen tahap 1 vs. tahap 2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_tot = F_1 + (F_2 - 1) / G_1 + (F_3 - 1) / (G_1 * G_2) + ... + (F_n - 1) / (G_1 * ... * G_{n-1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam suhu derau: T_e,tot = T_e1 + T_e2 / G_1 + T_e3 / (G_1 * G_2) + ... .</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rantai 3 tahap terdiri dari: LNA (G_1 = 20 dB = 100, NF_1 = 1,0 dB -&gt; F_1 = 1,259), mixer/filter (G_2 = -6 dB = 0,251, NF_2 = 6,0 dB -&gt; F_2 = 3,981), dan penguat IF (G_3 = 30 dB, NF_3 = 8,0 dB -&gt; F_3 = 6,310). Diperoleh F_tot = 1,259 + 2,981/100 + 5,310/(100*0,251) = 1,259 + 0,030 + 0,211 = 1,500 (NF_tot = 1,76 dB!). Latihan: Hitung ulang NF_tot jika G_1 hanya 10 dB.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati pada sistem tegangan op-amp dengan R_in != R_out: pastikan memakai faktor gain daya sejati atau langsung rujuk tegangan RTI ke masukan.</p>
  <h4>Keterkaitan</h4><p>Merupakan jantung analisis anggaran derau penerima RF pada Buku 16 dan sistem sensor Bab 17. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka NF (dalam dB) dan gain G (dalam dB) langsung ke dalam rumus kaskade Friis tanpa mengonversinya terlebih dahulu ke rasio linier.</p>
  </details>

  <details>
  <summary><h3>E. Kompromi Gain Tahap Pertama: Derau vs. Linearitas (IIP3 dan Saturasi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa memperbesar G_1 tanpa batas justru menghancurkan rentang dinamis ketika sinyal interferensi kuat hadir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi titik keseimbangan optimal antara penekanan NF sistem (butuh G_1 besar) dan pencegahan saturasi tahap berikutnya (butuh G_1 terbatas).</p>
  <h4>Poin bahasan</h4><p>Efek saturasi dan kompresi 1 dB pada tahap 2 bila G_1 terlalu besar; penurunan IIP3 kaskade berbanding terbalik dengan G_1; rentang praktis G_1 optimal (15 hingga 25 dB pada banyak penerima analog dan sensor).</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan linearitas (kaskade daya): 1 / IIP3_tot ~ 1 / IIP3_1 + G_1 / IIP3_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada saat NF_2/G_1 sudah jauh lebih kecil dari (F_1 - 1), tambahan gain pada G_1 hanya membuang headroom dinamis tanpa memperbaiki NF sistem secara berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika F_1 = 1,26 (NF = 1,0 dB) dan tahap 2 memiliki F_2 = 4,0 (NF = 6,0 dB), menaikkan G_1 dari 20 dB (100) ke 30 dB (1000) hanya memperbaiki NF_tot dari 1,10 dB menjadi 1,01 dB (hemat 0,09 dB!), tetapi mengurangi batas toleransi sinyal interferensi di tahap 2 sebesar tepat 10 dB! Latihan: Tentukan nilai G_1 minimum agar NF_tot &lt;= 1,25 dB.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap IIP3, IMD3, dan SFDR mixer RF dibahas dalam Buku 16.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke perhitungan Dynamic Range dan MDS di Bab 17. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih gain tahap pertama setinggi mungkin (misalnya 40 dB) untuk 'mengalahkan derau tahap kedua' pada lingkungan yang penuh sinyal interferensi besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Optimasi SNR, Dynamic Range (DR), MDS, dan ENOB ADC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan metrik derau analog (e_n, V_rms, NF) menjadi kinerja tingkat sistem: rasio sinyal-terhadap-derau (SNR), sinyal minimum terdeteksi (MDS), dan resolusi efektif konverter analog-ke-digital (ENOB).</p>
  <details>
  <summary><h3>A. Anggaran SNR Sistem Analog dan Titik Operasi Puncak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung SNR pada seluruh rantai sensor hingga masukan ADC serta mengidentifikasi tahap pembatas utama (bottleneck).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran derau lengkap dari sensor, kabel, penguat depan, dan filter guna memenuhi target SNR sistem.</p>
  <h4>Poin bahasan</h4><p>Definisi SNR_dB = 20*log10(V_sig,rms / V_n,rms); perbandingan puncak-ke-RMS (sinyal sinus vs. DC); perhitungan margin SNR untuk lingkungan kerja suhu maksimum; tabel alokasi anggaran derau per tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>SNR_tot = 20 * log10(V_sig,rms / sqrt(sum V_{n,k,rms}^2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal sinus penuh V_fs,pp, V_sig,rms = V_fs,pp / (2 * sqrt(2)) = 0,3536 * V_fs,pp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Target sistem adalah SNR &gt;= 80 dB pada sinyal sinus 2,0 V_pp (V_sig,rms = 0,7071 V rms). Batas derau maksimum total di masukan ADC adalah 0,7071 / 10^4 = 70,71 uV rms. Jika ADC menyumbang 30 uV rms dan referensi 20 uV rms, maka penguat analog hanya boleh menyumbang maksimal sqrt(70,71^2 - 30^2 - 20^2) = 60,83 uV rms! Latihan: Tentukan batas derau penguat jika target SNR dinaikkan menjadi 90 dB.</p>
  <h4>Batas Cakupan</h4><p>Selalu gunakan derau RMS untuk kedua pembilang dan penyebut; jangan mencampur V_pp sinyal dengan V_rms derau.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam studi kasus lengkap Bab 22. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships.</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan seluruh batas derau sistem hanya kepada op-amp sambil mengabaikan derau referensi tegangan dan derau kuantisasi ADC.</p>
  </details>

  <details>
  <summary><h3>B. Minimum Detectable Signal (MDS) dan Sensitivitas Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lantai derau sistem dengan sinyal paling lemah yang masih dapat dideteksi secara andal di atas derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MDS dalam dBm maupun mikrovolt RMS untuk lebar pita B dan batas SNR deteksi minimum tertentu.</p>
  <h4>Poin bahasan</h4><p>Definisi MDS (ambang SNR = 0 dB vs. ambang deteksi 10 dB); rumus k_B*T_0*B + NF + SNR_min; hubungan -174 dBm/Hz dengan lebar pita B; peranan penyempitan bandwidth filter untuk memulihkan sensitivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>MDS (dBm) = -173,98 dBm/Hz + 10*log10(B_Hz) + NF_dB + SNR_min_dB (pada T_0 = 290 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menyempitkan lebar pita B sebesar faktor 10x menurunkan MDS sebesar 10 dB (meningkatkan sensitivitas!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penerima instrumentasi memiliki NF = 4,0 dB, lebar pita B = 10 kHz (10*log10(10000) = 40 dB), dan mensyaratkan SNR_min = 10 dB untuk deteksi andal. MDS-nya adalah -173,98 + 40 + 4 + 10 = -119,98 dBm. Pada sistem 50 ohm, nilai ini setara tegangan V_rms = sqrt(10^(-119,98/10) * 1e-3 * 50) = 0,224 uV rms. Latihan: Hitung MDS bila lebar pita dipersempit ke 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pada sistem berimpedansi tinggi, MDS dinyatakan langsung dalam tegangan V_rms = SNR_min_lin * V_n,rms.</p>
  <h4>Keterkaitan</h4><p>Menjembatani instrumentasi analog ke definisi sensitivitas penerima RF di Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal lemah yang tenggelam di dalam derau pita lebar tidak mungkin dideteksi tanpa memperbesar penguatan; mempersempit B justru jauh lebih efektif.</p>
  </details>

  <details>
  <summary><h3>C. Dynamic Range (DR): Rasio Sinyal Maksimum terhadap Lantai Derau</h3></summary>
  <p><strong>Catatan:</strong> Membedakan Dynamic Range linear dari Spurious-Free Dynamic Range (SFDR) dan menjelaskan batas atas-bawah jendela kerja penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang dinamis (DR) dalam dB dan menentukan titik kompromi antara derau rendah dan kapasitas sinyal besar.</p>
  <h4>Poin bahasan</h4><p>Batas bawah DR ditentukan oleh lantai derau V_n,rms; batas atas ditentukan oleh clipping catu daya atau titik kompresi 1 dB (P1dB); perbedaan DR terhadap SNR pada amplitudo kecil; alasan DR tinggi menuntut tegangan catu lebih besar atau noise floor lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>DR_dB = 20 * log10(V_max,rms / V_n,rms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal sinus dengan batas rel catu +/-V_cc (ruang kepala V_oh): V_max,rms = (V_cc - V_oh) / sqrt(2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat audio beroperasi pada rel +/-15 V (swing maksimum +/-13 V, V_max,rms = 9,19 V rms) dan memiliki derau keluaran total V_n,rms = 25 uV rms pada pita 20 Hz-20 kHz. Dynamic Range-nya adalah DR = 20*log10(9,19 / 25e-6) = 111,3 dB. Jika catu daya diturunkan menjadi +/-5 V (swing +/-4 V, V_max,rms = 2,83 V rms) dengan derau yang sama, DR turun menjadi 101,1 dB (-10,2 dB). Latihan: Hitung V_n,rms maksimum agar DR &gt;= 120 dB pada catu +/-15 V.</p>
  <h4>Batas Cakupan</h4><p>DR linier tidak memperhitungkan distorsi harmonik intermodulasi (THD/SFDR) yang muncul dekat batas clipping.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan perancangan catu daya rendah derau dan driver ADC Bab 18. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan catu daya rendah (3,3 V single-supply) sambil menuntut Dynamic Range 120 dB tanpa menurunkan lantai derau ke skala sub-mikrovolt.</p>
  </details>

  <details>
  <summary><h3>D. Derau Kuantisasi ADC, Hubungan SNR-ke-ENOB, dan Pengaruh Oversampling</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tegangan derau analog dengan resolusi bit efektif sistem akuisisi data digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derau kuantisasi ideal q_LSB/sqrt(12), SINAD, ENOB, serta peningkatan bit efektif akibat oversampling (OSR).</p>
  <h4>Poin bahasan</h4><p>Persamaan SNR ideal ADC N-bit: SNR = 6,02*N + 1,76 dB; derau kuantisasi e_q = V_LSB / sqrt(12); konversi SNR ke ENOB = (SNR_dB - 1,76) / 6,02; keuntungan oversampling +3,01 dB (+0,5 bit) setiap pelipatan OSR sebesar 4x.</p>
  <h4>Definisi &amp; notasi</h4><p>V_LSB = V_FS / 2^N; V_nq,rms = V_LSB / sqrt(12); ENOB = (SNR_tot,dB - 1,76) / 6,02.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan SNR akibat oversampling: delta_SNR = 10 * log10(f_s / (2 * BW)) (dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC 16-bit (V_FS = 5,0 V) memiliki V_LSB = 76,29 uV dan derau kuantisasi V_nq = 22,02 uV rms (SNR ideal 98,08 dB). Jika penguat analog di depannya menyumbang 60 uV rms, total derau menjadi sqrt(22,02^2 + 60^2) = 63,91 uV rms sehingga SNR turun menjadi 20*log10(1,7678 / 63,91e-6) = 88,84 dB, dan ENOB turun ke (88,84 - 1,76)/6,02 = 14,46 bit! Latihan: Hitung ENOB bila derau analog ditekan ke 10 uV rms.</p>
  <h4>Batas Cakupan</h4><p>Aspek waktu sampling, clock jitter ADC, dan antarmuka digital SPI/LVDS bukan cakupan Buku 15 (dibahas pada rumpun Elektronika Digital).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam penganggaran derau rangkaian sensor-ke-ADC Bab 22. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships.</p>
  <h4>Kesalahan umum</h4><p>Membeli ADC 24-bit mahal tetapi menggandengkan penguat berderau 100 uV rms di depannya sehingga hanya memperoleh resolusi efektif 13-14 bit.</p>
  </details>

  <details>
  <summary><h3>E. Pendekatan Lock-In Amplifier dan Averaging Sinyal untuk Sinyal Terpendam Derau</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik pemulihan sinyal periodik lemah dari lautan derau pita lebar menggunakan penyaringan sangat sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan SNR sebesar sqrt(M) pada perataan M rekaman koheren serta peran konstanta waktu tau pada deteksi fasa-sensitif.</p>
  <h4>Poin bahasan</h4><p>Prinsip perataan M pengamatan sinkron (signal averaging: SNR naik sqrt(M) atau +10*log10(M) dB); konsep demodulasi lock-in analog pada frekuensi modulasi f_mod &gt;&gt; f_nc untuk sekaligus memotong derau 1/f; penentuan lebar pita setara ENBW = 1/(4*tau).</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan SNR averaging: delta_SNR = 10 * log10(M) (dB). Lock-in orde-1: ENBW = 1 / (4 * tau) (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan tau = 10 s, ENBW menyempit menjadi hanya 0,025 Hz sehingga sinyal nanovolt pun dapat diekstrak dari derau mikrovolt!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sinyal terukur memiliki SNR = -10 dB (derau 3,16x lebih besar dari sinyal). Dengan merata-rata M = 100 rekaman terpicu sinkron, SNR meningkat sebesar 10*log10(100) = +20 dB menjadi +10 dB! Untuk memperoleh SNR = +20 dB, dibutuhkan M = 1000 rekaman. Latihan: Hitung ENBW lock-in orde-1 jika tau = 2,5 s.</p>
  <h4>Batas Cakupan</h4><p>Rata-rata koheren hanya berhasil bila sinyal bersifat berulang dan memiliki pemicu (trigger) waktu yang stabil; sinyal acak tunggal tidak dapat dirata-rata.</p>
  <h4>Keterkaitan</h4><p>Terhubung kembali ke strategi penghindaran 1/f (chopper Bab 6) dan pengukuran laboratorium Bab 21. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merata-rata sinyal yang fasanya bergeser acak antar-pengukuran sehingga sinyal ikut teredam bersama derau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Teknik Desain Rangkaian Rendah Derau dan Pemilihan Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum aturan rekayasa praktis untuk memangkas derau pada tingkat skematik: pembatasan lebar pita, pemilihan nilai resistor, catu daya ultra-low-noise, dan bypass decoupling.</p>
  <details>
  <summary><h3>A. Pembatasan Lebar Pita Sedini Mungkin dan Penempatan Filter Anti-Aliasing</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap hertz pita berlebih di atas frekuensi sinyal hanya menyuntikkan daya derau putih tanpa menambah informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan penempatan filter LPF/BPF dan menghitung perbaikan SNR saat lebar pita disempitkan tepat di atas frekuensi sinyal maksimum.</p>
  <h4>Poin bahasan</h4><p>Hukum sqrt(B) untuk pengurangan derau putih; penempatan filter pasif setelah tahap penguatan pertama (bukan sebelumnya jika rugi penyisipan signifikan); filter anti-aliasing RC sederhana vs. Butterworth aktif (merujuk Buku 12); syarat batas f_c terhadap f_sig.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan tegangan derau RMS (derau putih): rasio = sqrt(ENBW_baru / ENBW_lama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurunkan lebar pita 100x (misalnya 1 MHz ke 10 kHz) memangkas derau putih RMS sebesar 10x (-20,0 dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian penguat audio memiliki bandwidth terbuka 500 kHz dengan derau keluaran putih 10 nV/sqrt(Hz). Tanpa filter, V_no,rms = 10e-9 * sqrt(1,571 * 500e3) = 8,86 uV rms. Memasang LPF RC orde-1 pada f_c = 25 kHz (ENBW = 39,27 kHz) menekan derau menjadi 1,98 uV rms (hemat 13,0 dB!). Latihan: Hitung penghematan dB tambahan jika dipakai LPF Butterworth orde-2 pada f_c = 25 kHz.</p>
  <h4>Batas Cakupan</h4><p>Desain rinci topologi Sallen-Key dan Multiple Feedback filter aktif berada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke fungsi ENBW Bab 2 dan filter aktif Buku 12. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal pita sempit (1 kHz) masuk ke ADC melalui penguat berlebar pita 10 MHz tanpa filter pembatas pita.</p>
  </details>

  <details>
  <summary><h3>B. Skala Impedansi Jaringan Umpan Balik: Menyeimbangkan Derau Termal dan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rasio R_f/R_1 menentukan gain tetapi nilai absolut R_f dan R_1 menentukan derau termal dan konsumsi arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai absolut resistor umpan balik yang meminimalkan derau termal sekaligus menjaga beban keluaran op-amp tetap linear.</p>
  <h4>Poin bahasan</h4><p>Skala resistor kecil (100 ohm - 2 kohm) untuk op-amp BJT ber-e_n rendah; batas arus keluaran maksimum op-amp agar distorsi THD tidak naik; efek pembebanan (loading) pada penguat berikutnya; penggunaan resistor metal film/thin film untuk menghindari excess noise.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi paralel efektif R_p = R_f || R_1; syarat dominansi op-amp: sqrt(4*k_B*T*R_p) &lt;= e_n / 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk op-amp e_n = 1,0 nV/sqrt(Hz) (300 K): R_p harus &lt;= (0,333e-9)^2 / (4*k_B*300) = 6,7 ohm (~10-50 ohm praktis) bila benar-benar ingin tak terpengaruh termal!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat non-inverting gain G = 10 memakai op-amp e_n = 3,0 nV/sqrt(Hz). Jika dipilih R_1 = 10 kohm dan R_f = 90 kohm (R_p = 9 kohm, e_Rp = 12,21 nV/sqrt(Hz)), derau resistor justru mendominasi 4x lipat op-amp! Mengubah menjadi R_1 = 200 ohm dan R_f = 1,8 kohm (R_p = 180 ohm, e_Rp = 1,73 nV/sqrt(Hz)) memangkas derau RTI total dari 12,57 menjadi 3,46 nV/sqrt(Hz) (-11,2 dB!). Latihan: Cek arus beban keluaran pada V_out = 2 V rms.</p>
  <h4>Batas Cakupan</h4><p>Pada sistem berdaya baterai ultra-low-power, resistor terlalu kecil tidak diizinkan sehingga harus dicari titik kompromi daya vs. derau.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip jaringan resistor Bab 4 dan derau op-amp Bab 14. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai resistor standar 10 kohm dan 100 kohm secara otomatis pada rangkaian op-amp ultra-low-noise 1 nV/sqrt(Hz).</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Teknologi Resistor, Kapasitor, dan Induktor Rendah Derau</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan pengadaan komponen pasif agar efek non-ideal seperti excess noise dan mikrofonik tidak merusak desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar spesifikasi komponen pasif (resistor, kapasitor, induktor) yang aman untuk jalur sinyal analog mikrovolt.</p>
  <h4>Poin bahasan</h4><p>Resistor thin-film / metal foil pada simpul sensitif (hindari carbon comp dan thick film bertegangan DC tinggi); kapasitor C0G/NP0 atau film polypropylene pada jalur sinyal dan filter (hindari X7R/Y5V mikrofonik); induktor berinti tertutup (shielded) untuk mencegah kopling medan magnet.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria praktis kapasitor sinyal: faktor disipasi D = tan(delta) &lt; 0,001 dan non-piezoelektrik (C0G/NP0 atau PP/PTFE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria praktis resistor jalur bias DC tinggi: NI &lt;= -30 dB (metal film / thin film / foil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada pembagi tegangan referensi 10 V ke 5 V, mengganti dua resistor thick film 0603 (NI = -15 dB) dengan thin film 0805 (NI = -40 dB) menurunkan derau lebih (excess noise) pada pita 0,1-10 Hz dari 1,26 uV rms menjadi 0,071 uV rms (perbaikan 25,0 dB). Latihan: Bandingkan ESR pada f = 10 kHz antara kapasitor C0G 1 nF dan X7R 1 nF.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan kapasitor elektrolit atau tantalum masih diperbolehkan di rel catu daya sebagai penyangga energi curah.</p>
  <h4>Keterkaitan</h4><p>Berakar pada pembahasan material resistor Bab 3 dan dielektrik kapasitor Bab 4. Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor keramik kelas 2 (X7R/X5R) langsung sebagai kapasitor integrator filter aktif atau umpan balik TIA.</p>
  </details>

  <details>
  <summary><h3>D. Catu Daya Ultra-Low-Noise: LDO, Filter LC/RC, dan Multiplier Kapasitansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghasilkan rel tegangan DC sunyi (puluhan nV/sqrt(Hz)) dari sumber switching yang bising.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tahap pasca-regulator menggunakan LDO rendah derau, filter RC/LC, atau rangkaian capacitance multiplier.</p>
  <h4>Poin bahasan</h4><p>Derau intrinsik regulator linear LDO standar (10-100 uV rms) vs. LDO ultra-low-noise (&lt; 1 uV rms); pemakaian capacitance multiplier transistor NPN/PNP sebagai filter aktif hemat ruang; peringatan resonansi LC tak teredam (damping) pada filter pasif catu.</p>
  <h4>Definisi &amp; notasi</h4><p>Capacitance multiplier: C_eff ~ (beta + 1) * C_B; redaman RC filter: f_c = 1 / (2*pi*R_B*C_B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meredam riak switching 500 kHz dengan filter LC (L = 10 uH, C = 10 uF, f_0 = 15,9 kHz): redaman orde-2 ideal ~ 20*log10((500/15,9)^2) = 59,9 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Catu daya switching menghasilkan riak 50 mV rms pada 200 kHz. Menempatkan LDO ultra-low-noise dengan PSRR 55 dB @ 200 kHz (faktor 562) menurunkan riak menjadi 88,9 uV rms. Menambahkan manik ferit (ferrite bead) dan kapasitor bypass 10 uF di dekat pin IC menekan riak lebih lanjut hingga di bawah 10 uV rms. Latihan: Hitung f_c capacitance multiplier dengan R_B = 1 kohm dan C_B = 100 uF.</p>
  <h4>Batas Cakupan</h4><p>Capacitance multiplier tidak memiliki regulasi tegangan aktif dan menimbulkan jatuh tegangan DC sebesar V_BE + I_load*R_B/beta.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis PSRR penguat Bab 8 dan tata letak catu Bab 19. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter LC pasif tanpa redaman (tanpa resistor seri atau elektrolit ESR moderat) sehingga memunculkan lonjakan resonansi di frekuensi potong f_0.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Decoupling Catu Daya dan Pengendalian Arus Balik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kapasitor decoupling benar-benar mengalihkan arus derau frekuensi tinggi ke bidang referensi lokal dengan induktansi parasit minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi nilai kapasitor decoupling dan penempatan via agar impedansi rel catu tetap rendah sepanjang pita kerja penguat.</p>
  <h4>Poin bahasan</h4><p>Frekuensi resonansi diri (SRF) kapasitor akibat induktansi parasit ESL; fenomena anti-resonansi ketika dua kapasitor berbeda nilai diparalelkan tanpa perencanaan; penempatan kapasitor sedekat mungkin dengan pin V+/V- IC menggunakan jalur pendek dan lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>f_SRF = 1 / (2 * pi * sqrt(ESL * C)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi f &gt; f_SRF, kapasitor berperilaku sebagai induktor sehingga impedansinya naik +20 dB/dekade!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kapasitor keramik 100 nF 0603 dengan induktansi pemasangan total (badan + jejak + via) ESL = 1,5 nH memiliki SRF = 1/(2*pi*sqrt(1,5e-9*100e-9)) = 13,0 MHz. Pada 100 MHz, kapasitor tersebut telah berubah menjadi induktor bernilai X_L = 0,94 ohm. Memasang kapasitor 1 nF (ESL = 1,0 nH, SRF = 50,3 MHz) membantu menekan impedansi pita atas. Latihan: Hitung SRF untuk 10 uF dengan ESL = 3 nH.</p>
  <h4>Batas Cakupan</h4><p>Tata letak PCB khusus sinyal digital berkecepatan tinggi berada di luar lingkup Buku 15.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 19 (Shielding, Grounding, dan Guard Ring). Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 11; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kapasitor decoupling beberapa sentimeter dari pin daya IC sehingga induktansi jalur membatalkan efektivitasnya di atas 10 MHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Perisai (Shielding), Pentanahan (Grounding), dan Guard Ring</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pertahanan fisik terhadap interferensi eksternal melalui kontrol kopling kapasitif (medan listrik), kopling induktif (medan magnet), ground loop, dan teknik guard ring pada PCB impedansi tinggi.</p>
  <details>
  <summary><h3>A. Kopling Kapasitif (Medan Listrik) dan Efektivitas Perisai Faraday</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan bagaimana tegangan AC eksternal (seperti jala-jala 50/60 Hz) menyuntikkan arus gangguan melalui kapasitansi parasit C_stray ke simpul input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus dan tegangan interferensi akibat kopling kapasitif serta merancang perisai Faraday yang benar.</p>
  <h4>Poin bahasan</h4><p>Model pembagi arus I_c = 2*pi*f*C_stray*V_ext; alasan simpul impedansi tinggi paling rentan terhadap medan listrik; penempatan perisai logam konduktif yang terhubung ke titik referensi sinyal (bukan sembarang bumi gedung!); perbedaan kabel koaksial vs. shielded twisted pair.</p>
  <h4>Definisi &amp; notasi</h4><p>V_int ~ V_ext * (j * omega * C_stray * R_in) / (1 + j * omega * C_stray * R_in).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk R_in = 1 Mohm, C_stray = 1 pF, dan medan jala-jala V_ext = 220 V rms @ 50 Hz: V_int = 220 * (2*pi*50*1e-12*1e6) = 69,1 mV rms!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memasang perisai logam sederhana memangkas kapasitansi parasit C_stray dari 1,0 pF menjadi 0,001 pF (turun 1000x atau -60 dB). Pada sensor R_in = 1 Mohm yang sama, interferensi 50 Hz langsung turun dari 69,1 mV rms menjadi 69,1 uV rms! Latihan: Hitung V_int bila R_in diturunkan ke 1 kohm tanpa perisai.</p>
  <h4>Batas Cakupan</h4><p>Perisai Faraday tipis (aluminium/tembaga) sangat efektif menahan medan listrik tetapi lemah terhadap medan magnet frekuensi rendah 50/60 Hz.</p>
  <h4>Keterkaitan</h4><p>Langsung melengkapi pemisahan derau intrinsik vs. eksternal Bab 1. Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 2 &amp; 6; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kotak perisai logam mengambang (tidak terhubung ke referensi sinyal) sehingga malah menjadi antena penggandeng tambahan.</p>
  </details>

  <details>
  <summary><h3>B. Kopling Induktif (Medan Magnet), Kabel Twisted Pair, dan Perisai Mumetal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hukum Faraday induksi tegangan loop V = -dPhi/dt akibat medan magnet dari transformator atau kabel daya arus besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan gangguan induksi magnetik pada loop kawat serta meminimalkannya melalui pengurangan luas loop dan lilitan kabel.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday V_ind = 2*pi*f*B*A*cos(theta); mengapa perisai tembaga/aluminium gagal pada medan magnet 50/60 Hz (skin depth besar); keampuhan kabel twisted pair (pembatalan fluks bolak-balik per setengah lilitan); perisai permeabilitas tinggi (mumetal/permalloy) untuk transformator dan sensor magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ind,rms = 2 * pi * f * B_rms * A_loop * cos(theta) (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mengecilkan luas loop A_loop sebesar 10x langsung menurunkan tegangan interferensi induksi sebesar 20 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Loop kabel sensor seluas A = 10 cm^2 (1e-3 m^2) terkena medan magnet bocor 50 Hz sebesar B = 10 uT (tegak lurus). Tegangan induksi yang muncul adalah V_ind = 2*pi*50*10e-6*1e-3 = 3,14 uV rms. Pada sinyal sensor 10 uV rms, SNR langsung hancur! Memilin kabel (twisted pair) dengan kerapatan tinggi mereduksi tegangan induksi hingga 30-50 dB. Latihan: Hitung V_ind pada frekuensi 1 kHz untuk luas loop yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perisai mumetal dapat kehilangan permeabilitas bila terbentur keras atau terkena medan magnet DC sangat kuat (saturasi).</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan penggunaan transformator penyesuai derau Bab 9. Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 2 &amp; 6; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membungkus kabel sensor dengan aluminium foil lalu heran mengapa hum magnetik 50 Hz dari transformator daya di sebelahnya tidak berkurang sedikit pun.</p>
  </details>

  <details>
  <summary><h3>C. Ground Loop, Arsitektur Star Grounding, dan Pemisahan Jalur Balik Arus</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana perbedaan potensial kecil di bidang massa muncul menjadi sinyal seri yang langsung mengotori penguat sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara pentanahan titik tunggal (single-point / star ground) untuk frekuensi rendah (&lt; 100 kHz) dan bidang massa utuh (solid ground plane) untuk frekuensi tinggi (&gt; 1 MHz).</p>
  <h4>Poin bahasan</h4><p>Mekanisme ground loop antara dua alat yang sama-sama terhubung ke bumi listrik; efek impedansi jalur bersama (common-impedance coupling) I_beban * Z_ground; aturan star ground pada sirkuit audio/presisi; pendekatan hibrida untuk mixed-signal analog-digital.</p>
  <h4>Definisi &amp; notasi</h4><p>V_err = I_return * sqrt(R_trace^2 + (2*pi*f*L_trace)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi 50 Hz, hambatan resistif R_trace dominan; di atas 10 kHz, induktansi jalur L_trace (~1 nH/mm) mulai mendominasi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Arus balik catu daya motor 1,0 A berbagi jalur tembaga sepanjang 5 cm (R_trace = 5 mohm) dengan titik referensi sensor. Jatuh tegangan DC/AC pada jalur bersama adalah 5,0 mV — menenggelamkan sinyal termokopel mikrovolt! Memisahkan jalur balik motor langsung ke titik star ground menghapus kesalahan tersebut sepenuhnya. Latihan: Hitung tegangan gangguan induktif bila arus 100 mA pada 100 kHz melewati jalur berinduktansi 20 nH.</p>
  <h4>Batas Cakupan</h4><p>Jangan membelah ground plane menjadi pulau-pulau terpisah jika ada sinyal cepat yang melintasi celah tersebut (akan memperbesar area loop!).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 8 (CMRR/pembatalan mode bersama) dan pengukuran lab Bab 21. Sumber: Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 3 &amp; 10; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan perisai kabel koaksial panjang ke ground di kedua ujung pada rangkaian frekuensi rendah 50/60 Hz sehingga justru menciptakan ground loop baru.</p>
  </details>

  <details>
  <summary><h3>D. Teknik Guard Ring pada PCB Impedansi Tinggi (Arus Bocor Picoampere)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengeliminasi arus bocor permukaan papan FR-4 yang mengacaukan TIA dan penguat elektrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang cincin pelindung (guard ring) yang dikemudikan pada potensial yang sama dengan simpul masukan impedansi tinggi.</p>
  <h4>Poin bahasan</h4><p>Resistivitas permukaan FR-4 nyata (~10^10 hingga 10^12 ohm pada kelembapan tinggi); munculnya arus bocor nanoampere/picoampere dari jalur rel +15 V terdekat; prinsip guard ring: menjaga beda potensial delta_V ~ 0 di sekitar pin masukan; larangan menutup guard ring dengan solder mask!</p>
  <h4>Definisi &amp; notasi</h4><p>I_leak = (V_adjacent - V_input) / R_surface.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika guard ring dikemudikan oleh tegangan ekuipotensial (selisih &lt; 1 mV dibanding selisih rel 15 V), arus bocor permukaan turun lebih dari 10.000 kali lipat!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jalur catu +15 V berjarak dekat dari pin input TIA dengan resistansi permukaan PCB R_surf = 10 Gohm (papan sedikit lembap). Arus bocor adalah I_leak = 15 V / 10e9 = 1,5 nA, yang tidak hanya memberi error DC raksasa namun juga menambah derau shot. Dengan menempatkan guard ring pada potensial V_in (selisih maks 0,5 mV), arus bocor turun ke 50 fA (turun 30.000x!). Latihan: Hitung arus bocor bila dipakai standoff PTFE (R_surf ~ 1e14 ohm).</p>
  <h4>Batas Cakupan</h4><p>Pembersihan sisa fluks solder (ultrasonic/isopropil alkohol) tetap wajib dilakukan agar tidak membentuk jembatan bocor konduktif.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada tata letak TIA fotodioda Bab 15 dan dioda ESD Bab 10. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggambar guard ring di PCB lalu membiarkannya tertutup solder mask atau lupa menghubungkannya ke sumber tegangan pengikut berimpedansi rendah.</p>
  </details>

  <details>
  <summary><h3>E. Efek Termoelektrik (Seebeck) dan Kebisingan Kontak Mekanis di Bawah 1 Hz</h3></summary>
  <p><strong>Catatan:</strong> Mengulas sumber derau DC/sub-Hz yang berasal dari perbedaan suhu antar-sambungan logam berbeda pada PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan offset termoelektrik parasit serta merancang tata letak simetris untuk meredam drift di bawah 0,1 Hz.</p>
  <h4>Poin bahasan</h4><p>Koefisien Seebeck tembaga-solder (~1-3 uV/C), tembaga-kovar kaki IC (~30-40 uV/C), dan oksida tembaga (&gt;100 uV/C); konveksi udara sebagai sumber fluktuasi acak pita sub-Hz; penempatan pasangan sambungan sedekat mungkin dan sejajar isotermal.</p>
  <h4>Definisi &amp; notasi</h4><p>V_th = S_AB * (T_1 - T_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua sambungan kovar-tembaga (35 uV/C) dengan beda suhu hanya 0,1 C, tegangan drift parasit sudah mencapai 3,5 uV!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Aliran udara AC ruangan mengembus secara asimetris pada dua kaki resistor input penguat presisi (pasangan tembaga-solder 3 uV/C), menimbulkan perbedaan suhu acak 0,2 C setiap beberapa detik. Tegangan drift terukur adalah 0,6 uV pp — jauh melampaui derau instrinsik op-amp 0,1-10 Hz (0,09 uV pp)! Menutup rangkaian dalam kotak plastik penahan angin (draft shield) langsung memulihkan stabilitas. Latihan: Hitung tegangan Seebeck untuk sambungan oksida (200 uV/C) pada delta_T = 0,05 C.</p>
  <h4>Batas Cakupan</h4><p>Fenomena Seebeck hanya memengaruhi frekuensi sangat rendah (&lt; 1 Hz) dan tidak terdeteksi oleh simulasi SPICE standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis derau pita 0,1-10 Hz Bab 6 dan pengujian kotak Faraday Bab 21. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan regulator tegangan panas di sebelah satu sisi input pasangan diferensial atau konektor sensor sehingga memicu gradien suhu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Simulasi Derau di SPICE (Analisis .noise di LTspice / ngspice)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan prosedur simulasi sirkuit .noise yang akurat, cara memvalidasi model makromodel vendor agar tidak tertipu model 'tanpa derau', dan integrasi derau RMS otomatis.</p>
  <details>
  <summary><h3>A. Sintaks Analisis .noise dan Interpretasi V(onoise) serta V(inoise)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja analisis linearisasi sinyal kecil SPICE untuk menghitung kontribusi derau semua komponen secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis direktif .noise yang tepat pada LTspice/ngspice dan mengekstrak kurva spektral V(onoise), V(inoise), dan kontribusi tiap komponen.</p>
  <h4>Poin bahasan</h4><p>Titik bias DC otomatis sebelum linierisasi; format direktif `.noise V(out) V_src dec 100 0.1 10MEG`; arti fisis V(onoise) (RTO) vs. V(inoise) (RTI); penggunaan Ctrl+Klik pada LTspice untuk menghitung integral RMS pada rentang plot; pemeriksaan tabel kontribusi teratas (top contributors).</p>
  <h4>Definisi &amp; notasi</h4><p>V(inoise) = V(onoise) / |V(out)/V_src|; satuan pada plot SPICE adalah V/sqrt(Hz) (atau A/sqrt(Hz)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pemilihan titik frekuensi per dekade: gunakan minimal 50-100 titik/dekade pada sapuan logaritmik agar puncak tajam dan lutut 1/f tidak terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada simulasi penguat inverting gain -10 (R_in = 1 kohm, R_f = 10 kohm) dengan sumber V_src = 1 V AC, plot V(onoise) bernilai 50 nV/sqrt(Hz) sehingga SPICE secara otomatis melaporkan V(inoise) = 5,0 nV/sqrt(Hz). Jika Anda lupa menempatkan V_src pada simpul sinyal masukan sebenarnya, V(inoise) akan bernilai keliru. Latihan: Tulis direktif .noise untuk menyapu pita 1 Hz hingga 1 MHz dengan 100 titik per dekade.</p>
  <h4>Batas Cakupan</h4><p>Analisis .noise murni berbasis sinyal kecil linear; derau switching non-linear (seperti pada chopper atau SMPS) memerlukan PSS/PNOISE di simulator RF/analog lanjutan.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan untuk memverifikasi hitungan tangan dari Bab 2 hingga Bab 15. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 5; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sapuan linear (lin) alih-alih logaritmik (dec) pada analisis .noise dari 0,1 Hz ke 10 MHz sehingga kurva 1/f hilang.</p>
  </details>

  <details>
  <summary><h3>B. Memvalidasi Makromodel Op-Amp Vendor: Tes Bangku e_n dan i_n</h3></summary>
  <p><strong>Catatan:</strong> Menjaga perancang agar tidak terjebak pada makromodel SPICE gratis yang lupa memodelkan derau termal, 1/f, atau arus derau i_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun dua rangkaian uji bangku (testbench) sederhana di SPICE untuk mengukur e_n(f) dan i_n(f) makromodel op-amp sebelum memakainya.</p>
  <h4>Poin bahasan</h4><p>Rangkaian uji e_n (penguat gain 100 dengan masukan dihubung singkat via resistor nol-derau/noiseless); rangkaian uji i_n (pengikut tegangan dengan resistor masukan noiseless sangat besar, mis. 10 Mohm); perbandingan langsung hasil plot SPICE terhadap datasheet; gejala makromodel cacat (kurva datar 0 atau tanpa 1/f).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor bebas derau di LTspice: tambahkan atribut `noiseless` setelah nilai resistansi (misalnya `R1 in 0 10Meg noiseless`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada uji i_n dengan R_in noiseless: i_n(f) = V(onoise) / R_in (selama R_in*i_n &gt;&gt; e_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat menguji makromodel op-amp di bangku e_n (gain = 100), keluaran pada 1 kHz terbaca 350 nV/sqrt(Hz) sehingga e_n = 3,5 nV/sqrt(Hz) (cocok datasheet!). Namun pada 10 Hz tetap terbaca 350 nV/sqrt(Hz) alih-alih 1000 nV/sqrt(Hz) seperti grafik datasheet: artinya makromodel tidak memodelkan sudut 1/f dan tidak sah dipakai untuk simulasi pita 0,1-10 Hz! Latihan: Rancang bangku uji i_n untuk op-amp FET ber-i_n = 2 fA/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Sebagian makromodel SPICE modern sudah mencantumkan parameter derau akurat; verifikasi selalu memakan waktu kurang dari 2 menit.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar sebelum desain PCB produksi. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 5; Analog Devices (2009), Tutorial MT-049: Single Op Amp Noise.</p>
  <h4>Kesalahan umum</h4><p>Langsung percaya pada hasil angka integrasi RMS simulasi SPICE padahal makromodel op-amp yang digunakan sama sekali tidak mengandung generator derau.</p>
  </details>

  <details>
  <summary><h3>C. Membangun Sumber Derau Sintetis (e_n, i_n, dan f_nc) dari Datasheet</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan solusi praktis ketika vendor tidak menyertakan makromodel derau yang akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data datasheet (e_nw, f_ncv, i_nw, f_nci) menjadi sub-rangkaian SPICE realistis menggunakan dioda atau parameter KF/AF.</p>
  <h4>Poin bahasan</h4><p>Trik klasik menggunakan dioda terbias maju 1 mA untuk membangkitkan derau putih/1/f; penyusunan parameter `.model Dn D(Is=1e-12 KF=... AF=1)` untuk meniru frekuensi sudut f_nc dengan tepat; penskalaan sumber dependen E/G/B agar bebas beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Shot noise dioda bias I_D = 1 mA -&gt; i_sh = 17,90 pA/sqrt(Hz). Gunakan E-source dengan faktor skala (e_nw / 17,90e-12) untuk mendapat e_nw tepat!</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter KF dioda untuk sudut f_nc: KF = 2 * q * f_nc (bila AF = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk meniru e_nw = 4,0 nV/sqrt(Hz) dengan f_nc = 20 Hz menggunakan dioda terbias 1,0 mA, faktor skala E-source adalah 4e-9 / 17,90e-12 = 223,5 dan parameter KF = 2 * 1,6022e-19 * 20 = 6,41e-18. Hasil simulasi .noise cocok sempurna dengan kurva datasheet pada seluruh pita 0,1 Hz - 10 MHz. Latihan: Hitung faktor skala dan KF untuk arus derau i_nw = 1,5 pA/sqrt(Hz) dengan f_nci = 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Metode ini khusus untuk analisis .noise domain frekuensi; untuk simulasi transien domain waktu (.tran) gunakan fungsi `white()` atau generator file PWL.</p>
  <h4>Keterkaitan</h4><p>Langsung melengkapi alur kerja simulasi jika model vendor tak tersedia. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 5; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai sumber tegangan acak `white()` di analisis .tran untuk memprediksi hasil .noise (fungsi .noise mengabaikan fungsi waktu `white()`).</p>
  </details>

  <details>
  <summary><h3>D. Simulasi Monte Carlo Toleransi dan Sapuan Suhu (.step temp)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi sensitivitas lantai derau terhadap variasi suhu operasi dan toleransi parameter transistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perintah `.step temp` dan sapuan nilai komponen untuk memetakan kasus terburuk (worst-case) derau sistem.</p>
  <h4>Poin bahasan</h4><p>Perintah `.step temp 0 85 25` di LTspice; pengamatan kenaikan derau termal sqrt(T) dan arus bocor/gelap eksponensial terhadap suhu; penggunaan perintah `.meas` untuk mencetak nilai integral RMS otomatis di log keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintaks integrasi otomatis: `.meas NOISE v_rms INTEG V(onoise) FROM 0.1 TO 10k` (atau menggunakan rentang eksplisit pada versi simulator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `.step param R_s dec 10 100 100k` untuk memplot kurva lembah Noise Figure NF vs. R_s secara langsung!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menjalankan `.step param R_s` dari 100 ohm hingga 100 kohm pada simulasi transistor BJT I_C = 100 uA menghasilkan kurva NF minimum tepat di sekitar R_opt ~ 4,1 kohm, mengonfirmasi rumus teoretis Bab 11 dengan galat &lt; 5%. Latihan: Tulis perintah `.meas` untuk merekam nilai V(inoise) tepat pada f = 1 kHz.</p>
  <h4>Batas Cakupan</h4><p>Pastikan seluruh parameter model memiliki ketergantungan suhu yang valid (misalnya `TC1` untuk resistor dan `XTI/EG` untuk arus gelap dioda).</p>
  <h4>Keterkaitan</h4><p>Memperkuat validasi desain sebelum fabrikasi prototipe dan pengujian Bab 21. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 5; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjalankan simulasi .noise pada suhu default SPICE 27 C padahal perangkat sensor bekerja di dalam ruang mesin bersuhu 85 C.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Hasil Simulasi SPICE dengan Perhitungan Tangan dan Batas Akurasi</h3></summary>
  <p><strong>Catatan:</strong> Membangun disiplin teknik memverifikasi simulator melalui hitung kasar (hand calculation) sebelum mempercayai grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa perbedaan hasil antara perhitungan analitik dan simulasi SPICE serta mendiagnosis sumber penyimpangan paling umum.</p>
  <h4>Poin bahasan</h4><p>Prosedur pemeriksaan 3 angka (lantai putih, sudut f_nc, dan integral total RMS); toleransi kewajaran (&lt; 15-20% atau &lt; 1,5 dB); penyebab selisih besar (kapasitansi parasit model, resistansi seri internal V_src, makromodel cacat, atau batas integrasi tidak sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif = |V_sim - V_calc| / V_calc * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika selisih melampaui 20%, tampilkan tabel komponen penyumbang terbesar di SPICE dan bandingkan satu per satu dengan suku pada persamaan analitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hitung tangan TIA (Bab 15) memprediksi V_no,rms = 42,5 uV rms pada pita 0-100 kHz, sedangkan simulasi SPICE memberikan 58,0 uV rms (+36,5%). Pemeriksaan kurva menemukan adanya peaking Bode 4 dB di dekat 120 kHz akibat kapasitansi masukan diferensial internal op-amp sebesar 6 pF yang belum dimasukkan dalam hitung tangan awal. Latihan: Susun daftar periksa 5 poin saat V_sim jauh lebih kecil dari V_calc.</p>
  <h4>Batas Cakupan</h4><p>Bila perhitungan tangan dan SPICE sudah cocok namun hasil prototipe lab jauh lebih besar, masalah hampir pasti berada pada interferensi eksternal (Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan sistematis menuju Bab 21 (Pengukuran Laboratorium). Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 5; Texas Instruments (2007), SLVA043B: Noise Analysis in Operational Amplifier Circuits, bagian 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak PCB setelah satu kali simulasi .noise berhasil tanpa pernah memeriksa kesesuaiannya dengan rumus analitik dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Teknik Pengukuran Derau di Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu praktik nyata pengukuran derau mikrovolt hingga nanovolt menggunakan osiloskop, penganalisis spektrum (SA/FFT), penguat depan terperisai, metode Y-factor, dan korelasi silang.</p>
  <details>
  <summary><h3>A. Pengukuran Pita 0,1-10 Hz dengan Osiloskop dan Rangkaian Filter Standar</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesulitan terbesar dalam mengukur derau sub-Hz: lantai derau osiloskop sendiri (~100 uV hingga mV) jauh lebih besar dari op-amp presisi (~nV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian penguat depan (gain 10.000x) dan filter bandpass 0,1-10 Hz untuk menampilkan derau nVpp di layar osiloskop biasa.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan sensitivitas vertikal osiloskop (1 mV/div); kebutuhan penguatan 80 dB (10.000x) sebelum masuk osiloskop; filter aktif/pasif HPF 0,1 Hz (konstanta waktu besar dengan kapasitor film low-leakage!) dan LPF orde-2/4 pada 10 Hz; jendela tangkap 10 detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gain G = 10.000x, derau 100 nVpp dari DUT tampil sebagai 1,0 mVpp di layar osiloskop (mudah dibaca dan jauh di atas lantai derau osiloskop!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu pengendapan awal (settling time) HPF 0,1 Hz: tau = 1/(2*pi*0,1) = 1,59 s; tunggu minimal 5*tau = 8 detik hingga 30 detik sebelum merekam!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: DUT op-amp memiliki spesifikasi 120 nVpp (0,1-10 Hz). Setelah dikuatkan G = 10.000x melalui penguat uji terperisai dalam kotak logam berdaya baterai, keluaran yang terbaca pada osiloskop adalah 1,20 mVpp. Dengan faktor krest 6,6, nilai RMS setara masukan adalah 18,2 nV rms. Latihan: Tentukan nilai R dan C untuk HPF orde-1 pada f_c = 0,1 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran wajib ditenagai baterai di dalam kotak logam terperisai (Faraday cage) agar bebas hum 50 Hz dan fluktuasi aliran udara AC.</p>
  <h4>Keterkaitan</h4><p>Langsung memvalidasi perhitungan pita 0,1-10 Hz Bab 6 dan deteksi popcorn Bab 7. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 6; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan probe osiloskop 10x langsung ke keluaran penguat gain-1 dan mengklaim angka 1,5 mVpp di layar sebagai derau intrinsik IC.</p>
  </details>

  <details>
  <summary><h3>B. Pengukuran Kerapatan Spektral dengan Penganalisis Spektrum (SA) dan FFT</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pembacaan daya dBm per Resolution Bandwidth (RBW) menjadi kerapatan spektral tegangan nV/sqrt(Hz) yang akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi ENBW filter RBW, koreksi detektor log/RMS, dan penormalan daya ke lebar pita 1 Hz saat membaca penganalisis spektrum.</p>
  <h4>Poin bahasan</h4><p>Tiga faktor koreksi utama SA tradisional: (1) normalisasi 10*log10(ENBW_RBW), (2) koreksi detektor logaritmik rata-rata (+2,51 dB pada detektor sampel/rata-rata log terhadap RMS sejati!), dan (3) faktor bentuk jendela FFT (Hanning ENBW = 1,5 bin); penggunaan mode RMS Averaging.</p>
  <h4>Definisi &amp; notasi</h4><p>PSD (dBm/Hz) = P_terukur(dBm) - 10*log10(ENBW_RBW) + K_detektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk detektor RMS sejati, K_detektor = 0 dB. Untuk detektor rata-rata logaritmik klasik pada derau Gaussian, K_detektor = +2,51 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penganalisis spektrum (50 ohm, detektor RMS) pada RBW = 100 Hz menampilkan lantai derau rata-rata sebesar -120,0 dBm. Dengan menganggap ENBW ~ RBW = 100 Hz (faktor 20 dB), kerapatan dayanya adalah -140,0 dBm/Hz. Dikonversi ke tegangan pada 50 ohm: e_n = sqrt(10^(-140/10) * 1e-3 * 50) = 22,36 nV/sqrt(Hz). Latihan: Ulangi jika memakai detektor log (+2,51 dB).</p>
  <h4>Batas Cakupan</h4><p>Selalu ukur lantai derau instrumen itu sendiri (input terminator 50 ohm) sebelum mengukur DUT guna memastikan margin &gt;= 10 dB.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis PSD Bab 2 dan verifikasi sudut 1/f Bab 6. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 9; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membaca langsung nilai dBm pada layar penganalisis spektrum tanpa menormalisasikannya ke RBW 1 Hz.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur Noise Figure dengan Metode Gain Langsung vs. Metode Y-Factor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode standar industri untuk mengukur Noise Figure penguat RF maupun pita lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung NF dari hasil pengukuran sumber derau terkalibrasi (ENR) menggunakan rumus metode Y-Factor.</p>
  <h4>Poin bahasan</h4><p>Metode gain langsung (cocok untuk NF tinggi, butuh gain diketahui presisi); metode Y-Factor menggunakan sumber derau terkalibrasi (dioda avalanche/noise diode) dengan Excess Noise Ratio ENR dalam dB; definisi Y = P_hot / P_cold; kalibrasi tahap penerima.</p>
  <h4>Definisi &amp; notasi</h4><p>Y = P_hot / P_cold (rasio linier daya keluaran saat sumber derau ON vs. OFF); ENR_lin = 10^(ENR_dB / 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>F = ENR_lin / (Y - 1); NF = 10 * log10(F) = ENR_dB - 10 * log10(Y - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sumber derau terkalibrasi memiliki ENR = 15,0 dB (ENR_lin = 31,62). Saat dihubungkan ke LNA dan penganalisis spektrum, daya derau naik dari -90,0 dBm (OFF) menjadi -77,5 dBm (ON) sehingga Y_dB = 12,5 dB (Y = 17,78). Didapat F = 31,62 / (17,78 - 1) = 1,884 sehingga NF = 2,75 dB. Latihan: Hitung Y_dB jika NF penguat sesungguhnya adalah 1,0 dB dengan ENR = 6,0 dB.</p>
  <h4>Batas Cakupan</h4><p>Bila NF DUT sangat rendah (&lt; 1 dB), gunakan sumber derau ber-ENR kecil (~5-6 dB) agar ketidakpastian kalibrasi tidak mendominasi hasil.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk pengujian Noise Figure LNA pada Buku 16. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 9; Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengukur Y-Factor memakai sumber derau ENR 15 dB tanpa mengkalibrasi derau instrumen penerima (second-stage correction).</p>
  </details>

  <details>
  <summary><h3>D. Teknik Korelasi Silang (Cross-Correlation) untuk Mengukur Derau di Bawah Lantai Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik canggih yang memungkinkan pengukuran sinyal derau sub-nV/sqrt(Hz) memakai dua kanal penguat biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip penghapusan derau instrumen yang tak berkorelasi melalui perataan spektrum silang dua kanal paralel.</p>
  <h4>Poin bahasan</h4><p>Dua kanal penguat A dan B bebas derau satu sama lain membaca DUT yang sama; spektrum silang S_AB = E[V_A * V_B*]; derau intrinsik penguat A dan B saling meniadakan sebanding dengan 1/sqrt(M) seiring bertambahnya jumlah rata-rata M; sementara derau DUT yang koheren tetap bertahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi lantai derau instrumen: delta_N_inst = 5 * log10(M) dB pada spektrum daya S_AB (faktor 1/sqrt(M) dalam daya, atau 1/M^(1/4) dalam tegangan RMS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menekan lantai derau instrumen sebesar 10 dB dalam daya (3,16x tegangan), diperlukan M = 100 kali rata-rata spektrum silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua penguat uji masing-masing memiliki lantai derau e_amp = 4,0 nV/sqrt(Hz) dan dipakai mengukur resistor 50 ohm (e_DUT = 0,90 nV/sqrt(Hz)). Dengan perataan M = 10.000 kali, kontribusi acak instrumen turun faktor (10.000)^(1/4) = 10x menjadi 0,40 nV/sqrt(Hz), memungkinkan pengukuran presisi e_DUT = 0,90 nV/sqrt(Hz)! Latihan: Hitung jumlah rata-rata M agar lantai 4 nV turun ke 1,0 nV.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan dua jalur catu daya dan perisai terpisah agar derau antar-kanal A dan B benar-benar independen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode korelasi statistik Bab 8 untuk kebutuhan metrologi presisi tinggi. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 9; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu catu daya bersama yang bising tanpa decoupler terpisah untuk kedua penguat kanal A dan B, sehingga derau catu menjadi berkorelasi dan tidak terhapus.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi Sistem Pengukuran Menggunakan Resistor Referensi Diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan cara termudah dan paling andal untuk memvalidasi kebenaran rantai pengukuran sebelum menguji DUT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji kalibrasi cepat memakai resistor metal-film presisi (mis. 1 kohm atau 10 kohm) pada suhu ruang terukur.</p>
  <h4>Poin bahasan</h4><p>Langkah uji nol (input dihubung singkat untuk lantai derau penguat uji); langkah uji resistor referensi (mengetahui pasti nilai 4kTR); perbandingan error antara pembacaan dan nilai teoretis (toleransi &lt; 5% atau 0,5 dB); identifikasi langsung masalah ENBW/gain.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pengukuran short memberi e_0 dan resistor referensi R_ref memberi e_meas, maka e_ref,terukur = sqrt(e_meas^2 - e_0^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi berhasil bila e_ref,terukur cocok dengan sqrt(4*k_B*T*R_ref) dalam batas +/-5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada suhu ruang T = 298 K (25 C), resistor metal film 10 kohm menghasilkan nilai teoretis e_th = 12,83 nV/sqrt(Hz). Jika sistem uji membaca short e_0 = 2,0 nV/sqrt(Hz) dan pada R_ref terbaca e_meas = 13,0 nV/sqrt(Hz), maka e_ref,terukur = sqrt(13^2 - 2^2) = 12,85 nV/sqrt(Hz) (galat hanya +0,16%!). Latihan: Tentukan berapa pembacaan e_meas yang diharapkan jika R_ref = 1 kohm.</p>
  <h4>Batas Cakupan</h4><p>Gunakan resistor metal film atau foil yang ditempatkan langsung di konektor BNC/SMA tertutup agar bebas interferensi 50 Hz.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hukum Johnson-Nyquist Bab 3 sebagai standar kalibrasi lab. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 9; Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah kalibrasi resistor standar sehingga kesalahan faktor gain 2x pada preamplifier tidak terdeteksi selama pengujian.</p>
  </details>

  <details>
  <summary><h3>F. Mengurangi Derau Lantai Alat Ukur dan Prosedur Pengurangan Kuadratur</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist troubleshooting ketika pembacaan laboratorium meleset jauh di atas prediksi teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur pengurangan kuadratur latar belakang instrumen serta memisahkan lonjakan EMI 50/60 Hz dari lantai derau putih.</p>
  <h4>Poin bahasan</h4><p>Aturan margin 10 dB (lantai alat ukur &lt;= 1/3 DUT); penggunaan pengurangan kuadratur e_DUT = sqrt(e_total^2 - e_lantai^2) hanya jika margin &gt;= 3 dB; cara mengenali garis harmonik 50/100/150 Hz pada FFT; protokol pengujian baterai di dalam kotak logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas minimum akurasi pengurangan latar belakang: e_total / e_lantai &gt;= 1,414 (+3 dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika e_total hanya 0,5 dB di atas lantai derau, ketidakpastian hasil pengurangan kuadratur melebihi 40%!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat DUT menghasilkan pembacaan total e_total = 10,0 nV/sqrt(Hz) sementara lantai derau preamplifier+SA adalah e_lantai = 6,0 nV/sqrt(Hz). Setelah dikurangi secara kuadratur, e_DUT = sqrt(100 - 36) = 8,0 nV/sqrt(Hz). Bila e_lantai diperbaiki menjadi 2,0 nV/sqrt(Hz), koreksi hanya berubah dari 10,0 menjadi 9,8 nV/sqrt(Hz) sehingga sangat andal. Latihan: Hitung e_DUT jika e_total = 5,2 dan e_lantai = 5,0 nV/sqrt(Hz), lalu komentar ketidakpastiannya.</p>
  <h4>Batas Cakupan</h4><p>Pengurangan kuadratur tidak sah diterapkan pada sinyal puncak-ke-puncak non-Gaussian atau derau popcorn.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian verifikasi praktis sebelum studi kasus integrasi Bab 22. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 6; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai V_pp rata-rata untuk mengurangkan derau latar belakang secara linier alih-alih pengurangan varians (RMS kuadrat).</p>
  </details>
</details>

<details>
<summary><h2>Bab 22: Studi Kasus Terintegrasi dan Transisi ke Penguat RF LNA (Buku 16)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh materi Buku 15 dalam tiga studi kasus perancangan lengkap (jembatan strain gauge, TIA fotodioda, dan preamplifier audio) serta menyusun jembatan konseptual menuju Buku 16.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Front-End Jembatan Strain Gauge DC (Pita 0,1-10 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran derau lengkap untuk sensor timbangan presisi berbasis jembatan Wheatstone 350 ohm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang dan memverifikasi penguat depan DC untuk jembatan 350 ohm agar mencapai resolusi efektif &gt;= 16 bit pada sinyal penuh 10 mV.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi sensor (R_s = 350 ohm, e_s = 2,41 nV/sqrt(Hz), sinyal skala penuh 10 mV); perbandingan op-amp BJT rendah f_nc vs. chopper; pilihan resistor metal foil; perhitungan total V_n,rms(0,1-10 Hz) dan konversi 6,6*sigma; pengecekan syarat ENOB dan DR.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas derau untuk resolusi 16-bit bebas-kedip (noise-free): V_pp &lt;= 10 mV / 2^16 = 152,6 nVpp (V_rms &lt;= 23,1 nV rms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ENBW pita 0,1-10 Hz: kontribusi termal jembatan 350 ohm sendiri adalah 2,41 * sqrt(9,9) = 7,58 nV rms (50,0 nVpp).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memilih penguat chopper presisi dengan e_nw = 5,0 nV/sqrt(Hz) (f_nc ~ 0 Hz) menghasilkan V_n,amp = 5,0 * sqrt(9,9) = 15,73 nV rms. Digabung dengan jembatan: V_tot,rms = sqrt(7,58^2 + 15,73^2) = 17,46 nV rms (115,2 nVpp &lt; 152,6 nVpp!). Sistem berhasil memenuhi target 16 bit bebas-kedip! Latihan: Hitung mengapa op-amp CMOS biasa dengan f_nc = 500 Hz gagal total pada studi kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Efek drift termoelektrik Seebeck di luar 0,1 Hz wajib ditekan melalui tata letak simetris (Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3, 6, 8, 14, 17, dan 19 dalam satu alur desain nyata. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 7 &amp; 10; Analog Devices (2009), Tutorial MT-048: Op Amp Noise Relationships.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan op-amp ber-e_n 1 nV/sqrt(Hz) tetapi ber-f_nc tinggi atau mengabaikan efek termoelektrik kaki sensor.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Penguat Transimpedansi Fotodioda PIN 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Merancang penerima optik sensitivitas tinggi berbasis fotodioda PIN dan memverifikasi keseimbangan termal R_f vs. peaking C_in.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai R_f, C_f, dan memilih op-amp JFET/CMOS terbaik untuk mendeteksi pulsa optik arus puncak 100 nA pada lebar pita 100 kHz.</p>
  <h4>Poin bahasan</h4><p>Target lebar pita f_p = 100 kHz; C_dioda = 20 pF, C_in total = 30 pF; penentuan R_f = 100 kohm (i_Rf = 407 fA/sqrt(Hz)) dan C_f = 15,9 pF; pilihan op-amp (e_n = 4,5 nV/sqrt(Hz), GBW = 50 MHz); perhitungan total I_n,rms pada 0-100 kHz dan SNR.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi termal R_f terintegrasi (ENBW = 157,1 kHz): I_Rf = 407e-15 * sqrt(157100) = 161,3 pA rms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontribusi e_n*C_in pada 0-100 kHz: I_ne ~ 4,5e-9 * 2*pi * 30e-12 * sqrt((1e5)^3 / 3) = 15,49 pA rms (lebih kecil dari R_f!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Total arus derau RTI pada pita 100 kHz adalah sqrt(161,32^2 + 15,49^2) = 162,06 pA rms. Dengan sinyal puncak I_p = 100 nA, SNR mencapai 20*log10(100e-9 / 162,06e-12) = 55,81 dB. Jika fotodioda diganti versi berkapasitansi kecil C_dioda = 2 pF (C_in = 10 pF), I_ne turun 3x menjadi 5,16 pA rms sehingga I_tot = 161,40 pA rms (SNR = 55,84 dB); pada desain 100 kHz ini R_f sudah mendominasi penuh. Latihan: Ulangi verifikasi stabilitas C_f = sqrt(C_in / (2*pi*R_f*GBW)).</p>
  <h4>Batas Cakupan</h4><p>Efek saturasi akibat cahaya latar belakang DC lingkungan harus ditangani dengan filter optik atau AC coupling.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2, 10, 12, 15, dan 18 menjadi satu sistem lengkap. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 9; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoptimalkan resistor umpan balik R_f tanpa menurunkan kapasitansi masukan C_in dan e_n op-amp pada TIA pita lebar.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Preamplifier Audio Mikrofon Dinamis 200 ohm</h3></summary>
  <p><strong>Catatan:</strong> Merancang front-end ultra-low-noise untuk mikrofon dinamis impedansi rendah menggunakan pasangan BJT diskrit dan op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arus kolektor optimal I_C,opt dan membandingkan kinerja BJT diskrit terhadap op-amp terintegrasi untuk sumber 200 ohm.</p>
  <h4>Poin bahasan</h4><p>Impedansi mikrofon R_s = 200 ohm (e_s = 1,80 nV/sqrt(Hz) pada 290 K); pita audio 20 Hz - 20 kHz (B = 19.980 Hz, V_s,rms = 254,5 nV rms); penentuan I_C,opt BJT untuk beta = 250; perbandingan NF terhadap op-amp JFET dan BJT komersial.</p>
  <h4>Definisi &amp; notasi</h4><p>I_C,opt = (V_T / R_s) * sqrt(beta) = (0,02585 / 200) * sqrt(250) = 2,04 mA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target desain profesional: Noise Figure NF &lt;= 2,0 dB (equivalent input noise EIN &lt;= -129 dBu pada pita 20 kHz!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memakai pasangan diferensial BJT rendah derau (r_bb' = 4 ohm per transistor, beta = 250) pada I_C = 2,0 mA per sisi menghasilkan e_n = sqrt(2 * 4*k_B*300 * (4 + 6,46)) = 0,589 nV/sqrt(Hz) dan i_n = sqrt(2 * 2*q*I_B) = 2,26 pA/sqrt(Hz) (dua sisi paralel). Dengan e_s(290 K) = 1,790 nV/sqrt(Hz), total RTI e_ni = sqrt(1,790^2 + 0,589^2 + (2,26e-12*200)^2) = 1,938 nV/sqrt(Hz), menghasilkan NF = 0,69 dB! Latihan: Hitung NF bila digunakan op-amp JFET dengan e_n = 6,0 nV/sqrt(Hz).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan distorsi penguat daya speaker Kelas A/B/D berada pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3, 9, 11, 14, dan 16 dalam konteks audio presisi. Sumber: Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7; Ott (2009), Electromagnetic Compatibility Engineering (Wiley, ISBN 978-0-470-18930-6), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi derau termal resistor pengatur gain R_G pada arsitektur mikrofon (R_G harus bernilai hanya beberapa ohm hingga puluhan ohm pada gain 60 dB!).</p>
  </details>

  <details>
  <summary><h3>D. Daftar Periksa Audit Derau Akhir Sebelum Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar periksa 10 langkah yang wajib dilalui perancang sebelum mengirim berkas PCB ke fabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan desain rendah derau secara menyeluruh dari pemilihan komponen hingga rencana pengujian laboratorium.</p>
  <h4>Poin bahasan</h4><p>Verifikasi 10 poin: (1) pemisahan derau intrinsik vs. interferensi; (2) kesesuaian R_opt dan teknologi transistor; (3) batas 1/f f_nc; (4) derau termal resistor &amp; NI; (5) pembatasan ENBW; (6) C_in &amp; noise gain peaking; (7) PSRR/CMRR catu &amp; decoupling; (8) shielding/star ground/guard ring; (9) validasi model SPICE; (10) rencana kalibrasi lab.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kriteria lulus: kontribusi derau sistem &lt;= 80% dari anggaran maksimum (margin 2 dB) pada suhu operasi tertinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan setiap asumsi suhu T, lebar pita ENBW, dan rasio puncak-ke-RMS (6,0x atau 6,6x) di laporan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika batas maksimum desain adalah 100 uV rms, menetapkan margin 2 dB menurunkan target internal ke 100 / 10^(2/20) = 79,4 uV rms. Saat produksi massal mengalami variasi toleransi +/-15% antar-unit, seluruh perangkat tetap lolos uji. Latihan: Terapkan daftar periksa 10 poin ini pada salah satu rangkaian sensor proyek Anda.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa berfokus pada derau analog kontinu dan tidak mencakup kepatuhan regulasi EMC emisi teradiasi FCC/CE secara penuh.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kaidah Buku 15 dari Bab 1 hingga Bab 21. Sumber: Kay (2012), Operational Amplifier Noise (Newnes, ISBN 978-0-7506-8525-2), Bab 10; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 7 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim papan ke pabrik setelah simulasi ruang 27 C lulus tipis (margin 0 dB) tanpa memikirkan suhu tinggi dan variasi unit.</p>
  </details>

  <details>
  <summary><h3>E. Peta Transisi Konseptual menuju Buku 16: Penguat RF Low Noise (LNA) dan Mixer</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 15 dengan memperlihatkan parameter baru yang muncul saat memasuki frekuensi radio ratusan MHz hingga puluhan GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara konsep e_n, i_n, R_opt, dan Friis pada Buku 15 dengan konsep Smith Chart, parameter-S, dan mixer pada Buku 16.</p>
  <h4>Poin bahasan</h4><p>Peralihan dari impedansi murni resistif R_opt menuju impedansi kompleks Z_opt pada Smith Chart; korelasi silang kuat e_n-i_n akibat C_gd/C_bc; peran degenerasi induktif lossless (L_s) untuk menyamakan power match dan noise match sekaligus; noise figure minimum RF (NF_min, R_n, Gamma_opt); konversi noise figure pada mixer (SSB vs. DSB).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter noise lingkaran Smith Chart: F = F_min + (4 * r_n * |Gamma_s - Gamma_opt|^2) / ((1 - |Gamma_s|^2) * |1 + Gamma_opt|^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan dasar: F_min, R_n, dan Gamma_opt adalah ekivalen frekuensi tinggi dari NF_min, e_n, dan R_opt yang dipelajari pada Bab 9!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Transisi dari sistem sensor pita 100 kHz ke LNA 2,4 GHz mengubah cara penyesuaian sumber: di Buku 15 kita cukup memilih transistor sehingga R_opt ~ R_s; di Buku 16 kita menjaga Z_s = 50 ohm dan menyisipkan jaringan LC / induktor sumber agar impedansi yang dilihat transistor tepat sama dengan Z_opt (misalnya 35 + j28 ohm). Latihan: Bandingkan persamaan korelasi kompleks Bab 9 Subbab E dengan bentuk parameter-S di atas.</p>
  <h4>Batas Cakupan</h4><p>Seluruh penurunan detail lingkaran stabilitas, Smith Chart, dan analisis mixer RF dikerjakan lengkap pada Buku 16.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 15 dan jembatan kurikuler ke Buku 16 (Penguat RF Low Noise (LNA) dan Mixer). Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Analysis and Design of Analog Integrated Circuits (5th ed., Wiley, ISBN 978-0-470-24599-6), Bab 11; Motchenbacher &amp; Connelly (1993), Low-Noise Electronic System Design (Wiley, ISBN 978-0-471-57742-3), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus sederhana i_n/e_n tanpa korelasi silang atau melupakan penyesuaian daya (S11) saat merancang penguat di atas 100 MHz.</p>
  </details>
</details>

<h2>Referensi Primer Utama</h2>
<ul>
  <li>Motchenbacher, C. D., &amp; Connelly, J. A. (1993). <em>Low-Noise Electronic System Design</em>. Wiley-Interscience. ISBN 978-0-471-57742-3.</li>
  <li>Kay, A. (2012). <em>Operational Amplifier Noise: Techniques and Tips for Analyzing and Reducing Noise</em>. Newnes / Elsevier. ISBN 978-0-7506-8525-2.</li>
  <li>Gray, P. R., Hurst, P. J., Lewis, S. H., &amp; Meyer, R. G. (2009). <em>Analysis and Design of Analog Integrated Circuits</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-0-470-24599-6.</li>
  <li>Ott, H. W. (2009). <em>Electromagnetic Compatibility Engineering</em>. John Wiley &amp; Sons. ISBN 978-0-470-18930-6.</li>
  <li>Texas Instruments (2007). <em>SLVA043B: Noise Analysis in Operational Amplifier Circuits</em>.</li>
  <li>Analog Devices (2009). <em>Tutorial MT-047: Op Amp Noise</em>; <em>MT-048: Op Amp Noise Relationships: 1/f Noise, RMS Noise, and Equivalent Noise Bandwidth</em>; <em>MT-049: Single Op Amp Noise</em>.</li>
  <li>Johnson, J. B. (1928) &amp; Nyquist, H. (1928). Thermal agitation of electricity in conductors / Thermal agitation of electric charge in conductors. <em>Physical Review</em>, 32, 97-113.</li>
</ul>
