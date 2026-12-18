<h1>MOSFET dan IGBT Daya: Switching dan R_DS(on)</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>04. KELISTRIKAN</code> &rsaquo; Cabang <code>01. Elektronika, Semikonduktor, dan Mikroelektronika</code> &rsaquo; Rumpun <code>Elektronika Daya</code> &rsaquo; <code>Blueprint Buku 19.md</code>.</p>
<p><strong>Ringkasan &amp; Batas Cakupan:</strong> Blueprint ini merancang buku panduan teknis komprehensif tentang <strong>MOSFET daya</strong> (studi kasus <code>IRF540N</code>/<code>IRFI540N</code> 100 V dan <code>IRFP460</code> 500 V), kompromi resistansi nyala <code>R_DS(on)</code> terhadap rating tegangan <code>V_DS</code>, <strong>IGBT tegangan tinggi (&gt;600 V)</strong> (studi kasus <code>IKW40N120T2</code> 1200 V), <strong>IC penggerak gate (gate driver IC)</strong> (topologi <em>bootstrap</em> <code>IR2110</code>/<code>IR2113</code>), perhitungan <strong>rugi konduksi dan switching</strong>, proteksi SOA/<em>avalanche</em>/<em>short-circuit</em>, hingga manajemen termal dan paralelisasi. <strong>TIDAK membahas</strong> desain, kontrol, maupun topologi konverter DC-DC (dibahas di Buku 20, rumpun Elektronika Daya).</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa teknik elektro, perancang perangkat keras elektronika daya pemula–menengah, dan praktisi otomasi yang memahami hukum Ohm/Kirchhoff, rangkaian RC/RL transien, dan dasar semikonduktor (dioda/BJT/MOSFET).</p>

<h2>Daftar Bab Buku 19</h2>
<ul>
  <li>Bab 1: Kedudukan MOSFET dan IGBT Daya sebagai Sakelar Semikonduktor (5 subbab)</li>
  <li>Bab 2: Struktur Fisik dan Daerah Operasi Power MOSFET Vertikal (VDMOS) (5 subbab)</li>
  <li>Bab 3: Resistansi Nyala R_DS(on) dan Kompromi Tegangan Tembus V_DSS (5 subbab)</li>
  <li>Bab 4: Pengaruh Suhu Junction pada R_DS(on) dan Kestabilan Termal (5 subbab)</li>
  <li>Bab 5: Profil Perangkat IRF540N (100 V): Analisis Lembar Data dan Parameter Kunci (5 subbab)</li>
  <li>Bab 6: Profil Perangkat IRFP460 (500 V): Analisis Tegangan Tinggi dan Muatan Gate (5 subbab)</li>
  <li>Bab 7: Kapasitansi Parasit MOSFET (C_iss, C_oss, C_rss) dan Kurva Muatan Gate Q_g (5 subbab)</li>
  <li>Bab 8: Dinamika Penyalaan (Turn-On) dan Pemadaman (Turn-Off) MOSFET (5 subbab)</li>
  <li>Bab 9: Dioda Tubuh (Body Diode) dan Rugi Pemulihan Balik Q_rr (5 subbab)</li>
  <li>Bab 10: Struktur dan Fisika Konduksi IGBT Tegangan Tinggi (di Atas 600 V) (5 subbab)</li>
  <li>Bab 11: Tegangan Saturasi V_CE(sat), Arus Ekor (Tail Current), dan IKW40N120T2 (5 subbab)</li>
  <li>Bab 12: Perbandingan Kuantitatif MOSFET vs. IGBT Berdasarkan Tegangan dan Frekuensi (5 subbab)</li>
  <li>Bab 13: Perhitungan Rugi Konduksi (P_cond) pada Berbagai Bentuk Gelombang Arus (5 subbab)</li>
  <li>Bab 14: Perhitungan Rugi Pensakelaran (P_sw) pada Beban Induktif Terjepit (6 subbab)</li>
  <li>Bab 15: Arsitektur dan Pemilihan IC Penggerak Gate (Gate Driver IC) (5 subbab)</li>
  <li>Bab 16: Topologi Bootstrap Sisi Tinggi dan Studi IR2110/IR2113 (6 subbab)</li>
  <li>Bab 17: Perhitungan Resistor Gate (R_G), Redaman Osilasi, dan Proteksi Miller (5 subbab)</li>
  <li>Bab 18: Area Operasi Aman (SOA), Avalanche E_AS, dan Ketahanan Hubung Singkat t_SC (5 subbab)</li>
  <li>Bab 19: Manajemen Termal: R_theta JC, Heatsink, dan Derating Daya (5 subbab)</li>
  <li>Bab 20: Paralelisasi MOSFET/IGBT dan Pertimbangan Tata Letak PCB Daya (5 subbab)</li>
  <li>Bab 21: Studi Kasus Terpadu: Pemilihan, Penggerak, dan Verifikasi Rugi Sakelar (6 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan MOSFET dan IGBT Daya sebagai Sakelar Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan peran sakelar terkendali tegangan dalam elektronika daya serta batas tegas dari topik konverter DC-DC pada Buku 20.</p>
  <details>
  <summary><h3>A. Sakelar ideal versus sakelar semikonduktor nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan selisih mendasar antara model sakelar ideal nol rugi dan karakteristik nyata MOSFET serta IGBT daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan perbedaan rugi konduksi, rugi pensakelaran, dan waktu tunda antara sakelar ideal dan sakelar semikonduktor nyata.</p>
  <h4>Poin bahasan</h4><p>Empat sifat sakelar ideal (tahanan nyala nol, arus bocor nol, waktu transisi nol, daya kendali nol) dibandingkan tegangan jatuh nyata, kapasitas parasit, dan arus bocor $I_{\mathrm{DSS}}$ atau $I_{\mathrm{CES}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sakelar ideal memenuhi $V_{\mathrm{on}}=0$ saat menghantar dan $I_{\mathrm{off}}=0$ saat memblokir; sakelar nyata memikul rugi total $P_{\mathrm{total}}=P_{\mathrm{cond}}+P_{\mathrm{sw}}+P_{\mathrm{gate}}+P_{\mathrm{leak}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk siklus kerja $D$ dan periode $T_s=1/f_s$, daya rugi rata-rata dinyatakan $P_{\mathrm{avg}} = \frac{1}{T_s}\int_0^{T_s} v(t)\,i(t)\,\mathrm{d}t$. Identifikasi interval konduksi dan interval transisi sebelum menjumlahkan rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sakelar nyata menghantar $10\,\mathrm{A}$ pada tegangan jatuh $0{,}44\,\mathrm{V}$ dengan $D=0{,}5$: rugi konduksi $P_{\mathrm{cond}}=0{,}44\times 10\times 0{,}5=2{,}2\,\mathrm{W}$ (berbeda dengan $0\,\mathrm{W}$ pada sakelar ideal). Latihan: hitung $P_{\mathrm{cond}}$ jika $D=0{,}75$ (kunci: $3{,}3\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika dan model sakelar tingkat komponen; tidak merancang rangkaian konverter DC-DC (dibahas di Buku 20).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan analisis seluruh bab MOSFET, IGBT, dan penggerak gate pada buku ini. Sumber: Erickson & Maksimović (2020) Bab 4.1–4.2; Baliga (2008) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi sakelar semikonduktor 100% pada frekuensi tinggi tanpa memperhitungkan tumpang tindih tegangan-arus saat transisi.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi sakelar satu kuadran dan dua kuadran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bidang tegangan-arus ($v$-$i$) yang menentukan kapan dioda tubuh atau dioda antiparalel diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan MOSFET daya dan IGBT sebagai sakelar satu kuadran atau dua kuadran arus berdasarkan arah blokir tegangan dan arus.</p>
  <h4>Poin bahasan</h4><p>Pemetaan bidang operasi kuadran I ($v>0, i>0$), kuadran III ($v<0, i<0$ pada MOSFET dengan *body diode*), serta keterbatasan blokir tegangan balik IGBT non-simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Sakelar dua kuadran arus mampu memblokir tegangan satu polaritas ($v>0$) namun mengalirkan arus dua arah melalui dioda antiparalel terintegrasi atau diskret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tanda $v_{\mathrm{DS}}$ (atau $v_{\mathrm{CE}}$) dan $i_D$ (atau $i_C$) dalam keadaan mati, nyala maju, dan konduksi balik (*freewheeling*).</p>
  <h4>Contoh &amp; latihan</h4><p>MOSFET <code>IRF540N</code> tanpa dioda seri selalu bekerja sebagai sakelar dua kuadran arus karena dioda tubuh internalnya menghantar saat $V_{\mathrm{DS}} \approx -0{,}7\,\mathrm{V}$ hingga $-1{,}3\,\mathrm{V}$. Latihan: klasifikasikan IGBT <code>IKW40N120T2</code> DuoPack yang memiliki dioda antiparalel internal (kunci: dua kuadran arus, blokir tegangan unipolar $1200\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau polaritas operasi komponen diskret; tidak membahas modul matriks empat kuadran.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 9 (dioda tubuh) dan Bab 11 (IGBT DuoPack). Sumber: Erickson & Maksimović (2020) Bab 4.1–4.2; Baliga (2008) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang MOSFET tunggal sebagai pemblokir tegangan AC dua arah tanpa dioda seri atau konfigurasi *back-to-back*.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan kendali tegangan terhadap BJT daya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan arus basis BJT daya versus kebutuhan muatan gate kapasitif MOSFET dan IGBT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya kendali statis pada perangkat ber-gate terisolasi dibanding BJT daya.</p>
  <h4>Poin bahasan</h4><p>Impedansi masuk gate sangat tinggi ($>10^9\,\Omega$), ketiadaan arus basis kontinyu pada keadaan tunak, serta peralihan ke daya penggerak dinamis $P_{\mathrm{gate}} = Q_g V_{\mathrm{GS}} f_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya kendali gate statis mendekati nol; daya kendali dinamis bergantung pada muatan gate total $Q_g$ (C), ayunan tegangan gate $\Delta V_G$ (V), dan frekuensi pensakelaran $f_s$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $P_{\mathrm{base}} = I_B V_{\mathrm{BE}} D$ pada BJT (dengan $I_B = I_C / \beta_{\mathrm{sat}}$, lazim $\beta_{\mathrm{sat}} \approx 10$) terhadap $P_{\mathrm{gate}} = Q_g \Delta V_G f_s$ pada MOSFET.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_C=20\,\mathrm{A}$, BJT ($\beta_{\mathrm{sat}}=10, V_{\mathrm{BE}}=1{,}0\,\mathrm{V}, D=0{,}5$) membutuhkan $P_{\mathrm{base}} = 2\times 1{,}0\times 0{,}5 = 1{,}0\,\mathrm{W}$, sedangkan MOSFET dengan $Q_g=210\,\mathrm{nC}, V_{\mathrm{GS}}=10\,\mathrm{V}, f_s=20\,\mathrm{kHz}$ hanya memerlukan $P_{\mathrm{gate}} = 210\times 10^{-9}\times 10\times 20\times 10^3 = 0{,}042\,\mathrm{W}$. Latihan: hitung $P_{\mathrm{gate}}$ pada $f_s=100\,\mathrm{kHz}$ (kunci: $0{,}21\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada kebutuhan rangkaian penggerak; tidak membahas desain penguat linier BJT.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan IC penggerak gate pada Bab 15. Sumber: Erickson & Maksimović (2020) Bab 4.1–4.2; Baliga (2008) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan daya penggerak MOSFET selalu nol pada frekuensi ratusan kHz hingga MHz.</p>
  </details>
  <details>
  <summary><h3>D. Peta tegangan dan frekuensi aplikasi elektronika daya</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan pemilihan awal antara MOSFET silikon, IGBT, dan pengenalan singkat konteks SiC/GaN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan wilayah dominasi tegangan dan frekuensi kerja MOSFET daya versus IGBT.</p>
  <h4>Poin bahasan</h4><p>Domain MOSFET Si ($<200\,\mathrm{V}$ efisiensi sangat tinggi; $200\text{–}600\,\mathrm{V}$ untuk frekuensi puluhan–ratusan kHz) dan domain IGBT ($600\text{–}1700\,\mathrm{V}$, arus tinggi, frekuensi $1\text{–}40\,\mathrm{kHz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik silang rugi (*crossover frequency*) adalah frekuensi pensakelaran di mana total rugi konduksi dan pensakelaran MOSFET sama dengan IGBT pada tegangan bus serta arus beban tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $P_{\mathrm{cond,M}} + P_{\mathrm{sw,M}}(f_s) = P_{\mathrm{cond,IGBT}} + P_{\mathrm{sw,IGBT}}(f_s)$ untuk memperoleh $f_{\mathrm{cross}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika MOSFET memiliki $P_{\mathrm{cond}}=40\,\mathrm{W}$ dan $E_{\mathrm{sw}}=0{,}5\,\mathrm{mJ}$, sedangkan IGBT memiliki $P_{\mathrm{cond}}=20\,\mathrm{W}$ dan $E_{\mathrm{sw}}=2{,}5\,\mathrm{mJ}$, maka $40 + 0{,}0005 f_s = 20 + 0{,}0025 f_s \Rightarrow f_{\mathrm{cross}} = 20/0{,}002 = 10\,\mathrm{kHz}$. Latihan: hitung $f_{\mathrm{cross}}$ bila $E_{\mathrm{sw,IGBT}}=1{,}5\,\mathrm{mJ}$ (kunci: $20\,\mathrm{kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi semikonduktor *wide bandgap* SiC/GaN secara rinci.</p>
  <h4>Keterkaitan</h4><p>Akan dipertajam dengan parameter lembar data nyata pada Bab 12. Sumber: Erickson & Maksimović (2020) Bab 4.1–4.2; Baliga (2008) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih IGBT untuk tegangan rendah $24\,\mathrm{V}$ hanya karena rating arus besar, padahal jatuh tegangan $V_{\mathrm{CE(sat)}} \approx 1{,}75\,\mathrm{V}$ menyebabkan rugi konduksi sangat besar.</p>
  </details>
  <details>
  <summary><h3>E. Membaca struktur lembar data komponen daya</h3></summary>
  <p><strong>Catatan:</strong> Panduan cepat memisahkan batas mutlak (*Absolute Maximum Ratings*), karakteristik statis, dan karakteristik dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak kondisi uji yang menyertai angka rating datasheet agar tidak salah melakukan *derating*.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suhu kasus $T_C=25^\circ\mathrm{C}$ versus $T_C=100^\circ\mathrm{C}$, durasi pulsa $300\,\mathrm{\mu s}$, serta parameter uji gate $V_{\mathrm{GS}}$ dan $R_G$.</p>
  <h4>Definisi &amp; notasi</h4><p>*Absolute Maximum Rating* adalah batas ketahanan fisik tanpa jaminan kinerja optimal; *Recommended Operating Condition* menetapkan wilayah desain andal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu baca arus kontinyu dengan koreksi suhu: $I_{D,\max}(T_C) = \sqrt{\frac{T_{J,\max}-T_C}{R_{\theta JC}\,R_{\mathrm{DS(on)}}(T_{J,\max})}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code>, arus kolektor DC tertulis $75\,\mathrm{A}$ pada $T_C=25^\circ\mathrm{C}$, tetapi turun menjadi $40\,\mathrm{A}$ pada $T_C=110^\circ\mathrm{C}$ karena batas disipasi termal. Latihan: hitung rasio penurunan arus tersebut (kunci: $40/75 \approx 53{,}3\%$).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan cara membaca datasheet; tidak membahas metode pengujian laboratorium pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pembacaan <code>IRF540N</code> (Bab 5), <code>IRFP460</code> (Bab 6), dan <code>IKW40N120T2</code> (Bab 11). Sumber: Erickson & Maksimović (2020) Bab 4.1–4.2; Baliga (2008) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Merancang beban kontinyu tepat pada angka arus $T_C=25^\circ\mathrm{C}$ di baris paling atas datasheet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Fisik dan Daerah Operasi Power MOSFET Vertikal (VDMOS)</h2></summary>
<p><strong>Catatan:</strong> Membedah bagaimana struktur vertikal memungkinkan arus besar dan tegangan blokir tinggi dibandingkan MOSFET lateral sinyal kecil.</p>
  <details>
  <summary><h3>A. Arsitektur sel vertikal double-diffused (VDMOS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur arus vertikal dari *source* melalui kanal permukaan menuju lapisan *drift* dan *drain* bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan menjelaskan aliran arus vertikal serta fungsi lapisan epitaksi *n-* (*drift region*) pada MOSFET daya.</p>
  <h4>Poin bahasan</h4><p>Lapisan substrat $n^+$, lapisan epitaksi *drift* $n^-$, sumur $p$, difusi $n^+$ *source*, oksida gate tipis, dan ribuan sel paralel dalam satu *die* silikon.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan *drift* ($n^-$) adalah wilayah berdoping rendah yang menahan medan listrik tinggi saat MOSFET dalam kondisi mati (*blocking*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketebalan lapisan *drift* mendekati $W_d \approx \frac{2 V_{\mathrm{DSS}}}{E_{\mathrm{crit}}}$ untuk sambungan satu sisi segitiga medan listrik silikon ($E_{\mathrm{crit}} \approx 3\times 10^5\,\mathrm{V/cm}$ pada doping rendah-menengah).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menahan $V_{\mathrm{DSS}}=500\,\mathrm{V}$ dengan $E_{\mathrm{crit}}\approx 2{,}5\times 10^5\,\mathrm{V/cm}$, tebal *drift* minimum sekitar $W_d \approx \frac{2\times 500}{2{,}5\times 10^5}=0{,}004\,\mathrm{cm}=40\,\mathrm{\mu m}$. Latihan: hitung $W_d$ untuk $V_{\mathrm{DSS}}=100\,\mathrm{V}$ dengan asumsi $E_{\mathrm{crit}}$ sama (kunci: $8\,\mathrm{\mu m}$).</p>
  <h4>Batas Cakupan</h4><p>Membahas struktur VDMOS/HEXFET planar; struktur *superjunction* hanya disinggung sekilas sebagai perbandingan di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul fisik dominasi resistansi *drift* pada Bab 3. Sumber: Baliga (2008) Bab 6.1–6.4; Infineon AN Power MOSFET Basics.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus MOSFET daya mengalir mendatar sepanjang satu kanal tunggal seperti IC CMOS digital.</p>
  </details>
  <details>
  <summary><h3>B. Kanal inversi dan tegangan ambang gate V_GS(th)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembentukan kanal tipe-n di sumur-p dan faktor suhu yang menggeser $V_{\mathrm{GS(th)}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tegangan ambang $V_{\mathrm{GS(th)}}$ dari tegangan penggerak penuh ($V_{\mathrm{GS}}=10\,\mathrm{V}$) dan menghitung arah pergeseran suhu.</p>
  <h4>Poin bahasan</h4><p>Mekanisme inversi minoritas di bawah oksida gate, variasi nilai $V_{\mathrm{GS(th)}}$ ($2\text{–}4\,\mathrm{V}$ pada MOSFET standar), serta koefisien suhu negatif $V_{\mathrm{GS(th)}}$ (sekitar $-4\,\mathrm{mV}/^\circ\mathrm{C}$ hingga $-7\,\mathrm{mV}/^\circ\mathrm{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\mathrm{GS(th)}}$ didefinisikan sebagai tegangan gate-source saat arus drain mulai mengalir pada level sangat kecil (lazimnya $I_D = 250\,\mathrm{\mu A}$ dengan $V_{\mathrm{DS}}=V_{\mathrm{GS}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan pergeseran suhu: $V_{\mathrm{GS(th)}}(T_J) \approx V_{\mathrm{GS(th)}}(25^\circ\mathrm{C}) + k_{\mathrm{th}}(T_J - 25)$, dengan $k_{\mathrm{th}} < 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_{\mathrm{GS(th)}}=3{,}0\,\mathrm{V}$ pada $25^\circ\mathrm{C}$ dan $k_{\mathrm{th}}=-5\,\mathrm{mV}/^\circ\mathrm{C}$, pada $T_J=125^\circ\mathrm{C}$ nilainya turun menjadi $3{,}0 - 0{,}005\times 100 = 2{,}5\,\mathrm{V}$. Latihan: hitung pada $T_J=150^\circ\mathrm{C}$ (kunci: $2{,}375\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas MOSFET *logic-level* secara khusus selain perbandingan tegangan kendali.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan kekebalan derau gate (*noise margin*) pada Bab 17. Sumber: Baliga (2008) Bab 6.1–6.4; Infineon AN Power MOSFET Basics.</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan MOSFET standar ($V_{\mathrm{GS(th)}}=4\,\mathrm{V}$ maks) dengan logika $3{,}3\,\mathrm{V}$ atau $5\,\mathrm{V}$ dengan harapan mencapai $R_{\mathrm{DS(on)}}$ minimum.</p>
  </details>
  <details>
  <summary><h3>C. Tiga daerah operasi: cutoff, ohmik (linier), dan saturasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan syarat batas $V_{\mathrm{GS}}$ dan $V_{\mathrm{DS}}$ untuk masing-masing daerah operasi MOSFET daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan daerah operasi MOSFET daya dan memastikan perangkat bekerja di daerah ohmik saat menyala penuh.</p>
  <h4>Poin bahasan</h4><p>Daerah *cutoff* ($V_{\mathrm{GS}} < V_{\mathrm{GS(th)}}$), daerah ohmik/trioda ($V_{\mathrm{DS}} < V_{\mathrm{GS}}-V_{\mathrm{GS(th)}}$), dan daerah saturasi/aktif ($V_{\mathrm{DS}} \ge V_{\mathrm{GS}}-V_{\mathrm{GS(th)}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pensakelaran daya, daerah ohmik memberikan jatuh tegangan rendah ($I_D R_{\mathrm{DS(on)}}$); daerah saturasi hanya dilewati sebentar saat transisi *turn-on* dan *turn-off*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus ideal saturasi $I_D \approx g_{fs}(V_{\mathrm{GS}}-V_{\mathrm{GS(th)}})$ pada MOSFET daya efek kecepatan jenuh, sedangkan di daerah ohmik $V_{\mathrm{DS}} = I_D R_{\mathrm{DS(on)}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>MOSFET dengan $V_{\mathrm{GS}}=10\,\mathrm{V}$, $V_{\mathrm{GS(th)}}=3\,\mathrm{V}$, dan $R_{\mathrm{DS(on)}}=0{,}044\,\Omega$ mengalirkan $I_D=20\,\mathrm{A}$: $V_{\mathrm{DS}}=20\times 0{,}044=0{,}88\,\mathrm{V} < (10-3)=7\,\mathrm{V}$, jadi aman di daerah ohmik. Latihan: uji bila $V_{\mathrm{GS}}=4{,}5\,\mathrm{V}$ dan $V_{\mathrm{DS}}=2{,}0\,\mathrm{V}$ (kunci: $2{,}0 > 1{,}5\,\mathrm{V}$, berada di daerah saturasi berdaya tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bias penguat linier kelas A/AB (telah dibahas di Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep daerah saturasi dengan dataran *Miller plateau* pada Bab 7. Sumber: Baliga (2008) Bab 6.1–6.4; Infineon AN Power MOSFET Basics.</p>
  <h4>Kesalahan umum</h4><p>Tertukar istilah *saturasi* MOSFET (arus konstan, $V_{\mathrm{DS}}$ tinggi) dengan *saturasi* BJT ($V_{\mathrm{CE}}$ rendah).</p>
  </details>
  <details>
  <summary><h3>D. BJT parasit dan pencegahan latch-up</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana *short* logam antara sumur-*p* dan *source* $n^+$ menonaktifkan transistor NPN parasit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penyebab aktifnya BJT parasit pada transien $dv/dt$ tinggi dan bagaimana *avalanche ruggedness* bergantung padanya.</p>
  <h4>Poin bahasan</h4><p>Struktur NPN parasit ($n^+$ source, $p$-well basis, $n^-$ drift kolektor), resistansi penyebaran sumur-$p$ ($R_b$), serta pemicuan oleh arus kapasitif $C_{j}\,\mathrm{d}v/\mathrm{d}t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat aktif BJT parasit terjadi jika penurunan tegangan lateral di bawah *source* mencapai $I_{\mathrm{hole}} R_b \ge 0{,}7\,\mathrm{V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus lubang maksimum sebelum penyalaan parasit adalah $I_{\mathrm{peak}} \approx \frac{0{,}7}{R_b}$, dengan arus kapasitif $i_c = C_{\mathrm{db}}\frac{\mathrm{d}V_{\mathrm{DS}}}{\mathrm{d}t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika resistansi lateral efektif $R_b = 0{,}05\,\Omega$ dan arus pemulihan balik/lubang mencapai $15\,\mathrm{A}$, tegangan bias lokal mencapai $15\times 0{,}05=0{,}75\,\mathrm{V} > 0{,}7\,\mathrm{V}$ sehingga berisiko memicu kerusakan termal sekunder. Latihan: hitung $I_{\mathrm{peak}}$ bila $R_b$ diturunkan menjadi $0{,}025\,\Omega$ (kunci: $28\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tingkat kualitatif-kuantitatif dasar tanpa simulasi TCAD dua dimensi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan parameter <code>dv/dt</code> dioda tubuh (Bab 9) dan energi *avalanche* (Bab 18). Sumber: Baliga (2008) Bab 6.1–6.4; Infineon AN Power MOSFET Basics.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas rating *Peak Diode Recovery dv/dt* pada lembar data saat merancang beban jembatan.</p>
  </details>
  <details>
  <summary><h3>E. Pengemasan daya: TO-220, TO-220 Fullpak, dan TO-247</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan induktansi kaki, isolasi tab, dan ketahanan termal paket *through-hole* klasik untuk MOSFET dan IGBT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih paket mekanis yang sesuai dengan tegangan isolasi, kebutuhan *heatsink*, dan induktansi parasit pensakelaran.</p>
  <h4>Poin bahasan</h4><p>Tab drain/kolektor terbuka pada TO-220/TO-247, isolasi $2{,}5\,\mathrm{kV_{RMS}}$ pada TO-220 Fullpak (<code>IRFI540N</code>), serta jarak *creepage* untuk aplikasi tegangan tinggi $>500\,\mathrm{V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>*Creepage* adalah jarak terpendek sepanjang permukaan isolator antar-konduktor; *clearance* adalah jarak terpendek melalui udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan penurunan disipasi daya akibat isolasi internal: $P_{D,\max} = \frac{T_{J,\max}-T_C}{R_{\theta JC}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IRFI540N</code> (TO-220 Fullpak), $R_{\theta JC}=2{,}8\,^\circ\mathrm{C/W}$ sehingga dengan $T_{J,\max}=175^\circ\mathrm{C}$ dan $T_C=25^\circ\mathrm{C}$, daya maksimum $P_D = 150/2{,}8 \approx 53{,}6\,\mathrm{W}$ (datasheet mencatat $54\,\mathrm{W}$). Latihan: hitung $P_D$ jika $T_C=100^\circ\mathrm{C}$ (kunci: $26{,}8\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada paket *through-hole* standar <code>IRF540N</code>, <code>IRFP460</code>, dan <code>IKW40N120T2</code>.</p>
  <h4>Keterkaitan</h4><p>Menjadi input perhitungan pendingin (*heatsink*) pada Bab 19. Sumber: Baliga (2008) Bab 6.1–6.4; Infineon AN Power MOSFET Basics.</p>
  <h4>Kesalahan umum</h4><p>Memasang TO-220 non-isolasi pada *heatsink* bersama yang dibumikan tanpa bantalan mika/silikon dan *bushing* isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Resistansi Nyala R_DS(on) dan Kompromi Tegangan Tembus V_DSS</h2></summary>
<p><strong>Catatan:</strong> Membongkar hukum fisika mengapa MOSFET bertegangan tinggi memiliki $R_{\mathrm{DS(on)}}$ yang melesat secara eksponensial terhadap $V_{\mathrm{DSS}}$.</p>
  <details>
  <summary><h3>A. Komponen penyusun resistansi nyala total R_DS(on)</h3></summary>
  <p><strong>Catatan:</strong> Merinci kontribusi resistansi kanal, JFET, *drift*, substrat, dan kontak kaki terhadap $R_{\mathrm{DS(on)}}$ total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan komponen resistansi dominan pada MOSFET tegangan rendah ($<100\,\mathrm{V}$) versus tegangan tinggi ($>400\,\mathrm{V}$).</p>
  <h4>Poin bahasan</h4><p>Persamaan penjumlahan $R_{\mathrm{DS(on)}} = R_s + R_{\mathrm{ch}} + R_a + R_{\mathrm{JFET}} + R_{\mathrm{drift}} + R_{\mathrm{sub}}$; pergeseran dominasi dari $R_{\mathrm{ch}}$ (tegangan rendah) ke $R_{\mathrm{drift}}$ (tegangan tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\mathrm{drift}}$ adalah hambatan lapisan epitaksi *n-* tempat pembawa mayoritas (elektron) mengalir secara vertikal ke substrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk MOSFET $500\,\mathrm{V}$, kontribusi $R_{\mathrm{drift}}$ sering melampaui $90\%$ dari total $R_{\mathrm{DS(on)}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu MOSFET $500\,\mathrm{V}$ memiliki $R_{\mathrm{DS(on)}}=0{,}27\,\Omega$ dan komponen non-*drift* berjumlah $0{,}027\,\Omega$, maka $R_{\mathrm{drift}} = 0{,}243\,\Omega$ ($90\%$). Latihan: jika tebal *drift* berkurang $20\%$, estimasi $R_{\mathrm{DS(on)}}$ baru (kunci: $0{,}027 + 0{,}8\times 0{,}243 = 0{,}221\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan resistansi kontak tingkat atomik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan mengapa struktur IGBT diciptakan untuk tegangan $>600\,\mathrm{V}$ (Bab 10). Sumber: Baliga (2008) Bab 6.2 & 3.1; Erickson & Maksimović (2020) Bab 4.2.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengurangan panjang kanal saja mampu menurunkan $R_{\mathrm{DS(on)}}$ MOSFET $500\,\mathrm{V}$ secara drastis.</p>
  </details>
  <details>
  <summary><h3>B. Hukum pangkat batas silikon R_DS(on) terhadap V_DSS</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi hubungan $R_{\mathrm{DS(on)}} \cdot A \propto V_{\mathrm{DSS}}^{2{,}4\text{–}2{,}6}$ pada perangkat silikon planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi lonjakan resistansi nyala ketika rating tegangan blokir dinaikkan dari $100\,\mathrm{V}$ ke $500\,\mathrm{V}$.</p>
  <h4>Poin bahasan</h4><p>Batas unipolar silikon Baliga: kebutuhan *drift* lebih tebal sekaligus doping lebih rendah memperparah resistansi secara kuadratik-lebih ($V_{\mathrm{DSS}}^{2{,}5}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi nyala spesifik ($R_{\mathrm{on,sp}} = R_{\mathrm{DS(on)}} \times A$) menyatakan resistansi per satuan luas *die* silikon ($\mathrm{m\Omega\cdot cm^2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi praktis: $\frac{R_2}{R_1} \approx \left(\frac{V_2}{V_1}\right)^{2{,}5}$ untuk teknologi *die* dan luas area yang sebanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan $V_{\mathrm{DSS}}$ dari $100\,\mathrm{V}$ ke $500\,\mathrm{V}$ (faktor $5$) dengan luas *die* sama menaikkan $R_{\mathrm{drift}}$ sekitar $5^{2{,}5} \approx 55{,}9\times$. Dalam praktik (<code>IRF540N</code> $0{,}044\,\Omega$ ke <code>IRFP460</code> $0{,}27\,\Omega$), rasionya hanya $6{,}1\times$ karena <code>IRFP460</code> memakai paket TO-247 dengan luas *die* jauh lebih besar. Latihan: hitung rasio teoretis jika $V_{\mathrm{DSS}}$ naik dari $100\,\mathrm{V}$ ke $200\,\mathrm{V}$ (kunci: $2^{2{,}5} \approx 5{,}66\times$).</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat $2{,}4\text{–}2{,}6$ berlaku untuk MOSFET silikon konvensional unipolar; bukan superjunction atau SiC.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan perbandingan <code>IRF540N</code> (Bab 5) dan <code>IRFP460</code> (Bab 6). Sumber: Baliga (2008) Bab 6.2 & 3.1; Erickson & Maksimović (2020) Bab 4.2.2.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $R_{\mathrm{DS(on)}}$ dua MOSFET berbeda tegangan tanpa memperhitungkan ukuran *die* dan muatan gate $Q_g$.</p>
  </details>
  <details>
  <summary><h3>C. Figure of Merit (FoM): produk R_DS(on) kali Q_g</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan metrik terpadu untuk menyeimbangkan rugi konduksi dan rugi penggerak/pensakelaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan *Figure of Merit* ($\mathrm{FOM}=R_{\mathrm{DS(on)}}\times Q_g$) untuk memilih MOSFET terbaik pada frekuensi kerja tertentu.</p>
  <h4>Poin bahasan</h4><p>Memperbesar luas *die* menurunkan $R_{\mathrm{DS(on)}}$ tetapi menaikkan $C_{\mathrm{iss}}$ dan $Q_g$ secara proporsional; nilai $\mathrm{FOM}$ yang lebih kecil menandakan generasi silikon yang lebih unggul.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{FOM} = R_{\mathrm{DS(on)}}\cdot Q_g$ bersatuan $\Omega\cdot\mathrm{nC}$ (atau $\mathrm{m\Omega\cdot nC}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua kandidat pada rating tegangan setara: pilih perangkat dengan $\mathrm{FOM}$ terkecil untuk efisiensi keseluruhan terbaik, lalu sesuaikan skala luas *die* (paralel atau ukuran paket).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRFP460</code> ($R_{\mathrm{DS(on),max}}=270\,\mathrm{m\Omega}$, $Q_{g,\max}=210\,\mathrm{nC}$), $\mathrm{FOM}=270\times 210=56\,700\,\mathrm{m\Omega\cdot nC}=56{,}7\,\Omega\cdot\mathrm{nC}$. Latihan: hitung $\mathrm{FOM}$ jika kandidat modern $500\,\mathrm{V}$ memiliki $R_{\mathrm{DS(on)}}=190\,\mathrm{m\Omega}$ dan $Q_g=50\,\mathrm{nC}$ (kunci: $9\,500\,\mathrm{m\Omega\cdot nC}$, hampir $6\times$ lebih baik).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan *FOM* pemulihan balik ($R_{\mathrm{DS(on)}}\cdot Q_{rr}$) yang dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam studi kasus pemilihan komponen pada Bab 21. Sumber: Baliga (2008) Bab 6.2 & 3.1; Erickson & Maksimović (2020) Bab 4.2.2.</p>
  <h4>Kesalahan umum</h4><p>Selalu memilih MOSFET dengan $R_{\mathrm{DS(on)}}$ terendah tanpa memeriksa lonjakan $Q_g$ dan rugi switching.</p>
  </details>
  <details>
  <summary><h3>D. Dampak tegangan V_GS terhadap kurva R_DS(on)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa kurangnya tegangan gate (*under-drive*) melipatgandakan resistansi kanal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tegangan $V_{\mathrm{GS}}$ minimum yang menjamin spesifikasi $R_{\mathrm{DS(on)}}$ lembar data terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Hubungan $R_{\mathrm{ch}} \propto \frac{1}{V_{\mathrm{GS}}-V_{\mathrm{GS(th)}}}$, kondisi uji standar $V_{\mathrm{GS}}=10\,\mathrm{V}$ untuk MOSFET normal, dan margin batas kerusakan oksida gate $\pm 20\,\mathrm{V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>*Overdrive voltage* adalah selisih $V_{\mathrm{OV}} = V_{\mathrm{GS}} - V_{\mathrm{GS(th)}}$ yang mengatur kerapatan elektron dalam kanal inversi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kasar resistansi kanal: $\frac{R_{\mathrm{ch},2}}{R_{\mathrm{ch},1}} \approx \frac{V_{\mathrm{GS},1}-V_{\mathrm{GS(th)}}}{V_{\mathrm{GS},2}-V_{\mathrm{GS(th)}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{GS(th)}}=4\,\mathrm{V}$, menurunkan tegangan gate dari $10\,\mathrm{V}$ ($V_{\mathrm{OV}}=6\,\mathrm{V}$) ke $6\,\mathrm{V}$ ($V_{\mathrm{OV}}=2\,\mathrm{V}$) meningkatkan $R_{\mathrm{ch}}$ sekitar $3\times$. Untuk MOSFET tegangan rendah, hal ini hampir melipatgandakan $R_{\mathrm{DS(on)}}$ total. Latihan: hitung rasio $V_{\mathrm{OV}}$ antara $V_{\mathrm{GS}}=12\,\mathrm{V}$ dan $V_{\mathrm{GS}}=10\,\mathrm{V}$ pada $V_{\mathrm{GS(th)}}=4\,\mathrm{V}$ (kunci: $8/6=1{,}33\times$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada MOSFET gerbang oksida $\pm 20\,\mathrm{V}$ standar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perlunya UVLO pada IC penggerak gate (Bab 15–16). Sumber: Baliga (2008) Bab 6.2 & 3.1; Erickson & Maksimović (2020) Bab 4.2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan nilai $R_{\mathrm{DS(on)}}$ datasheet tercapai saat IC driver hampir memasuki UVLO ($V_{\mathrm{GS}}\approx 7\,\mathrm{V}$).</p>
  </details>
  <details>
  <summary><h3>E. Margin derating tegangan V_DSS pada sistem nyata</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas aman tegangan kerja terhadap lonjakan induktif parasit dan perubahan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan *derating* tegangan $V_{\mathrm{DSS}}$ sebesar $70\text{–}80\%$ untuk beban pensakelaran keras.</p>
  <h4>Poin bahasan</h4><p>Lonjakan tegangan $V_{\mathrm{spike}} = L_{\sigma}\frac{\mathrm{d}i}{\mathrm{d}t}$ saat *turn-off*, koefisien suhu positif tegangan tembus ($V_{\mathrm{DSS}}$ turun saat suhu dingin!), serta margin keamanan keandalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor *derating* tegangan adalah rasio $k_V = \frac{V_{\mathrm{bus,max}} + V_{\mathrm{spike}}}{V_{\mathrm{DSS}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $V_{\mathrm{DSS}} \ge \frac{V_{\mathrm{bus,max}} + V_{\mathrm{spike}}}{0{,}80}$ dan verifikasi $V_{\mathrm{(BR)DSS}}(T_{\min}) = V_{\mathrm{(BR)DSS}}(25^\circ\mathrm{C}) + \alpha_V(T_{\min}-25)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bus DC $325\,\mathrm{V}$ (penyearah $230\,\mathrm{V_{AC}}$) dengan lonjakan parasit $60\,\mathrm{V}$ menghasilkan puncak $385\,\mathrm{V}$. Dengan target *derating* $80\%$, $V_{\mathrm{DSS}} \ge 385/0{,}8 = 481{,}25\,\mathrm{V}$, sehingga dipilih MOSFET $500\,\mathrm{V}$ seperti <code>IRFP460</code>. Latihan: hitung puncak maksimum aman untuk <code>IRF540N</code> ($100\,\mathrm{V}$) pada *derating* $75\%$ (kunci: $75\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian *snubber* RCD secara rinci (fokus pada batas komponen).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan evaluasi tegangan tembus <code>IRF540N</code> (Bab 5) dan *avalanche* (Bab 18). Sumber: Baliga (2008) Bab 6.2 & 3.1; Erickson & Maksimović (2020) Bab 4.2.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai MOSFET $100\,\mathrm{V}$ pada rel $80\,\mathrm{V}$ tanpa menghitung lonjakan $L_\sigma \mathrm{d}i/\mathrm{d}t$ dan penurunan $V_{\mathrm{DSS}}$ di suhu dingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengaruh Suhu Junction pada R_DS(on) dan Kestabilan Termal</h2></summary>
<p><strong>Catatan:</strong> Menganalisis mengapa resistansi nyala MOSFET berlipat ganda saat panas serta implikasinya pada paralelisasi dan *thermal runaway*.</p>
  <details>
  <summary><h3>A. Koefisien suhu positif R_DS(on) dan mobilitas elektron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sebab fisik hambatan silikon meningkat ketika suhu kristal naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan penurunan mobilitas pembawa mayoritas terhadap kenaikan $R_{\mathrm{DS(on)}}$ seiring naiknya suhu $T_J$.</p>
  <h4>Poin bahasan</h4><p>Hamburan kisi (*phonon scattering*) menurunkan mobilitas elektron $\mu_n \propto T^{-m}$ ($m \approx 2{,}0\text{–}2{,}5$), melampaui efek penurunan tipis $V_{\mathrm{GS(th)}}$ pada arus tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor normalisasi suhu $k_T = \frac{R_{\mathrm{DS(on)}}(T_J)}{R_{\mathrm{DS(on)}}(25^\circ\mathrm{C})}$ umumnya bernilai $1{,}8\text{–}2{,}5$ pada $T_J=125\text{–}150^\circ\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi praktis untuk kalkulasi awal: $R_{\mathrm{DS(on)}}(T_J) \approx R_{\mathrm{DS(on)}}(25^\circ\mathrm{C})\left(\frac{T_J + 273}{298}\right)^{2{,}2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IRF540N</code> ($R_{\mathrm{DS(on)}}=0{,}044\,\Omega$ @ $25^\circ\mathrm{C}$), jika $T_J=125^\circ\mathrm{C}$, faktor pangkat memberi $(398/298)^{2{,}2} \approx 1{,}89$, sehingga $R_{\mathrm{DS(on)}} \approx 0{,}083\,\Omega$. Latihan: estimasi pada $T_J=150^\circ\mathrm{C}$ (kunci: $(423/298)^{2{,}2}\approx 2{,}16 \Rightarrow 0{,}095\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat adalah estimasi awal; desain akhir wajib membaca kurva *Normalized On-Resistance vs. Junction Temperature* di datasheet.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan iteratif termal-elektrik pada Subbab 4.C dan Bab 19. Sumber: Datasheet IRF540N (Infineon) & IRFP460 (Vishay); Baliga (2008) Bab 6.5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi konduksi desain panas menggunakan nilai $R_{\mathrm{DS(on)}}$ pada $T_J=25^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Titik nol koefisien suhu (ZTC) pada kurva transfer</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi arus batas antara daerah arus rendah (koefisien suhu negatif) dan arus tinggi (koefisien suhu positif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi titik *Zero Temperature Coefficient* (ZTC) pada kurva $I_D$ vs $V_{\mathrm{GS}}$ untuk menilai keamanan operasi.</p>
  <h4>Poin bahasan</h4><p>Interaksi antara penurunan $V_{\mathrm{GS(th)}}$ (memperbesar arus) dan penurunan mobilitas (memperkecil arus) menghasilkan titik perpotongan suhu tetap (*ZTC*).</p>
  <h4>Definisi &amp; notasi</h4><p>ZTC adalah titik $(V_{\mathrm{GS,ZTC}}, I_{D,\mathrm{ZTC}})$ di mana kurva transfer pada $25^\circ\mathrm{C}$ dan $125^\circ\mathrm{C}$ berpotongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk operasi pensakelaran penuh ($V_{\mathrm{GS}} \gg V_{\mathrm{GS,ZTC}}$), MOSFET stabil secara termal; di bawah $V_{\mathrm{GS,ZTC}}$, *hot-spot* dapat memicu *thermal runaway*.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu MOSFET memiliki $V_{\mathrm{GS,ZTC}}=5{,}5\,\mathrm{V}$ dan $I_{D,\mathrm{ZTC}}=12\,\mathrm{A}$, pengoperasian sebagai sakelar penuh di $V_{\mathrm{GS}}=10\,\mathrm{V}$ berada jauh di wilayah stabil termal positif. Latihan: evaluasilah risiko jika MOSFET dipakai di mode linier $V_{\mathrm{GS}}=4{,}2\,\mathrm{V}$ (kunci: berisiko *thermal runaway* karena koefisien suhu arus positif terhadap panas).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada keamanan pensakelaran dan batas *SOA* DC.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan *Spirito effect* pada SOA tegangan tinggi (Bab 18). Sumber: Datasheet IRF540N (Infineon) & IRFP460 (Vishay); Baliga (2008) Bab 6.5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan MOSFET selalu kebal terhadap *thermal runaway* pada seluruh nilai $V_{\mathrm{GS}}$.</p>
  </details>
  <details>
  <summary><h3>C. Iterasi kopling elektro-termal untuk suhu junction stabil</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode perhitungan ulang hingga daya rugi dan suhu junction mencapai titik konvergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan iterasi numerik $R_{\mathrm{DS(on)}}(T_J) \rightarrow P_{\mathrm{cond}} \rightarrow T_J$ hingga konvergen atau mendeteksi ketidakstabilan termal.</p>
  <h4>Poin bahasan</h4><p>Umpan balik positif antara $P_{\mathrm{cond}} = I_{\mathrm{rms}}^2 R_{\mathrm{DS(on)}}(T_J)$ dan $T_J = T_A + R_{\theta JA} P_{\mathrm{total}}$ dapat divergen jika pendinginan tidak memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi tercapai bila perubahan $|T_J^{(k+1)} - T_J^{(k)}| < 1^\circ\mathrm{C}$ di bawah $T_{J,\max}$; divergensi menandakan *thermal runaway*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah $k$: hitung $R_k = R_{25}(1 + \alpha (T_k-25))$ atau hukum pangkat, lalu $P_k = I_{\mathrm{rms}}^2 R_k + P_{\mathrm{sw}}$, kemudian $T_{k+1} = T_A + R_{\theta JA} P_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $I_{\mathrm{rms}}=10\,\mathrm{A}$, $R_{25}=0{,}044\,\Omega$, $P_{\mathrm{sw}}=1\,\mathrm{W}$, $T_A=40^\circ\mathrm{C}$, $R_{\theta JA}=5^\circ\mathrm{C/W}$, model linier $\alpha=0{,}008/^\circ\mathrm{C}$. Iterasi 0 ($T_0=40^\circ\mathrm{C}$): $R_0=0{,}0493\,\Omega, P_0=5{,}93\,\mathrm{W}, T_1=69{,}6^\circ\mathrm{C}$. Solusi eksak: $T_J = \frac{40 + 5(100\times 0{,}044(1-0{,}2) + 1)}{1 - 5\times 100\times 0{,}044\times 0{,}008} = \frac{62{,}6}{0{,}824} = 76{,}0^\circ\mathrm{C}$. Latihan: uji jika $R_{\theta JA}$ memburuk menjadi $10^\circ\mathrm{C/W}$ (kunci: penyebut $0{,}648$, $T_J \approx 131{,}5^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $P_{\mathrm{sw}}$ konstan terhadap suhu sebagai pendekatan tingkat pertama.</p>
  <h4>Keterkaitan</h4><p>Akan digabungkan dengan perhitungan *heatsink* pada Bab 19. Sumber: Datasheet IRF540N (Infineon) & IRFP460 (Vishay); Baliga (2008) Bab 6.5.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada langkah iterasi 0 tanpa memperbarui nilai $R_{\mathrm{DS(on)}}$ untuk suhu operasi akhir.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan arus otomatis pada paralelisasi MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pembagian arus DC berkat koefisien suhu positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa efektif kenaikan suhu menyeimbangkan selisih awal $R_{\mathrm{DS(on)}}$ antar-MOSFET paralel.</p>
  <h4>Poin bahasan</h4><p>Perangkat dengan $R_{\mathrm{DS(on)}}$ lebih rendah menarik arus lebih besar, memanas lebih cepat, lalu resistansinya naik mendekati pasangannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakseimbangan arus awal adalah rasio $\Delta I / I_{\mathrm{avg}}$ akibat toleransi pabrikasi $R_{\mathrm{DS(on)}}$ dan tata letak PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua MOSFET paralel pada suhu seragam: $I_1 = I_{\mathrm{tot}} \frac{R_2}{R_1+R_2}$ dan $I_2 = I_{\mathrm{tot}} \frac{R_1}{R_1+R_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua MOSFET paralel membawa total $20\,\mathrm{A}$ dengan $R_1=40\,\mathrm{m\Omega}$ dan $R_2=48\,\mathrm{m\Omega}$: $I_1 = 20\times 48/88 = 10{,}91\,\mathrm{A}$ dan $I_2 = 9{,}09\,\mathrm{A}$ ($P_1=4{,}76\,\mathrm{W}$ vs $P_2=3{,}97\,\mathrm{W}$). Latihan: jika panas membuat $R_1$ naik ke $45\,\mathrm{m\Omega}$ sementara $R_2=48\,\mathrm{m\Omega}$, hitung $I_1$ (kunci: $10{,}32\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis keseimbangan arus statis (DC); keseimbangan transien dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar Bab 20 mengenai paralelisasi MOSFET dan IGBT. Sumber: Datasheet IRF540N (Infineon) & IRFP460 (Vishay); Baliga (2008) Bab 6.5.</p>
  <h4>Kesalahan umum</h4><p>Memparalelkan dua MOSFET tanpa memasangnya pada *heatsink* yang sama sehingga salah satu tetap terlalu panas.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien suhu tegangan tembus V_(BR)DSS</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti perilaku penting bahwa batas tegangan tembus silikon turun saat suhu lingkungan menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan tembus nyata MOSFET pada suhu operasi dingin (mis. $-20^\circ\mathrm{C}$ atau $-40^\circ\mathrm{C}$).</p>
  <h4>Poin bahasan</h4><p>Pada suhu tinggi energi kinetik elektron lebih cepat hilang akibat tumbukan kisi sehingga perlu medan listrik lebih tinggi untuk *avalanche*; sebaliknya pada suhu dingin tegangan tembus menurun.</p>
  <h4>Definisi &amp; notasi</h4><p>Datasheet <code>IRFI540N</code>/<code>IRF540N</code> mencantumkan *Breakdown Voltage Temp. Coefficient* sebesar $+0{,}11\,\mathrm{V}/^\circ\mathrm{C}$ terhadap referensi $25^\circ\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{(BR)DSS}}(T_J) = V_{\mathrm{(BR)DSS}}(25^\circ\mathrm{C}) + k_{\mathrm{BV}}(T_J - 25)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRF540N</code> ($100\,\mathrm{V}$ min @ $25^\circ\mathrm{C}$, $k_{\mathrm{BV}}=0{,}11\,\mathrm{V}/^\circ\mathrm{C}$), pada $T_J=-40^\circ\mathrm{C}$ tegangan tembus turun menjadi $100 + 0{,}11(-65) = 92{,}85\,\mathrm{V}$. Latihan: hitung pada $T_J=125^\circ\mathrm{C}$ (kunci: $111\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Koefisien linier berlaku untuk perangkat silikon berkelas $100\text{–}600\,\mathrm{V}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis *derating* tegangan pada Bab 3.E. Sumber: Datasheet IRF540N (Infineon) & IRFP460 (Vishay); Baliga (2008) Bab 6.5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji lonjakan tegangan *turn-off* di laboratorium bersuhu ruang panas tanpa menyisakan margin untuk *cold start*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Profil Perangkat IRF540N (100 V): Analisis Lembar Data dan Parameter Kunci</h2></summary>
<p><strong>Catatan:</strong> Membedah secara konkret satu komponen klasik tegangan menengah untuk menghubungkan teori dengan angka datasheet resmi Infineon.</p>
  <details>
  <summary><h3>A. Spesifikasi statis utama IRF540N dan IRFI540N</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan versi TO-220 standar (<code>IRF540N</code>) dan versi terisolasi Fullpak (<code>IRFI540N</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rating $V_{\mathrm{DSS}}$, $R_{\mathrm{DS(on)}}$, $I_D$, dan $P_D$ antara <code>IRF540N</code> dan <code>IRFI540N</code>.</p>
  <h4>Poin bahasan</h4><p><code>IRF540N</code>: $100\,\mathrm{V}$, $R_{\mathrm{DS(on),max}}=44\,\mathrm{m\Omega}$, $I_D=33\,\mathrm{A}$ @ $25^\circ\mathrm{C}$. <code>IRFI540N</code>: $100\,\mathrm{V}$, $R_{\mathrm{DS(on)}}=52\,\mathrm{m\Omega}$, $I_D=20\,\mathrm{A}$ @ $25^\circ\mathrm{C}$, isolasi $2{,}5\,\mathrm{kV_{RMS}}$, $P_D=54\,\mathrm{W}$, $R_{\theta JC}=2{,}8^\circ\mathrm{C/W}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan resistansi paket Fullpak berasal dari *lead-frame* dan pembatasan arus termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi konduksi puncak pada $I_D=15\,\mathrm{A}$ ($25^\circ\mathrm{C}$): $P = I_D^2 R_{\mathrm{DS(on)}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_D=15\,\mathrm{A}$ ($D=1$), <code>IRF540N</code> membuang $225\times 0{,}044=9{,}9\,\mathrm{W}$, sedangkan <code>IRFI540N</code> membuang $225\times 0{,}052=11{,}7\,\mathrm{W}$. Latihan: hitung selisih kenaikan suhu junction terhadap kasus pada <code>IRFI540N</code> untuk daya $11{,}7\,\mathrm{W}$ (kunci: $11{,}7\times 2{,}8 = 32{,}8^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4><p>Data merujuk pada lembar data resmi Infineon <code>IRF540NPbF</code> dan <code>IRFI540NPbF</code>.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan awal sebelum dibandingkan dengan <code>IRFP460</code> (Bab 6). Sumber: Datasheet IRF540NPbF & IRFI540NPbF (Infineon Technologies).</p>
  <h4>Kesalahan umum</h4><p>Menukar langsung <code>IRF540N</code> dengan <code>IRFI540N</code> tanpa mengecek kenaikan $R_{\theta JC}$ dan penurunan $I_D$ kontinyu ($33\,\mathrm{A}$ menjadi $20\,\mathrm{A}$).</p>
  </details>
  <details>
  <summary><h3>B. Parameter dinamis switching IRF540N</h3></summary>
  <p><strong>Catatan:</strong> Membaca waktu naik $t_r$ dan tunda padam $t_{d(\mathrm{off})}$ pada kondisi uji $I_D=16\,\mathrm{A}, R_G=5{,}1\,\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak waktu transisi dari datasheet <code>IRF540N</code> dan mengonversinya menjadi estimasi awal energi pensakelaran.</p>
  <h4>Poin bahasan</h4><p>Datasheet Infineon <code>IRF540N</code> melaporkan $t_r=35\,\mathrm{ns}$ dan $t_{d(\mathrm{off})}=39\,\mathrm{ns}$ pada kondisi uji resistif ($I_D=16\,\mathrm{A}, R_G=5{,}1\,\Omega$). Perbedaan mendasar kondisi uji resistif versus beban induktif terjepit.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_r$ adalah waktu arus/tegangan berubah dari $10\%$ ke $90\%$ selama *turn-on*; $t_{d(\mathrm{off})}$ adalah tunda sejak $V_{\mathrm{GS}}$ turun hingga tegangan $V_{\mathrm{DS}}$ mulai naik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan kasar beban resistif, $t_{\mathrm{eff}} \approx t_r$ atau $t_f$, sehingga energi transisi segitiga $\approx \frac{1}{2} V_{\mathrm{DD}} I_D t_r$ (perhatikan beban induktif nyata lebih besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_{\mathrm{DD}}=50\,\mathrm{V}$, $I_D=16\,\mathrm{A}$, dan $t_r=35\,\mathrm{ns}$, estimasi awal $E_{\mathrm{on,tri}} = 0{,}5\times 50\times 16\times 35\times 10^{-9} = 14\,\mathrm{\mu J}$. Pada $f_s=50\,\mathrm{kHz}$, daya transisi *turn-on* sekitar $0{,}70\,\mathrm{W}$. Latihan: hitung jika $f_s=100\,\mathrm{kHz}$ (kunci: $1{,}4\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencampuradukkan uji resistif lembar data dengan uji *double-pulse* induktif tanpa koreksi.</p>
  <h4>Keterkaitan</h4><p>Akan diperluas dengan model beban induktif terjepit pada Bab 14. Sumber: Datasheet IRF540NPbF & IRFI540NPbF (Infineon Technologies).</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi pensakelaran beban motor/induktor hanya memakai waktu $t_r$ uji beban resistif tanpa memperhitungkan *Miller plateau* dan $Q_{rr}$.</p>
  </details>
  <details>
  <summary><h3>C. Dioda tubuh dan batas avalanche IRF540N/IRFI540N</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa angka $V_{\mathrm{SD}}$, $E_{\mathrm{AS}}$, $I_{\mathrm{AR}}$, dan $E_{\mathrm{AR}}$ resmi dari lembar data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketahanan energi *avalanche* tunggal maupun berulang pada keluarga <code>IRF540N</code>.</p>
  <h4>Poin bahasan</h4><p>$E_{\mathrm{AS}}=300\,\mathrm{mJ}$ (pulsa tunggal terbatas termal), $I_{\mathrm{AR}}=16\,\mathrm{A}$, $E_{\mathrm{AR}}=5{,}4\,\mathrm{mJ}$ (berulang), serta $V_{\mathrm{SD}} \le 1{,}3\,\mathrm{V}$ pada $I_S=11\,\mathrm{A}, V_{\mathrm{GS}}=0\,\mathrm{V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\mathrm{AS}}$ adalah energi maksimum yang boleh diserap MOSFET dalam satu kejadian tembus *avalanche* tanpa merusak *die*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi induktansi tanpa *snubber*: $E = \frac{1}{2} L I_{\mathrm{AR}}^2 \frac{V_{\mathrm{(BR)DSS}}}{V_{\mathrm{(BR)DSS}} - V_{\mathrm{DD}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_{\mathrm{AR}}=16\,\mathrm{A}$ dan $V_{\mathrm{DD}}=50\,\mathrm{V}$ ($V_{\mathrm{(BR)DSS}}\approx 100\,\mathrm{V}$), batas induktansi tunggal untuk $E_{\mathrm{AS}}=300\,\mathrm{mJ}$ adalah $L \le \frac{2\times 0{,}3}{16^2\times (100/50)} = \frac{0{,}6}{512} = 1{,}17\,\mathrm{mH}$. Latihan: hitung $L$ jika $V_{\mathrm{DD}}=25\,\mathrm{V}$ (kunci: $1{,}76\,\mathrm{mH}$).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi batas *avalanche* tunggal bukan pembenaran mengoperasikan MOSFET dalam mode *avalanche* kontinyu.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi angka bagi analisis SOA dan *avalanche* di Bab 18. Sumber: Datasheet IRF540NPbF & IRFI540NPbF (Infineon Technologies).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan energi *avalanche* berulang terhadap angka $E_{\mathrm{AS}}$ tunggal ($300\,\mathrm{mJ}$), bukan $E_{\mathrm{AR}}$ ($5{,}4\,\mathrm{mJ}$).</p>
  </details>
  <details>
  <summary><h3>D. Batas arus pulsa I_DM dan penurunan daya linier</h3></summary>
  <p><strong>Catatan:</strong> Membaca faktor *Linear Derating Factor* dan batas arus pulsa <code>IRFI540N</code>/<code>IRF540N</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas daya maksimum $P_D$ yang diizinkan pada suhu kasus $T_C$ sembarang.</p>
  <h4>Poin bahasan</h4><p>Pada <code>IRFI540N</code>, $I_{\mathrm{DM}}=110\,\mathrm{A}$ (dibatasi lebar pulsa), $T_{J,\max}=175^\circ\mathrm{C}$, dan daya turun linier dari $54\,\mathrm{W}$ (@ $25^\circ\mathrm{C}$) menuju $0\,\mathrm{W}$ (@ $175^\circ\mathrm{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>*Linear derating factor* adalah kemiringan penurunan daya terhadap suhu kasus: $k_D = \frac{P_D(25^\circ\mathrm{C})}{T_{J,\max}-25}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{D,\max}(T_C) = P_D(25^\circ\mathrm{C}) - k_D(T_C - 25)$ untuk $T_C \ge 25^\circ\mathrm{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRFI540N</code>: $k_D = 54 / (175-25) = 0{,}36\,\mathrm{W}/^\circ\mathrm{C}$. Pada suhu kasus $T_C=95^\circ\mathrm{C}$, $P_{D,\max} = 54 - 0{,}36\times 70 = 28{,}8\,\mathrm{W}$. Latihan: hitung pada $T_C=125^\circ\mathrm{C}$ (kunci: $18{,}0\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan batas arus kaki paket atau kelelahan sambungan *wire-bond*.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan desain *heatsink* pada Bab 19. Sumber: Datasheet IRF540NPbF & IRFI540NPbF (Infineon Technologies).</p>
  <h4>Kesalahan umum</h4><p>Memakai arus pulsa $I_{\mathrm{DM}}=110\,\mathrm{A}$ untuk pulsa lebar puluhan milidetik tanpa memeriksa kurva *Transient Thermal Impedance*.</p>
  </details>
  <details>
  <summary><h3>E. Rentang aplikasi ideal IRF540N</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar kecocokan penggunaan dan kapan harus beralih ke MOSFET lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan secara tepat apakah <code>IRF540N</code> cocok untuk suatu aplikasi tegangan $12\text{–}60\,\mathrm{V}$.</p>
  <h4>Poin bahasan</h4><p>Ideal untuk sakelar beban $24\text{–}48\,\mathrm{V}$, *H-bridge* motor DC kecepatan rendah-menengah, dan penguat kelas D berdaya sedang; kurang optimal dibanding MOSFET *trench* modern $2\text{–}10\,\mathrm{m\Omega}$ untuk arus $>25\,\mathrm{A}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelayakan komponen ditentukan oleh rasio rugi daya terhadap batas disipasi termal dan biaya pendingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah $P_{\mathrm{cond}} + P_{\mathrm{sw}} \le 0{,}5\,P_{D,\max}(T_C)$ untuk menjaga margin keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor DC $24\,\mathrm{V}, 10\,\mathrm{A}$ ($D=0{,}8$), <code>IRF540N</code> pada $T_J=100^\circ\mathrm{C}$ ($R\approx 0{,}072\,\Omega$) membuang $P_{\mathrm{cond}}=100\times 0{,}072\times 0{,}8=5{,}76\,\mathrm{W}$ (perlu *heatsink* kecil). Latihan: hitung $P_{\mathrm{cond}}$ bila diganti MOSFET modern $R_{100}=0{,}010\,\Omega$ (kunci: $0{,}80\,\mathrm{W}$, bisa tanpa *heatsink* besar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan merek atau ketersediaan rantai pasok.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding klasik dalam studi kasus Bab 21. Sumber: Datasheet IRF540NPbF & IRFI540NPbF (Infineon Technologies).</p>
  <h4>Kesalahan umum</h4><p>Memilih <code>IRF540N</code> hanya karena populer tanpa memperhitungkan bahwa rugi $5{,}76\,\mathrm{W}$ menuntut *heatsink* aluminium tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Profil Perangkat IRFP460 (500 V): Analisis Tegangan Tinggi dan Muatan Gate</h2></summary>
<p><strong>Catatan:</strong> Menganalisis karakteristik MOSFET daya tegangan tinggi klasik dalam paket TO-247AC serta konsekuensi muatan gate $210\,\mathrm{nC}$.</p>
  <details>
  <summary><h3>A. Spesifikasi statis dan batas termal IRFP460</h3></summary>
  <p><strong>Catatan:</strong> Menelaah angka resmi Vishay/IR: $500\,\mathrm{V}, 0{,}27\,\Omega, 20\,\mathrm{A}, 280\,\mathrm{W}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak dan memverifikasi hubungan antara arus, resistansi, dan daya maksimum <code>IRFP460</code>.</p>
  <h4>Poin bahasan</h4><p>$V_{\mathrm{DSS}}=500\,\mathrm{V}$, $R_{\mathrm{DS(on),max}}=0{,}27\,\Omega$ (@ $12\,\mathrm{A}, V_{\mathrm{GS}}=10\,\mathrm{V}$), $I_D=20\,\mathrm{A}$ (@ $T_C=25^\circ\mathrm{C}$), $P_D=280\,\mathrm{W}$ (@ $T_C=25^\circ\mathrm{C}$), $T_{J,\max}=150^\circ\mathrm{C}$, paket TO-247AC.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas daya $280\,\mathrm{W}$ tercapai hanya jika suhu kasus dijaga tepat $25^\circ\mathrm{C}$ (pendinginan ideal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi resistansi termal *junction-to-case* dari batas daya: $R_{\theta JC} = \frac{T_{J,\max}-25}{P_D(25^\circ\mathrm{C})}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRFP460</code>: $R_{\theta JC} \approx \frac{150-25}{280} = 0{,}446\,^\circ\mathrm{C/W}$ (sekitar $0{,}45\,^\circ\mathrm{C/W}$). Latihan: hitung $P_{D,\max}$ jika suhu kasus nyata mencapai $T_C=85^\circ\mathrm{C}$ (kunci: $(150-85)/0{,}446 \approx 145{,}7\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Merujuk datasheet <code>IRFP460</code> / <code>IRFP460PBF</code> / <code>IRFP460A</code> (generasi planar 500 V).</p>
  <h4>Keterkaitan</h4><p>Bandingkan $T_{J,\max}=150^\circ\mathrm{C}$ <code>IRFP460</code> dengan $175^\circ\mathrm{C}$ <code>IRF540N</code> (Bab 5) dan <code>IKW40N120T2</code> (Bab 11). Sumber: Datasheet IRFP460 / IRFP460A (Vishay Siliconix / International Rectifier).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $T_{J,\max}=175^\circ\mathrm{C}$ secara seragam untuk semua MOSFET padahal <code>IRFP460</code> dibatasi $150^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Dampak muatan gate total Q_g = 210 nC pada driver</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus puncak driver dan daya penggerak untuk <code>IRFP460</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pengisian gate minimum dan daya disipasi IC penggerak saat mengemudikan <code>IRFP460</code>.</p>
  <h4>Poin bahasan</h4><p>$Q_{g,\max}=210\,\mathrm{nC}$ (@ $V_{\mathrm{GS}}=10\,\mathrm{V}$), $C_{\mathrm{iss},\max}=4200\,\mathrm{pF}$ (@ $25\,\mathrm{V}$), $V_{\mathrm{GS(th)},\max}=4\,\mathrm{V}$, $V_{\mathrm{GS},\max}=\pm 20\,\mathrm{V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rata-rata transisi gate ditentukan oleh $I_G = \frac{Q_g}{t_{\mathrm{sw,g}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya penggerak: $P_{\mathrm{drv}} = Q_g V_{\mathrm{drv}} f_s$. Untuk mengisi $Q_g$ dalam waktu $t$, dibutuhkan arus konstan $I_G = Q_g / t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyalakan <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}$) dalam $100\,\mathrm{ns}$, diperlukan arus gate rata-rata $I_G = 210\,\mathrm{nC}/100\,\mathrm{ns} = 2{,}1\,\mathrm{A}$. Pada $V_{\mathrm{drv}}=12\,\mathrm{V}$ dan $f_s=50\,\mathrm{kHz}$, daya driver $P_{\mathrm{drv}} = 210\times 10^{-9}\times 12\times 50\times 10^3 = 0{,}126\,\mathrm{W}$ per MOSFET. Latihan: hitung $t$ jika driver hanya sanggup memasok $0{,}5\,\mathrm{A}$ (kunci: $420\,\mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan arus rata-rata persegi; kurva pengisian RC eksponensial dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kecocokan <code>IRFP460</code> dengan IC driver $\pm 2\,\mathrm{A}$ seperti <code>IR2110</code> (Bab 16). Sumber: Datasheet IRFP460 / IRFP460A (Vishay Siliconix / International Rectifier).</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan <code>IRFP460</code> langsung dari pin mikrokontroler ($20\,\mathrm{mA}$) sehingga waktu transisi membengkak menjadi $>10\,\mathrm{\mu s}$.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi rugi konduksi IRFP460 pada arus bus tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa resistansi $0{,}27\,\Omega$ cepat membatasi arus RMS pada suhu panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas arus praktis <code>IRFP460</code> pada bus DC $325\,\mathrm{V}$ sebelum rugi konduksi melampaui anggaran termal.</p>
  <h4>Poin bahasan</h4><p>Jika $R_{\mathrm{DS(on)}}$ berlipat dua menjadi $\approx 0{,}54\,\Omega$ pada suhu panas ($T_J\approx 125^\circ\mathrm{C}$), rugi konduksi melonjak tajam pada arus $10\text{–}15\,\mathrm{A}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus RMS efektif menentukan rugi konduksi: $P_{\mathrm{cond}} = I_{\mathrm{rms}}^2 R_{\mathrm{DS(on)}}(T_J)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus RMS untuk anggaran rugi konduksi $P_{\mathrm{budget}}$ adalah $I_{\mathrm{rms}} = \sqrt{\frac{P_{\mathrm{budget}}}{R_{\mathrm{DS(on)}}(T_J)}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $R_{125}=0{,}54\,\Omega$, pada $I_{\mathrm{rms}}=8\,\mathrm{A}$ rugi konduksi mencapai $64\times 0{,}54 = 34{,}56\,\mathrm{W}$; pada $I_{\mathrm{rms}}=12\,\mathrm{A}$ melonjak menjadi $144\times 0{,}54 = 77{,}76\,\mathrm{W}$. Latihan: hitung $I_{\mathrm{rms}}$ maksimum jika anggaran rugi konduksi dibatasi $25\,\mathrm{W}$ (kunci: $\sqrt{25/0{,}54}\approx 6{,}80\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Belum menambahkan rugi pensakelaran dan $P_{\mathrm{gate}}$ ke anggaran termal total.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu peralihan ke IGBT pada arus besar dan tegangan tinggi (Bab 10–12). Sumber: Datasheet IRFP460 / IRFP460A (Vishay Siliconix / International Rectifier).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan <code>IRFP460</code> pada $I_{\mathrm{rms}}=18\,\mathrm{A}$ karena melihat angka $I_D=20\,\mathrm{A}$ di judul datasheet.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi input 4200 pF dan dampak layout gate</h3></summary>
  <p><strong>Catatan:</strong> Meninjau resonansi LC parasit antara $C_{\mathrm{iss}}$ besar dan induktansi jejak PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi resonansi loop gate dan batas induktansi jejak PCB untuk mencegah *ringing*.</p>
  <h4>Poin bahasan</h4><p>Jejak PCB gate memiliki induktansi sekitar $1\,\mathrm{nH/mm}$; resonansi dengan $C_{\mathrm{iss}}=4200\,\mathrm{pF}$ dapat melampaui rating $V_{\mathrm{GS,max}}=\pm 20\,\mathrm{V}$ jika tidak diredam resistor gate $R_G$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor redaman seri rangkaian $RLC$ gate: $\zeta = \frac{R_G}{2}\sqrt{\frac{C_{\mathrm{iss}}}{L_g}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi resonansi $f_0 = \frac{1}{2\pi\sqrt{L_g C_{\mathrm{iss}}}}$; syarat redaman kritis $\zeta = 1 \Rightarrow R_{G,\mathrm{crit}} = 2\sqrt{\frac{L_g}{C_{\mathrm{iss}}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $L_g=20\,\mathrm{nH}$ dan $C_{\mathrm{iss}}=4200\,\mathrm{pF}$, $f_0 = \frac{1}{2\pi\sqrt{20\times 10^{-9}\times 4{,}2\times 10^{-9}}} \approx 17{,}37\,\mathrm{MHz}$ dan $R_{G,\mathrm{crit}} = 2\sqrt{20/4{,}2} \approx 4{,}36\,\Omega$. Latihan: hitung $R_{G,\mathrm{crit}}$ jika $L_g$ memanjang ke $80\,\mathrm{nH}$ (kunci: $8{,}73\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan model linier tanpa memperhitungkan variasi nonlinier $C_{\mathrm{gs}}$ dan $C_{\mathrm{gd}}$ terhadap $V_{\mathrm{DS}}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung Bab 17 (pemilihan resistor gate $R_G$). Sumber: Datasheet IRFP460 / IRFP460A (Vishay Siliconix / International Rectifier).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan IC gate driver ke <code>IRFP460</code> melalui kabel panjang tanpa $R_G$ seri di dekat pin gate.</p>
  </details>
  <details>
  <summary><h3>E. Transisi IRFP460 ke MOSFET generasi IRFP460N dan superjunction</h3></summary>
  <p><strong>Catatan:</strong> Memahami evolusi teknologi planar klasik menuju teknologi generasi baru tanpa keluar dari cakupan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang peningkatan efisiensi bila mengganti <code>IRFP460</code> klasik dengan varian <code>IRFP460N</code> ($0{,}24\,\Omega$) atau MOSFET superjunction.</p>
  <h4>Poin bahasan</h4><p>Penurunan $R_{\mathrm{DS(on)}}$ dari $0{,}27\,\Omega$ (<code>IRFP460</code>) ke $0{,}24\,\Omega$ (<code>IRFP460N</code>), serta pengurangan drastis $Q_g$ pada generasi superjunction yang mengubah titik silang terhadap IGBT.</p>
  <h4>Definisi &amp; notasi</h4><p>Teknologi *superjunction* menggunakan kolom *p/n* bergantian di lapisan *drift* untuk melampaui batas pangkat unipolar $V_{\mathrm{DSS}}^{2{,}5}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase penurunan rugi konduksi: $\Delta P_{\mathrm{cond}}\% = \frac{R_{\mathrm{lama}}-R_{\mathrm{baru}}}{R_{\mathrm{lama}}}\times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Beralih dari <code>IRFP460</code> ($0{,}27\,\Omega$) ke <code>IRFP460N</code> ($0{,}24\,\Omega$) memangkas rugi konduksi sebesar $(0{,}27-0{,}24)/0{,}27 \approx 11{,}1\%$. Latihan: hitung penghematan jika beralih ke perangkat $500\,\mathrm{V}$ sebesar $0{,}09\,\Omega$ (kunci: $66{,}7\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain proses litografi *superjunction*.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan perspektif pilihan komponen pada Bab 12. Sumber: Datasheet IRFP460 / IRFP460A (Vishay Siliconix / International Rectifier).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perilaku dioda tubuh *superjunction* (terkadang $Q_{rr}$ lebih tajam) dengan MOSFET planar tanpa mengecek datasheet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kapasitansi Parasit MOSFET (C_iss, C_oss, C_rss) dan Kurva Muatan Gate Q_g</h2></summary>
<p><strong>Catatan:</strong> Membongkar hubungan antara kapasitansi antarterminal, efek Miller, dan mengapa muatan gate $Q_g$ lebih akurat daripada $C_{\mathrm{iss}}$.</p>
  <details>
  <summary><h3>A. Konversi kapasitansi datasheet ke kapasitansi fisik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan relasi aljabar eksak antara ($C_{\mathrm{iss}}, C_{\mathrm{oss}}, C_{\mathrm{rss}}$) dan ($C_{\mathrm{gs}}, C_{\mathrm{gd}}, C_{\mathrm{ds}}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $C_{\mathrm{gs}}$, $C_{\mathrm{gd}}$, dan $C_{\mathrm{ds}}$ dari tiga angka kapasitansi standar datasheet.</p>
  <h4>Poin bahasan</h4><p>Relasi definisi pengukuran impedansi kecil ($V_{\mathrm{DS}}=25\,\mathrm{V}, f=1\,\mathrm{MHz}$): $C_{\mathrm{iss}}=C_{\mathrm{gs}}+C_{\mathrm{gd}}$, $C_{\mathrm{oss}}=C_{\mathrm{ds}}+C_{\mathrm{gd}}$, dan $C_{\mathrm{rss}}=C_{\mathrm{gd}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\mathrm{rss}}$ (*reverse transfer capacitance*) identik dengan kapasitansi umpan balik *Miller* $C_{\mathrm{gd}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_{\mathrm{gd}} = C_{\mathrm{rss}}$, $C_{\mathrm{gs}} = C_{\mathrm{iss}} - C_{\mathrm{rss}}$, $C_{\mathrm{ds}} = C_{\mathrm{oss}} - C_{\mathrm{rss}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> (notasi identik untuk IGBT: $C_{\mathrm{ies}}=2360\,\mathrm{pF}, C_{\mathrm{oes}}=230\,\mathrm{pF}, C_{\mathrm{res}}=125\,\mathrm{pF}$), diperoleh $C_{\mathrm{gc}}=125\,\mathrm{pF}$, $C_{\mathrm{ge}}=2235\,\mathrm{pF}$, dan $C_{\mathrm{ce}}=105\,\mathrm{pF}$. Latihan: jika MOSFET memiliki $C_{\mathrm{iss}}=4200\,\mathrm{pF}, C_{\mathrm{rss}}=300\,\mathrm{pF}, C_{\mathrm{oss}}=900\,\mathrm{pF}$, hitung $C_{\mathrm{gs}}$ dan $C_{\mathrm{ds}}$ (kunci: $3900\,\mathrm{pF}$ dan $600\,\mathrm{pF}$).</p>
  <h4>Batas Cakupan</h4><p>Nilai tersebut hanya akurat pada bias $V_{\mathrm{DS}}$ tempat pengujian datasheet.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan arus perpindahan *Miller* di Bab 8 dan Bab 17. Sumber: Erickson & Maksimović (2020) Bab 4.3.3; Datasheet IRFP460 & IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $C_{\mathrm{iss}}$ sama dengan $C_{\mathrm{gs}}$ dengan melupakan pengurangan $C_{\mathrm{gd}}$.</p>
  </details>
  <details>
  <summary><h3>B. Nonlinieritas kapasitansi C_gd dan C_oss terhadap V_DS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan drastis $C_{\mathrm{gd}}$ dan $C_{\mathrm{oss}}$ ketika $V_{\mathrm{DS}}$ mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa $C_{\mathrm{rss}}$ pada $V_{\mathrm{DS}}=1\,\mathrm{V}$ jauh lebih besar daripada nilai tertera pada $V_{\mathrm{DS}}=25\,\mathrm{V}$.</p>
  <h4>Poin bahasan</h4><p>Lebar lapisan pengosongan (*depletion layer*) melebar proporsional terhadap $\sqrt{V_{\mathrm{DS}}}$, sehingga kapasitansi sambungan turun mengikuti kurva $C(V) \approx \frac{C_0}{\sqrt{1 + V_{\mathrm{DS}}/V_{\mathrm{bi}}}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi efektif terkait energi $C_{\mathrm{oss(er)}}$ dan waktu $C_{\mathrm{oss(tr)}}$ merangkum efek nonlinier $C_{\mathrm{oss}}$ sepanjang ayunan tegangan $0\rightarrow V_{\mathrm{bus}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi tersimpan dalam $C_{\mathrm{oss}}$ adalah $E_{\mathrm{oss}} = \int_0^{V_{\mathrm{bus}}} v\,C_{\mathrm{oss}}(v)\,\mathrm{d}v$, bukan $\frac{1}{2} C_{\mathrm{oss}}(25\,\mathrm{V}) V_{\mathrm{bus}}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $C_{\mathrm{oss}}(25\,\mathrm{V})=500\,\mathrm{pF}$ dan aproksimasi $C_{\mathrm{oss(er)}}=120\,\mathrm{pF}$ pada $V_{\mathrm{bus}}=400\,\mathrm{V}$, maka $E_{\mathrm{oss}} = 0{,}5\times 120\times 10^{-12}\times 400^2 = 9{,}6\,\mathrm{\mu J}$ (jauh di bawah $40\,\mathrm{\mu J}$ jika keliru memakai angka $25\,\mathrm{V}$). Latihan: hitung $E_{\mathrm{oss}}$ pada $V_{\mathrm{bus}}=300\,\mathrm{V}$ dengan $C_{\mathrm{oss(er)}}=140\,\mathrm{pF}$ (kunci: $6{,}3\,\mathrm{\mu J}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Poisson sambungan *p-n* secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan komponen rugi kapasitif $P_{\mathrm{oss}} = E_{\mathrm{oss}} f_s$ pada Bab 14. Sumber: Erickson & Maksimović (2020) Bab 4.3.3; Datasheet IRFP460 & IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $C_{\mathrm{oss}}$ pada $25\,\mathrm{V}$ langsung ke rumus energi $\frac{1}{2} C V^2$ untuk bus $400\,\mathrm{V}$.</p>
  </details>
  <details>
  <summary><h3>C. Membaca tiga segmen kurva muatan gate Q_g</h3></summary>
  <p><strong>Catatan:</strong> Membedah segmen $Q_{\mathrm{gs}}$, dataran *Miller* ($Q_{\mathrm{gd}}$), dan segmen *overdrive* hingga $Q_g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan tiga bagian kurva $V_{\mathrm{GS}}$ vs $Q_g$ ke peristiwa perubahan arus drain dan tegangan drain-source.</p>
  <h4>Poin bahasan</h4><p>Segmen 1 ($0 \rightarrow V_{\mathrm{pl}}$): mengisi $C_{\mathrm{gs}}$ ($Q_{\mathrm{gs}}$), arus $I_D$ naik. Segmen 2 (dataran datar pada $V_{\mathrm{pl}}$): seluruh arus gate mengisi $C_{\mathrm{gd}}$ ($Q_{\mathrm{gd}}$), tegangan $V_{\mathrm{DS}}$ jatuh. Segmen 3 ($V_{\mathrm{pl}} \rightarrow V_{\mathrm{drv}}$): pengisian akhir menuju $R_{\mathrm{DS(on)}}$ minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\mathrm{sw}} = Q_{\mathrm{gs2}} + Q_{\mathrm{gd}}$ adalah muatan gate relevan yang menentukan lamanya tumpang tindih tegangan-arus saat pensakelaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu jatuh tegangan $V_{\mathrm{DS}}$ saat *turn-on*: $t_{v,\mathrm{on}} \approx \frac{Q_{\mathrm{gd}}}{I_{G,\mathrm{pl}}}$, dengan $I_{G,\mathrm{pl}} = \frac{V_{\mathrm{drv}} - V_{\mathrm{pl}}}{R_{G,\mathrm{tot}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $Q_{\mathrm{gd}}=80\,\mathrm{nC}$, $V_{\mathrm{drv}}=12\,\mathrm{V}$, $V_{\mathrm{pl}}=6\,\mathrm{V}$, $R_{G,\mathrm{tot}}=10\,\Omega$: $I_{G,\mathrm{pl}}=(12-6)/10=0{,}6\,\mathrm{A}$, sehingga durasi dataran *Miller* $t_{v,\mathrm{on}} = 80\,\mathrm{nC}/0{,}6\,\mathrm{A} \approx 133\,\mathrm{ns}$. Latihan: hitung $t_{v,\mathrm{on}}$ jika $R_{G,\mathrm{tot}}$ diturunkan ke $5\,\Omega$ (kunci: $66{,}7\,\mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $V_{\mathrm{pl}}$ tetap selama transisi arus konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung perhitungan $t_{\mathrm{on}}$ dan $t_{\mathrm{off}}$ pada Bab 8 dan Bab 14. Sumber: Erickson & Maksimović (2020) Bab 4.3.3; Datasheet IRFP460 & IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Memakai total $Q_g$ untuk menghitung durasi dataran *Miller*, padahal hanya $Q_{\mathrm{gd}}$ yang bekerja di sana.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Q_gd / Q_gs(th) dan risiko shoot-through parasit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria penyalaan palsu akibat kopling kapasitif *Miller* ketika sakelar pasangan menyala cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kerentanan *parasitic turn-on* (Miller shoot-through) suatu MOSFET dari rasio muatan gate.</p>
  <h4>Poin bahasan</h4><p>Pada topologi setengah jembatan (*half-bridge*), $dv/dt$ tinggi di node tengah mendorong arus $i_{\mathrm{M}} = C_{\mathrm{gd}}\frac{\mathrm{d}V_{\mathrm{DS}}}{\mathrm{d}t}$ ke gate MOSFET yang sedang mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lonjakan gate akibat arus Miller adalah $\Delta V_{\mathrm{GS,M}} \approx i_{\mathrm{M}} R_{G,\mathrm{off}}$ (batas atas konservatif saat $C_{\mathrm{gs}}$ belum membagi arus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyaringan awal: bila $\frac{Q_{\mathrm{gd}}}{Q_{\mathrm{gs(th)}}} < 1$, risiko penyalaan palsu jauh lebih rendah; jika $>1$, wajib gunakan $R_{G,\mathrm{off}}$ kecil atau *Miller clamp*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah MOSFET dengan $Q_{\mathrm{gd}}=45\,\mathrm{nC}$ dan $Q_{\mathrm{gs(th)}}=30\,\mathrm{nC}$ memiliki rasio $1{,}5 > 1$, sehingga rentan terhadap *shoot-through* bila $R_{G,\mathrm{off}}$ besar. Jika $C_{\mathrm{gd}}=100\,\mathrm{pF}$ dan $\mathrm{d}v/\mathrm{d}t=10\,\mathrm{V/ns}$, arus puncak $i_{\mathrm{M}}=1{,}0\,\mathrm{A}$. Dengan $R_{G,\mathrm{off}}=5\,\Omega$, tegangan lonjakan gate berpotensi mencapai $5\,\mathrm{V} > V_{\mathrm{GS(th)}}$. Latihan: hitung $R_{G,\mathrm{off}}$ maksimum agar lonjakan $<2\,\mathrm{V}$ (kunci: $2\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan batas atas mengabaikan pembagian arus sementara ke $C_{\mathrm{gs}}$ dan induktansi kaki.</p>
  <h4>Keterkaitan</h4><p>Solusi rangkaian *Miller clamp* dan dioda antiparalel gate dibahas di Bab 17. Sumber: Erickson & Maksimović (2020) Bab 4.3.3; Datasheet IRFP460 & IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistor gate besar ($47\,\Omega$) yang sama untuk *turn-on* dan *turn-off* pada jembatan tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak V_DS dan I_D pada tegangan dataran Miller V_pl</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran vertikal dataran *Miller* saat arus beban meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan durasi *turn-on* dan *turn-off* ketika arus beban dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Tegangan dataran mengikuti $V_{\mathrm{pl}} = V_{\mathrm{GS(th)}} + \frac{I_D}{g_{fs}}$; semakin besar arus beban $I_D$, semakin tinggi $V_{\mathrm{pl}}$, yang memperlambat *turn-on* tetapi mempercepat *turn-off*.</p>
  <h4>Definisi &amp; notasi</h4><p>Transkonduktansi maju $g_{fs} = \frac{\Delta I_D}{\Delta V_{\mathrm{GS}}}$ dinyatakan dalam Siemens (S).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus *turn-on* dataran $I_{G,\mathrm{on}} = \frac{V_{\mathrm{drv}} - V_{\mathrm{pl}}}{R_{G,\mathrm{on}}}$; arus *turn-off* dataran $I_{G,\mathrm{off}} = \frac{V_{\mathrm{pl}} - V_{\mathrm{off}}}{R_{G,\mathrm{off}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $V_{\mathrm{GS(th)}}=3{,}5\,\mathrm{V}$, $g_{fs}=10\,\mathrm{S}$, $V_{\mathrm{drv}}=10\,\mathrm{V}$, $V_{\mathrm{off}}=0\,\mathrm{V}$, dan $I_D=20\,\mathrm{A}$: $V_{\mathrm{pl}} = 3{,}5 + 20/10 = 5{,}5\,\mathrm{V}$. Arus penggerak *on* sebanding dengan $10-5{,}5=4{,}5\,\mathrm{V}$, sedangkan *off* sebanding dengan $5{,}5-0=5{,}5\,\mathrm{V}$. Latihan: hitung $V_{\mathrm{pl}}$ saat $I_D=30\,\mathrm{A}$ (kunci: $6{,}5\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $g_{fs}$ konstan pada wilayah kerja arus tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asimetri waktu nyala dan padam pada analisis Bab 8. Sumber: Erickson & Maksimović (2020) Bab 4.3.3; Datasheet IRFP460 & IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu *turn-on* dan *turn-off* selalu simetris saat $R_{G,\mathrm{on}} = R_{G,\mathrm{off}}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dinamika Penyalaan (Turn-On) dan Pemadaman (Turn-Off) MOSFET</h2></summary>
<p><strong>Catatan:</strong> Menguraikan empat interval transien tegangan dan arus pada pensakelaran beban induktif terjepit (*clamped inductive load*).</p>
  <details>
  <summary><h3>A. Empat interval transien turn-on MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perubahan $V_{\mathrm{GS}}$, $I_D$, dan $V_{\mathrm{DS}}$ dari kondisi mati hingga jenuh ohmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan keempat interval *turn-on* dan menunjuk interval mana yang menyumbang rugi daya terbesar.</p>
  <h4>Poin bahasan</h4><p>Interval 1 ($t_{d(\mathrm{on})}$): $V_{\mathrm{GS}}$ naik $0\rightarrow V_{\mathrm{GS(th)}}$. Interval 2 ($t_{ri}$): $I_D$ naik $0\rightarrow I_L$ sementara $V_{\mathrm{DS}}$ tetap tinggi ($V_{\mathrm{bus}}$). Interval 3 ($t_{fv}$): $V_{\mathrm{DS}}$ turun $V_{\mathrm{bus}}\rightarrow I_L R_{\mathrm{DS(on)}}$ saat dataran *Miller*. Interval 4: $V_{\mathrm{GS}}$ naik $V_{\mathrm{pl}}\rightarrow V_{\mathrm{drv}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi *turn-on* mendominasi pada interval 2 dan 3 karena $V_{\mathrm{DS}}$ dan $I_D$ keduanya bernilai besar secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu total tumpang tindih *turn-on*: $t_{\mathrm{on,ov}} = t_{ri} + t_{fv}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $t_{d(\mathrm{on})}=20\,\mathrm{ns}$, $t_{ri}=30\,\mathrm{ns}$, dan $t_{fv}=70\,\mathrm{ns}$, maka $t_{\mathrm{on,ov}}=100\,\mathrm{ns}$ (bukan $120\,\mathrm{ns}$ karena pada $t_{d(\mathrm{on})}$ arus $I_D$ masih nol). Latihan: jika $V_{\mathrm{bus}}=300\,\mathrm{V}$ dan $I_L=10\,\mathrm{A}$, hitung energi segitiga $0{,}5\,V_{\mathrm{bus}} I_L t_{\mathrm{on,ov}}$ (kunci: $150\,\mathrm{\mu J}$).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan puncak arus pemulihan balik dioda ($I_{rr}$) yang dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pembahasan *turn-off* pada Subbab 8.B dan kalkulasi rugi pada Bab 14. Sumber: Erickson & Maksimović (2020) Bab 4.3.1; Baliga (2008) Bab 6.8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan waktu tunda $t_{d(\mathrm{on})}$ ke dalam rumus rugi pensakelaran sehingga hasil terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Empat interval transien turn-off MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Membedah urutan terbalik saat gate ditarik ke bawah menuju $0\,\mathrm{V}$ atau tegangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan urutan naiknya $V_{\mathrm{DS}}$ terhadap turunnya $I_D$ pada transien *turn-off* induktif.</p>
  <h4>Poin bahasan</h4><p>Interval 1 ($t_{d(\mathrm{off})}$): $V_{\mathrm{GS}}$ turun $V_{\mathrm{drv}}\rightarrow V_{\mathrm{pl}}$. Interval 2 ($t_{rv}$): $V_{\mathrm{DS}}$ naik $0\rightarrow V_{\mathrm{bus}}$ saat $I_D$ tetap $I_L$ (*Miller plateau*). Interval 3 ($t_{fi}$): $I_D$ turun $I_L\rightarrow 0$. Interval 4: $V_{\mathrm{GS}}$ turun $V_{\mathrm{GS(th)}}\rightarrow 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada beban induktif terjepit, arus $I_L$ tidak dapat turun sebelum $V_{\mathrm{DS}}$ mencapai $V_{\mathrm{bus}}$ agar dioda *freewheeling* terbias maju.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu total tumpang tindih *turn-off*: $t_{\mathrm{off,ov}} = t_{rv} + t_{fi}$, dengan $t_{rv} \approx \frac{Q_{\mathrm{gd}} R_{G,\mathrm{off}}}{V_{\mathrm{pl}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $Q_{\mathrm{gd}}=60\,\mathrm{nC}$, $R_{G,\mathrm{off}}=10\,\Omega$, $V_{\mathrm{pl}}=5\,\mathrm{V}$, dan $t_{fi}=35\,\mathrm{ns}$: $t_{rv} = \frac{60\times 10^{-9}\times 10}{5}=120\,\mathrm{ns}$, maka $t_{\mathrm{off,ov}}=155\,\mathrm{ns}$. Latihan: hitung $t_{rv}$ bila $V_{\mathrm{off}}=-5\,\mathrm{V}$ (pembagi menjadi $V_{\mathrm{pl}}-V_{\mathrm{off}}=10\,\mathrm{V}$, kunci: $60\,\mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemadaman beban kapasitif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul lonjakan tegangan akibat $L_\sigma \frac{\mathrm{d}i}{\mathrm{d}t}$ pada Subbab 8.D. Sumber: Erickson & Maksimović (2020) Bab 4.3.1; Baliga (2008) Bab 6.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus $I_D$ dan tegangan $V_{\mathrm{DS}}$ selalu berubah bersamaan secara silang pada beban induktif.</p>
  </details>
  <details>
  <summary><h3>C. Efek induktansi source bersama (common source inductance)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis umpan balik negatif tersembunyi $L_s \frac{\mathrm{d}i_D}{\mathrm{d}t}$ yang memperlambat transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan jatuh pada induktansi kaki *source* bersama yang melawan tegangan penggerak gate.</p>
  <h4>Poin bahasan</h4><p>Induktansi kaki TO-220/TO-247 ($5\text{–}13\,\mathrm{nH}$) dilewati oleh arus daya $i_D$ dan menjadi acuan return arus gate; laju $di/dt$ tinggi membangkitkan tegangan lawan $V_{Ls}$.</p>
  <h4>Definisi &amp; notasi</h4><p>*Common source inductance* ($L_s$) adalah induktansi bersama antara loop daya *drain-source* dan loop penggerak *gate-source*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{GS,eff}} = V_{\mathrm{drv}} - I_G R_G - L_s \frac{\mathrm{d}i_D}{\mathrm{d}t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L_s=10\,\mathrm{nH}$ dan $\mathrm{d}i_D/\mathrm{d}t = 0{,}5\,\mathrm{A/ns}$ ($500\,\mathrm{A/\mu s}$), muncul tegangan lawan $V_{Ls} = 10\times 10^{-9}\times 5\times 10^8 = 5\,\mathrm{V}$ yang memangkas *overdrive* gate drastis. Latihan: hitung $V_{Ls}$ jika beralih ke paket Kelvin-source dengan $L_s=1{,}5\,\mathrm{nH}$ (kunci: $0{,}75\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tingkat parameter lump; tidak memodelkan kopling magnetik mutual antar-jejak.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan pin *Kelvin source* pada MOSFET/IGBT 4-pin di Bab 20. Sumber: Erickson & Maksimović (2020) Bab 4.3.1; Baliga (2008) Bab 6.8.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan ground driver ke titik jauh pada *source* alih-alih tepat di dekat kaki *source* sakelar.</p>
  </details>
  <details>
  <summary><h3>D. Lonjakan tegangan turn-off akibat induktansi loop daya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung overshoot $V_{\mathrm{DS,peak}}$ ketika arus diputus cepat pada loop berinduktansi parasit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi lonjakan tegangan puncak *turn-off* untuk mencegah pelanggaran rating $V_{\mathrm{DSS}}$.</p>
  <h4>Poin bahasan</h4><p>Induktansi parasit jalur bus DC, kapasitor *decoupling*, dan kaki komponen ($L_{\mathrm{loop}} \approx 20\text{–}100\,\mathrm{nH}$) melepaskan tegangan $V_L = L_{\mathrm{loop}}\frac{\mathrm{d}i}{\mathrm{d}t}$ di atas $V_{\mathrm{bus}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\mathrm{DS,peak}} = V_{\mathrm{bus}} + L_{\mathrm{loop}}\left|\frac{\mathrm{d}i_D}{\mathrm{d}t}\right|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan kemiringan arus linier selama $t_{fi}$: $\left|\frac{\mathrm{d}i_D}{\mathrm{d}t}\right| \approx \frac{I_L}{t_{fi}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bus $325\,\mathrm{V}$, $I_L=20\,\mathrm{A}$, $t_{fi}=40\,\mathrm{ns}$, $L_{\mathrm{loop}}=80\,\mathrm{nH}$: $\mathrm{d}i/\mathrm{d}t = 0{,}5\,\mathrm{A/ns}$, sehingga lonjakan $V_L = 80\times 0{,}5 = 40\,\mathrm{V}$ dan $V_{\mathrm{DS,peak}}=365\,\mathrm{V}$. Latihan: jika $t_{fi}$ dipercepat menjadi $15\,\mathrm{ns}$, hitung $V_{\mathrm{DS,peak}}$ (kunci: $325 + 106{,}7 = 431{,}7\,\mathrm{V}$, melewati batas derating $80\%$ untuk $500\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian *snubber* pasif maupun *active clamp* secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan trade-off antara kecepatan switching ($R_G$) dan lonjakan EMI/tegangan (Bab 17). Sumber: Erickson & Maksimović (2020) Bab 4.3.1; Baliga (2008) Bab 6.8.</p>
  <h4>Kesalahan umum</h4><p>Memperkecil $R_G$ sekecil mungkin demi menekan $P_{\mathrm{sw}}$ tanpa mengukur lonjakan $V_{\mathrm{DS,peak}}$ dengan probe ber-bandwidth cukup.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip pengukuran transien dan teknik Double Pulse Test</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode karakterisasi standar untuk mengukur $E_{\mathrm{on}}$, $E_{\mathrm{off}}$, dan $V_{\mathrm{DS,peak}}$ secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan pulsa uji *Double Pulse Test* (DPT) untuk menguji sakelar daya tanpa membakarnya akibat panas kontinyu.</p>
  <h4>Poin bahasan</h4><p>Pulsa 1 mengisi induktor hingga arus uji $I_{\mathrm{test}} = \frac{V_{\mathrm{bus}} t_1}{L}$; jeda singkat membiarkan arus mengalir di dioda; pulsa 2 mengukur transien *turn-on* (termasuk $Q_{rr}$) dan *turn-off* tepat pada arus $I_{\mathrm{test}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>DPT memisahkan pengukuran energi pensakelaran ($E_{\mathrm{on}}, E_{\mathrm{off}}$) dari pemanasan tunak karena hanya dua pulsa mikrodetik yang ditembakkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar pulsa pengisian pertama: $t_1 = \frac{L\,I_{\mathrm{test}}}{V_{\mathrm{bus}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{bus}}=400\,\mathrm{V}$, $L=200\,\mathrm{\mu H}$, target $I_{\mathrm{test}}=20\,\mathrm{A}$: durasi pulsa pertama $t_1 = \frac{200\times 10^{-6}\times 20}{400} = 10\,\mathrm{\mu s}$. Latihan: hitung $t_1$ untuk $I_{\mathrm{test}}=40\,\mathrm{A}$ (kunci: $20\,\mathrm{\mu s}$).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan prinsip dasar dan perhitungan $t_1$; bukan prosedur keselamatan laboratorium tegangan tinggi lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal angka $E_{\mathrm{on}}$ dan $E_{\mathrm{off}}$ pada datasheet IGBT (Bab 11). Sumber: Erickson & Maksimović (2020) Bab 4.3.1; Baliga (2008) Bab 6.8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan klip ground buaya panjang pada probe osiloskop saat mengukur $V_{\mathrm{GS}}$ atau $V_{\mathrm{DS}}$, sehingga menampilkan *ringing* palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Dioda Tubuh (Body Diode) dan Rugi Pemulihan Balik Q_rr</h2></summary>
<p><strong>Catatan:</strong> Membahas peran krusial dioda p-n intrinsik dalam MOSFET daya saat pergantian arus jembatan dan dampak $Q_{rr}$ pada rugi *turn-on*.</p>
  <details>
  <summary><h3>A. Asal fisik dan karakteristik maju dioda tubuh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sambungan sumur-*p* ke lapisan *drift* $n^-$ sebagai dioda intrinsik di dalam MOSFET.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi rugi konduksi saat arus mengalir balik melalui dioda tubuh dibandingkan melalui kanal MOSFET (*synchronous*).</p>
  <h4>Poin bahasan</h4><p>Jatuh tegangan maju $V_{\mathrm{SD}}$ berkisar $0{,}7\text{–}1{,}3\,\mathrm{V}$ (<code>IRFI540N</code>: maks $1{,}3\,\mathrm{V}$ pada $I_S=11\,\mathrm{A}, V_{\mathrm{GS}}=0\,\mathrm{V}$), jauh lebih tinggi daripada $I_D R_{\mathrm{DS(on)}}$ pada arus rendah-menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Konduksi dioda tubuh terjadi saat $V_{\mathrm{DS}}<0$ dan kanal gate mati ($V_{\mathrm{GS}}=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi waktu mati (*dead-time*): $P_{\mathrm{dt}} = V_{\mathrm{SD}} I_L (t_{\mathrm{dt1}} + t_{\mathrm{dt2}}) f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_L=10\,\mathrm{A}, V_{\mathrm{SD}}=1{,}0\,\mathrm{V}$, total waktu mati $t_{\mathrm{dt}}=200\,\mathrm{ns}$, $f_s=50\,\mathrm{kHz}$: $P_{\mathrm{dt}} = 1{,}0\times 10\times 200\times 10^{-9}\times 50\times 10^3 = 0{,}10\,\mathrm{W}$. Bila tidak memakai konduksi kanal balik ($D=0{,}5$), rugi dioda tubuh melonjak menjadi $5{,}0\,\mathrm{W}$! Latihan: hitung $P_{\mathrm{dt}}$ bila $t_{\mathrm{dt}}=500\,\mathrm{ns}$ (kunci: $0{,}25\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian kendali penyearah sinkron penuh.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan parameter *dead-time* IC driver setengah jembatan pada Bab 16. Sumber: Erickson & Maksimović (2020) Bab 4.3.2; Datasheet IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan arus beban mengalir terus di dioda tubuh selama setengah siklus tanpa menyalakan kanal MOSFET pasangannya.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme muatan pemulihan balik Q_rr dan waktu t_rr</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akumulasi pembawa minoritas di lapisan *drift* saat dioda tubuh menghantar maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan gelombang $t_a$, $t_b$, puncak arus balik $I_{\mathrm{rrm}}$, dan faktor kelembutan (*snappiness*) $S = t_b/t_a$.</p>
  <h4>Poin bahasan</h4><p>Sebelum memblokir tegangan, muatan tersimpan $Q_{rr}$ harus disapu keluar; ini menimbulkan lonjakan arus *shoot-through* sementara melalui sakelar pasangan yang sedang *turn-on*.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{rr} \approx \frac{1}{2} I_{\mathrm{rrm}} t_{rr}$ dengan $t_{rr} = t_a + t_b$ dan $I_{\mathrm{rrm}} \approx \sqrt{2 Q_{rr} \frac{\mathrm{d}i_F}{\mathrm{d}t}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin cepat $\mathrm{d}i_F/\mathrm{d}t$ (gate driver terlalu cepat), semakin tinggi puncak arus $I_{\mathrm{rrm}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $Q_{rr}=3{,}3\,\mathrm{\mu C}$ dan $\mathrm{d}i_F/\mathrm{d}t=950\,\mathrm{A/\mu s}$ (nilai dioda antiparalel <code>IKW40N120T2</code> @ $25^\circ\mathrm{C}$), aproksimasi puncak arus balik $\sqrt{2\times 3{,}3\times 10^{-6}\times 950\times 10^6}$ terlalu besar karena aproksimasi segitiga sederhana; datasheet mencantumkan terukur $I_{\mathrm{rrm}}=23\,\mathrm{A}$ dan $t_{rr}=285\,\mathrm{ns}$. Latihan: hitung rasio kenaikan $Q_{rr}$ <code>IKW40N120T2</code> dari $25^\circ\mathrm{C}$ ($3{,}3\,\mathrm{\mu C}$) ke $175^\circ\mathrm{C}$ ($6{,}6\,\mathrm{\mu C}$) (kunci: tepat $2{,}0\times$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tingkat parameter datasheet; tidak menurunkan persamaan difusi ambipolar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan lonjakan rugi $E_{\mathrm{on}}$ pada suhu junction tinggi (Bab 11 dan 14). Sumber: Erickson & Maksimović (2020) Bab 4.3.2; Datasheet IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka $Q_{rr}$ pada $25^\circ\mathrm{C}$ untuk menghitung rugi *turn-on* saat suhu operasi $125\text{–}150^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Q_rr terhadap rugi turn-on sakelar pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan energi $E_{\mathrm{rr}}$ yang ditanggung oleh MOSFET/IGBT sisi berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengalkulasi rugi daya akibat pemulihan balik dioda yang terserap pada sakelar aktif.</p>
  <h4>Poin bahasan</h4><p>Energi pemulihan balik hampir seluruhnya terdisipasi di sakelar yang sedang *turn-on* karena tegangan di sakelar tersebut masih mendekati $V_{\mathrm{bus}}$ saat $I_{\mathrm{rrm}}$ lewat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan daya rugi: $P_{\mathrm{on,rr}} \approx V_{\mathrm{bus}} Q_{rr} f_s$ (atau pendekatan segitiga $E_{\mathrm{rr}} \approx \frac{1}{4} V_{\mathrm{bus}} I_{\mathrm{rrm}} t_b$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan konservatif tahap awal: $P_{\mathrm{rr,sw}} = Q_{rr} V_{\mathrm{bus}} f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{bus}}=400\,\mathrm{V}$, $Q_{rr}=1{,}0\,\mathrm{\mu C}$, $f_s=20\,\mathrm{kHz}$: $P_{\mathrm{rr,sw}} = 1{,}0\times 10^{-6}\times 400\times 20\times 10^3 = 8{,}0\,\mathrm{W}$. Latihan: hitung jika dioda diganti Schottky/fast recovery dengan $Q_{rr}=0{,}15\,\mathrm{\mu C}$ (kunci: $1{,}2\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Pada datasheet IGBT modern (<code>IKW40N120T2</code>), $E_{\mathrm{on}}$ sering sudah mencakup rugi pemulihan dioda (*includes diode recovery*).</p>
  <h4>Keterkaitan</h4><p>Mencegah perhitungan ganda pada Bab 14. Sumber: Erickson & Maksimović (2020) Bab 4.3.2; Datasheet IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $Q_{rr} V_{\mathrm{bus}} f_s$ lagi di atas nilai $E_{\mathrm{on}}$ datasheet yang sudah menyertakan pemulihan balik dioda.</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan akibat pemulihan balik dv/dt yang keras</h3></summary>
  <p><strong>Catatan:</strong> Meninjau fenomena *snappy diode* dan aktivasi BJT parasit pada arus beban rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pemulihan *soft* dari *snappy* dan menilai risiko lonjakan tegangan EMI.</p>
  <h4>Poin bahasan</h4><p>Dioda dengan $t_b$ sangat pendek (*snappy*) menghasilkan $\mathrm{d}i/\mathrm{d}t$ dan $\mathrm{d}v/\mathrm{d}t$ ekstrem saat arus balik terputus tiba-tiba, yang dapat merusak MOSFET lawan atau memancarkan EMI tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kelembutan (*softness factor*): $S = t_b / t_a$; nilai $S \ge 1$ umumnya dianggap *soft recovery*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lonjakan tegangan pemulihan: $V_{\mathrm{pk}} = V_{\mathrm{bus}} + L_{\mathrm{loop}} \left|\frac{\mathrm{d}i_{rr}}{\mathrm{d}t}\right|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Datasheet <code>IKW40N120T2</code> mencatat $\mathrm{d}i_{rr}/\mathrm{d}t = 350\,\mathrm{A/\mu s}$ pada $25^\circ\mathrm{C}$. Dengan $L_{\mathrm{loop}}=50\,\mathrm{nH}$, lonjakan tegangan sekitar $50\times 10^{-9}\times 3{,}5\times 10^8 = 17{,}5\,\mathrm{V}$. Latihan: hitung lonjakan bila dioda *snappy* memiliki $\mathrm{d}i_{rr}/\mathrm{d}t=2000\,\mathrm{A/\mu s}$ (kunci: $100\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang filter EMI konduksi maupun radiasi.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan struktur BJT parasit di Bab 2.D. Sumber: Erickson & Maksimović (2020) Bab 4.3.2; Datasheet IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Memilih dioda tercepat ($t_{rr}$ terkecil) tanpa memeriksa apakah profil $t_b$-nya *soft* atau *snappy*.</p>
  </details>
  <details>
  <summary><h3>E. Trik mematikan dioda tubuh dengan Schottky seri</h3></summary>
  <p><strong>Catatan:</strong> Kapan teknik klasik dioda Schottky seri + dioda antiparalel cepat digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang kompromi rugi konduksi tambahan versus penghapusan $Q_{rr}$ dioda tubuh.</p>
  <h4>Poin bahasan</h4><p>Memasang dioda Schottky ($V_F \approx 0{,}5\,\mathrm{V}$) seri dengan *drain* mencegah arus masuk ke dioda tubuh, lalu dioda cepat eksternal dipasang paralel di luar keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan rugi konduksi adalah $P_{\mathrm{Schottky}} = V_F I_{\mathrm{avg}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi ini menguntungkan hanya bila $P_{\mathrm{rr,hemat}} > P_{\mathrm{Schottky}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_{\mathrm{avg}}=5\,\mathrm{A}$, Schottky ($0{,}5\,\mathrm{V}$) menambah rugi $2{,}5\,\mathrm{W}$. Jika menghemat rugi *recovery* sebesar $6\,\mathrm{W}$, maka rugi bersih turun $3{,}5\,\mathrm{W}$. Latihan: pada $I_{\mathrm{avg}}=20\,\mathrm{A}$ dengan $V_F=0{,}6\,\mathrm{V}$, hitung tambahan rugi Schottky (kunci: $12\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Lebih relevan untuk MOSFET planar lama; MOSFET *FREDFET* atau SiC modern meminimalkan kebutuhan ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi desain pengurangan rugi di Bab 14 dan 21. Sumber: Erickson & Maksimović (2020) Bab 4.3.2; Datasheet IRF540N.</p>
  <h4>Kesalahan umum</h4><p>Memasang Schottky seri pada sistem arus besar ($>20\,\mathrm{A}$) bertegangan rendah yang membuat efisiensi anjlok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Struktur dan Fisika Konduksi IGBT Tegangan Tinggi (di Atas 600 V)</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana penambahan lapisan *collector* $p^+$ menyulap struktur MOSFET menjadi perangkat tegangan tinggi berugi konduksi rendah.</p>
  <details>
  <summary><h3>A. Prinsip modulasi konduktivitas pada lapisan drift</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme injeksi pembawa minoritas (lubang) yang meruntuhkan resistansi tinggi lapisan *drift* $>600\,\mathrm{V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa IGBT memiliki jatuh tegangan nyala ($V_{\mathrm{CE(sat)}}$) rendah meski memblokir $1200\,\mathrm{V}$ atau lebih.</p>
  <h4>Poin bahasan</h4><p>Lapisan $p^+$ di sisi kolektor menginjeksikan lubang ke lapisan *drift* $n^-$, membanjiri daerah berhambatan tinggi tersebut dengan plasma elektron-lubang berkonduktivitas tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulasi konduktivitas adalah penurunan drastis resistansi efektif lapisan *drift* akibat injeksi pembawa minoritas saat menghantar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model ekivalen IGBT: sebuah MOSFET penggerak kecil terhubung ke transistor PNP daya ($V_{\mathrm{CE(sat)}} \approx V_{\mathrm{diode}} + I_C R_{\mathrm{drift,mod}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_C=40\,\mathrm{A}$ dan $V_{\mathrm{CE}}=1200\,\mathrm{V}$, MOSFET planar unipolar hipotetis membutuhkan $R_{\mathrm{DS(on)}} \sim 0{,}5\text{–}1\,\Omega$ ($P_{\mathrm{cond}}=800\text{–}1600\,\mathrm{W}$), sedangkan IGBT <code>IKW40N120T2</code> memiliki $V_{\mathrm{CE(sat)}}=1{,}75\,\mathrm{V}$ typ ($P_{\mathrm{cond}}=40\times 1{,}75=70\,\mathrm{W}$). Latihan: hitung $P_{\mathrm{cond}}$ <code>IKW40N120T2</code> pada $I_C=20\,\mathrm{A}$ ($V_{\mathrm{CE(sat)}}\approx 1{,}4\,\mathrm{V}$, kunci: $28\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi wafer *float-zone* atau implan proton.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung analisis <code>IKW40N120T2</code> pada Bab 11. Sumber: Baliga (2008) Bab 9.1–9.4; Erickson & Maksimović (2020) Bab 4.2.4.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan rugi konduksi IGBT hanya dengan $I_C^2 R$ tanpa menyertakan jatuh tegangan ambang sambungan $p$-$n$ ($V_{\mathrm{CE0}}\approx 0{,}8\text{–}1{,}0\,\mathrm{V}$).</p>
  </details>
  <details>
  <summary><h3>B. Evolusi PT, NPT, hingga TrenchStop (Field-Stop)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga generasi struktur vertikal IGBT dari sisi rugi konduksi, kecepatan, dan koefisien suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan karakteristik utama IGBT *Punch-Through* (PT), *Non-Punch-Through* (NPT), dan *Trench Field-Stop*.</p>
  <h4>Poin bahasan</h4><p>PT memakai lapisan penyangga $n^+$ tebal dengan waktu hidup pembawa dikontrol (*lifetime killing*, koefisien suhu $V_{\mathrm{CE(sat)}}$ sering negatif); NPT lebih tebal tanpa buffer (koefisien suhu positif, kuat *short-circuit*); TrenchStop menggabungkan gate parit (*trench*) dan lapisan *field-stop* tipis untuk $V_{\mathrm{CE(sat)}}$ rendah sekaligus rugi *off* kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan *field-stop* menghentikan medan listrik agar tidak menembus kolektor tanpa menuntut substrat setebal NPT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi *trade-off* teknologi dilakukan lewat kurva *V_CE(sat) vs E_off* (kurva pisang).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> (TrenchStop 2, $1200\,\mathrm{V}$), $V_{\mathrm{CE(sat)}}$ naik dari $1{,}75\,\mathrm{V}$ ($25^\circ\mathrm{C}$) ke $2{,}3\,\mathrm{V}$ ($175^\circ\mathrm{C}$), menunjukkan koefisien suhu positif yang ideal untuk paralelisasi. Latihan: hitung selisih persen kenaikan $V_{\mathrm{CE(sat)}}$ tersebut (kunci: $+31{,}4\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas IGBT tegangan ultra-tinggi $>3{,}3\,\mathrm{kV}$ (traksi kereta/HVDC).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknologi *TrenchStop* dengan data <code>IKW40N120T2</code> di Bab 11. Sumber: Baliga (2008) Bab 9.1–9.4; Erickson & Maksimović (2020) Bab 4.2.4.</p>
  <h4>Kesalahan umum</h4><p>Memparalelkan IGBT PT generasi lama yang memiliki koefisien suhu $V_{\mathrm{CE(sat)}}$ negatif sehingga berisiko *current hogging*.</p>
  </details>
  <details>
  <summary><h3>C. Struktur thyristor parasit PNPN dan latch-up</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko penguncian arus permanen pada IGBT bila melebihi arus maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mekanisme *latch-up* statis dan dinamis pada struktur PNPN empat lapis IGBT.</p>
  <h4>Poin bahasan</h4><p>Interaksi transistor NPN parasit dan PNP internal membentuk thyristor; jika jumlah penguatan arus $\alpha_{\mathrm{NPN}} + \alpha_{\mathrm{PNP}} \ge 1$, gate kehilangan kendali memadamkan arus.</p>
  <h4>Definisi &amp; notasi</h4><p>*Latch-up* adalah keadaan konduksi permanen tak terkendali meski $V_{\mathrm{GE}}=0\,\mathrm{V}$ hingga daya diputus atau perangkat rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengaman utama: jaga $I_C \le I_{\mathrm{CM}}$ dan patuhi batas *Reverse Biased Safe Operating Area* (RBSOA) serta $R_G$ minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>IKW40N120T2</code> ($I_C=40\,\mathrm{A}$ @ $110^\circ\mathrm{C}$) dibebani pulsa di atas batas arus puncaknya dengan $R_G$ sangat kecil saat *turn-off*, lonjakan arus lubang lokal dapat memicu *latch-up*. Latihan: jika $\alpha_{\mathrm{PNP}}=0{,}35$, berapa nilai kritis $\alpha_{\mathrm{NPN}}$ yang memicu *latch-up* (kunci: $\ge 0{,}65$).</p>
  <h4>Batas Cakupan</h4><p>IGBT Trench modern dirancang sangat tahan *latch-up*, namun tetap tunduk pada batas RBSOA.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan bahasan ketahanan hubung singkat di Bab 18. Sumber: Baliga (2008) Bab 9.1–9.4; Erickson & Maksimović (2020) Bab 4.2.4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas arus puncak kolektor ($I_{C,\mathrm{puls}}$) saat merancang proteksi arus berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan kendali gate-emitter V_GE (+15 V / -15 V atau 0 V)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan IGBT memakai $V_{\mathrm{GE}}=+15\,\mathrm{V}$ (bukan $10\,\mathrm{V}$) dan manfaat bias negatif saat mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih level tegangan penggerak gate-emitter IGBT yang tepat untuk menyeimbangkan $V_{\mathrm{CE(sat)}}$ dan arus hubung singkat.</p>
  <h4>Poin bahasan</h4><p>IGBT memiliki $V_{\mathrm{GE(th)}}$ lebih tinggi (<code>IKW40N120T2</code>: $5{,}2\text{–}6{,}4\,\mathrm{V}$); operasi standar pada $+15\,\mathrm{V}$ menurunkan $V_{\mathrm{CE(sat)}}$ namun membatasi arus hubung singkat. Tegangan mati $-5\,\mathrm{V}$ hingga $-15\,\mathrm{V}$ meningkatkan kekebalan terhadap *Miller turn-on*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan ambang $V_{\mathrm{GE(th)}}$ pada <code>IKW40N120T2</code> diuji pada $I_C=1{,}5\,\mathrm{mA}, V_{\mathrm{CE}}=V_{\mathrm{GE}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin kekebalan derau mati: $V_{\mathrm{margin}} = V_{\mathrm{GE(th),min}} - V_{\mathrm{GE,off}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $V_{\mathrm{GE(th),min}}=5{,}2\,\mathrm{V}$ (<code>IKW40N120T2</code>), jika dipakai $V_{\mathrm{GE,off}}=0\,\mathrm{V}$ marginnya $5{,}2\,\mathrm{V}$, tetapi dengan $V_{\mathrm{GE,off}}=-8\,\mathrm{V}$ marginnya melebar menjadi $13{,}2\,\mathrm{V}$. Latihan: hitung margin jika $V_{\mathrm{GE,off}}=-15\,\mathrm{V}$ (kunci: $20{,}2\,\mathrm{V}$, namun tetap cek batas negatif $V_{\mathrm{GE,max}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur catu daya terisolasi DC-DC bipolar.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan IC gate driver IGBT pada Bab 15–16. Sumber: Baliga (2008) Bab 9.1–9.4; Erickson & Maksimović (2020) Bab 4.2.4.</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan IGBT dengan $V_{\mathrm{GE}}=10\,\mathrm{V}$ (biasa untuk MOSFET) yang menyebabkan $V_{\mathrm{CE(sat)}}$ membengkak.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan blokir tegangan balik dan kebutuhan dioda antiparalel</h3></summary>
  <p><strong>Catatan:</strong> Mengapa IGBT standar tidak dapat menahan tegangan $V_{\mathrm{CE}}$ negatif besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan perlindungan tegangan balik IGBT dengan dioda antiparalel (*freewheeling diode*).</p>
  <h4>Poin bahasan</h4><p>Sambungan *p+ collector / n- buffer* pada IGBT simetris tidak ada pada IGBT standar, sehingga tegangan balik maksimum sering hanya $10\text{–}20\,\mathrm{V}$. Solusinya adalah modul/paket DuoPack dengan dioda antiparalel cepat terintegrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket DuoPack (<code>IKW40N120T2</code>) mengemas satu *die* IGBT dan satu *die* dioda *Emitter Controlled* cepat dalam satu kemasan TO-247.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat arus berbalik arah, dioda antiparalel menjepit $V_{\mathrm{CE}} = -V_F$ ($\approx -1{,}75\,\mathrm{V}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code>, dioda antiparalel internal memiliki rating $I_F=40\,\mathrm{A}$ @ $T_C=110^\circ\mathrm{C}$ dan $V_F\approx 1{,}75\,\mathrm{V}$. Latihan: hitung rugi konduksi dioda pada $I_{F,\mathrm{avg}}=15\,\mathrm{A}$ (kunci: $26{,}25\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>IGBT *reverse-blocking* (RB-IGBT) untuk *current source inverter* berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan evaluasi dioda pada <code>IKW40N120T2</code> (Bab 11). Sumber: Baliga (2008) Bab 9.1–9.4; Erickson & Maksimović (2020) Bab 4.2.4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan IGBT tunggal tanpa dioda antiparalel (<code>IGW40N120H3</code>) pada rangkaian beban induktif jembatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tegangan Saturasi V_CE(sat), Arus Ekor (Tail Current), dan IKW40N120T2</h2></summary>
<p><strong>Catatan:</strong> Menganalisis fenomena khas pemadaman IGBT (*tail current*) menggunakan parameter terukur <code>IKW40N120T2</code> (1200 V, 40 A).</p>
  <details>
  <summary><h3>A. Profil statis dan dinamis IKW40N120T2</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh parameter utama lembar data Infineon <code>IKW40N120T2</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak dan menggunakan angka statis dan dinamis <code>IKW40N120T2</code> untuk kalkulasi rugi dan termal.</p>
  <h4>Poin bahasan</h4><p>$V_{\mathrm{CE}}=1200\,\mathrm{V}$, $I_C=40\,\mathrm{A}$ ($T_C=110^\circ\mathrm{C}$), $V_{\mathrm{CE(sat)}}=1{,}75\,\mathrm{V}$ typ / $2{,}2\,\mathrm{V}$ max (@ $25^\circ\mathrm{C}$), $2{,}3\,\mathrm{V}$ typ (@ $175^\circ\mathrm{C}$), $P_{\mathrm{tot}}=480\,\mathrm{W}$, $Q_{\mathrm{Gate}}=192\,\mathrm{nC}$, $L_E=13\,\mathrm{nH}$, $t_{\mathrm{SC}}=10\,\mathrm{\mu s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi internal emitter $L_E=13\,\mathrm{nH}$ adalah induktansi paket PG-TO-247-3 yang bertindak sebagai *common emitter inductance*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi resistansi termal *junction-to-case* IGBT: $R_{\theta JC} = \frac{175-25}{480} \approx 0{,}313\,^\circ\mathrm{C/W}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada daya disipasi total $120\,\mathrm{W}$, kenaikan suhu junction di atas kasus adalah $120\times 0{,}313 \approx 37{,}5^\circ\mathrm{C}$. Latihan: hitung $P_{\mathrm{tot}}$ maksimum jika suhu kasus $T_C=110^\circ\mathrm{C}$ (kunci: $65/0{,}313 \approx 208\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Angka merujuk lembar data resmi Infineon <code>IKW40N120T2</code> (Rev. 2.2).</p>
  <h4>Keterkaitan</h4><p>Menjadi angka rujukan langsung pada perbandingan Bab 12 dan studi kasus Bab 21. Sumber: Datasheet IKW40N120T2 (Infineon TrenchStop 2); Baliga (2008) Bab 9.5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan <code>IKW40N120T2</code> hanya lewat $P_{\mathrm{tot}}=480\,\mathrm{W}$ tanpa memperhatikan kenaikan $V_{\mathrm{CE(sat)}}$ di $175^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Model linearisasi V_CE(sat) untuk rugi konduksi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dua parameter ($V_{\mathrm{CE0}}$ dan $r_{\mathrm{CE}}$) agar perhitungan arus rata-rata dan RMS akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengalkulasi rugi konduksi IGBT untuk sembarang bentuk gelombang arus.</p>
  <h4>Poin bahasan</h4><p>Kurva output IGBT dimodelkan sebagai sumber tegangan seri dengan resistor dinamis: $V_{\mathrm{CE(on)}}(i_C) = V_{\mathrm{CE0}} + r_{\mathrm{CE}}\,i_C$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\mathrm{CE0}}$ adalah perpotongan sumbu tegangan pada $I_C\rightarrow 0$; $r_{\mathrm{CE}}$ adalah kemiringan kurva output $\frac{\Delta V_{\mathrm{CE}}}{\Delta I_C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\mathrm{cond,IGBT}} = V_{\mathrm{CE0}}\,I_{C,\mathrm{avg}} + r_{\mathrm{CE}}\,I_{C,\mathrm{rms}}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal <code>IKW40N120T2</code> pada $175^\circ\mathrm{C}$ didekati dengan $V_{\mathrm{CE0}}=1{,}0\,\mathrm{V}$ dan $r_{\mathrm{CE}}=0{,}0325\,\Omega$ (cek: pada $40\,\mathrm{A}$, $1{,}0+1{,}3=2{,}3\,\mathrm{V}$). Untuk gelombang persegi $I_C=30\,\mathrm{A}, D=0{,}5$: $I_{\mathrm{avg}}=15\,\mathrm{A}$, $I_{\mathrm{rms}}^2=450\,\mathrm{A^2}$, sehingga $P_{\mathrm{cond}} = 1{,}0\times 15 + 0{,}0325\times 450 = 15 + 14{,}63 = 29{,}63\,\mathrm{W}$. Latihan: hitung untuk $D=1{,}0$ pada $30\,\mathrm{A}$ (kunci: $59{,}25\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Model linear paling akurat di sekitar rentang arus kerja nominal ($20\%\text{–}120\%$ arus rating).</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan dengan rumus murni $I_{\mathrm{rms}}^2 R_{\mathrm{DS(on)}}$ MOSFET pada Bab 13. Sumber: Datasheet IKW40N120T2 (Infineon TrenchStop 2); Baliga (2008) Bab 9.5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen $I_{\mathrm{avg}}$ pada gelombang arus pulsa duty rendah, padahal $V_{\mathrm{CE0}} I_{\mathrm{avg}}$ sangat dominan.</p>
  </details>
  <details>
  <summary><h3>C. Fisika arus ekor (tail current) saat pemadaman IGBT</h3></summary>
  <p><strong>Catatan:</strong> Mengapa arus kolektor IGBT tidak langsung nol meskipun tegangan gate sudah $0\,\mathrm{V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penyebab fisik *tail current* dan mengapa resistor gate kecil tidak dapat menghapusnya sepenuhnya.</p>
  <h4>Poin bahasan</h4><p>Setelah kanal MOSFET internal tertutup ($t_{fi}$ cepat), plasma pembawa minoritas yang tersimpan di daerah *drift* harus lenyap melalui proses rekombinasi lambat; fase peluruhan ini disebut *tail current*.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi ekor ($t_{\mathrm{tail}}$) bergantung pada waktu hidup pembawa minoritas $\tau_p$ dan suhu junction (makin panas, $\tau_p$ makin panjang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi padam total terdiri dari bagian cepat dan bagian ekor: $E_{\mathrm{off}} = E_{\mathrm{off,fast}} + \int_{t_{\mathrm{tail}}} V_{\mathrm{bus}}\,i_{\mathrm{tail}}(t)\,\mathrm{d}t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> ($V_{\mathrm{CE}}=600\,\mathrm{V}, I_C=40\,\mathrm{A}, R_G=12\,\Omega$), $E_{\mathrm{off}}$ melonjak dari $2{,}05\,\mathrm{mJ}$ ($25^\circ\mathrm{C}$) menjadi $3{,}8\,\mathrm{mJ}$ ($175^\circ\mathrm{C}$) — kenaikan $+85{,}4\%$ terutama akibat pelebaran *tail current*. Latihan: jika $f_s=10\,\mathrm{kHz}$, hitung kenaikan daya $P_{\mathrm{off}}$ akibat pemanasan dari $25^\circ\mathrm{C}$ ke $175^\circ\mathrm{C}$ (kunci: $(3{,}8-2{,}05)\times 10 = 17{,}5\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan diferensial rekombinasi *Shockley-Read-Hall*.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas frekuensi atas IGBT pada Bab 12 dan perhitungan rugi Bab 14. Sumber: Datasheet IKW40N120T2 (Infineon TrenchStop 2); Baliga (2008) Bab 9.5.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $R_{G,\mathrm{off}}$ sampai $1\,\Omega$ dengan harapan memangkas *tail current* IGBT secara total.</p>
  </details>
  <details>
  <summary><h3>D. Membaca energi switching E_on, E_off, dan E_ts pada datasheet</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan data energi switching terukur untuk menghitung daya rugi tanpa mengira-ngira waktu $t_r/t_f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya rugi pensakelaran $P_{\mathrm{sw}}$ dari tabel $E_{\mathrm{ts}}$ datasheet beserta koreksi arus dan tegangan.</p>
  <h4>Poin bahasan</h4><p>Datasheet <code>IKW40N120T2</code> mencantumkan $E_{\mathrm{ts}}=5{,}25\,\mathrm{mJ}$ (@ $25^\circ\mathrm{C}$) dan $8{,}3\,\mathrm{mJ}$ (@ $175^\circ\mathrm{C}$) pada $V_{\mathrm{CE}}=600\,\mathrm{V}, I_C=40\,\mathrm{A}, R_G=12\,\Omega$, termasuk rugi pemulihan dioda.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\mathrm{ts}} = E_{\mathrm{on}} + E_{\mathrm{off}}$ adalah energi pensakelaran total per satu siklus lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala linier praktis: $P_{\mathrm{sw}} \approx E_{\mathrm{ts}}\left(\frac{V_{\mathrm{bus}}}{V_{\mathrm{ref}}}\right)\left(\frac{I_C}{I_{\mathrm{ref}}}\right) f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IKW40N120T2</code> pada $175^\circ\mathrm{C}$ ($E_{\mathrm{ts}}=8{,}3\,\mathrm{mJ}$), jika beroperasi di $V_{\mathrm{bus}}=600\,\mathrm{V}, I_C=30\,\mathrm{A}, f_s=10\,\mathrm{kHz}$: $P_{\mathrm{sw}} = 8{,}3\,\mathrm{mJ}\times 1\times (30/40)\times 10\,\mathrm{kHz} = 62{,}25\,\mathrm{W}$. Latihan: hitung jika frekuensi diturunkan ke $4\,\mathrm{kHz}$ (kunci: $24{,}9\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi linier tidak memasukkan pengaruh perubahan nilai $R_G$ dari referensi $12\,\Omega$.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama kalkulasi termal pada Bab 14 dan Bab 19. Sumber: Datasheet IKW40N120T2 (Infineon TrenchStop 2); Baliga (2008) Bab 9.5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P_{\mathrm{sw}}$ pada $T_J=25^\circ\mathrm{C}$ ($5{,}25\,\mathrm{mJ}$) sehingga meremehkan rugi panas aktual sebesar lebih dari $50\%$.</p>
  </details>
  <details>
  <summary><h3>E. Dampak resistansi gate R_G terhadap E_on dan E_off IGBT</h3></summary>
  <p><strong>Catatan:</strong> Menelaah bagaimana $R_G$ mengendalikan kecepatan *turn-on* (termasuk $I_{\mathrm{rrm}}$ dioda) dan lonjakan *turn-off*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan $R_G$ IGBT untuk menjaga keseimbangan antara rugi energi dan keandalan lonjakan tegangan.</p>
  <h4>Poin bahasan</h4><p>Menaikkan $R_G$ memperlambat transisi sehingga $E_{\mathrm{on}}$ naik; tetapi *turn-on* lebih lambat menurunkan puncak arus pemulihan dioda $I_{\mathrm{rrm}}$, meminimalkan derau EMI.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{G,\mathrm{ref}}=12\,\Omega$ adalah kondisi uji dasar pada <code>IKW40N120T2</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi cepat dekat nilai referensi, gunakan kurva *Switching Energy vs Gate Resistor* dari datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code>, rugi $E_{\mathrm{on}}$ ($E_{\mathrm{ts}}-E_{\mathrm{off}}=8{,}3-3{,}8=4{,}5\,\mathrm{mJ}$ @ $175^\circ\mathrm{C}$) lebih besar daripada $E_{\mathrm{off}}$ ($3{,}8\,\mathrm{mJ}$). Jika menaikkan $R_G$ dari $12\,\Omega$ ke $24\,\Omega$ menyebabkan $E_{\mathrm{on}}$ naik $25\%$ dan $E_{\mathrm{off}}$ naik $10\%$, maka $E_{\mathrm{ts}}$ baru menjadi $5{,}625+4{,}18=9{,}805\,\mathrm{mJ}$. Latihan: hitung tambahan daya rugi pada $f_s=8\,\mathrm{kHz}$ (kunci: $(9{,}805-8{,}3)\times 8 = 12{,}04\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas *active gate driving* bertingkat untuk IGBT modul besar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan resistor gate asimetris pada Bab 17. Sumber: Datasheet IKW40N120T2 (Infineon TrenchStop 2); Baliga (2008) Bab 9.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R_G$ $1\,\Omega$ pada IGBT $1200\,\mathrm{V}$ sehingga memicu lonjakan $L_E \mathrm{d}i/\mathrm{d}t$ dan *ringing* gate.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perbandingan Kuantitatif MOSFET vs. IGBT Berdasarkan Tegangan dan Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Menyusun kerangka objektif pemilihan antara MOSFET dan IGBT berbasis titik silang rugi konduksi dan pensakelaran.</p>
  <details>
  <summary><h3>A. Batas tegangan keputusan: <200V, 200–600V, dan >600V</h3></summary>
  <p><strong>Catatan:</strong> Memetakan zona dominan berdasarkan fisika resistansi unipolar versus modulasi konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeliminasi kandidat yang tidak masuk akal berdasarkan tegangan bus sistem.</p>
  <h4>Poin bahasan</h4><p>Di bawah $200\,\mathrm{V}$, MOSFET unggul mutlak karena $R_{\mathrm{DS(on)}}$ sangat kecil (tanpa *offset* $V_{\mathrm{CE0}}$). Di $200\text{–}600\,\mathrm{V}$, keduanya bersaing ketat (MOSFET menang di frekuensi tinggi, IGBT di arus besar). Di atas $600\,\mathrm{V}$ pada silikon konvensional, IGBT mendominasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan bus nominal harus dikalikan faktor keamanan derating $1{,}25\text{–}1{,}4$ sebelum memilih kelas $V_{\mathrm{DSS}}$ atau $V_{\mathrm{CE}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rugi konduksi murni: IGBT lebih rendah bila $V_{\mathrm{CE(sat)}} < I_{\mathrm{rms}} R_{\mathrm{DS(on)}}(T_J)$ (untuk $D=1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan <code>IRFP460</code> panas ($R_{125}\approx 0{,}54\,\Omega$) terhadap IGBT ($V_{\mathrm{CE(sat)}}=1{,}75\,\mathrm{V}$): titik silang arus DC adalah $I = 1{,}75/0{,}54 = 3{,}24\,\mathrm{A}$. Di atas $3{,}24\,\mathrm{A}$, IGBT mulai unggul pada rugi konduksi. Latihan: hitung titik silang arus terhadap <code>IRF540N</code> panas ($R_{125}\approx 0{,}083\,\Omega$, kunci: $21{,}1\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat *wide bandgap* SiC/GaN pada rentang $650\text{–}1200\,\mathrm{V}$.</p>
  <h4>Keterkaitan</h4><p>Mempertajam peta awal Bab 1.D dengan angka komponen nyata. Sumber: Erickson & Maksimović (2020) Bab 4.2 & 4.3.4; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan rugi konduksi menggunakan $R_{\mathrm{DS(on)}}$ pada $25^\circ\mathrm{C}$ dan $V_{\mathrm{CE(sat)}}$ pada $25^\circ\mathrm{C}$ tanpa memperhatikan suhu kerja.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung frekuensi silang f_cross MOSFET vs. IGBT</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara eksak pada frekuensi berapa keunggulan konduksi IGBT habis dimakan oleh *tail current*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung frekuensi silang $f_{\mathrm{cross}}$ dari data $P_{\mathrm{cond}}$ dan $E_{\mathrm{sw}}$.</p>
  <h4>Poin bahasan</h4><p>Pada frekuensi rendah rugi konduksi mendominasi (menguntungkan IGBT di tegangan tinggi); pada frekuensi tinggi rugi pensakelaran mendominasi (menguntungkan MOSFET yang tanpa *tail current*).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\mathrm{cross}} = \frac{P_{\mathrm{cond,M}} - P_{\mathrm{cond,IGBT}}}{E_{\mathrm{sw,IGBT}} - E_{\mathrm{sw,M}}}$ bila kedua suku pembilang dan penyebut positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan ketidaksamaan $P_{\mathrm{cond,M}} + E_{\mathrm{sw,M}} f_s < P_{\mathrm{cond,IGBT}} + E_{\mathrm{sw,IGBT}} f_s$ untuk memilih MOSFET.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{bus}}=400\,\mathrm{V}, I=15\,\mathrm{A}, D=0{,}5$: anggap MOSFET memikul $P_{\mathrm{cond,M}}=60\,\mathrm{W}$ dan $E_{\mathrm{sw,M}}=0{,}3\,\mathrm{mJ}$, sedangkan IGBT memikul $P_{\mathrm{cond,IGBT}}=15\,\mathrm{W}$ dan $E_{\mathrm{sw,IGBT}}=2{,}1\,\mathrm{mJ}$. Maka $f_{\mathrm{cross}} = (60-15)/(0{,}0021-0{,}0003) = 45/0{,}0018 = 25\,\mathrm{kHz}$. Latihan: jika $E_{\mathrm{sw,IGBT}}$ turun menjadi $1{,}2\,\mathrm{mJ}$, hitung $f_{\mathrm{cross}}$ baru (kunci: $50\,\mathrm{kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $P_{\mathrm{sw}}$ proporsional linier terhadap $f_s$ (pensakelaran keras).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bantu utama dalam studi kasus pemilihan di Bab 21. Sumber: Erickson & Maksimović (2020) Bab 4.2 & 4.3.4; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih IGBT pada frekuensi $100\,\mathrm{kHz}$ untuk pensakelaran keras tanpa menghitung $f_{\mathrm{cross}}$.</p>
  </details>
  <details>
  <summary><h3>C. Dampak siklus kerja D pada pilihan MOSFET versus IGBT</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana beban arus puncak pendek (duty kecil) berbeda dari beban arus rata-rata besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah duty kecil menguntungkan IGBT atau MOSFET berdasarkan rasio $I_{\mathrm{rms}}^2 / I_{\mathrm{avg}}$.</p>
  <h4>Poin bahasan</h4><p>Untuk gelombang pulsa amplitudo $I_{\mathrm{pk}}$ dan duty $D$: $I_{\mathrm{avg}} = D I_{\mathrm{pk}}$ sedangkan $I_{\mathrm{rms}}^2 = D I_{\mathrm{pk}}^2$. Jadi rasio rugi konduksi tetap ditentukan oleh perbandingan $V_{\mathrm{CE(sat)}}(I_{\mathrm{pk}})$ terhadap $I_{\mathrm{pk}} R_{\mathrm{DS(on)}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor bentuk (*form factor*) arus $k_F = I_{\mathrm{rms}}/I_{\mathrm{avg}} = 1/\sqrt{D}$ meningkat drastis saat $D$ kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $P_{\mathrm{cond,M}} = D I_{\mathrm{pk}}^2 R_{\mathrm{DS(on)}}$ dengan $P_{\mathrm{cond,IGBT}} = D(V_{\mathrm{CE0}} I_{\mathrm{pk}} + r_{\mathrm{CE}} I_{\mathrm{pk}}^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I_{\mathrm{pk}}=20\,\mathrm{A}, D=0{,}1$: $I_{\mathrm{avg}}=2\,\mathrm{A}$, $I_{\mathrm{rms}}^2=40\,\mathrm{A^2}$. MOSFET ($R=0{,}25\,\Omega$) membuang $40\times 0{,}25=10\,\mathrm{W}$. IGBT ($V_{\mathrm{CE0}}=1{,}0\,\mathrm{V}, r_{\mathrm{CE}}=0{,}03\,\Omega$) membuang $1{,}0\times 2 + 0{,}03\times 40 = 3{,}2\,\mathrm{W}$. Latihan: hitung keduanya jika $I_{\mathrm{pk}}=4\,\mathrm{A}, D=0{,}5$ (kunci: MOSFET $2\,\mathrm{W}$, IGBT $2{,}24\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan *ripple* segitiga induktor (akan dibahas pada Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjembatani analisis gelombang arus di Bab 13. Sumber: Erickson & Maksimović (2020) Bab 4.2 & 4.3.4; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai arus rata-rata $I_{\mathrm{avg}}$ yang dikuadratkan dalam rumus $I^2 R_{\mathrm{DS(on)}}$ MOSFET.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi beban ringan versus beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa MOSFET berjaya pada efisiensi beban ringan sedangkan IGBT unggul pada arus puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kurva efisiensi MOSFET dan IGBT dari $10\%$ hingga $100\%$ beban nominal.</p>
  <h4>Poin bahasan</h4><p>Pada beban ringan, jatuh tegangan konstan $V_{\mathrm{CE0}}$ membuat rugi IGBT turun hanya secara linier terhadap arus, sedangkan rugi MOSFET ($I^2 R_{\mathrm{DS(on)}}$) turun secara kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi beban parsial bergantung pada perbandingan rugi tetap ($P_{\mathrm{sw}} + P_{\mathrm{gate}}$), rugi linier ($V_{\mathrm{CE0}} I$), dan rugi kuadratik ($I^2 R$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio rugi konduksi terhadap daya beban pada arus $I$: MOSFET $\propto I$, IGBT $\propto (V_{\mathrm{CE0}}/V_{\mathrm{bus}} + r_{\mathrm{CE}} I / V_{\mathrm{bus}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $I=5\,\mathrm{A}, V_{\mathrm{bus}}=400\,\mathrm{V}, D=0{,}5$: MOSFET ($R=0{,}25\,\Omega$) membuang $3{,}13\,\mathrm{W}$ ($0{,}31\%$ dari $1\,\mathrm{kW}$), sedangkan IGBT ($V_{\mathrm{CE0}}=1{,}0\,\mathrm{V}, r_{\mathrm{CE}}=0{,}03\,\Omega$) membuang $2{,}88\,\mathrm{W}$. Pada $I=1\,\mathrm{A}$: MOSFET hanya $0{,}125\,\mathrm{W}$, IGBT masih $0{,}515\,\mathrm{W}$. Latihan: hitung rasio rugi pada $I=2\,\mathrm{A}, D=0{,}5$ (kunci: MOSFET $0{,}5\,\mathrm{W}$ vs IGBT $1{,}06\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi berfokus pada sakelar; tidak mencakup rugi inti trafo atau induktor.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan perhitungan rugi konduksi gelombang penuh di Bab 13. Sumber: Erickson & Maksimović (2020) Bab 4.2 & 4.3.4; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoptimalkan pilihan sakelar untuk $100\%$ beban padahal sistem sering bekerja di $20\text{–}40\%$ beban.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan biaya, kekokohan, dan ketersediaan driver</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan dimensi rekayasa nyata selain angka rugi listrik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang persyaratan catu daya gate bipolar, proteksi hubung singkat (*desat*), dan biaya total BOM.</p>
  <h4>Poin bahasan</h4><p>IGBT $1200\,\mathrm{V}$ memiliki ketahanan hubung singkat $t_{\mathrm{SC}}=10\,\mathrm{\mu s}$ (<code>IKW40N120T2</code>), tetapi sering membutuhkan driver $+15/-8\,\mathrm{V}$ dan deteksi *desaturation*. MOSFET memerlukan tegangan mati $0\,\mathrm{V}$ yang lebih sederhana untuk tegangan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total implementasi mencakup harga sakelar, harga *heatsink*, dan kompleksitas rangkaian gate driver.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kelayakan teknik = kepatuhan margin tegangan + margin termal + kesederhanaan proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aplikasi *drive* industri $600\,\mathrm{V_{DC}}$ yang menuntut proteksi hubung singkat motor, IGBT <code>IKW40N120T2</code> ($t_{\mathrm{SC}}=10\,\mathrm{\mu s}$) lebih mudah dilindungi dibanding MOSFET biasa yang dapat meledak dalam $<2\,\mathrm{\mu s}$ saat arus tembus besar. Latihan: sebutkan dua komponen tambahan yang sering diperlukan IGBT namun jarang pada MOSFET $100\,\mathrm{V}$ (kunci: rel mati negatif dan proteksi *desat*).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan harga pasar harian yang berubah-ubah.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembahasan proteksi hubung singkat di Bab 18. Sumber: Erickson & Maksimović (2020) Bab 4.2 & 4.3.4; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen dengan rugi paling kecil tanpa memperhitungkan kebutuhan catu daya isolasi negatif dan proteksi *short-circuit*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perhitungan Rugi Konduksi (P_cond) pada Berbagai Bentuk Gelombang Arus</h2></summary>
<p><strong>Catatan:</strong> Menurunkan rumus $I_{\mathrm{avg}}$ dan $I_{\mathrm{rms}}$ untuk bentuk gelombang persegi, trapesium, dan setengah sinus agar tidak salah menghitung daya panas.</p>
  <details>
  <summary><h3>A. Rugi konduksi gelombang persegi ber-duty cycle D</h3></summary>
  <p><strong>Catatan:</strong> Bentuk gelombang paling dasar untuk beban resistif atau induktor sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $I_{\mathrm{avg}}$, $I_{\mathrm{rms}}$, dan $P_{\mathrm{cond}}$ MOSFET/IGBT untuk pulsa arus rata.</p>
  <h4>Poin bahasan</h4><p>Arus bernilai konstan $I_0$ selama $D T_s$ dan $0$ selama $(1-D)T_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\mathrm{avg}} = D I_0$ dan $I_{\mathrm{rms}} = I_0\sqrt{D}$, sehingga $I_{\mathrm{rms}}^2 = D I_0^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>MOSFET: $P_{\mathrm{cond,M}} = D I_0^2 R_{\mathrm{DS(on)}}(T_J)$. IGBT: $P_{\mathrm{cond,IGBT}} = D I_0(V_{\mathrm{CE0}} + r_{\mathrm{CE}} I_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRF540N</code> panas ($R_{125}=0{,}083\,\Omega$) dengan $I_0=18\,\mathrm{A}$ dan $D=0{,}4$: $I_{\mathrm{rms}}^2 = 0{,}4\times 324 = 129{,}6\,\mathrm{A^2}$, sehingga $P_{\mathrm{cond}} = 129{,}6\times 0{,}083 = 10{,}76\,\mathrm{W}$. Latihan: hitung $P_{\mathrm{cond}}$ jika keliru memakai $I_{\mathrm{avg}}^2 R$ (kunci: $7{,}2^2\times 0{,}083 = 4{,}30\,\mathrm{W}$, meleset $>2{,}5\times$ lebih kecil!).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan penurunan *ripple* arus (lihat Subbab 13.B).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan dengan bentuk trapesium pada Subbab 13.B. Sumber: Erickson & Maksimović (2020) Bab 3.5 & 4.2; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan arus rata-rata $I_{\mathrm{avg}}^2 R_{\mathrm{DS(on)}}$ alih-alih $I_{\mathrm{rms}}^2 R_{\mathrm{DS(on)}}$.</p>
  </details>
  <details>
  <summary><h3>B. Rugi konduksi gelombang trapesium (arus dengan ripple)</h3></summary>
  <p><strong>Catatan:</strong> Menangani pulsa arus yang naik linier dari $I_{\min}$ ke $I_{\max}$ selama durasi $D T_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $I_{\mathrm{rms}}$ tepat untuk pulsa trapesium tanpa mengasumsikan *ripple* nol.</p>
  <h4>Poin bahasan</h4><p>Bentuk trapesium muncul pada hampir setiap sakelar yang mengemudikan beban induktif periodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rata-rata pulsa $I_0 = \frac{I_{\min}+I_{\max}}{2}$ dan *ripple* puncak-ke-puncak $\Delta I = I_{\max}-I_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_{\mathrm{avg}} = D I_0$, sedangkan $I_{\mathrm{rms}}^2 = D\left(I_0^2 + \frac{\Delta I^2}{12}\right) = \frac{D}{3}\left(I_{\min}^2 + I_{\min} I_{\max} + I_{\max}^2\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $D=0{,}5$, $I_{\min}=6\,\mathrm{A}$, $I_{\max}=14\,\mathrm{A}$ ($I_0=10\,\mathrm{A}, \Delta I=8\,\mathrm{A}$). Maka $I_{\mathrm{rms}}^2 = 0{,}5(100 + 64/12) = 0{,}5\times 105{,}33 = 52{,}67\,\mathrm{A^2}$. Jika $R=0{,}20\,\Omega$, $P_{\mathrm{cond}}=10{,}53\,\mathrm{W}$. Latihan: hitung $I_{\mathrm{rms}}^2$ untuk arus segitiga ($I_{\min}=0, I_{\max}=20\,\mathrm{A}, D=0{,}5$, kunci: $66{,}67\,\mathrm{A^2}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis bentuk gelombang arus sakelar; perancangan nilai induktor dibahas di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan analisis rugi pensakelaran pada arus lembah ($I_{\min}$) dan puncak ($I_{\max}$) di Bab 14. Sumber: Erickson & Maksimović (2020) Bab 3.5 & 4.2; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $\Delta I^2/12$ saat bekerja pada mode batas/terputus di mana $\Delta I \ge 2 I_0$.</p>
  </details>
  <details>
  <summary><h3>C. Rugi konduksi gelombang setengah sinus (aplikasi inverter)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi rata-rata satu siklus fundamental ketika arus beban berbentuk sinusoidal terpotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengalkulasi $I_{\mathrm{avg}}$ dan $I_{\mathrm{rms}}$ untuk sakelar yang menghantar setengah siklus sinus.</p>
  <h4>Poin bahasan</h4><p>Pada penggerak beban AC atau jembatan H sinusoidal, setiap sakelar memikul setengah gelombang sinus selama setengah periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk arus puncak $\hat{I}$ dengan *duty* sinusoidal $m \sin(\omega t)$ (atau konduksi penuh $180^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setengah sinus murni: $I_{\mathrm{avg}} = \frac{\hat{I}}{\pi}$ dan $I_{\mathrm{rms}} = \frac{\hat{I}}{2}$ ($I_{\mathrm{rms}}^2 = \frac{\hat{I}^2}{4}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\hat{I}=20\,\mathrm{A}$: $I_{\mathrm{avg}}=20/\pi \approx 6{,}37\,\mathrm{A}$ dan $I_{\mathrm{rms}}=20/2=10\,\mathrm{A}$. Untuk IGBT (<code>IKW40N120T2</code>, $V_{\mathrm{CE0}}=1{,}0\,\mathrm{V}, r_{\mathrm{CE}}=0{,}0325\,\Omega$), $P_{\mathrm{cond}} = 1{,}0\times 6{,}37 + 0{,}0325\times 100 = 9{,}62\,\mathrm{W}$. Latihan: hitung $P_{\mathrm{cond}}$ MOSFET dengan $R=0{,}10\,\Omega$ pada $\hat{I}=20\,\mathrm{A}$ (kunci: $10\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks modulasi SPWM kompleks dan faktor daya $\cos\varphi$.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada kalkulasi anggaran termal sakelar di Bab 19. Sumber: Erickson & Maksimović (2020) Bab 3.5 & 4.2; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai $I_{\mathrm{rms}}=\hat{I}/\sqrt{2}$ untuk satu sakelar yang hanya menghantar setengah siklus.</p>
  </details>
  <details>
  <summary><h3>D. Rugi konduksi dioda antiparalel dan penyearah sinkron</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rugi saat arus balik melewati dioda versus kanal MOSFET.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengalkulasi penghematan rugi konduksi ketika menggunakan *synchronous conduction*.</p>
  <h4>Poin bahasan</h4><p>IGBT memerlukan dioda antiparalel ($V_F I_{\mathrm{avg}} + r_D I_{\mathrm{rms}}^2$); MOSFET dapat menyalakan kanalnya sehingga arus balik mengalir melewati $R_{\mathrm{DS(on)}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik silang dioda versus kanal MOSFET terjadi saat $I_D = V_F / R_{\mathrm{DS(on)}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hemat daya = $P_{\mathrm{dioda}} - P_{\mathrm{kanal}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRF540N</code> panas ($R=0{,}083\,\Omega$) dan dioda tubuh ($V_{\mathrm{SD}}=1{,}0\,\mathrm{V}$), pada $I=8\,\mathrm{A}$ ($D_{\mathrm{rev}}=0{,}5$): rugi dioda $1{,}0\times 8\times 0{,}5=4{,}0\,\mathrm{W}$, sedangkan rugi kanal $0{,}5\times 64\times 0{,}083=2{,}66\,\mathrm{W}$ (hemat $1{,}34\,\mathrm{W}$). Latihan: hitung titik silang arus (kunci: $1{,}0/0{,}083 \approx 12{,}05\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas waktu mati optimal untuk menghindari *shoot-through*.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan dioda tubuh Bab 9.A. Sumber: Erickson & Maksimović (2020) Bab 3.5 & 4.2; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira dioda antiparalel IGBT bebas rugi daya karena hanya menghantar arus *freewheeling*.</p>
  </details>
  <details>
  <summary><h3>E. Lembar kerja audit rugi konduksi dan verifikasi batas arus</h3></summary>
  <p><strong>Catatan:</strong> Prosedur sistematis menghitung $P_{\mathrm{cond}}$ pada suhu kerja terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur lima langkah untuk memvalidasi rugi konduksi tanpa melewatkan koreksi suhu.</p>
  <h4>Poin bahasan</h4><p>Langkah: (1) tentukan bentuk gelombang arus, (2) hitung $I_{\mathrm{avg}}$ dan $I_{\mathrm{rms}}$, (3) ambil $R_{\mathrm{DS(on)}}$ atau $V_{\mathrm{CE(sat)}}$ pada $T_{J,\mathrm{op}}$, (4) hitung $P_{\mathrm{cond}}$, (5) periksa konsistensi suhu junction.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin desain yang baik mensyaratkan $T_J \le T_{J,\max} - 25^\circ\mathrm{C}$ pada kondisi beban penuh dan suhu ambien tertinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh nilai $P_{\mathrm{cond}}$ wajib dijumlahkan bersama $P_{\mathrm{sw}}$ dan $P_{\mathrm{gate}}$ sebelum uji termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IRFP460</code>, $I_{\mathrm{rms}}=7\,\mathrm{A}, R_{25}=0{,}27\,\Omega$, diasumsikan $R_{125}=0{,}54\,\Omega$: $P_{\mathrm{cond}} = 49\times 0{,}54 = 26{,}46\,\mathrm{W}$. Latihan: jika menggunakan $T_J$ terukur $100^\circ\mathrm{C}$ ($R_{100}=0{,}45\,\Omega$), hitung $P_{\mathrm{cond}}$ (kunci: $22{,}05\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi menggunakan lembar data pabrikan tanpa simulasi SPICE transien.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung penjumlahan rugi total pada Bab 14 dan 19. Sumber: Erickson & Maksimović (2020) Bab 3.5 & 4.2; Rashid (2014) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan $P_{\mathrm{cond}}$ total sistem dari satu sakelar saja lupa mengalikan jumlah sakelar aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perhitungan Rugi Pensakelaran (P_sw) pada Beban Induktif Terjepit</h2></summary>
<p><strong>Catatan:</strong> Menguraikan enam komponen rugi dinamis yang tumbuh sebanding dengan frekuensi pensakelaran $f_s$.</p>
  <details>
  <summary><h3>A. Model segitiga tumpang tindih tegangan dan arus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi transisi *turn-on* dan *turn-off* untuk beban induktif terjepit (*clamped inductive load*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P_{\mathrm{on}}$ dan $P_{\mathrm{off}}$ dari tegangan bus, arus beban, dan waktu transisi $t_{ri}, t_{fv}, t_{rv}, t_{fi}$.</p>
  <h4>Poin bahasan</h4><p>Pada beban induktif, arus naik dulu sebelum tegangan jatuh saat *turn-on*; tegangan naik dulu sebelum arus turun saat *turn-off*.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas area segitiga di bawah kurva $v(t)\cdot i(t)$: $E_{\mathrm{on,ov}} = \frac{1}{2} V_{\mathrm{bus}} I_L (t_{ri} + t_{fv})$ dan $E_{\mathrm{off,ov}} = \frac{1}{2} V_{\mathrm{bus}} I_L (t_{rv} + t_{fi})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\mathrm{sw,ov}} = \frac{1}{2} V_{\mathrm{bus}} I_L (t_{ri} + t_{fv} + t_{rv} + t_{fi}) f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{bus}}=300\,\mathrm{V}, I_L=10\,\mathrm{A}, f_s=50\,\mathrm{kHz}$ dengan $t_{ri}=25\,\mathrm{ns}, t_{fv}=65\,\mathrm{ns}, t_{rv}=80\,\mathrm{ns}, t_{fi}=30\,\mathrm{ns}$: jumlah waktu $200\,\mathrm{ns}$, maka $P_{\mathrm{sw,ov}} = 0{,}5\times 300\times 10\times 200\times 10^{-9}\times 50\times 10^3 = 15{,}0\,\mathrm{W}$. Latihan: hitung jika $f_s$ digandakan ke $100\,\mathrm{kHz}$ (kunci: $30{,}0\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan rugi $Q_{rr}$, rugi $C_{\mathrm{oss}}$, dan *tail current* IGBT.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan empat interval transien pada Bab 8. Sumber: Erickson & Maksimović (2020) Bab 4.3.1–4.3.4; Datasheet IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor $\frac{1}{2}$ sehingga rugi pensakelaran membengkak dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi waktu t_fv dan t_rv dari muatan Q_gd</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data driver ($V_{\mathrm{drv}}, R_G$) langsung ke waktu jatuh/naik tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi waktu transisi $t_{fv}$ dan $t_{rv}$ secara mandiri tanpa bergantung pada angka uji resistif datasheet.</p>
  <h4>Poin bahasan</h4><p>Selama dataran *Miller*, tegangan gate tertahan pada $V_{\mathrm{pl}}$, sehingga arus gate hampir konstan mengisi/mengosongkan $Q_{\mathrm{gd}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{G,\mathrm{tot}} = R_{G,\mathrm{int}} + R_{G,\mathrm{ext}} + R_{\mathrm{drv}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$t_{fv} \approx \frac{Q_{\mathrm{gd}}\,R_{G,\mathrm{tot,on}}}{V_{\mathrm{drv}} - V_{\mathrm{pl}}}$ dan $t_{rv} \approx \frac{Q_{\mathrm{gd}}\,R_{G,\mathrm{tot,off}}}{V_{\mathrm{pl}} - V_{\mathrm{off}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $Q_{\mathrm{gd}}=50\,\mathrm{nC}, V_{\mathrm{drv}}=12\,\mathrm{V}, V_{\mathrm{off}}=0\,\mathrm{V}, V_{\mathrm{pl}}=5\,\mathrm{V}, R_{G,\mathrm{tot}}=14\,\Omega$: $t_{fv} = 50\times 10^{-9}\times 14 / 7 = 100\,\mathrm{ns}$; $t_{rv} = 50\times 10^{-9}\times 14 / 5 = 140\,\mathrm{ns}$. Latihan: hitung $t_{rv}$ jika $R_{G,\mathrm{tot,off}}$ diturunkan ke $7\,\Omega$ (kunci: $70\,\mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan penurunan $I_G$ akibat induktansi $L_s$ bersama.</p>
  <h4>Keterkaitan</h4><p>Menjadi input kuantitatif rumus Subbab 14.A dan pemilihan $R_G$ Bab 17. Sumber: Erickson & Maksimović (2020) Bab 4.3.1–4.3.4; Datasheet IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan resistansi gate internal chip ($R_{G,\mathrm{int}}$) dan resistansi output driver ($R_{\mathrm{drv}}$) dalam $R_{G,\mathrm{tot}}$.</p>
  </details>
  <details>
  <summary><h3>C. Rugi kapasitansi keluaran P_oss saat turn-on keras</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi tersimpan dalam $C_{\mathrm{oss}}$ yang terbuang menjadi panas di kanal MOSFET setiap kali menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi rugi kapasitif $P_{\mathrm{oss}}$ pada pensakelaran keras tegangan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada *hard switching*, energi $E_{\mathrm{oss}}$ yang terakumulasi di $C_{\mathrm{oss}}$ saat kondisi mati seluruhnya dihubung-singkatkan melalui kanal MOSFET ketika *turn-on*.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\mathrm{oss}} = E_{\mathrm{oss}} f_s = \frac{1}{2} C_{\mathrm{oss(er)}} V_{\mathrm{bus}}^2 f_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan memakai $C_{\mathrm{oss(er)}}$ (berbasis energi pada $V_{\mathrm{bus}}$), bukan $C_{\mathrm{oss}}(25\,\mathrm{V})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{bus}}=400\,\mathrm{V}, C_{\mathrm{oss(er)}}=150\,\mathrm{pF}, f_s=100\,\mathrm{kHz}$: $E_{\mathrm{oss}}=0{,}5\times 150\times 10^{-12}\times 160\,000 = 12\,\mathrm{\mu J}$, sehingga $P_{\mathrm{oss}}=12\,\mathrm{\mu J}\times 100\,\mathrm{kHz}=1{,}2\,\mathrm{W}$. Latihan: hitung $P_{\mathrm{oss}}$ bila $V_{\mathrm{bus}}$ dinaikkan ke $500\,\mathrm{V}$ (kunci: $1{,}875\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemulihan energi $E_{\mathrm{oss}}$ pada *Zero-Voltage Switching* (ZVS).</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan sifat nonlinier $C_{\mathrm{oss}}$ pada Bab 7.B. Sumber: Erickson & Maksimović (2020) Bab 4.3.1–4.3.4; Datasheet IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pertumbuhan kuadratik $P_{\mathrm{oss}} \propto V_{\mathrm{bus}}^2$ saat menaikkan tegangan bus.</p>
  </details>
  <details>
  <summary><h3>D. Rugi daya penggerak gate P_gate</h3></summary>
  <p><strong>Catatan:</strong> Menghitung disipasi energi di resistor gate dan IC driver (bukan di *die* sakelar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan daya yang terbuang di IC/resistor driver dari daya panas di *junction* MOSFET/IGBT.</p>
  <h4>Poin bahasan</h4><p>Energi sebesar $Q_g \Delta V_G$ ditarik dari catu driver per siklus; hampir seluruhnya terdisipasi di $R_{\mathrm{drv}}, R_{G,\mathrm{ext}}$, dan $R_{G,\mathrm{int}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\mathrm{gate}} = Q_g (V_{\mathrm{drv}} - V_{\mathrm{off}}) f_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian daya di resistor eksternal: $P_{RG} = P_{\mathrm{gate}}\frac{R_{G,\mathrm{ext}}}{R_{G,\mathrm{tot}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}$), $V_{\mathrm{drv}}=12\,\mathrm{V}, V_{\mathrm{off}}=0\,\mathrm{V}, f_s=100\,\mathrm{kHz}$: $P_{\mathrm{gate}} = 210\times 10^{-9}\times 12\times 10^5 = 0{,}252\,\mathrm{W}$. Jika $R_{G,\mathrm{ext}}=10\,\Omega$ dari $R_{G,\mathrm{tot}}=15\,\Omega$, resistor memikul $0{,}168\,\mathrm{W}$ (perlu paket 0805/1206 atau $0{,}25\,\mathrm{W}$). Latihan: hitung $P_{\mathrm{gate}}$ untuk <code>IKW40N120T2</code> ($Q_g=192\,\mathrm{nC}$) dengan $+15/-8\,\mathrm{V}$ ($\Delta V=23\,\mathrm{V}$) di $f_s=20\,\mathrm{kHz}$ (kunci: $0{,}0883\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Daya $P_{\mathrm{gate}}$ terbagi antara IC driver dan $R_G$; tidak masuk seluruhnya ke $T_J$ MOSFET.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan daya watt resistor gate pada Bab 17. Sumber: Erickson & Maksimović (2020) Bab 4.3.1–4.3.4; Datasheet IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor SMD 0402 ($0{,}0625\,\mathrm{W}$) untuk mengemudikan MOSFET $Q_g$ besar pada frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Rugi pemulihan balik dan ekor IGBT dalam anggaran total</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan $P_{\mathrm{rr}}$ dan $E_{\mathrm{off}}$ ekor agar tidak ada rugi yang terlewat atau dihitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel penjumlahan rugi pensakelaran total yang bersih untuk MOSFET maupun IGBT.</p>
  <h4>Poin bahasan</h4><p>Untuk MOSFET: $P_{\mathrm{sw,total}} = P_{\mathrm{sw,ov}} + P_{\mathrm{oss}} + P_{\mathrm{rr,sw}} + P_{\mathrm{dt}}$. Untuk IGBT: gunakan $E_{\mathrm{ts}}(T_J)$ datasheet yang sudah memasukkan $E_{\mathrm{on}}$, $E_{\mathrm{off}}$ ekor, dan pemulihan dioda.</p>
  <h4>Definisi &amp; notasi</h4><p>Double-counting terjadi bila $P_{\mathrm{rr}}$ ditambahkan lagi di atas $E_{\mathrm{ts}}$ yang bertanda *includes diode recovery*.</p>
  <h4>Rumus &amp; prosedur</h4><p>IGBT: $P_{\mathrm{total}} = P_{\mathrm{cond,IGBT}} + P_{\mathrm{sw,IGBT}} + P_{\mathrm{cond,diode}} + P_{\mathrm{rec,diode}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> ($600\,\mathrm{V}, 40\,\mathrm{A}, 175^\circ\mathrm{C}$), $E_{\mathrm{ts}}=8{,}3\,\mathrm{mJ}$. Pada $f_s=5\,\mathrm{kHz}$, $P_{\mathrm{sw,IGBT}} = 8{,}3\times 5 = 41{,}5\,\mathrm{W}$ (sudah termasuk pemulihan balik dioda). Jangan tambahkan lagi $Q_{rr} V f_s$ ke angka IGBT ini. Latihan: hitung $P_{\mathrm{sw,IGBT}}$ pada $f_s=12\,\mathrm{kHz}$ (kunci: $99{,}6\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pensakelaran lunak (ZVS/ZCS).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan evaluasi datasheet <code>IKW40N120T2</code> (Bab 11.D). Sumber: Erickson & Maksimović (2020) Bab 4.3.1–4.3.4; Datasheet IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi pemulihan dioda pada perhitungan MOSFET atau menghitungnya dua kali pada IGBT.</p>
  </details>
  <details>
  <summary><h3>F. Efisiensi versus frekuensi pensakelaran</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kurva batas frekuensi maksimum akibat dominasi $P_{\mathrm{sw}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan frekuensi pensakelaran optimum agar rugi sakelar tidak melampaui anggaran termal.</p>
  <h4>Poin bahasan</h4><p>Karena $P_{\mathrm{cond}}$ relatif tetap terhadap $f_s$ sedangkan $P_{\mathrm{sw}} \propto f_s$, efisiensi menurun tajam saat melewati frekuensi di mana $P_{\mathrm{sw}} = P_{\mathrm{cond}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi batas termal: $f_{s,\max} = \frac{P_{\mathrm{budget}} - P_{\mathrm{cond}}}{E_{\mathrm{sw,total}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah penurunan ukuran komponen pasif di sistem luar sepadan dengan lonjakan biaya *heatsink* akibat $P_{\mathrm{sw}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika anggaran termal sakelar $P_{\mathrm{budget}}=50\,\mathrm{W}$, $P_{\mathrm{cond}}=20\,\mathrm{W}$, dan $E_{\mathrm{sw,total}}=1{,}5\,\mathrm{mJ}$, maka $f_{s,\max} = (50-20)/0{,}0015 = 20\,\mathrm{kHz}$. Latihan: hitung $f_{s,\max}$ jika $E_{\mathrm{sw,total}}$ diperkecil ke $0{,}6\,\mathrm{mJ}$ (kunci: $50\,\mathrm{kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang ukuran induktor/kapasitor sistem (cakupan Buku 20).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 19 (desain termal). Sumber: Erickson & Maksimović (2020) Bab 4.3.1–4.3.4; Datasheet IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan frekuensi dua kali lipat tanpa menguji ulang apakah $P_{\mathrm{sw}}$ melampaui kapasitas *heatsink*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Arsitektur dan Pemilihan IC Penggerak Gate (Gate Driver IC)</h2></summary>
<p><strong>Catatan:</strong> Memilih driver yang tepat untuk menyediakan arus puncak besar, tegangan teratur, dan proteksi UVLO.</p>
  <details>
  <summary><h3>A. Mengapa pin mikrokontroler tidak cukup untuk mengemudikan sakelar daya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya waktu transisi sangat lambat bila memakai driver berarus puluhan mA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara kuantitatif perlunya IC gate driver berarus $1\text{–}4\,\mathrm{A}$.</p>
  <h4>Poin bahasan</h4><p>Pin MCU ($3{,}3\,\mathrm{V}$ atau $5\,\mathrm{V}$, $10\text{–}25\,\mathrm{mA}$) tidak mampu memenuhi $V_{\mathrm{GS}}=10\text{–}15\,\mathrm{V}$ dan memperpanjang durasi *Miller plateau* menjadi puluhan mikrodetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus puncak driver dibutuhkan hanya sesaat selama tepi naik/turun ($I_{\mathrm{peak}} \approx \frac{\Delta V_G}{R_{G,\mathrm{tot}}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu pengisian kasar: $t_{\mathrm{charge}} = \frac{Q_g}{I_{\mathrm{avg,drv}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengisi <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}$) dengan arus $20\,\mathrm{mA}$ membutuhkan $t = 210\,\mathrm{nC}/20\,\mathrm{mA} = 10{,}5\,\mathrm{\mu s}$! Pada $V_{\mathrm{bus}}=300\,\mathrm{V}, I=10\,\mathrm{A}, f_s=20\,\mathrm{kHz}$, bahkan seperempat waktu tersebut ($2{,}6\,\mathrm{\mu s}$) menghasilkan rugi transisi $>78\,\mathrm{W}$ dan membakar MOSFET. Dengan driver $2\,\mathrm{A}$, waktu menyusut $100\times$. Latihan: hitung $t_{\mathrm{charge}}$ dengan driver $1{,}5\,\mathrm{A}$ (kunci: $140\,\mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman timer PWM mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebutuhan $Q_g$ Bab 6–7 dengan spesifikasi <code>IR2110</code> Bab 16. Sumber: Erickson & Maksimović (2020) Bab 4.2.2; Datasheet IR2110 (Infineon).</p>
  <h4>Kesalahan umum</h4><p>Memakai transistor NPN *pull-up* tunggal tanpa *push-pull* sehingga *turn-off* menjadi sangat lambat.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi gate driver: low-side, high-side, half-bridge, dan isolated</h3></summary>
  <p><strong>Catatan:</strong> Memetakan jenis IC penggerak terhadap referensi ground sakelar yang dikemudikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur gate driver yang sesuai dengan letak terminal *source*/*emitter* sakelar.</p>
  <h4>Poin bahasan</h4><p>*Low-side* (source ke GND), *high-side / half-bridge bootstrap* (<code>IR2110</code>/<code>IR2113</code> dengan node $V_S$ mengambang hingga $500\text{–}600\,\mathrm{V}$), dan *isolated gate driver* (isolasi galvanik trafo pulsa atau kapasitif/optik untuk $>600\,\mathrm{V}$).</p>
  <h4>Definisi &amp; notasi</h4><p>CMTI (*Common-Mode Transient Immunity*) mengukur ketahanan driver terisolasi terhadap lonjakan $\mathrm{d}v/\mathrm{d}t$ antar-domain ground (satuan $\mathrm{kV/\mu s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rating $V_{\mathrm{offset}}$ atau isolasi kerja kontinu melampaui $V_{\mathrm{bus,max}} + V_{\mathrm{spike}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bus DC $325\,\mathrm{V}$ ($230\,\mathrm{V_{AC}}$ ter-rectify), <code>IR2110</code> ($500\,\mathrm{V}$ max) atau <code>IR2113</code> ($600\,\mathrm{V}$ max) menyediakan margin tegangan mengambang $V_S$. Untuk bus $800\,\mathrm{V}$ dengan <code>IKW40N120T2</code> ($1200\,\mathrm{V}$), wajib memakai *isolated gate driver* berating $\ge 1200\,\mathrm{V}$ atau *reinforced isolation*. Latihan: pilih jenis driver untuk MOSFET *low-side* $24\,\mathrm{V}$ (kunci: *low-side* non-isolasi sederhana).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi coupler optik atau transformator isolasi gate.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar studi mendalam <code>IR2110</code>/<code>IR2113</code> pada Bab 16. Sumber: Erickson & Maksimović (2020) Bab 4.2.2; Datasheet IR2110 (Infineon).</p>
  <h4>Kesalahan umum</h4><p>Memakai *low-side driver* untuk menggerakkan MOSFET *high-side* yang *source*-nya terangkat ke $V_{\mathrm{bus}}$.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Undervoltage Lockout (UVLO) dan proteksi thermal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sakelar bekerja di daerah linier/saturasi berdaya tinggi saat catu daya naik atau turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan ambang UVLO driver berada di atas batas minimum tegangan gate untuk $R_{\mathrm{DS(on)}}$ penuh.</p>
  <h4>Poin bahasan</h4><p>UVLO memaksa output gate ke LOW saat $V_{\mathrm{CC}}$ atau $V_{\mathrm{BS}}$ di bawah ambang aman (mis. $8\text{–}9\,\mathrm{V}$ untuk MOSFET, $11\text{–}12\,\mathrm{V}$ untuk IGBT) dilengkapi histeresis.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis UVLO ($V_{\mathrm{UVLO+}} - V_{\mathrm{UVLO-}}$) mencegah osilasi nyala-mati cepat saat tegangan catu sedikit turun akibat arus pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $V_{\mathrm{UVLO-}} > V_{\mathrm{pl}}$ (tegangan dataran *Miller*) agar perangkat tidak tersangkut di tengah transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> ($V_{\mathrm{GE(th),max}}=6{,}4\,\mathrm{V}$), jika UVLO driver baru mati di $7{,}5\,\mathrm{V}$, IGBT bisa beroperasi sementara di $V_{\mathrm{GE}}=8\,\mathrm{V}$ dengan rugi konduksi sangat tinggi. Pilih driver ber-UVLO $10{,}5\text{–}12\,\mathrm{V}$ untuk IGBT. Latihan: cek apakah $V_{\mathrm{CC}}=12\,\mathrm{V}$ aman terhadap histeresis *bootstrap* jatuh $1{,}2\,\mathrm{V}$ bila $V_{\mathrm{UVLO-}}=9{,}0\,\mathrm{V}$ (kunci: aman, $10{,}8 > 9{,}0\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas supervisi tegangan sistem daya utama.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain kapasitor *bootstrap* di Bab 16.B. Sumber: Erickson & Maksimović (2020) Bab 4.2.2; Datasheet IR2110 (Infineon).</p>
  <h4>Kesalahan umum</h4><p>Memakai MOSFET standar $10\,\mathrm{V}$ dengan driver yang memiliki UVLO $4{,}5\,\mathrm{V}$ (untuk *logic-level*).</p>
  </details>
  <details>
  <summary><h3>D. Waktu tunda propagasi, delay matching, dan kapasitor decoupling</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi fase kedua kanal jembatan dan kestabilan suplai arus pulsa driver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi *delay matching* dan menentukan ukuran kapasitor *decoupling* lokal $V_{\mathrm{CC}}$.</p>
  <h4>Poin bahasan</h4><p>Datasheet <code>IR2110</code> mencantumkan $t_{\mathrm{on}}=120\,\mathrm{ns}$, $t_{\mathrm{off}}=94\,\mathrm{ns}$, dan *delay matching* $10\,\mathrm{ns}$ max (<code>IR2113</code>: $20\,\mathrm{ns}$ max). Kapasitor keramik X7R diletakkan tepat di pin $V_{\mathrm{CC}}$-COM.</p>
  <h4>Definisi &amp; notasi</h4><p>*Delay matching* adalah selisih waktu propagasi antara kanal *high-side* dan *low-side* yang mengurangi *dead-time* efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{dt,min}} > t_{\mathrm{off,max}} - t_{\mathrm{on,min}} + t_{\mathrm{match}} + t_{\mathrm{margin}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>IR2110</code> menggerakkan <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}$) dengan target riak catu $\Delta V_{\mathrm{CC}} \le 0{,}5\,\mathrm{V}$, kapasitor *decoupling* minimum adalah $C_{\mathrm{VCC}} \ge \frac{10\times Q_g}{\Delta V_{\mathrm{CC}}} = \frac{2{,}1\,\mathrm{\mu C}}{0{,}5\,\mathrm{V}} = 4{,}2\,\mathrm{\mu F}$ (praktik lazim $10\,\mathrm{\mu F}$ + $100\,\mathrm{nF}$ X7R). Latihan: hitung $C_{\mathrm{VCC}}$ minimum untuk $\Delta V_{\mathrm{CC}} \le 1{,}0\,\mathrm{V}$ dengan faktor $10\times$ (kunci: $2{,}1\,\mathrm{\mu F}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas layout empat lapis secara mendalam (lihat Bab 20).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan *bootstrap* di Bab 16. Sumber: Erickson & Maksimović (2020) Bab 4.2.2; Datasheet IR2110 (Infineon).</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor elektrolitik jauh dari IC driver tanpa kapasitor keramik lokal ber-ESR rendah.</p>
  </details>
  <details>
  <summary><h3>E. Daya disipasi internal IC gate driver</h3></summary>
  <p><strong>Catatan:</strong> Memastikan IC driver tidak kepanasan saat menggerakkan MOSFET/IGBT bermuatan gate besar di frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya internal yang terbuang di dalam paket IC driver.</p>
  <h4>Poin bahasan</h4><p>Rugi daya IC driver terdiri dari rugi diam ($I_Q V_{\mathrm{CC}}$) ditambah sebagian rugi pengisian gate yang jatuh di resistansi output internal driver ($R_{\mathrm{drv}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\mathrm{drv,IC}} = V_{\mathrm{CC}} I_Q + \frac{1}{2} Q_g V_{\mathrm{drv}} f_s \left(\frac{R_{\mathrm{on,drv}}}{R_{\mathrm{on,drv}}+R_G} + \frac{R_{\mathrm{off,drv}}}{R_{\mathrm{off,drv}}+R_G}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa $T_{J,\mathrm{drv}} = T_A + R_{\theta JA,\mathrm{drv}} P_{\mathrm{drv,IC}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kanal driver (<code>IR2110</code>) masing-masing menggerakkan <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}, V_{\mathrm{drv}}=12\,\mathrm{V}, f_s=100\,\mathrm{kHz}$). Jika $R_{\mathrm{drv}}=5\,\Omega$ dan $R_{G,\mathrm{ext}}=5\,\Omega$ (pembagian $50\%$), daya gate total per kanal $0{,}252\,\mathrm{W}$ dan IC menyerap $0{,}126\,\mathrm{W}$ per kanal ($0{,}252\,\mathrm{W}$ total + daya diam). Latihan: hitung daya yang diserap IC jika $R_{G,\mathrm{ext}}=0\,\Omega$ (kunci: $0{,}504\,\mathrm{W}$ total untuk dua kanal).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi arus bocor pergeseran level (*level-shifter loss*) pada frekuensi sangat tinggi $>500\,\mathrm{kHz}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan analisis disipasi $R_G$ pada Bab 17. Sumber: Erickson & Maksimović (2020) Bab 4.2.2; Datasheet IR2110 (Infineon).</p>
  <h4>Kesalahan umum</h4><p>Membuang seluruh $R_{G,\mathrm{ext}}$ sehingga $100\%$ panas penggerak masuk ke paket SOIC-16 driver yang kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Topologi Bootstrap Sisi Tinggi dan Studi IR2110/IR2113</h2></summary>
<p><strong>Catatan:</strong> Membedah secara tuntas rangkaian *bootstrap* penggerak *high-side* beserta batas operasi negatif $V_S$ dan siklus kerja maksimum.</p>
  <details>
  <summary><h3>A. Prinsip kerja catu mengambang bootstrap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana $C_{\mathrm{boot}}$ diisi saat sakelar *low-side* nyala dan memasok $V_{\mathrm{BS}}$ saat *high-side* aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri jalur pengisian dan pengosongan kapasitor *bootstrap* dalam satu periode pensakelaran.</p>
  <h4>Poin bahasan</h4><p>Saat sakelar *low-side* ON ($V_S \approx 0\,\mathrm{V}$), $V_{\mathrm{CC}}$ mengisi $C_{\mathrm{boot}}$ melalui dioda cepat $D_{\mathrm{boot}}$ hingga $V_{\mathrm{BS}} \approx V_{\mathrm{CC}} - V_F$. Saat *high-side* ON ($V_S \rightarrow V_{\mathrm{bus}}$), $D_{\mathrm{boot}}$ terbias balik dan $C_{\mathrm{boot}}$ menjadi catu mengambang untuk kanal HO.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsekuensi wajib: topologi *bootstrap* tidak mampu mempertahankan sakelar *high-side* menyala $D=100\%$ terus-menerus tanpa sirkuit *charge pump* tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan pengisian efektif: $V_{\mathrm{BS}} = V_{\mathrm{CC}} - V_{F,D} - I_{\mathrm{charge}} R_{\mathrm{boot}} - V_{\mathrm{on,LS}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_{\mathrm{CC}}=15\,\mathrm{V}$, $V_{F,D}=0{,}8\,\mathrm{V}$, $V_{\mathrm{on,LS}}=0{,}5\,\mathrm{V}$, dan jatuh pada resistor pembatas $0{,}2\,\mathrm{V}$, maka $V_{\mathrm{BS}} = 13{,}5\,\mathrm{V}$. Latihan: hitung $V_{\mathrm{BS}}$ jika memakai $V_{\mathrm{CC}}=12\,\mathrm{V}$ dan dioda Schottky $V_{F,D}=0{,}4\,\mathrm{V}$ ($V_{\mathrm{on,LS}}=0{,}3\,\mathrm{V}$, $R_{\mathrm{boot}}=0$, kunci: $11{,}3\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas catu daya *flyback/push-pull* terisolasi untuk $D=100\%$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan ukuran $C_{\mathrm{boot}}$ pada Subbab 16.B. Sumber: Datasheet IR2110(S)-IR2113(S) (Infineon); Infineon DT98-2 Bootstrap Guide.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan <code>IR2110</code> dapat menyalakan MOSFET *high-side* secara statis (DC) selamanya saat PWM berhenti di HIGH.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan kapasitor bootstrap C_boot</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan anggaran muatan total $Q_{\mathrm{tot}}$ agar tegangan $V_{\mathrm{BS}}$ tidak jatuh menyentuh ambang UVLO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai minimum $C_{\mathrm{boot}}$ berdasarkan $Q_g$, arus diam $I_{\mathrm{QBS}}$, arus bocor, dan waktu nyala maksimum.</p>
  <h4>Poin bahasan</h4><p>Empat sumber penguras muatan selama *high-side* ON: $Q_g$ sakelar, arus diam $I_{\mathrm{QBS}}$ kanal mengambang, arus bocor kapasitor $I_{\mathrm{lk,cap}}$, dan muatan *level-shifter* $Q_{\mathrm{ls}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\mathrm{total}} = Q_g + \frac{I_{\mathrm{QBS}} + I_{\mathrm{lk}}}{f_{\min}} + Q_{\mathrm{ls}}$ (atau gunakan $t_{\mathrm{on,max}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_{\mathrm{boot}} \ge \frac{Q_{\mathrm{total}}}{\Delta V_{\mathrm{BS}}}$, dengan $\Delta V_{\mathrm{BS}} = V_{\mathrm{CC}} - V_F - V_{\mathrm{on,LS}} - V_{\mathrm{UVLO-}}$. Lazimnya kalikan margin $2\text{–}3\times$ (dan gunakan keramik X7R yang sudah dikoreksi *DC bias derating*).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}$), $I_{\mathrm{QBS}}=200\,\mathrm{\mu A}$, $t_{\mathrm{on,max}}=1\,\mathrm{ms}$ ($f_{\min}=1\,\mathrm{kHz}$), dan $\Delta V_{\mathrm{BS}}=1{,}0\,\mathrm{V}$: $Q_{\mathrm{total}} \approx 210\,\mathrm{nC} + 200\,\mathrm{nC} = 410\,\mathrm{nC}$, sehingga $C_{\mathrm{boot}} \ge 0{,}41\,\mathrm{\mu F}$. Dengan margin $3\times$ dan efek bias DC X7R, pilih $2{,}2\,\mathrm{\mu F}$ atau $4{,}7\,\mathrm{\mu F}$. Latihan: hitung $C_{\mathrm{boot}}$ jika $t_{\mathrm{on,max}}$ diperpanjang menjadi $5\,\mathrm{ms}$ (kunci: $Q_{\mathrm{total}}=1{,}21\,\mathrm{\mu C} \Rightarrow \ge 1{,}21\,\mathrm{\mu F}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan degradasi *DC bias* spesifik tiap pabrikan MLCC.</p>
  <h4>Keterkaitan</h4><p>Menjamin ambang UVLO Bab 15.C tidak terpicu di tengah siklus. Sumber: Datasheet IR2110(S)-IR2113(S) (Infineon); Infineon DT98-2 Bootstrap Guide.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor $100\,\mathrm{nF}$ untuk <code>IRFP460</code> ($Q_g=210\,\mathrm{nC}$) sehingga $V_{\mathrm{BS}}$ jatuh $>2{,}1\,\mathrm{V}$ dalam satu pulsa pertama.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan dioda bootstrap D_boot dan resistor R_boot</h3></summary>
  <p><strong>Catatan:</strong> Menentukan spesifikasi tegangan balik, kecepatan *recovery*, dan batas lonjakan arus awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih $D_{\mathrm{boot}}$ cepat bertegangan balik memadai dan $R_{\mathrm{boot}}$ pembatas arus pengisian.</p>
  <h4>Poin bahasan</h4><p>$D_{\mathrm{boot}}$ memikul tegangan balik penuh $V_{\mathrm{bus}}$ saat *high-side* ON, wajib bertipe *ultrafast* ($t_{rr}<50\text{–}75\,\mathrm{ns}$) atau Schottky SiC. Resistor kecil $R_{\mathrm{boot}}$ ($2{,}2\text{–}10\,\Omega$) membatasi lonjakan arus *inrush* pengisian awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan puncak balik dioda: $V_{\mathrm{RRM}} \ge 1{,}25\,V_{\mathrm{bus,max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus puncak pengisian awal: $I_{\mathrm{charge,pk}} \approx \frac{V_{\mathrm{CC}} - V_F}{R_{\mathrm{boot}} + R_{\mathrm{on,LS}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{bus}}=400\,\mathrm{V}$, $D_{\mathrm{boot}}$ tidak boleh 1N4148 ($75\,\mathrm{V}$) atau 1N4007 ($t_{rr}$ lambat $\mu\mathrm{s}$); gunakan dioda *ultrafast* $600\,\mathrm{V}$ seperti <code>UF4007</code> atau <code>US1J</code> ($600\,\mathrm{V}, 75\,\mathrm{ns}$). Dengan $V_{\mathrm{CC}}=15\,\mathrm{V}, V_F=1{,}0\,\mathrm{V}, R_{\mathrm{boot}}=4{,}7\,\Omega$, $I_{\mathrm{charge,pk}} \approx 3{,}0\,\mathrm{A}$. Latihan: hitung $I_{\mathrm{charge,pk}}$ jika $R_{\mathrm{boot}}=10\,\Omega$ (kunci: $1{,}4\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas *active bootstrap* terintegrasi di dalam IC modern.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan keandalan <code>IR2110</code>/<code>IR2113</code> (Subbab 16.D). Sumber: Datasheet IR2110(S)-IR2113(S) (Infineon); Infineon DT98-2 Bootstrap Guide.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda penyearah lambat <code>1N4007</code> sebagai $D_{\mathrm{boot}}$ yang menyuntikkan arus balik ke $V_{\mathrm{CC}}$ dan merusak IC driver.</p>
  </details>
  <details>
  <summary><h3>D. Studi datasheet IR2110 dan IR2113</h3></summary>
  <p><strong>Catatan:</strong> Membedah spesifikasi resmi Infineon dan perbedaan kritis $500\,\mathrm{V}$ versus $600\,\mathrm{V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema dasar <code>IR2110</code>/<code>IR2113</code> sesuai *Recommended Operating Conditions* datasheet.</p>
  <h4>Poin bahasan</h4><p>$V_{\mathrm{OFFSET}}$ max $500\,\mathrm{V}$ (<code>IR2110</code>) / $600\,\mathrm{V}$ (<code>IR2113</code>), arus output $I_O = \pm 2\,\mathrm{A}$, $V_{\mathrm{OUT}}=10\text{–}20\,\mathrm{V}$, suplai logika $V_{\mathrm{DD}}=3{,}3\text{–}20\,\mathrm{V}$, offset logika-power $V_{\mathrm{SS}}$ vs $\mathrm{COM}$ $\pm 5\,\mathrm{V}$, pin *shutdown* <code>SD</code> aktif-HIGH.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dengan <code>IR2104</code> yang memiliki *dead-time* internal, <code>IR2110</code>/<code>IR2113</code> memiliki input <code>HIN</code> dan <code>LIN</code> terpisah sehingga *dead-time* wajib dibuat di mikrokontroler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus puncak terjamin tidak boleh melampaui $2\,\mathrm{A}$ hanya untuk pengisian sangat singkat; jaga $R_{G,\mathrm{ext}} \ge \frac{V_{\mathrm{BS}} - V_{\mathrm{on}}}{2\,\mathrm{A}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $V_{\mathrm{BS}}=15\,\mathrm{V}$ dengan asumsi resistansi output internal $\approx 5\,\Omega$, menambahkan $R_{G,\mathrm{ext}}=5{,}1\,\Omega$ membatasi puncak arus gate sekitar $15/(5+5{,}1)\approx 1{,}49\,\mathrm{A}$ (aman di bawah rating $2\,\mathrm{A}$ <code>IR2110</code>). Latihan: sebutkan perbedaan utama <code>IR2110</code> vs <code>IR2113</code> (kunci: $V_{\mathrm{OFFSET}}$ $500\,\mathrm{V}$ vs $600\,\mathrm{V}$ dan *delay matching* $10\,\mathrm{ns}$ vs $20\,\mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Data merujuk datasheet resmi Infineon <code>IR2110(S)-IR2113(S)</code>.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 15 dengan aplikasi nyata menggerakkan <code>IRFP460</code> di Bab 21. Sumber: Datasheet IR2110(S)-IR2113(S) (Infineon); Infineon DT98-2 Bootstrap Guide.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin <code>SD</code> (*shutdown*) mengambang atau menghubungkan <code>HIN</code> dan <code>LIN</code> tanpa *dead-time* eksternal.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya transien negatif pada pin V_S (DT97-3)</h3></summary>
  <p><strong>Catatan:</strong> Penyebab kerusakan paling umum pada IC driver *bootstrap* setengah jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah kerusakan *latch-up* pin $V_S$ akibat *undershoot* negatif di bawah ground.</p>
  <h4>Poin bahasan</h4><p>Saat *high-side* mati dan dioda *low-side* mengambil arus melalui induktansi jejak PCB, pin $V_S$ dapat terseret ke tegangan negatif. Datasheet <code>IR2110</code> menyatakan logika operasional untuk $V_S$ dari $-4\,\mathrm{V}$ hingga $+500\,\mathrm{V}$ (DC).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan negatif berlebih pada $V_S$ memicu arus parasit substrat IC driver dan berisiko membuat pin <code>HO</code> terkunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas *undershoot* indikatif: $V_{S,\min} = -V_F - L_{\mathrm{pcb}}\frac{\mathrm{d}i}{\mathrm{d}t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_F=1{,}2\,\mathrm{V}$, $L_{\mathrm{pcb}}=15\,\mathrm{nH}$, dan $\mathrm{d}i/\mathrm{d}t=0{,}5\,\mathrm{A/ns}$, maka $V_{S,\min} = -1{,}2 - 7{,}5 = -8{,}7\,\mathrm{V}$ (melampaui batas $-4\,\mathrm{V}$!). Mitigasi: perpendek jejak *source-to-COM* dan naikkan $R_{G,\mathrm{off}}$ atau tambahkan resistor seri $R_S$ kecil ke pin $V_S$ sesuai catatan aplikasi. Latihan: hitung $V_{S,\min}$ jika $L_{\mathrm{pcb}}$ dipangkas menjadi $4\,\mathrm{nH}$ (kunci: $-3{,}2\,\mathrm{V}$, aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain internal isolasi *junction* HVIC.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan aturan tata letak loop daya pada Bab 20. Sumber: Datasheet IR2110(S)-IR2113(S) (Infineon); Infineon DT98-2 Bootstrap Guide.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor *shunt* pengukur arus besar di antara *source low-side* dan <code>COM</code> driver tanpa memperhatikan pergeseran tegangan negatif $V_S$.</p>
  </details>
  <details>
  <summary><h3>F. Urutan pengisian awal bootstrap (pre-charging)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pulsa PWM *high-side* pertama memiliki tegangan $V_{\mathrm{BS}}$ yang cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan *start-up* aman sebelum mengaktifkan sinyal *high-side*.</p>
  <h4>Poin bahasan</h4><p>Saat daya baru dinyalakan, $C_{\mathrm{boot}}$ masih kosong ($0\,\mathrm{V}$); nyalakan sakelar *low-side* terlebih dahulu selama beberapa konstanta waktu $\tau = R_{\mathrm{boot}} C_{\mathrm{boot}}$ agar $V_{\mathrm{BS}}$ penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pengisian mencapai $99\%$ adalah $t_{\mathrm{pre}} \approx 5\,R_{\mathrm{boot}} C_{\mathrm{boot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan pula resistansi dinamis $R_{\mathrm{on,LS}}$ dan dioda dalam perhitungan $\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $R_{\mathrm{boot}}=5\,\Omega$ dan $C_{\mathrm{boot}}=4{,}7\,\mathrm{\mu F}$, $\tau = 23{,}5\,\mathrm{\mu s}$, sehingga $5\tau \approx 117{,}5\,\mathrm{\mu s}$. Menyalakan *low-side* selama $500\,\mathrm{\mu s}$ saat *start-up* menjamin $C_{\mathrm{boot}}$ terisi penuh. Latihan: hitung $5\tau$ bila $C_{\mathrm{boot}}=22\,\mathrm{\mu F}$ (kunci: $550\,\mathrm{\mu s}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk urutan start-up penggerak *bootstrap*.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik implementasi <code>IR2110</code> pada Bab 21. Sumber: Datasheet IR2110(S)-IR2113(S) (Infineon); Infineon DT98-2 Bootstrap Guide.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim pulsa *high-side* berdurasi panjang saat $C_{\mathrm{boot}}$ belum terisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Perhitungan Resistor Gate (R_G), Redaman Osilasi, dan Proteksi Miller</h2></summary>
<p><strong>Catatan:</strong> Mengatur keseimbangan antara rugi switching, lonjakan tegangan $dv/dt$, dan kekebalan terhadap penyalaan palsu.</p>
  <details>
  <summary><h3>A. Persamaan pemilihan R_G untuk target kecepatan dan arus puncak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas bawah $R_G$ dari arus driver dan batas atas dari rugi switching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai resistor gate $R_{G,\mathrm{ext}}$ dari target arus puncak $I_{G,\mathrm{pk}}$ dan kecepatan transisi.</p>
  <h4>Poin bahasan</h4><p>Nilai $R_{G,\mathrm{tot}}$ meliputi resistansi internal driver ($R_{\mathrm{drv}}$), resistor eksternal ($R_{G,\mathrm{ext}}$), dan resistansi gate internal semikonduktor ($R_{G,\mathrm{int}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{G,\mathrm{ext}} = \frac{V_{\mathrm{drv}} - V_{\mathrm{off}}}{I_{G,\mathrm{pk}}} - R_{\mathrm{drv}} - R_{G,\mathrm{int}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target waktu *Miller*: $R_{G,\mathrm{tot}} = \frac{(V_{\mathrm{drv}}-V_{\mathrm{pl}})\,t_{fv}}{Q_{\mathrm{gd}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika driver $+15\,\mathrm{V}/0\,\mathrm{V}$ berarus puncak $2\,\mathrm{A}$ ($R_{\mathrm{drv}}=3\,\Omega$) menggerakkan perangkat dengan $R_{G,\mathrm{int}}=1{,}5\,\Omega$, maka $R_{G,\mathrm{ext}} \ge \frac{15}{2} - 3 - 1{,}5 = 3{,}0\,\Omega$ (pilih nilai baku $3{,}3\,\Omega$ atau $4{,}7\,\Omega$). Latihan: hitung $R_{G,\mathrm{ext}}$ minimum jika arus driver dibatasi $1\,\mathrm{A}$ (kunci: $10{,}5\,\Omega$, pilih $12\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendali gate digital terprogram.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan perhitungan $t_{fv}/t_{rv}$ pada Bab 14.B. Sumber: Baliga (2008) Bab 6.8; Infineon Gate Resistor Selection AN.</p>
  <h4>Kesalahan umum</h4><p>Memilih $R_{G,\mathrm{ext}}=0\,\Omega$ tanpa menguji apakah puncak arus melampaui batas IC driver dan memicu osilasi.</p>
  </details>
  <details>
  <summary><h3>B. Resistor gate asimetris (jaringan dioda turn-off cepat)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pengaturan kecepatan *turn-on* (lambat, lembut untuk $Q_{rr}$) dan *turn-off* (cepat, anti-Miller).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jaringan resistor $R_{G,\mathrm{on}}$ dan $R_{G,\mathrm{off}}$ paralel dengan dioda Schottky.</p>
  <h4>Poin bahasan</h4><p>Dioda Schottky dipasang seri dengan $R_{G,\mathrm{off}}$ dan paralel dengan $R_{G,\mathrm{on}}$ (katoda menghadap ke IC driver) sehingga saat *turn-off* arus keluar lewat jalur resistansi lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi efektif saat *turn-on* adalah $R_{G,\mathrm{on}}$; saat *turn-off* menjadi paralel $R_{G,\mathrm{on}} \parallel R_{G,\mathrm{off}}$ (diikuti jatuh tegangan dioda $V_F$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $R_{G,\mathrm{eff,off}} = \frac{R_{G,\mathrm{on}} R_{G,\mathrm{off}}}{R_{G,\mathrm{on}} + R_{G,\mathrm{off}}}$ tetap memenuhi syarat redaman kritis RLC gate.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipasang $R_{G,\mathrm{on}}=15\,\Omega$ dan jalur *turn-off* $R_{G,\mathrm{off}}=4{,}7\,\Omega$ seri dengan dioda Schottky: saat *turn-on*, gate diisi melalui $15\,\Omega$; saat *turn-off*, resistansi paralel menjadi $(15\times 4{,}7)/(15+4{,}7) \approx 3{,}58\,\Omega$. Latihan: hitung $R_{G,\mathrm{eff,off}}$ bila $R_{G,\mathrm{on}}=22\,\Omega$ dan $R_{G,\mathrm{off}}=10\,\Omega$ (kunci: $6{,}88\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Pada *turn-off* yang terlalu cepat, lonjakan $L_{\mathrm{loop}}\mathrm{d}i/\mathrm{d}t$ harus tetap diukur.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan dilema antara $Q_{rr}$ (Bab 9) dan lonjakan Miller (Bab 7.D). Sumber: Baliga (2008) Bab 6.8; Infineon Gate Resistor Selection AN.</p>
  <h4>Kesalahan umum</h4><p>Memasang polaritas dioda *turn-off* terbalik sehingga *turn-on* justru menjadi super cepat dan *turn-off* menjadi lambat.</p>
  </details>
  <details>
  <summary><h3>C. Resistor pull-down gate-source dan proteksi kondisi mengambang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga MOSFET/IGBT tetap padam ketika IC driver belum aktif atau kabel gate terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai resistor *pull-down* $R_{\mathrm{pd}}$ antara gate dan *source*/*emitter* tanpa membebani driver.</p>
  <h4>Poin bahasan</h4><p>Impedansi gate yang sangat tinggi mudah terisi oleh arus bocor atau kopling kapasitif sehingga sakelar bisa menyala sendiri saat mikrokontroler sedang *reset*.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai tipikal $R_{\mathrm{pd}}$ berada di kisaran $10\,\mathrm{k\Omega}\text{–}100\,\mathrm{k\Omega}$ (dipasang sedekat mungkin ke kaki gate-source).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya diam saat gate HIGH: $P_{\mathrm{pd}} = \frac{V_{\mathrm{drv}}^2}{R_{\mathrm{pd}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $V_{\mathrm{drv}}=15\,\mathrm{V}$ dan $R_{\mathrm{pd}}=10\,\mathrm{k\Omega}$, arus bocor hanya $1{,}5\,\mathrm{mA}$ dan rugi daya $22{,}5\,\mathrm{mW}$ (sangat kecil). Pada konfigurasi *bootstrap*, arus ini harus dimasukkan ke anggaran $I_{\mathrm{QBS}}$ jika $R_{\mathrm{pd}}$ terlalu kecil ($<10\,\mathrm{k\Omega}$). Latihan: hitung arus *pull-down* pada $V_{\mathrm{drv}}=12\,\mathrm{V}$ dengan $R_{\mathrm{pd}}=4{,}7\,\mathrm{k\Omega}$ (kunci: $2{,}55\,\mathrm{mA}$).</p>
  <h4>Batas Cakupan</h4><p>$R_{\mathrm{pd}}$ bukan pengganti *Miller clamp* saat pensakelaran berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perlindungan UVLO (Bab 15.C) dan *bootstrap* (Bab 16). Sumber: Baliga (2008) Bab 6.8; Infineon Gate Resistor Selection AN.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor *pull-down* $1\,\mathrm{k\Omega}$ pada kanal *high-side bootstrap* sehingga menguras $C_{\mathrm{boot}}$ hingga $15\,\mathrm{mA}$ saat menyala.</p>
  </details>
  <details>
  <summary><h3>D. Redaman osilasi parasit RLC dan proteksi tegangan gate</h3></summary>
  <p><strong>Catatan:</strong> Menjaga $V_{\mathrm{GS}}$ dari *ringing* yang mampu menembus oksida tipis $\pm 20\,\mathrm{V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_G$ minimum untuk meredam *ringing* parasit dan memasang dioda TVS/Zener pengaman gate.</p>
  <h4>Poin bahasan</h4><p>Kerusakan oksida gate bersifat permanen dan senyap; *overshoot* di atas $\pm 20\,\mathrm{V}$ walau singkat harus dijepit dengan Zener *back-to-back* (mis. $18\,\mathrm{V}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman kritis: $\zeta = \frac{R_{G,\mathrm{tot}}}{2}\sqrt{\frac{C_{\mathrm{iss}}}{L_g}} \ge 0{,}7\text{–}1{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{G,\mathrm{min}} = 2\zeta\sqrt{\frac{L_g}{C_{\mathrm{iss}}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L_g=25\,\mathrm{nH}$ dan $C_{\mathrm{iss}}=2500\,\mathrm{pF}$ (<code>IRF540N</code>/IGBT kelas menengah), $\sqrt{L_g/C_{\mathrm{iss}}}=\sqrt{10}\approx 3{,}16\,\Omega$. Untuk $\zeta=0{,}75$, dibutuhkan $R_{G,\mathrm{tot}} \ge 2\times 0{,}75\times 3{,}16 = 4{,}74\,\Omega$. Latihan: hitung $R_{G,\mathrm{tot}}$ untuk $\zeta=1{,}0$ (kunci: $6{,}32\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Dioda Zener biasa memiliki kapasitansi parasit; letakkan di dekat pin gate namun perhatikan efeknya pada frekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan perhitungan $f_0$ <code>IRFP460</code> di Bab 6.D. Sumber: Baliga (2008) Bab 6.8; Infineon Gate Resistor Selection AN.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua MOSFET paralel langsung pada pin gate tanpa resistor gate terpisah sehingga memicu osilasi antar-gate ratusan MHz.</p>
  </details>
  <details>
  <summary><h3>E. Active Miller Clamp dan bias mati negatif</h3></summary>
  <p><strong>Catatan:</strong> Dua solusi andal mencegah *shoot-through* pada jembatan ber-$dv/dt$ tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara *active Miller clamp* dan catu daya mati negatif ($-5$ s.d. $-15\,\mathrm{V}$).</p>
  <h4>Poin bahasan</h4><p>*Active Miller clamp* menghubungkan gate langsung ke *source*/*emitter* lewat transistor kecil internal driver begitu $V_{\mathrm{GS}}$ turun di bawah $\approx 2\,\mathrm{V}$, memintas $R_{G,\mathrm{off}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lonjakan akibat arus Miller: $\Delta V_G \approx C_{\mathrm{gd}} \frac{\mathrm{d}V_{\mathrm{DS}}}{\mathrm{d}t} R_{\mathrm{clamp}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catu negatif direkomendasikan saat $C_{\mathrm{gd}}\frac{\mathrm{d}v}{\mathrm{d}t} R_{G,\mathrm{off}} > 0{,}5\,V_{\mathrm{th,min}}$ tanpa *clamp*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> ($C_{\mathrm{res}}=125\,\mathrm{pF}$), laju $\mathrm{d}v/\mathrm{d}t=20\,\mathrm{V/ns}$ menghasilkan arus Miller $i_M = 125\times 10^{-12}\times 2\times 10^{10} = 2{,}5\,\mathrm{A}$. Dengan $R_{G,\mathrm{off}}=4\,\Omega$, tegangan lonjakan berpotensi mencapai $10\,\mathrm{V} > V_{\mathrm{GE(th),min}}=5{,}2\,\mathrm{V}$ jika $V_{\mathrm{off}}=0\,\mathrm{V}$. Dengan bias mati $-8\,\mathrm{V}$, tegangan puncak hanya $-8+10=+2\,\mathrm{V} < 5{,}2\,\mathrm{V}$ (aman!). Latihan: hitung tegangan lonjakan bila memakai *Miller clamp* berhambatan $1{,}0\,\Omega$ pada $V_{\mathrm{off}}=0\,\mathrm{V}$ (kunci: $2{,}5\,\mathrm{V} < 5{,}2\,\mathrm{V}$, aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema *active clamp* untuk proteksi tegangan lebih *drain-source*.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan ancaman *Miller shoot-through* yang dikenalkan di Bab 7.D. Sumber: Baliga (2008) Bab 6.8; Infineon Gate Resistor Selection AN.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan $R_{\mathrm{pd}}$ $10\,\mathrm{k\Omega}$ untuk membuang arus Miller berampere-ampere.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Area Operasi Aman (SOA), Avalanche E_AS, dan Ketahanan Hubung Singkat t_SC</h2></summary>
<p><strong>Catatan:</strong> Memahami batas-batas operasi ekstrem yang menjaga MOSFET dan IGBT dari kerusakan katastropik.</p>
  <details>
  <summary><h3>A. Lima batas pada grafik Safe Operating Area (SOA) MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Membaca kurva log-log $I_D$ vs $V_{\mathrm{DS}}$ untuk pulsa tunggal maupun operasi DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah titik transien $(V_{\mathrm{DS}}, I_D)$ berada di dalam batas SOA pada durasi pulsa tertentu.</p>
  <h4>Poin bahasan</h4><p>Kelima batas SOA: (1) batas $R_{\mathrm{DS(on)}}$ kiri atas, (2) batas arus maksimum $I_{D,\max}$ mendatar atas, (3) batas daya maksimum $P_D$ miring $-45^\circ$, (4) batas *thermal instability* (*Spirito effect*) curam di tegangan tinggi, dan (5) batas tegangan $V_{\mathrm{DSS}}$ kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kerja pada grafik SOA wajib dicek menggunakan durasi pulsa transien sebenarnya dan dikoreksi untuk suhu kasus $T_C > 25^\circ\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas daya termal pulsa: $I_D \cdot V_{\mathrm{DS}} \le \frac{T_{J,\max}-T_C}{Z_{\theta JC}(t_p)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu MOSFET memiliki batas daya $P_D=100\,\mathrm{W}$ pada pulsa $1\,\mathrm{ms}$ ($T_C=25^\circ\mathrm{C}$). Pada $V_{\mathrm{DS}}=50\,\mathrm{V}$, arus maksimum yang diizinkan $2\,\mathrm{A}$ (sebelum batas *Spirito*). Jika $T_C$ naik menjadi $100^\circ\mathrm{C}$ ($T_{J,\max}=150^\circ\mathrm{C}$), faktor penurunan daya adalah $(150-100)/(150-25)=0{,}4$, sehingga batas daya turun menjadi $40\,\mathrm{W}$ ($I_D \le 0{,}8\,\mathrm{A}$). Latihan: hitung faktor penurunan pada $T_C=85^\circ\mathrm{C}$ dengan $T_{J,\max}=175^\circ\mathrm{C}$ (kunci: $90/150 = 0{,}60$).</p>
  <h4>Batas Cakupan</h4><p>Grafik SOA lembar data berlaku untuk pulsa tunggal non-repetitif.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan titik ZTC (Bab 4.B) dan impedansi termal transien (Bab 19). Sumber: Datasheet IRF540N, IRFP460, IKW40N120T2; Baliga (2008) Bab 6.9 & 9.6.</p>
  <h4>Kesalahan umum</h4><p>Membaca kurva SOA pada $T_C=25^\circ\mathrm{C}$ untuk aplikasi panas $T_C=100^\circ\mathrm{C}$ tanpa melakukan *derating*.</p>
  </details>
  <details>
  <summary><h3>B. Forward dan Reverse Biased SOA pada IGBT</h3></summary>
  <p><strong>Catatan:</strong> Membedakan batas keamanan IGBT saat menyala (FBSOA) versus saat memadamkan arus induktif (RBSOA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan lintasan *turn-off* IGBT tetap berada di dalam RBSOA persegi.</p>
  <h4>Poin bahasan</h4><p>IGBT *TrenchStop* modern memiliki RBSOA hampir persegi hingga $2\times I_{C,\mathrm{nom}}$ pada $V_{\mathrm{CE}} \le V_{\mathrm{CE,max}}$ selama $R_G \ge R_{G,\min}$.</p>
  <h4>Definisi &amp; notasi</h4><p>RBSOA membatasi puncak $(V_{\mathrm{CE}}, I_C)$ secara bersamaan selama transien *turn-off* beban induktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $V_{\mathrm{bus}} + L_{\mathrm{loop}}\frac{\mathrm{d}i}{\mathrm{d}t} \le V_{\mathrm{CE,max}}$ dan $I_{C,\mathrm{off}} \le 2 I_{C,\mathrm{nom}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>IKW40N120T2</code> ($1200\,\mathrm{V}, 40\,\mathrm{A}$), mematikan arus $60\,\mathrm{A}$ pada tegangan puncak $950\,\mathrm{V}$ umumnya berada dalam batas RBSOA asalkan suhu junction $\le 175^\circ\mathrm{C}$ dan $R_G$ sesuai rekomendasi. Latihan: cek apakah puncak lonjakan $1250\,\mathrm{V}$ aman untuk IGBT $1200\,\mathrm{V}$ (kunci: tidak aman, melampaui rating $V_{\mathrm{(BR)CES}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan *dynamic avalanche*.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pencegahan *latch-up* IGBT pada Bab 10.C. Sumber: Datasheet IRF540N, IRFP460, IKW40N120T2; Baliga (2008) Bab 6.9 & 9.6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas $R_{G,\min}$ yang disyaratkan datasheet untuk menjamin validitas RBSOA.</p>
  </details>
  <details>
  <summary><h3>C. Energi avalanche E_AS (UIS) dan batas berulang E_AR</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi uji *Unclamped Inductive Switching* dan batas keamanannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah energi kebocoran induktansi masih di bawah $E_{\mathrm{AS}}$ atau $E_{\mathrm{AR}}$.</p>
  <h4>Poin bahasan</h4><p>Datasheet membedakan $E_{\mathrm{AS}}$ (tunggal, <code>IRFI540N</code>: $300\,\mathrm{mJ}$) dari $E_{\mathrm{AR}}$ (berulang, <code>IRFI540N</code>: $5{,}4\,\mathrm{mJ}$). Tegangan jepit *avalanche* biasanya $1{,}1\text{–}1{,}3\times V_{\mathrm{DSS}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\mathrm{AS}} = \frac{1}{2} L I_{\mathrm{AS}}^2 \frac{BV}{BV - V_{\mathrm{DD}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kejutan berulang pada frekuensi $f_s$, daya panas tambahan $P_{\mathrm{av}} = E_{\mathrm{av}} f_s$ juga tidak boleh melampaui anggaran termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IRFI540N</code>, jika energi berulang $E_{\mathrm{av}}=0{,}2\,\mathrm{mJ}$ terjadi setiap siklus di $f_s=50\,\mathrm{kHz}$, meskipun $0{,}2\,\mathrm{mJ} < E_{\mathrm{AR}}=5{,}4\,\mathrm{mJ}$, daya panas rata-ratanya $0{,}2\,\mathrm{mJ}\times 50\,\mathrm{kHz}=10\,\mathrm{W}$! Latihan: hitung $E_{\mathrm{av}}$ bila $L=100\,\mathrm{nH}, I=20\,\mathrm{A}, V_{\mathrm{DD}}=50\,\mathrm{V}, BV=110\,\mathrm{V}$ (kunci: $36{,}7\,\mathrm{\mu J}$).</p>
  <h4>Batas Cakupan</h4><p>Merujuk kondisi uji suhu awal $T_{J,\mathrm{start}}=25^\circ\mathrm{C}$; nilai $E_{\mathrm{AS}}$ turun drastis pada suhu panas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi profil <code>IRF540N</code>/<code>IRFI540N</code> Bab 5.C. Sumber: Datasheet IRF540N, IRFP460, IKW40N120T2; Baliga (2008) Bab 6.9 & 9.6.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan *avalanche* berulang sebagai pengganti *snubber* pada frekuensi tinggi tanpa mengecek $P_{\mathrm{av}}$.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan hubung singkat (t_SC) IGBT dan deteksi desaturation</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan waktu tahan $10\,\mathrm{\mu s}$ IGBT untuk mematikan arus gangguan secara lembut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu deteksi maksimum dan ambang *desaturation* (*desat*) untuk melindungi IGBT.</p>
  <h4>Poin bahasan</h4><p>Pada <code>IKW40N120T2</code>, $t_{\mathrm{SC}}=10\,\mathrm{\mu s}$ (@ $V_{\mathrm{GE}}=15\,\mathrm{V}, V_{\mathrm{CC}}\le 600\,\mathrm{V}, T_{J,\mathrm{start}}\le 175^\circ\mathrm{C}$, maks $<1000$ kejadian). Selama hubung singkat, arus mencapai $I_{C(\mathrm{sc})} \approx 4\text{–}8\times I_{C,\mathrm{nom}}$ sehingga tegangan $V_{\mathrm{CE}}$ naik drastis (keluar dari saturasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi *desat* memantau kenaikan $V_{\mathrm{CE}}$ di atas ambang ($\approx 7\text{–}9\,\mathrm{V}$) setelah *blanking time* singkat ($1\text{–}2\,\mathrm{\mu s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat selamat: $t_{\mathrm{blank}} + t_{\mathrm{detect}} + t_{\mathrm{soft\_off}} < t_{\mathrm{SC}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $t_{\mathrm{SC}}=10\,\mathrm{\mu s}$, $t_{\mathrm{blank}}=1{,}5\,\mathrm{\mu s}$, dan $t_{\mathrm{detect}}=0{,}5\,\mathrm{\mu s}$, maka *soft turn-off* harus selesai dalam $<8\,\mathrm{\mu s}$ (lazim $2\text{–}5\,\mathrm{\mu s}$). *Soft turn-off* menurunkan arus perlahan agar lonjakan $L_{\mathrm{loop}}\mathrm{d}i/\mathrm{d}t$ tidak melebihi $1200\,\mathrm{V}$. Latihan: hitung sisa waktu *soft-off* jika $t_{\mathrm{SC}}=5\,\mathrm{\mu s}$ dan $t_{\mathrm{blank}}+t_{\mathrm{detect}}=2\,\mathrm{\mu s}$ (kunci: $<3\,\mathrm{\mu s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian *soft turn-off* tingkat komponen terperinci.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan data <code>IKW40N120T2</code> Bab 11.A. Sumber: Datasheet IRF540N, IRFP460, IKW40N120T2; Baliga (2008) Bab 6.9 & 9.6.</p>
  <h4>Kesalahan umum</h4><p>Memadamkan arus hubung singkat $300\,\mathrm{A}$ secara keras dengan $R_{G,\mathrm{off}}$ kecil sehingga lonjakan tegangan menghancurkan IGBT.</p>
  </details>
  <details>
  <summary><h3>E. Dampak lonjakan gate terhadap batas Short-Circuit IGBT</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sedikit kenaikan $V_{\mathrm{GE}}$ selama gangguan bisa melipatgandakan arus hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya efek *clamping* gate saat hubung singkat akibat kopling $C_{\mathrm{gc}}$ tinggi.</p>
  <h4>Poin bahasan</h4><p>Saat $V_{\mathrm{CE}}$ melesat cepat menuju $V_{\mathrm{bus}}$ di awal hubung singkat, arus Miller melalui $C_{\mathrm{gc}}$ menaikkan $V_{\mathrm{GE}}$ di atas $+15\,\mathrm{V}$, mendorong $I_{C(\mathrm{sc})}$ lebih tinggi lagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dioda penjepit *Schottky* dari pin gate ke suplai $+15\,\mathrm{V}$ menjaga agar $V_{\mathrm{GE}}$ tidak melampaui batas aman saat gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saturasi arus hubungan pendek berbanding lurus dengan $(V_{\mathrm{GE}}-V_{\mathrm{GE(th)}})$ (atau kuadratnya di model sederhana).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_{\mathrm{GE}}$ melonjak dari $15\,\mathrm{V}$ menjadi $18\,\mathrm{V}$ pada $V_{\mathrm{GE(th)}}=5{,}8\,\mathrm{V}$, rasio *overdrive* naik dari $9{,}2\,\mathrm{V}$ menjadi $12{,}2\,\mathrm{V}$ ($+32{,}6\%$), memangkas sisa waktu $t_{\mathrm{SC}}$ secara tajam. Latihan: hitung rasio *overdrive* jika $V_{\mathrm{GE}}$ naik ke $17\,\mathrm{V}$ (kunci: $11{,}2/9{,}2 \approx 1{,}22\times$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tingkat kualitatif-kuantitatif dasar.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan bahasan proteksi gate Bab 17.D. Sumber: Datasheet IRF540N, IRFP460, IKW40N120T2; Baliga (2008) Bab 6.9 & 9.6.</p>
  <h4>Kesalahan umum</h4><p>Memakai dioda Zener $18\,\mathrm{V}$ saja tanpa penjepit cepat ke rel $+15\,\mathrm{V}$ pada IGBT berdaya besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Manajemen Termal: R_theta JC, Heatsink, dan Derating Daya</h2></summary>
<p><strong>Catatan:</strong> Mengubah rugi watt hasil perhitungan Bab 13–14 menjadi suhu junction nyata dan ukuran *heatsink*.</p>
  <details>
  <summary><h3>A. Rangkaian ekivalen termal steady-state (Hukum Ohm termal)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun resistansi seri dari *junction* menuju udara ambien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi termal *heatsink* maksimum $R_{\theta SA}$ yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Empat segmen seri: $R_{\theta JC}$ (internal paket), $R_{\theta CS}$ (*thermal pad*/pasta + isolator), dan $R_{\theta SA}$ (*heatsink* ke udara).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_J = T_A + P_{\mathrm{total}}(R_{\theta JC} + R_{\theta CS} + R_{\theta SA})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\theta SA,\max} = \frac{T_{J,\mathrm{target}} - T_{A,\max}}{P_{\mathrm{total}}} - R_{\theta JC} - R_{\theta CS}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IKW40N120T2</code> ($R_{\theta JC}=0{,}313\,^\circ\mathrm{C/W}$), $P_{\mathrm{total}}=40\,\mathrm{W}$, $T_{A,\max}=45^\circ\mathrm{C}$, target $T_{J,\mathrm{target}}=125^\circ\mathrm{C}$, *thermal pad* $R_{\theta CS}=0{,}5\,^\circ\mathrm{C/W}$: $R_{\theta SA,\max} = (125-45)/40 - 0{,}313 - 0{,}5 = 2{,}0 - 0{,}813 = 1{,}187\,^\circ\mathrm{C/W}$. Latihan: hitung $R_{\theta SA,\max}$ jika $P_{\mathrm{total}}=50\,\mathrm{W}$ (kunci: $0{,}787\,^\circ\mathrm{C/W}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan satu komponen per *heatsink*; untuk multi-komponen, jumlahkan daya seluruh perangkat pada $R_{\theta SA}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan paket TO-220/Fullpak/TO-247 Bab 2.E. Sumber: Rashid (2014) Bab 2.13; Datasheet IRFI540N & IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontribusi $R_{\theta CS}$ bantalan isolasi silikon ($0{,}5\text{–}1{,}5\,^\circ\mathrm{C/W}$).</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi tanpa heatsink (free air R_theta JA)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas daya maksimum ketika MOSFET berdiri bebas di PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan kapan sebuah komponen daya wajib menggunakan *heatsink*.</p>
  <h4>Poin bahasan</h4><p>Untuk paket TO-220/Fullpak tanpa pendingin, $R_{\theta JA} \approx 62\text{–}65\,^\circ\mathrm{C/W}$ (<code>IRFI540N</code>: $65\,^\circ\mathrm{C/W}$). Dengan demikian daya $>1{,}5\,\mathrm{W}$ sudah memanaskan badan komponen sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\max,\mathrm{no\_HS}} = \frac{T_{J,\mathrm{target}} - T_A}{R_{\theta JA}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu kasus kira-kira $T_C \approx T_A + P(R_{\theta JA} - R_{\theta JC})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>IRFI540N</code> ($R_{\theta JA}=65\,^\circ\mathrm{C/W}$), $T_A=40^\circ\mathrm{C}$, target $T_J \le 125^\circ\mathrm{C}$: daya maksimum tanpa *heatsink* hanya $(125-40)/65 = 1{,}31\,\mathrm{W}$. Bila membuang $3\,\mathrm{W}$, suhu junction mencapai $40 + 3\times 65 = 235^\circ\mathrm{C}$ (terbakar!). Latihan: hitung $T_J$ pada daya $2\,\mathrm{W}$ (kunci: $170^\circ\mathrm{C}$, nyaris batas mutlak $175^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4><p>Nilai $R_{\theta JA}$ sangat dipengaruhi aliran udara dan luas tembaga PCB.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan iterasi elektro-termal Bab 4.C. Sumber: Rashid (2014) Bab 2.13; Datasheet IRFI540N & IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menjalankan <code>IRF540N</code> pada disipasi $5\,\mathrm{W}$ tanpa *heatsink* karena tertulis mampu $54\text{–}130\,\mathrm{W}$ di baris atas datasheet.</p>
  </details>
  <details>
  <summary><h3>C. Impedansi termal transien Z_theta JC(t) untuk pulsa pendek</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kurva RC termal untuk lonjakan arus singkat agar *heatsink* tidak didesain berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan suhu $\Delta T_J$ akibat pulsa beban tunggal maupun berulang.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa pendek durasi $t_p$ dan siklus kerja $D$, kapasitas panas silikon meredam lonjakan suhu sehingga $Z_{\theta JC}(t_p, D) < R_{\theta JC}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_J = P_{\mathrm{pulse}} \cdot Z_{\theta JC}(t_p, D)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi pulsa berulang cepat: $Z_{\theta JC}(t_p, D) \approx D R_{\theta JC} + (1-D) Z_{\theta JC}(t_p, \mathrm{single})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $R_{\theta JC}=0{,}5\,^\circ\mathrm{C/W}$ dan pada $t_p=1\,\mathrm{ms}$ nilai tunggal $Z_{\theta JC}=0{,}1\,^\circ\mathrm{C/W}$. Jika $D=0{,}2$, maka $Z_{\theta JC} \approx 0{,}2(0{,}5) + 0{,}8(0{,}1) = 0{,}18\,^\circ\mathrm{C/W}$. Untuk $P_{\mathrm{pulse}}=100\,\mathrm{W}$, $\Delta T_J = 18^\circ\mathrm{C}$ (bukan $50^\circ\mathrm{C}$). Latihan: hitung $\Delta T_J$ jika $D=0{,}5$ (kunci: $Z=0{,}30\,^\circ\mathrm{C/W}$, $\Delta T_J=30^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan jaringan Foster/Cauer multi-orde di simulator.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas arus pulsa $I_{\mathrm{DM}}$ (Bab 5.D) dan SOA (Bab 18.A). Sumber: Rashid (2014) Bab 2.13; Datasheet IRFI540N & IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R_{\theta JC}$ tunak untuk lonjakan *start-up* milidetik atau sebaliknya memakai $Z_{\theta JC}$ untuk beban kontinyu.</p>
  </details>
  <details>
  <summary><h3>D. Heatsink bersama untuk banyak perangkat dan koreksi isolasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan suhu *heatsink* $T_S$ saat beberapa MOSFET/IGBT dipasang bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan suhu *heatsink* bersama dan mengisolasi tab logam dengan aman.</p>
  <h4>Poin bahasan</h4><p>Suhu *heatsink* ditentukan oleh *jumlah* daya semua komponen yang menempel padanya: $T_S = T_A + R_{\theta SA} \sum P_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi kopling antara tab *drain* dan *heatsink* yang dibumikan ($C_{\mathrm{pad}} \sim 20\text{–}100\,\mathrm{pF}$) dapat memancarkan derau EMI *common-mode*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu junction perangkat ke-$i$: $T_{J,i} = T_S + P_i(R_{\theta JC,i} + R_{\theta CS,i})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua MOSFET masing-masing membuang $20\,\mathrm{W}$ dipasang pada satu *heatsink* $R_{\theta SA}=1{,}0\,^\circ\mathrm{C/W}$ di $T_A=40^\circ\mathrm{C}$. Suhu *heatsink* $T_S = 40 + (20+20)\times 1{,}0 = 80^\circ\mathrm{C}$. Dengan $R_{\theta JC}+R_{\theta CS}=1{,}2\,^\circ\mathrm{C/W}$, suhu junction $T_J = 80 + 20\times 1{,}2 = 104^\circ\mathrm{C}$. Latihan: hitung $T_J$ bila ada 4 perangkat serupa pada *heatsink* yang sama (kunci: $T_S=120^\circ\mathrm{C}$, $T_J=144^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi aliran udara CFD *forced convection*.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan paralelisasi perangkat pada Bab 20. Sumber: Rashid (2014) Bab 2.13; Datasheet IRFI540N & IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung *heatsink* hanya memakai daya satu sakelar padahal ada empat sakelar jembatan pada aluminium yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Margin keandalan, penuaan pasta termal, dan torsi baut</h3></summary>
  <p><strong>Catatan:</strong> Praktik mekanis pemasangan komponen TO-220/TO-247 agar $R_{\theta CS}$ sesuai rencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan torsi pengencangan dan margin suhu untuk keandalan jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Datasheet <code>IRFI540N</code> mencantumkan torsi pemasangan sekrup M3 atau 6-32 sebesar $1{,}1\,\mathrm{N\cdot m}$ ($10\,\mathrm{lbf\cdot in}$). Torsi terlalu rendah menaikkan $R_{\theta CS}$ drastis; torsi berlebih membengkokkan tab dan meretakkan *die*.</p>
  <h4>Definisi &amp; notasi</h4><p>Target desain industri lazim membatasi $T_{J,\mathrm{op}} \le 0{,}8\,T_{J,\max}$ (atau selisih minimal $25^\circ\mathrm{C}$ di bawah batas mutlak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan faktor keamanan $15\text{–}20\%$ pada $R_{\theta SA}$ untuk memperhitungkan debu dan penuaan pasta termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perangkat dengan $T_{J,\max}=175^\circ\mathrm{C}$, membatasi operasi di $T_J \le 140^\circ\mathrm{C}$ memberikan margin $35^\circ\mathrm{C}$. Bila $R_{\theta SA,\mathrm{calc}}=1{,}2\,^\circ\mathrm{C/W}$, pilih *heatsink* $\le 1{,}0\,^\circ\mathrm{C/W}$. Latihan: sebutkan batas torsi M3 pada datasheet <code>IRFI540N</code> (kunci: $1{,}1\,\mathrm{N\cdot m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi pendingin cair (*liquid cooling*).</p>
  <h4>Keterkaitan</h4><p>Menuntaskan perhitungan termal pada studi kasus Bab 21. Sumber: Rashid (2014) Bab 2.13; Datasheet IRFI540N & IKW40N120T2.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan pasta termal terlalu tebal sehingga justru bertindak sebagai isolator panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Paralelisasi MOSFET/IGBT dan Pertimbangan Tata Letak PCB Daya</h2></summary>
<p><strong>Catatan:</strong> Memastikan pembagian arus statis dan dinamis tetap seimbang serta meminimalkan induktansi parasit PCB.</p>
  <details>
  <summary><h3>A. Pembagian arus statis vs dinamis pada perangkat paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perangkat yang seimbang saat DC tetap bisa gagal saat transien *turn-on* dan *turn-off*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyebab ketidakseimbangan arus statis ($\Delta R_{\mathrm{DS(on)}}, \Delta V_{\mathrm{CE(sat)}}$) dan dinamis ($\Delta V_{\mathrm{th}}, \Delta L_s$).</p>
  <h4>Poin bahasan</h4><p>Secara DC, koefisien suhu positif menyeimbangkan arus; secara dinamis, perangkat dengan $V_{\mathrm{GS(th)}}$ lebih rendah menyala lebih dulu dan padam lebih akhir sehingga memikul beban $P_{\mathrm{sw}}$ jauh lebih berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor *derating* arus paralel umumnya $0{,}8\text{–}0{,}9$ ($N$ perangkat tidak selalu membawa penuh $N\times I_{\mathrm{nom}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah perangkat minimum: $N \ge \frac{I_{\mathrm{tot}}}{k_{\mathrm{share}}\cdot I_{\mathrm{device}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk arus $45\,\mathrm{A}$ dengan perangkat $20\,\mathrm{A}$ dan faktor *derating* berbagi arus $k_{\mathrm{share}}=0{,}8$: $N \ge 45/(0{,}8\times 20) = 2{,}81 \Rightarrow$ pilih $3$ perangkat paralel. Latihan: hitung $I_{\mathrm{max}}$ aman untuk 2 perangkat $20\,\mathrm{A}$ dengan $k_{\mathrm{share}}=0{,}85$ (kunci: $34\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modul IGBT paralel bawaan pabrik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep keseimbangan arus DC dari Bab 4.D. Sumber: Baliga (2008) Bab 6.5 & 9.7; Infineon Paralleling Power MOSFETs AN.</p>
  <h4>Kesalahan umum</h4><p>Memparalelkan MOSFET dengan perbedaan lot produksi dan $V_{\mathrm{GS(th)}}$ besar pada frekuensi tinggi tanpa *derating*.</p>
  </details>
  <details>
  <summary><h3>B. Resistor gate individu dan pencegahan osilasi parasit</h3></summary>
  <p><strong>Catatan:</strong> Wajib memasang $R_G$ terpisah di setiap kaki gate perangkat paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun topologi jaringan gate simetris (*star routing*) dengan resistor individu.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan dua gate paralel secara langsung membentuk loop *LC* pendek berimpedansi sangat rendah bersama kapasitansi gate yang memicu osilasi parasit VHF ($50\text{–}200\,\mathrm{MHz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor gate individu ($R_{G1}=R_{G2}$) sekaligus bertindak sebagai peredam osilasi diferensial antar-gate.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistansi total yang dilihat driver untuk $N$ perangkat paralel adalah $R_{G,\mathrm{driver}} + \frac{R_{G,\mathrm{ind}}}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua MOSFET paralel masing-masing memakai $R_{G,\mathrm{ind}}=10\,\Omega$ ($R_{\mathrm{drv}}=2\,\Omega$): driver melihat resistansi total $2 + 10/2 = 7\,\Omega$ dan memasok dua kali arus puncak pengisian gate. Latihan: hitung arus puncak driver pada $V_{\mathrm{drv}}=14\,\mathrm{V}$ untuk contoh ini (kunci: $2{,}0\,\mathrm{A}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan manik ferit (*ferrite bead*) secara spesifik.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan redaman RLC gate pada Bab 17.D. Sumber: Baliga (2008) Bab 6.5 & 9.7; Infineon Paralleling Power MOSFETs AN.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu resistor gate bersama sebelum cabang menuju dua atau tiga MOSFET paralel.</p>
  </details>
  <details>
  <summary><h3>C. Simetri loop daya dan pemanfaatan pin Kelvin Source</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tata letak *daisy-chain* versus simetris terhadap ketidakseimbangan *switching*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jalur tembaga loop daya simetris dan memanfaatkan *Kelvin source* untuk mengisolasi return gate.</p>
  <h4>Poin bahasan</h4><p>Pada tata letak asimetris (*daisy-chain*), perangkat terdekat dengan kapasitor bus memiliki $L_{\mathrm{loop}}$ lebih kecil sehingga menyedot arus transien lebih besar dan memanas tidak merata. Pin *Kelvin source* (paket 4-pin) memisahkan jalur arus gate dari induktansi kaki *source* daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop komutasi (*hot loop*) adalah area tertutup yang dibentuk kapasitor *decoupling* bus, sakelar *high-side*, dan sakelar *low-side*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Induktansi loop sebanding dengan luas area tertutupnya: minimalkan jarak dan tumpang tindih bidang (+bus / return) untuk pembatalan medan magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperkecil luas loop dari $4\,\mathrm{cm^2}$ menjadi $0{,}5\,\mathrm{cm^2}$ dapat menurunkan $L_{\mathrm{loop}}$ sekitar $4\text{–}6\times$ (mis. dari $60\,\mathrm{nH}$ ke $12\,\mathrm{nH}$), memangkas lonjakan tegangan $V_{\mathrm{spike}}$ dari $60\,\mathrm{V}$ menjadi $12\,\mathrm{V}$ pada $\mathrm{d}i/\mathrm{d}t=1\,\mathrm{A/ns}$. Latihan: hitung penurunan lonjakan bila $L_{\mathrm{loop}}$ turun dari $80\,\mathrm{nH}$ ke $20\,\mathrm{nH}$ pada $\mathrm{d}i/\mathrm{d}t=0{,}5\,\mathrm{A/ns}$ (kunci: dari $40\,\mathrm{V}$ menjadi $10\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tingkat prinsip layout PCB; tidak menggunakan perangkat lunak CAD tertentu.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan pembahasan *common source inductance* dari Bab 8.C. Sumber: Baliga (2008) Bab 6.5 & 9.7; Infineon Paralleling Power MOSFETs AN.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan *return* driver gate ke *ground plane* logika yang panjang dan dilalui arus balik daya tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Kopling termal antar-perangkat paralel pada heatsink</h3></summary>
  <p><strong>Catatan:</strong> Memastikan semua perangkat paralel berbagi suhu yang hampir sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan penempatan fisik agar umpan balik koefisien suhu positif bekerja efektif.</p>
  <h4>Poin bahasan</h4><p>Jika satu MOSFET diletakkan di bagian dingin dekat kipas dan pasangannya di titik mati panas, perangkat yang lebih panas tidak lagi seimbang terhadap yang dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan suhu kasus $\Delta T_C$ yang aman antar-perangkat paralel umumnya $<5\text{–}10^\circ\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan *baseplate* tebal (mis. tembaga atau aluminium ekstrusi masif) untuk menyebarkan panas lateral.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\Delta T_C=20^\circ\mathrm{C}$ antar dua MOSFET paralel, $R_{\mathrm{DS(on)}}$ perangkat panas naik $\approx 15\%$, namun jika penyebabnya adalah *thermal runaway* IGBT PT koefisien negatif, selisih $20^\circ\mathrm{C}$ justru memperparah *current hogging*. Latihan: jelaskan mengapa semua MOSFET paralel idealnya dipasang berdekatan di satu *heatsink* yang sama (kunci: menjaga suhu kasus seragam untuk keseimbangan arus).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi termal 3D.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan Bab 19.D. Sumber: Baliga (2008) Bab 6.5 & 9.7; Infineon Paralleling Power MOSFETs AN.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan dua MOSFET paralel ke dua *heatsink* terpisah yang berbeda kondisi aliran udaranya.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi EMI dan pemisahan domain daya-logika</h3></summary>
  <p><strong>Catatan:</strong> Menghindari gangguan balik *high dv/dt* ke mikrokontroler dan rangkaian pengukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan titik sambungan tunggal antara *power ground* (PGND) dan *signal ground* (AGND/DGND).</p>
  <h4>Poin bahasan</h4><p>Node *switch* ($V_S$) memiliki $dv/dt$ ekstrem (puluhan $\mathrm{V/ns}$); perkecil luas tembaga node $V_S$ agar tidak memancarkan arus perpindahan kapasitif ($i = C_{\mathrm{par}} \mathrm{d}v/\mathrm{d}t$) ke *chassis* atau PCB sensitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi parasit *switch node* ke bidang *ground* sekitar $5\text{–}20\,\mathrm{pF}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$i_{\mathrm{cm}} = C_{\mathrm{par}}\frac{\mathrm{d}V_S}{\mathrm{d}t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika luas tembaga $V_S$ terlalu lebar sehingga $C_{\mathrm{par}}=20\,\mathrm{pF}$ dan $\mathrm{d}v/\mathrm{d}t=20\,\mathrm{V/ns}$, arus *common-mode* mencapai $20\times 10^{-12}\times 2\times 10^{10}=0{,}4\,\mathrm{A}$ puncak! Mengecilkan luas $V_S$ ke $4\,\mathrm{pF}$ menurunkannya $5\times$ menjadi $80\,\mathrm{mA}$. Latihan: hitung $i_{\mathrm{cm}}$ bila $C_{\mathrm{par}}=10\,\mathrm{pF}$ dan $\mathrm{d}v/\mathrm{d}t=10\,\mathrm{V/ns}$ (kunci: $100\,\mathrm{mA}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan filter EMC tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber derau yang menyerang pin <code>VS</code> dan <code>COM</code> <code>IR2110</code> (Bab 16.E). Sumber: Baliga (2008) Bab 6.5 & 9.7; Infineon Paralleling Power MOSFETs AN.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk *ground plane* logika tepat di bawah area tembaga lebar node *switching* $V_S$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Studi Kasus Terpadu: Pemilihan, Penggerak, dan Verifikasi Rugi Sakelar</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkai seluruh prosedur dari pemilihan komponen, kalkulasi rugi, desain gate driver, hingga *heatsink* dalam dua skenario nyata.</p>
  <details>
  <summary><h3>A. Kasus 1 (48 V, 15 A, 30 kHz): Evaluasi IRF540N</h3></summary>
  <p><strong>Catatan:</strong> Menguji kelayakan <code>IRF540N</code> pada sistem sakelar tegangan menengah arus kontinyu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi *derating* tegangan, rugi konduksi, dan rugi pensakelaran <code>IRF540N</code> pada $48\,\mathrm{V}, 15\,\mathrm{A}$.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi uji: $V_{\mathrm{bus}}=48\,\mathrm{V}$, $I_L=15\,\mathrm{A}$, $D=0{,}6$, $f_s=30\,\mathrm{kHz}$, $T_A=40^\circ\mathrm{C}$. Lonjakan tegangan estimasi $12\,\mathrm{V}$ ($V_{\mathrm{pk}}=60\,\mathrm{V} < 0{,}8\times 100\,\mathrm{V}$: aman).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan nilai $R_{\mathrm{DS(on)}}$ suhu panas ($T_J\approx 110^\circ\mathrm{C}$, perkiraan $k_T\approx 1{,}7\Rightarrow R_{110}=0{,}075\,\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\mathrm{cond}} = D I_L^2 R_{110}$; $P_{\mathrm{sw}} \approx \frac{1}{2} V_{\mathrm{bus}} I_L (t_{\mathrm{on,ov}} + t_{\mathrm{off,ov}}) f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>$P_{\mathrm{cond}} = 0{,}6\times 225\times 0{,}075 = 10{,}13\,\mathrm{W}$. Dengan asumsi waktu tumpang tindih total $t_{\mathrm{ov}}=120\,\mathrm{ns}$, $P_{\mathrm{sw}} = 0{,}5\times 48\times 15\times 120\times 10^{-9}\times 30\times 10^3 = 1{,}30\,\mathrm{W}$. Total rugi sakelar $\approx 11{,}43\,\mathrm{W}$ (+ kecil $P_{\mathrm{oss}}$). Latihan: hitung $P_{\mathrm{cond}}$ pada $D=0{,}8$ (kunci: $13{,}50\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian umpan balik atau induktor beban (fokus murni pada sakelar).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 3, 4, 5, 13, dan 14. Sumber: Sintesis Erickson & Maksimović (2020) Bab 4 & datasheet resmi Infineon/Vishay.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan *heatsink* padahal total rugi $>11\,\mathrm{W}$ (akan membakar paket TO-220 jika tanpa pendingin).</p>
  </details>
  <details>
  <summary><h3>B. Kasus 1: Pemilihan driver dan perhitungan heatsink IRF540N</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran *heatsink* untuk membatasi $T_J \le 125^\circ\mathrm{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan desain termal dan penggerak gate Kasus 1 hingga siap produksi.</p>
  <h4>Poin bahasan</h4><p>Asumsi <code>IRF540N</code> TO-220 ($R_{\theta JC}\approx 1{,}15\,^\circ\mathrm{C/W}$), bantalan isolasi $R_{\theta CS}=0{,}5\,^\circ\mathrm{C/W}$, $T_A=40^\circ\mathrm{C}$, target $T_J \le 125^\circ\mathrm{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\theta SA,\max} = \frac{125 - 40}{11{,}43} - 1{,}15 - 0{,}5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan margin $20\%$ dalam pemilihan *heatsink* aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>$R_{\theta SA,\max} = 7{,}44 - 1{,}65 = 5{,}79\,^\circ\mathrm{C/W}$. Memilih *heatsink* $4{,}0\,^\circ\mathrm{C/W}$ menghasilkan $T_J = 40 + 11{,}43(1{,}15+0{,}5+4{,}0) = 104{,}6^\circ\mathrm{C}$ (sangat aman!). Latihan: hitung $T_J$ jika memakai <code>IRFI540N</code> ($R_{\theta JC}=2{,}8\,^\circ\mathrm{C/W}$, $R=0{,}088\,\Omega$, $P_{\mathrm{total}}\approx 13{,}2\,\mathrm{W}$) dengan *heatsink* $4{,}0\,^\circ\mathrm{C/W}$ tanpa bantalan ($R_{\theta CS}=0{,}2$, kunci: $40+13{,}2\times 7{,}0=132{,}4^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya manufaktur *heatsink*.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur termal Bab 19. Sumber: Sintesis Erickson & Maksimović (2020) Bab 4 & datasheet resmi Infineon/Vishay.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka $R_{\theta JC}$ milik <code>IRF540N</code> ketika memasang <code>IRFI540N</code> Fullpak.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 2 (600 V, 25 A, 10 kHz): Evaluasi IKW40N120T2</h3></summary>
  <p><strong>Catatan:</strong> Mengapa IGBT <code>IKW40N120T2</code> mendominasi pada bus tegangan tinggi $600\,\mathrm{V_{DC}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi *derating* dan menghitung rugi total <code>IKW40N120T2</code> pada $600\,\mathrm{V}, 25\,\mathrm{A}, 10\,\mathrm{kHz}$.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi uji: $V_{\mathrm{bus}}=600\,\mathrm{V}$ (margin $2\times$ terhadap rating $1200\,\mathrm{V}$), $I_C=25\,\mathrm{A}$, $D=0{,}5$, $f_s=10\,\mathrm{kHz}$, $T_A=45^\circ\mathrm{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kurva/data panas $175^\circ\mathrm{C}$: $V_{\mathrm{CE0}}=1{,}0\,\mathrm{V}, r_{\mathrm{CE}}=0{,}0325\,\Omega$, $E_{\mathrm{ts}}=8{,}3\,\mathrm{mJ}$ (@ $600\,\mathrm{V}, 40\,\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala linier $E_{\mathrm{ts}}(25\,\mathrm{A}) = 8{,}3\times (25/40) = 5{,}1875\,\mathrm{mJ}$.</p>
  <h4>Contoh &amp; latihan</h4><p>$I_{\mathrm{avg}}=12{,}5\,\mathrm{A}$, $I_{\mathrm{rms}}^2 = 0{,}5\times 625 = 312{,}5\,\mathrm{A^2}$. Maka $P_{\mathrm{cond}} = 1{,}0\times 12{,}5 + 0{,}0325\times 312{,}5 = 22{,}66\,\mathrm{W}$. Rugi pensakelaran $P_{\mathrm{sw}} = 5{,}1875\,\mathrm{mJ}\times 10\,\mathrm{kHz} = 51{,}88\,\mathrm{W}$. Total rugi sakelar $\approx 74{,}54\,\mathrm{W}$. Latihan: hitung $P_{\mathrm{sw}}$ jika $f_s$ diturunkan ke $5\,\mathrm{kHz}$ (kunci: $25{,}94\,\mathrm{W}$, total rugi $48{,}60\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4><p>Belum menambahkan rugi dioda antiparalel saat interval *freewheeling*.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh data Bab 11 dan rumus Bab 13–14. Sumber: Sintesis Erickson & Maksimović (2020) Bab 4 & datasheet resmi Infineon/Vishay.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>IRFP460</code> ($500\,\mathrm{V}$) pada bus $600\,\mathrm{V_{DC}}$ yang langsung rusak karena melampaui $V_{\mathrm{DSS}}$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 2: Desain driver terisolasi dan heatsink IKW40N120T2</h3></summary>
  <p><strong>Catatan:</strong> Menentukan spesifikasi penggerak $+15/-8\,\mathrm{V}$, resistor gate, dan ukuran *heatsink*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan desain gate driver dan anggaran termal Kasus 2.</p>
  <h4>Poin bahasan</h4><p>Untuk <code>IKW40N120T2</code> ($Q_g=192\,\mathrm{nC}, R_{\theta JC}=0{,}313\,^\circ\mathrm{C/W}$), pada $P_{\mathrm{total}}=74{,}54\,\mathrm{W}$, $T_A=45^\circ\mathrm{C}$, target $T_J \le 135^\circ\mathrm{C}$, $R_{\theta CS}=0{,}3\,^\circ\mathrm{C/W}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\theta SA,\max} = \frac{135-45}{74{,}54} - 0{,}313 - 0{,}30 = 1{,}207 - 0{,}613 = 0{,}594\,^\circ\mathrm{C/W}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya penggerak: $P_{\mathrm{gate}} = Q_g \Delta V_G f_s = 192\,\mathrm{nC}\times 23\,\mathrm{V}\times 10\,\mathrm{kHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipilih *heatsink* berpendingin udara paksa dengan $R_{\theta SA}=0{,}45\,^\circ\mathrm{C/W}$, menghasilkan $T_J = 45 + 74{,}54(0{,}313+0{,}30+0{,}45) \approx 124{,}2^\circ\mathrm{C}$ (margin $50{,}8^\circ\mathrm{C}$ di bawah $175^\circ\mathrm{C}$). Daya gate driver $P_{\mathrm{gate}} = 44{,}2\,\mathrm{mW}$. Latihan: hitung $R_{\theta SA,\max}$ untuk target $T_J\le 150^\circ\mathrm{C}$ (kunci: $0{,}796\,^\circ\mathrm{C/W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian catu daya $+15/-8\,\mathrm{V}$ terisolasi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 15, 17, dan 19. Sumber: Sintesis Erickson & Maksimović (2020) Bab 4 & datasheet resmi Infineon/Vishay.</p>
  <h4>Kesalahan umum</h4><p>Memakai *heatsink* pasif kecil ($2\,^\circ\mathrm{C/W}$) untuk rugi $74{,}5\,\mathrm{W}$ sehingga $T_J$ melonjak di atas $230^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pra-implementasi PCB dan pengujian</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa cepat 8 poin sebelum menyalakan prototipe tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit skema dan PCB sakelar daya untuk mencegah kegagalan saat *power-up* pertama.</p>
  <h4>Poin bahasan</h4><p>(1) Margin $V_{\mathrm{DSS}}/V_{\mathrm{CE}} \ge 20\%$; (2) $V_{\mathrm{GS}}/V_{\mathrm{GE}}$ cukup untuk nyala penuh; (3) $R_{\mathrm{pd}}$ terpasang di setiap gate; (4) $R_G$ terpisah untuk perangkat paralel; (5) dioda $D_{\mathrm{boot}}$ bertipe *ultrafast*; (6) *decoupling* tepat di pin driver; (7) *dead-time* diverifikasi pada osiloskop sebelum bus penuh; (8) *heatsink* terisolasi & torsi sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian awal wajib menggunakan *current-limited DC supply* dan tegangan bertahap (*low voltage checkout*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi $V_{\mathrm{DS,peak}}$ dan $V_{\mathrm{GS,peak}}$ pada beban penuh memakai *Double Pulse Test* atau *incremental load test*.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat uji *low voltage checkout* ($24\,\mathrm{V}$ pada prototipe $600\,\mathrm{V}$), verifikasi tidak ada *shoot-through*, bentuk gelombang $V_{\mathrm{GS}}$ bersih tanpa *ringing* $>2\,\mathrm{V}$, dan suhu driver stabil sebelum menaikkan tegangan bus ke $300\,\mathrm{V}$ lalu $600\,\mathrm{V}$. Latihan: sebutkan dua konsekuensi bila melewati uji *dead-time* (kunci: *shoot-through* serentak dan kerusakan katastropik kedua sakelar).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan standar keselamatan kerja kelistrikan industri IEC/UL.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh praktik baik Bab 15–20. Sumber: Sintesis Erickson & Maksimović (2020) Bab 4 & datasheet resmi Infineon/Vishay.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghubungkan prototipe ke listrik AC $220\,\mathrm{V}$ tanpa *variac*, *current limit*, atau uji *dead-time*.</p>
  </details>
  <details>
  <summary><h3>F. Peta jalan menuju Buku 20 (Konverter DC-DC)</h3></summary>
  <p><strong>Catatan:</strong> Menutup batas cakupan buku ini secara rapi dan mengarahkan pembaca ke rumpun berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana pengetahuan sakelar MOSFET/IGBT di Buku 19 menjadi fondasi analisis konverter DC-DC di Buku 20.</p>
  <h4>Poin bahasan</h4><p>Di Buku 19, pembaca telah menguasai pemilihan sakelar (<code>IRF540N</code>, <code>IRFP460</code>, <code>IKW40N120T2</code>), kompromi $R_{\mathrm{DS(on)}}$ vs $V_{\mathrm{DS}}$, IC gate driver (<code>IR2110</code>/<code>IR2113</code>), perhitungan $P_{\mathrm{cond}}$ & $P_{\mathrm{sw}}$, SOA, serta desain termal. Langkah berikutnya di Buku 20 adalah merangkai sakelar ini bersama induktor dan kapasitor menjadi konverter DC-DC.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan terjaga ketat: seluruh rumus keseimbangan *volt-second* induktor dan kontrol PWM loop tertutup dibahas penuh di Buku 20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh nilai $P_{\mathrm{cond}}$ dan $P_{\mathrm{sw}}$ dari buku ini siap masuk langsung ke persamaan efisiensi sistem konverter: $\eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{out}} + P_{\mathrm{switch}} + P_{\mathrm{passive}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem keluaran $1000\,\mathrm{W}$ dengan total rugi sakelar $20\,\mathrm{W}$ (Buku 19) dan rugi komponen pasif $15\,\mathrm{W}$ (Buku 20) memiliki efisiensi total $\eta = 1000/1035 \approx 96{,}6\%$. Latihan: hitung efisiensi bila rugi sakelar turun menjadi $10\,\mathrm{W}$ (kunci: $97{,}6\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau jembatan konseptual ke Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus Buku 19 dalam rumpun Elektronika Daya (Bidang 04). Sumber: Sintesis Erickson & Maksimović (2020) Bab 4 & datasheet resmi Infineon/Vishay.</p>
  <h4>Kesalahan umum</h4><p>Merancang topologi konverter DC-DC sebelum memastikan batas fisik dan termal sakelar semikonduktornya terpenuhi.</p>
  </details>
</details>

<h2>Daftar Pustaka Kunci &amp; Sumber Datasheet Primer</h2>
<ol>
  <li>Erickson, R. W., &amp; Maksimović, D. (2020). <em>Fundamentals of Power Electronics</em> (3rd ed.). Springer. (Ch. 4: Power Semiconductor Devices &amp; Switching Loss).</li>
  <li>Baliga, B. J. (2008). <em>Fundamentals of Power Semiconductor Devices</em>. Springer. (Ch. 3, 6: Power MOSFET, &amp; Ch. 9: IGBT).</li>
  <li>Rashid, M. H. (2014). <em>Power Electronics: Circuits, Devices, and Applications</em> (4th ed.). Pearson. (Ch. 2: Power Semiconductor Devices &amp; Thermal Design).</li>
  <li>Infineon Technologies. <em>IRF540NPbF / IRFI540NPbF HEXFET Power MOSFET Datasheet</em>. <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-irf540n-datasheet-en.pdf">infineon-irf540n-datasheet-en.pdf</a></li>
  <li>Vishay Siliconix / International Rectifier. <em>IRFP460 / IRFP460A Power MOSFET Datasheet (500 V, 0.27 &Omega;, 20 A, TO-247AC)</em>.</li>
  <li>Infineon Technologies. <em>IKW40N120T2 TrenchStop 2 1200 V 40 A IGBT DuoPack Datasheet</em>. <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n120t2-datasheet-en.pdf">infineon-ikw40n120t2-datasheet-en.pdf</a></li>
  <li>Infineon Technologies. <em>IR2110(S)-IR2113(S) 500V/600V High-Side and Low-Side Gate Driver IC Datasheet</em>. <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ir2110-datasheet-en.pdf">infineon-ir2110-datasheet-en.pdf</a></li>
</ol>
