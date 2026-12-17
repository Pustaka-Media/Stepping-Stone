<h1>Feedback dan Stabilitas: Bode Plot dan Margin</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>04. KELISTRIKAN</code> &rsaquo; Cabang <code>01. Elektronika, Semikonduktor, dan Mikroelektronika</code> &rsaquo; Rumpun <code>Elektronika Analog dan Penguat</code> &rsaquo; <code>Blueprint Buku 13.md</code>.</p>
<p><strong>Ringkasan &amp; Batas Cakupan:</strong> Panduan komprehensif mengenai teori umpan balik negatif, pemodelan Bode plot, margin fasa dan penguatan, analisis Rate of Closure (ROC), injeksi loop gain Middlebrook/Tian di SPICE, root locus, kompensasi eksternal op-amp dan TIA, stabilitas beban kapasitif, reference buffer ADC, LDO, CFB, pengukuran laboratorium uji gelombang kotak serta FRA, hingga layout PCB dan studi kasus perbaikan osilasi.</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Insinyur elektronika analog, perancang PCB presisi, teknisi laboratorium, dan mahasiswa tingkat akhir teknik elektro yang telah memahami dasar rangkaian op-amp ideal, bilangan kompleks, serta transformasi Laplace dasar.</p>

<h2>Daftar Bab Buku 13</h2>
<ul>
  <li>Bab 1: Fondasi Sistem Umpan Balik Negatif dan Fungsi Alih Loop (5 subbab)</li>
  <li>Bab 2: Bode Plot: Asimtot Magnitudo, Fasa, Kutub, dan Nol (5 subbab)</li>
  <li>Bab 3: Margin Stabilitas: Phase Margin, Gain Margin, dan Overshoot (5 subbab)</li>
  <li>Bab 4: Analisis Rate of Closure (ROC) pada Kurva Bode (5 subbab)</li>
  <li>Bab 5: Gain-Bandwidth Product, Kompensasi Kutub Dominan, dan Op-Amp Dekompensasi (5 subbab)</li>
  <li>Bab 6: Kriteria Kestabilan Nyquist dan Polar Plot (5 subbab)</li>
  <li>Bab 7: Metode Injeksi Loop Gain (Middlebrook dan Tian) di SPICE (5 subbab)</li>
  <li>Bab 8: Diagram Root Locus dan Pergerakan Kutub Sistem (5 subbab)</li>
  <li>Bab 9: Teknik Kompensasi Dominan-Pole, Lag, dan Lead (5 subbab)</li>
  <li>Bab 10: Kompensasi Eksternal pada Rangkaian Op-Amp Praktis (5 subbab)</li>
  <li>Bab 11: Stabilitas Penguat Transimpedansi (TIA) dan Kapasitansi Dioda (6 subbab)</li>
  <li>Bab 12: Beban Kapasitif: Kabel Koaksial, Input ADC, dan Jaringan Isolasi (5 subbab)</li>
  <li>Bab 13: Stabilitas Komparator, Penguat Multitahap, dan Loop Komposit (5 subbab)</li>
  <li>Bab 14: Stabilitas Umpan Balik pada Regulator Linier (LDO) dan Catudaya (5 subbab)</li>
  <li>Bab 15: Kompensasi Penguat Current-Feedback (CFB) dan Batasan $R_F$ (5 subbab)</li>
  <li>Bab 16: Stabilitas Reference Buffer ADC dan Penguat Driver Sample-and-Hold (5 subbab)</li>
  <li>Bab 17: Pengukuran Stabilitas Eksperimental: Step Response, FRA, dan Uji Peaking (6 subbab)</li>
  <li>Bab 18: Layout PCB, Parasitik Jalur, dan Decoupling untuk Stabilitas Loop (5 subbab)</li>
  <li>Bab 19: Studi Kasus Perbaikan Osilasi pada Rangkaian Analog Nyata (5 subbab)</li>
  <li>Bab 20: Daftar Periksa Audit Stabilitas Produksi dan Transisi ke Penguat Instrumentasi (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Sistem Umpan Balik Negatif dan Fungsi Alih Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan konsep dasar umpan balik negatif pada penguat analog, membedakan open-loop gain, closed-loop gain, loop gain, signal gain, dan noise gain, serta menetapkan demarkasi terhadap buku tetangga (Buku 09 fondasi op-amp, Buku 12 filter & osilator, Buku 14 penguat instrumentasi).</p>
  <details>
  <summary><h3>A. Anatomi Blok Diagram Umpan Balik Black dan Loop Gain</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sistem umpan balik klasik dengan blok penguat maju $A_{ol}(s)$ dan jaringan umpan balik $\beta(s)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan penguatan lingkar tertutup $A_{cl}(s)$ serta mendefinisikan *loop gain* $T(s)=A_{ol}(s)\beta(s)$ sebagai penentu utama kestabilan.</p>
  <h4>Poin bahasan</h4><p>Model ideal Harold S. Black (1927); konsep *desensitivity factor* $(1+A_{ol}\beta)$; perbandingan penguatan *open-loop* ($A_{ol}$), *closed-loop* ($A_{cl}$), dan *loop gain* ($T$); demarkasi Buku 13 terhadap Buku 09 (op-amp dasar) dan Buku 12 (filter aktif & osilator).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop gain $T(s)=A_{ol}(s)\beta(s)$ (atau return ratio); faktor desensi $D(s)=1+T(s)$; fraksi umpan balik $\beta(s)=V_{fb}(s)/V_{out}(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$A_{cl}(s) = \frac{A_{ol}(s)}{1 + A_{ol}(s)\beta(s)} = \frac{1}{\beta(s)} \cdot \frac{T(s)}{1+T(s)}$. Saat $|T(s)| \gg 1$, berlaku $A_{cl}(s) \approx 1/\beta(s)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp dengan $A_{ol}=10^5$ ($100\text{ dB}$) dikonfigurasi non-inverting $R_f=9\text{ k}\Omega$, $R_g=1\text{ k}\Omega$ sehingga $\beta=0{,}1$ dan ideal $1/\beta=10$. Loop gain $T=10^4$ ($80\text{ dB}$) dan penguatan aktual $A_{cl}=10^5/10001=9{,}9990$ (galat $-0{,}01\%$). Latihan: Hitung galat penguatan DC jika $A_{ol}$ turun menjadi $10^3$ ($60\text{ dB}$) pada konfigurasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Analisis terbatas pada model blok unilateral linear time-invariant (LTI); umpan balik dua arah (bilateral) dan analisis Return Ratio Middlebrook dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep umpan balik dasar dari Buku 09 dan menjadi fondasi seluruh analisis Bode Plot pada Bab 2 sampai Bab 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penguatan sinyal ($A_{cl}$) dengan *loop gain* ($T$), padahal stabilitas hanya ditentukan oleh $1+A_{ol}(s)\beta(s)=0$.</p>
  </details>
  <details>
  <summary><h3>B. Signal Gain vs Noise Gain ($1/\beta$) pada Konfigurasi Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa penguat inverting dan non-inverting dengan rasio resistor sama memiliki kestabilan yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *signal gain* ($V_{out}/V_{in}$) dan *noise gain* ($G_n = 1/\beta$) untuk topologi inverting, non-inverting, dan summing amplifier.</p>
  <h4>Poin bahasan</h4><p>Pengertian *noise gain* menurut Analog Devices MT-033; mengapa derau tegangan dan tegangan offset dikalikan oleh $G_n$, bukan oleh *signal gain*; kesamaan $G_n = 1+Z_f/Z_i$ untuk inverting dan non-inverting; grafik perpotongan kurva $A_{ol}$ dan $1/\beta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Noise gain: $G_n(s) = 1/\beta(s) = 1 + Z_f(s)/Z_i(s)$ untuk penguat op-amp standar. Signal gain inverting: $-Z_f/Z_i$; non-inverting: $1+Z_f/Z_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Loop gain dalam domain dB: $20\log_{10}|A_{ol}\beta| = 20\log_{10}|A_{ol}| - 20\log_{10}|1/\beta|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat inverting $R_f=10\text{ k}\Omega$, $R_i=10\text{ k}\Omega$ memiliki *signal gain* $-1$ ($0\text{ dB}$), namun *noise gain* $1/\beta = 1 + 10/10 = 2$ ($+6\text{ dB}$). Artinya, op-amp terkompensasi stabil pada $G_n \ge 2$ tetap stabil pada penguat inverting $-1$. Latihan: Tentukan *noise gain* dari penguat inverting penjumlah 3 kanal dengan $R_f=10\text{ k}\Omega$ dan $R_1=R_2=R_3=10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan derau termal atau flicker di dalam transistor input (dibahas di Buku 15).</p>
  <h4>Keterkaitan</h4><p>Dasar langsung metode *Rate of Closure* pada Bab 4 dan analisis *gain-bandwidth* pada Bab 5. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menguji stabilitas penguat inverting $-1$ menggunakan kurva penguatan $0\text{ dB}$ alih-alih kurva *noise gain* $+6\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Umpan Balik Negatif pada Distorsi, Impedansi, dan Lebar Pita</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi manfaat utama umpan balik negatif sebelum memasuki syarat kestabilannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reduksi distorsi harmonik, perubahan impedansi masukan/keluaran, dan pelebaran pita frekuensi akibat *loop gain* $T$.</p>
  <h4>Poin bahasan</h4><p>Empat topologi umpan balik (series-shunt, shunt-shunt, series-series, shunt-series); efek $(1+T)$ terhadap $Z_{in}$ dan $Z_{out}$; reduksi sensitivitas terhadap drift komponen aktif; trade-off *gain-bandwidth* konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-loop output impedance (voltage-series): $Z_{out,cl} = Z_o/(1+T)$; bandwidth diperluas: $f_{H,cl} = f_p(1+T_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Distorsi harmonik tertutup: $D_{cl} = \frac{D_{ol}}{1+A_{ol}\beta}$. Impedansi masukan series: $Z_{in,cl}=Z_{in}(1+T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tahap penguat memiliki $Z_o=100\ \Omega$, $A_{ol}=1000$, $\beta=0{,}1$ ($T=100$). Impedansi keluaran turun drastis menjadi $Z_{out,cl}=100/101=0{,}99\ \Omega$. Latihan: Jika $Z_o$ op-amp adalah $150\ \Omega$ pada $1\text{ MHz}$ saat $T$ turun ke $10$, hitung $Z_{out,cl}$ pada frekuensi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Reduksi distorsi hanya berlaku untuk frekuensi di mana *loop gain* masih besar ($|T| \gg 1$); tidak memperbaiki *slew-rate limiting* (non-linearitas sinyal besar).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perilaku *open-loop output impedance* $Z_o$ kompleks saat mengemudikan beban kapasitif di Bab 12. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $Z_{out,cl}$ selalu nol pada frekuensi tinggi padahal $T(f)$ terus turun $-20\text{ dB/dek}$ sehingga $Z_{out,cl}$ naik menyerupai induktor.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Barkhausen dan Awal Mula Ketidakstabilan</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani kondisi batas antara penguat stabil yang teredam dan osilator sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik bagaimana pergeseran fasa kumulatif sebesar $-180^\circ$ mengubah umpan balik negatif menjadi positif pada frekuensi crossover.</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik $1+A_{ol}(j\omega)\beta(j\omega)=0$; dua syarat ketidakstabilan ($|A_{ol}\beta|=1$ dan $\angle A_{ol}\beta=-180^\circ$); perbedaan osilasi kontinu (poles di sumbu $j\omega$) vs pertumbuhan eksponensial (poles di RHP).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain crossover frequency $f_{gc}$ (atau $f_u$): frekuensi saat $|A_{ol}\beta|=1$ ($0\text{ dB}$). Phase crossover frequency $f_{pc}$: frekuensi saat $\angle A_{ol}\beta=-180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi kritis: $A_{ol}(j\omega_c)\beta(j\omega_c) = -1 = 1\angle -180^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika op-amp memberikan fasa $-135^\circ$ dan jaringan umpan balik RC memberi fasa $-45^\circ$ tepat pada frekuensi $f_{gc}$ di mana $|A_{ol}\beta|=1$, maka fasa total lingkar adalah $-180^\circ$ sehingga rangkaian berubah menjadi osilator. Latihan: Tentukan margin fasa jika total fasa pada $f_{gc}$ adalah $-142^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Kriteria Barkhausen adalah syarat perlu, bukan selalu syarat cukup untuk sistem non-minimum phase atau multi-loop (dibahas melalui kriteria Nyquist di Bab 6).</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan perancangan osilator di Buku 12 serta definisi Phase Margin dan Gain Margin di Bab 3. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa penguat baru bermasalah tepat di pergeseran fasa $-180^\circ$; faktanya, di fasa $-150^\circ$ ($\text{PM}=30^\circ$) pun sudah muncul *ringing* dan peaking hebat.</p>
  </details>
  <details>
  <summary><h3>E. Model Kestabilan Op-Amp Tiga-Parameter ($A_{ol}$, $Z_o$, $C_{in}$)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan model setara kecil yang cukup akurat untuk 90% analisis stabilitas rangkaian op-amp nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan op-amp praktis dengan penguatan lingkar terbuka $A_{ol}(s)$, impedansi keluaran $Z_o(s)$, dan kapasitansi masukan $C_{in}$ ($C_{diff}+C_{cm}$).</p>
  <h4>Poin bahasan</h4><p>Pemisahan terminal diferensial ideal dari blok $A_{ol}(s)$ dan $Z_o$; peran kapasitansi diferensial dan *common-mode* terhadap kutub jaringan umpan balik; mengapa $Z_o$ nyata bersifat induktif atau bervariasi terhadap frekuensi pada tahap *rail-to-rail*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi masukan total pada pin inverting: $C_{in} = C_{diff} + C_{cm-}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan keluaran terbebani: $V_{out} = V_{ol} \cdot \frac{Z_L}{Z_o + Z_L}$, yang menciptakan kutub tambahan $f_{p,load} = \frac{1}{2\pi Z_o C_L}$ pada beban kapasitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp memiliki $Z_o=100\ \Omega$ menggerakkan beban kapasitif $C_L=10\text{ nF}$. Kutub tambahan terbentuk di $f_{p,load}=1/(2\pi\times 100\times 10^{-8})=159{,}2\text{ kHz}$. Jika GBW op-amp adalah $1\text{ MHz}$, kutub ini jatuh di bawah $f_{gc}$ dan menggerus margin fasa secara tajam. Latihan: Hitung frekuensi kutub beban jika $C_L=1\text{ nF}$ dan $Z_o=50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan parasitik paket PCB (induktansi bondwire) di atas $500\text{ MHz}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi model utama untuk seluruh Bab 11 (transimpedance amplifier) dan Bab 12 (beban kapasitif). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai model op-amp ideal ($Z_o=0$, $C_{in}=0$) dalam simulasi stabilitas sehingga rangkaian yang tampak stabil di simulasi malah berosilasi di PCB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Bode Plot: Asimtot Magnitudo, Fasa, Kutub, dan Nol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan keterampilan membangun dan membaca Bode Plot secara manual maupun dari datasheet dengan presisi tinggi.</p>
  <details>
  <summary><h3>A. Skala Logaritmik, Desibel, Dekade, dan Oktaf</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan konvensi satuan yang muncul pada kurva datasheet Texas Instruments dan Analog Devices.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi rasio penguatan tegangan ke desibel (dB) dan menghitung kemiringan dalam dB/dekade maupun dB/oktaf.</p>
  <h4>Poin bahasan</h4><p>Definisi dB untuk tegangan ($20\log_{10}$) vs daya ($10\log_{10}$); hubungan $1\text{ dekade} = \log_2(10) \approx 3{,}322\text{ oktaf}$; konversi $-20\text{ dB/dek} \approx -6\text{ dB/okt}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_{\text{dB}} = 20\log_{10}|H(j\omega)|$. Kemiringan $m$ (dB/dek): $\Delta G_{\text{dB}} / \log_{10}(f_2/f_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penguatan daya: $10\log_{10}(P_2/P_1)$. Untuk rasio tegangan $0{,}7071$: $-3{,}01\text{ dB}$; rasio $10$: $+20\text{ dB}$; rasio $2$: $+6{,}02\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika penguatan turun dari $40\text{ dB}$ pada $f_1=10\text{ kHz}$ menjadi $26\text{ dB}$ pada $f_2=50\text{ kHz}$, kemiringannya adalah $(26-40)/\log_{10}(5) = -14/0{,}699 = -20{,}0\text{ dB/dek}$. Latihan: Hitung penguatan pada $f=200\text{ kHz}$ jika kurva terus turun $-40\text{ dB/dek}$ dari $20\text{ dB}$ pada $50\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada domain frekuensi linier mantap (steady-state sinusoidal).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung pembacaan semua kurva *Open-Loop Gain* pada Bab 2 sampai Bab 10. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor $10\log_{10}$ untuk rasio tegangan sehingga estimasi penguatan dB salah sebesar dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Respons Magnitudo dan Fasa Kutub Riil Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memahami transisi magnitudo dan aturan rentang dua dekade untuk pergeseran fasa kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar asimtot dan kurva aktual magnitudo serta fasa dari fungsi alih satu kutub $H(s)=1/(1+s/\omega_p)$.</p>
  <h4>Poin bahasan</h4><p>Aturan titik sudut ($-3\text{ dB}$ dan $-45^\circ$ pada $f=f_p$); aturan *tangent* fasa ($-5{,}7^\circ$ pada $0{,}1 f_p$, $-45^\circ$ pada $f_p$, $-84{,}3^\circ$ pada $10 f_p$); galat asimtot magnitudo ($-1\text{ dB}$ di $0{,}5 f_p$ dan $2 f_p$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kutub bidang kiri (LHP pole): $s = -\omega_p = -2\pi f_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$|H(jf)| = \frac{1}{\sqrt{1+(f/f_p)^2}}$; $\angle H(jf) = -\arctan(f/f_p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kutub di $f_p=10\text{ kHz}$, pada $f=20\text{ kHz}$ ($2 f_p$) magnitudo aktual adalah $1/\sqrt{5} = 0{,}447$ ($-6{,}99\text{ dB}$) dan fasa aktual $-\arctan(2) = -63{,}4^\circ$. Latihan: Hitung magnitudo (dB) dan fasa tepat pada $f=0{,}1 f_p$ dan $f=10 f_p$.</p>
  <h4>Batas Cakupan</h4><p>Hanya kutub riil orde-1 LHP; kutub RHP (non-minimum phase) dibahas di Subbab 2.E.</p>
  <h4>Keterkaitan</h4><p>Dasar penyusunan kurva $A_{ol}(f)$ op-amp kompensasi kutub-dominan pada Bab 5. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fasa baru mulai bergeser tepat di $f_p$ padahal pergeseran sudah dimulai satu dekade sebelum $f_p$.</p>
  </details>
  <details>
  <summary><h3>C. Respons Magnitudo dan Fasa Nol Riil Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kontribusi fase positif (phase lead) dari nol LHP sebagai alat kompensasi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar asimtot magnitudo ($+20\text{ dB/dek}$) dan fasa ($+90^\circ$) dari faktor nol $H(s)=1+s/\omega_z$.</p>
  <h4>Poin bahasan</h4><p>Kebalikan simetris dari kutub LHP; titik sudut ($+3\text{ dB}$ dan $+45^\circ$ di $f_z$); penggunaan nol LHP untuk memulihkan *phase margin* (lead compensation); konsep *in-phase* boost vs kenaikan derau pita tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Nol bidang kiri (LHP zero): $s = -\omega_z = -2\pi f_z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$|H(jf)| = \sqrt{1+(f/f_z)^2}$; $\angle H(jf) = +\arctan(f/f_z)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Nol kompensasi ditempatkan di $f_z=100\text{ kHz}$. Pada $f=100\text{ kHz}$, fasa bertambah $+45^\circ$ dan magnitudo naik $+3\text{ dB}$. Pada $f=300\text{ kHz}$, fasa bertambah $+\arctan(3)=+71{,}6^\circ$. Latihan: Tentukan frekuensi $f$ tempat nol memberi tambahan fasa tepat $+30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Nol di bidang kanan (RHP zero) memiliki magnitudo identik namun fasa negatif ($-90^\circ$), dibahas di Subbab 2.E.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip kerja kapasitor kompensasi $C_f$ pada penguat transimpedansi (Bab 12). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan nol terlalu dekat dengan $f_{gc}$ tanpa memperhitungkan bahwa kenaikan $+20\text{ dB/dek}$ pada magnitudo menggeser $f_{gc}$ ke frekuensi lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pasangan Kutub Kompleks Konjugat dan Puncak Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kaitan antara faktor redaman $\zeta$ dan lonjakan puncak magnitudo (peaking) di Bode Plot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek $\zeta$ dan $Q=1/(2\zeta)$ terhadap puncak resonansi $M_p$ dan kecuraman transisi fasa $-180^\circ$.</p>
  <h4>Poin bahasan</h4><p>Bentuk standar orde-2; peaking hanya muncul jika $\zeta < 1/\sqrt{2} \approx 0{,}707$; kemiringan asimtot $-40\text{ dB/dek}$; kecepatan perubahan fasa yang makin curam saat $\zeta$ mengecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$H(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$, dengan frekuensi alami $\omega_n$ dan rasio redaman $\zeta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\zeta < 0{,}7071$: $M_p = \frac{1}{2\zeta\sqrt{1-\zeta^2}}$ pada frekuensi $f_r = f_n\sqrt{1-2\zeta^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem orde-2 dengan $\zeta=0{,}3$ ($Q=1{,}67$) menghasilkan peaking $M_p = 1/(0{,}6\sqrt{0{,}91}) = 1{,}747$ ($+4{,}85\text{ dB}$) pada $f_r = 0{,}906 f_n$. Latihan: Hitung puncak resonansi (dB) jika $\zeta=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem orde-3 tanpa reduksi kutub dominan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani peaking frekuensi dengan overshoot respons langkah di Bab 3. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pada $f=f_n$, magnitudo selalu $-3\text{ dB}$; nyatanya pada $f=f_n$ magnitudo adalah $1/(2\zeta)$ ($+4{,}4\text{ dB}$ untuk $\zeta=0{,}3$).</p>
  </details>
  <details>
  <summary><h3>E. Sistem Non-Minimum Phase (RHP Zero dan Delay Murni)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa nol di bidang kanan (RHP) dan waktu tunda murni merusak stabilitas tanpa memberi redaman magnitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa negatif akibat *time delay* $e^{-s\tau_d}$ dan RHP zero $(1-s/\omega_z)$.</p>
  <h4>Poin bahasan</h4><p>Dampak *time delay* digital/ADC/PWM terhadap margin fasa; mengapa fasa tunda murni membesar linear terhadap frekuensi; contoh RHP zero pada kompensasi Miller op-amp tanpa resistor nulling dan pada konverter Boost.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih delay murni: $H_d(s)=e^{-s\tau_d}$ dengan $|H_d(j\omega)|=1$ ($0\text{ dB}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran fasa delay murni: $\Delta\phi_d(f) = -360^\circ \cdot f \cdot \tau_d$. RHP zero: $\angle(1-jf/f_z) = -\arctan(f/f_z)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Loop kontrol analog-digital memiliki latensi $t_d=1\,\mu\text{s}$. Pada frekuensi crossover $f_{gc}=100\text{ kHz}$, kehilangan margin fasa mencapai $\Delta\phi = -360^\circ(10^5)(10^{-6}) = -36^\circ$ tanpa mengubah magnitudo sama sekali. Latihan: Tentukan batas maksimum $f_{gc}$ agar kehilangan fasa akibat delay $2\,\mu\text{s}$ tidak melebihi $15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kompensasi *nulling resistor* RHP zero dalam IC CMOS difokuskan pada level aplikasi, bukan tata letak silikon.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke efek latensi loop kontrol dan stabilitas LDO pada Bab 14. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menstabilkan loop dengan RHP zero menggunakan kompensasi *lead* biasa yang malah memperparah lonjakan magnitudo di frekuensi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Margin Stabilitas: Phase Margin, Gain Margin, dan Overshoot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kurva Bode domain frekuensi menjadi spesifikasi kestabilan numerik dan kualitas respons transien di osiloskop.</p>
  <details>
  <summary><h3>A. Definisi Eksak Phase Margin (PM) dan Gain Margin (GM)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar pembacaan jarak terhadap titik kritis $(-1, j0)$ di kurva loop gain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung PM dan GM dari tabel data frekuensi atau plot Bode *loop gain* $T(j\omega)=A_{ol}(j\omega)\beta(j\omega)$.</p>
  <h4>Poin bahasan</h4><p>Pengertian PM pada $f_{gc}$ ($|T|=0\text{ dB}$); pengertian GM pada $f_{pc}$ ($\angle T=-180^\circ$); target industri TI/ADI ($\text{PM} \ge 45^\circ$ dan $\text{GM} \ge 10\text{ dB}$); arti fasa margin negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{PM} = 180^\circ + \angle T(jf_{gc})$; $\text{GM} = -20\log_{10}|T(jf_{pc})|$ (dalam dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem dua-kutub ($f_{p1}, f_{p2}$) dengan $f_{gc}$ jauh di atas $f_{p1}$: $\text{PM} \approx 90^\circ - \arctan(f_{gc}/f_{p2})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $f_{gc}=1\text{ MHz}$, sudut fasa $A_{ol}\beta$ adalah $-125^\circ$, sedangkan pada $f_{pc}=4\text{ MHz}$, magnitudo $A_{ol}\beta$ adalah $-12\text{ dB}$. Maka $\text{PM}=180^\circ-125^\circ=55^\circ$ dan $\text{GM}=+12\text{ dB}$ (memenuhi syarat aman). Latihan: Hitung PM untuk sistem dua-kutub dengan $f_{gc}=500\text{ kHz}$ dan $f_{p2}=500\text{ kHz}$ (dengan $f_{p1}=10\text{ Hz}$).</p>
  <h4>Batas Cakupan</h4><p>Pada sistem orde-1 murni, $f_{pc}$ tidak ada sehingga GM bernilai tak hingga ($\infty$).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan kriteria TI SBOA626 dan SLVA381B pada Subbab 3.B dan 3.C. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menulis GM negatif ketika sistem stabil karena keliru tanda pada rumus $-20\log_{10}|T(jf_{pc})|$.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Matematis Phase Margin, Rasio Redaman $\zeta$, dan Overshoot</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan domain frekuensi dan domain waktu melalui rumus pendekatan orde-2 standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nilai Phase Margin ke rasio redaman $\zeta$ dan persentase overshoot ($PO\%$) respons langkah.</p>
  <h4>Poin bahasan</h4><p>Tabel acuan cepat: PM $45^\circ \approx 23\%$ overshoot, PM $60^\circ \approx 9\%$, PM $65{,}5^\circ \approx 5\%$, PM $76^\circ \approx 0\%$ (Butterworth/critically damped); pendekatan linear praktis $\zeta \approx \text{PM}/100$ untuk PM $< 70^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Percentage Overshoot: $PO\% = \frac{V_{\text{peak}} - V_{\text{final}}}{V_{\text{final}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model orde-2: $\text{PM} = \arctan\left(\frac{2\zeta}{\sqrt{-2\zeta^2+\sqrt{1+4\zeta^4}}}\right)$; $PO\% = 100\cdot\exp\left(\frac{-\pi\zeta}{\sqrt{1-\zeta^2}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menurut TI SBOA626, target $\text{PM}=45^\circ$ berkorespondensi dengan $\zeta=0{,}425$ dan menghasilkan $PO\% = 100\cdot\exp(-\pi(0{,}425)/\sqrt{1-0{,}425^2}) = 22{,}9\% \approx 23\%$. Untuk $\text{PM}=30^\circ$, overshoot naik menjadi $\approx 41\%$. Latihan: Hitung perkiraan $\zeta$ dan $PO\%$ untuk $\text{PM}=60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Rumus akurat hanya untuk sistem yang didominasi dua kutub tanpa nol dekat frekuensi crossover.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar metode uji cepat *step-response* di laboratorium pada Bab 18. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai uji gelombang kotak amplitudo besar ($>1\text{ V}_{pp}$) untuk mengukur PM sehingga yang terbaca adalah batas *slew rate*, bukan respons linear sinyal kecil.</p>
  </details>
  <details>
  <summary><h3>C. Ringing, Jumlah Puncak Osilasi, dan Uji Cepat TI SLVA381B</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jumlah riak (oscillatory peaks) pada gelombang transien untuk menaksir PM di meja kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir kestabilan loop dari bentuk *ringing* pada respons langkah berdasarkan hasil eksperimen TI SLVA381B.</p>
  <h4>Poin bahasan</h4><p>Korelasi antara jumlah puncak overshoot dan PM: 1 puncak ($\approx 45^\circ$), 2 puncak ($\approx 40^\circ$), 3 puncak ($\approx 35^\circ$), 0 riak cepat ($\ge 54^\circ$); protokol injeksi *small-signal* $10\text{ mV}_{pp}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringing: osilasi transien teredam pada tegangan keluaran saat masukan atau beban berubah tiba-tiba.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi osilasi teredam: $f_d = f_n\sqrt{1-\zeta^2}$. Periode antar puncak: $T_d = 1/f_d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Berdasarkan data uji TI SLVA381B, pengamat melihat tepat 2 puncak osilasi sebelum sinyal tenang saat diberi tangga beban cepat; ini mengindikasikan $\text{PM} \approx 40{,}6^\circ$ (di bawah batas ideal $45^\circ$ namun belum berosilasi kontinu). Latihan: Jika terukur 3 puncak osilasi berjarak $2\,\mu\text{s}$, perkirakan PM dan frekuensi crossover loop.</p>
  <h4>Batas Cakupan</h4><p>Hasil taksiran bersifat heuristik; untuk desain produksi kritis tetap diperlukan verifikasi plot Bode SPICE atau VNA/FRA.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan teknik pengukuran laboratorium di Bab 18. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal tanpa overshoot ($\text{PM}>75^\circ$) selalu terbaik, padahal sistem *overdamped* memiliki *settling time* lebih lambat.</p>
  </details>
  <details>
  <summary><h3>D. Settling Time, Peaking Frekuensi Tertutup, dan Pemilihan Target PM</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kecepatan *settling* untuk pengemudi ADC terhadap ketiadaan peaking pada audio/instrumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan target PM optimal sesuai spesifikasi aplikasi (akuisisi data 16-bit, audio presisi, atau servo motor).</p>
  <h4>Poin bahasan</h4><p>Kecepatan *settling time* tercepat terjadi pada $\text{PM} \approx 60^\circ\text{--}65^\circ$ (redaman $\zeta \approx 0{,}6\text{--}0{,}7$); peaking magnitudo *closed-loop* pada $\text{PM}=45^\circ$ ($+2{,}4\text{ dB}$); aturan *derating* margin untuk variasi suhu dan proses IC.</p>
  <h4>Definisi &amp; notasi</h4><p>Settling time $t_s$ (kriteria $\pm 2\%$): $t_s \approx \frac{4}{\zeta\omega_n}$; untuk akurasi 16-bit ($0{,}0015\%$): $\approx 11$ konstanta waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Closed-loop peaking (kira-kira): $M_{p,cl} \approx \frac{1}{\sin(\text{PM})}$ untuk $\text{PM} < 60^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk driver ADC presisi, dipilih $\text{PM}=65^\circ$ ($\%OS \approx 5\%$) sehingga tidak timbul peaking berarti dan waktu menetap menuju $0{,}1\%$ minimal. Sebaliknya, pada $\text{PM}=35^\circ$, muncul peaking sekitar $+4{,}8\text{ dB}$ yang merusak kerataan respons audio. Latihan: Bandingkan waktu *settling* $\pm 2\%$ untuk dua sistem dengan $\omega_n=1\text{ Mrad/s}$ pada $\zeta=0{,}4$ dan $\zeta=0{,}7$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan linear *settling time* tidak berlaku bila keluaran op-amp sempat mengalami saturasi atau *slew-rate limiting*.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke desain kompensasi beban kapasitif (Bab 11) dan driver ADC (Bab 16). Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mendesain rangkaian tepat di $\text{PM}=45^\circ$ pada suhu ruang nominal $25^\circ\text{C}$ tanpa mengantisipasi penurunan PM di suhu ekstrem atau batas toleransi proses.</p>
  </details>
  <details>
  <summary><h3>E. Gain Margin Rendah dan Risiko Sensitivitas terhadap Variasi $A_{ol}$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa PM yang baik tidak selalu menjamin sistem tahan terhadap lonjakan penguatan IC antar lot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kasus ketika PM cukup ($>50^\circ$) namun GM tipis ($<6\text{ dB}$) akibat kutub orde tinggi.</p>
  <h4>Poin bahasan</h4><p>Variasi GBW antar unit op-amp produksi ($\pm 20\%\text{--}40\%$); efek *high-frequency poles* dan parasitik layout; kriteria ganda aman ($\text{PM}\ge 45^\circ$ dan $\text{GM}\ge 10\text{ dB}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Safety factor terhadap peningkatan gain: $K_{\text{max}} = 10^{\text{GM}/20}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\text{GM}=10\text{ dB}$, maka penguatan loop boleh naik hingga $3{,}16\times$ sebelum mencapai titik osilasi $-180^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian memiliki $\text{PM}=52^\circ$ namun $\text{GM}=3\text{ dB}$ karena adanya kutub parasitik PCB. Kenaikan GBW $41\%$ saja (bisa terjadi akibat lot IC baru atau suhu dingin $-40^\circ\text{C}$) langsung mendorong sistem berosilasi. Latihan: Tentukan berapa kali lipat penguatan boleh meningkat bila $\text{GM}=14\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Kasus sistem *conditionally stable* dibahas tersendiri pada Bab 6 (Nyquist).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke analisis sudut kasus terburuk (worst-case Monte Carlo) pada Bab 19. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa PM di SPICE tanpa pernah membaca GM pada kurva fasa $-180^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analisis Rate of Closure (ROC) pada Kurva Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik grafis tercepat dari TI Precision Labs untuk menilai stabilitas langsung dari perpotongan kurva $A_{ol}$ dan $1/\beta$.</p>
  <details>
  <summary><h3>A. Konsep Rate of Closure (ROC) dan Aturan 20 vs 40 dB/dekade</h3></summary>
  <p><strong>Catatan:</strong> Mengubah perhitungan fasa kompleks menjadi inspeksi kemiringan selisih kurva pada frekuensi crossover.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan *Rate of Closure* (ROC) pada titik potong $A_{ol}$ dan $1/\beta$ serta menyimpulkan kondisi kestabilan awal.</p>
  <h4>Poin bahasan</h4><p>ROC = kemiringan $A_{ol}$ dikurangi kemiringan $1/\beta$; ROC $= 20\text{ dB/dek}$ (umumnya stabil, $\text{PM} \approx 90^\circ$); ROC $= 40\text{ dB/dek}$ (kritis/berisiko osilasi, $\text{PM} \to 0^\circ$); kasus perpotongan tepat di kutub/nol ($\text{PM} \approx 45^\circ$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{ROC} = \left|\text{slope}(A_{ol}) - \text{slope}(1/\beta)\right|_{f=f_{gc}}$ dalam satuan dB/dekade.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jaringan umpan balik resistif murni ($\text{slope}(1/\beta)=0$): $\text{ROC} = |\text{slope}(A_{ol})|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp memiliki kemiringan $A_{ol}=-20\text{ dB/dek}$ dan memotong kurva *noise gain* $1/\beta$ yang sedang naik $+20\text{ dB/dek}$ akibat kapasitansi input $C_{in}$. Maka $\text{ROC} = |-20 - (+20)| = 40\text{ dB/dek}$, mengindikasikan kondisi tidak stabil/marginal. Latihan: Tentukan ROC bila kurva $1/\beta$ turun $-20\text{ dB/dek}$ memotong $A_{ol}$ yang turun $-40\text{ dB/dek}$.</p>
  <h4>Batas Cakupan</h4><p>ROC adalah metode asimtotik; keberadaan kutub kedua atau delay di dekat $f_{gc}$ tetap memerlukan pemeriksaan sudut fasa eksak.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 1 (noise gain) dan Bab 2 (asimtot Bode). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Membaca kemiringan kurva $A_{ol}$ saja tanpa mengurangi kemiringan kurva $1/\beta$ ketika jaringan umpan balik mengandung kapasitor atau induktor.</p>
  </details>
  <details>
  <summary><h3>B. Plot Grafik Ganda: $A_{ol}$, $1/\beta$, dan Loop Gain $A_{ol}\beta$</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pembaca memetakan tiga kurva sekaligus pada satu sumbu frekuensi untuk melacak kutub tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkonstruksi kurva $A_{ol}\beta$ secara grafis dengan mengurangkan $1/\beta$ dari $A_{ol}$ dalam skala dB.</p>
  <h4>Poin bahasan</h4><p>Identitas logaritmik $20\log|A_{ol}\beta| = 20\log|A_{ol}| - 20\log|1/\beta|$; pembacaan frekuensi crossover $f_{gc}$ di titik potong; penentuan kutub/nol $1/\beta$ menjadi nol/kutub pada $A_{ol}\beta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi peran kutub-nol: kutub pada $1/\beta$ menjadi *zero* pada $\beta$ (dan pada $A_{ol}\beta$), sedangkan *zero* pada $1/\beta$ menjadi *pole* pada $A_{ol}\beta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\angle(A_{ol}\beta) = \angle A_{ol} - \angle(1/\beta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $1/\beta$ memiliki nol (naik $+20\text{ dB/dek}$) di $f_z=10\text{ kHz}$, maka pada kurva *loop gain* $A_{ol}\beta$ titik $10\text{ kHz}$ tersebut muncul sebagai <strong>kutub</strong> (turun $-20\text{ dB/dek}$, geseran fasa $-90^\circ$). Latihan: Gambarkan kemiringan $A_{ol}\beta$ antara $10\text{ kHz}$ dan $1\text{ MHz}$ jika $A_{ol}$ turun $-20\text{ dB/dek}$ dan $1/\beta$ naik $+20\text{ dB/dek}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada konfigurasi satu loop utama.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke analisis kapasitansi input $C_{in}$ (Bab 11) dan beban kapasitif (Bab 12). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan fasa $1/\beta$ ke fasa $A_{ol}$ alih-alih mengurangkannya saat menghitung fasa loop gain.</p>
  </details>
  <details>
  <summary><h3>C. Efek Kutub Dekat Frekuensi Crossover ($f_{p2} \approx f_{gc}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi berapa jauh kutub parasitik harus berada di atas $f_{gc}$ agar PM terjaga aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak rasio frekuensi minimum $f_{p2}/f_{gc}$ untuk memenuhi target Phase Margin tertentu.</p>
  <h4>Poin bahasan</h4><p>Jika $f_{p2} = f_{gc}$, kontribusi fasa $-45^\circ$ sehingga $\text{PM} \approx 45^\circ$; untuk $\text{PM}=60^\circ$, dibutuhkan $f_{p2} \ge 1{,}73 f_{gc}$; untuk $\text{PM}=70^\circ$, dibutuhkan $f_{p2} \ge 2{,}75 f_{gc}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemisahan kutub terhadap crossover: $k_p = f_{p2}/f_{gc}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{PM} \approx 90^\circ - \arctan(1/k_p) = \arctan(k_p)$ (untuk op-amp kutub dominan ideal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk mencapai $\text{PM} \ge 60^\circ$, diperlukan $k_p = \tan(60^\circ) = 1{,}732$. Jika $f_{gc}=1\text{ MHz}$, maka kutub kedua $f_{p2}$ harus berada minimal di $1{,}73\text{ MHz}$. Latihan: Hitung $f_{p2}$ minimum jika diinginkan $\text{PM}=65^\circ$ pada $f_{gc}=2\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tidak ada kutub ketiga atau RHP zero di sekitar $f_{gc}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan kapasitor kompensasi $C_f$ pada Bab 12. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kutub kedua tepat satu dekade di bawah $f_{gc}$ dan masih berharap rangkaian stabil.</p>
  </details>
  <details>
  <summary><h3>D. Menstabilkan ROC = 40 dB/dekade dengan Menambah Nol di $A_{ol}\beta$</h3></summary>
  <p><strong>Catatan:</strong> Strategi meratakan kembali kurva $1/\beta$ sebelum memotong $A_{ol}$ agar ROC turun kembali ke $20\text{ dB/dek}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang titik nol umpan balik ($f_z$) agar memotong kemiringan $+20\text{ dB/dek}$ pada $1/\beta$ sebelum $f_{gc}$.</p>
  <h4>Poin bahasan</h4><p>Mekanisme *lead compensation* (menambah $C_f$ paralel $R_f$); penempatan $f_z$ pada rata-rata geometrik $f_z = \sqrt{f_p \cdot f_u}$ (Analog Devices MT-059) untuk $\text{PM} \approx 45^\circ$; dampak menaikkan $C_f$ $2\times$ menjadi $\text{PM} \approx 65^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nol kompensasi (atau kutub *noise gain*): $f_{p,cf} = \frac{1}{2\pi R_f C_f}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $C_f \ll C_{in}$: $C_f = \sqrt{\frac{C_{in}}{2\pi R_f f_u}}$ (target $\text{PM} \approx 45^\circ$); kalikan $2\times$ untuk $\text{PM} \approx 65^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian I/V memiliki $R_f=100\text{ k}\Omega$, $C_{in}=100\text{ pF}$, op-amp $f_u=1\text{ MHz}$. Diperoleh $C_f = \sqrt{10^{-10}/(2\pi\cdot 10^5\cdot 10^6)} = 0{,}399\text{ pF}$ ($\text{PM}=45^\circ$). Digandakan menjadi $\approx 0{,}8\text{ pF}$–$1{,}0\text{ pF}$ untuk $\text{PM} \approx 65^\circ$. Latihan: Hitung $C_f$ jika $R_f$ dinaikkan menjadi $1\text{ M}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Pada nilai $C_f < 1\text{ pF}$, kapasitansi parasitik papan PCB ($0{,}2\text{--}1\text{ pF}$) sudah setara atau lebih besar dari nilai teoritis.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 11 (TIA) dan Analog Devices MT-059. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang $C_f$ terlalu besar sehingga lebar pita sinyal terpotong jauh di bawah kebutuhan sistem.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Batas ROC pada Datasheet Op-Amp Nyata</h3></summary>
  <p><strong>Catatan:</strong> Latihan langsung mengekstrak kurva $A_{ol}$ dan fasa dari datasheet produsen untuk menaksir ROC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan grafik *Open-Loop Gain and Phase vs Frequency* pada datasheet untuk memprediksi stabilitas tanpa simulasi.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi lokasi $f_{p1}$ (biasanya $<100\text{ Hz}$), GBW ($f_u$), dan titik jatuh fasa menuju $-135^\circ$; membaca ketergantungan kurva $A_{ol}$ terhadap tegangan catu dan beban resistif.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain-Bandwidth Product (GBW): hasil kali $|A_{ol}(f)| \cdot f$ pada wilayah kemiringan $-20\text{ dB/dek}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penguat resistif *noise gain* $G_n$, frekuensi crossover $f_{gc} \approx \text{GBW}/G_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp dengan $\text{GBW}=10\text{ MHz}$ dipakai pada $G_n=5$ ($14\text{ dB}$). Perpotongan terjadi di $f_{gc}=2\text{ MHz}$. Di kurva datasheet, terbaca fasa $A_{ol}(2\text{ MHz})=-105^\circ$, sehingga $\text{PM}=180^\circ-105^\circ=75^\circ$ (sangat stabil). Latihan: Estimasi PM bila op-amp yang sama dipakai pada $G_n=1$ dengan $\angle A_{ol}(10\text{ MHz})=-125^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Grafik datasheet umumnya hanya menampilkan nilai tipikal pada $25^\circ\text{C}$, bukan batas kasus terburuk.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 5 (op-amp dekompensasi dan minimum stable gain). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Membaca *unity-gain bandwidth* pada beban ringan lalu menerapkannya langsung untuk beban berat $R_L=600\ \Omega$ dan $C_L=470\text{ pF}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gain-Bandwidth Product, Kompensasi Kutub Dominan, dan Op-Amp Dekompensasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa sebagian besar op-amp stabil di unity-gain ($G=1$), sementara op-amp berkecepatan tinggi tertentu bersifat dekompensasi.</p>
  <details>
  <summary><h3>A. Kompensasi Kutub Dominan (Miller Compensation) pada Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis cara pabrikan IC menempatkan kutub tunggal di frekuensi sangat rendah agar fasa $-90^\circ$ mendominasi hingga GBW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme *pole splitting* Miller dan pertukaran antara stabilitas unity-gain dan *slew rate*.</p>
  <h4>Poin bahasan</h4><p>Pemasangan kapasitor kompensasi internal ($C_c \approx 10\text{--}30\text{ pF}$); pemisahan kutub dominan $f_{p1}$ (di orde $1\text{--}100\text{ Hz}$) dan kutub kedua $f_{p2}$ (di atas $f_u$); kaitan $SR = I_{\text{tail}}/C_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dominant-pole compensation: strategi memaksa kemiringan $A_{ol}$ menjadi $-20\text{ dB/dek}$ sampai $|A_{ol}|$ melewati $0\text{ dB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{GBW} = A_{ol,DC} \cdot f_{p1} = \frac{g_{m1}}{2\pi C_c}$; $SR = \frac{I_{\text{tail}}}{C_c}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp memiliki $A_{ol,DC}=120\text{ dB}$ ($10^6$) dan $\text{GBW}=10\text{ MHz}$. Maka kutub dominan internal berada di $f_{p1} = 10\text{ MHz} / 10^6 = 10\text{ Hz}$. Latihan: Hitung $C_c$ jika tahap input memiliki $g_{m1}=1\text{ mS}$ dan target $\text{GBW}=5\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail skematik internal seluruh transistor tahap gain op-amp.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke spesifikasi op-amp audio Buku 12 dan Analog Devices MT-033. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp unity-gain stable untuk penguat ber-gain $G=50$ ketika tersedia op-amp dekompensasi yang memberi bandwidth jauh lebih lebar dengan arus catu sama.</p>
  </details>
  <details>
  <summary><h3>B. Op-Amp Dekompensasi (Minimum Stable Gain > 1)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan desain dan aturan pakai op-amp seperti AD849 ($G \ge 25$) atau OPA355/OPA847.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung apakah sebuah rangkaian aman memakai op-amp dekompensasi berdasarkan syarat *noise gain* minimum ($G_{n,\min}$).</p>
  <h4>Poin bahasan</h4><p>Bagaimana pengurangan $C_c$ menaikkan GBW dan *slew rate*; contoh MT-033 (AD849 dengan GBW $725\text{ MHz}$, stabil untuk $G \ge 25$); bahaya memasang op-amp dekompensasi sebagai *voltage follower* ($G=1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum stable closed-loop gain ($G_{\min}$): nilai *noise gain* terkecil saat $1/\beta$ masih memotong $A_{ol}$ pada kemiringan $-20\text{ dB/dek}$ dengan PM aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat mutlak: $G_n(f_{gc}) \ge G_{\min}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menurut ADI MT-033, AD849 stabil untuk $G \ge 25$ dengan $\text{GBW}=725\text{ MHz}$. Untuk $G=25$, bandwidth tertutupnya mencapai $725/25 = 29\text{ MHz}$—jauh melampaui op-amp kompensasi penuh dengan daya sama. Latihan: Mengapa AD849 berosilasi jika dikonfigurasi sebagai buffer ($G=1$)?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan IC spesifik mengacu pada spesifikasi pabrikan terbaru.</p>
  <h4>Keterkaitan</h4><p>Langsung melengkapi konsep *noise gain* Subbab 1.B. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengonfigurasi op-amp dekompensasi $G_{\min}=5$ dalam rangkaian inverting gain $-5$? (Sebenarnya *noise gain* $1+5=6 \ge 5$ jadi stabil; kesalahan sebenarnya adalah memakainya pada inverting $-2$ karena *noise gain* $1+2=3 < 5$).</p>
  </details>
  <details>
  <summary><h3>C. Gain Peaking Akibat Open-Loop Gain Non-Ideal dan Kapasitansi Feedback</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik *noise gain shaping* untuk memakai op-amp dekompensasi pada gain sinyal rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jaringan RC *lag* pada masukan diferensial untuk menaikkan *noise gain* pada frekuensi tinggi saja tanpa mengubah gain sinyal DC.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi resistor+kapasitor ($R_x$ seri $C_x$) di antara pin $+$ dan $-$; *signal gain* DC tetap kecil sementara $G_n(f_{gc}) \ge G_{\min}$; trade-off terhadap kenaikan derau tegangan pita tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Noise gain shaping: menaikkan $1/\beta$ hanya pada area frekuensi crossover $f_{gc}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi tinggi ($f \gg f_x$): $G_{n,HF} = 1 + \frac{R_f}{R_i \parallel R_x}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp dengan $G_{\min}=5$ hendak dipakai untuk penguatan sinyal $G=2$ ($R_f=1\text{ k}\Omega, R_i=1\text{ k}\Omega$). Dengan memasang $R_x=330\ \Omega$ seri $C_x$ di antara pin input, pada frekuensi tinggi $R_i \parallel R_x = 248\ \Omega$ sehingga $G_{n,HF}=1+1000/248=5{,}03 \ge 5$ dan rangkaian stabil. Latihan: Tentukan nilai $C_x$ agar peralihan terjadi satu dekade sebelum $f_{gc}=10\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk aplikasi presisi rendah derau ekstrem karena *noise gain* tinggi memperkuat derau input op-amp.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan Bab 10 (kompensasi *input-lag*). Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang $C_x$ tanpa resistor seri $R_x$ sehingga *noise gain* melonjak ke $\infty$ dan memicu osilasi internal atau saturasi derau.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Variasi Tegangan Catu dan Suhu terhadap GBW</h3></summary>
  <p><strong>Catatan:</strong> Mempersiapkan desain stabilitas terhadap drift parameter semikonduktor nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan margin pergeseran $f_{gc}$ akibat variasi suhu ($-40^\circ\text{C}$ hingga $+125^\circ\text{C}$) dan lot produksi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh $g_m \propto 1/T$ pada op-amp BJT; variasi kapasitansi internal CMOS terhadap proses fabrikasi; pentingnya memeriksa sudut *worst-case* (low temp, high supply, high GBW).</p>
  <h4>Definisi &amp; notasi</h4><p>GBW thermal drift: perubahan GBW dalam $\%/^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tahap input BJT ideal, $g_{m1} = I_C/V_T$ dengan $V_T = kT/q \approx 25{,}85\text{ mV}$ pada $300\text{ K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat suhu turun dari $+25^\circ\text{C}$ ($298\text{ K}$) ke $-40^\circ\text{C}$ ($233\text{ K}$), $g_m$ input BJT naik sekitar $+28\%$, menggeser $f_{gc}$ lebih dekat ke kutub kedua $f_{p2}$. Latihan: Jika nominal $\text{PM}=50^\circ$ dengan $f_{p2}=1{,}19 f_{gc}$, berapa PM baru saat $f_{gc}$ naik $+28\%$?</p>
  <h4>Batas Cakupan</h4><p>Banyak op-amp modern memakai arus bias PTAT (*proportional to absolute temperature*) untuk menstabilkan $g_m$ terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke analisis Monte Carlo dan sudut suhu pada Bab 19. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji stabilitas pada suhu ruangan $25^\circ\text{C}$ tanpa memverifikasi perilaku pada suhu dingin $-40^\circ\text{C}$ (ketika GBW biasanya tertinggi).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Arsitektur Voltage-Feedback (VFB) vs Current-Feedback (CFB)</h3></summary>
  <p><strong>Catatan:</strong> Merujuk ADI MT-033 dan MT-034 untuk mengenali perbedaan mendasar stabilitas VFB dan CFB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketergantungan bandwidth terhadap penguatan serta syarat resistor umpan balik $R_f$ antara op-amp VFB dan CFB.</p>
  <h4>Poin bahasan</h4><p>VFB: GBW konstan, bebas memilih $R_f$ selama wajar; CFB: bandwidth nyaris independen dari gain tertutup, tetapi sangat sensitif terhadap nilai $R_f$ dan dilarang memakai kapasitor langsung di jalur $R_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transimpedansi lingkar terbuka $Z(s)$ pada op-amp CFB menggantikan $A_{ol}(s)$ pada VFB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk CFB: $A_{cl}(s) = \frac{1+R_f/R_g}{1+(R_f + R_i(1+R_f/R_g))/Z(s)} \approx \frac{G}{1+R_f/Z(s)}$ jika $R_i$ kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp CFB dengan nilai rekomendasi pabrikan $R_f=500\ \Omega$ memberi bandwidth $200\text{ MHz}$. Jika perancang mengganti $R_f=100\ \Omega$, frekuensi crossover melonjak $5\times$ melewati kutub internal sehingga rangkaian langsung berosilasi. Latihan: Jelaskan mengapa pemasangan $C_f$ paralel $R_f$ justru merusak stabilitas CFB.</p>
  <h4>Batas Cakupan</h4><p>Analisis rinci rangkaian CFB berkecepatan tinggi dibahas khusus di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Peralihan penting dari MT-033 (VFB) menuju MT-034 (CFB). Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kapasitor kompensasi $C_f$ pada op-amp CFB karena kebiasaan desain VFB—tindakan ini langsung membuat CFB berosilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kriteria Kestabilan Nyquist dan Polar Plot</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas alat analisis di luar Bode Plot untuk menangani sistem dengan kutub RHP, sistem multi-loop, dan stabilitas bersyarat.</p>
  <details>
  <summary><h3>A. Pemetaan Kontur Nyquist dan Prinsip Argumen Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persamaan karakteristik $1+T(s)=0$ menjadi hitungan jumlah lingkupan di sekitar titik $(-1, j0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan dan menerapkan rumus Nyquist $Z = N + P$ untuk menentukan kestabilan lingkar tertutup.</p>
  <h4>Poin bahasan</h4><p>Pengertian kontur Nyquist (sumbu imajiner + setengah lingkaran tak hingga di RHP); definisi $Z, N, P$; konvensi tanda positif searah jarum jam (CW); alasan mengapa Bode Plot gagal mendeteksi sistem dengan $P>0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P$: jumlah kutub lingkar terbuka $T(s)$ di RHP; $N$: jumlah lingkupan CW terhadap titik $(-1, j0)$; $Z$: jumlah kutub lingkar tertutup di RHP (syarat stabil: $Z=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$Z = N + P$. Untuk stabilitas penuh: $N = -P$ (harus melingkupi berlawanan arah jarum jam sebanyak $P$ kali).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem lingkar terbuka tidak stabil karena memiliki $P=1$ kutub di RHP. Setelah umpan balik ditutup, plot Nyquist melingkupi titik $(-1, j0)$ tepat 1 kali berlawanan arah jarum jam ($N=-1$). Maka $Z = -1 + 1 = 0$, sehingga sistem lingkar tertutup <strong>stabil</strong>. Latihan: Evaluasi kestabilan jika $P=0$ dan plot Nyquist memotong sumbu riil negatif di $-1{,}5$ pada satu frekuensi lalu keluar lagi.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian topologi kompleks Prinsip Argumen disajikan secara intuitif.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria Barkhausen Subbab 1.D dan memperkaya Bode Plot Bab 2–3. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghitung lingkupan terhadap titik asal $(0,0)$ alih-alih titik kritis $(-1, j0)$.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Phase Margin dan Gain Margin pada Polar Plot</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan jarak vektor dari kurva $T(j\omega)$ ke titik kritis $-1$ sebagai ukuran ketahanan stabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan PM, GM, dan *vector margin* ($|1+T(j\omega)|_{\min}$) langsung dari diagram Nyquist.</p>
  <h4>Poin bahasan</h4><p>Lingkaran satuan $|T|=1$; perpotongan sumbu riil negatif ($-1/\text{GM}$); arti geometris PM sebagai sudut dari sumbu negatif riil ke titik potong lingkaran satuan; keunggulan *vector margin* / *sensitivity peak* $M_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peak sensitivity: $M_s = \max_\omega \left|\frac{1}{1+T(j\omega)}\right| = \frac{1}{d_{\min}}$, dengan $d_{\min}$ jarak terdekat kurva ke $(-1, j0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target desain kokoh (*robust*): $M_s < 2$ ($6\text{ dB}$), setara jarak $d_{\min} > 0{,}5$ dari titik kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Plot Nyquist memotong sumbu riil negatif di $(-0{,}4, 0)$. Maka Gain Margin adalah $1/0{,}4 = 2{,}5$ atau $20\log_{10}(2{,}5) = 7{,}96\text{ dB}$. Jika jarak terdekat kurva ke $(-1,0)$ adalah $0{,}6$, maka $M_s=1/0{,}6=1{,}67$ ($4{,}4\text{ dB}$). Latihan: Hitung GM dalam dB bila perpotongan sumbu riil negatif terjadi di $-0{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Digunakan terutama untuk sistem frekuensi mantap LTI.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria *Nichols Chart* dan *sensitivity* pada Bab 7. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a>.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai PM dan GM secara terpisah tanpa mengecek apakah kurva Nyquist melintas sangat dekat ke $(-1,0)$ di frekuensi antara $f_{gc}$ dan $f_{pc}$.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Stabil Bersyarat (Conditionally Stable Systems)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fenomena mengejutkan saat menurunkan penguatan justru menyebabkan penguat berosilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sistem *conditionally stable* dari kurva Bode maupun Nyquist serta mengantisipasi risiko saturasi sinyal besar.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva Bode dengan dua kemiringan $-40\text{ dB/dek}$ yang dipulihkan kembali ke $-20\text{ dB/dek}$ sebelum $f_{gc}$; melingkupi $(-1,0)$ sekali CW lalu sekali CCW ($N=0$); bahaya saat sinyal besar menjenuhkan op-amp sehingga gain efektif turun dan memicu *latch-up oscillation*.</p>
  <h4>Definisi &amp; notasi</h4><p>Conditionally stable: sistem yang stabil pada penguatan nominal namun menjadi tidak stabil bila penguatan loop <strong>diturunkan</strong> (atau dinaikkan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi aman memerlukan dua batas Gain Margin: $\text{GM}_{\text{low}} < 0\text{ dB}$ dan $\text{GM}_{\text{high}} > 0\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian komposit dua op-amp memiliki fasa $-195^\circ$ di $50\text{ kHz}$ (saat $|T|=+20\text{ dB}$), lalu pulih menjadi $-125^\circ$ di $500\text{ kHz}$ ($|T|=0\text{ dB}$). Secara linear sistem stabil ($\text{PM}=55^\circ$), namun jika transien besar memangkas gain sebesar $20\text{ dB}$, titik potong jatuh ke $50\text{ kHz}$ dan rangkaian langsung berosilasi. Latihan: Gambarkan sketsa kurva Nyquist sistem stabil bersyarat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis siklus batas non-linear (*describing function* dibahas singkat di Bab 19).</p>
  <h4>Keterkaitan</h4><p>Sangat relevan bagi desain penguat komposit (Bab 13) dan loop audio presisi. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem dengan $\text{PM}=55^\circ$ pasti aman dari osilasi tanpa memeriksa apakah fasa pernah melewati $-180^\circ$ di bawah $f_{gc}$.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Kurva Nichols Chart untuk Analisis Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kemudahan skala dB Bode dengan kontur lingkar tertutup Nyquist dalam satu bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi pasangan $(|T|_{\text{dB}}, \angle T)$ menjadi titik pada diagram Nichols untuk membaca puncak resonansi *closed-loop* $M_r$.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal dB vs sumbu horizontal fasa ($-360^\circ$ hingga $0^\circ$); titik kritis berada di $(0\text{ dB}, -180^\circ)$; kontur lingkaran-M (*M-circles*) untuk membaca peaking magnitudo tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kritis Nichols: koordinat $(-180^\circ, 0\text{ dB})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Closed-loop magnitude: $M(j\omega) = \left|\frac{T(j\omega)}{1+T(j\omega)}\right|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada Nichols Chart, jarak vertikal kurva ke garis $0\text{ dB}$ pada sudut $-180^\circ$ langsung menunjukkan GM, sedangkan jarak horizontal ke $-180^\circ$ pada garis $0\text{ dB}$ menunjukkan PM. Latihan: Tentukan koordinat titik kritis dan arti kurva yang menyentuh kontur $M=+3\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai referensi pelengkap visualisasi.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke simulasi injeksi loop gain SPICE di Bab 7 serta verifikasi studi kasus di Bab 19. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva fasa tanpa *unwrap* saat menggunakan skrip komputer sehingga grafik melompat dari $-180^\circ$ ke $+180^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Harus Beralih dari Bode ke Nyquist</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis memilih metode analisis yang tepat tanpa terjebak over-analysis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daftar periksa situasi yang menuntut kriteria Nyquist dibanding inspeksi Bode Plot biasa.</p>
  <h4>Poin bahasan</h4><p>Bode cukup untuk op-amp tunggal umpan balik negatif dengan $P=0$ dan kurva fasa monoton; Nyquist wajib untuk sistem *conditionally stable*, *non-minimum phase*, loop kontrol dengan $P>0$, dan rangkaian komposit multi-tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision matrix pemilihan metode stabilitas frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: apakah ada lonjakan fasa $\le -180^\circ$ sebelum $f_{gc}$? Jika ya, gunakan Nyquist.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada rangkaian Sallen-Key orde-2 standar, cukup gunakan analisis pole-Q dan Bode. Pada penguat arus beban induktif dengan kompensasi *lead-lag* 3 kutub, wajib memeriksa kurva Nyquist untuk memastikan tidak ada lingkupan tersembunyi di sekitar $(-1,0)$. Latihan: Klasifikasikan 3 topologi rangkaian ke dalam kategori cukup-Bode vs wajib-Nyquist.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria stabilitas Lyapunov untuk sistem non-linear umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke metode injeksi SPICE (Middlebrook/Tian) pada Bab 7. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan tunggal "PM > 45° pasti stabil" pada sistem dengan kutub lingkar terbuka di RHP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode Injeksi Loop Gain (Middlebrook dan Tian) di SPICE</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan dilema klasik simulasi: cara mengukur $A_{ol}\beta$ secara akurat tanpa memutus titik kerja DC maupun mengganggu pembebanan impedansi.</p>
  <details>
  <summary><h3>A. Mengapa Memutus Loop di SPICE Memberi Hasil Salah</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan efek hilangnya pembebanan impedansi $Z_{in}$ dan pergeseran titik bias DC saat loop diputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua kesalahan utama teknik *open-loop AC break* konvensional dan cara mengatasinya dengan induktor-kapasitor raksasa.</p>
  <h4>Poin bahasan</h4><p>Hilangnya titik kerja DC akibat arus bias/offset; efek *loading* impedansi masukan op-amp pada jaringan umpan balik; trik klasik $L=1\text{ GH}$ dan $C=1\text{ GF}$ untuk simulasi AC.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop break injection: penyuntikan sinyal uji AC di dalam loop tertutup sambil mempertahankan jalur bias DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Impedansi induktor raksasa $L_{\text{big}}=1\text{ GH}$ pada $f=1\text{ Hz}$: $X_L = 6{,}28\text{ G}\Omega$ (terbuka untuk AC, hubung singkat untuk DC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memutus jalur keluaran op-amp ke $R_f$ membuat simulasi kehilangan arus bias input sebesar $1\,\mu\text{A}$ sehingga titik bias mengambang ke rel $+15\text{ V}$ dan menghasilkan kurva AC palsu. Memasang $L=1\text{ GH}$ menjaga DC tetap tertutup. Latihan: Mengapa trik $L$-$C$ raksasa masih tidak akurat pada frekuensi sangat tinggi ketika $Z_{out}$ sebanding dengan $Z_{in}$?</p>
  <h4>Batas Cakupan</h4><p>Trik $L$-$C$ raksasa hanya untuk simulasi SPICE, bukan untuk rangkaian fisik.</p>
  <h4>Keterkaitan</h4><p>Dasar metode injeksi presisi Middlebrook (7.B) dan Tian (7.C). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai $L=1\text{ GH}$ dalam simulasi transien (<code>.tran</code>), menyebabkan kegagalan konvergensi waktu tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Metode Middlebrook: Injeksi Tegangan dan Arus Bergantian</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan teknik legendaris R. D. Middlebrook (1975) yang memperhitungkan ketidakcocokan impedansi di titik injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *loop gain* eksak dari rasio pengukuran injeksi tegangan ($T_v$) dan injeksi arus ($T_i$).</p>
  <h4>Poin bahasan</h4><p>Syarat titik injeksi ideal (impedansi keluar $\ll$ impedansi masuk); dua simulasi AC terpisah (sumber tegangan seri $V_x$ dan sumber arus paralel $I_x$); rumus penggabungan harmonik Middlebrook.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_v = -V_y/V_x$ (saat $I_x=0$); $T_i = -I_y/I_x$ (saat $V_x=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$T_{\text{Middlebrook}} = \frac{T_v T_i - 1}{T_v + T_i + 2}$, atau bentuk ekuivalen $1/(1+T) = \dots$ (jika $T_i \gg T_v$ maka $T \approx T_v$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika pada frekuensi $1\text{ MHz}$ hasil simulasi memberi $T_v = 10\angle -90^\circ$ dan $T_i = 100\angle -110^\circ$, maka $T_{\text{MB}}$ mengoreksi efek pembebanan sehingga hasilnya mendekati $9{,}2\angle -92^\circ$ alih-alih $T_v$ murni. Latihan: Tunjukkan bahwa saat $T_i \to \infty$, rumus Middlebrook menyederhana menjadi $T_v$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengoreksi adanya sinyal maju (*forward transmission*) melalui jaringan umpan balik jika terdapat jalur dua arah kuat.</p>
  <h4>Keterkaitan</h4><p>Diterapkan di laboratorium memakai *injection transformer* pada Bab 18. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih titik injeksi di tengah jaringan impedansi seimbang lalu hanya mengambil $T_v$ tanpa mengukurnya dengan metode Middlebrook atau Tian.</p>
  </details>
  <details>
  <summary><h3>C. Metode Tian (Generalisasi Return Ratio di LTspice)</h3></summary>
  <p><strong>Catatan:</strong> Standar modern yang dipakai secara bawaan oleh LTspice/Spectre untuk akurasi penuh bahkan pada jalur bilateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan *Tian probe* di SPICE menggunakan <code>.step param</code> untuk menghitung *loop gain* eksak dari matriks 2x2.</p>
  <h4>Poin bahasan</h4><p>Keunggulan metode Tian (2001) dibanding Middlebrook (akurat untuk *forward path* dan ketidakcocokan impedansi ekstrem); sintaks <code>.measure</code> dan *waveform arithmetic* pada LTspice; penempatan probe di dalam loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Return ratio eksak Tian: $T_{\text{Tian}} = -\frac{1}{1 - 2(A D - B C) + A + D}$, dengan $A, B, C, D$ merupakan komponen respons tegangan dan arus yang diukur dari dua simulasi injeksi terpisah (sumber tegangan dan sumber arus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresi praktis LTspice: <code>1 / (1 / (2*(I(Vi)@1*V(x)@2 - V(x)@1*I(Vi)@2) + V(x)@1 + I(Vi)@2) - 1)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada penguat transimpedansi dengan $C_f$ besar, jalur umpan balik memiliki *feedforward* signifikan dari input ke output. Metode Tian berhasil memisahkan efek tersebut sehingga pembacaan PM selaras dengan *step response* transien ($\text{PM}=52^\circ$ vs prediksi naif $44^\circ$). Latihan: Sebutkan dua parameter <code>.step</code> yang dijalankan metode Tian.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan titik potong tunggal yang memutus semua jalur umpan balik aktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung verifikasi simulasi di Bab 11, 12, 14, dan 19. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan probe Tian di luar loop umpan balik (mis. di jalur input) sehingga grafik menghasilkan $-1$ datar.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Titik Injeksi Optimal di Rangkaian Nyata</h3></summary>
  <p><strong>Catatan:</strong> Aturan memilih node agar impedansi lokal mendukung akurasi tinggi dan sinyal tidak terdistorsi derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lokasi penyuntikan uji yang tepat pada penguat inverting, non-inverting, komposit, dan regulator tegangan.</p>
  <h4>Poin bahasan</h4><p>Node paling ideal: antara keluaran berimpedansi rendah ($Z_o$) dan masukan jaringan umpan balik berimpedansi tinggi ($R_f$); menghindari node *virtual ground* impedansi sangat tinggi; penempatan di rangkaian diferensial penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio impedansi optimal di titik injeksi: $Z_{\text{mundur}} \ll Z_{\text{maju}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat validitas injeksi tegangan tunggal: $|Z_{\text{out}}| < 0{,}1 |Z_{\text{in}}|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada op-amp non-inverting ($R_f=10\text{ k}\Omega, R_g=1\text{ k}\Omega$), menyuntikkan sinyal di antara pin output op-amp dan ujung atas $R_f$ memenuhi $Z_o \approx 50\ \Omega \ll 11\text{ k}\Omega$. Latihan: Tunjukkan titik injeksi terbaik pada rangkaian *Low-Dropout (LDO)* regulator linear.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem *fully differential*, diperlukan probe diferensial atau sepasang sumber simetris.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemasangan *injection resistor* $10\text{--}50\ \Omega$ pada PCB uji (Bab 18). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sumber injeksi langsung di pin inverting op-amp yang berimpedansi sangat tinggi sehingga kapasitansi parasitik kabel merusak pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang Domain Frekuensi vs Domain Waktu</h3></summary>
  <p><strong>Catatan:</strong> Prosedur wajib sebelum mempercayai hasil PM simulasi AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa angka PM dari probe Tian/Middlebrook konsisten dengan overshoot respons langkah sinyal kecil.</p>
  <h4>Poin bahasan</h4><p>Simulasi <code>.tran</code> dengan tangga $10\text{ mV}_{pp}$; pengukuran $PO\%$; perbandingan terhadap rumus orde-2 (Subbab 3.B); investigasi jika terjadi diskrepansi (tanda adanya loop tersembunyi atau *nonlinear clamping*).</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-domain consistency check: selisih taksiran PM dari AC vs transien $\le 5^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $PO\%$ terukur: $\zeta = \frac{-\ln(PO/100)}{\sqrt{\pi^2 + [\ln(PO/100)]^2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Simulasi Tian menunjukkan $\text{PM}=50^\circ$ ($PO_{\text{teori}} \approx 16\%$). Uji transien $10\text{ mV}_{pp}$ menghasilkan lonjakan dari $0\text{ mV}$ ke $11{,}6\text{ mV}$ lalu tenang di $10{,}0\text{ mV}$ ($PO=16\%$). Validasi lulus! Latihan: Jika simulasi AC berkata $\text{PM}=60^\circ$ tetapi transien menunjukkan $35\%$ overshoot, sebutkan dua dugaan penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan model SPICE pabrikan yang akurat (terutama model $Z_o$ dan *phase margin*).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 19 (daftar periksa keterbatasan model SPICE). Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak PCB hanya berbekal plot AC tanpa pernah menjalankan uji transien sinyal kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Diagram Root Locus dan Pergerakan Kutub Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan lintasan kutub lingkar tertutup di bidang kompleks-$s$ saat penguatan loop $K$ berubah dari $0$ hingga $\infty$.</p>
  <details>
  <summary><h3>A. Konsep Dasar Root Locus untuk Penguat Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kaitan antara faktor penguatan $K$ dengan pergeseran kutub menuju sumbu imajiner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan arah pergerakan kutub sistem 1, 2, dan 3 kutub saat *loop gain* dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik $1 + K \cdot L(s) = 0$; syarat sudut ($\angle L(s) = \pm 180^\circ$) dan syarat magnitudo ($K|L(s)|=1$); kutub mulai di $K=0$ dan berakhir di nol (atau $\infty$) saat $K \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Root locus: himpunan seluruh akar persamaan karakteristik saat parameter skalar $K \ge 0$ divariasikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem dua kutub ($p_1, p_2$): kedua kutub bergerak mendekat, bertemu di titik *breakaway* $s_b = (p_1+p_2)/2$, lalu memisah tegak lurus ke atas/bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem memiliki kutub di $-100$ dan $-1000\text{ rad/s}$. Titik *breakaway* berada di $-550\text{ rad/s}$. Saat $K$ dinaikkan lebih lanjut, bagian riil konstan di $-550$ namun frekuensi alami $\omega_n$ terus naik sehingga rasio redaman $\zeta$ makin kecil. Latihan: Mengapa sistem 2 kutub murni secara teoritis tidak pernah menyeberang ke RHP?</p>
  <h4>Batas Cakupan</h4><p>Aturan grafis sketsa manual dibatasi sampai orde-3; orde lebih tinggi disarankan memakai perangkat lunak numerik.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke fenomena penurunan PM saat *noise gain* diturunkan di Bab 5. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa menaikkan penguatan selalu mempercepat waktu *settling*, padahal pada sistem 3 kutub hal itu mendorong kutub melintas ke RHP.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Asimtot dan Batas Stabilitas Sistem Tiga Kutub</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara visual mengapa penguat tiga tahap tak-terkompensasi hampir selalu berosilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut asimtot, centroid, dan batas penguatan kritis $K_{\text{crit}}$ menggunakan Root Locus dan Routh-Hurwitz.</p>
  <h4>Poin bahasan</h4><p>Sudut asimtot untuk $n-m=3$ adalah $\pm 60^\circ$ dan $180^\circ$; titik centroid $\sigma_a = (\sum p_i - \sum z_j)/(n-m)$; perpotongan sumbu imajiner $j\omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Centroid: titik pusat pertemuan garis asimtot di sumbu riil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut asimtot: $\theta_k = \frac{(2k+1)\cdot 180^\circ}{n-m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tiga kutub identik di $s=-\omega_0$ memiliki $K_{\text{crit}}=8$ (tepat $18\text{ dB}$)—persis syarat osilator Phase-Shift 3-tahap (Buku 12). Bila $K>8$, sepasang kutub menyeberang ke bidang kanan. Latihan: Hitung centroid untuk sistem tiga kutub di $-1, -10, -100\text{ krad/s}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis diasumsikan linier tanpa saturasi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung batas fisik *gain* pada penguat BJT 3-tahap dan *Phase-Shift Oscillator* (Buku 12). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kutub ketiga di frekuensi tinggi karena menganggap "hanya 2 kutub dominan" saat sebenarnya $K$ besar mendorongnya mendekati sumbu $j\omega$.</p>
  </details>
  <details>
  <summary><h3>C. Menarik Root Locus ke Kiri dengan Penambahan Zero</h3></summary>
  <p><strong>Catatan:</strong> Visualisasi intuitif cara kerja kompensasi *lead* di bidang kompleks-$s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara geometris bagaimana penambahan *zero* LHP menarik cabang Root Locus menjauhi sumbu imajiner.</p>
  <h4>Poin bahasan</h4><p>Analogi gravitasi (kutub menolak, nol menarik); pengaruh posisi nol terhadap $\zeta$ dan *settling time*; efek negatif bila nol ditempatkan di RHP.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis redaman konstan: sinar lurus dari titik asal membentuk sudut $\theta = \arccos(\zeta)$ terhadap sumbu riil negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\zeta=0{,}707$ ($\text{PM}\approx 65^\circ$), sudut sinar adalah $\theta = 45^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menempatkan nol di antara kutub kedua dan ketiga pada sistem 3-kutub merubah jumlah kelebihan kutub $n-m$ dari $3$ menjadi $2$ (asimtot berubah dari $\pm 60^\circ$ ke $\pm 90^\circ$), sehingga sistem stabil untuk seluruh nilai $K>0$. Latihan: Tentukan sudut garis $\zeta=0{,}5$ dari sumbu riil negatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penempatan kutub (*pole placement* ruang keadaan).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kompensasi *lead* pada Bab 9 dan 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan nol terlalu jauh di kiri sehingga efek penarikannya hilang pada penguatan kerja normal.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Routh-Hurwitz untuk Uji Kestabilan Aljabar Cepat</h3></summary>
  <p><strong>Catatan:</strong> Metode aljabar klasik tanpa menggambar grafik untuk memverifikasi rentang $K$ stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel Routh-Hurwitz orde-3 dan orde-4 serta mencari rentang nilai $K$ dan frekuensi osilasi kritis.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu semua koefisien polinomial positif; aturan perubahan tanda di kolom pertama; persamaan bantu (*auxiliary polynomial*) untuk menemukan titik potong sumbu $j\omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah perubahan tanda di kolom pertama tabel Routh sama dengan jumlah akar karakteristik di RHP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $s^3 + a_2 s^2 + a_1 s + a_0 = 0$: syarat stabil adalah $a_2, a_1, a_0 > 0$ dan $a_2 a_1 > a_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Persamaan $s^3 + 6s^2 + 11s + (6+K) = 0$ memberi syarat $6(11) > 6+K \Rightarrow K < 60$. Pada $K=60$, persamaan bantu $6s^2 + 66 = 0$ memberi osilasi di $\omega = \sqrt{11} = 3{,}32\text{ rad/s}$. Latihan: Cari rentang $K$ stabil untuk $s^3 + 10s^2 + 24s + K = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku langsung untuk fungsi transendental dengan waktu tunda $e^{-s\tau_d}$ tanpa pendekatan Padé.</p>
  <h4>Keterkaitan</h4><p>Pelengkap aljabar untuk Root Locus dan Bode. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah ada koefisien yang bernilai nol atau negatif sebelum membangun tabel Routh.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Root Locus, Bode, dan Nyquist dalam Satu Alur Desain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan komparatif ketiga representasi stabilitas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih diagram paling efektif untuk tahap spesifikasi, sintesis kompensasi, dan verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>Bode untuk pembacaan margin cepat dari datasheet/lab; Nyquist untuk sistem *non-minimum phase* dan *conditionally stable*; Root Locus untuk melihat efek variasi parameter tunggal ($K, R_f, C_L$).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga serangkai domain frekuensi/kompleks: Bode, Nyquist, Root Locus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus tambahan—fokus pada tabel pemetaan kekuatan tiap metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat merancang op-amp penggerak beban kapasitif, Bode Plot menunjukkan penurunan PM saat $C_L$ naik, sementara Root Locus menampilkan pergerakan sepasang kutub menuju sumbu $j\omega$ saat $R_{iso}=0$. Latihan: Susun skenario di mana Root Locus lebih informatif daripada Bode Plot.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem kontrol analog LTI satu masukan satu keluaran (SISO).</p>
  <h4>Keterkaitan</h4><p>Penutup blok teori (Bab 1–8) dan pintu masuk ke blok teknik kompensasi praktis (Bab 9–17). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Terpaku hanya pada satu alat analisis sehingga buta terhadap patologi stabilitas yang mudah terlihat di diagram lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teknik Kompensasi Dominan-Pole, Lag, dan Lead</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan empat keluarga kompensasi klasik yang menjadi fondasi seluruh sirkuit stabilisasi analog di Bab 10–17.</p>
  <details>
  <summary><h3>A. Kompensasi Lag (Penurunan Bandwidth untuk Stabilitas)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $f_{gc}$ ke bawah frekuensi kutub kedua dengan menempatkan kutub kompensasi di frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kompensator *lag* RC dan mengevaluasi trade-off pengurangan *gain* di frekuensi tinggi terhadap kecepatan respons.</p>
  <h4>Poin bahasan</h4><p>Prinsip menggeser $f_{gc}$ ke kiri tanpa mengorbankan *DC gain*; penggunaan jaringan $R_1\text{--}R_2\text{--}C$; risiko memperpanjang *settling time* dan menurunkan PSRR frekuensi menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih lag: $G_c(s) = \frac{1 + s/\omega_z}{1 + s/\omega_p}$ dengan $\omega_p < \omega_z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atenuasi frekuensi tinggi: $20\log_{10}(\omega_p/\omega_z)$ dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem memiliki $f_{gc}$ awal terlalu tinggi sehingga $\text{PM}=15^\circ$. Menambahkan kompensasi *lag* dengan atenuasi $-12\text{ dB}$ ($\omega_z/\omega_p=4$) mendorong $f_{gc}$ turun $4\times$ ke area di mana fasa masih $-120^\circ$ ($\text{PM}=60^\circ$). Latihan: Di mana sebaiknya $\omega_z$ ditempatkan relatif terhadap $f_{gc}$ baru agar kontribusi fasa negatif lag minimal?</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk aplikasi yang membutuhkan lebar pita tertutup tetap maksimal.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke implementasi *input-lag* pada op-amp (Bab 10). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan $\omega_z$ tepat di $f_{gc}$ baru sehingga geseran fasa negatif dari lag sendiri malah menggerus margin fasa sebesar $-45^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Lead (Penambahan Fasa Positif di Crossover)</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan margin fasa di dekat $f_{gc}$ tanpa mengorbankan kecepatan respons transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penempatan nol dan kutub kompensator *lead* agar puncak fasa maksimum $\phi_{\max}$ jatuh tepat di $f_{gc}$ baru.</p>
  <h4>Poin bahasan</h4><p>Keunggulan mempertahankan (atau menaikkan) bandwidth; perhitungan faktor $\alpha$; bahaya amplifikasi derau frekuensi tinggi akibat kenaikan penguatan $1/\alpha$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih lead: $G_c(s) = \frac{1 + s/\omega_z}{1 + s/\omega_p}$ dengan $\omega_z < \omega_p = \omega_z/\alpha$ ($0 < \alpha < 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sin(\phi_{\max}) = \frac{1-\alpha}{1+\alpha}$; frekuensi puncak fasa: $\omega_m = \sqrt{\omega_z \omega_p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk menyuntikkan fasa tambahan $\phi_{\max}=45^\circ$, dibutuhkan $\alpha = (1-\sin 45^\circ)/(1+\sin 45^\circ) = 0{,}1716$ (rasio $\omega_p/\omega_z=5{,}83$). Jika $f_{gc}$ baru di $100\text{ kHz}$, maka $f_z = 100/\sqrt{5{,}83} = 41{,}4\text{ kHz}$ dan $f_p = 241{,}4\text{ kHz}$. Latihan: Hitung nilai $\alpha$ untuk tambahan fasa maksimum $30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Sulit menghasilkan dorongan fasa $>60^\circ$ dalam satu tahap karena menuntut rasio $\alpha < 0{,}07$ (penguatan derau $>23\text{ dB}$).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kompensasi *feedback capacitor* pada Bab 10 dan Bab 11. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan bahwa penguatan *lead* mendorong $f_{gc}$ bergeser ke kanan sehingga $\phi_{\max}$ meleset dari titik crossover aktual.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Lead-Lag dan Pembagian Spektrum Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan *DC gain* tinggi dan akurasi dari lag dengan kecepatan serta PM tinggi dari lead.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kompensator dua-tahap *lead-lag* ketika satu jaringan lead atau lag saja tidak mencukupi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan pita kerja (lag di frekuensi rendah, lead di dekat $f_{gc}$); penempatan dua nol dan dua kutub; perbandingan terhadap kompensator PID analog.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_c(s) = \frac{(1+s/\omega_{z1})(1+s/\omega_{z2})}{(1+s/\omega_{p1})(1+s/\omega_{p2})}$ dengan $\omega_{p1} < \omega_{z1} < \omega_{z2} < \omega_{p2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sama seperti kombinasi rumus Subbab 9.A dan 9.B yang dipisahkan minimal satu dekade.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Loop kontrol servo memerlukan *error steady-state* nol (gain DC besar) dan $\text{PM}=60^\circ$ pada $f_{gc}=500\text{ Hz}$. Jaringan lag bekerja di $1\text{--}10\text{ Hz}$ sedangkan jaringan lead memusatkan dorongan fasa $+45^\circ$ di $500\text{ Hz}$. Latihan: Jelaskan urutan langkah perancangan *lead-lag* yang tidak saling mengganggu.</p>
  <h4>Batas Cakupan</h4><p>Kompensasi ruang keadaan/digital dibahas di bidang kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke implementasi kompensasi eksternal op-amp (Bab 10) serta stabilitas regulator linier LDO (Bab 14). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan $\omega_{z1}$ dan $\omega_{z2}$ terlalu rapat sehingga saling mendistorsi perhitungan sudut fasa maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Feedforward dan Pengaruhnya terhadap Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat respons terhadap gangguan atau perubahan input tanpa mengubah persamaan karakteristik loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur *feedforward* dari *feedback* dan memahami mengapa *feedforward* tidak menggeser kutub stabilitas loop.</p>
  <h4>Poin bahasan</h4><p>Mekanisme *zero* transmisi dari jalur maju; aplikasi *feedforward capacitor* $C_{ff}$ pada regulator tegangan; pemisahan *closed-loop poles* vs *zeros*.</p>
  <h4>Definisi &amp; notasi</h4><p>Feedforward path: jalur sinyal paralel yang memintas elemen lambat tanpa menutup umpan balik baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika jalur *feedforward* murni di luar loop, penyebut $1+T(s)$ tetap sama; hanya pembilang yang memperoleh nol baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menambahkan $C_{ff}$ paralel resistor atas pembagi tegangan umpan balik LDO menciptakan pasangan zero-pole yang menaikkan PM lokal tanpa harus mengubah kompensasi internal IC. Latihan: Mengapa nilai $C_{ff}$ yang terlalu besar tetap berisiko menaikkan *ripple* keluaran?</p>
  <h4>Batas Cakupan</h4><p>Kompensasi *feedforward* sensitif terhadap akurasi pencocokan parameter komponen.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan *Miller feedforward* dan Bab 14 (regulator LDO). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan *feedforward* dengan *positive feedback* tanpa memeriksa topologi penjumlahannya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Trade-Off: Bandwidth, Derau, dan Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria pemilihan keluarga kompensasi berbasis kebutuhan sistem nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kompensasi Lag, Lead, Lead-Lag, dan Dominant-Pole menurut 4 metrik utama desain.</p>
  <h4>Poin bahasan</h4><p>Bandwidth tertutup, *settling time*, penguatan derau pita tinggi (*noise gain*), serta kompleksitas jumlah komponen dan sensitivitas toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Noise peaking: amplifikasi derau tegangan input pada pita frekuensi di sekitar $f_{gc}$ akibat *zero* kompensasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan derau RMS kasar sebanding dengan $\sqrt{f_{p}/f_{z}}$ pada wilayah *lead*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk penguat sensor suhu DC lambat ($<10\text{ Hz}$), kompensasi *dominant-pole/lag* unggul karena menekan derau pita tinggi. Untuk *driver* ADC berkecepatan tinggi, kompensasi *lead* atau *in-the-loop* lebih dipilih agar *settling time* tetap cepat. Latihan: Pilih metode kompensasi terbaik untuk osilator presisi dan penguat audio.</p>
  <h4>Batas Cakupan</h4><p>Rangkuman kualitatif-kuantitatif lintas keluarga kompensasi.</p>
  <h4>Keterkaitan</h4><p>Pintu masuk ke implementasi spesifik op-amp pada Bab 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai kompensasi *lead* agresif pada sistem berderau tinggi sehingga output penuh *jitter* frekuensi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kompensasi Eksternal pada Rangkaian Op-Amp Praktis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori kompensasi Bab 9 menjadi skematik resistor-kapasitor konkret di sekitar pin op-amp.</p>
  <details>
  <summary><h3>A. Feedback Lead Compensation ($C_f$ Paralel $R_f$)</h3></summary>
  <p><strong>Catatan:</strong> Teknik paling umum untuk menstabilkan penguat yang memiliki kapasitansi parasitik di pin inverting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $C_f$ yang tepat untuk menetralkan kutub akibat $C_{in}$ atau kapasitansi kabel/sensor.</p>
  <h4>Poin bahasan</h4><p>Mekanisme *zero* di $1/\beta$; pemilihan kapasitor C0G/NP0 ber-toleransi kecil; pertimbangan tata letak *guard ring* dan minimalisasi kapasitansi parasitik papan.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut kapasitor umpan balik: $f_f = \frac{1}{2\pi R_f C_f}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal praktis (target $\text{PM}\approx 65^\circ$): $C_f \approx \sqrt{\frac{C_{in}}{\pi R_f f_u}}$ atau $C_f = C_{in} \cdot (R_i/R_f)$ untuk kompensasi *pole-zero cancellation* pada penguat resistif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat non-inverting $R_i=1\text{ k}\Omega$, $R_f=9\text{ k}\Omega$, dengan $C_{in}=10\text{ pF}$. Untuk menyamakan konstanta waktu $R_f C_f = R_i C_{in}$, diperlukan $C_f = 10\text{ pF} \times (1/9) = 1{,}11\text{ pF}$. Latihan: Hitung $C_f$ jika $R_f=100\text{ k}\Omega$ dan $R_i=10\text{ k}\Omega$ dengan $C_{in}=15\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak efektif bila penyebab osilasi adalah beban kapasitif $C_L$ murni di output tanpa isolasi (lihat Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 11 (TIA) dan Analog Devices MT-059. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor terlalu kecil yang ternyata kalah besar oleh kapasitansi parasitik *pad* SMD $0805$ ($\sim 0{,}5\text{ pF}$).</p>
  </details>
  <details>
  <summary><h3>B. Input-Lag Compensation ($R_c$ dan $C_c$ Lintas Input)</h3></summary>
  <p><strong>Catatan:</strong> Solusi stabilisasi saat *noise gain* terlalu rendah (mis. memakai op-amp dekompensasi pada gain rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang cabang seri $R_c\text{--}C_c$ di antara pin $+$ dan $-$ agar *noise gain* naik pada frekuensi crossover.</p>
  <h4>Poin bahasan</h4><p>Keunggulan tidak mengganggu penguatan DC maupun presisi *offset* DC; perhitungan $f_z$ dan $f_p$ pada kurva $1/\beta$; konsekuensi peningkatan *noise gain* pita tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_c$ membatasi kenaikan *noise gain* maksimum; $C_c$ memblokir jalur DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>$G_{n,\max} = 1 + \frac{R_f}{R_i \parallel R_c}$; lokasi nol: $f_z = \frac{1}{2\pi (R_c + R_i\parallel R_f) C_c}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp dekompensasi ($G_{\min}=10$) dipakai pada penguat non-inverting $R_f=1\text{ k}\Omega, R_i=1\text{ k}\Omega$ ($G=2$). Dipilih $R_c=125\ \Omega$ sehingga $R_i\parallel R_c = 111\ \Omega$ dan $G_{n,\max}=1+1000/111=10{,}0$. Dengan $f_z=100\text{ kHz}$, $C_c \approx 2{,}5\text{ nF}$. Latihan: Tentukan nilai $R_c$ untuk target $G_{n,\max}=5$ pada $R_f=R_i=2\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk sumber sinyal berimpedansi tinggi karena $R_c\text{--}C_c$ membebani sumber pada frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis konsep *noise gain shaping* Subbab 5.C. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih $C_c$ terlalu besar sehingga kenaikan derau sudah mulai di pita audio/sinyal berguna.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Keluaran ($R_{iso}$) dan Dual-Feedback (In-the-Loop)</h3></summary>
  <p><strong>Catatan:</strong> Pengantar singkat dua teknik paling ampuh untuk beban kapasitif sebelum dibedah mendalam di Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan isolasi resistor seri sederhana ($R_{iso}$) terhadap *dual-feedback* ($R_{iso} + R_f + C_f$) untuk menjaga akurasi DC.</p>
  <h4>Poin bahasan</h4><p>Masalah jatuh tegangan DC akibat $R_{iso}$ saat beban resistif paralel $C_L$; cara jalur ganda memisahkan umpan balik DC (dari sisi beban) dan umpan balik AC (dari sisi output op-amp).</p>
  <h4>Definisi &amp; notasi</h4><p>Dual-feedback compensation: $R_f$ besar mengambil sinyal DC di belakang $R_{iso}$, sedangkan $C_f$ mengambil sinyal AC cepat langsung dari pin output op-amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan frekuensi peralihan: $\frac{1}{2\pi R_f C_f} \ll \frac{1}{2\pi R_{iso} C_L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Beban $C_L=100\text{ nF} \parallel R_L=1\text{ k}\Omega$. Jika hanya memakai $R_{iso}=100\ \Omega$ di luar loop, galat tegangan DC mencapai $-9{,}1\%$. Dengan *dual-feedback*, galat DC kembali menjadi $\approx 0\%$ karena $R_f$ terhubung di simpul beban. Latihan: Mengapa $R_{iso}$ tidak boleh terlalu kecil ($<5\ \Omega$) meski memakai *dual-feedback*?</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam perhitungan optimum $R_{iso}$, $R_f$, dan $C_f$ disajikan penuh di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 12 (Stabilitas Beban Kapasitif). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan $R_f$ dan $C_f$ ke simpul yang sama sehingga jalur AC cepat tidak terpisah dari beban $C_L$.</p>
  </details>
  <details>
  <summary><h3>D. Snubber Output ($R_s + C_s$) ke Ground</h3></summary>
  <p><strong>Catatan:</strong> Metode stabilisasi alternatif saat resistor seri $R_{iso}$ di jalur sinyal tidak diperbolehkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara jaringan *snubber* RC paralel beban menambah redaman pada kutub resonansi keluaran.</p>
  <h4>Poin bahasan</h4><p>Aplikasi pada jalur referensi tegangan presisi dan *rail splitter*; peran $R_s$ dalam mendisipasikan energi resonansi; perhitungan titik $C_s \gg C_L$ agar efektif di dekat $f_{gc}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Output snubber: jaringan seri $R_s\text{--}C_s$ yang dihubungkan dari pin output op-amp ke ground.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal praktis: $R_s \approx Z_o$ op-amp pada $f_{gc}$, dan $C_s \approx 3\text{--}10 \cdot C_L$ (atau disesuaikan agar $1/(2\pi R_s C_s) \approx f_{gc}/10$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Referensi tegangan dengan $C_L=10\text{ nF}$ dan $Z_o \approx 50\ \Omega$ berosilasi di $500\text{ kHz}$. Pemasangan *snubber* $R_s=47\ \Omega$ seri $C_s=47\text{ nF}$ menambah beban resistif terkendali pada frekuensi resonansi tanpa merusak impedansi DC $0\ \Omega$. Latihan: Hitung disipasi daya pada $R_s$ saat sinyal sinus $1\text{ V}_{rms}$ di $500\text{ kHz}$ hadir di output.</p>
  <h4>Batas Cakupan</h4><p>Meningkatkan arus keluaran AC dan konsumsi daya dinamis op-amp pada frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Alternatif utama untuk *reference buffer* ADC (Bab 16). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang $C_s$ besar langsung ke ground tanpa $R_s$ seri (malah memperparah osilasi).</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Komponen Pasif Kompensasi dan Parasitiknya</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kegagalan kompensasi akibat perilaku non-ideal resistor dan kapasitor SMD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dielektrik kapasitor dan jenis resistor yang tepat agar nilai kompensasi stabil terhadap tegangan, suhu, dan frekuensi.</p>
  <h4>Poin bahasan</h4><p>C0G/NP0 (stabil, koefisien suhu $\pm 30\text{ ppm}/^\circ\text{C}$) vs X7R (kehilangan hingga $50\%$ kapasitansi di bawah bias DC); batas parasitik ESL kapasitor SMD; pemilihan toleransi resistor $1\%$ atau $0{,}1\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>DC-bias capacitance derating: penurunan kapasitansi efektif kapasitor keramik tipe II (X5R/X7R) saat diberi tegangan DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi resonansi diri kapasitor: $f_{\text{SRF}} = \frac{1}{2\pi\sqrt{L_{\text{ESL}} C}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kapasitor keramik X7R $100\text{ pF}$ yang dipakai di $C_f$ memiliki *drift* suhu $\pm 15\%$, cukup untuk menggeser lokasi nol kompensasi dan memunculkan peaking. Menggantinya ke C0G/NP0 menjaga nilai stabil dalam $\pm 0{,}5\%$ sepanjang $-55^\circ\text{C}$ hingga $+125^\circ\text{C}$. Latihan: Hitung $f_{\text{SRF}}$ dari kapasitor SMD 0603 ($L_{\text{ESL}}=0{,}8\text{ nH}$) bernilai $10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi frekuensi gelombang mikro $>1\text{ GHz}$, gunakan komponen RF ukuran 0201 atau *thin-film*.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke praktik layout PCB stabilitas pada Bab 18. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitor keramik Y5V/Z5U murahan untuk jaringan kompensasi loop atau decoupling presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Stabilitas Penguat Transimpedansi (TIA) dan Kapasitansi Dioda</h2></summary>
<p><strong>Catatan:</strong> Mengurai penyebab utama peaking dan osilasi pada antarmuka fotodioda akibat kapasitansi input total.</p>
  <details>
  <summary><h3>A. Model Noise Gain TIA dengan Kapasitansi Input Total</h3></summary>
  <p><strong>Catatan:</strong> Kapasitansi fotodioda dan input op-amp membentuk nol pada kurva 1/beta yang memangkas phase margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih noise gain TIA yang memperhitungkan kapasitansi sumber $C_s$, kapasitansi input op-amp, dan kapasitansi umpan balik.</p>
  <h4>Poin bahasan</h4><p>Komponen $C_{in} = C_d + C_{cm} + C_{diff} + C_{stray}$; mekanisme transisi kemiringan $1/\beta$ dari $0\text{ dB/dec}$ menjadi $+20\text{ dB/dec}$ di $f_z$; risiko ROC $40\text{ dB/dec}$ saat bertemu kurva $A_{ol}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi total input $C_1$: jumlah kapasitansi sambungan fotodioda, kapasitansi *common-mode* serta diferensial op-amp, dan kapasitansi parasitik jalur PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{\beta(s)} = \frac{1 + s R_2 (C_1 + C_2)}{1 + s R_2 C_2}$, dengan $f_z = \frac{1}{2\pi R_2 (C_1 + C_2)}$ dan $f_p = \frac{1}{2\pi R_2 C_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Photodiode berkapasitansi $C_d=40\text{ pF}$, op-amp $C_{in}=7\text{ pF}$, parasitik PCB $3\text{ pF}$ memberi $C_1=50\text{ pF}$. Dengan $R_2=100\text{ k}\Omega$, diperoleh $f_z \approx 31{,}8\text{ kHz}$. Tanpa $C_2$, $1/\beta$ menanjak terus hingga memotong $A_{ol}$ dengan ROC $40\text{ dB/dec}$. Latihan: Hitung pergeseran $f_z$ jika *reverse bias* menurunkan $C_d$ menjadi $15\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penguat *voltage-feedback* (VFB) dalam pita linear sebelum *slew-rate limiting*.</p>
  <h4>Keterkaitan</h4><p>Menggunakan metode *Rate of Closure* dari Bab 4 dan teknik kompensasi nol-kutub Bab 9. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung kapasitansi fotodioda dari datasheet tanpa memasukkan $C_{cm}$, $C_{diff}$, dan parasitik jalur input.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Kapasitor Umpan Balik $C_2$ untuk Phase Margin 45° dan 65°</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada persamaan klasik desain stabilitas TIA agar respons frekuensi rata tanpa peaking berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $C_2$ (atau $C_f$) optimal berdasarkan $C_1$, $R_2$, dan frekuensi *unity-gain* $f_u$ op-amp.</p>
  <h4>Poin bahasan</h4><p>Posisi nol-kutub optimal relatif terhadap frekuensi potong $f_c = \sqrt{f_z f_u}$; perbandingan desain PM $45^\circ$ vs PM $65^\circ$ (redaman Butterworth); penyesuaian untuk nilai komponen E12/E24.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi kompensasi kritis $C_{2,\text{opt}}$: nilai kapasitor paralel $R_2$ yang menempatkan kutub $1/\beta$ tepat pada perpotongan loop gain untuk menghasilkan PM target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk PM $\approx 45^\circ$ (ADI MT-059): $C_2 = \sqrt{\frac{C_1}{2\pi R_2 f_u}}$. Untuk PM $\approx 65^\circ$ (tanpa peaking berarti): $C_2 \approx 2\sqrt{\frac{C_1}{2\pi R_2 f_u}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diketahui $C_1=50\text{ pF}$, $R_2=100\text{ k}\Omega$, dan $f_u=10\text{ MHz}$. Diperoleh $C_2 = \sqrt{50\times 10^{-12}/(2\pi \cdot 10^5 \cdot 10^7)} \approx 2{,}82\text{ pF}$ untuk PM $45^\circ$, atau sekitar $5{,}6\text{ pF}$ untuk PM $65^\circ$. Latihan: Tentukan *bandwidth* sinyal $-3\text{ dB}$ jika dipilih kapasitor standar $5{,}6\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsikan $C_1 \gg C_2$ dan op-amp memiliki satu kutub dominan pada kurva $A_{ol}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk analisis derau penguat fotodioda pada studi kasus Bab 19. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang $C_2$ terlalu besar sehingga *bandwidth* sinyal hancur atau terlalu kecil hingga terjadi peaking.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off Bandwidth, Noise Gain Peaking, dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Nilai $C_2$ kecil memperlebar pita sinyal namun memicu lonjakan derau tegangan pada frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pertukaran antara kecepatan tanggap pulsa optik, kestabilan loop, dan *integrated output noise*.</p>
  <h4>Poin bahasan</h4><p>Peningkatan $1/\beta$ di antara $f_z$ dan $f_p$ yang memperkuat $e_n$ op-amp; rumus *bandwidth* transimpedansi $f_{-3\text{dB}} = \sqrt{f_u / (2\pi R_2 C_1)}$ pada kondisi optimal; peran *reverse bias* dioda.</p>
  <h4>Definisi &amp; notasi</h4><p>Noise gain peaking: amplifikasi selektif spektrum derau tegangan input op-amp pada pita antara nol $f_z$ dan kutub $f_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gain derau datar maksimum: $G_{N,\max} = 1 + \frac{C_1}{C_2}$; *bandwidth* ideal sekitar $f_{3\text{dB}} \approx \frac{1}{2\pi R_2 C_2}$ saat PM $\approx 65^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $C_1=50\text{ pF}$ dan $C_2=5{,}6\text{ pF}$, penguatan derau asimtotik mencapai $G_{N,\max} = 1 + 50/5{,}6 \approx 9{,}93$ ($\approx 19{,}9\text{ dB}$), sedangkan *bandwidth* transimpedansi dibatasi di $f_{3\text{dB}} \approx 284\text{ kHz}$. Latihan: Bandingkan $G_{N,\max}$ jika $C_2$ diperkecil menjadi $2{,}7\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan derau arus *shot* fotodioda dan derau Johnson resistor $R_2$ secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan strategi kompensasi *lead* di Bab 9. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp berderau rendah dengan kapasitansi input besar sehingga memperburuk *noise gain peaking*.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Kapasitansi Parasitik Resistor $R_2$ dan Pemilihan Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Pada nilai $R_2$ tinggi, kapasitansi bodi resistor sebesar $0{,}2\text{ pF}$ sudah mendominasi kompensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis op-amp (CMOS/JFET vs Bipolar) dan konstruksi resistor umpan balik agar $C_2$ tidak terlampaui oleh parasitik.</p>
  <h4>Poin bahasan</h4><p>Nilai parasitik SMD 0603 ($\approx 0{,}05\text{--}0{,}15\text{ pF}$) vs *through-hole* ($0{,}3\text{--}0{,}5\text{ pF}$); teknik memotong *ground plane* di bawah pad input; kompensasi dengan *T-network* bila diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi parasitik resistor $C_{pR}$: kopling elektrostatik antar terminal elektroda resistor yang paralel secara fisik dengan nilai resistansinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitansi efektif umpan balik: $C_{2,\text{eff}} = C_{2,\text{ext}} + C_{pR} + C_{\text{pad}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika perhitungan menuntut $C_2=0{,}8\text{ pF}$ pada $R_2=1\text{ M}\Omega$, parasitik PCB sebesar $0{,}5\text{ pF}$ plus bodi resistor $0{,}2\text{ pF}$ sudah menyumbang $0{,}7\text{ pF}$, sehingga hanya diperlukan kapasitor eksternal kecil atau *layout* khusus tanpa *ground plane* di bawah jalur *summing junction*. Latihan: Hitung $f_p$ jika tiga resistor $330\text{ k}\Omega$ dipasang seri untuk menekan $C_{pR}$ total.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi resistor *thick-film* bertegangan tinggi $>100\text{ V}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke praktik *guard ring* dan layout PCB pada Bab 18. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor kompensasi $1\text{ pF}$ tanpa memperhitungkan parasitik $C_{pR}$ yang menggeser *bandwidth* turun drastis.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi TIA Menggunakan Simulasi AC Loop Gain dan Transient</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metode Middlebrook/Tian dengan uji pulsa arus fotodioda untuk mengonfirmasi bebas osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi nilai $C_2$ terhadap variasi sudut proses komponen (toleransi $\pm 20\%$ pada $C_d$ dan $f_u$).</p>
  <h4>Poin bahasan</h4><p>Penyusunan model sumber arus *pulse* paralel $C_d$; penempatan probe AC Tian di keluaran op-amp; *stepping* parameter <code>C2</code> dan <code>Cd</code> untuk melihat *overshoot* terburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas stabilitas sudut terburuk: evaluasi PM pada kombinasi $C_d$ maksimum, $f_u$ maksimum, dan $C_2$ minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan kestabilan langkah: target *overshoot* $<23\%$ (PM $>45^\circ$) sesuai panduan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat simulasi *step* <code>C2</code> di nilai <code>1.8p</code>, <code>3.3p</code>, dan <code>5.6p</code>, respons *transient* menunjukkan osilasi 2 puncak (PM $\approx 40{,}6^\circ$ menurut TI SLVA381B) pada <code>1.8p</code>, dan meluruh cepat tanpa *ringing* pada <code>5.6p</code>. Latihan: Rancang *parameter sweep* SPICE untuk memetakan PM saat $C_d$ bervariasi dari $20\text{ pF}$ hingga $80\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan model makromodel SPICE vendor memodelkan impedansi keluaran $Z_o$ dan kapasitansi input secara realistis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur injeksi loop Bab 7. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Melakukan simulasi hanya dengan nilai tipikal tanpa memeriksa sudut toleransi kapasitansi fotodioda.</p>
  </details>
  <details>
  <summary><h3>F. Topologi Bootstrap Kapasitansi Dioda untuk TIA Pita Lebar</h3></summary>
  <p><strong>Catatan:</strong> Teknik lanjutan untuk menekan kapasitansi efektif fotodioda luas agar bandwidth sinyal tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara *bootstrapping* dengan JFET atau buffer cepat menjaga tegangan di sepanjang fotodioda konstan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penghapusan arus pengisian $C_d \cdot dV/dt$; batasan stabilitas loop *bootstrap* lokal; perbandingan biaya dan kerumitan terhadap *reverse bias* DC.</p>
  <h4>Definisi &amp; notasi</h4><p>Bootstrapping dioda: teknik umpan balik positif terkontrol yang menggerakkan katoda/anoda fotodioda mengikuti tegangan input sehingga kapasitansi efektifnya menurun tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitansi efektif tereduksi: $C_{d,\text{eff}} = C_d (1 - A_v)$, dengan $A_v$ mendekati $+0{,}95$ hingga $+0{,}99$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Fotodioda area besar berkapasitansi $C_d=500\text{ pF}$ di-*bootstrap* oleh buffer ber-gain $0{,}96$, sehingga kapasitansi efektif turun ke $20\text{ pF}$ ($25\times$ lebih kecil) dan memungkinkan pita sinyal TIA jauh lebih lebar. Latihan: Hitung margin keamanan bila *gain* buffer naik menjadi $1{,}01$ (risiko osilasi!).</p>
  <h4>Batas Cakupan</h4><p>Menambah derau tegangan buffer ke dalam *noise floor* rangkaian dan wajib diuji stabilitas lokalnya.</p>
  <h4>Keterkaitan</h4><p>Pengembangan lanjutan dari Subbab A dan B Bab 11. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan *gain* jalur *bootstrap* melebihi $+1$ sehingga memicu osilasi negatif resistif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Beban Kapasitif: Kabel Koaksial, Input ADC, dan Jaringan Isolasi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis interaksi impedansi keluaran loop terbuka op-amp dengan kapasitansi beban murni maupun kabel.</p>
  <details>
  <summary><h3>A. Kutub Beban $f_{pL}$ dari Impedansi Output Open-Loop $Z_o$</h3></summary>
  <p><strong>Catatan:</strong> Beban kapasitif tidak langsung memutus loop pada $A_{ol}$ ideal, melainkan melalui interaksi dengan $R_o$/$Z_o$ aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara impedansi keluaran $Z_o$ dan $C_L$ membentuk kutub tambahan yang memangkas phase margin.</p>
  <h4>Poin bahasan</h4><p>Perbedaan impedansi keluaran *open-loop* ($Z_o$, puluhan hingga ratusan ohm) vs *closed-loop* ($Z_{out}$); penambahan kemiringan $-20\text{ dB/dec}$ di kurva $A_{ol}$ yang menghasilkan ROC $40\text{ dB/dec}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kutub beban kapasitif $f_{pL}$: frekuensi tempat reaktansi kapasitif beban sama dengan impedansi keluaran *open-loop* op-amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{pL} = \frac{1}{2\pi Z_o C_L}$, dan penguatan terbebani menjadi $A_{ol,\text{loaded}}(s) = A_{ol}(s) \cdot \frac{1}{1 + s Z_o C_L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Op-amp berimpedansi $Z_o=100\ \Omega$ mengemudikan kabel berkapasitansi $C_L=10\text{ nF}$. Kutub beban jatuh di $f_{pL} = 1/(2\pi \cdot 100 \cdot 10^{-8}) \approx 159\text{ kHz}$. Jika $f_{gc}$ rangkaian berada di $1\text{ MHz}$, kutub tersebut menyumbang hampir $-81^\circ$ pergeseran fasa tambahan. Latihan: Hitung $f_{pL}$ untuk beban $1\text{ nF}$ pada $Z_o=50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan $Z_o$ resistif murni pada frekuensi potong; op-amp tertentu memiliki $Z_o$ induktif di frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemodelan kompensasi Bab 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kestabilan beban kapasitif menggunakan impedansi *closed-loop* yang sangat kecil ($<1\ \Omega$).</p>
  </details>
  <details>
  <summary><h3>B. Desain Resistor Isolasi Seri ($R_{iso}$) dan Dampak Drop Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan $R_{iso}$ di antara pin output dan beban kapasitif menempatkan nol stabilisasi di kurva loop gain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $R_{iso}$ minimum yang aman sekaligus mengevaluasi penurunan akurasi DC akibat arus beban.</p>
  <h4>Poin bahasan</h4><p>Posisi nol $f_z = 1/(2\pi R_{iso} C_L)$ vs kutub baru $f_p = 1/(2\pi (Z_o + R_{iso}) C_L)$; trade-off redaman osilasi vs jatuh tegangan $I_L R_{iso}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor isolasi $R_{iso}$: resistor seri di jalur keluaran op-amp yang memisahkan node umpan balik dari beban kapasitif langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan awal praktis: $R_{iso}$ dipilih agar $f_z \le f_{gc}/3$ atau sekitar $R_{iso} \approx \frac{1}{2\pi C_L (f_{gc}/3)} - Z_o$ (jika $>0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk beban $C_L=10\text{ nF}$ dan $Z_o=100\ \Omega$ dengan $f_{gc}=500\text{ kHz}$, pemasangan $R_{iso}=33\ \Omega$ menggeser nol ke $f_z \approx 482\text{ kHz}$ dan memisahkan fasa negatif. Bila arus beban DC hanya $10\ \mu\text{A}$, galat tegangan DC cuma $0{,}33\text{ mV}$. Latihan: Hitung galat DC bila arus beban naik menjadi $5\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak optimal untuk aplikasi yang menuntut impedansi sumber DC $<1\ \Omega$ pada arus tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknik *dual-feedback* di Subbab C. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $R_{iso}$ di dalam loop umpan balik tanpa jalur kapasitif langsung.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Dual-Feedback ($R_{iso}$ + $R_F$ + $C_F$) untuk Akurasi DC</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan jalur umpan balik DC (di sisi beban) dan jalur AC (langsung dari pin output op-amp).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian pengemudi beban kapasitif yang tetap stabil secara AC dan presisi $0\text{ mV}$ secara DC.</p>
  <h4>Poin bahasan</h4><p>Fungsi $R_{iso}$ di dalam loop DC bersama $R_F$; kapasitor $C_F$ sebagai pintas AC di atas frekuensi silang $f_x$; syarat $C_F \gg C_L$ pada perhitungan rasio stabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Dual-feedback loop: arsitektur dua jalur umpan balik di mana sinyal frekuensi rendah mengambil referensi setelah $R_{iso}$ dan sinyal frekuensi tinggi mengambil langsung dari pin output op-amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar stabilisasi (mis. dengan $R_{iso}$ dan resistor isolasi umpan balik $R_x$): $R_F C_F \ge 10 \cdot R_{iso} C_L$, sehingga perpotongan loop didominasi jalur langsung op-amp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Buffer beban $C_L=100\text{ nF}$ memakai $R_{iso}=10\ \Omega$, $R_x=1\text{ k}\Omega$, dan $C_F=10\text{ nF}$. Di DC, seluruh jatuh tegangan pada $R_{iso}$ dikoreksi penuh oleh op-amp, sementara di atas $f_x = 1/(2\pi R_x C_F) \approx 15{,}9\text{ kHz}$ umpan balik kembali melalui $C_F$. Latihan: Tentukan nilai $C_F$ minimum jika $C_L$ diperbesar ke $470\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati pada beban sangat reaktif yang memiliki *inrush current* melebihi batas arus *short-circuit* op-amp.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke desain *reference buffer* ADC pada Bab 16. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih $R_x$ terlalu kecil sehingga $R_{iso} + R_x$ membebani output op-amp pada frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Mengemudikan Kabel Koaksial Panjang dan Terminasi $50\ \Omega$</h3></summary>
  <p><strong>Catatan:</strong> Kabel panjang di bawah frekuensi resonansinya berperilaku kapasitif, dan di atasnya seperti saluran transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kapasitansi kabel ($\approx 100\text{ pF/m}$ untuk RG-58) dan menghindari pantulan gelombang pada pulsa cepat.</p>
  <h4>Poin bahasan</h4><p>Model *lumped capacitance* untuk kabel pendek vs saluran transmisi untuk $t_r < 2 t_{pd}$; teknik *back-termination* $50\ \Omega$ di sisi pengirim; pengaruh terhadap *gain* tegangan (-6 dB saat diterminasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Back-termination: pemasangan resistor seri $R_s$ bernilai sama dengan impedansi karakteristik kabel $Z_0$ tepat di keluaran penguat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas panjang elektrik: kabel dianggap saluran transmisi jika panjang fisik $l > \frac{t_r \cdot v_p}{6}$, dengan kapasitansi *lumped* $C_{\text{kabel}} = C'/\text{m} \cdot l$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kabel koaksial RG-58 sepanjang $3\text{ m}$ ($\approx 100\text{ pF/m}$) tampak sebagai beban $300\text{ pF}$ pada frekuensi rendah. Dengan memasang *series termination* $R_s=50\ \Omega$ dan *gain* penguat $2\times$, tegangan di ujung beban $50\ \Omega$ tepat bernilai $1\times$ tanpa pantulan maupun osilasi. Latihan: Hitung kapasitansi kabel sepanjang $10\text{ m}$ dan tentukan risiko kutub beban terhadap $Z_o=75\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dispersi rugi dielektrik kabel pada frekuensi di atas $1\text{ GHz}$.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan prosedur *probe compensation* laboratorium pada Bab 17. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran op-amp *rail-to-rail* langsung ke kabel BNC $5\text{ m}$ tanpa resistor isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi Resonansi Beban Kapasitif dengan Jaringan Snubber RC</h3></summary>
  <p><strong>Catatan:</strong> Solusi ketika $R_{iso}$ tidak dapat diletakkan seri di jalur arus beban utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang peredam resonansi RC paralel beban untuk meningkatkan damping factor pada keluaran penguat.</p>
  <h4>Poin bahasan</h4><p>Pemilihan $R_{\text{snub}}$ mendekati impedansi resonansi $Z_o$; penentuan $C_{\text{snub}}$ agar impedansi *snubber* dominan di sekitar $f_{gc}$; verifikasi daya disipasi puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan snubber keluaran: rangkaian seri resistor dan kapasitor yang dihubungkan dari node beban ke ground untuk membuang energi osilasi AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal praktis: $R_{\text{snub}} \approx Z_o(f_{gc})$ dan $C_{\text{snub}} \approx 3\text{--}10 \times C_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Node referensi berbeban $C_L=10\text{ nF}$ memiliki puncak resonansi di $400\text{ kHz}$. Penambahan *snubber* $R_{\text{snub}}=39\ \Omega$ dan $C_{\text{snub}}=47\text{ nF}$ meredam puncak resonansi sekitar $8\text{ dB}$ dan menaikkan PM di atas $45^\circ$. Latihan: Hitung impedansi total cabang *snubber* pada frekuensi $1\text{ kHz}$ dan $400\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Menambah arus dinamis yang harus disediakan op-amp saat terjadi perubahan tegangan cepat.</p>
  <h4>Keterkaitan</h4><p>Pelengkap dari Subbab D Bab 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor *snubber* tanpa resistor seri sehingga justru menurunkan $f_{pL}$ lebih parah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Stabilitas Komparator, Penguat Multitahap, dan Loop Komposit</h2></summary>
<p><strong>Catatan:</strong> Menganalisis interaksi banyak tahap penguat dalam satu lintasan umpan balik global.</p>
  <details>
  <summary><h3>A. Mengapa Op-Amp di Dalam Loop Global Memperburuk Pergeseran Fasa</h3></summary>
  <p><strong>Catatan:</strong> Setiap tahap penguat aktif dalam satu loop menambahkan setidaknya satu kutub dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan akumulasi kemiringan $-40\text{ dB/dec}$ hingga $-60\text{ dB/dec}$ pada kaskade dua atau tiga tahap.</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa $-180^\circ$ sebelum *crossover* pada dua op-amp identik; perbedaan antara kaskade *open-loop* (stabil bila masing-masing stabil) vs umpan balik global menyeluruh (rawan osilasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Composite amplifier: gabungan dua atau lebih op-amp dalam satu jalur umpan balik global untuk menggabungkan keunggulan presisi DC dan kecepatan AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fasa total loop komposit: $\angle T(j\omega) = \angle A_{1}(j\omega) + \angle A_{2}(j\omega) + \angle \beta(j\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua op-amp presisi identik ber-GBW $1\text{ MHz}$ dipasang dalam satu loop global tanpa kompensasi internal lokal. Pada $100\text{ kHz}$, masing-masing menyumbang sekitar $-90^\circ$ sehingga total fasa mencapai $-180^\circ$ saat loop gain masih $>100$, memicu osilasi spontan. Latihan: Tentukan rasio GBW minimum antara tahap kedua (cepat) dan tahap pertama (lambat) agar PM terjaga.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada loop komposit linier dua tahap.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria Nyquist Bab 6. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan dua op-amp identik ke dalam satu loop umpan balik tanpa menurunkan penguatan lokal tahap kedua.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Emas Rasio Bandwidth pada Penguat Komposit</h3></summary>
  <p><strong>Catatan:</strong> Tahap kedua harus bertindak hampir ideal (tanpa lag fasa berarti) di frekuensi potong tahap pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi bandwidth *closed-loop* tahap output agar loop global memiliki PM $>45^\circ$.</p>
  <h4>Poin bahasan</h4><p>Menutup loop lokal pada op-amp kedua dengan gain tetap $G_2$; pemisahan kutub minimal 1 dekade antara $f_{p,\text{lokal}}$ tahap kedua dan $f_{gc}$ global.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan kutub dekade: kondisi di mana kutub non-dominan berada minimal $3\text{--}10\times$ di atas frekuensi potong loop gain $f_{gc}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar fasa tambahan tahap kedua $<20^\circ$, dibutuhkan $f_{-3\text{dB},2} \ge 2{,}75 \cdot f_{gc,\text{global}}$ (ideal $\ge 5\text{--}10\times$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Loop global memiliki $f_{gc}=200\text{ kHz}$. Tahap kedua (driver arus cepat) diberi gain lokal $G_2=2$ dan harus memiliki $f_{-3\text{dB},2} \ge 1\text{ MHz}$ hingga $2\text{ MHz}$. Pada $200\text{ kHz}$, pergeseran fasa tahap kedua hanya $\arctan(0{,}2) \approx -11{,}3^\circ$. Latihan: Hitung penurunan PM bila tahap kedua hanya ber-*bandwidth* $400\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama tahap kedua tidak masuk ke daerah saturasi arus atau tegangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik *dominant-pole compensation* pada Bab 9. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan *power buffer* berkecepatan rendah langsung di dalam loop op-amp ber-*bandwidth* lebar.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas Penguat dengan Umpan Balik Positif (Histeresis Komparator)</h3></summary>
  <p><strong>Catatan:</strong> Sebaliknya dari penguat linier, komparator sengaja memakai umpan balik positif untuk mempercepat transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme ketidakstabilan merugikan pada op-amp linier vs histeresis disengaja pada *Schmitt trigger*.</p>
  <h4>Poin bahasan</h4><p>Penyebab *chattering* di sekitar titik ambang akibat derau; perhitungan lebar pita histeresis $V_H$; bahaya memakai op-amp terkompensasi sebagai komparator cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis: celah tegangan antara ambang naik $V_{TH+}$ dan ambang turun $V_{TH-}$ yang mencegah osilasi ganda saat sinyal melewati titik potong.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_H = (V_{OH} - V_{OL}) \cdot \frac{R_1}{R_1 + R_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Komparator berayun $0\text{ V}$ hingga $5\text{ V}$ menggunakan $R_1=1\text{ k}\Omega$ dan $R_2=100\text{ k}\Omega$. Lebar histeresis yang terbentuk adalah $V_H = 5 \cdot (1/101) \approx 49{,}5\text{ mV}$, cukup untuk meredam derau ambang $10\text{ mV}_{pp}$. Latihan: Hitung $R_2$ untuk mendapatkan histeresis $100\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk deteksi logika biner, bukan penguatan sinyal analog proporsional.</p>
  <h4>Keterkaitan</h4><p>Kontras dengan teori umpan balik negatif di Bab 1. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan histeresis pada sinyal sensor lambat yang menyebabkan keluaran berosilasi liar.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas Loop Kontrol Arus dan Penguat Pengendali MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Kapasitansi gerbang MOSFET ($C_{iss}$) sangat besar dan berubah tajam terhadap tegangan drain-source.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah osilasi MHz pada rangkaian *current sink* dan *programmable load* berbasis op-amp dan MOSFET.</p>
  <h4>Poin bahasan</h4><p>Peran resistor gerbang $R_g$ sebagai isolasi beban kapasitif; penambahan jaringan $R_f$ dan $C_f$ untuk membentuk *local integrator bypass* di frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi input MOSFET $C_{iss}$: penjumlahan kapasitansi *gate-source* ($C_{gs}$) dan *gate-drain* ($C_{gd}$) yang tampak sebagai beban kapasitif di keluaran op-amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi kutub gerbang: $f_{pg} = \frac{1}{2\pi (Z_o + R_g) C_{iss}}$, dengan kompensasi lokal $C_f$ menggeser umpan balik menjauh dari keterlambatan tahap MOSFET.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: *Current sink* memakai MOSFET ber-$C_{iss}=2{,}2\text{ nF}$ yang digerakkan op-amp ($Z_o=50\ \Omega$). Pemasangan $R_g=100\ \Omega$, $R_s=1\text{ k}\Omega$ ke *shunt*, dan $C_f=100\text{ pF}$ langsung dari pin output op-amp ke input inversi menghilangkan osilasi resonansi $1{,}2\text{ MHz}$. Latihan: Hitung pergeseran $f_{pg}$ jika $C_{iss}$ bertambah akibat efek Miller saat $V_{DS}$ berubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen termal disipasi daya linear pada daerah *safe operating area* (SOA).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke studi kasus perbaikan osilasi pada Bab 19. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin output op-amp langsung ke *gate* MOSFET daya tanpa $R_g$ dan *local bypass* $C_f$.</p>
  </details>
  <details>
  <summary><h3>E. Isolasi Simulasi Loop Gain pada Penguat Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik pemutusan loop yang sahih agar pengukuran Middlebrook/Tian akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih node dengan impedansi tidak seimbang ($Z_{\text{out}} \ll Z_{\text{in}}$) pada rangkaian multitahap.</p>
  <h4>Poin bahasan</h4><p>Titik injeksi tepat di keluaran tahap terakhir sebelum pembagi umpan balik global; peringatan terhadap loop dalam yang tetap tertutup; verifikasi *closed-loop peaking*.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop global tunggal: lintasan umpan balik terluar yang dievaluasi kestabilannya sementara seluruh loop lokal internal tetap utuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio loop gain total dihitung menggunakan formulasi Tian di titik injeksi global $T = \frac{v_{ret}}{v_{inj}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada penguat komposit dua tahap dengan loop lokal $G_2=5$, probe AC diletakkan di antara output tahap kedua dan resistor umpan balik global $R_F$, bukan di antara tahap 1 dan tahap 2. Latihan: Jelaskan perbedaan hasil plot Bode bila probe diletakkan di node dalam loop lokal.</p>
  <h4>Batas Cakupan</h4><p>Apabila terdapat dua jalur paralel kuat (seperti *dual-feedback*), gunakan formulasi injeksi tegangan dan arus simultan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prosedur SPICE dari Bab 7. Sumber: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">TI Precision Labs Stability</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memutus jalur umpan balik lokal tahap kedua saat mengukur kestabilan loop global.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Stabilitas Umpan Balik pada Regulator Linier (LDO) dan Catudaya</h2></summary>
<p><strong>Catatan:</strong> Memahami peran ESR kapasitor keluaran dan kutub ganda dalam stabilitas regulator tegangan.</p>
  <details>
  <summary><h3>A. Perbedaan Arsitektur LDO Klasik (PNP/PMOS) dan Kompensasi Internal</h3></summary>
  <p><strong>Catatan:</strong> Tahap *common-emitter* / *common-source* menambah kutub impedansi tinggi di node keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kebutuhan kapasitor keluaran antara LDO lawas (butuh ESR) dan LDO modern (*ceramic-cap stable*).</p>
  <h4>Poin bahasan</h4><p>Kutub dominan internal vs kutub keluaran $f_{pL} = 1/(2\pi R_L C_{out})$; peran *Effective Series Resistance* (ESR) membentuk nol kompensasi $f_z = 1/(2\pi \text{ESR} \cdot C_{out})$.</p>
  <h4>Definisi &amp; notasi</h4><p>ESR zero: frekuensi nol yang dihasilkan oleh resistansi seri internal kapasitor keluaran sehingga menahan kemiringan fasa di bawah $-180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{z,\text{ESR}} = \frac{1}{2\pi \cdot R_{\text{ESR}} \cdot C_{\text{out}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: LDO klasik menuntut kapasitor $10\ \mu\text{F}$ dengan rentang ESR $0{,}2\ \Omega\text{--}2\ \Omega$. Bila digunakan ESR $0{,}5\ \Omega$, nol jatuh di $f_z \approx 31{,}8\text{ kHz}$ yang cukup untuk menyelamatkan PM. Bila diganti MLCC ber-ESR $5\text{ m}\Omega$, nol melompat ke $3{,}18\text{ MHz}$ dan LDO berosilasi. Latihan: Hitung rentang $f_{z,\text{ESR}}$ pada batas bawah dan atas ESR tersebut.</p>
  <h4>Batas Cakupan</h4><p>LDO arsitektur modern dengan *miller compensation* internal sudah didesain stabil dengan MLCC.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung prinsip nol *lead* dari Bab 9. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kapasitor tantalum lawas dengan kapasitor keramik MLCC super rendah ESR pada LDO klasik tanpa memeriksa datasheet.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Tunnel of Death (Kurva Batas Stabilitas ESR vs Arus Beban)</h3></summary>
  <p><strong>Catatan:</strong> Batas aman ESR bergantung pada arus beban karena impedansi keluaran berubah bersama $I_{load}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca grafik batas ESR di datasheet LDO pada seluruh rentang arus beban dan suhu kerja.</p>
  <h4>Poin bahasan</h4><p>Pergeseran kutub beban seiring kenaikan arus beban; risiko ESR terlalu kecil (osilasi frekuensi tinggi) maupun ESR terlalu besar (margin penguatan turun / *overshoot*); efek penuaan suhu kapasitor elektrolitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah stabil ESR: pita nilai resistansi seri yang diizinkan di mana PM tetap $>45^\circ$ dari arus beban minimum hingga maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu rendah $-40^\circ\text{C}$ dapat meningkatkan ESR elektrolitik $3\text{--}10\times$ dari nilai ruang $+25^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah kapasitor aluminium elektrolitik memiliki ESR $0{,}8\ \Omega$ di $+25^\circ\text{C}$ (aman di pita $0{,}2\text{--}2\ \Omega$), namun pada $-20^\circ\text{C}$ meningkat menjadi $4\ \Omega$ sehingga melampaui batas atas *tunnel of death* dan memicu *ringing*. Latihan: Pilih opsi kombinasi kapasitor MLCC ditambah resistor seri eksternal agar ESR stabil terhadap suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup evaluasi stabilitas konverter *switching* mode arus/tegangan.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada pemilihan komponen pasif stabil suhu di Bab 10. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji kestabilan LDO di suhu ruang tanpa memperhitungkan lonjakan ESR di suhu dingin.</p>
  </details>
  <details>
  <summary><h3>C. Uji Stabilitas Transient Beban (Load Step) pada LDO</h3></summary>
  <p><strong>Catatan:</strong> Perubahan arus beban cepat menampilkan respons langkah tegangan keluaran secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan bentuk gelombang *undershoot*/*overshoot* beban ke kecukupan phase margin regulator.</p>
  <h4>Poin bahasan</h4><p>Rasio jumlah puncak *ringing* ke PM menurut <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>; pengaruh kapasitor *feedforward* $C_{ff}$ pada pembagi umpan balik LDO yang dapat diatur.</p>
  <h4>Definisi &amp; notasi</h4><p>Load transient response: penyimpangan tegangan keluaran sementara ketika arus beban melompat cepat (mis. $10\text{ mA} \to 500\text{ mA}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitor *feedforward* membentuk nol di $f_{z,ff} = \frac{1}{2\pi R_1 C_{ff}}$ dan kutub di $f_{p,ff} = \frac{1}{2\pi (R_1 \parallel R_2) C_{ff}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji *load step* menampilkan 2 puncak osilasi teredam sebelum tenang; sesuai tabel TI SLVA381B, kondisi ini menandakan PM hanya sekitar $40{,}6^\circ$ (di bawah rekomendasi $>45^\circ$). Penambahan $C_{ff}=10\text{ nF}$ paralel resistor atas $R_1$ menekan *ringing* menjadi $<1$ puncak. Latihan: Tentukan lokasi $f_{z,ff}$ dan $f_{p,ff}$ jika $R_1=100\text{ k}\Omega$, $R_2=50\text{ k}\Omega$, dan $C_{ff}=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi oleh *slew rate* beban elektronik saat pengujian.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 3 dan Bab 17 tentang interpretasi *ringing*. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang *load step* terlalu lambat sehingga gagal mengeksitasi kutub resonansi frekuensi tinggi LDO.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Kapasitor Decoupling Dekat Beban yang Terhubung Induktansi Jalur</h3></summary>
  <p><strong>Catatan:</strong> Jejak PCB tipis di antara LDO dan kapasitor beban menciptakan jaringan L-C resonan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari puncak impedansi (*anti-resonance*) akibat kombinasi beberapa ukuran kapasitor MLCC paralel.</p>
  <h4>Poin bahasan</h4><p>Impedansi gabungan kapasitor $10\ \mu\text{F}$ + $100\text{ nF}$; frekuensi anti-resonansi; tata letak *loop* arus balik pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-resonansi paralel: lonjakan impedansi tinggi yang muncul pada frekuensi di antara resonansi diri dua kapasitor berbeda nilai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi resonansi parasitik jalur: $f_r = \frac{1}{2\pi\sqrt{L_{\text{trace}} C}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jalur daya sepanjang $2\text{ cm}$ ($L \approx 20\text{ nH}$) menghubungkan LDO ke kapasitor MLCC $1\ \mu\text{F}$ ($R_{\text{ESR}} \approx 10\text{ m}\Omega$). Frekuensi resonansi $1{,}12\text{ MHz}$ memiliki faktor kualitas $Q$ tinggi yang memicu *ringing* saat terjadi lonjakan arus switching digital. Latihan: Hitung pengaruh memperpendek jalur hingga $L=3\text{ nH}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis *Power Distribution Network* (PDN) 3D untuk FPGA berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aturan layout PCB pada Bab 18. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kapasitor keluaran LDO terlalu jauh dari pin output sehingga induktansi jalur memotong kompensasi.</p>
  </details>
  <details>
  <summary><h3>E. Interaksi Input Filter LC dengan Stabilitas Regulator</h3></summary>
  <p><strong>Catatan:</strong> Filter EMI di sisi input bisa berosilasi dengan resistansi input negatif regulator *switching* maupun lonjakan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memenuhi kriteria rasio impedansi Middlebrook agar filter input tidak mengguncang regulasi.</p>
  <h4>Poin bahasan</h4><p>Kriteria $Z_{\text{out,filter}} \ll Z_{\text{in,reg}}$; pemasangan *RC damping* paralel filter input untuk membatasi $Q$ induktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria Middlebrook: syarat pemisahan impedansi di mana impedansi keluaran filter input jauh lebih kecil dari impedansi input dinamis regulator di seluruh pita frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistor peredam paralel optimal: $R_d \approx \sqrt{L_f / C_f}$, seri kapasitor pemblokir $C_d \ge 4 C_f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Filter input $L_f=10\ \mu\text{H}$ dan $C_f=10\ \mu\text{F}$ memiliki impedansi karakteristik $Z_0 = \sqrt{10^{-5}/10^{-5}} = 1\ \Omega$. Memasang *RC damping* $R_d=1\ \Omega$ seri $C_d=47\ \mu\text{F}$ secara paralel menurunkan puncak impedansi dan menjaga stabilitas catu. Latihan: Hitung frekuensi resonansi $f_0$ filter tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk regulator linier LDO, kriteria impedansi lebih longgar daripada konverter *switching*, tetapi tetap kritis pada jalur panjang.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan teori injeksi loop Middlebrook pada Bab 7. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan induktor Q tinggi dengan kapasitor MLCC di input regulator tanpa redaman apa pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kompensasi Penguat Current-Feedback (CFB) dan Batasan $R_F$</h2></summary>
<p><strong>Catatan:</strong> Mengurai perbedaan mendasar stabilitas op-amp *current-feedback* dibanding *voltage-feedback*.</p>
  <details>
  <summary><h3>A. Fungsi Alih Transimpedansi $Z(s)$ pada Penguat CFB</h3></summary>
  <p><strong>Catatan:</strong> Pada CFB, kestabilan loop ditentukan oleh nilai resistor umpan balik $R_F$, bukan *noise gain*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan independensi bandwidth terhadap gain pada op-amp CFB dan ketergantungan mutlaknya pada $R_F$.</p>
  <h4>Poin bahasan</h4><p>Impedansi input inversi sangat rendah; penguatan loop $T(s) = Z(s) / (R_F + Z_{in}(1+R_F/R_G))$; mengapa $R_F$ bertindak sebagai parameter kompensasi internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Current-feedback op-amp (CFB): penguat di mana sinyal umpan balik adalah arus ke input inversi berimpedansi rendah, dan gain terbuka dinyatakan dalam ohm ($Z(s)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi loop gain: $T(s) \approx \frac{Z(s)}{R_F}$, sehingga frekuensi silang hampir tetap saat $R_G$ diubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah op-amp CFB merekomendasikan $R_F=680\ \Omega$ untuk gain $+2$ maupun $+10$. Mengubah $R_G$ dari $680\ \Omega$ menjadi $75\ \Omega$ menaikkan *gain* 5 kali lipat dengan penurunan *bandwidth* yang jauh lebih kecil dibanding VFB. Latihan: Jelaskan mengapa rumus $GBW = G \cdot BW$ tidak berlaku pada penguat CFB.</p>
  <h4>Batas Cakupan</h4><p>Pada gain sangat tinggi, resistansi internal input inversi $R_{in}$ ikut membatasi *bandwidth*.</p>
  <h4>Keterkaitan</h4><p>Kontras dengan pembahasan VFB di Bab 5. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $R_F$ dengan nilai besar ($10\text{ k}\Omega$) atau sangat kecil ($100\ \Omega$) seperti kebiasaan pada op-amp VFB.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Kapasitor Umpan Balik $C_F$ Terlarang pada Penguat CFB</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan $C_F$ langsung paralel dengan $R_F$ menurunkan impedansi umpan balik di frekuensi tinggi dan memicu osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis mengapa kompensasi *lead* VFB klasik justru merusak stabilitas CFB.</p>
  <h4>Poin bahasan</h4><p>Penurunan $|R_F \parallel C_F|$ pada frekuensi tinggi menaikkan $T(s)$; mendorong *crossover* melewati kutub sekunder internal CFB; osilasi ratusan MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan impedansi umpan balik: efek kapasitor paralel $R_F$ yang memperbesar arus umpan balik frekuensi tinggi dan meruntuhkan phase margin CFB.</p>
  <h4>Rumus &amp; prosedur</h4><p>$|Z_F(j\omega)| = \frac{R_F}{\sqrt{1 + (\omega R_F C_F)^2}} \to 0$ saat $\omega \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $R_F=750\ \Omega$ dan frekuensi $100\text{ MHz}$, pemasangan kapasitor $C_F=10\text{ pF}$ memangkas $|Z_F|$ menjadi sekitar $157\ \Omega$ — setara dengan memperkecil $R_F$ hampir 5 kali lipat dan memicu osilasi langsung. Latihan: Hitung reaktansi $C_F=2{,}2\text{ pF}$ di $100\text{ MHz}$ terhadap $R_F=500\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh topologi CFB standar tanpa jaringan kompensasi khusus pabrikan.</p>
  <h4>Keterkaitan</h4><p>Berlawanan dengan aturan kompensasi TIA VFB di Bab 11. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menstabilkan CFB dengan menambahkan kapasitor kecil paralel resistor umpan balik.</p>
  </details>
  <details>
  <summary><h3>C. Efek Kapasitansi Input Inversi dan Parasitik Pad pada CFB</h3></summary>
  <p><strong>Catatan:</strong> Hanya sedikit kapasitansi di pin <code>-IN</code> CFB sudah cukup memicu peaking tajam di puluhan MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sensitivitas node input inversi CFB dan cara melindunginya secara fisik.</p>
  <h4>Poin bahasan</h4><p>Pembentukan kutub/nol parasitik oleh $C_{inv}$ bersama $R_F$; rekomendasi pembuangan *ground/power plane* di bawah pad <code>-IN</code> dan $R_F$.</p>
  <h4>Definisi &amp; notasi</h4><p>Cutout ground plane: pengosongan lapisan tembaga referensi tepat di bawah bantalan input kecepatan tinggi untuk menekan kapasitansi parasitik ke ground.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi kutub akibat kapasitansi input inversi kira-kira berbanding terbalik dengan $R_F C_{inv}$ (dan diperparah pada *gain* rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kapasitansi parasitik pad sebesar $2\text{ pF}$ di bawah pin <code>-IN</code> dapat menambah peaking $3\text{--}6\text{ dB}$ pada CFB ber-*bandwidth* $400\text{ MHz}$. Memotong *plane* tembaga di area $2\text{ mm} \times 2\text{ mm}$ menurunkannya di bawah $0{,}3\text{ pF}$. Latihan: Identifikasi komponen CFB lain yang perlu mendapat *keep-out plane*.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan pengecekan aturan EMI/ESD bila membuang *plane* di area luas.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 18 tentang teknik layout PCB frekuensi tinggi. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk *via* dan jalur *test point* panjang di pin inversi penguat CFB.</p>
  </details>
  <details>
  <summary><h3>D. Menstabilkan CFB sebagai Buffer Gain +1 dan Beban Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Pada *voltage follower*, CFB tidak boleh dihubungkan kawat langsung dari output ke <code>-IN</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai $R_F$ optimal saat CFB digunakan sebagai penyangga penguatan satuan atau penggerak kabel.</p>
  <h4>Poin bahasan</h4><p>Wajib memasang $R_F$ rekomendasi datasheet di jalur *follower* ($R_G = \infty$); nilai $R_F$ sedikit diperbesar untuk meredam peaking saat menggerakkan beban kapasitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Follower resistor $R_F$: resistor wajib yang menggantikan hubungan pendek langsung antara output dan input inversi pada CFB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk CFB dengan spesifikasi *optimal $R_F$* tertentu, menaikkan $R_F$ sebesar $20\text{--}50\%$ menurunkan frekuensi silang loop dan menambah PM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika CFB memiliki $R_F$ rekomendasi $499\ \Omega$ pada *gain* $+1$, menghubungkan output langsung ke <code>-IN</code> ($R_F = 0\ \Omega$) membuat loop gain tak terkendali dan memicu osilasi seketika. Menaikkan ke $680\ \Omega$ menambah redaman beban kapasitif ringan. Latihan: Periksa nilai $R_F$ untuk skema *gain* $+1$, $+2$, dan $+10$ pada datasheet CFB.</p>
  <h4>Batas Cakupan</h4><p>Menaikkan $R_F$ terlalu tinggi mengorbankan *bandwidth* secara bertahap.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung pada driver video dan kabel koaksial (Bab 12). Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kawat *short* dari pin OUT ke pin <code>-IN</code> saat merangkai buffer CFB.</p>
  </details>
  <details>
  <summary><h3>E. Menangani TIA dengan Penguat CFB (Batas dan Alternatif)</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>, CFB dapat dipakai pada TIA jika impedansi input diisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kesesuaian VFB vs CFB untuk aplikasi transimpedansi berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan resistor kecil seri di input atau ketidaksesuaian derau arus input CFB ($i_n$ besar); batasan penggunaan $C_F$ pada CFB.</p>
  <h4>Definisi &amp; notasi</h4><p>Input current noise penalty: keterbatasan CFB pada TIA bernilai $R_2$ tinggi akibat arus derau input inversi yang besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontribusi tegangan derau arus output CFB adalah $i_{n-} \cdot R_2$, jauh lebih dominan daripada VFB berinput FET.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penguat CFB dengan $i_{n-}=15\text{ pA}/\sqrt{\text{Hz}}$ pada $R_2=10\text{ k}\Omega$ menyumbang derau $150\text{ nV}/\sqrt{\text{Hz}}$, sedangkan VFB CMOS ber-$i_n=10\text{ fA}/\sqrt{\text{Hz}}$ hampir nol. Oleh karena itu CFB hanya unggul di $R_2$ rendah dan pita puluhan hingga ratusan MHz. Latihan: Tentukan nilai $R_2$ titik impas di mana derau $i_n R_2$ sama dengan derau termal resistor $\sqrt{4kTR_2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk sensor arus picoampere atau fotodioda presisi DC rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis VFB TIA pada Bab 11. Sumber: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih CFB untuk TIA berimpedansi tinggi tanpa membandingkan derau arus inversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Stabilitas Reference Buffer ADC dan Penguat Driver Sample-and-Hold</h2></summary>
<p><strong>Catatan:</strong> Menangani beban pulsa kapasitif ter-switching dari ADC SAR dan referensi tegangan berkapasitor besar.</p>
  <details>
  <summary><h3>A. Model Beban Switched-Capacitor pada Input ADC SAR</h3></summary>
  <p><strong>Catatan:</strong> Saat saklar *sampling* menutup, kapasitor *sample-and-hold* ($C_{SH}$) menyedot pulsa arus tajam dari op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan transien *kickback* input ADC dan menentukan syarat waktu *settling* untuk akurasi $N$-bit.</p>
  <h4>Poin bahasan</h4><p>Lonjakan tegangan awal saat *charge sharing*; syarat $t_{\text{settle}}$ dalam jendela *acquisition time* $t_{acq}$; toleransi galat $<0{,}5\text{ LSB}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Acquisition time $t_{acq}$: durasi saat saklar *sampling* tertutup dan penguat driver wajib mengisi ulang $C_{SH}$ hingga stabil ke akurasi target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk galat $<0{,}5\text{ LSB}$ pada ADC $N$-bit: jumlah konstanta waktu $\tau$ yang dibutuhkan adalah $k = \ln(2^{N+1})$ (mis. $11{,}8\tau$ untuk 16-bit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC 16-bit memiliki waktu akuisisi $t_{acq}=500\text{ ns}$. Untuk galat $<0{,}5\text{ LSB}$ (11,8 konstanta waktu), dibutuhkan $\tau \le 500/11{,}8 \approx 42{,}4\text{ ns}$, atau *cutoff* filter RC *charge bucket* minimal di atas $f_c = 1/(2\pi \tau) \approx 3{,}75\text{ MHz}$. Latihan: Hitung kebutuhan $k$ untuk ADC 12-bit dan 18-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan non-linearitas kapasitansi dioda proteksi ESD internal ADC.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teknik $R_{iso}$ dari Bab 12. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter RC terlalu lambat sehingga tegangan di $C_{SH}$ belum selesai *settle* saat konversi dimulai.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Filter Charge-Bucket ($R_{filt} + C_{filt}$) yang Stabil</h3></summary>
  <p><strong>Catatan:</strong> Kapasitor *charge bucket* ($C_{filt} \ge 20\,C_{SH}$) menyerap lonjakan arus *kickback*, sementara $R_{filt}$ mengisolasi op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio $C_{filt}/C_{SH}$ dan $R_{filt}$ agar op-amp stabil sekaligus menjaga distorsi tetap rendah.</p>
  <h4>Poin bahasan</h4><p>Fungsi ganda $R_{filt}$ (pembatas *aliasing*, isolasi beban kapasitif, peredam *ringing*); jenis kapasitor C0G/NP0 untuk menghindari distorsi THD.</p>
  <h4>Definisi &amp; notasi</h4><p>Charge bucket capacitor: kapasitor reservoir lokal tepat di pin input ADC yang memasok sebagian besar muatan pulsa *sampling* secara instan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lonjakan tegangan sesaat saat saklar menutup: $\Delta V \approx V_{\text{step}} \cdot \frac{C_{SH}}{C_{filt} + C_{SH}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $C_{SH}=40\text{ pF}$ dan $C_{filt}=1\text{ nF}$ (rasio $25\times$), lonjakan tegangan awal akibat *charge sharing* hanya $\sim 3{,}8\%$ dari selisih tegangan input. Dipadukan dengan $R_{filt}=20\ \Omega$, konstanta waktu $\tau = 20\text{ ns}$ yang cepat stabil dan tetap melindungi op-amp. Latihan: Evaluasi pengaruh menaikkan $R_{filt}$ ke $100\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk input ADC *single-ended*; input diferensial memakai pembagian simetris.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan aturan dielektrik kapasitor Bab 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor keramik X7R untuk $C_{filt}$ yang menyebabkan distorsi harmonik akibat perubahan kapasitansi terhadap tegangan.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas Reference Buffer dengan Kapasitor Reservoir Besar</h3></summary>
  <p><strong>Catatan:</strong> Pin <code>VREF</code> ADC sering membutuhkan kapasitor <code>10 uF</code> hingga <code>47 uF</code> untuk menjaga tegangan stabil antar *bit trial*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penyangga referensi menggunakan *dual-feedback* atau op-amp khusus *cap-load stable*.</p>
  <h4>Poin bahasan</h4><p>Bahaya menghubungkan op-amp biasa langsung ke $10\ \mu\text{F}$; penerapan *dual-feedback* (Bab 12) atau resistor seri kecil ($0{,}2\text{--}1\ \Omega$) ditambah *snubber*.</p>
  <h4>Definisi &amp; notasi</h4><p>Reference droop: penurunan tegangan sementara pada pin <code>VREF</code> akibat akumulasi tarikan arus muatan bit ADC selama fase konversi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas ESR efektif untuk *reference buffer* harus menjaga *droop* $\Delta V_{ref} = \Delta Q / C_{ref}$ tetap di bawah $0{,}5\text{ LSB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Referensi $4{,}096\text{ V}$ dengan kapasitor $10\ \mu\text{F}$ ber-ESR $20\text{ m}\Omega$ diberi *buffer* melalui konfigurasi *dual-feedback* ($R_{iso}=1\ \Omega$, $R_x=1\text{ k}\Omega$, $C_F=10\text{ nF}$). Konfigurasi ini menghilangkan osilasi sekaligus menjaga akurasi DC di pin <code>VREF</code>. Latihan: Hitung jumlah perubahan tegangan maksimum pada $10\ \mu\text{F}$ saat lonjakan muatan $50\text{ pC}$.</p>
  <h4>Batas Cakupan</h4><p>Waspadai *inrush current* pengisian kapasitor besar saat catudaya pertama kali menyala.</p>
  <h4>Keterkaitan</h4><p>Langsung menerapkan konfigurasi *dual-feedback* Subbab C Bab 12. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor isolasi besar ($100\ \Omega$) tanpa *dual-feedback* yang merusak akurasi penguatan referensi ADC.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Settling Time vs Phase Margin pada Penguat Driver</h3></summary>
  <p><strong>Catatan:</strong> Margin fasa terlalu rendah menyebabkan osilasi *ringing*, sedangkan terlalu tinggi membuat tanggapan terlalu lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang PM optimal ($55^\circ\text{--}65^\circ$) untuk mendapatkan *settling time* tercepat pada pulsa input ADC.</p>
  <h4>Poin bahasan</h4><p>Temuan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> bahwa PM $54{,}08^\circ$ menghasilkan *fastest damping* dengan tepat sedikit *overshoot* ($\approx 11{,}8\%$); perbandingan PM $45^\circ$ vs $65^\circ$ pada pita toleransi $0{,}01\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Settling time (to 0.01%): waktu total sejak input melangkah hingga keluaran tetap berada dalam pita $\pm 0{,}01\%$ dari nilai akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor redaman $\zeta = \frac{\text{PM}}{100}$ (aproksimasi linier di bawah $65^\circ$); untuk *critically damped* dibutuhkan $\zeta \approx 0{,}7\text{--}1{,}0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada PM $35^\circ$, sinyal menghasilkan 3 puncak *ringing* sehingga melanggar pita $\pm 0{,}01\%$ hingga $3\times$ lebih lama dibanding sistem ber-PM $55^\circ$ yang meluruh cepat. Latihan: Tentukan berapa lama waktu *settling* bertambah bila ada *ringing* sekunder beramplitudo $5\%$.</p>
  <h4>Batas Cakupan</h4><p>Pada langkah besar, keterbatasan *slew rate* mendominasi paruh pertama waktu *settling*.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kurva *overshoot* dan *ringing* Bab 3. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi *driver* ADC hanya dari nilai GBW tanpa mengecek kurva *settling time* dan PM.</p>
  </details>
  <details>
  <summary><h3>E. Simulasi Co-Design Op-Amp Driver dan Model Input ADC di SPICE</h3></summary>
  <p><strong>Catatan:</strong> Menguji dinamika saklar internal ADC secara langsung sebelum manufaktur PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat *testbench* transien SPICE untuk memvalidasi *settling* pada *kickback* terburuk.</p>
  <h4>Poin bahasan</h4><p>Pemodelan saklar berperiode $f_s$ dan $C_{SH}$ pra-muat (*worst-case* $0\text{ V}$ ke $V_{\text{FS}}$); pengukuran galat tepat $1\text{ ns}$ sebelum akhir *acquisition window*.</p>
  <h4>Definisi &amp; notasi</h4><p>Worst-case kickback: skenario perpindahan saluran multiplexer dari tegangan penuh positif ke negatif sesaat sebelum saklar sampling ADC menutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin galat simulasi: $|V_{C_{SH}}(t_{acq}) - V_{\text{target}}| < 0{,}5 \cdot \frac{V_{\text{ref}}}{2^N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC 16-bit ($V_{\text{ref}}=4{,}096\text{ V}$, $1\text{ LSB}=62{,}5\ \mu\text{V}$) disimulasikan dengan saklar <code>SW</code> dan <code>C_SH=40p</code>. Bila pada akhir jendela $t_{acq}$ selisih tegangan masih $80\ \mu\text{V}$ ($>31{,}25\ \mu\text{V}$), nilai $R_{filt}$ dan $C_{filt}$ wajib disetel ulang atau *bandwidth* op-amp dinaikkan. Latihan: Buat skrip *step* SPICE untuk menemukan nilai <code>R_filt</code> paling optimum.</p>
  <h4>Batas Cakupan</h4><p>Pastikan langkah waktu maksimum simulasi (<code>max timestep</code>) cukup kecil ($\le t_{acq}/100$) agar galat numerik tidak mengaburkan akurasi mikrovolt.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian transien Bab 11 dan Bab 17. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan opsi *timestep* otomatis SPICE terlalu lebar sehingga gelombang *ringing* tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran Stabilitas Eksperimental: Step Response, FRA, dan Uji Peaking</h2></summary>
<p><strong>Catatan:</strong> Panduan praktis verifikasi stabilitas di meja laboratorium menggunakan osiloskop dan penganalisis jaringan.</p>
  <details>
  <summary><h3>A. Uji Step Response Gelombang Kotak Sinyal Kecil (10 mVpp)</h3></summary>
  <p><strong>Catatan:</strong> Sesuai panduan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>, uji wajib menggunakan sinyal kecil agar tidak terdistorsi *slew rate*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur persentase *overshoot* dan jumlah puncak *ringing* di meja kerja untuk menaksir PM aktual.</p>
  <h4>Poin bahasan</h4><p>Pemilihan amplitudo $10\text{--}50\text{ mV}_{pp}$; waktu naik ($t_r$) generator sinyal yang jauh lebih cepat dari $f_{gc}$; konversi *overshoot* atau jumlah puncak ke estimasi PM.</p>
  <h4>Definisi &amp; notasi</h4><p>Small-signal step test: pengujian respons transien linier dengan amplitudo kecil sehingga op-amp tetap bekerja di dalam batas *slew rate* maksimumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi dari <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>: 1 puncak *ringing* $\approx 45{,}7^\circ$; 2 puncak $\approx 40{,}61^\circ$; 3 puncak $\approx 34{,}72^\circ$; *fastest damp* $\approx 54{,}08^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Gelombang kotak $10\text{ mV}_{pp}$ ($f=10\text{ kHz}$, $t_r=5\text{ ns}$) dimasukkan ke penguat non-inverting. Osiloskop memperlihatkan *overshoot* $23\%$ tanpa osilasi berkepanjangan ($\approx 1$ puncak utama), yang mengindikasikan PM sekitar $45^\circ$. Latihan: Apa yang salah jika sinyal dinaikkan ke $2\text{ V}_{pp}$ dan *overshoot* tampak menghilang?</p>
  <h4>Batas Cakupan</h4><p>Sulit membedakan *ringing* akibat probe osiloskop tidak terkompensasi dari osilasi asli rangkaian.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung tabel PM vs *overshoot* dari Bab 3. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Memakai gelombang kotak $1\text{ V}_{pp}$ yang menyamarkan ketidakstabilan karena terpotong batas *slew rate*.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Probing Osiloskop yang Benar (Spring Ground vs Klip Buaya)</h3></summary>
  <p><strong>Catatan:</strong> Kabel ground panjang ($15\text{ cm}$) membentuk induktor $\approx 150\text{ nH}$ yang beresonansi dengan kapasitansi probe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan artefak pengukuran *ringing* yang sebenarnya berasal dari alat ukur, bukan DUT.</p>
  <h4>Poin bahasan</h4><p>Penggunaan *tip-and-barrel* atau *ground spring* pendek; perbandingan probe pasif $10\times$ ($10\text{--}15\text{ pF}$) vs probe aktif ($<1\text{ pF}$); isolasi *tip* probe dengan resistor seri $50\text{--}100\ \Omega$ di node sensitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop inductance: induktansi parasitik kawat penjepit ground probe yang memicu osilasi palsu puluhan MHz pada tangkapan osiloskop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi resonansi probe: $f_{r,\text{probe}} = \frac{1}{2\pi\sqrt{L_{\text{gnd}} C_{\text{probe}}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Klip buaya standar ($L_{\text{gnd}}=150\text{ nH}$) bersama probe pasif $10\times$ ($C_{\text{probe}}=12\text{ pF}$) beresonansi di $118\text{ MHz}$. Menggantinya ke *ground spring* ($L \approx 10\text{ nH}$) menggeser resonansi ke $459\text{ MHz}$ dan menghilangkan *ringing* palsu. Latihan: Hitung pengaruh pemasangan resistor seri $47\ \Omega$ di ujung probe pada faktor redaman.</p>
  <h4>Batas Cakupan</h4><p>Probe aktif berkapasitansi rendah memiliki rentang tegangan dinamis terbatas.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke teknik layout *test point* di Bab 18. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kapasitor kompensasi pada PCB hanya karena melihat *ringing* palsu akibat klip buaya ground panjang.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Gain Peaking pada Domain Frekuensi (Closed-Loop Sweep)</h3></summary>
  <p><strong>Catatan:</strong> Alternatif non-invasif tanpa memutus jalur loop umpan balik PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir PM dari tinggi puncak resonansi ($M_p$) kurva tanggap frekuensi tertutup.</p>
  <h4>Poin bahasan</h4><p>Prosedur *sine sweep* dengan *network analyzer* atau osiloskop berfitur FRA; konversi nilai peaking dalam dB ke estimasi PM; membandingkan hasil terhadap kurva datasheet.</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-loop peaking $M_p$: kenaikan magnitudo respons frekuensi di dekat $f_{gc}$ relatif terhadap penguatan pita tengah (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi sistem orde dua: $M_{p,\text{dB}} \approx 20\log_{10}\left(\frac{1}{2\zeta\sqrt{1-\zeta^2}}\right)$ untuk $\zeta < 0{,}707$ (PM $< 65^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kurva sapuan frekuensi memperlihatkan peaking sebesar $3\text{ dB}$ di dekat $800\text{ kHz}$ sebelum jatuh. Berdasarkan hubungan orde dua, puncak $3\text{ dB}$ berkorelasi dengan PM di sekitar $38^\circ\text{--}40^\circ$ (wajib diberi margin kompensasi tambahan). Latihan: Tentukan berapa dB *peaking* yang masih dapat diterima pada PM $60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Akurat bila loop didominasi satu pasang kutub kompleks konjugat.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke grafik peaking dan faktor redaman Bab 3. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan level sinyal *sweep* terlalu besar sehingga distorsi *full-power bandwidth* mengaburkan puncak.</p>
  </details>
  <details>
  <summary><h3>D. Injeksi Loop Gain Menggunakan Frequency Response Analyzer (FRA)</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran langsung kurva Bode $T(j\omega)$, PM, dan GM pada prototipe fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang resistor injeksi kecil dan transformator isolasi untuk mengukur *loop gain* fisik secara akurat.</p>
  <h4>Poin bahasan</h4><p>Pemilihan nilai $R_{inj}$ ($10\text{--}49{,}9\ \Omega$); penempatan probe Kanal A dan Kanal B di kedua sisi $R_{inj}$; penyetelan bandwidth filter IF dan amplitudo injeksi agar tetap linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Injection transformer: transformator isolasi pita lebar yang menyuntikkan sinyal AC apung ke dalam titik pemutusan loop tanpa mengganggu bias DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio loop gain terukur: $T_{\text{ukur}}(j\omega) = \frac{V_B(j\omega)}{V_A(j\omega)}$, dengan $V_B$ di sisi keluaran penguat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada regulator LDO atau penguat ber-*gain* rendah, resistor $20\ \Omega$ diletakkan tepat di antara keluaran dan ujung atas pembagi tegangan umpan balik. Saat $V_B/V_A = 0\text{ dB}$ di $45\text{ kHz}$, fasa terbaca $+52^\circ$ (PM = $52^\circ$), memastikan desain lolos syarat produksi. Latihan: Mengapa amplitudo injeksi harus diturunkan di dekat frekuensi rendah tempat $|T|$ sangat besar?</p>
  <h4>Batas Cakupan</h4><p>Frekuensi uji dibatasi oleh respons transformator injeksi (umumnya $10\text{ Hz}$ hingga $30\text{ MHz}$).</p>
  <h4>Keterkaitan</h4><p>Padanan eksperimental langsung dari metode injeksi SPICE Bab 7. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan titik injeksi di node berimpedansi tinggi sehingga kapasitansi probe mengubah karakter loop.</p>
  </details>
  <details>
  <summary><h3>E. Uji Ketahanan Stabilitas terhadap Variasi Suhu dan Catudaya</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian yang stabil pada $+25^\circ\text{C}$ nominal belum tentu aman di sudut $-40^\circ\text{C}$ atau tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana pengujian sudut (*corner testing*) untuk menangkap pergeseran GBW, $Z_o$, dan kapasitansi dielektrik.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu rendah (GBW op-amp meningkat, ESR elektrolitik naik); uji variasi tegangan suplai $\pm 10\%$; uji injeksi gangguan beban dan *start-up* catudaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Corner stability verification: pengujian stabilitas berulang pada kombinasi ekstrem suhu kerja, batas tegangan suplai, dan toleransi beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target keamanan produksi: PM tetap $\ge 45^\circ$ di seluruh sudut uji suhu dan tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada suhu $+25^\circ\text{C}$, penguat menunjukkan PM $48^\circ$. Saat diuji di bilik suhu $-40^\circ\text{C}$, kenaikan GBW silikon sebesar $+15\%$ memangkas PM turun menjadi $41^\circ$ dan mulai memunculkan 2 puncak *ringing*. Desain direvisi agar PM nominal naik ke $\ge 55^\circ$. Latihan: Susun matriks uji 4 sudut menggunakan variabel $T$ dan $V_{CC}$.</p>
  <h4>Batas Cakupan</h4><p>Peralatan ruang uji termal memerlukan kabel koaksial pendek atau *buffer* terkalibrasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat daftar periksa produksi pada Bab 20. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Meluluskan prototipe hanya dari satu unit sampel di suhu ruang tanpa margin tambahan.</p>
  </details>
  <details>
  <summary><h3>F. Kalibrasi Korelasi Simulasi vs Pengukuran Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menutup kesenjangan antara model SPICE ideal dan respons prototipe fisik di meja uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perbedaan peaking dan frekuensi potong terukur untuk memperhalus nilai parasitik di model SPICE.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi kapasitansi parasitik PCB dari pergeseran frekuensi *ringing*; pembaruan nilai <code>C_stray</code> dan <code>L_trace</code> pada skematik simulasi; arsip model terkalibrasi untuk revisi PCB berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Model-to-hardware correlation: proses penyesuaian parameter parasitik simulasi hingga kurva Bode dan *step response* cocok dengan hasil osiloskop/FRA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi kapasitansi liar tambahan dari pergeseran frekuensi kutub: $\Delta C \approx \frac{1}{2\pi R f_{\text{ukur}}} - \frac{1}{2\pi R f_{\text{sim}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Simulasi TIA memprediksi *peaking* di $1{,}2\text{ MHz}$, namun pengukuran FRA menemukan *peaking* di $950\text{ kHz}$. Selisih tersebut menunjukkan tambahan parasitik pad sekitar $1{,}8\text{ pF}$ yang segera ditambahkan ke *testbench* SPICE untuk kalibrasi revisi akhir. Latihan: Catat dua sumber parasitik utama yang paling sering luput dalam simulasi awal.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kalibrasi probe dan *fixture* FRA sudah terverifikasi *short/open* sebelum menuduh model SPICE.</p>
  <h4>Keterkaitan</h4><p>Menjembatani simulasi Bab 7 dengan verifikasi produksi Bab 20. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan selisih $>20\%$ antara hasil simulasi dan pengukuran laboratorium tanpa menelusuri parasitik fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Layout PCB, Parasitik Jalur, dan Decoupling untuk Stabilitas Loop</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana tata letak fisik papan cetak menentukan hidup-matinya kompensasi matematis.</p>
  <details>
  <summary><h3>A. Minimalisasi Kapasitansi Parasitik pada Input Inversi (<code>-IN</code>)</h3></summary>
  <p><strong>Catatan:</strong> Kapasitansi sebesar $1\text{--}2\text{ pF}$ pada node <code>-IN</code> berimpedansi tinggi sudah mampu menciptakan kutub destruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak jalur umpan balik dan *summing junction* untuk memaksimalkan PM fisik.</p>
  <h4>Poin bahasan</h4><p>Pemendekan jalur <code>-IN</code> di bawah $3\text{ mm}$; pembuangan *ground/power plane* di bawah pad <code>-IN</code> dan $R_F$; penempatan resistor umpan balik menempel tepat di dekat pin IC.</p>
  <h4>Definisi &amp; notasi</h4><p>Parasitic input capacitance $C_{p,\text{in}}$: kapasitansi tak disengaja antara jalur tembaga node input dengan bidang referensi tembaga di lapisan sebelah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi kapasitor pelat sejajar FR-4 ($\varepsilon_r \approx 4{,}3$): $C \approx 0{,}38\text{ pF/cm}^2$ untuk ketebalan dielektrik $1\text{ mm}$ (jauh lebih besar pada *layer* tipis $0{,}1\text{ mm}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada PCB 4-lapis dengan jarak L1–L2 sebesar $0{,}18\text{ mm}$, area tembaga input sebesar $5\text{ mm}^2$ menyumbang kapasitansi parasitik sekitar $1{,}05\text{ pF}$. Jika $R_F=100\text{ k}\Omega$, kutub parasitik muncul di $1{,}5\text{ MHz}$ dan menggerus PM. Menghapus tembaga L2 tepat di bawah node ini menurunkan parasitik di bawah $0{,}2\text{ pF}$. Latihan: Hitung kapasitansi untuk tebal prepreg $0{,}1\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan area *cutout plane* tidak memotong jalur balik sinyal frekuensi tinggi lain.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 11 (TIA) dan Bab 15 (CFB). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Membuat jalur input panjang berkelok menuju konektor hanya demi kerapian posisi resistor.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Decoupling Catudaya dan Pengurangan Induktansi Loop</h3></summary>
  <p><strong>Catatan:</strong> Kapasitor *bypass* jauh membuat jalur daya menjadi induktor yang memicu umpan balik lewat rel suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi kapasitor *decoupling* dan penempatan *via* untuk mempertahankan impedansi catu rendah di seluruh pita $f_{gc}$.</p>
  <h4>Poin bahasan</h4><p>Penempatan $100\text{ nF}$ SMD sedekat mungkin ($<2\text{ mm}$) ke pin <code>VCC</code>/<code>VEE</code> dengan *via* ganda langsung ke *plane*; peran *bulk cap* $10\ \mu\text{F}$; jalur arus balik bebas silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop induktansi suplai: luas area tertutup antara jalur pin daya, kapasitor bypass, dan *return path* ground yang menyimpan energi magnetik liar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan lonjakan akibat perubahan arus cepat: $\Delta V = L_{\text{loop}} \cdot \frac{dI}{dt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pin daya tanpa *bypass* dekat memiliki $L_{\text{loop}}=15\text{ nH}$. Saat arus keluaran berubah $50\text{ mA}$ dalam $5\text{ ns}$, terjadi *glitch* rel sebesar $150\text{ mV}$ yang mengopel balik ke input melalui PSRR op-amp. Menaruh MLCC $100\text{ nF}$ menempel di pin IC menekan $L_{\text{loop}}$ ke $\sim 2\text{ nH}$. Latihan: Hitung kembali lonjakan tegangan pada $L_{\text{loop}}=2\text{ nH}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan penggunaan ferrite bead bila diperlukan pemisahan domain analog/digital.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis resonansi PDN Bab 14. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kaki kapasitor *decoupling* menggunakan *trace* tipis panjang menuju *via* tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Grounding dan Penghindaran Common-Impedance Coupling</h3></summary>
  <p><strong>Catatan:</strong> Arus balik beban berosilasi yang berbagi jalur dengan referensi input menciptakan umpan balik tak terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan jalur balik beban daya tinggi dari referensi titik input sensitif (*star ground* / *ground partitioning*).</p>
  <h4>Poin bahasan</h4><p>Konsep *solid ground plane* vs pemisahan ruang fisik komponen; jalur arus balik frekuensi tinggi mengikuti jalur di bawah jejak sinyal (*least inductance*); risiko *slit* di bidang ground.</p>
  <h4>Definisi &amp; notasi</h4><p>Common-impedance coupling: tegangan galat yang muncul ketika arus balik dari beban output melewati impedansi tembaga yang sama dengan referensi tegangan input.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan umpan balik liar: $V_{\text{fb,liar}} = I_{\text{load}} \cdot (R_{\text{copper}} + j\omega L_{\text{copper}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jalur ground bersama sepanjang $2\text{ cm}$ ($L \approx 15\text{ nH}$) dilewati arus beban $20\text{ mA}$ pada $5\text{ MHz}$. Jatuh tegangan reaktif mencapai $V = 0{,}02 \cdot (2\pi \cdot 5\times 10^6 \cdot 15\times 10^{-9}) \approx 9{,}4\text{ mV}$, yang langsung diperkuat ratusan kali oleh tahap presisi. Latihan: Tunjukkan cara memindahkan penempatan kapasitor beban agar arus balik langsung menuju ground suplai.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi tinggi, *solid ground plane* terpadu lebih unggul daripada *split ground* yang menciptakan antena slot.</p>
  <h4>Keterkaitan</h4><p>Dasar diagnostik osilasi tak terduga pada Bab 19. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan kapasitor beban, konektor output, dan pin referensi sensor pada satu jalur tembaga tipis seri.</p>
  </details>
  <details>
  <summary><h3>D. Guard Ring dan Perisai Medan Elektrostatik untuk Node Impedansi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kopling arus bocor PCB sekaligus menjaga kapasitansi liar agar terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang *guard ring* mengelilingi jalur input sensitif tanpa menciptakan kutub parasitik berlebih.</p>
  <h4>Poin bahasan</h4><p>Penggerak *guard ring* dari node bertegangan sama tetapi berimpedansi rendah; pembukaan *solder mask* untuk memudahkan pembersihan fluks; perlindungan terhadap osilasi akibat kopling ke sinyal jam digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Guard ring: jalur tembaga melingkar yang mengelilingi node berimpedansi tinggi dan dijaga pada potensial yang sama untuk meniadakan gradien tegangan penyebab arus bocor maupun kopling kapasitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus bocor tereduksi proporsional terhadap selisih potensial $(V_{\text{in}} - V_{\text{guard}}) / R_{\text{surf}} \approx 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada penguat TIA $R_2=10\text{ M}\Omega$, jarak $0{,}2\text{ mm}$ ke jalur digital $3{,}3\text{ V}$ dapat menginjeksikan arus bocor dan pulsa kapasitif yang mengacaukan umpan balik. Memasang *guard ring* yang terhubung ke potensial input non-inversi menghilangkan perbedaan tegangan DC di sekitar *summing junction*. Latihan: Identifikasi node aman untuk menggerakkan *guard ring* pada rangkaian non-inverting.</p>
  <h4>Batas Cakupan</h4><p>Jangan hubungkan *guard ring* langsung ke node <code>-IN</code> yang sama karena menambah beban kapasitif.</p>
  <h4>Keterkaitan</h4><p>Pelengkap dari pembahasan parasitik $R_2$ pada Bab 11. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan fluks solder menempel di bawah resistor megaohm tanpa pembersihan ultrasonik.</p>
  </details>
  <details>
  <summary><h3>E. Desain Test Point Stabilitas dan Jumper Injeksi FRA di Prototipe</h3></summary>
  <p><strong>Catatan:</strong> Mempersiapkan papan evaluasi agar mudah diukur tanpa menambah induktansi permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisipkan titik ukur *non-intrusive* untuk uji *step response*, *loop gain*, dan penyesuaian komponen kompensasi.</p>
  <h4>Poin bahasan</h4><p>Jejak *jumper* $0\ \Omega$ di jalur umpan balik untuk diganti $R_{inj}$ saat pengujian FRA; pad cadangan (*DNP footprint*) untuk $C_f$ dan *snubber*; pad ground di samping sinyal untuk *ground spring*.</p>
  <h4>Definisi &amp; notasi</h4><p>DNP (Do Not Populate) footprint: tapak komponen cadangan pada PCB yang dibiarkan kosong saat produksi normal namun siap disolder bila diperlukan kompensasi tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target jarak pad *test point* sinyal ke pad ground pendamping: $<2{,}54\text{ mm}$ agar kompatibel dengan *ground spring* osiloskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menyediakan tapak <code>0402</code> kosong untuk $C_f$ dan <code>R_iso</code> di revisi PCB pertama memungkinkan insinyur menyelesaikan *tuning* stabilitas dalam 15 menit tanpa harus memotong jalur tembaga dan membuat *bodge wire* panjang. Latihan: Tentukan tiga lokasi wajib tapak DNP pada penguat driver ADC.</p>
  <h4>Batas Cakupan</h4><p>Tapak DNP tetap menyumbang kapasitansi sangat kecil ($\approx 0{,}05\text{ pF}$), perlu diperhitungkan pada frekuensi GHz.</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur verifikasi laboratorium Bab 17. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyediakan pad ground dekat pin output sehingga pengukuran *step response* selalu tercemar induktansi klip panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Perbaikan Osilasi pada Rangkaian Analog Nyata</h2></summary>
<p><strong>Catatan:</strong> Menerapkan alur diagnostik sistematis dari gejala osiloskop hingga modifikasi komponen tuntas.</p>
  <details>
  <summary><h3>A. Kasus 1: Penguat Photodiode TIA Berosilasi di 2 MHz</h3></summary>
  <p><strong>Catatan:</strong> Kapasitansi kabel koaksial pendek ditambah dioda memotong kurva $A_{ol}$ tanpa $C_2$ memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri akar masalah osilasi TIA di meja uji dan memulihkannya dengan kalkulasi ulang $C_2$.</p>
  <h4>Poin bahasan</h4><p>Pengukuran frekuensi osilasi dan amplitudo; penemuan kapasitansi kabel terhubung langsung ke <code>-IN</code>; penempatan *photodiode* dekat op-amp serta pemasangan $C_2=4{,}7\text{ pF}$ C0G.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik frekuensi osilasi: perbandingan frekuensi osilasi aktual terhadap prediksi titik potong $1/\beta$ dan $A_{ol}$ untuk mengenali sumber kutub liar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ulang $C_2 = 2\sqrt{\frac{C_1}{2\pi R_2 f_u}}$ dengan memasukkan kapasitansi kabel ($100\text{ pF/m}$) ke dalam $C_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Awalnya desain hanya menghitung $C_d=30\text{ pF}$ ($C_2=2{,}2\text{ pF}$). Di lapangan, kabel $0{,}5\text{ m}$ menambah $50\text{ pF}$ sehingga $C_1=80\text{ pF}$ dan memicu osilasi kontinu $2\text{ MHz}$. Memasang $C_2=5{,}6\text{ pF}$ dan memendekkan kabel memulihkan PM di atas $60^\circ$. Latihan: Hitung pergeseran *bandwidth* setelah $C_2$ diperbesar.</p>
  <h4>Batas Cakupan</h4><p>Kasus berfokus pada domain TIA VFB.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 11. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Menambah kapasitas *bypass* catudaya padahal sumber osilasi berada di rasio kapasitansi input umpan balik.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Voltage Follower Memicu Ringing pada Kabel Output Panjang</h3></summary>
  <p><strong>Catatan:</strong> Buffer sensor industri bekerja stabil di laboratorium namun berosilasi saat dipasang kabel lapangan $15\text{ m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodifikasi keluaran buffer agar kebal terhadap variasi panjang kabel tanpa mengorbankan akurasi tegangan DC.</p>
  <h4>Poin bahasan</h4><p>Identifikasi beban $1{,}5\text{ nF}$ dari kabel; penambahan $R_{iso}=47\ \Omega$ di dalam loop *dual-feedback* ($R_x=1\text{ k}\Omega$, $C_F=10\text{ nF}$); uji ulang dengan beban $10\text{ nF}$ sebagai margin keamanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Over-margin beban kapasitif: desain stabilitas yang diuji minimal pada $3\text{--}5\times$ kapasitansi kabel terpanjang di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstanta waktu jalur AC umpan balik $\tau_F = R_x C_F = 10\ \mu\text{s} \gg 10 \cdot R_{iso} C_L = 0{,}7\ \mu\text{s}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebelum perbaikan, *follower* menunjukkan *ringing* $400\text{ kHz}$ kontinu saat kabel $15\text{ m}$ terhubung. Setelah konversi ke *dual-feedback*, *overshoot* gelombang kotak $10\text{ mV}_{pp}$ turun di bawah $10\%$ pada rentang kabel $0\text{ m}$ hingga $50\text{ m}$. Latihan: Evaluasi apakah akurasi DC tetap utuh pada beban arus $1\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Periksa batas arus *short-circuit* op-amp saat kabel dihubung singkat di lapangan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 12. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasang $R_{iso}$ tanpa jalur *dual-feedback* pada sensor tegangan presisi yang mengalirkan arus beban berubah-ubah.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: LDO Klasik Berosilasi Setelah Pergantian Kapasitor BOM</h3></summary>
  <p><strong>Catatan:</strong> Penggantian kapasitor tantalum ke MLCC untuk efisiensi biaya membuat rel $3{,}3\text{ V}$ berdesis dan tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki stabilitas regulator pada revisi produksi tanpa mendesain ulang papan PCB.</p>
  <h4>Poin bahasan</h4><p>Diagnosis ESR turun dari $0{,}6\ \Omega$ ke $5\text{ m}\Omega$; opsi perbaikan cepat (resistor seri kecil $0{,}47\ \Omega$ bersama MLCC) vs opsi permanen (migrasi ke LDO *ceramic-stable*).</p>
  <h4>Definisi &amp; notasi</h4><p>ESR padding resistor: resistor SMD bernilai sub-ohm yang disisipkan seri dengan kapasitor MLCC untuk mensimulasikan ESR minimum yang dituntut LDO klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penempatan nol buatan: $f_{z} = \frac{1}{2\pi (R_{\text{pad}} + R_{\text{ESR}}) C_{\text{out}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rel $3{,}3\text{ V}$ berosilasi sinusoidal $80\text{ mV}_{pp}$ di $120\text{ kHz}$ pasca perubahan BOM ke MLCC $10\ \mu\text{F}$. Penambahan resistor $0{,}47\ \Omega$ di bawah pad kapasitor mengembalikan nol ESR ke $33{,}8\text{ kHz}$ dan menghentikan osilasi seketika. Latihan: Hitung pengaruh penurunan tegangan sesaat saat beban melompat $200\text{ mA}$ akibat resistor $0{,}47\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Untuk jangka panjang, pemilihan IC LDO modern yang stabil dengan MLCC tetap lebih baik.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 14. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kapasitor dengan nilai mikrofarad sama dapat saling menggantikan dalam BOM.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Penguat Current Sink MOSFET Berosilasi MHz saat Arus Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Kapasitansi gerbang besar dan transkonduktansi MOSFET yang meningkat bersama arus memicu osilasi destruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi akar masalah lonjakan penguatan loop saat arus naik dan menerapkan kompensasi $R_g + C_f$.</p>
  <h4>Poin bahasan</h4><p>Peningkatan $g_m$ MOSFET saat arus drain naik; penambahan $R_g=100\ \Omega$, $R_{fb}=1\text{ k}\Omega$, dan $C_f=470\text{ pF}$ langsung dari keluaran op-amp ke <code>-IN</code>; verifikasi pada arus minimum hingga maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain variation over bias: perubahan penguatan loop terbuka yang dipicu ketergantungan parameter perangkat daya (seperti $g_m$ MOSFET) terhadap arus kerja DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penguatan tahap MOSFET $\approx g_m R_{\text{shunt}}$, yang naik proporsional dengan $\sqrt{I_D}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: *Current sink* stabil di $10\text{ mA}$ namun berosilasi keras di $2\text{ A}$ saat $g_m$ meningkat $10\times$. Memasang $C_f=470\text{ pF}$ dan $R_{fb}=1\text{ k}\Omega$ mengembalikan PM di atas $50^\circ$ pada arus puncak $2\text{ A}$ dengan *settling* tetap cepat. Latihan: Hitung frekuensi *crossover* jalur lokal $R_{fb} C_f$.</p>
  <h4>Batas Cakupan</h4><p>Pantau suhu *heatsink* selama pengujian arus tinggi agar tidak memicu *thermal runaway*.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 13. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji stabilitas *current sink* hanya pada arus rendah atau tanpa beban aktif.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Penguat CFB Gagal Stabil akibat Penambahan Kapasitor Kompensasi</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan insinyur menerapkan kebiasaan desain VFB pada papan evaluasi penguat video CFB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengembalikan stabilitas dan *bandwidth* datar penguat CFB dalam satu siklus revisi meja kerja.</p>
  <h4>Poin bahasan</h4><p>Menghapus kapasitor paralel $R_F$; memulihkan nilai $R_F$ sesuai rekomendasi datasheet; membersihkan *ground plane* parasitik di bawah pin <code>-IN</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi mismatch debugging: identifikasi kegagalan stabilitas akibat penerapan aturan kompensasi keluarga op-amp yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel datasheet $R_F$ optimal alih-alih formula $C_F = \sqrt{C_1/(2\pi R_F f_u)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Prototipe penguat video CFB berosilasi pada $180\text{ MHz}$ setelah penambahan $C_F=3{,}3\text{ pF}$ untuk mencoba menekan peaking $2\text{ dB}$. Melepas $C_F$ dan menaikkan $R_F$ dari $499\ \Omega$ menjadi $604\ \Omega$ menghilangkan osilasi dan menurunkan peaking menjadi $0{,}3\text{ dB}$. Latihan: Periksa nilai $R_G$ yang dibutuhkan agar gain tetap $+2$.</p>
  <h4>Batas Cakupan</h4><p>Gunakan probe aktif atau resistor seri $50\ \Omega$ saat mengamati keluaran CFB di atas $100\text{ MHz}$.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 15. Sumber: <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a> dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">ADI MT-059</a>.</p>
  <h4>Kesalahan umum</h4><p>Meneruskan penggunaan *footprint* kapasitor umpan balik paralel pada IC *current-feedback*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar Periksa Audit Stabilitas Produksi dan Transisi ke Penguat Instrumentasi</h2></summary>
<p><strong>Catatan:</strong> Menyatukan standar verifikasi akhir sebelum rilis manufaktur dan menjembatani ke Buku 14.</p>
  <details>
  <summary><h3>A. Daftar Periksa Wajib Audit Simulasi SPICE Sebelum Layout PCB</h3></summary>
  <p><strong>Catatan:</strong> Menyaring 90% kesalahan stabilitas fatal sebelum satu lembar PCB pun dicetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa biner lulus/gagal yang wajib dipenuhi setiap blok penguat aktif.</p>
  <h4>Poin bahasan</h4><p>Simulasi injeksi Tian pada seluruh loop; verifikasi PM $\ge 45^\circ$ (target ideal $55^\circ\text{--}65^\circ$); verifikasi GM $\ge 10\text{ dB}$; uji sudut $C_L$ maksimum dan toleransi komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-layout stability gate: gerbang verifikasi simulasi di mana seluruh kurva Bode dan *step response* didokumentasikan sebelum tahap desain fisik dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang batas industri (mengacu <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>): $\text{PM} > 45^\circ$, $\text{GM} \ge 10\text{ dB}$, dan *overshoot* sinyal kecil $<23\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Blok *driver* ADC lulus gerbang audit ketika simulasi menunjukkan PM $58^\circ$, GM $14\text{ dB}$, dan *overshoot* $10\%$ pada kondisi sudut terburuk $C_L + 20\%$ serta $f_u + 15\%$. Latihan: Susun kolom *checklist* sederhana untuk lima blok aktif dalam skematik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan validasi perangkat keras prototipe karena makromodel tidak selalu memuat semua efek *package*.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan Bab 3, Bab 7, dan Bab 10. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>, <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>, dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke desain PCB hanya dengan memastikan fungsi DC op-amp benar di simulasi.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Layout PCB dan Kesiapan Uji Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Memastikan realisasi fisik papan mempertahankan margin fasa hasil simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun poin inspeksi visual Gerber/PCB sebelum papan dikirim ke fabrikasi.</p>
  <h4>Poin bahasan</h4><p>Jarak *decoupling* $<2\text{ mm}$; *cutout ground plane* di node <code>-IN</code> kecepatan tinggi; tapak DNP untuk $C_f$/$R_{iso}$/$R_{\text{snub}}$; penyediaan pad ground spring.</p>
  <h4>Definisi &amp; notasi</h4><p>Layout stability review: peninjauan tata letak tembaga khusus untuk menyingkirkan parasitik destruktif dan menjamin aksesibilitas pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target induktansi jalur *bypass* $<3\text{ nH}$ dan panjang jejak <code>-IN</code> $<3\text{ mm}$ untuk penguat $>10\text{ MHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selama audit layout ditemukan bahwa jalur <code>-IN</code> pada TIA melewati tiga *via* ke lapisan bawah sebelum mencapai $R_2$. Koreksi pemindahan resistor ke lapisan atas menghemat $1{,}2\text{ pF}$ parasitik sebelum produksi dimulai. Latihan: Tandai setiap node umpan balik pada skematik dengan kelas aturan *short trace*.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan pengecekan aturan manufaktur (*DFM*) untuk jarak minimum *keep-out*.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kaidah desain fisik Bab 18. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>, <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>, dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan penempatan komponen pasif umpan balik dan *bypass* sepenuhnya kepada *autorouter*.</p>
  </details>
  <details>
  <summary><h3>C. Protokol Uji Produksi dan Dokumentasi Margin Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Bukti objektif untuk jaminan mutu bahwa setiap unit produksi bekerja jauh dari ambang osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan format laporan uji stabilitas yang dapat diulang antar insinyur.</p>
  <h4>Poin bahasan</h4><p>Dokumentasi tangkapan layar *step response* $10\text{ mV}_{pp}$; log plot FRA (jika tersedia); hasil uji sudut suhu dan tegangan suplai; pencatatan jenis/nomor lot kapasitor kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Stability validation record: dokumen arsip yang mencatat metode uji, konfigurasi probe, nilai PM/overshoot terukur, dan revisi BOM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat rasio puncak *ringing* dan bandingkan dengan tabel batas <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Laporan uji unit produksi mencatat: *Input* $10\text{ mV}_{pp}$, probe $10\times$ + *ground spring*, *overshoot* terukur $11{,}5\%$ ($\approx$ PM $54^\circ$), tidak ada *ringing* sekunder pada $-20^\circ\text{C}$ hingga $+70^\circ\text{C}$. Latihan: Buat satu halaman ringkasan format laporan untuk tim QA.</p>
  <h4>Batas Cakupan</h4><p>Pada produksi massal, pengujian *sampling* berkala sering cukup jika margin PM awal sangat lega ($>60^\circ$).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke metodologi pengukuran Bab 17. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>, <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>, dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Tidak mendokumentasikan jenis probe atau pengaturan *trigger* sehingga uji ulang revisi berikutnya tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Pemilihan Op-Amp Stabil dan Mitigasi Risiko BOM</h3></summary>
  <p><strong>Catatan:</strong> Mengunci komponen pasif dan aktif pengganti agar stabilitas tidak runtuh akibat *second-sourcing*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi kunci yang harus setara saat mencari IC substitusi (*pin-compatible*).</p>
  <h4>Poin bahasan</h4><p>Perbandingan GBW, *decompensated vs unity-gain stable*, $Z_o$, *capacitive load drive*, dan kapasitansi input; larangan substitusi sembarangan kapasitor C0G dengan X7R pada kompensasi.</p>
  <h4>Definisi &amp; notasi</h4><p>BOM equivalence rule: aturan penguncian parameter stabilitas pada *bill of materials* agar komponen alternatif tidak memotong phase margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat substitusi aman: $C_{in,\text{alt}} \le 1{,}2\,C_{in}$, $f_{u,\text{alt}}$ dalam rentang terverifikasi, dan dielektrik kapasitor kompensasi tetap C0G/NP0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ketika op-amp utama langka, tim memilih IC alternatif ber-GBW $3\times$ lebih tinggi. Karena papan dirancang untuk GBW lama, op-amp baru memotong kutub beban parasitik dan memicu osilasi; daftar substitusi harus menyertakan batas atas GBW dan verifikasi ulang PM. Latihan: Tentukan tiga parameter wajib pada dokumen substitusi LDO.</p>
  <h4>Batas Cakupan</h4><p>Keputusan substitusi tetap memerlukan uji meja singkat pada minimal satu papan uji.</p>
  <h4>Keterkaitan</h4><p>Belajar dari kegagalan pergantian BOM Kasus 3 di Bab 19. Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>, <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>, dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Memilih IC op-amp pengganti hanya karena *pin-out* dan harga yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Penguat Instrumentasi dan Isolasi (Buku 14)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip stabilitas umpan balik ke sistem pengkondisi sinyal sensor diferensial ber-CMRR tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana konsep Bode plot, *bandwidth*, dan kompensasi berlanjut pada penguat instrumentasi (In-Amp).</p>
  <h4>Poin bahasan</h4><p>Kestabilan loop internal tiga op-amp pada In-Amp; pengaruh kapasitansi parasitik terhadap penurunan CMRR frekuensi tinggi; perlindungan input sensor dan isolasi galvanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Instrumentation amplifier (In-Amp): penguat diferensial presisi berimpedansi input tinggi dengan gain disetel oleh satu resistor eksternal $R_G$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gain In-Amp tiga op-amp standar: $G = 1 + \frac{2 R_1}{R_G}$, dengan *bandwidth* yang tetap tunduk pada keterbatasan GBW tahap input.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat menguatkan sinyal jembatan *load cell* $10\text{ mV}$, ketidakseimbangan kapasitansi filter RFI input sebesar $10\text{ pF}$ sudah memangkas CMRR di $50\text{ Hz}$/$60\text{ Hz}$ dan memicu masalah stabilitas. Topik ini dibahas penuh pada <code>Blueprint Buku 14.md</code>. Latihan: Tinjau apakah rangkaian penguat diferensial Anda memerlukan filter RF simetris sebelum tahap In-Amp.</p>
  <h4>Batas Cakupan</h4><p>Transisi konsep; detail datasheet <code>INA128</code>, <code>AD620</code>, <code>AD8421</code>, dan <code>ISO124</code> dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke <code>Blueprint Buku 14.md</code> (*Penguat Instrumentasi dan Isolasi untuk Sensor*). Sumber: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">TI SBOA626</a>, <a href="https://www.ti.com/lit/pdf/SLVA381">TI SLVA381B</a>, dan <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">ADI MT-033</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguat instrumentasi terintegrasi kebal terhadap masalah beban kapasitif atau filter input asimetris.</p>
  </details>
</details>

<h2>Daftar Pustaka Kunci &amp; Sumber Datasheet Primer</h2>
<ol>
  <li>Texas Instruments, <em>SLVA381B: Simplifying Stability Checks</em> (Rev. B, Nov 2013): <a href="https://www.ti.com/lit/pdf/SLVA381">https://www.ti.com/lit/pdf/SLVA381</a></li>
  <li>Texas Instruments, <em>SBOA626: Operational Amplifier Stability Theory and Compensation Methods</em>: <a href="https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944">https://www.ti.com/lit/wp/sboa626/sboa626.pdf?ts=1774367708944</a></li>
  <li>Texas Instruments, <em>Precision Labs — Op Amps: Stability (Phase Margin Presentation)</em>: <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf">https://www.ti.com/content/dam/videos/external-videos/en-us/1/3816841626001/4080254925001.mp4/subassets/opamps-stability-phase-margin-presentation-quiz.pdf</a></li>
  <li>Analog Devices, <em>MT-033: Voltage Feedback Op Amp Gain and Bandwidth</em>: <a href="https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf">https://www.analog.com/media/en/training-seminars/tutorials/mt-033.pdf</a></li>
  <li>Analog Devices, <em>MT-059: Compensating for the Effects of Input Capacitance on VFB and CFB Op Amps Used in Current-to-Voltage Converters</em>: <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf">https://www.analog.com/media/en/training-seminars/tutorials/MT-059.pdf</a></li>
</ol>
