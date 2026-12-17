<h1>Penguat Operasional: Dari Ideal ke Real (741, TL081)</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Op-amp ideal vs real; input offset voltage/bias current; common-mode rejection ratio (CMRR); GBW product; datasheet reading (741, TL081, OP07). TIDAK membahas penguat transistor diskret (Buku 10), penguat daya kelas A/B/D (Buku 11), filter aktif dan osilator (Buku 12), teori umpan balik dan kompensasi stabilitas lanjutan (Buku 13), penguat instrumentasi dan isolasi sensor (Buku 14), fisika derau lengkap Johnson/Shot/1/f (Buku 15), maupun penguat RF LNA dan mixer (Buku 16).</p>

<p><strong>Identitas Buku:</strong> Bidang 04 (Kelistrikan) — Cabang Elektronika, Semikonduktor, dan Mikroelektronika — Rumpun Elektronika Analog dan Penguat — <strong>Blueprint Buku 09</strong> (21 Bab, 107 Subbab). Target pembaca: mahasiswa teknik elektro/elektronika, praktisi instrumentasi, dan pengembang perangkat keras tingkat dasar hingga menengah. Prasyarat: analisis rangkaian listrik DC/AC dasar (Hukum Ohm, Kirchhoff, Thevenin, bilangan kompleks/fasor, dan skala desibel).</p>

<details>
<summary><h2>Bab 1: Fondasi dan Arsitektur Penguat Operasional (dari Ideal ke IC Monolitik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran penguat operasional (op-amp) dalam sistem analog modern, evolusi arsitektur dari tabung vakum ke rangkaian terpadu (IC) monolitik, serta anatomi blok internal yang menentukan parameter nyata pada LM741, TL081, dan OP07.</p>
  <details>
  <summary><h3>A. Kedudukan Op-Amp dan Perbandingan Tiga Generasi IC Rujukan</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan pemilihan tiga perangkat acuan—LM741 (BJT klasik), TL081 (masukan JFET), dan OP07 (BJT presisi)—sebagai tulang punggung analisis buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peta cakupan buku dan membedakan filosofi desain utama antara LM741, TL081, dan OP07 beserta rentang aplikasi masing-masing.</p>
  <h4>Poin bahasan</h4><p>Evolusi op-amp dari desain diskret ke IC monolitik; perbandingan arsitektur tahap masukan (BJT bipolar, JFET, dan BJT terkalibrasi/super-beta); posisi LM741, TL081, dan OP07 dalam spektrum penguat operasional; pemetaan keterkaitan dengan buku lain pada rumpun Elektronika Analog dan Penguat.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguat operasional (op-amp) adalah penguat tegangan diferensial ber-penguatan tinggi dengan keluaran berujung tunggal (single-ended). Simbol: $A_{OL}$ (penguatan lingkar terbuka, V/V atau dB), $V_+$ dan $V_-$ (tegangan masukan tak-pembalik dan pembalik, V), $V_S$ (tegangan catu daya, V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan awal spesifikasi: (1) identifikasi teknologi tahap masukan (BJT vs JFET); (2) bandingkan orde besaran $V_{OS}$ (mV pada 741/TL081 vs puluhan $\mu$V pada OP07); (3) periksa $I_B$ (puluhan nA hingga $\mu$A pada BJT vs puluhan pA pada JFET); (4) verifikasi kebutuhan $\text{GBW}$ dan $\text{SR}$. Persamaan dasar penguatan diferensial: $V_O = A_{OL}(V_+ - V_-)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu $V_S = \pm 15\text{ V}$, datasheet LM741 (TI SNOSC25D) mencatat $V_{OS}$ tipikal $1\text{ mV}$, TL081 (TI SLOS081) memakai masukan JFET berimpedansi $\sim 10^{12}\ \Omega$, sedangkan OP07E (Analog Devices Rev. G) menekan $V_{OS}$ hingga maks $75\ \mu\text{V}$. Latihan: Susun tabel perbandingan 3 baris untuk memilih satu IC awal bagi (a) penyangga sensor pH berimpedansi $100\text{ M}\Omega$, (b) penguat sinyal termokopel DC $1\text{ mV}$, dan (c) demonstrasi dasar laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses fabrikasi fotolitografi IC maupun tata letak fisik transistor (dibahas di Buku 08 rumpun Desain IC Digital, VLSI, dan FPGA) serta tidak membahas penguat daya audio kelas A/B/D (Buku 11). (Sumber: Sedra & Smith (2020); TI SNOSC25D (LM741); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan orientasi bagi seluruh Bab 2–21 dan khususnya Bab 19 (pembacaan datasheet komparatif).</p>
  <h4>Kesalahan umum</h4><p>Menganggap LM741 masih menjadi pilihan terbaik untuk desain produk baru hanya karena populer di buku ajar, padahal parameter offset, bias, dan slew rate-nya sudah kalah jauh dari op-amp presisi atau JFET modern.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Tiga Tahap Internal Op-Amp Monolitik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan struktur blok internal op-amp—tahap masukan diferensial, tahap penguatan tegangan (VAS), dan tahap keluaran—ke parameter yang tercantum di datasheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi ketiga tahap internal op-amp serta memetakan parameter non-ideal utama ke tahap yang paling berperan menimbulkannya.</p>
  <h4>Poin bahasan</h4><p>Tahap masukan diferensial (mengatur $V_{OS}$, $I_B$, $\text{CMRR}$, dan $R_{in}$); tahap penguatan tegangan/VAS dengan kapasitor kompensasi Miller ($A_{OL}$, kutub dominan $f_d$, $\text{GBW}$, dan $\text{SR}$); tahap keluaran kelas AB dorong-tarik ($R_O$, ayunan tegangan $V_{OH}/V_{OL}$, batas arus hubung singkat $I_{SC}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$g_{m1}$ (transkonduktansi tahap masukan, S), $C_C$ (kapasitor kompensasi internal, pF), $A_{OL} = A_1 A_2 A_3$ (perkalian penguatan tiga tahap), $R_O$ (impedansi keluaran lingkar terbuka, $\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis blok: (1) lacak jalur sinyal dari pin IN+/IN− menuju pasangan diferensial; (2) tentukan hubungan arus ekor $I_{tail}$ terhadap $\text{SR} = I_{tail}/C_C$; (3) nilai impedansi keluaran tahap ketiga terhadap beban $R_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada arsitektur klasik kelas LM741, kapasitor kompensasi $C_C = 30\text{ pF}$ berada di dalam chip sehingga membatasi slew rate di kisaran $0{,}5\text{ V}/\mu\text{s}$ (TI SNOSC25D) tetapi menjaga kestabilan pada penguatan satuan. Latihan: Jika suatu op-amp memiliki $I_{tail} = 20\ \mu\text{A}$ dan $C_C = 30\text{ pF}$, hitung estimasi slew rate teoretis menggunakan $\text{SR} \approx I_{tail}/C_C$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan tegangan-arus transistor BJT/MOSFET secara mendalam untuk penguat diskret (fokus Buku 10: Penguat Common-Emitter dan Darlington). (Sumber: Sedra & Smith (2020); TI SNOSC25D (LM741); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Mendasari pembahasan offset (Bab 7), arus bias (Bab 9), ayunan keluaran (Bab 14), dan kompensasi frekuensi internal (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengira impedansi masukan dan slew rate hanya bergantung pada tahap keluaran, padahal keduanya ditentukan dominan oleh tahap masukan dan kapasitor kompensasi pada VAS.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Pinout, Paket DIP-8/SOIC-8, dan Catu Daya Ganda vs Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tata letak pin standar industri untuk op-amp tunggal serta konsekuensi pemberian catu daya simetris (split supply) terhadap referensi sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca diagram pinout DIP-8/SOIC-8 untuk LM741, TL081, dan OP07 secara benar dan menjelaskan perbedaan catu ganda versus catu tunggal.</p>
  <h4>Poin bahasan</h4><p>Fungsi pin 1–8 pada LM741, TL081, dan OP07 (IN−, IN+, V−, V+, OUT, Offset Null/Trim, NC); perbedaan sensitivitas pin trim pada masing-masing IC; konsep tanah virtual (virtual ground) pada catu tunggal; risiko salah polaritas catu daya.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{CC}$ atau $V^+$ (rel catu positif, V), $V_{EE}$ atau $V^-$ (rel catu negatif, V), $V_S = V^+ - V^-$ (tegangan catu total, V), $V_{REF}$ (tegangan acuan tengah pada catu tunggal, umumnya $V_S/2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi pin sebelum menyalakan daya: (1) cocokkan kode paket (P/N untuk PDIP-8, D untuk SOIC-8) dengan tampilan atas (top view) datasheet; (2) periksa koneksi pin 7 ($V^+$) dan pin 4 ($V^-$); (3) biarkan pin 8 (NC) mengambang; (4) pastikan pin 1 dan 5 hanya dihubungkan sesuai skema trim datasheet terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741 DIP-8 (TI SNOSC25D), pin 2 adalah IN−, pin 3 adalah IN+, pin 4 adalah $V^-$, pin 6 adalah OUT, pin 7 adalah $V^+$, pin 1 &amp; 5 adalah Offset Null, dan pin 8 adalah NC. Latihan: Gambarlah tabel perbandingan koneksi pin 1 dan 5 antara LM741 (potensio $10\text{ k}\Omega$ ke $V^-$) dan OP07 (potensio $20\text{ k}\Omega$ ke $V^+$, sesuai datasheet ADI OP07).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang catu daya switching maupun regulator linier secara lengkap; hanya membahas antarmuka catu terhadap op-amp. (Sumber: Sedra & Smith (2020); TI SNOSC25D (LM741); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk Bab 13 (PSRR dan decoupling) serta Bab 20 (tata letak PCB dan keselamatan laboratorium).</p>
  <h4>Kesalahan umum</h4><p>Menyalin rangkaian potensiometer Offset Null LM741 (wiper ke $V^-$) secara langsung ke OP07 (yang meminta wiper ke $V^+$), sehingga merusak titik kerja atau memicu offset besar.</p>
  </details>
  <details>
  <summary><h3>D. Simbol Skematik, Konvensi Arus/Tegangan, dan Polaritas Masukan</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan pembacaan diagram rangkaian op-amp, konvensi tanda arus masuk, dan cara mengidentifikasi apakah umpan balik bersifat negatif atau positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konvensi arah arus dan tegangan standar pada simbol op-amp serta memverifikasi jenis umpan balik pada rangkaian nyata.</p>
  <h4>Poin bahasan</h4><p>Konvensi pasif vs aktif pada node keluaran op-amp; perbedaan terminal pembalik ($-$) dan tak-pembalik ($+$); identifikasi jalur umpan balik dari pin keluaran ke masukan; konvensi referensi tanah (GND) yang sering tersembunyi pada skematik buku teks.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{id} = v_+ - v_-$ (tegangan masukan diferensial, V), $v_{cm} = (v_+ + v_-)/2$ (tegangan mode bersama, V), $i_+, i_-$ (arus bias masuk ke terminal masukan, A), $i_o$ (arus keluaran, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi jalur umpan balik: (1) temukan komponen yang menghubungkan pin OUT (6) ke pin masukan; (2) jika jalur menuju IN− (2) tanpa pembalikan fasa tambahan, umpan balik bersifat negatif; (3) jika hanya menuju IN+ (3), umpan balik bersifat positif (komparator/osilator).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skematik penyangga tegangan sederhana, OUT langsung disambung ke IN− sehingga $v_- = v_o$ dan $v_+ = v_{in}$; jika $v_+$ naik, $v_{id}$ naik sehingga $v_o$ ikut naik dan memperkecil $v_{id}$ (umpan balik negatif stabil). Latihan: Tentukan jenis umpan balik pada 4 skematik dasar dengan membalik posisi resistor umpan balik antara pin 2 dan pin 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis dinamika osilator maupun pemicu Schmitt dengan umpan balik positif (dibahas pada Buku 12). (Sumber: Sedra & Smith (2020); TI SNOSC25D (LM741); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi analisis virtual short pada Bab 2 dan konfigurasi dasar Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Membaca skematik op-amp yang menghilangkan pin catu daya lalu mengira tegangan keluaran bebas melampaui batas rel catu yang sebenarnya terpasang.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Keselamatan Awal dan Batas Rating Maksimum Absolut</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pembacaan tabel Absolute Maximum Ratings sebelum merakit rangkaian uji guna mencegah kerusakan permanen IC maupun bahaya laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Absolute Maximum Ratings dari Recommended Operating Conditions serta menetapkan batas aman tegangan masukan, catu, dan disipasi daya.</p>
  <h4>Poin bahasan</h4><p>Tegangan catu maksimum mutlak ($V_S$ maks); tegangan diferensial dan mode bersama maksimum; batas durasi hubung singkat keluaran; rating suhu penyimpanan dan sambungan ($T_J$ maks $150^\circ\text{C}$); batas proteksi ESD model HBM.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{D,\max} = (T_{J,\max} - T_A)/\theta_{JA}$ (daya disipasi maksimum paket, W), $\theta_{JA}$ (resistansi termal sambungan-ke-lingkungan, $^\circ\text{C/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek aman pra-pengujian: (1) pastikan $|V_S| < V_{S,\max}$ dengan margin minimal $10\text{–}20\%$; (2) batasi arus masukan dengan resistor seri bila sinyal bisa hadir saat catu mati; (3) verifikasi $P_D$ total termasuk beban terhadap $P_{D,\max}$; (4) gunakan pembatas arus pada catu daya bangku (mis. $50\text{ mA}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LM741 (TI SNOSC25D) mencantumkan $T_{J,\max} = 150^\circ\text{C}$ dan proteksi hubung singkat keluaran kontinu, namun tegangan masukan tidak boleh melampaui tegangan catu (untuk $V_S < \pm 15\text{ V}$). Latihan: Untuk paket dengan $\theta_{JA} = 100^\circ\text{C/W}$ pada $T_A = 40^\circ\text{C}$, hitung $P_{D,\max}$ agar $T_J \le 125^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keselamatan instalasi tegangan tinggi AC jala-jala maupun isolasi medis IEC 60601 (isolasi sensor berada di Buku 14). (Sumber: Sedra & Smith (2020); TI SNOSC25D (LM741); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 14 (disipasi daya &amp; termal) dan Bab 20 (keselamatan pengukuran laboratorium).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan IC secara terus-menerus pada batas Absolute Maximum Ratings (mis. $\pm 22\text{ V}$ pada varian standar) dan mengasumsikan spesifikasi listrik tabel tetap berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Op-Amp Ideal dan Aturan Virtual Short pada Umpan Balik Negatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model matematis op-amp ideal menurut Sedra &amp; Smith (2020) dan Carter &amp; Brown (2016) sebagai acuan cepat analisis rangkaian, beserta syarat ketat kapan aturan virtual short sah dan kapan runtuh.</p>
  <details>
  <summary><h3>A. Lima Asumsi Dasar Op-Amp Ideal dan Implikasi Rangkaiannya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan sifat ideal op-amp sebagai sumber tegangan terkendali tegangan (VCVS) tanpa rugi dan memahami implikasi setiap asumsi pada persamaan simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan kelima asumsi op-amp ideal secara presisi dan mengaitkan setiap asumsi dengan konsekuensi listrik di terminal masukan dan keluaran.</p>
  <h4>Poin bahasan</h4><p>Penguatan lingkar terbuka tak terhingga ($A_{OL} \to \infty$); impedansi masukan tak terhingga ($R_{in} \to \infty \implies i_+ = i_- = 0$); impedansi keluaran nol ($R_O = 0$); lebar pita tak terhingga ($\text{GBW} \to \infty$); penolakan sempurna ($\text{CMRR} \to \infty$, $\text{PSRR} \to \infty$, $V_{OS} = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{OL} = \infty$, $R_{in} = \infty$, $R_O = 0$, $I_B = 0$, $V_{OS} = 0$, $\text{BW} = \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan ideal: (1) tetapkan $i_+ = i_- = 0$ pada persamaan hukum arus Kirchhoff (KCL); (2) bila umpan balik negatif aktif dan keluaran tidak jenuh, tetapkan $v_+ = v_-$; (3) perlakukan node keluaran sebagai sumber tegangan ideal yang mampu memasok arus tak terbatas sesuai beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $A_{OL} = 10^5$ dan $v_o = 5\text{ V}$ (tidak jenuh), tegangan diferensial $v_{id} = v_o/A_{OL} = 50\ \mu\text{V}$, yang cukup kecil untuk didekati sebagai $0\text{ V}$ pada analisis orde pertama. Latihan: Tentukan berapa nilai $v_{id}$ yang diperlukan untuk menghasilkan $v_o = -10\text{ V}$ jika $A_{OL} = 200\text{ V/mV}$ (OP07E).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas asal fisika non-idealitas internal secara rinci (diselesaikan bertahap pada Bab 5–17). (Sumber: Sedra & Smith (2020); Franco (2015); Carter & Brown (2016, TI SBOA092B).)</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan 'ideal vs real' pada seluruh buku, khususnya Bab 3–6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan asumsi $v_+ = v_-$ tanpa memeriksa terlebih dahulu apakah jalur umpan balik negatif benar-benar ada dan keluaran berada di daerah linier.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Virtual Short dan Virtual Ground</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsep hubung singkat semu (virtual short) dari hubung singkat fisik (physical short) dan menjelaskan pembentukan tanah semu (virtual ground).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mekanisme umpan balik negatif yang memaksa $v_+ \approx v_-$ tanpa adanya aliran arus di antara kedua terminal masukan.</p>
  <h4>Poin bahasan</h4><p>Hubung singkat fisik ($v_1=v_2$ dan arus mengalir bebas) vs virtual short ($v_+\approx v_-$ namun $i_+=i_-=0$); kondisi khusus virtual ground saat IN+ dihubungkan ke GND ($v_- \approx 0\text{ V}$); konsekuensi pengukuran menggunakan probe osiloskop berimpedansi $10\text{ M}\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_+ - v_- = \frac{v_o}{A_{OL}} \xrightarrow{A_{OL} \to \infty} 0\text{ V}$, dengan $i_+ = i_- = 0\text{ A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji validitas virtual short: (1) pastikan ada jalur umpan balik negatif dominan; (2) periksa tegangan keluaran ideal $v_{o,\text{ideal}}$ masih berada di dalam rentang ayunan ($V_{OL} < v_o < V_{OH}$); (3) pastikan frekuensi sinyal jauh di bawah lebar pita penguatan; (4) jika semua lolos, gunakan $v_- = v_+$ untuk menghitung KCL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat pembalik dengan $R_1 = 10\text{ k}\Omega$, $R_f = 100\text{ k}\Omega$, dan $v_{in} = 0{,}5\text{ V}$, node IN− berada di virtual ground ($0\text{ V}$) sehingga arus $i_1 = 0{,}5\text{ V}/10\text{ k}\Omega = 50\ \mu\text{A}$ seluruhnya mengalir lewat $R_f$, menghasilkan $v_o = -5\text{ V}$. Latihan: Jelaskan mengapa meletakkan resistor $100\ \Omega$ langsung antara pin 2 dan pin 3 akan merusak analisis rangkaian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perilaku virtual ground ketika terjadi saturasi slew rate atau distorsi frekuensi tinggi (dibahas pada Bab 16–17). (Sumber: Sedra & Smith (2020); Franco (2015); Carter & Brown (2016, TI SBOA092B).)</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk menurunkan persamaan rangkaian Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap node virtual ground terhubung secara fisik ke GND sehingga memasang kapasitor pintas besar dari IN− ke GND, yang justru memicu osilasi atau menurunkan stabilitas.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik Negatif sebagai Regulator Presisi Penguatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep inti faktor umpan balik ($\beta$) dan penguatan lingkar ($L = A_{OL}\beta$) sebagai alasan mengapa penguatan rangkaian hanya bergantung pada rasio resistor luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor umpan balik $\beta$, penguatan lingkar $A_{OL}\beta$, dan penguatan lingkar tertutup ideal $A_{CL}$ pada blok penguat dasar.</p>
  <h4>Poin bahasan</h4><p>Diagram blok penguatan lingkar tertutup ($A_{CL} = A_{OL}/(1 + A_{OL}\beta)$); konsep penguatan bising (noise gain, $1/\beta$); sensitivitas $A_{CL}$ terhadap variasi suhu dan proses produksi $A_{OL}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{CL} = \frac{A_{OL}}{1 + A_{OL}\beta}$, dengan sensitivitas $S_{A_{OL}}^{A_{CL}} = \frac{1}{1 + A_{OL}\beta}$. Untuk $A_{OL}\beta \gg 1$, $A_{CL} \approx \frac{1}{\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis blok: (1) putuskan simpul keluaran ke jaringan umpan balik untuk menemukan fraksi $\beta = v_f/v_o$; (2) hitung $A_{OL}\beta$; (3) nilai apakah syarat $A_{OL}\beta \ge 100$ terpenuhi agar galat penguatan di bawah $1\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penguat tak-pembalik dengan $R_1 = 1\text{ k}\Omega$ dan $R_f = 9\text{ k}\Omega$, diperoleh $\beta = R_1/(R_1+R_f) = 0{,}1$ sehingga $A_{CL,\text{ideal}} = 10\text{ V/V}$. Dengan $A_{OL} = 10^5$, galat penguatan statis hanya $\approx 1/(1 + 10^4) = 0{,}01\%$. Latihan: Hitung sensitivitas bila $A_{OL}$ turun setengah menjadi $5\times 10^4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kriteria Nyquist, diagram Bode lingkar lengkap, atau kompensasi margin fasa multi-kutub (fokus utama Buku 13: Feedback dan Stabilitas). (Sumber: Sedra & Smith (2020); Franco (2015); Carter & Brown (2016, TI SBOA092B).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ideal Bab 2 dengan galat penguatan statis Bab 5 dan lebar pita Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan noise gain ($1/\beta$) dengan signal gain pada penguat pembalik; padahal noise gain selalu bernilai $1 + R_f/R_1$ sedangkan signal gain bernilai $-R_f/R_1$.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Runtuhnya Model Ideal: Saturasi dan Lingkar Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kasus konkret di mana op-amp tidak lagi mematuhi virtual short—yakni saat digunakan sebagai komparator tanpa umpan balik atau ketika keluaran membentur rel catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi saturasi keluaran dan menghitung tegangan masukan ambang tempat op-amp keluar dari daerah linier.</p>
  <h4>Poin bahasan</h4><p>Saturasi positif ($V_{OH}$) dan negatif ($V_{OL}$); ketidakseimbangan tegangan masukan $v_+ \neq v_-$ saat saturasi; alasan mengapa op-amp umum tidak dianjurkan sebagai komparator cepat (sesuai Carter &amp; Brown, TI SBOA092B).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{in,\text{sat}} = \frac{V_{OH}}{A_{CL}}$ (positif) dan $\frac{V_{OL}}{A_{CL}}$ (negatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan saturasi: (1) hitung $v_o$ menggunakan rumus ideal; (2) bandingkan dengan batas datasheet ($V_{OH}, V_{OL}$ pada $R_L$ aktual); (3) jika terlampaui, kunci $v_o$ ke rel batas tersebut dan batalkan asumsi $v_+ = v_-$; (4) hitung ulang node masukan menggunakan pembagi tegangan pasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu $\pm 15\text{ V}$ dengan ayunan aman LM741 $\pm 13\text{ V}$ ($R_L = 10\text{ k}\Omega$) dan penguatan $A_{CL} = 100\text{ V/V}$, sinyal masukan $v_{in} = 0{,}2\text{ V}$ menuntut $v_o = 20\text{ V}$, sehingga keluaran terpotong di $+13\text{ V}$ dan virtual short runtuh. Latihan: Tentukan nilai $v_-$ ketika $v_{in} = 0{,}2\text{ V}$ pada penguat pembalik $R_1=1\text{ k}\Omega, R_f=100\text{ k}\Omega$ yang jenuh di $v_o = -13\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian komparator jendela maupun osilator relaksasi dengan komponen komparator khusus (LM311/LM393). (Sumber: Sedra & Smith (2020); Franco (2015); Carter & Brown (2016, TI SBOA092B).)</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis ayunan keluaran nyata pada Bab 14 dan inversi fasa pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tetap menggunakan $v_- = 0\text{ V}$ untuk menghitung arus resistor pada rangkaian yang keluarannya sudah jelas terpotong (clipping).</p>
  </details>
  <details>
  <summary><h3>E. Metodologi Analisis Simpul (KCL) Terstruktur untuk Rangkaian Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menyusun algoritma analisis rangkaian berbasis KCL yang konsisten agar pembaca mampu menganalisis topologi resistif kompleks tanpa menghafal rumus jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan rangkaian op-amp bertingkat atau multi-resistor dengan langkah KCL yang dapat diaudit dan bebas kesalahan tanda.</p>
  <h4>Poin bahasan</h4><p>Pemilihan node masukan IN− dan IN+ untuk KCL; substitusi kendala virtual short; verifikasi arus keluar op-amp ($i_o \neq 0$ sehingga KCL tidak boleh langsung diterapkan pada node OUT tanpa variabel $i_o$); pemeriksaan dimensi dan batas ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{k} \frac{v_- - v_k}{R_k} = 0$ (ideal) dan $\sum_{m} \frac{v_+ - v_m}{R_m} = 0$ (ideal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 5 langkah: (1) tandai semua node dan ground; (2) periksa keberadaan umpan balik negatif; (3) tulis KCL di node IN+ (untuk mencari $v_+$); (4) tulis KCL di node IN− dengan kendala $v_- = v_+$; (5) hitung $v_o$ dan periksa apakah masih di dalam batas ayunan catu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analisis jaringan umpan balik-T (T-network) pada penguat pembalik menunjukkan cara memperoleh penguatan tinggi ($-1000$) menggunakan resistor bernilai moderat ($10\text{ k}\Omega$ dan $100\text{ k}\Omega$) tanpa memakai resistor $10\text{ M}\Omega$ yang bising. Latihan: Turunkan rumus $v_o/v_{in}$ untuk T-network dengan $R_1 = 10\text{ k}\Omega$, $R_2 = R_3 = 10\text{ k}\Omega$, dan resistor cabang ke ground $R_4 = 1\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis domain-s rangkaian reaktif filter aktif orde dua (dibahas pada Buku 12). (Sumber: Sedra & Smith (2020); Franco (2015); Carter & Brown (2016, TI SBOA092B).)</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang secara langsung pada Bab 3, Bab 4, dan saat menyertakan sumber galat $V_{OS}$ serta $I_B$ di Bab 7–10.</p>
  <h4>Kesalahan umum</h4><p>Menulis persamaan KCL di pin keluaran op-amp dengan mengasumsikan arus pin keluaran sama dengan nol, sehingga menghasilkan sistem persamaan yang kontradiktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konfigurasi Dasar Penguat Resistif: Pembalik, Tak-Pembalik, dan Penyangga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tiga blok bangunan paling mendasar penguat operasional dalam mode ideal beserta perhitungan penguatan, impedansi, toleransi resistor, dan batas arus beban praktis.</p>
  <details>
  <summary><h3>A. Penguat Pembalik (Inverting Amplifier): Derivasi dan Trade-off Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penguatan dan impedansi masukan penguat pembalik serta memahami kompromi antara penguatan tinggi, nilai resistor, dan arus beban sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penguat pembalik untuk spesifikasi penguatan dan impedansi masukan tertentu dengan mempertimbangkan toleransi resistor standar E96.</p>
  <h4>Poin bahasan</h4><p>Persamaan penguatan $A_v = -R_f/R_1$; impedansi masukan $Z_{in} = R_1$ (dibatasi virtual ground); pemilihan rasio resistor tanpa melanggar batas arus sumber maupun arus keluaran op-amp; efek toleransi $1\%$ vs $0{,}1\%$ pada akurasi penguatan.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_v = \frac{v_o}{v_{in}} = -\frac{R_f}{R_1}$, $Z_{in} \approx R_1$, batas arus keluaran $|i_o| = |v_o/R_f| + |v_o/R_L|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) tetapkan $R_1 \ge 10 \times R_{s,\text{sumber}}$ (umumnya $1\text{ k}\Omega\text{–}100\text{ k}\Omega$); (2) hitung $R_f = |A_v| R_1$; (3) pilih nilai standar E24/E96; (4) verifikasi $|i_o|$ total tidak memicu batas arus op-amp; (5) siapkan posisi resistor $R_p = R_1 \parallel R_f$ di IN+ bila memakai op-amp BJT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain $A_v = -10\text{ V/V}$ dengan $Z_{in} \ge 10\text{ k}\Omega$: pilih $R_1 = 10{,}0\text{ k}\Omega$ (1%) dan $R_f = 100\text{ k}\Omega$ (1%). Galat kasus terburuk akibat toleransi resistor adalah $\pm 2\%$ (rentang $A_v$ dari $-9{,}80$ hingga $-10{,}20$). Latihan: Hitung daya disipasi di $R_f$ jika keluaran sinus memiliki amplitudo puncak $10\text{ V}$ pada $R_f = 10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis derau termal Johnson secara mendalam pada resistor umpan balik (dibahas mendalam di Buku 15). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi rangkaian penjumlah pembalik (Bab 4) dan kompensasi bias (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor $R_1$ terlalu kecil (mis. $100\ \Omega$) sehingga membebani sumber sinyal dan menguras arus keluaran op-amp, atau terlalu besar ($10\text{ M}\Omega$) sehingga arus bias mendominasi offset.</p>
  </details>
  <details>
  <summary><h3>B. Penguat Tak-Pembalik (Non-Inverting Amplifier): Penguatan dan Noise Gain</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penguatan tak-pembalik dan menonjolkan keunggulannya dalam memberikan impedansi masukan sangat tinggi bagi sumber sinyal sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penguat tak-pembalik dan mengevaluasi keunggulan impedansi masukannya dibandingkan konfigurasi pembalik.</p>
  <h4>Poin bahasan</h4><p>Persamaan $A_v = 1 + R_f/R_1$; batas penguatan minimum ideal sebesar $+1$; kesamaan signal gain dan noise gain ($1/\beta$); kepekaan terhadap tegangan mode bersama $V_{CM} = v_{in}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_v = \frac{v_o}{v_{in}} = 1 + \frac{R_f}{R_1}$, $\beta = \frac{R_1}{R_1 + R_f}$, $v_{cm} = v_{in}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) periksa rentang $v_{in}$ agar selalu berada di dalam $V_{ICM}$ datasheet; (2) tentukan $R_1 + R_f$ di kisaran $10\text{ k}\Omega\text{–}100\text{ k}\Omega$ agar arus umpan balik moderat; (3) pilih pasangan E96 terdekat dengan $R_f/R_1 = A_v - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $A_v = +11\text{ V/V}$, pilih $R_1 = 1{,}00\text{ k}\Omega$ dan $R_f = 10{,}0\text{ k}\Omega$. Berbeda dari penguat pembalik, sinyal masukan $v_{in} = 1\text{ V}$ memunculkan tegangan mode bersama $1\text{ V}$ sehingga menuntut CMRR op-amp yang memadai. Latihan: Mengapa penguat tak-pembalik tidak dapat menghasilkan pelemahan sinyal ($0 < A_v < 1$) tanpa pembagi tegangan tambahan di masukan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas efek penguatan terhadap CMRR secara kuantitatif (dikupas tuntas pada Bab 12). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman bagi penyangga tegangan (Subbab 3.C) dan pengujian parameter mode bersama (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa penguat tak-pembalik selalu menerima tegangan mode bersama penuh sebesar $v_{in}$, berbeda dari penguat pembalik yang kedua masukannya dekat $0\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>C. Penyangga Tegangan (Voltage Follower) dan Implikasi Stabilitas Beban</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus khusus $R_f = 0, R_1 = \infty$ untuk isolasi impedansi serta membahas masalah beban kapasitif yang sering terjadi di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyangga tegangan untuk mencegah efek pembebanan antar-tahap dan mengenali tanda awal ketidakstabilan akibat beban kapasitif.</p>
  <h4>Poin bahasan</h4><p>Persamaan ideal $v_o = v_{in}$; $\beta = 1$ (kondisi uji kestabilan terberat); pengaruh $R_{in,cm}$ dan $C_{in}$ terhadap sumber berimpedansi tinggi; efek resistor isolasi seri ($R_{iso}$) sederhana saat mengemudikan kabel koaksial pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_v = 1$, $\beta = 1$, $Z_{in,\text{ideal}} = \infty$, $Z_{out,\text{ideal}} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan penyangga: (1) pastikan op-amp berstatus <em>unity-gain stable</em> di datasheet; (2) periksa $V_{ICM}$ terhadap sinyal masukan puncak; (3) bila mengemudikan kabel/beban kapasitif $> 100\text{ pF}$, sisipkan resistor isolasi seri $R_{iso}$ kecil ($22\text{–}100\ \Omega$) di luar simpul umpan balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber sensor berimpedansi $100\text{ k}\Omega$ dihubungkan ke beban $1\text{ k}\Omega$: tanpa penyangga, sinyal anjlok ke $0{,}99\%$ ($1/101$); dengan penyangga TL081 ($R_{in} \approx 10^{12}\ \Omega$), sinyal hampir $100\%$ utuh di keluaran. Latihan: Mengapa penyangga ($\beta=1$) merupakan konfigurasi paling sensitif terhadap osilasi dibanding penguat $A_v = +10$ ($\beta=0{,}1$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang kompensasi <em>in-the-loop</em> kompleks dengan jaringan RC (fokus Buku 13: Feedback dan Stabilitas). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 6 (impedansi masukan/keluaran real) dan Bab 17 (respons transien/overshoot).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jalur umpan balik penyangga hanya berupa kawat pendek lalu langsung menggerakkan beban kapasitif $10\text{ nF}$, menyebabkan ringing hebat atau osilasi kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Rasio Resistor dan Koefisien Suhu (TCR)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak ketidaksempurnaan komponen pasif luar—toleransi awal dan koefisien suhu resistor—terhadap presisi penguatan yang melampaui galat op-amp sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat penguatan kasus terburuk dan pergeseran termal akibat toleransi serta ketidaksesuaian TCR antara $R_f$ dan $R_1$.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas penguatan terhadap $R_f$ dan $R_1$; perbedaan resistor <em>thick-film</em> standar ($\pm 100\text{ ppm}/^\circ\text{C}$) vs <em>thin-film</em> terpadu ($\pm 5\text{–}25\text{ ppm}/^\circ\text{C}$); prinsip pelacakan rasio (ratio tracking) pada jaringan resistor satu substrat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta A_v}{A_v} \approx \frac{\Delta R_f}{R_f} - \frac{\Delta R_1}{R_1}$ (pembalik); $\frac{\Delta A_v}{A_v} \approx \frac{R_f}{R_1+R_f}\left(\frac{\Delta R_f}{R_f} - \frac{\Delta R_1}{R_1}\right)$ (tak-pembalik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur anggaran galat pasif: (1) masukkan toleransi awal resistor ($\epsilon_R$) dan perubahan suhu kerja ($\Delta T$); (2) hitung $\Delta R/R = \epsilon_R + \text{TCR}\cdot\Delta T$; (3) evaluasi apakah galat pasif sudah jauh lebih besar dari galat akibat $A_{OL}$ terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat pembalik $A_v = -10$ menggunakan dua resistor $1\%$ dengan $\text{TCR} = 100\text{ ppm}/^\circ\text{C}$ pada rentang $\Delta T = 50^\circ\text{C}$, pergeseran termal rasio kasus terburuk mencapai $2 \times 100\text{ ppm}/^\circ\text{C} \times 50^\circ\text{C} = 1\%$. Latihan: Bandingkan galat tersebut dengan galat statis akibat $A_{OL} = 200\text{ V/mV}$ pada OP07E.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi reliabilitas mekanik atau derating daya resistor SMD tegangan tinggi. (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman terhadap mismatch resistor pada penguat diferensial Bab 4 dan CMRR sistem Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp presisi mahal seperti OP07 tetapi memasangkannya dengan resistor film karbon $5\%$ yang mendominasi galat sistem.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kinerja Praktis Konfigurasi Pembalik vs Tak-Pembalik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kerangka keputusan teknik untuk memilih konfigurasi dasar yang paling cocok berdasarkan impedansi sumber, fasa sinyal, tegangan mode bersama, dan CMRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan konfigurasi penguat optimal bagi kasus sumber sinyal spesifik beserta pembenaran kuantitatifnya.</p>
  <h4>Poin bahasan</h4><p>Matriks perbandingan: impedansi masukan, pembalikan fasa, tegangan mode bersama $V_{CM}$, fleksibilitas penguatan $< 1$, kebutuhan kompensasi bias, dan galat akibat CMRR terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria utama: $Z_{in,\text{inv}} = R_1$ vs $Z_{in,\text{non-inv}} \gg R_1$; $V_{CM,\text{inv}} \approx 0$ vs $V_{CM,\text{non-inv}} = v_{in}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) periksa apakah sumber dapat menggerakkan $R_1$ (jika tidak, condong ke tak-pembalik); (2) periksa apakah $V_{CM}$ tinggi akan menurunkan akurasi akibat CMRR terbatas (jika ya, condong ke pembalik); (3) evaluasi apakah pembalikan polaritas $180^\circ$ diizinkan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penguat tegangan presisi dari referensi rendah-impedansi dengan kebutuhan linearitas sangat tinggi menggunakan LM741 ($\text{CMRR} \ge 70\text{ dB}$), konfigurasi pembalik unggul karena meniadakan galat mode bersama. Latihan: Pilih konfigurasi untuk membaca keluaran potensiometer $50\text{ k}\Omega$ dengan akurasi $0{,}5\%$ dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan arsitektur tiga-op-amp (dibahas di Buku 14). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi dasar Bab 3 sekaligus menjembatani ke rangkaian multi-masukan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konfigurasi pembalik dan tak-pembalik sepenuhnya setara secara kinerja hanya karena keduanya dapat dibuat memiliki besaran penguatan $|A_v| = 10$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rangkaian Penguat Penjumlah, Pengurang, dan Penguat Diferensial Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis resistif dasar ke pemrosesan banyak sinyal masukan secara linier, terutama penjumlah berbobot dan penguat diferensial satu-op-amp beserta keterbatasannya.</p>
  <details>
  <summary><h3>A. Penguat Penjumlah Pembalik (Inverting Summing Amplifier)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi alih penjumlah berbobot dan pencampur sinyal audio/DC sederhana berbasis virtual ground.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penguat penjumlah dengan bobot tertentu dan memastikan tidak ada interaksi saling-beban antar-sumber sinyal.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi pada virtual ground; penguatan independen tiap cabang ($-R_f/R_k$); perataan sinyal (averager); perhitungan <em>noise gain</em> total berdasarkan paralel semua resistor masukan.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_o = -R_f \sum_{k=1}^{n} \frac{v_k}{R_k}$; <em>noise gain</em> $G_N = 1 + \frac{R_f}{R_1 \parallel R_2 \parallel \dots \parallel R_n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) tentukan bobot $w_k = R_f/R_k$ untuk setiap masukan; (2) pilih nilai $R_f$ moderat ($10\text{ k}\Omega\text{–}100\text{ k}\Omega$); (3) hitung $R_k = R_f/w_k$; (4) periksa nilai <em>noise gain</em> $G_N$ karena turut mengalikan $V_{OS}$ dan membatasi lebar pita.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pencampur 3 masukan dengan $v_o = -(v_1 + 2v_2 + 0{,}5v_3)$ menggunakan $R_f = 20\text{ k}\Omega$ membutuhkan $R_1 = 20\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$, dan $R_3 = 40\text{ k}\Omega$. Nilai <em>noise gain</em> adalah $1 + 20/(20\parallel 10\parallel 40) = 4{,}5\text{ V/V}$. Latihan: Hitung keluaran DC puncak jika ketiga masukan bernilai $1\text{ V}$ dan periksa apakah aman pada catu $\pm 5\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mixer frekuensi RF maupun penjumlahan domain arus frekuensi tinggi (Buku 16). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknik injeksi tegangan offset (Bab 8) dan studi kasus anggaran galat (Bab 21).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan <em>noise gain</em> saat menambahkan banyak kanal masukan dengan impedansi kecil, yang memperbesar offset keluaran dan mempersempit lebar pita efektif.</p>
  </details>
  <details>
  <summary><h3>B. Penguat Penjumlah Tak-Pembalik dan Pengaruh Interaksi Antar-Masukan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis topologi penjumlah tak-pembalik untuk kasus tertentu dan menyoroti kelemahan pembebanan silang antar-sumber dibandingkan tipe pembalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan keluaran penjumlah tak-pembalik menggunakan teorema Millman/superposisi dan mengevaluasi keterbatasannya.</p>
  <h4>Poin bahasan</h4><p>Teorema Millman pada node IN+; interaksi impedansi antar-sumber masukan; keterbatasan penyetelan bobot secara independen; perbandingan jumlah komponen terhadap versi pembalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 2 masukan sama resistor ($R_1=R_2$): $v_+ = (v_1+v_2)/2$ dan $v_o = (1 + R_f/R_g)\cdot (v_1+v_2)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) hitung $v_+$ menggunakan pembagi tegangan superposisi (mematikan satu sumber sekaligus); (2) kalikan $v_+$ dengan penguatan tak-pembalik $(1 + R_f/R_g)$; (3) periksa efek jika salah satu sumber memiliki impedansi keluaran $R_s$ besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penjumlah 2-kanal dengan bobot $+1$ masing-masing ($R_1 = R_2 = 10\text{ k}\Omega$), tetapkan $R_f = R_g = 10\text{ k}\Omega$ agar $v_o = 2 \cdot (v_1+v_2)/2 = v_1 + v_2$. Latihan: Hitung galat pada kanal $v_1$ bila sumber $v_2$ diputus (mengambang) dalam rangkaian tak-pembalik ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyaring aktif multi-masukan maupun pemroses audio profesional lengkap. (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke penguat diferensial satu-op-amp (Subbab 4.C).</p>
  <h4>Kesalahan umum</h4><p>Mengubah salah satu resistor bobot masukan pada penjumlah tak-pembalik sambil mengira bobot masukan lainnya tidak ikut berubah.</p>
  </details>
  <details>
  <summary><h3>C. Penguat Diferensial (Difference Amplifier) Satu Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi pengurangan dua sinyal serta syarat kesetimbangan jembatan resistor agar tegangan mode bersama dapat ditolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan keluaran lengkap penguat diferensial satu-op-amp dan mengidentifikasi syarat kesetimbangan rasio resistor.</p>
  <h4>Poin bahasan</h4><p>Superposisi masukan $v_1$ (pembalik) dan $v_2$ (tak-pembalik); kondisi rasio seimbang $R_2/R_1 = R_4/R_3$; penguatan diferensial $A_d$; kelemahan asimetri impedansi masukan terhadap $v_1$ dan $v_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_o = \frac{R_4}{R_3+R_4}\left(1 + \frac{R_2}{R_1}\right)v_2 - \frac{R_2}{R_1}v_1$. Bila $R_2/R_1 = R_4/R_3$, maka $v_o = \frac{R_2}{R_1}(v_2 - v_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain dasar: (1) tetapkan penguatan diferensial $A_d = R_2/R_1$; (2) pilih $R_1 = R_3$ dan $R_2 = R_4$; (3) gunakan pasangan resistor berakurasi tinggi (minimal $0{,}1\%$ atau jaringan <em>matched</em>); (4) pastikan impedansi sumber $R_{s1}, R_{s2}$ jauh lebih kecil dari $R_1, R_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $v_o = 5(v_2 - v_1)$, pilih $R_1 = R_3 = 10{,}0\text{ k}\Omega$ dan $R_2 = R_4 = 50{,}0\text{ k}\Omega$. Jika $v_1 = 2{,}0\text{ V}$ dan $v_2 = 2{,}4\text{ V}$, keluaran idealnya $v_o = 2{,}0\text{ V}$ dengan mode bersama $2{,}2\text{ V}$ tertolak sempurna secara ideal. Latihan: Hitung impedansi masukan yang dilihat masing-masing oleh sumber $v_2$ (ketika $v_1=0$) dan $v_1$ (ketika $v_2=0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguat instrumentasi 3-op-amp, penguat isolasi, maupun akuisisi jembatan Wheatstone (seluruhnya fokus Buku 14). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuantitatif bagi perhitungan CMRR akibat ketidakcocokan resistor di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor $1\%$ atau $5\%$ acak lalu mengharapkan penolakan mode bersama sebesar $90\text{ dB}$ seperti yang tertulis di datasheet op-amp.</p>
  </details>
  <details>
  <summary><h3>D. Asimetri Impedansi Masukan dan Beban Sumber pada Penguat Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa impedansi masukan yang tidak sama antara kedua terminal penguat diferensial satu-op-amp memunculkan galat mode bersama pada sinyal nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung impedansi masukan diferensial dan mode bersama dari penguat diferensial satu-op-amp serta efek resistansi sumber tak-seimbang.</p>
  <h4>Poin bahasan</h4><p>Impedansi masukan sisi tak-pembalik ($R_3 + R_4$) vs sisi pembalik ($R_1$ saat $v_2=0$); pembagi tegangan dengan resistansi sumber $R_{s1}, R_{s2}$; strategi menaikkan nilai resistor vs konsekuensi arus bias.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{in,2} = R_3 + R_4$, $Z_{in,1} \approx R_1$ (untuk $v_2=0$). Resistansi sumber $R_s$ menambah efektif menjadi $R_1 + R_{s1}$ dan $R_3 + R_{s2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan pembebanan sumber: (1) tambahkan $R_{s1}$ ke $R_1$ dan $R_{s2}$ ke $R_3$; (2) hitung rasio baru $R_2/(R_1+R_{s1})$ vs $R_4/(R_3+R_{s2})$; (3) pastikan selisihnya di bawah batas galat yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat $R_1=R_3=10\text{ k}\Omega, R_2=R_4=10\text{ k}\Omega$, jika sumber $v_1$ memiliki $R_{s1} = 100\ \Omega$ sementara $R_{s2} = 0$, maka penguatan efektif sisi pembalik turun menjadi $10\text{ k}/10{,}1\text{ k} = 0{,}9901$, merusak penolakan mode bersama drastis. Latihan: Tentukan nilai minimum $R_1$ agar ketidakseimbangan $R_{s1} = 100\ \Omega$ mengubah rasio $< 0{,}01\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tahap penyangga masukan penguat instrumentasi (Buku 14). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan Bab 6 (impedansi) dan Bab 12 (CMRR sistem).</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio resistor di papan PCB sudah sempurna sehingga lupa bahwa resistansi keluaran sensor yang tak-seimbang langsung menjadi bagian dari $R_1$ dan $R_3$.</p>
  </details>
  <details>
  <summary><h3>E. Konversi Arus-ke-Tegangan (TIA Dasar) sebagai Aplikasi Virtual Ground</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh ringkas penerapan virtual ground pada konversi arus kecil ke tegangan tanpa melebar ke analisis penguat sensor penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas transimpedansi dasar dan batas tegangan akibat arus bias masukan op-amp.</p>
  <h4>Poin bahasan</h4><p>Hubungan $v_o = -I_{in} R_f$; pemilihan op-amp berarus bias sangat rendah (JFET seperti TL081 vs BJT seperti LM741); peran kapasitor umpan balik kecil $C_f$ secara kualitatif untuk mencegah <em>peaking</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_o = -I_{in} R_f$; galat DC dasar akibat bias $V_{O,err} \approx I_B R_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain dasar TIA statis: (1) tentukan penguatan $R_f = |V_{o,\max}/I_{in,\max}|$; (2) bandingkan $I_B$ datasheet dengan $I_{in,\min}$; (3) pastikan $|I_B| \ll I_{in,\min}$ agar rasio sinyal-terhadap-galat DC terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengonversi arus fotodioda $1\ \mu\text{A}$ menjadi $-1\text{ V}$, dibutuhkan $R_f = 1\text{ M}\Omega$. Dengan LM741 ($I_B$ typ $80\text{ nA}$, maks $500\text{ nA}$), galat DC saja sudah $80\text{ mV}$ hingga $500\text{ mV}$ ($8\text{–}50\%$), sedangkan TL081 (orde puluhan pA) menekan galat DC di bawah $0{,}2\text{ mV}$ pada $25^\circ\text{C}$. Latihan: Hitung galat DC bila suhu sambungan TL081 naik $40^\circ\text{C}$ (arus bias JFET berlipat dua tiap $10^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis derau optoelektronik lengkap atau desain stabilitas TIA fotodioda berkapasitansi tinggi (Buku 15 &amp; Buku 13). (Sumber: Franco (2015); Carter & Brown (2016, TI SBOA092B); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi praktis yang sangat kuat bagi pembahasan arus bias JFET vs BJT di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan LM741 pada rangkaian TIA $1\text{ M}\Omega$ sehingga tegangan keluaran tergeser besar bahkan saat tidak ada arus sinyal masuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengaruh Penguatan Lingkar Terbuka Terhingga (A_OL) terhadap Akurasi Penguatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mulai beralih dari model ideal ke parameter nyata dengan mengkuantifikasi penguatan lingkar terbuka $A_{OL}$ yang terhingga, variasi terhadap beban/suhu, serta galat penguatan statis.</p>
  <details>
  <summary><h3>A. Batas Fisika dan Spesifikasi Datasheet Penguatan Lingkar Terbuka (A_OL)</h3></summary>
  <p><strong>Catatan:</strong> Membaca parameter $A_{OL}$ (sering ditulis $A_{VO}$ atau $A_{VOL}$) pada datasheet LM741, TL081, dan OP07 beserta syarat uji beban dan ayunan keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi $A_{OL}$ antara satuan linear (V/mV atau V/V) dan desibel (dB) serta menginterpretasikan nilai minimum vs tipikal.</p>
  <h4>Poin bahasan</h4><p>Definisi $A_{OL} = \Delta V_O / \Delta V_{ID}$ pada kondisi DC/frekuensi sangat rendah; syarat beban $R_L$ (mis. $\ge 2\text{ k}\Omega$) dan rentang $V_O$; perbandingan LM741, TL081, dan OP07.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{OL,\text{dB}} = 20 \log_{10}(A_{OL,\text{V/V}})$, dengan $1\text{ V/mV} = 1000\text{ V/V} = 60\text{ dB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca datasheet: (1) periksa satuan kolom (`V/mV`, `V/V`, atau `dB`); (2) selalu gunakan nilai <em>Minimum</em> untuk perhitungan anggaran galat desain; (3) periksa suhu kerja dan $R_L$ uji; (4) konversi seluruh nilai ke V/V sebelum substitusi ke rumus $A_{CL}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $R_L \ge 2\text{ k}\Omega$, LM741 memiliki $A_{OL}$ min $50\text{ V/mV}$ ($94\text{ dB}$, TI SNOSC25D) sedangkan OP07E memiliki $A_{VO}$ min $200\text{ V/mV}$ ($106\text{ dB}$) dan tipikal $500\text{ V/mV}$ ($114\text{ dB}$, ADI Rev. G). Latihan: Konversikan nilai $A_{VO} = 450\text{ V/mV}$ (typ OP07C) ke dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas perilaku penurunan $A_{OL}$ terhadap frekuensi (ditangani lengkap di Bab 15–16). (Sumber: Franco (2015); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi perhitungan galat penguatan di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai $A_{OL}$ dalam dB dan V/V secara langsung dalam rumus $A_{CL} = A_{OL}/(1 + A_{OL}\beta)$, atau memakai nilai tipikal saat menghitung jaminan spesifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Galat Penguatan Statis (Gain Error) pada Penguat Pembalik dan Tak-Pembalik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penyimpangan penguatan lingkar tertutup nyata dari nilai ideal akibat $A_{OL}$ terbatas sebagai fungsi faktor umpan balik $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung persentase galat penguatan statis pada konfigurasi pembalik dan tak-pembalik.</p>
  <h4>Poin bahasan</h4><p>Rumus eksak $A_{CL} = A_{CL,\text{ideal}} \cdot \frac{A_{OL}\beta}{1 + A_{OL}\beta}$; penurunan rumus galat persentase; perbedaan pengaruh untuk penguatan tinggi vs rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{GE}(\%) = -\frac{1}{1 + A_{OL}\beta} \times 100\% \approx -\frac{100\%}{A_{OL}\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung <em>noise gain</em> $1/\beta = 1 + R_f/R_1$; (2) hitung $A_{OL}\beta = A_{OL}/(1/\beta)$; (3) substitusikan ke rumus GE; (4) jika $|\text{GE}|$ melebihi target sistem, pilih op-amp ber-$A_{OL}$ lebih besar atau bagi menjadi dua tahap penguat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penguat presisi $A_{CL,\text{ideal}} = +1000\text{ V/V}$ ($\beta = 0{,}001$), LM741 ($A_{OL,\min} = 5\times 10^4$) menghasilkan $A_{OL}\beta = 50$ sehingga galat penguatan mencapai $-1{,}96\%$! Dengan OP07E ($A_{VO,\min} = 2\times 10^5$), $A_{OL}\beta = 200$ dan galat turun menjadi $-0{,}50\%$. Latihan: Hitung nilai $A_{OL}$ minimum agar galat statis pada $A_{CL} = -100$ tidak melebihi $0{,}05\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan galat akibat toleransi resistor pada rumus utama ini (telah dipisah di Subbab 3.D dan digabung di Bab 21). (Sumber: Franco (2015); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan konsep kaskade dua tahap (Subbab 5.E) dan Bab 16 (penguatan AC).</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat penguatan $A_{OL}$ dapat dihilangkan hanya dengan memakai resistor $0{,}01\%$.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Beban Resistif (R_L) terhadap Degradasi A_OL</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penurunan resistansi beban $R_L$ memperbesar arus keluaran, menurunkan penguatan tahap keluaran, dan memperburuk $A_{OL}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan penurunan $A_{OL}$ dan kenaikan galat penguatan saat mengemudikan beban berat mendekati batas spesifikasi datasheet.</p>
  <h4>Poin bahasan</h4><p>Efek pembagi tegangan antara $R_O$ dan $R_L$; kurva $A_{OL}$ vs $R_L$ dalam datasheet; kenaikan distorsi termal internal saat disipasi beban meningkat.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{OL,\text{beban}} \approx A_{OL,0} \cdot \frac{R_L}{R_L + R_O}$ (model orde pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan beban: (1) hitung beban efektif paralel $R_{L,\text{eff}} = R_L \parallel (R_f + R_1)$; (2) bandingkan $R_{L,\text{eff}}$ dengan syarat uji datasheet (mis. $2\text{ k}\Omega$ atau $10\text{ k}\Omega$); (3) periksa apakah $A_{OL}$ menurun di kurva datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada OP07E ($R_O = 60\ \Omega$, ADI Rev. G), beban $R_L = 10\text{ k}\Omega$ menjaga $99{,}4\%$ penguatan, sedangkan beban $R_L = 500\ \Omega$ menurunkan rasio pembagi tegangan serta mempersempit ayunan keluaran dan menurunkan $A_{VO,\min}$ dari $200\text{ V/mV}$ ke $150\text{ V/mV}$. Latihan: Hitung $R_{L,\text{eff}}$ bila $R_L = 2{,}2\text{ k}\Omega$, $R_f = 10\text{ k}\Omega$, dan $R_1 = 1\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian penguat arus tambahan (<em>power booster</em>/kelas AB diskret, fokus Buku 11). (Sumber: Franco (2015); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 6 (impedansi keluaran lingkar tertutup) dan Bab 14 (ayunan keluaran vs $R_L$).</p>
  <h4>Kesalahan umum</h4><p>Melupakan jalur umpan balik $R_f + R_1$ sebagai beban tambahan yang harus dikemudikan oleh pin keluaran op-amp.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaklinieran A_OL dan Variasi terhadap Suhu Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa $A_{OL}$ bukan konstanta tunggal melainkan berubah terhadap titik tegangan keluaran $V_O$ dan suhu sambungan $T_J$, memicu galat non-linearitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh pergeseran $A_{OL}$ terhadap suhu dan tegangan keluaran menggunakan kurva karakteristik datasheet.</p>
  <h4>Poin bahasan</h4><p>Fenomena <em>gain nonlinearity</em> dekat rel keluaran; koefisien penurunan/perubahan $A_{OL}$ terhadap suhu ($-55^\circ\text{C}$ hingga $+125^\circ\text{C}$); perbedaan galat penguatan absolut vs distorsi harmonik statis.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta v_{id} = \frac{v_o}{A_{OL}(v_o, T)}$; semakin besar $A_{OL}\beta$, semakin tertekan distorsi non-linearitas oleh faktor $(1 + A_{OL}\beta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca kurva datasheet: (1) periksa grafik <em>Open-Loop Gain vs Ambient Temperature</em>; (2) catat $A_{OL}$ pada suhu kerja ekstrem terendah dan tertinggi; (3) hitung galat penguatan ulang pada nilai terendah tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian industri yang bekerja pada $-40^\circ\text{C}$ hingga $+85^\circ\text{C}$, jika $A_{OL}$ op-amp turun separuh pada suhu tinggi, galat penguatan statis berlipat ganda apabila tidak ada margin $A_{OL}\beta$ yang cukup. Latihan: Tentukan nilai $A_{OL,\min}$ yang dibutuhkan jika desain mensyaratkan galat $< 0{,}1\%$ di seluruh suhu kerja untuk $A_{CL} = +50\text{ V/V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran THD (Total Harmonic Distortion) frekuensi audio secara penuh (Buku 11 &amp; 12). (Sumber: Franco (2015); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman tentang <em>worst-case design</em> menjelang analisis drif suhu di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung galat sistem pada satu suhu ruang ($25^\circ\text{C}$) saja lalu mengklaim spesifikasi terjamin di lapangan industri.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Kaskade Dua Tahap untuk Menekan Galat A_OL dan Menjaga Lebar Pita</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa membagi penguatan tinggi (mis. $1000\text{ V/V}$) menjadi dua tahap ($31{,}6 \times 31{,}6$) secara dramatis memperbaiki akurasi DC dan lebar pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan galat penguatan statis dan kebutuhan $A_{OL}$ antara satu tahap penguatan tinggi versus kaskade dua tahap.</p>
  <h4>Poin bahasan</h4><p>Perhitungan galat kaskade ($A_{CL,1}A_{CL,2}$); penekanan faktor $A_{OL}\beta$ per tahap; implikasi terhadap offset (offset tahap pertama mendominasi); perbandingan kasar lebar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua tahap identik $A_1 = A_2 = \sqrt{A_{\text{total}}}$: galat total $\approx -\frac{2\sqrt{A_{\text{total}}}}{A_{OL}}$ vs satu tahap $-\frac{A_{\text{total}}}{A_{OL}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain kaskade: (1) bagi $A_{\text{total}} = A_1 \times A_2$; (2) tempatkan penguatan lebih besar dan op-amp ber-$V_{OS}$ terendah di tahap pertama; (3) hitung galat statis dan lebar pita gabungan tiap tahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $A_{\text{total}} = 1000$ memakai LM741 ($A_{OL,\min} = 5\times 10^4$), satu tahap memiliki galat $-1{,}96\%$, sedangkan kaskade dua tahap ($25\times 40$) hanya memiliki galat total $\approx -(25/50000 + 40/50000) = -0{,}13\%$ (turun 15 kali lipat!). Latihan: Hitung perkiraan galat kaskade tiga tahap ($10\times 10\times 10$) dan catat mengapa pendekatan dua tahap biasanya lebih praktis.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang penguat komposit (<em>composite amplifier</em>) berumpan balik global lintas-chip (fokus lanjutan Buku 13). (Sumber: Franco (2015); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami ke pembahasan GBW multi-tahap di Bab 16 dan anggaran galat Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menaruh op-amp ber-offset besar di tahap pertama dan op-amp presisi di tahap kedua pada desain kaskade, yang justru memaksimalkan offset keluaran total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Impedansi Masukan dan Keluaran pada Op-Amp Real</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengganti asumsi $R_{in} = \infty$ dan $R_O = 0$ dengan model impedansi diferensial, mode bersama, kapasitansi masukan, serta efek umpan balik negatif yang mentransformasi impedansi tersebut.</p>
  <details>
  <summary><h3>A. Impedansi Masukan Diferensial (R_in,dm) dan Mode Bersama (R_in,cm)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua komponen impedansi masukan yang muncul di datasheet dan menentukan perannya pada masing-masing konfigurasi penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nilai $R_{in,dm}$ dan $R_{in,cm}$ pada datasheet LM741, TL081, dan OP07 serta membangun model rangkaian ekuivalen masukannya.</p>
  <h4>Poin bahasan</h4><p>Arti fisik $R_{in,dm}$ (di antara IN+ dan IN−) dan $R_{in,cm}$ (dari masing-masing masukan ke GND); perbandingan BJT klasik (M$\Omega$), BJT presisi (puluhan M$\Omega$), dan JFET ($10^{12}\ \Omega$); kapasitansi parasitik masukan $C_{in}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model masukan terdiri dari $R_{in,dm} \parallel C_{in,dm}$ di antara terminal dan $R_{in,cm} \parallel C_{in,cm}$ dari masing-masing terminal ke ground AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca spesifikasi: (1) periksa apakah datasheet memisahkan <em>Differential</em> dan <em>Common-Mode Input Resistance</em>; (2) nilai apakah $R_{in,cm}$ jauh lebih besar dari impedansi sumber $R_s$; (3) pada frekuensi tinggi, hitung reaktansi $X_C = 1/(2\pi f C_{in})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $25^\circ\text{C}$, LM741 memiliki $R_{in}$ tipikal $2\text{ M}\Omega$ (min $0{,}3\text{ M}\Omega$, TI SNOSC25D), OP07E memiliki $R_{in,dm}$ tipikal $50\text{ M}\Omega$ (min $15\text{ M}\Omega$, ADI Rev. G), sedangkan TL081 berinput JFET memiliki $R_{in} \approx 10^{12}\ \Omega$. Latihan: Pada $f = 100\text{ kHz}$, berapakah reaktansi kapasitansi masukan $C_{in} = 5\text{ pF}$ dan apakah masih bisa dianggap tak terhingga terhadap sumber $100\text{ k}\Omega$?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model hibrida-pi internal BJT/JFET (dibahas di Buku 10). (Sumber: Franco (2015); Sedra & Smith (2020); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan impedansi masukan lingkar tertutup di Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan nilai $R_{in} = 10^{12}\ \Omega$ pada op-amp JFET di frekuensi tinggi sambil melupakan kapasitansi masukan beberapa pikofarad yang menurunkan impedansi menjadi puluhan kilo-ohm.</p>
  </details>
  <details>
  <summary><h3>B. Peningkatan Impedansi Masukan Lingkar Tertutup (Bootstrapping Umpan Balik)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bagaimana umpan balik negatif seri-shunt pada penguat tak-pembalik melipatgandakan $R_{in,dm}$ sebesar $(1 + A_{OL}\beta)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung impedansi masukan nyata penguat tak-pembalik dan menjelaskan mengapa $R_{in,cm}$ menjadi batas atas absolutnya.</p>
  <h4>Poin bahasan</h4><p>Perkalian $R_{in,dm}(1 + A_{OL}\beta)$; kombinasi paralel terhadap $R_{in,cm}$ dan impedansi sumber; degradasi $Z_{in}$ seiring kenaikan frekuensi karena penurunan $A_{OL}(f)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{in,\text{tak-pembalik}} = \left[ R_{in,dm}(1 + A_{OL}\beta) \right] \parallel R_{in,cm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) hitung faktor $(1 + A_{OL}\beta)$ pada frekuensi operasi; (2) kalikan dengan $R_{in,dm}$; (3) paralelkan hasilnya dengan $R_{in,cm}$ datasheet; (4) catat bahwa untuk frekuensi di atas kutub dominan, impedansi turun drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741 ($R_{in,dm} = 2\text{ M}\Omega$, $A_{OL} = 2\times 10^5$) dalam konfigurasi penyangga ($\beta = 1$), $R_{in,dm}(1 + A_{OL}\beta) \approx 400\text{ G}\Omega$, sehingga impedansi masukan DC aktual didominasi oleh $R_{in,cm}$ (ratusan M$\Omega$–G$\Omega$). Latihan: Hitung kembali $R_{in,dm}(1 + A_{OL}\beta)$ pada $f = 100\text{ kHz}$ jika $|A_{OL}(100\text{ kHz})| = 10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>bootstrapping</em> aktif komponen luar atau cincin pengaman (<em>guard ring</em> dibahas singkat di Bab 20). (Sumber: Franco (2015); Sedra & Smith (2020); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa penyangga tegangan sangat efektif pada DC namun melemah di frekuensi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengira impedansi masukan penguat tak-pembalik akan menjadi tak terhingga tanpa batas, lupa bahwa $R_{in,cm}$ berada paralel di luar efek perkalian umpan balik.</p>
  </details>
  <details>
  <summary><h3>C. Impedansi Keluaran Lingkar Terbuka (R_O) dan Penurunan oleh Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana umpan balik negatif tegangan menurunkan impedansi keluaran op-amp hingga miliohm pada frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung impedansi keluaran lingkar tertutup $Z_{out,CL}$ pada DC dan memahami kenaikan induktifnya seiring frekuensi naik.</p>
  <h4>Poin bahasan</h4><p>Nilai tipikal $R_O$ ($60\text{–}100\ \Omega$); rumus $Z_{out,CL} = R_O/(1 + A_{OL}\beta)$; perilaku induktif semu $Z_{out,CL}$ ketika $|A_{OL}(f)|$ meluruh $-20\text{ dB/dekade}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{out,CL}(f) = \frac{R_O}{1 + A_{OL}(f)\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) ambil $R_O$ dari datasheet (mis. OP07E: $60\ \Omega$); (2) hitung $A_{OL}(f)\beta$ pada frekuensi kerja; (3) tentukan $Z_{out,CL}$; (4) evaluasi jatuh tegangan beban $V_{drop} = I_{load} Z_{out,CL}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: OP07E ($R_O = 60\ \Omega$, $A_{VO,\text{typ}} = 5\times 10^5$) pada $A_{CL} = +10$ ($\beta=0{,}1$) menghasilkan $Z_{out,CL} \approx 60 / (5\times 10^4) = 1{,}2\text{ m}\Omega$ pada DC. Namun saat $A_{OL}(f)\beta = 1$, $Z_{out,CL}$ naik mendekati $R_O$. Latihan: Hitung $Z_{out,CL}$ pada frekuensi tempat $|A_{OL}(f)| = 100$ untuk penguat $\beta = 0{,}1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode pengukuran impedansi keluaran menggunakan injeksi arus AC presisi (pengujian dasar di Bab 20). (Sumber: Franco (2015); Sedra & Smith (2020); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan antara $Z_{out,CL}$ induktif dengan risiko ringing beban kapasitif (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap impedansi keluaran op-amp tetap bernilai miliohm pada frekuensi ratusan kilohertz atau megahertz.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh R_in dan R_O terhadap Efek Pembebanan Nyata pada Penguat Pembalik</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi persamaan ideal penguat pembalik ketika $R_{in,dm}$ terbatas atau resistansi masukan $R_1$ mendekati orde ratusan kilo-ohm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi persentase galat penguatan dan pergeseran node virtual ground akibat $R_{in,dm}$ dan $R_O$ terhingga.</p>
  <h4>Poin bahasan</h4><p>Substitusi $R_{in,dm}$ di antara IN− dan GND pada penguat pembalik; penurunan arus umpan balik; pengaruh gabungan dengan $R_O$.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat rasio tambahan ketika $R_{in,dm}$ sejajar $R_1$: kontribusi efektif pada pembagi umpan balik adalah $\beta' = \frac{R_1 \parallel R_{in,dm}}{R_f + (R_1 \parallel R_{in,dm})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) periksa rasio $R_1 / R_{in,dm}$; (2) jika $< 0{,}01$, efek $R_{in,dm}$ dapat diabaikan; (3) jika besar, hitung ulang <em>noise gain</em> $1/\beta'$ dan galat penguatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741 terburuk ($R_{in,dm} = 300\text{ k}\Omega$) dengan $R_1 = 100\text{ k}\Omega$ dan $R_f = 1\text{ M}\Omega$, node IN− melihat paralel $100\text{ k}\Omega \parallel 300\text{ k}\Omega = 75\text{ k}\Omega$, sehingga $1/\beta'$ melonjak dari $11$ menjadi $14{,}33$ dan galat akibat $A_{OL}$ ikut membengkak. Latihan: Hitung pengaruh yang sama jika LM741 diganti OP07E ($R_{in,dm,\min} = 15\text{ M}\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis jaringan umpan balik aktif berfrekuensi tinggi. (Sumber: Franco (2015); Sedra & Smith (2020); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 3 dan Bab 5 dalam memilih batas atas nilai $R_1$.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nilai resistor $R_1$ dan $R_f$ ke orde mega-ohm pada LM741 demi menghemat arus tanpa menyadari bahwa $R_{in,dm}$ mulai membajak arus sinyal.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitansi Masukan dan Pembentukan Kutub Tambahan dengan Resistor Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara praktis bagaimana kapasitansi masukan op-amp ($C_{in}$) berinteraksi dengan $R_f$ sehingga menciptakan kutub umpan balik yang menimbulkan <em>peaking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi kutub parasitik masukan $f_p$ dan memutuskan kapan resistor umpan balik perlu diperkecil atau diberi kapasitor umpan-maju ($C_f$).</p>
  <h4>Poin bahasan</h4><p>Asal kapasitansi $C_{in} = C_{in,dm} + C_{in,cm}$ serta kapasitansi jalur PCB ($C_{stray}$); frekuensi sudut $f_p = 1/(2\pi (R_1 \parallel R_f) C_{in,tot})$; dampak pada respons langkah (ringing).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_p = \frac{1}{2\pi (R_1 \parallel R_f) C_{in,\text{tot}}}$, dengan $C_{in,\text{tot}} = C_{in,dm} + C_{in,cm} + C_{\text{PCB}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan dini: (1) estimasi $C_{in,\text{tot}} \approx 5\text{–}10\text{ pF}$; (2) hitung $f_p$ dari nilai paralel $R_1 \parallel R_f$; (3) pastikan $f_p \gg f_{CL}$ (minimal 5–10 kali) agar fasa umpan balik tidak terganggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $R_1 = 100\text{ k}\Omega$, $R_f = 1\text{ M}\Omega$, dan $C_{in,\text{tot}} = 8\text{ pF}$, maka $R_1 \parallel R_f \approx 90{,}9\text{ k}\Omega$ dan $f_p \approx 219\text{ kHz}$—cukup dekat dengan frekuensi potong penguatan TL081 sehingga rawan menimbulkan lonjakan resonansi (<em>peaking</em>). Latihan: Hitung nilai $f_p$ jika $R_1$ dan $R_f$ sama-sama diturunkan 10 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kompensasi <em>lead-lag</em> lengkap atau diagram Nyquist (fokus Buku 13: Feedback dan Stabilitas). (Sumber: Franco (2015); Sedra & Smith (2020); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi bagi Bab 16 (GBW) dan Bab 20 (tata letak PCB rendah kapasitansi parasitik).</p>
  <h4>Kesalahan umum</h4><p>Memasang pad tembaga lebar (ground plane tepat di bawah pin IN−) yang menambah kapasitansi liar beberapa pikofarad dan memicu ketidakstabilan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tegangan Offset Masukan (V_OS): Mekanisme Fisika dan Model Rangkaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas salah satu sumber galat DC terpenting pada op-amp nyata: tegangan offset masukan ($V_{OS}$), asal fisika ketidakcocokannya pada pasangan diferensial, dan cara menghitung dampaknya pada keluaran.</p>
  <details>
  <summary><h3>A. Asal Fisika Ketidakcocokan Pasangan Diferensial BJT dan JFET</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keluaran op-amp tidak tepat nol meskipun kedua masukan dihubungsingkatkan ke ground.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sumber fisika $V_{OS}$ pada pasangan diferensial BJT (ketidakcocokan $I_S$ / $V_{BE}$) dan JFET (ketidakcocokan $V_{GS}$ / $I_{DSS}$).</p>
  <h4>Poin bahasan</h4><p>Gradien doping dan geometri fotolitografi; perbedaan $V_{BE}$ pada BJT; perbedaan $V_{GS}$ yang lebih besar pada JFET tak-tertrim; mengapa BJT presisi (OP07) mencapai puluhan $\mu$V lewat <em>trimming</em> pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk BJT: $V_{OS} \approx V_T \ln\left(\frac{I_{S2}}{I_{S1}}\right) + V_T \ln\left(\frac{R_{C1}}{R_{C2}}\right)$, dengan $V_T = kT/q \approx 25{,}85\text{ mV}$ ($300\text{ K}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemahaman sumber galat: (1) periksa tipe tahap masukan (BJT vs JFET); (2) bandingkan $V_{OS,\max}$ datasheet: LM741 ($5\text{–}6\text{ mV}$), TL081 ($6\text{ mV}$), dan OP07E ($75\ \mu\text{V}$); (3) pahami bahwa $V_{OS}$ bersifat acak tanda ($\pm$) antar-unit IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketidakcocokan arus saturasi kolektor sebesar $4\%$ saja antara dua transistor BJT kembar menghasilkan $V_{OS} \approx 25{,}85\text{ mV} \times \ln(1{,}04) \approx 1{,}01\text{ mV}$—persis di kisaran tipikal LM741! Latihan: Hitung estimasi $V_{OS}$ akibat ketidakcocokan arus saturasi sebesar $10\%$ pada suhu $300\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan statistik penyimpangan <em>mismatch</em> Pelgrom tingkat foundry IC (ranah desain VLSI analog). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Mendasari seluruh analisis galat DC Bab 7–8 dan studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menganggap polaritas $V_{OS}$ selalu positif atau selalu sama antara dua IC dengan nomor seri identik.</p>
  </details>
  <details>
  <summary><h3>B. Model Sumber Tegangan Ekuivalen V_OS dan Polaritasnya</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi standar pemodelan $V_{OS}$ sebagai sumber tegangan DC seri di terminal masukan (sesuai Analog Devices MT-037).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang sumber $V_{OS}$ pada skematik op-amp secara benar untuk melakukan analisis galat DC terburuk.</p>
  <h4>Poin bahasan</h4><p>Model seri di terminal IN+ vs IN−; ekuivalensi tanda $\pm V_{OS}$; hubungan dengan tegangan masukan diferensial yang diperlukan agar $V_O = 0$; sifat <em>referred-to-input</em> (RTI) vs <em>referred-to-output</em> (RTO).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{OS,\text{RTO}} = \pm V_{OS} \cdot G_N = \pm V_{OS}\left(1 + \frac{R_f}{R_1}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: (1) hubungkan semua sumber sinyal AC/DC ideal ke nol; (2) sisipkan baterai $\pm V_{OS}$ seri dengan terminal IN+; (3) selesaikan rangkaian sebagai penguat tak-pembalik dengan penguatan <em>noise gain</em> $G_N = 1/\beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741 ($V_{OS,\max} = 6\text{ mV}$ pada $25^\circ\text{C}$) yang dikonfigurasi sebagai penguat pembalik $A_v = -100$, <em>noise gain</em>-nya adalah $101$, sehingga offset keluaran bisa mencapai $\pm 6\text{ mV} \times 101 = \pm 0{,}606\text{ V}$! Latihan: Hitung offset keluaran terburuk untuk rangkaian yang sama bila menggunakan OP07E ($V_{OS,\max} = 75\ \mu\text{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sumber galat tegangan termoelektrik parasitik secara mendalam pada tahap ini (ditangani di Subbab 8.E dan Bab 20). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk menggabungkan galat $V_{OS}$ dan $I_B$ di Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $V_{OS}$ dengan <em>signal gain</em> $|R_f/R_1|$ pada penguat pembalik atau penjumlah alih-alih menggunakan <em>noise gain</em> $1 + R_f/R_1$.</p>
  </details>
  <details>
  <summary><h3>C. Peran Noise Gain pada Penguat Pembalik, Tak-Pembalik, dan Penjumlah</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa penguatan offset ($V_{OS}$) selalu mengikuti <em>noise gain</em> $1/\beta$, bukan penguatan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>noise gain</em> dan tegangan offset keluaran maksimum pada penguat multi-masukan dan konfigurasi diferensial.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $G_N$ pada penyangga ($1$), penguat pembalik ($1+R_f/R_1$), penjumlah $n$-kanal ($1+R_f/R_{eq}$), dan penguat diferensial ($1+R_2/R_1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{eq} = R_1 \parallel R_2 \parallel \dots \parallel R_n$; $G_N = 1 + \frac{R_f}{R_{eq}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) nol-kan semua masukan sinyal; (2) paralelkan seluruh resistor yang terhubung ke IN− menuju ground; (3) hitung $G_N = 1 + R_f/R_{eq}$; (4) kalikan dengan $V_{OS,\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penjumlah 4-kanal dengan $R_f = 100\text{ k}\Omega$ dan setiap $R_k = 10\text{ k}\Omega$, penguatan sinyal tiap kanal hanya $-10$, tetapi $R_{eq} = 2{,}5\text{ k}\Omega$ sehingga $G_N = 1 + 40 = 41$—empat kali lebih besar dari penguatan satu kanal! Latihan: Jika $V_{OS,\max} = 6\text{ mV}$ (TL081), hitung berapa tegangan keluaran DC maksimum pada penjumlah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan penguatan derau spektral (Buku 15). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi penentuan anggaran galat DC Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa menambah lebih banyak cabang resistor kecil pada virtual ground memperbesar $V_{OS,\text{RTO}}$ meskipun tegangan masukan tambahannya bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Kopling AC untuk Mengisolasi V_OS pada Aplikasi Sinyal Bolak-Balik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan offset DC dapat dihilangkan secara elegan dengan kapasitor kopling seri alih-alih membeli op-amp ultra-presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitor kopling masukan/umpan balik dan frekuensi potong bawah $f_L$ sambil tetap mewaspadai penguatan DC sebesar satuan.</p>
  <h4>Poin bahasan</h4><p>Kapasitor seri pada kaki $R_1$ (penguat tak-pembalik AC) untuk menekan <em>noise gain</em> DC menjadi $1$; kompromi ruang papan/distorsi kapasitor elektrolitik; batas ayunan keluaran jika offset tetap hadir.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_{N,\text{DC}} = 1$ (dengan kapasitor $C_1$ seri $R_1$); frekuensi potong bawah $f_L = \frac{1}{2\pi R_1 C_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) pilih $f_L \le f_{s,\min}/10$ agar penguatan rata dan pergeseran fasa kecil di pita kerja; (2) hitung $C_1 = 1/(2\pi R_1 f_L)$; (3) gunakan kapasitor film atau keramik C0G/NP0 untuk linieritas tinggi; (4) verifikasi keluaran DC tersisa hanya sebesar $\pm V_{OS}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat audio tak-pembalik $A_v = +100$ ($R_1 = 1\text{ k}\Omega, R_f = 99\text{ k}\Omega$) menggunakan LM741 ($V_{OS} = 6\text{ mV}$): tanpa kopling AC, keluaran DC bergeser $0{,}6\text{ V}$; dengan kapasitor $C_1 = 10\ \mu\text{F}$ seri $R_1$ ($f_L \approx 15{,}9\text{ Hz}$), offset DC keluaran terpangkas menjadi hanya $6\text{ mV}$! Latihan: Tentukan nilai $C_1$ agar $f_L = 5\text{ Hz}$ pada $R_1 = 1\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian filter aktif orde tinggi atau penyaring lolos-pita audio (fokus Buku 12). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif praktis terhadap teknik trimming DC di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kapasitor kopling masukan langsung ke pin IN+ op-amp tanpa resistor jalur DC ke ground, sehingga arus bias tidak punya lintasan kembali dan keluaran langsung jenuh!</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Pengukuran Langsung V_OS di Laboratorium (Rangkaian Uji Penguatan 1001)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa $V_{OS}$ tidak dapat diukur langsung dengan multimeter di pin masukan dan menyajikan rangkaian uji standar Analog Devices MT-037.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merakit dan mengoperasikan rangkaian uji $V_{OS}$ berpenguatan tinggi ($1001\text{ V/V}$) sambil meminimalkan pengaruh arus bias.</p>
  <h4>Poin bahasan</h4><p>Rangkaian uji non-pembalik dengan $R_1 = 10\ \Omega$ dan $R_f = 10\text{ k}\Omega$ ($G_N = 1001$); minimisasi resistansi sumber agar kontribusi $I_B$ terabaikan; penggunaan resistor simetris $10\ \Omega$ di IN+.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{OS} = \frac{V_{O,\text{terukur}}}{1 + R_f/R_1} = \frac{V_{O,\text{terukur}}}{1001}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) pastikan catu stabil dan sudah decoupling; (2) biarkan IC mencapai kesetimbangan termal ($\sim 5\text{ menit}$); (3) ukur tegangan DC keluaran $V_O$ dengan DMM; (4) bagi hasil ukur dengan $1001$; (5) bandingkan dengan spesifikasi $V_{OS,\max}$ datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menguji OP07E dengan $R_1 = 10\ \Omega, R_f = 10\text{ k}\Omega$, tegangan keluaran terukur $+35\text{ mV}$ setara dengan $V_{OS} = +35\ \mu\text{V}$ (di bawah batas maksimum $75\ \mu\text{V}$). Kontribusi arus bias $I_B = 4\text{ nA}$ pada $10\ \Omega$ hanya $40\text{ nV}$ (dapat diabaikan). Latihan: Mengapa kita tidak boleh langsung memakai $R_1 = 10\text{ k}\Omega$ dan $R_f = 10\text{ M}\Omega$ untuk menguji OP07E?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peralatan uji otomatis (ATE) produksi semikonduktor maupun <em>guarding</em> tingkat metrologi. (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Dihubungkan kembali dengan teknik verifikasi perangkat pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh pin penguji dengan jari atau menggunakan kabel uji tembaga–baja tanpa memperhatikan beda suhu, sehingga tegangan termoelektrik (Seebeck) menutupi $V_{OS}$ asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Drif Termal, Penuaan, dan Teknik Pengenolan (Trimming) V_OS</h2></summary>
<p><strong>Catatan:</strong> Bab ini melanjutkan analisis $V_{OS}$ ke domain waktu dan suhu: mengapa pengenolan pada $25^\circ\text{C}$ tidak cukup di dunia nyata, bagaimana menghitung drif ($TCV_{OS}$), penuaan (<em>aging</em>), serta risiko efek termoelektrik.</p>
  <details>
  <summary><h3>A. Koefisien Suhu Tegangan Offset (TCV_OS) dan Anggaran Drif Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pergeseran $V_{OS}$ sepanjang rentang suhu operasi untuk membedakan op-amp umum dari op-amp presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan maksimum $V_{OS}$ terhadap perubahan suhu lingkungan $\Delta T$ menggunakan spesifikasi $TCV_{OS}$ datasheet.</p>
  <h4>Poin bahasan</h4><p>Definisi $TCV_{OS} = \Delta V_{OS}/\Delta T$ ($\mu\text{V}/^\circ\text{C}$); perbedaan angka <em>box method</em> vs <em>slope method</em>; perbandingan LM741A ($15\ \mu\text{V}/^\circ\text{C}$), TL08xH ($2\ \mu\text{V}/^\circ\text{C}$ typ), dan OP07E ($1{,}3\ \mu\text{V}/^\circ\text{C}$ maks).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{OS} = TCV_{OS} \cdot |T_{\text{kerja}} - T_{\text{kal}}|$; total terburuk $V_{OS,\text{total}} = V_{OS,25^\circ\text{C}} + TCV_{OS}\cdot \Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan drif: (1) tentukan suhu kalibrasi ($T_{\text{kal}}$, biasanya $25^\circ\text{C}$); (2) cari $\Delta T_{\max}$ ke suhu operasi paling jauh; (3) kalikan dengan $TCV_{OS,\max}$ datasheet; (4) kalikan hasil dengan <em>noise gain</em> $G_N$ untuk melihat pergeseran di keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lingkungan industri $0^\circ\text{C}$ hingga $+70^\circ\text{C}$ ($\Delta T = 45^\circ\text{C}$ dari $25^\circ\text{C}$), drif maksimum OP07E adalah $1{,}3\ \mu\text{V}/^\circ\text{C} \times 45^\circ\text{C} = 58{,}5\ \mu\text{V}$. Pada LM741A ($15\ \mu\text{V}/^\circ\text{C}$), drif mencapai $675\ \mu\text{V}$—lebih dari 11 kali lipat! Latihan: Jika $G_N = 1000$, berapa pergeseran tegangan keluaran OP07E akibat drif suhu $\Delta T = 45^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian koreksi suhu berbasis sensor digital/mikrokontroler. (Sumber: ADI Tutorial MT-037 (2008); ADI OP07 Rev. G; TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Digabung dengan offset awal Bab 7 dalam studi kasus anggaran galat Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menghapus $V_{OS}$ pada $25^\circ\text{C}$ memakai potensiometer lalu mengklaim offset sistem selalu $0\text{ V}$ meskipun perangkat bekerja di ruang panas $65^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Pemanasan Sendiri (Self-Heating) dan Waktu Stabilisasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana daya tenang (quiescent power) menaikkan suhu sambungan di atas suhu ruang sehingga menyebabkan $V_{OS}$ bergerak perlahan selama beberapa menit pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan suhu sambungan $\Delta T_J$ akibat daya tenang dan mengestimasi pergeseran $V_{OS}$ saat <em>warm-up</em>.</p>
  <h4>Poin bahasan</h4><p>Daya tenang $P_q = V_S \cdot I_q$; resistansi termal $\theta_{JA}$; waktu pemanasan (<em>warm-up drift</em>); keuntungan op-amp berdaya rendah untuk instrumentasi presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_J = P_q \cdot \theta_{JA}$; $\Delta V_{OS,\text{warm-up}} = TCV_{OS} \cdot \Delta T_J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi warm-up: (1) hitung $P_q = (V^+ - V^-) \cdot I_{q,\max}$; (2) kalikan dengan $\theta_{JA}$ paket DIP-8/SOIC-8; (3) estimasi pergeseran $V_{OS}$; (4) sarankan periode pemanasan awal sebelum kalibrasi nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LM741 pada $\pm 15\text{ V}$ ($V_S = 30\text{ V}$) dengan $I_q = 2{,}8\text{ mA}$ mendisipasikan $84\text{ mW}$. Dengan $\theta_{JA} = 100^\circ\text{C/W}$, $\Delta T_J = 8{,}4^\circ\text{C}$, memicu drif <em>warm-up</em> sekitar $126\ \mu\text{V}$ (dengan $15\ \mu\text{V}/^\circ\text{C}$). Latihan: Bandingkan $\Delta T_J$ OP07E pada catu $\pm 15\text{ V}$ ($P_d$ maks $120\text{ mW}$) vs $\pm 3\text{ V}$ ($P_d$ maks $6\text{ mW}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan konveksi termal 3D papan PCB menggunakan simulasi CFD. (Sumber: ADI Tutorial MT-037 (2008); ADI OP07 Rev. G; TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan Bab 14 (disipasi daya termal) dan Bab 20 (prosedur pengujian).</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyesuaian trim offset tepat 2 detik setelah daya dinyalakan sebelum suhu silikon mencapai kesetimbangan.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas Jangka Panjang (Aging) Offset Voltage terhadap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep penuaan $V_{OS}$ selama berbulan-bulan atau bertahun-tahun sebagai fenomena acak jalan-mabuk (<em>drunkard's walk</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan batas perubahan $V_{OS}$ tahunan dari angka stabilitas bulanan datasheet secara benar.</p>
  <h4>Poin bahasan</h4><p>Definisi *Long-Term $V_{OS}$ Stability* (mis. OP07E: maks $1{,}5\ \mu\text{V}/\text{bulan}$ setelah 30 hari pertama); hukum akar waktu $\sqrt{t}$ untuk drift acak (Analog Devices MT-037); konsekuensi terhadap interval kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{OS}(t) \approx \text{Aging}_{\text{1 bulan}} \cdot \sqrt{t_{\text{bulan}}}$ (bukan pertumbuhan linear!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi interval kalibrasi: (1) periksa apakah datasheet mencantumkan stabilitas jangka panjang (umumnya hanya pada op-amp presisi seperti OP07); (2) gunakan hukum akar kuadrat $\sqrt{t}$ untuk memproyeksikan dari bulan ke tahun; (3) abaikan 30 hari awal bila kalibrasi dilakukan setelah <em>burn-in</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sesuai datasheet OP07E (ADI Rev. G), stabilitas jangka panjang maks $1{,}5\ \mu\text{V}/\text{bulan}$ (setelah 30 hari operasi awal). Untuk proyeksi 1 tahun ($12$ bulan), estimasi statistiknya adalah $1{,}5 \times \sqrt{12} \approx 5{,}2\ \mu\text{V}$ (bukan $18\ \mu\text{V}$ linear). Latihan: Hitung proyeksi penuaan 4 tahun ($48$ bulan) menggunakan model yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas degradasi radiasi antariksa atau keandalan solder siklus termal ekstrem. (Sumber: ADI Tutorial MT-037 (2008); ADI OP07 Rev. G; TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Menutup komponen anggaran galat waktu-panjang menjelang Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan laju penuaan bulanan dengan 12 atau 60 secara linear, sehingga terlalu pesimis dan memperpendek jadwal kalibrasi secara tidak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Pengenolan Offset: Pin Offset Null Internal vs Injeksi Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan kelemahan metode trimming menggunakan pin internal IC (1 &amp; 5) terhadap injeksi arus kecil dari jaringan potensiometer eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jaringan pengenolan offset internal maupun eksternal yang tepat tanpa merusak koefisien suhu $TCV_{OS}$.</p>
  <h4>Poin bahasan</h4><p>Trimming internal LM741 ($10\text{ k}\Omega$ ke $V^-$) vs OP07 ($20\text{ k}\Omega$ ke $V^+$); risiko degradasi $TCV_{OS}$ jika trim internal disalahgunakan untuk mengompensasi galat di luar op-amp; injeksi arus eksternal via resistor bernilai besar ($R_{trim}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Injeksi arus eksternal ke node pembalik: $\Delta V_{O,\text{trim}} = -V_{\text{wiper}} \cdot \frac{R_f}{R_{\text{trim}}}$ (untuk $R_{\text{trim}} \gg R_1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi metode: (1) jika hanya mengompensasi $V_{OS}$ op-amp itu sendiri dan IC menyediakan pin trim, ikuti skema resmi datasheet; (2) jika harus mengompensasi offset gabungan dari sensor + op-amp, gunakan injeksi eksternal melalui sumber tegangan referensi stabil; (3) jaga jalur ke pin 1/5 sependek mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat pembalik $R_1 = 10\text{ k}\Omega, R_f = 100\text{ k}\Omega$ yang membutuhkan penyesuaian offset keluaran $\pm 50\text{ mV}$ dari referensi $\pm 5\text{ V}$, pilih $R_{\text{trim}} = 5\text{ V} \times 100\text{ k}\Omega / 0{,}05\text{ V} = 10\text{ M}\Omega$ (atau gunakan pembagi kecil terlebih dahulu agar nilai $R_{\text{trim}}$ tetap moderat, mis. $1\text{ M}\Omega$). Latihan: Jelaskan mengapa kabel panjang menuju potensiometer panel depan di pin 1/5 LM741 sangat rentan menangkap dengung $50\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>auto-zero</em> atau <em>chopper-stabilized</em> secara internal silikon (hanya disinggung sebagai alternatif saat memilih IC di Bab 21). (Sumber: ADI Tutorial MT-037 (2008); ADI OP07 Rev. G; TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pinout Bab 1 dengan praktik papan PCB Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan potensiometer trim untuk menghilangkan offset sensor sekaligus offset IC menggunakan pin 1/5 OP07, yang justru memperburuk drif suhu $TCV_{OS}$ secara signifikan.</p>
  </details>
  <details>
  <summary><h3>E. Tegangan Termoelektrik (Efek Seebeck) sebagai Offset Parasit PCB</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa sambungan logam tak sejenis di papan PCB dapat menghasilkan tegangan mikrovolt yang menyaingi $V_{OS}$ OP07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi dan menekan tegangan termoelektrik parasitik pada tata letak rangkaian presisi rendah-offset.</p>
  <h4>Poin bahasan</h4><p>Pasangan logam tembaga-timah solder ($\approx 3\text{–}5\ \mu\text{V}/^\circ\text{C}$) dan tembaga-Kovar kaki IC ($\approx 40\ \mu\text{V}/^\circ\text{C}$); prinsip kesimetrian gradien termal; pelindung dari aliran udara kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{emf}} = S \cdot (T_1 - T_2)$, dengan $S$ adalah koefisien Seebeck pasangan logam ($\mu\text{V}/^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) samakan jumlah sambungan logam di jalur IN+ dan IN−; (2) letakkan dua sambungan kritis saling berdekatan agar memiliki suhu sama; (3) jauhkan sumber panas (regulator, resistor daya) dari tahap masukan; (4) tutup tahap masukan dari hembusan udara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sambungan tembaga–Kovar ($S \approx 40\ \mu\text{V}/^\circ\text{C}$), perbedaan suhu hanya $2^\circ\text{C}$ antara pin 2 dan pin 3 OP07E sudah membangkitkan tegangan parasitik $80\ \mu\text{V}$—lebih besar daripada batas maksimum $V_{OS}$ OP07E sendiri ($75\ \mu\text{V}$)! Latihan: Hitung selisih suhu maksimum yang diizinkan agar galat Seebeck tetap $< 10\ \mu\text{V}$ pada pasangan logam solder tembaga–timah ($S = 4\ \mu\text{V}/^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi termokopel standar ITS-90 maupun kompensasi <em>cold-junction</em> sensor (Buku 14). (Sumber: ADI Tutorial MT-037 (2008); ADI OP07 Rev. G; TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada tata letak PCB presisi di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor beban panas tepat di samping kaki masukan IN+ op-amp presisi tanpa jarak termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Arus Bias Masukan (I_B) dan Arus Offset Masukan (I_OS) pada BJT vs JFET</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan arus DC kecil yang masuk atau keluar dari kedua pin masukan op-amp, perbedaan dramatis antara BJT klasik, BJT terkompensasi (OP07), dan JFET (TL081), serta perilaku suhu keduanya.</p>
  <details>
  <summary><h3>A. Definisi Arus Bias (I_B) dan Arus Offset Masukan (I_OS)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $I_B$ dan $I_{OS}$ secara matematis dan menjelaskan jalur kembalinya arus bias menuju referensi catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $I_B$ dan $I_{OS}$ dari arus masing-masing terminal serta memastikan kedua terminal selalu memiliki jalur DC ke ground.</p>
  <h4>Poin bahasan</h4><p>Definisi $I_B = (I_{B+} + I_{B-})/2$ dan $I_{OS} = |I_{B+} - I_{B-}|$; kebutuhan wajib lintasan DC (<em>DC return path</em>) untuk mencegah pengisian kapasitor dan saturasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_B = \frac{I_{B+} + I_{B-}}{2}$, $I_{OS} = |I_{B+} - I_{B-}|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis awal: (1) pastikan ada lintasan resistif dari IN+ ke GND dan dari IN− ke GND/OUT; (2) catat $I_{B,\max}$ dan $I_{OS,\max}$ dari datasheet; (3) perhatikan tanda arus (masuk = NPN, keluar = PNP/kompensasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah IC BJT memiliki $I_{B+} = 85\text{ nA}$ dan $I_{B-} = 75\text{ nA}$, maka $I_B = 80\text{ nA}$ dan $I_{OS} = 10\text{ nA}$. Pada OP07E (ADI Rev. G), arus bias sudah dikompensasi secara internal hingga hanya $\pm 1{,}2\text{ nA}$ tipikal ($\pm 4{,}0\text{ nA}$ maks). Latihan: Mengapa OP07 mencantumkan tanda $\pm$ pada $I_B$ sementara LM741 hanya mencantumkan angka positif?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian sumber arus bias internal (<em>bias cancellation</em>) tingkat transistor. (Sumber: Franco (2015); TI SNOSC25D (LM741); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi perancangan kompensasi bias Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin masukan op-amp ke sensor kapasitif murni (mis. mikrofon elektret tanpa resistor <em>bleed</em>) sehingga $I_B$ mengisi kapasitor hingga op-amp jenuh.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Fisika Arus Bias: BJT (LM741), Kompensasi (OP07), dan JFET (TL081)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan arsitektur fisik perangkat masukan terhadap orde besaran arus bias yang membentang enam orde magnitudo (pA hingga $\mu$A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off arus bias antara ketiga IC acuan dan menentukan mana yang paling sesuai untuk resistansi sumber tinggi.</p>
  <h4>Poin bahasan</h4><p>Arus basis BJT ($I_C/\beta_F$) pada LM741; skema <em>bias-current cancellation</em> pada OP07; arus bocor sambungan pn terbalik pada gerbang JFET TL081; trade-off $V_{OS}$ vs $I_B$.</p>
  <h4>Definisi &amp; notasi</h4><p>BJT: $I_B \approx \frac{I_{tail}}{2\beta_F}$; JFET: $I_B = I_{\text{leakage}}$ (sambungan terbalik gerbang-kanal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi berdasarkan $R_s$: (1) hitung jatuh tegangan $I_B \cdot R_s$; (2) bandingkan dengan $V_{OS}$ IC; (3) jika $I_B R_s > V_{OS}$, berarti arus bias mendominasi galat DC dan peralihan ke OP07/TL081 layak dipertimbangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk resistansi sumber $1\text{ M}\Omega$ pada $25^\circ\text{C}$: LM741 ($I_{B,\text{typ}} = 80\text{ nA}$) menghasilkan galat $80\text{ mV}$, OP07E ($1{,}2\text{ nA}$) menghasilkan $1{,}2\text{ mV}$, sedangkan TL081 (orde puluhan pA) hanya puluhan $\mu$V! Latihan: Tentukan nilai resistansi sumber batas di mana galat $I_B R_s$ dari LM741 ($80\text{ nA}$) mulai menyamai $V_{OS,\text{typ}}$ ($1\text{ mV}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas op-amp masukan CMOS sub-pikoampere untuk elektrokimia femtoampere secara mendalam. (Sumber: Franco (2015); TI SNOSC25D (LM741); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi pemilihan IC pada studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Memilih OP07 untuk sensor pH berimpedansi $100\text{ M}\Omega$ hanya karena label 'presisi', padahal galat arus bias $1{,}2\text{ nA} \times 100\text{ M}\Omega = 120\text{ mV}$ jauh lebih buruk dibanding op-amp JFET/CMOS.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku Suhu Berlawanan antara Arus Bias BJT dan JFET</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan anomali penting yang sering mengejutkan perancang: $I_B$ BJT menurun saat suhu naik, sedangkan $I_B$ JFET melonjak eksponensial (berlipat dua tiap $10^\circ\text{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi arus bias JFET TL081 pada suhu operasi tinggi dan membandingkannya dengan perubahan arus bias BJT.</p>
  <h4>Poin bahasan</h4><p>Kenaikan $\beta_F$ BJT terhadap suhu yang menurunkan $I_B$; sifat arus bocor termal sambungan terbalik JFET ($I_B(T) \approx I_B(25^\circ\text{C}) \cdot 2^{(T-25)/10}$, tercantum di datasheet TL081); titik silang performa di suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{B,\text{JFET}}(T) \approx I_{B,\text{JFET}}(25^\circ\text{C}) \times 2^{(T - 25^\circ\text{C})/10^\circ\text{C}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi suhu tinggi: (1) pastikan apakah tahap masukan JFET atau BJT; (2) untuk JFET, hitung kenaikan $2^{\Delta T/10}$ pada $T_{J,\max}$; (3) ingat bahwa pemanasan sendiri (<em>self-heating</em>) menaikkan $T_J$ di atas $T_A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada TL081 (datasheet ST/TI mencatat arus bias JFET berlipat dua setiap kenaikan $10^\circ\text{C}$), jika $I_B(25^\circ\text{C}) = 50\text{ pA}$, maka pada suhu sambungan $85^\circ\text{C}$ ($\Delta T = 60^\circ\text{C}$), arus bias melonjak menjadi $50\text{ pA} \times 2^6 = 3{,}2\text{ nA}$—hampir setara dengan arus bias maksimum OP07! Latihan: Hitung kelipatan kenaikan $I_B$ TL081 jika suhu sambungan naik dari $25^\circ\text{C}$ ke $105^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus bocor PCB FR-4 tercemar fluks (dibahas pada Bab 20). (Sumber: Franco (2015); TI SNOSC25D (LM741); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan Bab 8 (self-heating) dan Bab 21 (anggaran galat suhu penuh).</p>
  <h4>Kesalahan umum</h4><p>Menguji prototipe JFET di ruang ber-AC $20^\circ\text{C}$ lalu mengasumsikan arus bias tetap puluhan pA saat produk dimasukkan ke kotak tertutup bersuhu $70^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>D. Galat Keluaran DC akibat I_B Tanpa Kompensasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran tegangan keluaran DC murni yang disebabkan oleh $I_B$ pada penguat pembalik dan tak-pembalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan superposisi arus bias untuk menentukan kontribusi $I_{B-}$ dan $I_{B+}$ terhadap $V_{O,err}$.</p>
  <h4>Poin bahasan</h4><p>Aliran $I_{B-}$ melalui $R_f$ (virtual ground memaksa arus melalui $R_f$); jatuh tegangan $I_{B+} \cdot R_{s+}$ yang diperkuat sebesar <em>noise gain</em>; tanda total saat kedua arus searah.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguat pembalik tanpa resistor kompensasi ($R_p=0$): $V_{O,err} = I_{B-} R_f$. Tak-pembalik: $V_{O,err} = I_{B-} R_f - I_{B+} R_s \left(1 + \frac{R_f}{R_1}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) nol-kan sinyal masukan dan $V_{OS}$; (2) taruh sumber arus $I_{B-}$ keluar/masuk di IN− dan hitung $I_{B-} R_f$; (3) taruh sumber arus $I_{B+}$ di IN+ dan kalikan jatuh tegangan $I_{B+} R_{s+}$ dengan $G_N$; (4) jumlahkan secara aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat pembalik LM741 ($I_{B,\text{typ}} = 80\text{ nA}$) dengan $R_1 = 10\text{ k}\Omega, R_f = 1\text{ M}\Omega$ dan IN+ langsung ke GND, galat keluaran akibat bias adalah $80\text{ nA} \times 1\text{ M}\Omega = 80\text{ mV}$. Latihan: Tentukan berapa galat total bila $I_{B+} = I_{B-} = 80\text{ nA}$ dan kita memasang resistor $R_p = R_1 \parallel R_f$ di antara IN+ dan GND.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan ketidakcocokan resistor eksternal dalam rumus dasar ini. (Sumber: Franco (2015); TI SNOSC25D (LM741); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis langsung bagi seluruh Bab 10 (teknik kompensasi $I_B$).</p>
  <h4>Kesalahan umum</h4><p>Mengira arus bias $I_{B-}$ mengalir ke tanah lewat $R_1$ (padahal IN− ada di $0\text{ V}$ virtual sehingga tidak ada beda potensial melintasi $R_1$, seluruh $I_{B-}$ terpaksa lewat $R_f$!).</p>
  </details>
  <details>
  <summary><h3>E. Ketergantungan Arus Bias terhadap Tegangan Mode Bersama</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fenomena non-linier arus bias JFET/BJT ketika tegangan mode bersama $V_{CM}$ berubah mendekati rel catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva <em>Input Bias Current vs Common-Mode Voltage</em> di datasheet TL081 dan memahami dampaknya pada penyangga tegangan.</p>
  <h4>Poin bahasan</h4><p>Efek kenaikan medan listrik gerbang-kanal pada JFET saat $V_{CM}$ mendekati rel positif/negatif; pengurangan efek Early pada BJT; distorsi non-linear ketika sumber berimpedansi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada JFET, penurunan tegangan balik $V_{DG}$ atau kenaikan $V_{GD}$ mengubah arus bocor secara non-linier terhadap $V_{CM}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca kurva: (1) buka grafik <em>Input Bias Current vs Input Common-Mode Voltage</em> di datasheet (khususnya TL081); (2) tandai rentang $V_{CM}$ aplikasi; (3) gunakan nilai $I_B$ terburuk dalam rentang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian penyangga sensor $10\text{ M}\Omega$ memakai TL081 dengan sinyal $0\text{–}10\text{ V}$, perubahan $I_B$ terhadap $V_{CM}$ menciptakan galat non-linier yang tidak bisa dibatalkan oleh trimming offset statis. Latihan: Mengapa masalah variasi $I_B(V_{CM})$ ini tidak muncul pada penguat pembalik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian <em>bootstrap</em> catu masukan khusus untuk menghilangkan variasi $V_{CM}$. (Sumber: Franco (2015); TI SNOSC25D (LM741); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dengan Bab 11 (rentang $V_{ICM}$) dan Bab 12 (CMRR).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $I_B$ yang diukur pada $V_{CM} = 0\text{ V}$ untuk menghitung galat penyangga sinyal DC dekat $+12\text{ V}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kompensasi Arus Bias dan Strategi Pemilihan Resistor Sumber</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menyeimbangkan efek arus bias menggunakan resistor penyeimbang ($R_p$) serta—yang tak kalah penting—mengungkap kapan pemasangan $R_p$ justru kontraproduktif.</p>
  <details>
  <summary><h3>A. Prinsip Kompensasi Arus Bias dengan Resistor Penyeimbang R_p</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan nilai optimal $R_p = R_1 \parallel R_f$ agar galat DC yang semula sebanding dengan $I_B$ turun menjadi sebanding dengan $I_{OS}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai $R_p$ yang tepat untuk penguat pembalik, tak-pembalik, dan penjumlah, serta mengevaluasi penghematan galatnya.</p>
  <h4>Poin bahasan</h4><p>Penyamaan resistansi Thevenin di pin IN+ dan IN−; pengurangan galat dari $I_B R_f$ menjadi $I_{OS} R_f$; persyaratan bahwa $I_{B+}$ dan $I_{B-}$ harus saling berdekatan (cocok).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_p = R_1 \parallel R_f = \frac{R_1 R_f}{R_1 + R_f}$ (dikurangi resistansi sumber $R_s$ bila seri di IN+); galat sisa $V_{O,err} = \pm I_{OS} R_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) hitung resistansi Thevenin di node IN− ($R_{th-} = R_1 \parallel R_f$); (2) hitung resistansi Thevenin di node IN+ ($R_{th+} = R_s$); (3) pilih $R_p = R_{th-} - R_{th+}$ bila positif; (4) verifikasi rasio $I_B / I_{OS}$ di datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741 (mis. $I_B = 80\text{ nA}$, $I_{OS} = 20\text{ nA}$) dengan $R_1 = 10\text{ k}\Omega, R_f = 100\text{ k}\Omega$, pemasangan $R_p = 9{,}09\text{ k}\Omega$ (standar $9{,}1\text{ k}\Omega$) di antara IN+ dan GND memangkas galat bias dari $8\text{ mV}$ menjadi maksimal $\pm 2\text{ mV}$. Latihan: Hitung nilai $R_p$ untuk penjumlah 3-masukan ($R_1 = R_2 = R_3 = 30\text{ k}\Omega$, $R_f = 90\text{ k}\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian kompensasi bias aktif dengan transistor luar. (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Langsung mengikuti analisis Bab 9 dan mendasari evaluasi kapan $R_p$ dilarang (Subbab 10.B).</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor $R_p = R_f$ (bukan $R_1 \parallel R_f$), yang justru menciptakan galat lebih besar dari kondisi tanpa kompensasi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Kompensasi R_p Justru Memperburuk Galat (Kasus OP07 dan Derau)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fakta krusial pada op-amp ber-pembatalan arus bias internal (seperti OP07): karena $I_{B+}$ dan $I_{B-}$ dapat berlawanan tanda, menambah $R_p$ justru menggandakan galat!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan secara kuantitatif kapan resistor $R_p$ harus dihindari demi akurasi DC dan rendah derau.</p>
  <h4>Poin bahasan</h4><p>Anomali arus bias terkompensasi internal ($I_{OS}$ bisa mencapai $2\times I_B$ karena tanda berbeda); tambahan derau termal Johnson $\sqrt{4kTR_p}$; kapasitor pintas $C_p$ sebagai kompromi bila $R_p$ tetap dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $I_{B+}$ dan $I_{B-}$ berlawanan tanda ($I_{OS} \approx 2|I_B|$), pemasangan $R_p$ mengubah galat $|I_B R_f|$ menjadi $|2 I_B R_f|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) periksa datasheet apakah op-amp memakai <em>bias current cancellation</em> (seperti OP07 yang menuliskan $I_B$ bertanda $\pm$); (2) bandingkan $I_{OS,\max}$ vs $I_{B,\max}$: jika $I_{OS,\max} > I_{B,\max}$, <strong>jangan</strong> pasang $R_p$! (3) untuk aplikasi rendah-derau, gunakan $R_p$ seminimal mungkin atau pintas dengan $C_p = 100\text{ nF}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Datasheet OP07E (ADI Rev. G) mencantumkan $I_B = \pm 4\text{ nA}$ maks dan $I_{OS} = 3{,}8\text{ nA}$ maks—hampir sebesar $I_B$ sendiri karena residu pembatalan internal bisa berlawanan arah. Sesuai MT-037, untuk OP07 direkomendasikan $R_p < 50\ \Omega$ alih-alih $R_1 \parallel R_f$ besar. Latihan: Jika $R_1 \parallel R_f = 50\text{ k}\Omega$, hitung tegangan derau termal tambahan $R_p$ pada lebar pita $10\text{ kHz}$ ($T = 300\text{ K}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva spektral derau $1/f$ lengkap (fokus Buku 15). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Mengoreksi aturan baku lama dari buku teks dasar dengan panduan modern Analog Devices MT-037.</p>
  <h4>Kesalahan umum</h4><p>Secara membabi-buta selalu memasang $R_p = R_1 \parallel R_f$ pada setiap op-amp termasuk OP07 dan op-amp CMOS/JFET tanpa membaca spesifikasi $I_{OS}$.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor Pintas (Bypass) pada R_p untuk Mempertahankan Derau Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mempertahankan kompensasi DC dari $R_p$ pada op-amp BJT klasik tanpa harus menanggung derau termal AC atau tangkapan EMI pada pin IN+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai kapasitor pintas $C_p$ paralel dengan $R_p$ agar impedansi AC node IN+ rendah di seluruh pita sinyal.</p>
  <h4>Poin bahasan</h4><p>Kombinasi paralel $R_p \parallel C_p$; fungsi pemisahan perilaku DC (kompensasi $I_B$) dan AC (ground rendah-impedansi); posisi letak fisik dekat pin 3.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{cp} = \frac{1}{2\pi R_p C_p} \ll f_{s,\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) setelah menentukan $R_p$, pilih $C_p$ agar $X_{Cp} \le R_p/10$ di frekuensi sinyal terendah; (2) biasanya $C_p = 10\text{ nF}\text{–}100\text{ nF}$ (keramik) sudah mencukupi untuk aplikasi audio/DC lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat pembalik LM741 dengan $R_p = 10\text{ k}\Omega$ dan pita kerja mulai $200\text{ Hz}$, pilih $C_p = 100\text{ nF}$ sehingga $f_{cp} = 159\text{ Hz}$ (atau $1\ \mu\text{F}$ agar $f_{cp} = 15{,}9\text{ Hz}$). Latihan: Mengapa teknik kapasitor pintas ini tidak bisa dipasang pada pin IN+ penguat <em>tak-pembalik</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang filter RFI diferensial multi-komponen untuk sensor industri (Buku 14). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi kompensasi bias pada konfigurasi pembalik dan menghubungkan ke praktik PCB Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor pintas ke ground di pin IN+ pada penguat tak-pembalik, yang justru memotong sinyal masukan!</p>
  </details>
  <details>
  <summary><h3>D. Strategi Memilih Skala Resistor Umpan Balik Optimal</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tiga batasan skala resistor ($R_1, R_f$): tidak terlalu kecil (beban arus/disipasi), tidak terlalu besar (galat $I_B$, derau termal, kutub $C_{in}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang optimal resistor umpan balik (sweet spot) untuk LM741, TL081, dan OP07.</p>
  <h4>Poin bahasan</h4><p>Batas bawah dari kemampuan arus keluaran op-amp ($I_{o,\max}$) dan disipasi daya; batas atas dari $I_B R_f$, derau termal, $R_{in,dm}$, dan interaksi $C_{in}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah: $R_f \ge V_{o,\max}/I_{f,\max}$ (umumnya $\ge 1\text{ k}\Omega$); batas atas: $R_f \ll \frac{V_{O,err,\max}}{I_{B,\max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi skala: (1) tetapkan target penguatan $R_f/R_1$; (2) cari batas bawah dari beban keluaran ($I_f \le 2\text{ mA}$); (3) cari batas atas dari $I_{B,\max}$ dan $f_p(C_{in})$; (4) pilih nilai standar E24/E96 di tengah rentang logaritmik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penguat pembalik $A_v = -10$ pada LM741 ($V_{o,\max}=10\text{ V}$, $I_{B,\max}=500\text{ nA}$, target galat bias $\le 50\text{ mV}$): batas bawah $R_f \ge 10\text{ V}/2\text{ mA} = 5\text{ k}\Omega$; batas atas $R_f \le 50\text{ mV}/500\text{ nA} = 100\text{ k}\Omega$. Titik aman: $R_1 = 2\text{ k}\Omega, R_f = 20\text{ k}\Omega$. Latihan: Lakukan perhitungan batas atas/bawah yang sama untuk OP07E dengan target galat bias $\le 1\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi derau <em>noise-figure</em> lengkap (dibahas pada Buku 15). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Menyatukan kendala Bab 3, 5, 6, dan 9 menjadi satu aturan desain praktis.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio benar ($10\text{ M}\Omega / 1\text{ M}\Omega = 10$) tanpa memeriksa galat arus bias maupun kutub kapasitansi masukan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Resistor untuk Penguat Diferensial dan Penjumlah Terkompensasi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan penyamaan resistansi DC ke topologi yang memiliki lebih dari satu cabang sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kesetimbangan resistansi Thevenin di kedua pin masukan penguat diferensial satu-op-amp.</p>
  <h4>Poin bahasan</h4><p>Sifat seimbang alami penguat diferensial saat $R_1 = R_3$ dan $R_2 = R_4$ ($R_1 \parallel R_2 = R_3 \parallel R_4$); efek ketidakseimbangan jika $R_3 = k R_1, R_4 = k R_2$ (skala $k$ mengubah galat bias!).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{th-} = R_1 \parallel R_2$, $R_{th+} = R_3 \parallel R_4$; galat bias minimum jika $R_{th-} = R_{th+}$ ($k=1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan: (1) hitung $R_{th-}$ dan $R_{th+}$ secara terpisah (termasuk $R_{s1}, R_{s2}$); (2) bila $k \neq 1$, hitung galat tambahan sebesar $I_B (R_{th+} - R_{th-}) G_N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat diferensial dengan $R_1 = 10\text{ k}\Omega, R_2 = 100\text{ k}\Omega$, memilih $R_3 = 100\text{ k}\Omega, R_4 = 1\text{ M}\Omega$ memang tetap menjaga rasio $10:1$ secara ideal, namun menaikkan $R_{th+}$ sepuluh kali lipat dari $9{,}09\text{ k}\Omega$ menjadi $90{,}9\text{ k}\Omega$, memicu galat offset besar akibat $I_B$! Latihan: Hitung galat offset keluaran dari ketidaksesuaian skala $k = 10$ tersebut bila dipakai LM741 ($I_B = 80\text{ nA}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan <em>matched</em> terpadu INA (Buku 14). (Sumber: ADI Tutorial MT-037 (2008); Franco (2015); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 11–12 mengenai sinyal mode bersama.</p>
  <h4>Kesalahan umum</h4><p>Menskalakan pasangan resistor sisi tak-pembalik ($R_3, R_4$) lebih besar 10 kali dari ($R_1, R_2$) demi menaikkan $Z_{in}$ pada op-amp BJT tanpa menghitung ledakan galat $I_B$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rentang Tegangan Mode Bersama Masukan (V_ICM) dan Fenomena Inversi Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas tegangan rata-rata yang boleh diterima kedua terminal masukan op-amp, perbedaan antara LM741, TL081, dan OP07, serta fenomena berbahaya inversi fasa (<em>phase reversal</em>).</p>
  <details>
  <summary><h3>A. Definisi V_ICM (IVR) dan Perbandingan Headroom terhadap Rel Catu</h3></summary>
  <p><strong>Catatan:</strong> Membaca batas rentang masukan mode bersama dari datasheet dan memahami mengapa banyak op-amp klasik tidak bisa membaca sinyal dekat $V^+$ atau $V^-$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kepatuhan tegangan sinyal mode bersama terhadap batas $V_{ICM}$ minimum dan maksimum datasheet.</p>
  <h4>Poin bahasan</h4><p>Definisi $V_{CM} = (v_+ + v_-)/2$; istilah datasheet <em>Input Voltage Range</em> (IVR) atau $V_{CM}$; kebutuhan <em>headroom</em> terhadap rel catu (biasanya $2\text{–}3\text{ V}$ di bawah rel pada BJT klasik); fitur <em>In to V+</em> pada TL081.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{ICM,\min} \le V_{CM}(t) \le V_{ICM,\max}$ untuk seluruh rentang waktu sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) tentukan $V_{CM,\min}$ dan $V_{CM,\max}$ dari rangkaian (pada tak-pembalik $= v_{in}$, pada pembalik $\approx 0\text{ V}$); (2) bandingkan dengan batas datasheet pada catu aktual (jangan mengandalkan batas $\pm 15\text{ V}$ saat memakai $\pm 5\text{ V}$!); (3) jaga margin minimal $0{,}5\text{ V}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $V_S = \pm 15\text{ V}$: OP07E menjamin $V_{ICM} = \pm 13\text{ V}$ min ($\pm 14\text{ V}$ typ, ADI Rev. G); TL081 klasik (ST) menjamin $-12\text{ V}$ hingga $+15\text{ V}$ (asimetris, mencakup rel positif!). Artinya, pada catu $\pm 5\text{ V}$, tegangan di bawah $-2\text{ V}$ sudah berisiko melanggar $V_{ICM}$ TL081! Latihan: Tentukan rentang $v_{in}$ aman bagi penyangga TL081 yang dicatu tunggal $+5\text{ V}$ dan $0\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi rel-ke-rel masukan ganda (<em>complementary NMOS+PMOS rail-to-rail</em>) tingkat transistor. (Sumber: TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G; Carter & Brown (2016).)</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pengukuran CMRR di Bab 12 dan pemakaian catu tunggal.</p>
  <h4>Kesalahan umum</h4><p>Mengira op-amp dengan catu $\pm 15\text{ V}$ dapat menerima sinyal masukan hingga tepat $\pm 15\text{ V}$ di pin IN+ dan IN−.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena Inversi Fasa (Phase Reversal) pada Op-Amp Masukan JFET Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa keluaran op-amp seperti TL081 klasik dapat tiba-tiba melompat ke rel positif saat masukan terlalu mendekati rel negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko inversi fasa pada rangkaian sistem kontrol dan menerapkan proteksi pencegahan sederhana.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penjenuhan transistor/pemanjakan sambungan PN gerbang-substrat saat $V_{CM} < V_{ICM,\min}$; pembalikan umpan balik negatif menjadi positif; dampak fatal pada loop kontrol (motor lari liar); perbaikan pada varian modern (TL08xH).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $v_{in} < V_{ICM,\min}$, keluaran melompat dari $V_{OL}$ menuju $V_{OH}$ seketika ($180^\circ$ inversi polaritas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) pastikan dalam kondisi operasi normal maupun transien, $V_{CM}$ tidak melampaui $V_{ICM,\min}$; (2) gunakan resistor seri pembatas arus masukan atau dioda klem (<em>Schottky</em>) ke rel referensi aman; (3) bila aplikasi menuntut kekebalan penuh, pilih varian modern yang mencantumkan <em>No Phase Reversal</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penyangga TL081 klasik dengan catu $\pm 15\text{ V}$ dan $v_{in}$ sinus $\pm 14\text{ V}$, puncak negatif yang melewati $-12\text{ V}$ dapat menyebabkan keluaran terbalik mendadak melompat ke $+13{,}5\text{ V}$, menghasilkan lonjakan besar pada sinyal! Latihan: Mengapa hal ini sangat berbahaya jika op-amp tersebut digunakan sebagai penguat umpan balik arus pada driver motor?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan loop kontrol motor lengkap. (Sumber: TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G; Carter & Brown (2016).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas $V_{ICM}$ dengan praktik proteksi masukan di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji sinyal kecil di tengah rentang sehingga inversi fasa baru muncul ketika terjadi lonjakan transien sensor di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Degradasi Parameter (V_OS, I_B, CMRR) Mendekati Tepi V_ICM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa parameter datasheet umumnya hanya terjamin konstan di dalam rentang $V_{ICM}$ resmi dan mulai memburuk tajam sebelum benar-benar melanggar batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran $V_{OS}$ tambahan saat $V_{CM}$ bergerak mendekati tepi rentang masukan.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan langsung antara $V_{CM}$ dan perubahan $V_{OS}$ melalui CMRR; penurunan penguatan pasangan diferensial menjelang daerah trioda/saturasi ekor; perubahan <em>headroom</em> seiring penurunan suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{OS} = \frac{\Delta V_{CM}}{\text{CMRR}_{\text{linear}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek aman tepi rentang: (1) gunakan kurva tipikal *Common-Mode Rejection vs $V_{CM}$*; (2) jaga jarak aman minimal $1\text{ V}$ dari batas terluar $V_{ICM}$; (3) evaluasi kenaikan $V_{OS}$ akibat $\Delta V_{CM}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat tak-pembalik LM741 ($\text{CMRR}_{\min} = 70\text{ dB} = 3162$) yang menerima ayunan $V_{CM} = \pm 10\text{ V}$ mengalami pergeseran $V_{OS}$ hingga $10\text{ V}/3162 = \pm 3{,}16\text{ mV}$—separuh dari $V_{OS,\max}$ awalnya sendiri! Latihan: Bandingkan pergeseran tersebut dengan OP07E ($\text{CMRR}_{\min} = 106\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami pengukuran otomatis sapuan $V_{CM}$ (hanya konsep uji di Bab 20). (Sumber: TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G; Carter & Brown (2016).)</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 12 (CMRR).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $V_{CM}$ tepat di batas tepi $V_{ICM}$ lalu mengharapkan linearitas optimal seperti pada $V_{CM} = 0\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Pergeseran Tingkat (Level Shifting) dan Bias Tengah untuk Catu Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan cara menjaga $V_{CM}$ di tengah rentang $V_{ICM}$ ketika hanya tersedia catu tunggal (mis. $+5\text{ V}$ atau $+12\text{ V}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jaringan referensi tengah $V_{REF} = V_S/2$ berimpedansi rendah bagi rangkaian op-amp catu tunggal.</p>
  <h4>Poin bahasan</h4><p>Pembagi tegangan dua resistor sama besar dengan kapasitor pintas besar ($C_B$); mengapa <em>node</em> pembagi wajib disangga jika menggerakkan beban DC; contoh penggunaan LM741/TL081 pada catu tunggal $\ge 10\text{–}12\text{ V}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{REF} = \frac{R_b}{R_a + R_b} V_S$; frekuensi potong filter catu $f_c = \frac{1}{2\pi (R_a \parallel R_b) C_B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) periksa apakah $V_S$ memenuhi tegangan catu minimum datasheet (mis. LM741 butuh $\ge 10\text{ V}$ total, TL081 $\ge 7\text{–}10\text{ V}$); (2) pilih $R_a = R_b = 10\text{ k}\Omega$; (3) pasang $C_B = 10\text{–}47\ \mu\text{F}$ paralel $R_b$ untuk menekan riak catu sebesar $\ge 6\text{ dB}$ atau lebih baik di frekuensi kerja; (4) gunakan op-amp kedua sebagai penyangga $V_{REF}$ bila dipakai banyak kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu tunggal $+12\text{ V}$, pembagi $R_a = R_b = 10\text{ k}\Omega$ menetapkan $V_{REF} = +6\text{ V}$, memberikan ruang ayunan masukan $\pm 3\text{ V}$ di sekitar $+6\text{ V}$ bagi LM741 ($+3\text{ V}$ hingga $+9\text{ V}$). Dengan $C_B = 47\ \mu\text{F}$, frekuensi sudut filter pembagi adalah $f_c = 1/(2\pi \cdot 5\text{ k}\Omega \cdot 47\ \mu\text{F}) \approx 0{,}68\text{ Hz}$. Latihan: Mengapa menghubungkan resistor beban rendah langsung ke node pembagi $10\text{ k}\Omega$ tanpa penyangga akan menggeser $V_{REF}$ dari $+6\text{ V}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang IC referensi tegangan bandgap khusus maupun manajemen daya baterai. (Sumber: TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G; Carter & Brown (2016).)</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 13 (PSRR dan penolakan riak melalui $V_{REF}$) serta Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoperasikan LM741 pada catu tunggal $+3{,}3\text{ V}$ atau $+5\text{ V}$ dari mikrokontroler modern, padahal tegangan tersebut di bawah batas rekomendasi operasi datasheet.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Perilaku Batas Masukan: Pembalik vs Tak-Pembalik</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas bahwa pada penguat pembalik, tegangan mode bersama kedua masukan tetap terkunci di $0\text{ V}$ (atau $V_{REF}$), sehingga imun terhadap banyak masalah $V_{ICM}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tegangan mode bersama puncak pada kedua konfigurasi untuk aplikasi sinyal besar.</p>
  <h4>Poin bahasan</h4><p>Keunggulan penguat pembalik sebagai peredam (attenuator) sinyal besar melampaui catu (selama $R_1$ cukup tinggi dan $v_o$ aman); syarat virtual ground terjaga.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembalik: $V_{CM} = V_{REF}$ (konstan); Tak-pembalik: $V_{CM}(t) = v_{in}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan sinyal besar: (1) periksa apakah $|v_{in}| > |V_S|$; (2) bila ya, pertimbangkan penguat pembalik pelemah ($R_f < R_1$) sehingga IN− tetap di $0\text{ V}$; (3) pastikan rating tegangan kerja resistor $R_1$ memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal $\pm 20\text{ V}$ tidak dapat langsung masuk ke penyangga TL081 ($V_S = \pm 15\text{ V}$), tetapi aman dilemahkan menjadi $\mp 10\text{ V}$ menggunakan penguat pembalik $R_1 = 20\text{ k}\Omega, R_f = 10\text{ k}\Omega$ karena pin 2 dan pin 3 tetap berada di $0\text{ V}$. Latihan: Hitung arus puncak yang mengalir melalui $R_1$ saat $v_{in} = +20\text{ V}$ dan periksa apakah masih aman bila daya catu op-amp sedang <em>mati</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pembagi tegangan tinggi AC jala-jala untuk pengukuran energi (isu keselamatan isolasi IEC). (Sumber: TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G; Carter & Brown (2016).)</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan memperlihatkan relevansi langsung CMRR di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sinyal $\pm 20\text{ V}$ ke penguat pembalik saat catu daya op-amp dalam kondisi mati (<em>unpowered</em>), yang dapat merusak sambungan ESD masukan bila $R_1$ terlalu kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Rasio Penolakan Mode Bersama (CMRR): Definisi, Degradasi Frekuensi, dan Ketidakcocokan Resistor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas secara mendalam salah satu spesifikasi paling penting dalam pengukuran diferensial: CMRR internal IC, kemerosotannya terhadap frekuensi, dan fakta bahwa ketidakcocokan resistor eksternal sering jauh lebih buruk daripada CMRR IC.</p>
  <details>
  <summary><h3>A. Definisi CMRR Internal (RTI vs dB) dan Model Galat Offset Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan CMRR secara formal sesuai Analog Devices Tutorial MT-042 dan menghubungkannya dengan perubahan efektif $V_{OS}$ terhadap tegangan mode bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi CMRR antara desibel (dB), rasio linear (V/V), dan $\mu$V/V serta menghitung galat keluaran akibat $V_{CM}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{CMRR} = A_{dm}/A_{cm} = \Delta V_{CM}/\Delta V_{OS}$; konversi dB ke $\mu$V/V; perbandingan LM741 ($70\text{ dB}$ min / $90\text{ dB}$ typ), TL081, dan OP07E ($106\text{ dB}$ min / $123\text{ dB}$ typ).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{CMRR}_{\text{dB}} = 20\log_{10}\left(\frac{\Delta V_{CM}}{\Delta V_{OS}}\right)$; $V_{O,\text{cm,err}} = \frac{V_{CM}}{\text{CMRR}_{\text{linear}}} \cdot G_N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) ambil $\text{CMRR}_{\min}$ pada rentang $V_{CM}$ dan suhu kerja; (2) ubah ke linear $10^{\text{CMRR}_{\text{dB}}/20}$; (3) hitung $\Delta V_{OS} = \Delta V_{CM}/\text{CMRR}_{\text{linear}}$; (4) kalikan dengan $G_N$ untuk memperoleh galat keluaran (RTO).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: OP07E ($\text{CMRR}_{\min} = 106\text{ dB} \approx 2{,}0\times 10^5$) pada $\Delta V_{CM} = 10\text{ V}$ hanya mengalami pergeseran $\Delta V_{OS} \le 50\ \mu\text{V}$ ($5\ \mu\text{V/V}$). Bandingkan dengan LM741C ($\text{CMRR}_{\min} = 70\text{ dB} \approx 3162$), yang bergeser hingga $3{,}16\text{ mV}$! Latihan: Konversikan $\text{CMRR} = 86\text{ dB}$ ke satuan $\mu\text{V/V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>auto-zero</em> atau pengukuran jembatan Wheatstone tiga-op-amp (Buku 14). (Sumber: ADI Tutorial MT-042 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti batas $V_{ICM}$ dari Bab 11 dan mendasari analisis CMRR frekuensi tinggi di Subbab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai CMRR $120\text{ dB}$ berarti keluaran bebas total dari gangguan tegangan mode bersama tanpa memperhitungkan penguatan <em>noise gain</em> $G_N$.</p>
  </details>
  <details>
  <summary><h3>B. Degradasi CMRR terhadap Frekuensi dan Peran Kapasitansi Parasitik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa spesifikasi CMRR DC di tabel datasheet turun tajam sebesar $-20\text{ dB/dekade}$ pada frekuensi menengah hingga tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva <em>CMRR vs Frequency</em> pada datasheet dan menghitung penolakan sinyal gangguan $50/60\text{ Hz}$ maupun interferensi frekuensi lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penurunan CMRR mengikuti peluruhan penguatan lingkar terbuka $A_{OL}(f)$ dan ketidakseimbangan kapasitansi parasitik; efek kutub mode bersama; implikasi pada penolakan dengung harmonik.</p>
  <h4>Definisi &amp; notasi</h4><p>Di atas frekuensi sudut CMRR ($f_{c,\text{cm}}$): $\text{CMRR}(f) \approx \frac{\text{CMRR}_0}{\sqrt{1 + (f/f_{c,\text{cm}})^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi AC: (1) buka grafik <em>Common-Mode Rejection vs Frequency</em> di datasheet; (2) baca nilai CMRR tepat pada frekuensi gangguan (mis. $50\text{ Hz}$, $1\text{ kHz}$, $10\text{ kHz}$); (3) hitung sisa tegangan gangguan $\Delta V_{OS,ac} = V_{CM,ac}/\text{CMRR}(f)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah op-amp mungkin mencantumkan CMRR DC $110\text{ dB}$, namun pada frekuensi $10\text{ kHz}$ turun menjadi hanya $60\text{ dB}$ ($1000:1$), sehingga gangguan mode bersama $1\text{ V}_{p-p}$ di $10\text{ kHz}$ langsung muncul sebagai $1\text{ mV}_{p-p}$ RTI! Latihan: Jika $f_{c,\text{cm}} = 100\text{ Hz}$ dan $\text{CMRR}_0 = 100\text{ dB}$, perkirakan CMRR pada $10\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang filter EMI/RFI diferensial masukan (Buku 14). (Sumber: ADI Tutorial MT-042 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterkaitan antara CMRR dinamis dan peluruhan kutub dominan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka CMRR DC datasheet untuk menghitung penolakan interferensi switching catu daya pada $100\text{ kHz}$.</p>
  </details>
  <details>
  <summary><h3>C. CMRR Sistem akibat Ketidakcocokan Resistor pada Penguat Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik yang membuktikan mengapa penguat diferensial satu-op-amp dengan resistor $1\%$ tidak pernah mampu mencapai CMRR di atas $\sim 34\text{–}40\text{ dB}$ sekalipun memakai OP07!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CMRR terburuk dari penguat diferensial satu-op-amp sebagai fungsi toleransi resistor ($\epsilon$) dan penguatan diferensial ($A_d$).</p>
  <h4>Poin bahasan</h4><p>Sensitivitas kesetimbangan jembatan $R_1, R_2, R_3, R_4$; penurunan batas atas $\text{CMRR}_{R}$; perbandingan resistor $1\%$, $0{,}1\%$, dan jaringan resistor <em>matched</em> $0{,}01\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{CMRR}_{R,\text{linear}} \approx \frac{1 + A_d}{4\epsilon}$ (kasus terburuk seluruh 4 resistor menyimpang di arah saling memperburuk, $\epsilon$ desimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung batas resistor: (1) tentukan penguatan diferensial $A_d = R_2/R_1$; (2) masukkan toleransi $\epsilon$ (mis. $0{,}01$ untuk $1\%$); (3) hitung $\text{CMRR}_R = 20\log_{10}((1+A_d)/(4\epsilon))$; (4) bandingkan dengan CMRR IC; nilai yang <strong>lebih kecil</strong> mendominasi sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat diferensial $A_d = 1$ memakai empat resistor toleransi $1\%$ ($\epsilon = 0{,}01$), $\text{CMRR}_R = 20\log_{10}(2/0{,}04) = 34{,}0\text{ dB}$! Dengan resistor $0{,}1\%$, angkanya naik ke $54{,}0\text{ dB}$; dengan jaringan $0{,}01\%$ (<em>laser trimmed</em>), mencapai $74{,}0\text{ dB}$. Latihan: Hitung $\text{CMRR}_R$ untuk $A_d = 10$ dengan toleransi resistor $0{,}1\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi trim digital atau <em>matched resistor array</em> di dalam IC penguat instrumentasi (Buku 14). (Sumber: ADI Tutorial MT-042 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kembali analisis penguat diferensial Bab 4 dengan CMRR IC di Subbab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Membeli OP07 ($\text{CMRR} \ge 106\text{ dB}$) untuk penguat diferensial lalu memasangnya dengan resistor $1\%$ biasa dan mengira sistem akan menolak mode bersama sebesar $106\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>D. Penggabungan CMRR Op-Amp dan CMRR Jaringan Resistor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menjumlahkan secara tepat kontribusi CMRR internal IC dengan CMRR ketidakcocokan resistor eksternal untuk memperoleh CMRR total rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CMRR efektif total rangkaian diferensial (baik kasus terburuk maupun estimasi RMS statistik).</p>
  <h4>Poin bahasan</h4><p>Penjumlahan kebalikan rasio linear ($1/\text{CMRR}_{\text{total}} = 1/\text{CMRR}_{\text{op}} \pm 1/\text{CMRR}_R$); batas kasus terburuk vs <em>root-sum-square</em> (RSS).</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus terburuk: $\frac{1}{\text{CMRR}_{\text{tot}}} = \frac{1}{\text{CMRR}_{\text{op}}} + \frac{1}{\text{CMRR}_R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi total: (1) konversi kedua CMRR ke nilai linear; (2) jumlahkan kebalikannya; (3) ambil kebalikannya kembali dan konversi ke dB; (4) identifikasi komponen mana yang menjadi hambatan utama (bottleneck).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\text{CMRR}_{\text{op}} = 106\text{ dB}$ ($2\times 10^5$) digabung dengan $\text{CMRR}_R = 54\text{ dB}$ ($501$), maka $1/\text{CMRR}_{\text{tot}} = 5\times 10^{-6} + 1{,}996\times 10^{-3} = 2{,}001\times 10^{-3}$, sehingga $\text{CMRR}_{\text{tot}} = 53{,}97\text{ dB}$ (hampir $100\%$ ditentukan oleh resistor). Latihan: Hitung $\text{CMRR}_{\text{tot}}$ jika digunakan LM741 ($70\text{ dB}$) dan jaringan resistor $0{,}01\%$ ($74\text{ dB}$ pada $A_d = 1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi Monte Carlo komponen SPICE penuh. (Sumber: ADI Tutorial MT-042 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh metode anggaran galat yang digeneralisasi pada Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai dB secara langsung atau mengambil rata-rata antara CMRR IC dan CMRR resistor.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Pengukuran CMRR di Laboratorium dan Kesalahan Umum Uji</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skema pengujian CMRR praktis (sesuai Analog Devices MT-042) yang aman dan cukup peka untuk mengukur CMRR tinggi tanpa tertipu toleransi resistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip uji <em>supply-shifting</em> vs jembatan resistor terkalibrasi untuk memverifikasi CMRR op-amp.</p>
  <h4>Poin bahasan</h4><p>Metode menggeser rel catu secara simultan (simetri $+V_S$ dan $-V_S$ digeser $+\Delta V$ bersama agar relatif terhadap input tampak seperti $\Delta V_{CM}$); keunggulan metode ini dalam meniadakan kebutuhan resistor $0{,}001\%$ eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kedua rel catu digeser $+\Delta V$ terhadap GND sementara sinyal input di GND, input efektif mengalami $\Delta V_{CM} = -\Delta V$, sehingga $\text{CMRR} = \frac{\Delta V \cdot G_N}{\Delta V_O}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji ringkas: (1) rakit penguat dengan $G_N = 1001$ ($R_1 = 10\ \Omega, R_f = 10\text{ k}\Omega$); (2) atur catu mula-mula $+10\text{ V}/-20\text{ V}$ lalu ukur $V_{O1}$; (3) ubah ke $+20\text{ V}/-10\text{ V}$ (perubahan $\Delta V_{CM} = 10\text{ V}$, total catu tetap $30\text{ V}$ sehingga PSRR tereliminasi!) lalu ukur $V_{O2}$; (4) hitung $\text{CMRR} = 20\log_{10}(10\cdot 1001 / |V_{O2}-V_{O1}|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengujian OP07E dengan $G_N = 1001$ dan $\Delta V_{CM} = 10\text{ V}$, perubahan keluaran $|V_{O2} - V_{O1}| = 50\text{ mV}$ menghasilkan $\text{CMRR} = 20\log_{10}(10010 / 0{,}05) = 106{,}0\text{ dB}$. Latihan: Mengapa metode penggeseran catu ini menjaga $V^+ - V^- = 30\text{ V}$ konstan selama pengujian?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguji ATE pabrikan otomatis. (Sumber: ADI Tutorial MT-042 (2008); Franco (2015); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian uji laboratorium pada Bab 7 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengukur CMRR dengan mengubah $V^+$ saja tanpa mengubah $V^-$, sehingga hasil ukurnya tercampur dengan PSRR (dibahas di Bab 13).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Rasio Penolakan Catu Daya (PSRR) dan Praktik Decoupling Catu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kerentanan op-amp terhadap riak dan perubahan tegangan catu daya (PSRR/SVRR), penurunannya terhadap frekuensi, serta teknik decoupling PCB sesuai Analog Devices Tutorial MT-043.</p>
  <details>
  <summary><h3>A. Definisi PSRR (SVRR), Simetri Catu Positif/Negatif, dan Perhitungan Galat</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan PSRR (sering disebut SVRR di datasheet TI seperti LM741) dan menghitung pergeseran $V_{OS}$ akibat perubahan tegangan catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi PSRR antara $\mu$V/V dan dB serta menghitung galat DC/riak keluaran akibat ketidakstabilan catu daya.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{PSRR} = \Delta V_S / \Delta V_{OS}$; perbedaan antara PSRR$+$ (perubahan $V^+$) dan PSRR$-$ (perubahan $V^-$); perbandingan LM741 ($86\text{ dB}$ min / $96\text{ dB}$ typ) dan OP07E ($5\text{–}20\ \mu\text{V/V}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{PSRR}_{\text{dB}} = 20\log_{10}\left(\frac{\Delta V_S}{\Delta V_{OS}}\right)$; $V_{O,\text{psr,err}} = \frac{\Delta V_S}{\text{PSRR}_{\text{linear}}} \cdot G_N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) pastikan apakah datasheet mencantumkan PSRR dalam dB atau $\mu$V/V; (2) perhatikan uji simetris vs satu rel; (3) hitung $\Delta V_{OS}$ untuk perubahan/riak catu maksimum $\Delta V_S$; (4) kalikan dengan $G_N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: OP07E mencantumkan PSRR maks $20\ \mu\text{V/V}$ ($\approx 94\text{ dB}$, ADI Rev. G). Jika regulator catu memiliki riak atau drif $\Delta V_S = 0{,}5\text{ V}$, pergeseran offset masukan paling buruk adalah $10\ \mu\text{V}$. Pada penguat $G_N = 100$, riak di keluaran sebesar $1\text{ mV}$. Latihan: Konversikan nilai SVRR min LM741A ($86\text{ dB}$, TI SNOSC25D) ke satuan $\mu$V/V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain regulator switching atau linear LDO secara internal. (Sumber: ADI Tutorial MT-043 (2008); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi triad penolakan sinyal tak-diinginkan bersama $V_{OS}$ (Bab 7) dan CMRR (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan tegangan baterai dari $15\text{ V}$ ke $9\text{ V}$ tidak memengaruhi ketepatan DC rangkaian op-amp sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Degradasi PSRR terhadap Frekuensi dan Bahaya Riak Regulator Switching</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa PSRR op-amp anjlok tajam di frekuensi puluhan kilohertz hingga megahertz—tepat di pita kerja regulator switching (SMPS) modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva <em>PSRR vs Frequency</em> datasheet dan membedakan kemampuan penolakan riak $100\text{ Hz}$ vs riak switching $500\text{ kHz}$.</p>
  <h4>Poin bahasan</h4><p>Kemiripan pola peluruhan PSRR terhadap $A_{OL}(f)$ ($-20\text{ dB/dekade}$); asimetri antara kurva PSRR$+$ dan PSRR$-$ pada banyak arsitektur monolitik; jalan bocor riak HF langsung ke tahap keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Di atas frekuensi sudut $f_{c,\text{psr}}$: $\text{PSRR}(f) \approx \frac{\text{PSRR}_0}{\sqrt{1 + (f/f_{c,\text{psr}})^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit riak SMPS: (1) ketahui frekuensi switching catu (mis. $100\text{ kHz}\text{–}2\text{ MHz}$); (2) baca PSRR datasheet pada frekuensi tersebut (sering tinggal $20\text{–}40\text{ dB}$!); (3) evaluasi perlunya filter RC/ferrite bead tambahan pada jalur catu IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah op-amp yang memiliki PSRR DC $100\text{ dB}$ dapat turun hingga tinggal $30\text{ dB}$ ($31{,}6:1$) pada $200\text{ kHz}$. Riak SMPS sebesar $50\text{ mV}_{p-p}$ di rel catu akan menembus menjadi $\sim 1{,}6\text{ mV}_{p-p}$ di masukan efektif! Latihan: Jika sebuah rangkaian menuntut riak keluaran $< 0{,}1\text{ mV}_{p-p}$ pada $G_N = 10$ dan PSRR pada $100\text{ kHz}$ adalah $40\text{ dB}$, berapakah batas maksimum riak catu di pin IC?</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang topologi konverter DC-DC rendah EMI. (Sumber: ADI Tutorial MT-043 (2008); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi decoupling dua tingkat di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan angka PSRR DC datasheet untuk membuktikan bahwa rangkaian kebal terhadap riak buck converter $500\text{ kHz}$ tanpa filter lokal.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Decoupling Dua Tingkat (Bulk + Bypass Keramik HF)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pedoman resmi Analog Devices MT-043 untuk memasang kapasitor decoupling frekuensi rendah dan tinggi secara tepat di dekat pin catu op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai, jenis dielektrik, dan penempatan fisik kapasitor decoupling untuk masing-masing rel catu $V^+$ dan $V^-$.</p>
  <h4>Poin bahasan</h4><p>Kapasitor <em>bulk</em> ($10\text{–}50\ \mu\text{F}$ elektrolitik/tantalum) bersama beberapa IC ($\le 10\text{ cm}$ jalur); kapasitor keramik induktansi rendah ($0{,}1\ \mu\text{F}$ X7R) tepat di setiap pin $V^+/V^-$ ke ground; minimisasi luas loop arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi mandiri (SRF) kapasitor $f_{\text{SRF}} = \frac{1}{2\pi\sqrt{\text{ESL}\cdot C}}$ menentukan batas efektif penyaringan HF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi PCB: (1) tempatkan $0{,}1\ \mu\text{F}$ sedekat mungkin ($< 3\text{–}5\text{ mm}$) dengan pin 7 ($V^+$) dan pin 4 ($V^-$); (2) hubungkan langsung sisi ground kapasitor ke bidang ground dengan via pendek; (3) tambahkan kapasitor <em>bulk</em> $10\ \mu\text{F}$ per kelompok IC; (4) pertimbangkan $10\text{–}47\ \Omega$ atau ferrite bead seri untuk isolasi ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada eksperimen papan roti (<em>breadboard</em>), memasang kapasitor keramik $0{,}1\ \mu\text{F}$ langsung melintang dari pin 7 ke rel GND dan pin 4 ke rel GND sering seketika menghilangkan osilasi frekuensi tinggi yang tidak terduga pada TL081. Latihan: Jelaskan mengapa jalur PCB sepanjang $5\text{ cm}$ ($\approx 50\text{ nH}$) membuat kapasitor bypass $0{,}1\ \mu\text{F}$ kehilangan efektivitasnya di atas beberapa megahertz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas simulasi <em>power delivery network</em> (PDN) prosesor GHz. (Sumber: ADI Tutorial MT-043 (2008); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada Bab 20 (tata letak PCB dan pengujian).</p>
  <h4>Kesalahan umum</h4><p>Memasang satu kapasitor $0{,}1\ \mu\text{F}$ jauh di pojok papan dekat konektor daya lalu mengira semua IC di tengah papan sudah terlindungi.</p>
  </details>
  <details>
  <summary><h3>D. Arus Balik Beban melalui Jalur Catu dan Masalah Ground Bounce</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fakta bahwa arus beban yang dikeluarkan pin 6 selalu ditarik dari rel $V^+$ atau $V^-$ lalu kembali ke ground melalui kapasitor decoupling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lintasan arus beban bolak-balik dan mencegah kopling balik dari pin keluaran menuju referensi masukan.</p>
  <h4>Poin bahasan</h4><p>Prinsip jalur balik arus sinyal frekuensi tinggi (arus selalu memilih jalur berinduktansi terendah); perbedaan <em>dirty ground</em> (arus beban/decoupling) vs <em>clean ground</em> (referensi sinyal IN+); <em>star ground</em> pada frekuensi rendah vs bidang ground utuh pada HF.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan gangguan pada jalur impedansi bersama: $v_{\text{bounce}} = R_{\text{trace}} i_L + L_{\text{trace}} \frac{di_L}{dt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata letak arus balik: (1) pastikan ground kapasitor decoupling terletak jauh dari titik referensi tegangan kecil IN+; (2) pisahkan jalur arus besar tahap keluaran dari jalur sensor mikrovolt; (3) gunakan bidang ground (<em>ground plane</em>) kontinu bila frekuensi $> 100\text{ kHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika op-amp menggerakkan beban arus $20\text{ mA}$ melalui jalur ground bersama beresistansi $50\text{ m}\Omega$ yang juga dipakai referensi sensor $1\text{ mV}$, tegangan jatuh $1\text{ mV}$ tersebut sebanding $100\%$ dengan sinyal sensor! Latihan: Mengapa menghubungkan kapasitor decoupling langsung dari pin 7 ke pin 4 (bukan ke GND) hanya efektif sebagian?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik isolasi galvanik penuh antar-ground (fokus Buku 14). (Sumber: ADI Tutorial MT-043 (2008); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan PSRR Bab 13 dengan praktik layout PCB Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kaki ground pembagi $V_{REF}$, sensor, dan kapasitor decoupling pada satu jalur tipis panjang secara seri (<em>daisy chain</em>).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Catu Ganda Tidak Simetris dan Sequensing Daya Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji pengoperasian op-amp ketika rel positif dan negatif tidak sama besar (mis. $+12\text{ V}$ dan $-5\text{ V}$) serta efek urutan penyalaan catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi total tegangan catu $V^+ - V^-$ dan batas $V_{ICM}/V_O$ pada catu asimetris.</p>
  <h4>Poin bahasan</h4><p>Op-amp tidak memiliki pin ground fisik; kesetaraan $+15\text{ V}/-15\text{ V}$ vs $+30\text{ V}/0\text{ V}$ ditinjau dari IC; pergeseran rentang $V_{ICM}$ relatif terhadap GND sistem; pencegahan <em>latch-up</em> atau kerusakan dioda ESD saat satu rel menyala lebih dulu.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_S = V^+ - V^-$ harus berada di antara $V_{S,\min}$ dan $V_{S,\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek asimetris: (1) hitung $V_S = V^+ - V^-$; (2) petakan batas $V_{ICM}$ relatif terhadap masing-masing rel (mis. $V^- + 3\text{ V}$ hingga $V^+ - 2\text{ V}$); (3) pastikan sinyal masukan tetap berada di dalam jendela asimetris tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk OP07E ($V_{ICM}$ berjarak $2\text{ V}$ dari tiap rel), catu $+12\text{ V}/-5\text{ V}$ ($V_S = 17\text{ V}$, aman) memberikan rentang masukan efektif dari $-3\text{ V}$ hingga $+10\text{ V}$. Latihan: Tentukan rentang ayunan keluaran maksimum perkiraan untuk beban $10\text{ k}\Omega$ pada catu asimetris $+12\text{ V}/-5\text{ V}$ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang pengurut daya (<em>power sequencer</em>) multi-rel sistem tertanam. (Sumber: ADI Tutorial MT-043 (2008); TI SNOSC25D (LM741); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menutup analisis catu daya dan menyiapkan pembahasan batas keluaran Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sinyal masukan saat hanya salah satu rel catu ($V^+$) yang sudah menyala sementara $V^-$ belum aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ayunan Keluaran, Pembatasan Arus, Disipasi Daya, dan Batas Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji batas fisik tahap keluaran op-amp: seberapa dekat $V_O$ bisa mendekati rel catu, arus hubung singkat, serta perhitungan daya disipasi dan suhu sambungan silikon.</p>
  <details>
  <summary><h3>A. Ayunan Tegangan Keluaran (V_OH/V_OL) vs Resistansi Beban R_L</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa keluaran op-amp klasik tidak pernah bisa mencapai rel catu penuh (<em>rail-to-rail</em>) dan bagaimana arus beban mempersempit ayunan tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca batas $V_{OH}/V_{OL}$ pada datasheet untuk nilai beban $R_L$ aktual dan menentukan ruang gerak (<em>headroom</em>) maksimum sinyal.</p>
  <h4>Poin bahasan</h4><p>Rugi tegangan saturasi BJT dorong-tarik ($2\text{–}3\text{ V}$ pada LM741/OP07); perbandingan pada $R_L = 10\text{ k}\Omega$ vs $R_L = 2\text{ k}\Omega$ vs $R_L = 1\text{ k}\Omega$; ketidaksimetrian ayunan positif/negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Headroom positif: $V^+ - V_{OH}$; headroom negatif: $V_{OL} - V^-$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi ayunan: (1) hitung beban efektif $R_{L,\text{eff}} = R_L \parallel (R_f + R_1)$; (2) buka tabel/grafik <em>Maximum Output Voltage Swing vs Load Resistance</em>; (3) pastikan puncak sinyal keluaran berada minimal $0{,}5\text{–}1\text{ V}$ di dalam batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $V_S = \pm 15\text{ V}$, OP07E (ADI Rev. G) menjamin ayunan min $\pm 12\text{ V}$ pada $R_L \ge 2\text{ k}\Omega$ ($\pm 12{,}6\text{ V}$ typ), namun pada $R_L = 1\text{ k}\Omega$ turun ke $\pm 10{,}5\text{ V}$ min. Pada $R_L = 10\text{ k}\Omega$, ayunan bisa mendekati $\pm 13\text{ V}$. Latihan: Jika $V_O$ harus mencapai puncak $+11{,}5\text{ V}$ ke beban $R_L = 1\text{ k}\Omega$, apakah OP07E dengan catu $\pm 15\text{ V}$ dijamin mampu memenuhinya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian penguat kelas AB diskret atau <em>bootstrap</em> daya (fokus Buku 11). (Sumber: TI SNOSC25D (LM741); ADI OP07 Rev. G; Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi perancangan catu tunggal (Bab 11) dan lebar pita daya penuh (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Merancang penguat $A_v = +10$ untuk masukan $1{,}4\text{ V}$ puncak dengan LM741 dicatu $\pm 15\text{ V}$ dan mengharapkan sinus utuh $\pm 14\text{ V}$ tanpa <em>clipping</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pembatasan Arus Hubung Singkat (I_SC) dan Perlindungan Beban</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme proteksi arus lebih internal pada op-amp dan batas arus linier sebenarnya sebelum kliping arus terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arus hubung singkat maksimum ($I_{SC}$) dari arus keluaran linier kontinu dan menghitung beban minimum yang aman.</p>
  <h4>Poin bahasan</h4><p>Rangkaian pembatas arus aktif internal (~$25\text{ mA}$ pada LM741, TI SNOSC25D); risiko penurunan ayunan akibat <em>current limiting</em> jauh sebelum menyentuh batas tegangan rel; durasi aman hubung singkat kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{O,\max,\text{lin}} = \min\left(I_{SC,\min},\ \frac{V_{O,\text{swing}}}{R_{L,\text{eff}}}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek arus: (1) hitung arus puncak keluaran $I_{p} = V_{o,p}/R_{L,\text{eff}}$; (2) periksa apakah $I_p$ di bawah $I_{SC,\min}$ dengan margin aman (idealnya $\le 10\text{–}15\text{ mA}$ untuk op-amp umum); (3) tambahkan resistor seri kecil di luar loop bila rawan hubung singkat kabel luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LM741 memiliki $I_{SC} = 25\text{ mA}$ tipikal (TI SNOSC25D). Jika pengguna mencoba menggerakkan speaker $8\ \Omega$ atau beban $100\ \Omega$ ke tegangan $10\text{ V}$, pembatas arus langsung memotong keluaran di kisaran $25\text{ mA} \times 100\ \Omega = 2{,}5\text{ V}$! Latihan: Hitung resistansi beban minimum agar keluaran sinus $10\text{ V}_p$ tidak terpotong oleh batas arus $20\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang driver beban arus tinggi/penguat daya audio (fokus Buku 11). (Sumber: TI SNOSC25D (LM741); ADI OP07 Rev. G; Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Subbab 14.C (disipasi daya ketika keluaran terhubung singkat).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran op-amp umum langsung ke <em>headphone</em> $32\ \Omega$ atau kumparan relay tanpa transistor driver/penguat daya.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Disipasi Daya Internal (P_D) untuk Beban DC, AC, dan Short-Circuit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panas yang benar-benar dibangkitkan di dalam paket IC op-amp sebagai penjumlahan daya tenang dan daya rugi tahap keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan disipasi daya maksimum paket IC pada beban DC konstan, beban sinus AC, dan kondisi hubung singkat keluaran.</p>
  <h4>Poin bahasan</h4><p>Daya tenang $P_q = V_S I_q$; daya rugi tahap keluaran DC $P_{\text{out,DC}} = (V^+ - V_O) I_O$; daya rugi puncak kasus terburuk AC sinus pada $V_O = V^+/2$; daya hubung singkat $P_{\text{SC}} = V^+ I_{SC}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk DC ($V_O > 0$): $P_D = (V^+ - V^-)I_q + (V^+ - V_O)\frac{V_O}{R_L}$. Kasus terburuk DC terjadi saat $V_O = V^+/2$, menghasilkan $P_{\text{out,max}} = \frac{(V^+)^2}{4 R_L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi termal daya: (1) hitung $P_q$; (2) untuk beban DC, hitung $(V^+ - V_O)I_O$ pada kondisi beban maksimum; (3) periksa pula kasus hubung singkat $V^+ I_{SC}$ untuk menilai keamanan kegagalan; (4) bandingkan total $P_D$ dengan $P_{D,\max}$ paket.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu $\pm 15\text{ V}$, op-amp dengan $I_q = 2\text{ mA}$ ($P_q = 60\text{ mW}$) yang menggerakkan beban DC $R_L = 500\ \Omega$ di $V_O = +7{,}5\text{ V}$ ($I_O = 15\text{ mA}$) mendisipasikan daya tahap keluaran $(15 - 7{,}5)\times 0{,}015 = 112{,}5\text{ mW}$, sehingga $P_D = 172{,}5\text{ mW}$. Jika terjadi hubung singkat ke GND ($I_{SC} = 25\text{ mA}$), $P_D$ melonjak ke $60 + 15\times 25 = 435\text{ mW}$! Latihan: Hitung daya disipasi saat keluaran $V_O = +12\text{ V}$ ke beban $R_L = 2\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain heatsink logam untuk IC penguat daya TO-220/TO-3 (Buku 11). (Sumber: TI SNOSC25D (LM741); ADI OP07 Rev. G; Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi kalkulasi suhu sambungan $T_J$ di Subbab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira daya disipasi tertinggi pada IC terjadi saat keluaran berada di tegangan tertinggi ($+12\text{ V}$), padahal untuk beban DC ke ground disipasi rugi maksimum justru terjadi di setengah rel ($V^+/2$) atau saat hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Resistansi Termal (θ_JA), Suhu Sambungan (T_J), dan Kurva Derating</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan angka daya disipasi ($P_D$) ke suhu aktual silikon ($T_J$) berdasarkan jenis paket (PDIP-8, SOIC-8) dan suhu lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu sambungan $T_J$ dan menerapkan kurva derating daya maksimum di atas $25^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\theta_{JA}$ ($^\circ\text{C/W}$); perbandingan paket PDIP-8 vs SOIC-8 sempit (SOIC-8 memiliki $\theta_{JA}$ lebih besar tanpa tembaga ekstra); batas $T_{J,\max} = 150^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_J = T_A + P_D \cdot \theta_{JA}$; batas aman operasional umumnya $T_J \le 125^\circ\text{C}$ untuk keandalan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi termal: (1) catat $\theta_{JA}$ paket yang dipilih dari datasheet; (2) ambil $T_{A,\max}$ enclosure tertutup (bukan suhu ruang meja!); (3) hitung $T_J = T_{A,\max} + P_D\theta_{JA}$; (4) pastikan masih ada margin minimal $20\text{–}25^\circ\text{C}$ di bawah $T_{J,\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada paket SOIC-8 dengan $\theta_{JA} = 160^\circ\text{C/W}$ di dalam kotak bersuhu $T_A = 65^\circ\text{C}$, kondisi hubung singkat LM741 ($P_D = 435\text{ mW}$) akan menaikkan $T_J$ ke $65 + 0{,}435 \times 160 = 134{,}6^\circ\text{C}$—masih di bawah $150^\circ\text{C}$ namun mendekati batas stres termal! Latihan: Hitung suhu $T_J$ kondisi serupa bila menggunakan paket PDIP-8 dengan $\theta_{JA} = 100^\circ\text{C/W}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis termal transien pulsa mikrodetik maupun simulasi elemen hingga. (Sumber: TI SNOSC25D (LM741); ADI OP07 Rev. G; Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan batas statis/termal sebelum masuk ke perilaku frekuensi Bab 15–17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil angka daya disipasi maksimum tabel ($P_D$ pada $T_A = 25^\circ\text{C}$) tanpa menerapkan <em>derating</em> ketika alat bekerja di suhu ambien $70^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Waktu Pemulihan Saturasi (Overload Recovery Time)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan jeda waktu yang dibutuhkan op-amp untuk kembali ke operasi linier setelah keluarannya sempat membentur rel catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak waktu pemulihan saturasi terhadap distorsi sinyal pulsa dan kapan pemilihan komparator/klem diperlukan.</p>
  <h4>Poin bahasan</h4><p>Penumpukan muatan berlebih pada tahap internal yang jenuh; penundaan pemulihan mikrodetik hingga puluhan mikrodetik; cara menghindari saturasi dengan dioda klem umpan balik bila sinyal sering melompat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus universal; parameter dibaca dari tabel karakteristik dinamis (<em>Overload Recovery Time</em>) atau uji osiloskop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) periksa apakah sinyal masukan berpotensi melampaui rentang linier sesaat; (2) jika pemulihan cepat diperlukan, jangan biarkan op-amp biasa jenuh ke rel; (3) batasi penguatan atau gunakan komparator khusus untuk deteksi ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila sinyal pulsa tajam $5\text{ V}$ masuk ke penguat $A_v = 10$ pada catu $\pm 15\text{ V}$, keluaran menempel di rel selama durasi pulsa dan membutuhkan beberapa mikrodetik tambahan sebelum kembali melacak $0\text{ V}$ dengan akurat. Latihan: Mengapa hal ini membuat op-amp umum lambat bila dipaksa menjadi detektor puncak pulsa nanodetik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain <em>precision limiter</em> dan <em>peak detector</em> berkecepatan tinggi (Buku 12). (Sumber: TI SNOSC25D (LM741); ADI OP07 Rev. G; Sedra & Smith (2020).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas saturasi Bab 2/14 dengan respons dinamis transien Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kecepatan perpindahan keluaran dari kondisi jenuh hanya dari nilai slew rate tanpa memperhitungkan jeda pemulihan saturasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Respons Frekuensi Lingkar Terbuka, Kutub Dominan, dan Kompensasi Internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perilaku dinamis op-amp dalam domain frekuensi: mengapa penguatan lingkar terbuka $A_{OL}(f)$ mulai turun bahkan sejak frekuensi $5\text{–}10\text{ Hz}$, serta peran kapasitor kompensasi internal.</p>
  <details>
  <summary><h3>A. Model Kutub Dominan Tunggal (Single-Pole Roll-Off)</h3></summary>
  <p><strong>Catatan:</strong> Membangun fungsi alih orde satu untuk $A_{OL}(f)$ yang menjadi dasar analisis frekuensi seluruh op-amp terkompensasi internal (<em>unity-gain stable</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan $A_{OL}(f)$, menggambar kurva Bode magnitudo asimtotik, dan menghitung penguatan serta fasa di frekuensi sembarang.</p>
  <h4>Poin bahasan</h4><p>Penguatan DC ($A_0$); frekuensi kutub dominan ($f_d$, hanya beberapa Hz pada LM741 dan OP07); kemiringan $-20\text{ dB/dekade}$ ($-6\text{ dB/oktaf}$); pergeseran fasa menuju $-90^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{OL}(j f) = \frac{A_0}{1 + j(f/f_d)}$; $|A_{OL}(f)| = \frac{A_0}{\sqrt{1 + (f/f_d)^2}}$; $\angle A_{OL}(f) = -\arctan(f/f_d)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) temukan $A_0$ (V/V) dan $f_T$ (GBW) dari datasheet; (2) hitung $f_d = f_T / A_0$; (3) untuk $f \gg f_d$, gunakan pendekatan $|A_{OL}(f)| \approx f_T / f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk LM741 tipikal dengan $A_0 = 2\times 10^5$ ($106\text{ dB}$) dan $f_T = 1\text{ MHz}$, kutub dominannya berada di $f_d = 10^6 / (2\times 10^5) = 5\text{ Hz}$! Pada $f = 1\text{ kHz}$, $|A_{OL}|$ sudah turun menjadi $10^6/10^3 = 1000$ ($60\text{ dB}$) dengan fasa hampir $-90^\circ$. Latihan: Hitung $f_d$ untuk OP07E tipikal ($A_{VO} = 500\text{ V/mV}$, $f_T = 0{,}6\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kompensasi multi-kutub lanjut atau kriteria Nyquist umum (fokus Buku 13: Feedback dan Stabilitas). (Sumber: Sedra & Smith (2020); Franco (2015); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk seluruh analisis GBW dan lebar pita lingkar tertutup Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira penguatan $A_{OL} = 10^5$ tetap berlaku rata hingga frekuensi audio $20\text{ kHz}$ sebelum mulai meluruh.</p>
  </details>
  <details>
  <summary><h3>B. Alasan Perlunya Kompensasi Miller Internal untuk Kestabilan Penguatan Satuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perancang IC sengaja menempatkan kapasitor kompensasi ($C_C$) yang memotong lebar pita lingkar terbuka di frekuensi sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan efek <em>pole splitting</em> Miller secara kualitatif dan alasan pengorbanan lebar pita demi margin fasa yang aman pada $\beta = 1$.</p>
  <h4>Poin bahasan</h4><p>Keberadaan kutub kedua dan ketiga parasitik ($f_{p2}, f_{p3}$) yang menggeser fasa menuju $-180^\circ$; peran $C_C$ menurunkan $f_d$ agar $|A_{OL}(f_T)| = 1$ tercapai sebelum fasa mencapai $-180^\circ$; arti label <em>unity-gain stable</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompensasi Miller: $f_d \approx \frac{1}{2\pi R_{eq} (1 + A_2) C_C}$, sementara $f_{p2}$ terdorong naik (<em>pole splitting</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca spesifikasi stabilitas: (1) pastikan apakah datasheet menyatakan <em>unity-gain stable</em> (semua tiga IC acuan: LM741, TL081, OP07 berstatus stabil pada $A_{CL}=1$); (2) bila menjumpai op-amp <em>decompensated</em>, periksa penguatan minimum yang diizinkan (mis. $A_{CL} \ge 5$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741, kapasitor kompensasi internal $C_C = 30\text{ pF}$ memastikan fasa di frekuensi $f_T$ masih jauh di atas $-180^\circ$ (margin fasa cukup aman untuk penyangga tegangan). Latihan: Mengapa menghilangkan kapasitor $C_C$ pada LM741 akan membuatnya berosilasi saat dirangkai sebagai penyangga tegangan?</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang jaringan kompensasi eksternal untuk op-amp tak-terkompensasi (<em>uncompensated</em>). (Sumber: Sedra & Smith (2020); Franco (2015); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anatomi internal Bab 1 dengan margin fasa yang diuraikan ringkas di Subbab 15.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kutub dominan $5\text{ Hz}$ sebagai cacat produksi, padahal justru disengaja agar IC stabil pada segala konfigurasi umpan balik resistif.</p>
  </details>
  <details>
  <summary><h3>C. Kutub Kedua dan Pergeseran Fasa Tambahan Dekat Frekuensi Transisi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan deviasi dari model satu-kutub akibat keberadaan kutub kedua ($f_{p2}$) di sekitar atau sedikit di atas $f_T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan margin fasa ($\phi_M$) dari posisi relatif antara $f_T$ dan $f_{p2}$ pada penyangga tegangan.</p>
  <h4>Poin bahasan</h4><p>Model dua-kutub $A_{OL}(jf) = A_0 / [(1+jf/f_d)(1+jf/f_{p2})]$; kontribusi fasa tambahan $-\arctan(f/f_{p2})$; kaitan margin fasa ($45^\circ$–$60^\circ$) dengan <em>overshoot</em> transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penyangga ($\beta = 1$): $\phi_M \approx 90^\circ - \arctan(f_T / f_{p2})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi: (1) cari kurva <em>Open-Loop Gain and Phase vs Frequency</em> di datasheet; (2) tarik garis vertikal dari titik $|A_{OL}| = 0\text{ dB}$ ($f_T$) ke kurva fasa; (3) hitung $\phi_M = 180^\circ + \angle A_{OL}(f_T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah op-amp memiliki $f_{p2} = f_T$, maka $\phi_M = 90^\circ - 45^\circ = 45^\circ$, yang menghasilkan respons langkah dengan <em>overshoot</em> sekitar $20\text{–}25\%$. Untuk TL081 (datasheet ST), margin fasa tipikal tercantum sekitar $45^\circ$. Latihan: Berapakah rasio $f_{p2}/f_T$ yang dibutuhkan agar $\phi_M = 60^\circ$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik analisis stabilitas <em>middlebrook loop-gain injection</em> (fokus Buku 13). (Sumber: Sedra & Smith (2020); Franco (2015); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 15 menuju pengukuran <em>overshoot</em> di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung lebar pita dan fasa dekat $f_T$ memakai model satu-kutub murni sehingga mengira margin fasa selalu $90^\circ$.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Praktis Margin Fasa dan Perilaku Beban Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat bagaimana kapasitansi beban $C_L$ berinteraksi dengan $R_O$ op-amp untuk menurunkan margin fasa dan memicu osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi kutub beban kapasitif $f_{p,L}$ dan mengenali kebutuhan resistor isolasi seri $R_{iso}$.</p>
  <h4>Poin bahasan</h4><p>Pembentukan kutub baru $f_{p,L} = 1/(2\pi R_O C_L)$; tanda bahaya ketika $f_{p,L} \le f_T$; praktik standar isolasi beban kapasitif dengan $R_{iso}$ kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{p,L} = \frac{1}{2\pi R_O C_L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek aman $C_L$: (1) hitung $C_L$ beban termasuk kapasitansi kabel ($\sim 100\text{ pF/m}$ untuk koaksial RG-58); (2) hitung $f_{p,L}$ menggunakan $R_O$ datasheet; (3) jika $f_{p,L} < 3 f_{CL}$, sisipkan $R_{iso}$ ($22\text{–}100\ \Omega$) di luar loop umpan balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: OP07E ($R_O = 60\ \Omega$) yang menggerakkan kabel koaksial $10\text{ m}$ ($C_L \approx 1\text{ nF}$) menciptakan kutub di $f_{p,L} = 1/(2\pi \cdot 60\cdot 10^{-9}) = 2{,}65\text{ MHz}$, mulai menggerus fasa di dekat $f_T = 0{,}6\text{ MHz}$. Jika $C_L = 10\text{ nF}$, $f_{p,L}$ turun menjadi $265\text{ kHz}$ (di bawah $f_T$!) sehingga sangat rawan berosilasi. Latihan: Tentukan nilai $C_L$ kritis agar $f_{p,L} = f_T = 3\text{ MHz}$ jika $R_O = 100\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode kompensasi <em>dual-feedback</em> ($R_{iso} + C_f$) mendalam (ranah Buku 13). (Sumber: Sedra & Smith (2020); Franco (2015); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah praktis laboratorium dari Bab 3.C dengan persamaan kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel BNC panjang langsung ke pin keluaran penyangga op-amp tanpa memperhatikan kapasitansi terdistribusi kabel.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kurva Respons Frekuensi Lingkar Terbuka LM741, TL081, dan OP07</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara berdampingan kurva Bode lingkar terbuka ketiga IC acuan untuk melihat posisi masing-masing dalam ruang penguatan-vs-frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pada rentang penguatan dan frekuensi mana masing-masing IC masih mempertahankan akurasi tinggi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tiga titik kunci: $A_{OL,0}$ (DC), $f_d$, dan $f_T$ (GBW) untuk LM741 ($1\text{–}1{,}5\text{ MHz}$), TL081 ($3\text{ MHz}$), dan OP07 ($0{,}6\text{ MHz}$); alasan OP07 lebih akurat di DC tetapi paling lambat di AC.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan rasio $A_{OL}(f) = f_T / f$ untuk $f \gg f_d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan cepat: (1) pada frekuensi sinyal kerja $f_s$, hitung $|A_{OL}(f_s)| = f_T / f_s$ untuk tiap kandidat; (2) bagi dengan <em>noise gain</em> $1/\beta$ untuk mencari penguatan lingkar AC ($L(f_s)$); (3) pilih IC yang memberi margin $L(f_s) \ge 20\text{–}40\text{ dB}$ bila akurasi amplitudo ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f_s = 10\text{ kHz}$: TL081 ($f_T = 3\text{ MHz}$) masih memiliki $|A_{OL}| = 300$ ($49{,}5\text{ dB}$), LM741 ($1\text{ MHz}$) memiliki $100$ ($40\text{ dB}$), sedangkan OP07 ($0{,}6\text{ MHz}$) tinggal $60$ ($35{,}6\text{ dB}$). Latihan: Hitung selisih galat amplitudo ketiganya pada $f_s = 10\text{ kHz}$ untuk penguat tak-pembalik $A_{CL} = +10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas op-amp <em>current-feedback</em> (CFA) berkecepatan ratusan MHz. (Sumber: Sedra & Smith (2020); Franco (2015); TI SNOSC25D; ST TL081.)</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung ke perhitungan GBW dan lebar pita lingkar tertutup di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap OP07 karena berlabel 'presisi' pasti juga lebih akurat daripada TL081 pada sinyal sinus $50\text{ kHz}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Produk Penguatan–Lebar Pita (GBW / f_T) dan Lebar Pita Lingkar Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas salah satu hukum trade-off paling fundamental dalam elektronika analog: konstan-nya hasil kali penguatan dan lebar pita ($\text{GBW}$), perbedaan pemakaian <em>noise gain</em> vs <em>signal gain</em>, serta dampak pada galat fasa AC.</p>
  <details>
  <summary><h3>A. Definisi GBW (Gain-Bandwidth Product) dan Frekuensi Penguatan Satuan (f_T)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $\text{GBW}$ dan menjelaskan kondisi di mana $\text{GBW}$ bernilai tepat sama dengan $f_T$ (model kutub dominan tunggal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pita $-3\text{ dB}$ lingkar tertutup ($f_{CL}$) dari nilai $\text{GBW}$ datasheet dan <em>noise gain</em> rangkaian.</p>
  <h4>Poin bahasan</h4><p>Hubungan $f_{CL} = \text{GBW} \cdot \beta = \text{GBW} / G_N$; perbedaan pembacaan $f_T$ pada frekuensi uji tinggi (mis. $100\text{ kHz}$ pada TL081); mengapa $\text{GBW}$ selalu memakai <em>noise gain</em> $1/\beta$!</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{CL} = \text{GBW} \cdot \beta = \frac{\text{GBW}}{1 + R_f/R_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung $f_{CL}$: (1) pastikan op-amp bertipe <em>voltage-feedback</em> satu kutub dominan; (2) ambil nilai $\text{GBW}_{\min}$ atau tipikal dengan catatan margin; (3) hitung <em>noise gain</em> $G_N = 1 + R_f/R_1$ (bukan $|R_f/R_1|$!); (4) bagi $\text{GBW}$ dengan $G_N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada TL081 ($\text{GBW} = 3\text{ MHz}$ typ, TI SLOS081), penguat tak-pembalik $A_v = +10$ ($G_N = 10$) memiliki $f_{CL} = 300\text{ kHz}$; penguat pembalik $A_v = -10$ ($G_N = 11$) memiliki $f_{CL} = 272{,}7\text{ kHz}$. Pada penyangga $A_v = +1$, $f_{CL} \approx 3\text{ MHz}$. Latihan: Hitung $f_{CL}$ untuk penguat pembalik $A_v = -1$ (inverter satuan) memakai LM741 ($\text{GBW} = 1{,}5\text{ MHz}$ typ) dan perhatikan bahwa hasilnya separuh dari $f_T$!</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas aturan lebar pita pada op-amp <em>current-feedback</em> (CFA) di mana lebar pita relatif konstan. (Sumber: Franco (2015); TI SLOS081 (TL081); TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 15 dan menjadi dasar perhitungan kaskade lebar pita di Subbab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Membagi GBW dengan penguatan sinyal $|-1| = 1$ pada inverter pembalik sehingga mengira lebar pitanya penuh $1{,}5\text{ MHz}$, padahal <em>noise gain</em>-nya adalah $2$ ($f_{CL} = 0{,}75\text{ MHz}$).</p>
  </details>
  <details>
  <summary><h3>B. Trade-off Penguatan vs Lebar Pita pada Pita Sinyal Nyata</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lebar pita $-3\text{ dB}$ ($f_{CL}$, tempat penguatan sudah anjlok $29{,}3\%$!) dari frekuensi kerja maksimum agar penguatan masih rata dalam batas galat tertentu (mis. $1\%$ atau $0{,}1\%$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi kerja maksimum yang memenuhi batas kerataan amplitudo dan akurasi fasa tertentu.</p>
  <h4>Poin bahasan</h4><p>Galat amplitudo $-3\text{ dB}$ vs $-0{,}1\text{ dB}$ ($1\%$); aturan praktis faktor margin $\text{GBW} \ge (10\text{–}100) \times G_N \cdot f_{s,\max}$; penurunan pergeseran fasa tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>$|A_{CL}(f)| = \frac{A_{CL,0}}{\sqrt{1 + (f/f_{CL})^2}}$; galat amplitudo $-1\%$ terjadi saat $f \approx 0{,}142\, f_{CL}$ ($\approx 1/7$ dari $f_{CL}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan GBW minimum desain: (1) tentukan frekuensi sinyal tertinggi $f_{s,\max}$ dan galat amplitudo diizinkan $\epsilon_A$; (2) hitung $f_{CL,\min} = f_{s,\max} / \sqrt{(1/(1-\epsilon_A))^2 - 1}$; (3) kalikan dengan $G_N$ untuk memperoleh $\text{GBW}_{\min}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar penguatan sinyal audio $20\text{ kHz}$ pada penguat $A_v = +10$ ($G_N = 10$) tetap rata dalam toleransi $1\%$ ($-0{,}087\text{ dB}$), kita butuh $f_{CL} \ge 20\text{ kHz} / 0{,}142 \approx 141\text{ kHz}$, sehingga butuh $\text{GBW} \ge 1{,}41\text{ MHz}$—LM741 ($0{,}437\text{ MHz}$ min / $1{,}5\text{ MHz}$ typ) terlalu mepet! TL081 ($3\text{ MHz}$) memberi margin jauh lebih aman. Latihan: Tentukan $\text{GBW}_{\min}$ jika target galat amplitudo diperketat menjadi $0{,}1\%$ di $20\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi <em>flatness</em> filter aktif Butterworth/Chebyshev (Buku 12). (Sumber: Franco (2015); TI SLOS081 (TL081); TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi pemilihan IC pada Subbab 19 dan Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika sinyal bekerja hingga $100\text{ kHz}$ maka op-amp dengan $f_{CL} = 100\text{ kHz}$ sudah cukup—padahal pada titik $-3\text{ dB}$ amplitudo sudah hilang hampir $30\%$ dan fasa bergeser $45^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Galat Fasa Akibat GBW Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pergeseran fasa linier-awal dari kutub $f_{CL}$ yang tetap hadir bahkan jauh di bawah titik $-3\text{ dB}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa tambahan pada frekuensi kerja $f_s$ dan memverifikasi toleransi fasa sistem.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\Delta \phi(f) = -\arctan(f/f_{CL})$; mengapa fasa berubah jauh lebih cepat daripada magnitudo (pada $f = 0{,}1 f_{CL}$, magnitudo hanya turun $0{,}5\%$ namun fasa sudah bergeser $-5{,}7^\circ$!).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \phi(f) = -\arctan\left(\frac{f}{f_{CL}}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi fasa: (1) hitung $f_{CL} = \text{GBW}/G_N$; (2) hitung $\Delta \phi = -\arctan(f_s / f_{CL})$; (3) bila sistem peka fasa (mis. penguat pengindera arus/kontrol), pastikan $f_{CL} \ge 50\, f_s$ (galat $\le 1{,}1^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f_s = 10\text{ kHz}$ dengan penguat $A_v = +10$ memakai LM741 ($\text{GBW} = 1\text{ MHz}$, $f_{CL} = 100\text{ kHz}$), amplitudo hanya turun $0{,}5\%$ tetapi fasa sudah tertinggal sebesar $-5{,}71^\circ$! Latihan: Berapakah $f_{CL}$ minimal agar pergeseran fasa pada $10\text{ kHz}$ kurang dari $1^\circ$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi fasa <em>lead-lag</em> untuk loop kontrol (Buku 13). (Sumber: Franco (2015); TI SLOS081 (TL081); TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan GBW Bab 16 dengan spesifikasi sistem pengukuran AC.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecukupan lebar pita op-amp hanya dari galat amplitudo ($0{,}5\%$) sambil mengabaikan pergeseran fasa $5{,}7^\circ$ yang mengacaukan pembacaan faktor daya.</p>
  </details>
  <details>
  <summary><h3>D. Lebar Pita Total pada Penguat Kaskade Multi-Tahap</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus penyempitan lebar pita (<em>bandwidth shrinkage</em>) saat beberapa tahap penguat identik dihubungkan seri, sekaligus membandingkannya dengan keuntungan penguatan total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pita $-3\text{ dB}$ total dari kaskade $n$-tahap dan membuktikan keunggulan dua tahap dibandingkan satu tahap untuk penguatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Rumus penyempitan lebar pita untuk $n$ tahap identik; perbandingan satu tahap ($A=100$) vs dua tahap ($10\times 10$) menggunakan IC yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{CL,\text{tot}} = f_{CL,\text{tahap}} \cdot \sqrt{2^{1/n} - 1}$ (untuk $n=2$: faktor $0{,}6436$; $n=3$: faktor $0{,}5098$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain kaskade: (1) bagi penguatan total $A_{\text{tot}}$ menjadi $A_1 = A_2 = \sqrt{A_{\text{tot}}}$; (2) hitung $f_{CL,\text{tahap}} = \text{GBW}/A_1$; (3) kalikan dengan $0{,}6436$ untuk memperoleh $f_{CL,\text{tot}}$; (4) bandingkan dengan satu tahap ($\text{GBW}/A_{\text{tot}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan TL081 ($\text{GBW} = 3\text{ MHz}$) untuk $A_{\text{tot}} = 100$: satu tahap hanya memberi $f_{CL} = 30\text{ kHz}$. Kaskade dua tahap ($10\times 10$) memiliki $f_{CL,\text{tahap}} = 300\text{ kHz}$, sehingga $f_{CL,\text{tot}} = 300 \times 0{,}6436 = 193{,}1\text{ kHz}$—<strong>6,4 kali lebih lebar!</strong> Latihan: Hitung lebar pita total untuk kaskade dua tahap LM741 ($\text{GBW} = 1\text{ MHz}$) dengan $A_1 = A_2 = 10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang penguat komposit satu-loop umpan balik global. (Sumber: Franco (2015); TI SLOS081 (TL081); TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Melengkapi manfaat kaskade galat DC dari Subbab 5.E dengan bukti kecepatan AC.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua tahap identik berlebar pita $300\text{ kHz}$ yang dikaskadekan tetap memiliki lebar pita total $300\text{ kHz}$ (lupa faktor penyempitan $0{,}6436$).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Noise Gain pada Penguat Penjumlah dan Rangkaian T-Network</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa <em>noise gain</em> tinggi pada penjumlah banyak kanal atau jaringan T langsung memangkas lebar pita sinyal walaupun penguatan satu kanal tampak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pita efektif penguat penjumlah dan jaringan T dari nilai <em>noise gain</em>-nya.</p>
  <h4>Poin bahasan</h4><p>Konsep universal $f_{CL} = \text{GBW} / G_N$; perbandingan <em>signal gain</em> vs <em>noise gain</em> pada penjumlah $n$-kanal identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penjumlah $n$-kanal sama resistor ($R_k = R_1$): $G_N = 1 + n\frac{R_f}{R_1}$, sehingga $f_{CL} = \frac{\text{GBW}}{1 + n R_f/R_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) paralelkan semua resistor ke node IN− untuk mencari $R_{eq}$; (2) hitung $G_N = 1 + R_f/R_{eq}$; (3) bagi $\text{GBW}$ dengan $G_N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penjumlah audio 8-kanal dengan penguatan $-1$ per kanal ($R_k = R_f = 10\text{ k}\Omega$) menggunakan LM741 ($\text{GBW} = 1\text{ MHz}$): penguatan tiap kanal tampak kecil ($-1$), tetapi $G_N = 1 + 8 = 9$, sehingga lebar pita anjlok menjadi $111\text{ kHz}$! Jika penguatan tiap kanal $-10$, $G_N = 81$ dan $f_{CL}$ jatuh ke hanya $12{,}3\text{ kHz}$ (memotong nada tinggi audio!). Latihan: Hitung lebar pita penjumlah 4-kanal ($A_k = -5$) dengan TL081 ($\text{GBW} = 3\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian <em>equalizer</em> atau filter aktif audio multi-pita (Buku 12). (Sumber: Franco (2015); TI SLOS081 (TL081); TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis <em>noise gain</em> Bab 4 &amp; Bab 7 ke domain frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $f_{CL} = \text{GBW}/|A_k|$ pada penjumlah multi-kanal sehingga salah mengestimasi lebar pita hingga beberapa kali lipat.</p>
  </details>
  <details>
  <summary><h3>F. Pengukuran GBW Praktis dan Hubungannya dengan Waktu Naik (Rise Time)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter domain frekuensi ($f_{CL}$) ke domain waktu (waktu naik $t_r$) yang mudah diukur dengan osiloskop pada sinyal kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan $f_{CL}$ dan $\text{GBW}$ dari pengukuran waktu naik ($10\%\text{–}90\%$) sinyal kotak kecil.</p>
  <h4>Poin bahasan</h4><p>Rumus klasik $f_{CL} = 0{,}35 / t_r$ (juga tercantum pada catatan kaki datasheet LM741, TI SNOSC25D); syarat sinyal kecil agar bebas batas slew rate.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_r \approx \frac{0{,}35}{f_{CL}}$ (untuk sistem dominan orde satu tanpa overshoot besar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji bangku: (1) berikan gelombang kotak beramplitudo kecil (mis. $20\text{ mV}_{p-p}$ di keluaran) agar tidak terkena batas SR; (2) ukur waktu naik $10\%\text{–}90\%$ ($t_r$) dengan osiloskop; (3) hitung $f_{CL} = 0{,}35/t_r$; (4) kalikan dengan $G_N$ untuk estimasi GBW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penyangga LM741 dengan sinyal langkah kecil $20\text{ mV}$, jika terukur $t_r = 0{,}35\ \mu\text{s}$, maka $f_{CL} = 0{,}35 / 0{,}35\ \mu\text{s} = 1{,}0\text{ MHz}$. Latihan: Tentukan batas maksimum waktu naik $t_r$ agar lebar pita terukur $\ge 2{,}5\text{ MHz}$ pada penyangga TL081.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian transien sinyal besar (topik langsung Bab 17). (Sumber: Franco (2015); TI SLOS081 (TL081); TI SNOSC25D (LM741).)</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung ke Bab 17 (Slew Rate &amp; Waktu Pemantapan).</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu naik menggunakan gelombang kotak besar $10\text{ V}_{p-p}$ lalu memasukkannya ke rumus $0{,}35/t_r$, sehingga hasilnya mengukur Slew Rate, bukan GBW!</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Slew Rate (SR), Lebar Pita Daya Penuh (FPBW), dan Waktu Pemantapan (Settling Time)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batasan dinamis sinyal besar op-amp yang bersifat non-linier: laju perubahan tegangan maksimum (slew rate), distorsi segitiga, lebar pita daya penuh (FPBW), serta waktu pemantapan (<em>settling time</em>).</p>
  <details>
  <summary><h3>A. Definisi Slew Rate (SR) dan Mekanisme Internalnya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas fisik laju perubahan tegangan keluaran maksimum ($dV_O/dt$) akibat keterbatasan arus pengisian kapasitor kompensasi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan membandingkan nilai SR dari LM741, TL081, dan OP07 serta mengaitkannya dengan arsitektur tahap masukan.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{SR} = \max |dV_O/dt|$ ($\text{V}/\mu\text{s}$); mekanisme pengisian $C_C$ oleh $I_{tail}$ maksimum; alasan TL081 (JFET, $13\text{–}16\text{ V}/\mu\text{s}$) puluhan kali lebih cepat dari LM741 ($0{,}5\text{ V}/\mu\text{s}$) dan OP07 ($0{,}3\text{ V}/\mu\text{s}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SR} \approx \frac{I_{tail}}{C_C}$ (untuk op-amp kompensasi Miller satu kutub).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis awal: (1) pastikan amplitudo puncak keluaran $V_{o,p}$ dan frekuensi maksimum $f$; (2) hitung laju perubahan maksimum sinyal sinus $(dV_O/dt)_{\max} = 2\pi f V_{o,p}$; (3) pastikan $\text{SR}_{\min} \ge 2\pi f V_{o,p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada datasheet resmi, LM741 tipikal memiliki $\text{SR} = 0{,}5\text{ V}/\mu\text{s}$ (TI SNOSC25D), OP07E memiliki $\text{SR} = 0{,}3\text{ V}/\mu\text{s}$ typ / $0{,}1\text{ V}/\mu\text{s}$ min (ADI Rev. G), sedangkan TL081 mencapai $13\text{ V}/\mu\text{s}$ typ (TI SLOS081) atau $16\text{ V}/\mu\text{s}$ typ (ST). Latihan: Hitung laju maksimum yang dituntut oleh sinus $10\text{ V}_p$ pada frekuensi $20\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>slew-boost</em> internal pada op-amp berkecepatan tinggi. (Sumber: Franco (2015); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas sinyal kecil (GBW, Bab 16) dengan batas sinyal besar non-linier.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena sebuah op-amp memiliki $\text{GBW} = 10\text{ MHz}$ maka ia pasti mampu mengeluarkan gelombang kotak atau sinus $10\text{ V}_p$ pada frekuensi $1\text{ MHz}$.</p>
  </details>
  <details>
  <summary><h3>B. Lebar Pita Daya Penuh (Full-Power Bandwidth, FPBW)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi tertinggi tempat op-amp masih mampu menghasilkan ayunan sinus maksimum tanpa mengalami distorsi segitiga akibat keterbatasan SR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan FPBW dari nilai SR dan amplitudo puncak keluaran $V_{o,p}$ yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Persamaan $f_{\text{FPBW}} = \text{SR} / (2\pi V_{o,p})$; pembedaan tegas antara FPBW (sinyal besar, dibatasi SR) dan $f_{CL}$ (sinyal kecil, dibatasi GBW); fenomena perubahan sinus menjadi gelombang segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{FPBW}} = \frac{\text{SR}}{2\pi V_{o,p}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung FPBW: (1) tentukan tegangan puncak $V_{o,p}$ desain (mis. $10\text{ V}$); (2) ambil $\text{SR}$ dalam $\text{V}/\text{s}$ (kalikan $\text{V}/\mu\text{s}$ dengan $10^6$); (3) hitung $\text{SR}/(2\pi V_{o,p})$; (4) bandingkan hasilnya dengan $f_{CL}$—frekuensi aman sistem adalah nilai <strong>terkecil</strong> dari keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V_{o,p} = 10\text{ V}$: LM741 ($\text{SR} = 0{,}5\text{ V}/\mu\text{s}$) hanya memiliki $f_{\text{FPBW}} = 0{,}5\times 10^6 / (2\pi\cdot 10) \approx 7{,}96\text{ kHz}$—jauh di bawah batas atas audio $20\text{ kHz}$! OP07E ($0{,}3\text{ V}/\mu\text{s}$) bahkan hanya $4{,}77\text{ kHz}$. Sementara TL081 ($13\text{ V}/\mu\text{s}$) mencapai $206{,}9\text{ kHz}$. Latihan: Hitung tegangan puncak maksimum yang masih dapat dikeluarkan LM741 tanpa distorsi slew rate pada $20\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis spektrum THD harmonik ganjil secara kuantitatif pada gelombang segitiga (Buku 11). (Sumber: Franco (2015); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria penentu utama pemilihan TL081 dibanding LM741/OP07 untuk sinyal AC beramplitudo besar.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan FPBW dalam desain penguat audio $20\text{ kHz}$ memakai LM741 sehingga keluaran terdengar terdistorsi kasar pada volume penuh.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Respons Langkah Sinyal Kecil vs Sinyal Besar</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara mengenali di layar osiloskop apakah keluaran sedang dibatasi oleh GBW (kurva eksponensial halus) atau Slew Rate (lereng lurus linier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis secara visual bentuk gelombang langkah pada osiloskop untuk mengidentifikasi mekanisme pembatas dominan.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva eksponensial $1 - e^{-t/\tau}$ (sinyal kecil, GBW); bentuk lereng ramp linier konstan (sinyal besar, SR); titik peralihan $V_{\text{step}} \approx \text{SR}/(2\pi f_{CL})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas transisi: $V_{o,p,\text{trans}} = \frac{\text{SR}}{2\pi f_{CL}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji diagnosis: (1) uji dengan gelombang kotak kecil ($50\text{ mV}_{p-p}$) lalu ukur $t_r$; (2) naikkan amplitudo ke $5\text{ V}_{p-p}$ atau $10\text{ V}_{p-p}$; (3) amati apakah waktu naik membesar sebanding amplitudo (tanda pasti batas SR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penyangga TL081 ($f_{CL} = 3\text{ MHz}$, $\text{SR} = 13\text{ V}/\mu\text{s}$), batas peralihan sinyal kecil ke besar terjadi di $V_{o,p} \approx 13\times 10^6 / (2\pi\cdot 3\times 10^6) \approx 0{,}69\text{ V}$. Di atas amplitudo ini, keluaran mulai melereng linier! Latihan: Hitung batas peralihan untuk LM741 ($f_{CL} = 1\text{ MHz}$, $\text{SR} = 0{,}5\text{ V}/\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian transien otomatis dengan generator fungsi pulsa sub-nanodetik. (Sumber: Franco (2015); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Subbab 16.F dengan pengujian laboratorium Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu naik dari gelombang kotak $10\text{ V}_{p-p}$ pada TL081 ($\approx 0{,}6\ \mu\text{s}$ karena SR) lalu mengira lebar pitanya hanya $0{,}58\text{ MHz}$.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Pemantapan (Settling Time) pada Aplikasi Presisi dan ADC</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan waktu total yang dibutuhkan keluaran untuk tiba dan <strong>tetap berada</strong> di dalam pita galat tertentu (mis. $0{,}1\%$ atau $0{,}01\%$) setelah perubahan langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi waktu pemantapan eksponensial orde satu dan memahami mengapa waktu pemantapan selalu jauh lebih lama dari waktu naik ($t_r$).</p>
  <h4>Poin bahasan</h4><p>Definisi <em>Settling Time</em> ($t_s$) mencakup waktu tunda, <em>slewing</em>, dan peluruhan eksponensial/ringing; hubungan jumlah konstanta waktu $\tau = 1/(2\pi f_{CL})$ terhadap galat ($0{,}1\% \approx 6{,}9\tau$; $0{,}01\% \approx 9{,}2\tau$).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{s,\text{lin}} = -\tau \ln(\epsilon) = \frac{\ln(1/\epsilon)}{2\pi f_{CL}}$ (ditambah waktu <em>slewing</em> bila sinyal besar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi awal: (1) tentukan toleransi akurasi akhir $\epsilon$ (mis. $0{,}1\% = 10^{-3}$ atau $0{,}01\% = 10^{-4}$); (2) hitung waktu <em>slewing</em> $\Delta V / \text{SR}$; (3) tambahkan waktu pemantapan linier $\ln(1/\epsilon)/(2\pi f_{CL})$; (4) gunakan kurva datasheet bila terjadi <em>ringing</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem berkecepatan sedang $f_{CL} = 1\text{ MHz}$ ($\tau = 159\text{ ns}$), untuk memantapkan sinyal dalam pita galat $0{,}01\%$ (setara ~13–14 bit ADC), waktu pemantapan linier saja mencapai $9{,}21 \times 159\text{ ns} \approx 1{,}46\ \mu\text{s}$—lebih dari 4 kali waktu naik $t_r = 0{,}35\ \mu\text{s}$! Latihan: Hitung jumlah konstanta waktu $\tau$ untuk mencapai ketelitian $0{,}001\%$ (~16–17 bit).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang penguat penggerak <em>switched-capacitor</em> SAR-ADC penuh. (Sumber: Franco (2015); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok parameter dinamis Bab 15–17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan waktu pemantapan dengan waktu naik $10\%\text{–}90\%$ saat merancang rangkaian penyangga pengubah analog-ke-digital (ADC).</p>
  </details>
  <details>
  <summary><h3>E. Ketidaksimetrian Slew Rate (+SR vs -SR) dan Pergeseran DC Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa laju naik dan laju turun op-amp nyata tidak selalu sama persis, sehingga sinyal cepat beramplitudo besar dapat menimbulkan pergeseran komponen DC (<em>rectification offset</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dampak perbedaan $+\text{SR}$ dan $-\text{SR}$ pada sinyal simetris frekuensi tinggi serta membaca indikasi asimetri pada kurva respons langkah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan arus <em>sourcing</em> dan <em>sinking</em> internal yang mengisi $C_C$; ketidaksimetrian bentuk gelombang segitiga pada frekuensi melampaui FPBW; efek rektifikasi EMI ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kotak/sinus ber-slew asimetris menghasilkan nilai rata-rata DC tak nol seiring kenaikan frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur deteksi: (1) uji sinyal langkah naik dan turun dengan osiloskop; (2) ukur kemiringan $dV/dt$ masing-masing sisi secara terpisah; (3) jika selisih signifikan dan merugikan aplikasi, batasi laju masukan dengan filter RC pasif di depan tahap penguat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila sebuah penguat memiliki $+\text{SR} = 1{,}0\text{ V}/\mu\text{s}$ dan $-\text{SR} = 0{,}5\text{ V}/\mu\text{s}$, gelombang pulsa cepat dapat mengalami perpanjangan tepi turun yang menimbulkan pergeseran rata-rata tegangan DC di keluaran. Latihan: Sebutkan mengapa memasang filter <em>low-pass</em> RC sederhana sebelum tahap penguat dapat mencegah munculnya pergeseran DC akibat slew rate asimetris.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme demodulasi EMI transistor secara mendalam (Buku 15/14). (Sumber: Franco (2015); TI SLOS081 (TL081); ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas dinamis sebelum pengantar pembacaan derau Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur slew rate pada tepi naik saja lalu berasumsi tepi turun memiliki kecepatan yang sama persis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pendahuluan Derau (Noise) Praktis pada Pembacaan Datasheet Op-Amp</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan pengantar praktis membaca angka derau tegangan ($e_n$) dan derau arus ($i_n$) di datasheet LM741, TL081, dan OP07 agar pembaca dapat membandingkan IC dengan tepat tanpa mendalami fisika derau penuh (yang dibahas lengkap pada Buku 15).</p>
  <details>
  <summary><h3>A. Membaca Kerapatan Spektral Derau Tegangan (e_n) dan Arus (i_n)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali satuan dan arti angka $e_n$ ($\text{nV}/\sqrt{\text{Hz}}$) dan $i_n$ ($\text{pA}/\sqrt{\text{Hz}}$) pada tabel datasheet ketiga IC acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nilai $e_n$ dan $i_n$ pada datasheet OP07 dan TL081 serta membedakan derau pita datar (<em>white</em>) vs derau $1/f$ (<em>flicker</em>).</p>
  <h4>Poin bahasan</h4><p>Satuan kerapatan spektral tegangan dan arus; perbedaan pita $0{,}1\text{–}10\text{ Hz}$ ($\mu\text{V}_{p-p}$) vs $f = 1\text{ kHz}$ ($\text{nV}/\sqrt{\text{Hz}}$); perbandingan OP07E ($e_n = 9{,}6\text{ nV}/\sqrt{\text{Hz}}$ @ 1 kHz, $0{,}35\ \mu\text{V}_{p-p}$ @ $0{,}1\text{–}10\text{ Hz}$) dan TL081 ($v_n = 18\text{ nV}/\sqrt{\text{Hz}}$ @ 1 kHz).</p>
  <h4>Definisi &amp; notasi</h4><p>$e_n$ (nV/$\sqrt{\text{Hz}}$), $i_n$ (pA/$\sqrt{\text{Hz}}$), serta konversi kasar $V_{n,p-p} \approx 6{,}6 \times V_{n,\text{rms}}$ untuk probabilitas $99{,}9\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca tabel derau: (1) pastikan apakah aplikasi berada di pita DC sangat lambat ($0{,}1\text{–}10\text{ Hz}$) atau pita AC ($> 100\text{ Hz}$); (2) catat $e_n$ dan $i_n$ pada frekuensi kerja; (3) perhatikan bahwa datasheet LM741 klasik sering tidak merinci $e_n/i_n$ secara lengkap dibanding op-amp presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada OP07E (ADI Rev. G), $e_n = 10{,}3\text{ nV}/\sqrt{\text{Hz}}$ @ $10\text{ Hz}$ dan $9{,}6\text{ nV}/\sqrt{\text{Hz}}$ @ $1\text{ kHz}$, dengan $i_n = 0{,}12\text{ pA}/\sqrt{\text{Hz}}$ @ $1\text{ kHz}$. Pada TL081 (TI SLOS081), $v_n = 18\text{ nV}/\sqrt{\text{Hz}}$ @ $1\text{ kHz}$. Latihan: Untuk kerapatan putih konstan $10\text{ nV}/\sqrt{\text{Hz}}$ pada lebar pita $100\text{ Hz}$, hitung estimasi $V_{n,\text{rms}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanisme fisika derau Johnson, Shot, maupun $1/f$ (seluruhnya fokus utama Buku 15: Noise: Johnson, Shot, dan Flicker). (Sumber: ADI OP07 Rev. G; TI SLOS081 (TL081); Jung (2005); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman parameter kunci datasheet menuju Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka $9{,}6\text{ nV}/\sqrt{\text{Hz}}$ bisa dibandingkan langsung dengan nilai $\mu\text{V}_{p-p}$ tanpa memperhitungkan akar lebar pita dan faktor konversi puncak-ke-puncak.</p>
  </details>
  <details>
  <summary><h3>B. Memahami Peran Derau Termal Resistor dan Lebar Pita Derau Ekuivalen (ENBW)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pemilihan resistor umpan balik yang sangat besar dapat menenggelamkan keunggulan derau rendah milik op-amp presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi tegangan derau termal satu resistor dalam pita lebar tertentu secara sederhana.</p>
  <h4>Poin bahasan</h4><p>Rumus praktis $e_{nR} \approx 4\text{ nV}/\sqrt{\text{Hz}}$ untuk $R = 1\text{ k}\Omega$ pada suhu ruang ($300\text{ K}$); aturan akar $\sqrt{R}$; faktor <em>Equivalent Noise Bandwidth</em> (ENBW) $1{,}57 \times f_{-3\text{dB}}$ untuk kutub tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{nR} = \sqrt{4 k_B T R} \approx 0{,}13\sqrt{R}\text{ nV}/\sqrt{\text{Hz}}$ ($300\text{ K}$, $R$ dalam $\Omega$); $\text{ENBW} = \frac{\pi}{2} f_{CL} \approx 1{,}57\, f_{CL}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi cepat: (1) hitung resistansi ekuivalen Thevenin $R_{eq}$ di masukan; (2) hitung $e_{nR}$ memakai faktor $0{,}13\sqrt{R_{eq}}$; (3) bandingkan dengan $e_n$ op-amp datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resistor $10\text{ k}\Omega$ pada suhu ruang menghasilkan $e_{nR} \approx 13\text{ nV}/\sqrt{\text{Hz}}$—sudah lebih besar daripada derau tegangan OP07E ($9{,}6\text{ nV}/\sqrt{\text{Hz}}$)! Untuk resistor $1\text{ M}\Omega$, derau termalnya mencapai $130\text{ nV}/\sqrt{\text{Hz}}$. Latihan: Hitung estimasi $e_{nR}$ untuk resistor sumber $100\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik integrasi spektral derau lintas frekuensi $1/f$ (Buku 15). (Sumber: ADI OP07 Rev. G; TI SLOS081 (TL081); Jung (2005); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Menambah pertimbangan ketiga dalam menentukan batas atas nilai $R_1, R_f$ (melengkapi Bab 10.D).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $f_{CL}$ langsung tanpa faktor $1{,}57$ saat menghitung derau terintegrasi dari filter/penguat kutub tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi Derau Arus (i_n) dengan Resistansi Sumber Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa op-amp BJT ber-derau tegangan rendah sekalipun dapat menjadi lebih bising daripada op-amp JFET ketika resistansi sumber sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi tegangan derau arus $i_n R_s$ dan menentukan batas resistansi sumber optimal (<em>noise resistance</em>).</p>
  <h4>Poin bahasan</h4><p>Perbandingan $e_n$ vs $i_n R_s$; definisi <em>optimal source resistance</em> $R_{\text{opt}} = e_n / i_n$; alasan TL081 (JFET, $i_n$ sangat kecil) unggul untuk sensor impedansi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{n,i} = i_n \cdot R_s$; $R_{\text{opt}} = \frac{e_n}{i_n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan cepat: (1) hitung $i_n R_s$ pada frekuensi kerja; (2) bandingkan dengan $e_n$ dan $e_{nR}$; (3) bila $i_n R_s$ mendominasi, pertimbangkan op-amp JFET seperti TL081.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada OP07E ($e_n = 9{,}6\text{ nV}/\sqrt{\text{Hz}}$, $i_n = 0{,}12\text{ pA}/\sqrt{\text{Hz}}$ @ 1 kHz), resistansi sumber optimalnya adalah $R_{\text{opt}} = 9{,}6\times 10^{-9} / 0{,}12\times 10^{-12} = 80\text{ k}\Omega$. Bila $R_s = 1\text{ M}\Omega$, kontribusi derau arus melonjak menjadi $120\text{ nV}/\sqrt{\text{Hz}}$. Latihan: Hitung kontribusi $i_n R_s$ OP07E pada $10\text{ Hz}$ ($i_n = 0{,}32\text{ pA}/\sqrt{\text{Hz}}$) jika $R_s = 500\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva <em>Noise Figure</em> (NF) lengkap dalam dB (ranah Buku 15 &amp; Buku 16). (Sumber: ADI OP07 Rev. G; TI SLOS081 (TL081); Jung (2005); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman perbandingan BJT vs JFET dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp hanya karena angka $e_n$-nya paling kecil tanpa pernah mengecek $i_n \cdot R_s$.</p>
  </details>
  <details>
  <summary><h3>D. Penjumlahan RMS Sederhana Tiga Sumber Derau Utama (RTI)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menggabungkan secara cepat ketiga sumber derau tak-berkorelasi ($e_n$, $i_n R_s$, $e_{nR}$) pada tahap pembacaan datasheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerapatan derau masukan total (RTI) dan mengalikannya dengan <em>noise gain</em> serta akar ENBW untuk memperoleh derau keluaran.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan kuadrat (<em>root-sum-square</em>, RSS); dominasi komponen terbesar; pengalian dengan $G_N$ dan $\sqrt{\text{ENBW}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{n,\text{tot,RTI}} = \sqrt{e_n^2 + (i_n R_{eq})^2 + e_{nR}^2}$; $V_{n,\text{out,rms}} \approx e_{n,\text{tot,RTI}} \cdot G_N \cdot \sqrt{1{,}57\, f_{CL}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) pastikan ketiga kerapatan berada pada satuan sama ($\text{nV}/\sqrt{\text{Hz}}$) dan frekuensi sama; (2) jumlahkan kuadrat lalu akarkan; (3) kalikan dengan $G_N$ dan $\sqrt{\text{ENBW}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada OP07E dengan $R_{eq} = 10\text{ k}\Omega$ @ $1\text{ kHz}$: $e_n = 9{,}6$, $e_{nR} = 13$, dan $i_n R_{eq} = 1{,}2\text{ nV}/\sqrt{\text{Hz}}$. Total RTI adalah $\sqrt{9{,}6^2 + 13^2 + 1{,}2^2} \approx 16{,}2\text{ nV}/\sqrt{\text{Hz}}$. Latihan: Hitung perkiraan $V_{n,\text{out,rms}}$ jika $G_N = 10$ dan $f_{CL} = 10\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas korelasi parsial antara derau tegangan dan arus pada penguat tertentu (fokus Buku 15). (Sumber: ADI OP07 Rev. G; TI SLOS081 (TL081); Jung (2005); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Dimasukkan secara ringkas ke dalam anggaran galat komprehensif Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $e_n + e_{nR} + i_n R_{eq}$ secara linear alih-alih penjumlahan kuadrat RSS.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Batas Resolusi Minimum Sistem (Noise Floor vs Offset DC)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan antara galat statis DC (yang bisa dikalibrasi) dengan derau acak (yang membatasi resolusi minimum sinyal sesaat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah resolusi sistem dibatasi oleh offset DC yang belum terkompensasi atau oleh lantai derau pita lebar.</p>
  <h4>Poin bahasan</h4><p>Rasio sinyal terhadap derau (SNR) sederhana; peran pembatasan lebar pita (<em>band-limiting</em>) untuk menekan derau di luar pita sinyal; perbedaan batas resolusi DC ($0{,}1\text{–}10\text{ Hz}$) vs AC.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SNR}_{\text{dB}} = 20\log_{10}\left(\frac{V_{s,\text{rms}}}{V_{n,\text{rms}}}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal: (1) bandingkan $V_{s,\min}$ dengan $V_{n,\text{out,p-p}}$; (2) periksa apakah $f_{CL}$ jauh lebih lebar daripada yang dibutuhkan sinyal; (3) jika ya, usulkan pembatasan lebar pita dengan kapasitor umpan balik kecil (detail filter dibahas di Buku 12).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengukuran sinyal termokopel DC $1\text{ mV}$, jika lebar pita tidak dibatasi ($100\text{ kHz}$), derau pita lebar jauh lebih besar dibanding pada pita $10\text{ Hz}$ (selisih faktor $\sqrt{10^4} = 100$ kali lipat!). Latihan: Jika $V_{s,\text{rms}} = 10\text{ mV}$ dan $V_{n,\text{rms}} = 10\ \mu\text{V}$, berapakah SNR sistem dalam dB?</p>
  <h4>Batas Cakupan</h4><p>Tidak mendesain filter <em>anti-aliasing</em> orde tinggi atau analisis derau kuantisasi ADC (Buku 12 &amp; 15). (Sumber: ADI OP07 Rev. G; TI SLOS081 (TL081); Jung (2005); Zumbahlen (2008).)</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar derau praktis Bab 18 dan menyiapkan Bab 19 (pembacaan datasheet menyeluruh).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mengurangi $V_{OS}$ lewat trim potensiometer ikut menurunkan derau acak keluaran op-amp.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Membaca Datasheet Secara Sistematis: Studi Komparatif LM741, TL081, dan OP07</h2></summary>
<p><strong>Catatan:</strong> Bab ini adalah puncak keterampilan praktis pembacaan datasheet: membedah setiap bagian dokumen resmi dari Texas Instruments (LM741 SNOSC25D, TL081 SLOS081) dan Analog Devices (OP07 Rev. G) agar tidak terjebak angka halaman depan.</p>
  <details>
  <summary><h3>A. Anatomi Datasheet Modern dan Jebakan Angka 'Features' Halaman Depan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali struktur baku datasheet semikonduktor dan mengapa keputusan rekayasa tidak boleh bertumpu pada poin pemasaran di halaman 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menavigasi delapan bagian utama datasheet secara efisien untuk menemukan syarat uji di balik setiap angka spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Bagian <em>Features</em> (sering mencantumkan angka terbaik/tipikal satu varian); <em>Pin Configuration</em>; <em>Absolute Maximum Ratings</em>; <em>Recommended Operating Conditions</em>; <em>Electrical Characteristics</em>; <em>Typical Performance Characteristics</em>; <em>Application Information</em>; <em>Mechanical/Package Data</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan verifikasi: setiap angka desain wajib disertai `(Min/Typ/Max, Test Conditions, Temperature Range, Variant)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca 6 langkah: (1) pastikan <em>part number</em> dan sufiks suhu/grade tepat; (2) periksa <em>Absolute Maximum Ratings</em> dan <em>Recommended Operating</em>; (3) catat <em>Test Conditions</em> utama (mis. $V_S = \pm 15\text{ V}, T_A = 25^\circ\text{C}, R_L \ge 2\text{ k}\Omega$); (4) ambil nilai <em>Min/Max</em> terburuk; (5) baca catatan kaki (<em>footnotes</em>); (6) cocokkan tren ekstrem di grafik <em>Typical Characteristics</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada halaman depan datasheet LM741 tidak langsung terlihat perbedaan suhu jaminan antara LM741 ($-55^\circ\text{C}$ s.d. $+125^\circ\text{C}$) dan LM741C ($0^\circ\text{C}$ s.d. $+70^\circ\text{C}$) sebelum membaca <em>Electrical Characteristics</em>. Demikian pula pada OP07, grade OP07E menjamin $V_{OS} \le 75\ \mu\text{V}$, berbeda dari grade OP07C ($\le 150\ \mu\text{V}$). Latihan: Identifikasi 3 perbedaan utama antara halaman 1 dan tabel karakteristik penuh pada salah satu datasheet acuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format spesifikasi digital <em>datasheet</em> model SPICE/IBIS tingkat tinggi. (Sumber: TI SNOSC25D (LM741); TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan baca terstruktur bagi seluruh perbandingan di Subbab 19.B–19.F.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka 'Typ' dari judul <em>Features</em> halaman 1 sebagai batas jaminan produksi massal.</p>
  </details>
  <details>
  <summary><h3>B. Memahami Sufiks Kode Komponen, Grade Presisi, dan Rentang Suhu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arti huruf akhiran pada kode pesanan (seperti C, E, A, D, P/N) agar komponen yang dibeli benar-benar cocok dengan tabel yang dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan grade kinerja dan rentang suhu dari kode <em>ordering information</em> LM741, TL081, dan OP07.</p>
  <h4>Poin bahasan</h4><p>Sufiks suhu: komersial ($0^\circ\text{C}$–$70^\circ\text{C}$), industri ($-40^\circ\text{C}$–$85^\circ\text{C}$ atau $+125^\circ\text{C}$ pada TL08xH), militer ($-55^\circ\text{C}$–$+125^\circ\text{C}$); sufiks grade akurasi (LM741A, TL081A/B, OP07E vs OP07C); sufiks paket (P/N = PDIP-8, D = SOIC-8).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh kode: `OP07EP` (grade E, PDIP-8), `OP07CDR` (grade C, SOIC-8 <em>tape &amp; reel</em>), `TL081CP` (komersial, PDIP-8), `LM741CN` (komersial, PDIP-8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit BOM: (1) periksa kode pesanan lengkap di BOM; (2) buka tabel <em>Device Comparison / Ordering Information</em> di datasheet; (3) pastikan kolom spesifikasi yang dipakai desain sesuai dengan huruf grade di BOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada OP07 Rev. G (ADI), `OP07E` memiliki $V_{OS,\max} = 75\ \mu\text{V}$ ($25^\circ\text{C}$) dan $\text{CMRR}_{\min} = 106\text{ dB}$, sedangkan varian `OP07C` memiliki $V_{OS}$ dan drift lebih longgar. Mengganti E dengan C saat stok kosong dapat membuat rangkaian gagal uji kalibrasi! Latihan: Cari arti kode akhiran `DR` pada `TL081CDR` dari katalog TI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi kualifikasi otomotif AEC-Q100 Grade 0/1 secara mendalam. (Sumber: TI SNOSC25D (LM741); TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Diterapkan saat melakukan substitusi komponen pada Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'OP07' atau 'TL081' saja pada daftar belanja komponen tanpa mencantumkan grade suhu/offset maupun kode paketnya.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Komparatif Induk: LM741 vs TL081 vs OP07 (Parameter Kunci Terverifikasi)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks spesifikasi utama berdampingan dari ketiga datasheet resmi pada kondisi standar $V_S = \pm 15\text{ V}, T_A = 25^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan 12+ parameter listrik inti LM741, TL081, dan OP07 secara objektif dan bebas salah baca satuan.</p>
  <h4>Poin bahasan</h4><p>Arsitektur masukan, $V_{OS}$ (typ/max), $TCV_{OS}$, $I_B$, $I_{OS}$, $A_{OL}$, $R_{in,dm}$, $V_{ICM}$, CMRR, PSRR/SVRR, GBW ($f_T$), SR, $I_q$/ch, dan $e_n$ @ 1 kHz; catatan khusus variasi pabrikan (TI vs ST pada TL081).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh satuan distandarkan ke mV/$\mu$V, nA/pA, dB, MHz, V/$\mu$s, mA, dan nV/$\sqrt{\text{Hz}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca matriks: (1) pastikan apakah kolom merujuk Min, Typ, atau Max; (2) beri tanda peringatan bila kondisi uji berbeda antar-IC (mis. $R_S \le 10\text{ k}\Omega$ pada LM741 vs $R_S = 50\ \Omega$ pada TL081); (3) tandai keunggulan ekstrem tiap IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh sorotan data terverifikasi: $V_{OS,\max}$ = LM741 ($5\text{–}6\text{ mV}$), TL081 ($6\text{ mV}$ TI), OP07E ($75\ \mu\text{V}$ ADI); $\text{GBW}_{\text{typ}}$ = OP07E ($0{,}6\text{ MHz}$), LM741 ($1{,}5\text{ MHz}$), TL081 ($3\text{ MHz}$); $\text{SR}_{\text{typ}}$ = OP07E ($0{,}3\text{ V}/\mu\text{s}$), LM741 ($0{,}5\text{ V}/\mu\text{s}$), TL081 ($13\text{ V}/\mu\text{s}$ TI / $16\text{ V}/\mu\text{s}$ ST). Latihan: Identifikasi parameter mana yang paling lemah pada OP07 dibandingkan TL081.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup op-amp CMOS rail-to-rail modern secara rinci (hanya disinggung sebagai alternatif saat batas LM741/TL081 tercapai di Bab 21). (Sumber: TI SNOSC25D (LM741); TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka tunggal yang konsisten bagi seluruh contoh studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka 'Typ' milik satu vendor dengan angka 'Max' milik vendor lain secara tidak adil.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Catatan Kaki (Footnotes) dan Kondisi Uji yang Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan terhadap catatan kaki kecil di bawah tabel spesifikasi yang sering mengubah makna angka secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan dan menginterpretasikan catatan kaki krusial seperti definisi <em>guaranteed by design</em>, pemanasan ATE, dan rumus turunan di datasheet.</p>
  <h4>Poin bahasan</h4><p>Contoh catatan kaki nyata OP07 Rev. G (pengukuran $V_{OS}$ dilakukan 0,5 detik setelah daya menyala; stabilitas jangka panjang diukur <em>setelah 30 hari pertama</em>); contoh catatan kaki LM741 (batas $V_{IN} \le V_S$ bila $V_S < \pm 15\text{ V}$, rumus $\text{BW} = 0{,}35/t_r$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori jaminan uji datasheet: <em>100% Production Tested</em> vs <em>Sample Tested</em> vs <em>Guaranteed by Design (GBD)</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca catatan kaki: (1) baca setiap superskrip angka kecil ($^1, ^2, ^3$) pada parameter kritis; (2) periksa apakah parameter diuji penuh 100% di lini produksi atau hanya diuji sampel/desain; (3) perhatikan durasi uji termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada datasheet OP07 Rev. G (ADI), catatan kaki 1 menyatakan $V_{OS}$ diukur sekitar $0{,}5\text{ detik}$ setelah catu dinyalakan oleh peralatan uji otomatis (ATE), sehingga ketika IC memanas beberapa menit di PCB, pergeseran termal kecil bisa terjadi. Catatan kaki 2 menegaskan bahwa <em>burn-in</em> 30 hari awal menghasilkan pergeseran tipikal $2{,}5\ \mu\text{V}$ sebelum tren bulanan berlaku. Latihan: Jelaskan perbedaan risiko desain antara parameter bertanda <em>sample tested</em> vs <em>100% tested</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian militer MIL-STD-883 penuh. (Sumber: TI SNOSC25D (LM741); TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan kritis pembacaan datasheet di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan catatan kaki kecil lalu salah menafsirkan kondisi suhu atau waktu pengukuran parameter.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Grafik Typical Performance Characteristics (Kurva Ekstrem)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan grafik karakteristik untuk mengisi celah di antara titik uji tunggal tabel (mis. tegangan catu bukan $\pm 15\text{ V}$ atau suhu bukan $25^\circ\text{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak nilai estimasi $A_{OL}$, ayunan keluaran, CMRR, PSRR, dan $I_B$ dari grafik untuk kondisi operasi khusus.</p>
  <h4>Poin bahasan</h4><p>Grafik wajib periksa: (1) <em>Output Swing vs Supply Voltage / Load</em>; (2) <em>Open-Loop Gain vs Frequency</em>; (3) <em>CMRR/PSRR vs Frequency</em>; (4) <em>Input Bias Current vs Temperature</em>; (5) <em>Supply Current vs Supply Voltage</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai dari grafik bersifat <strong>tipikal</strong> (perlu faktor keamanan/margin bila dipakai sebagai estimasi desain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca grafik: (1) verifikasi kondisi sumbu tetap (mis. $R_L$, $V_S$, $T_A$ di judul grafik); (2) perhatikan apakah sumbu berskala linear atau logaritmik; (3) catat nilai pada kondisi terburuk desain; (4) terapkan margin keamanan konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena tabel spesifikasi utama hampir selalu memakai $V_S = \pm 15\text{ V}$, jika Anda merancang sistem $\pm 6\text{ V}$, grafik <em>Maximum Peak Output Voltage vs Supply Voltage</em> langsung memperlihatkan penurunan ayunan menjadi sekitar $\pm 3{,}5\text{–}4\text{ V}$ pada LM741/TL081. Latihan: Jelaskan mengapa membaca grafik <em>Input Bias Current vs Ambient Temperature</em> pada TL081 jauh lebih informatif daripada hanya membaca tabel $25^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik digitalisasi kurva PDF ke model simulasi SPICE. (Sumber: TI SNOSC25D (LM741); TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bantu utama ketika menghitung anggaran galat di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Membaca skala sumbu logaritmik (mis. frekuensi atau $I_B$ pA–nA) seolah-olah berskala linear.</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan Antar-Pabrikan dan Migrasi ke Varian Modern (Mis. TL081 ke TL08xH)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa IC 'bernama sama' dari pabrikan atau revisi berbeda dapat memiliki spesifikasi listrik dan fitur proteksi yang berbeda cukup besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan spesifikasi varian klasik vs modern (seperti TL081 klasik vs TI TL08xH) sebelum menyetujui substitusi lintas-vendor.</p>
  <h4>Poin bahasan</h4><p>Kasus nyata TL081: TI klasik (`SLOS081`) vs STMicroelectronics (`TL081/A/B`) vs generasi baru TI `TL08xH` (tegangan hingga $40\text{ V}$, GBW $5{,}25\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$, $V_{OS}$ $1\text{ mV}$ typ, filter EMI/RF terintegrasi, ESD $1{,}5\text{ kV}$ HBM, suhu $-40^\circ\text{C}$–$125^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan substitusi: <strong>pin-compatible $\neq$ performance-identical</strong>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi <em>second source</em>: (1) cocokkan pinout dan rating catu; (2) bandingkan tabel $V_{OS}, I_B, V_{ICM}, \text{GBW}, \text{SR}, e_n$; (3) periksa perilaku terhadap <em>phase reversal</em> dan beban kapasitif; (4) uji ulang prototipe sebelum produksi massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti TL081 klasik dengan `TL081H` meningkatkan SR dari $13$ ke $20\text{ V}/\mu\text{s}$ dan memperluas suhu kerja ke $125^\circ\text{C}$, tetapi juga menuntut verifikasi ulang terhadap kemungkinan <em>peaking</em> karena GBW naik ke $5{,}25\text{ MHz}$. Latihan: Sebutkan dua parameter yang harus segera diuji ulang bila sebuah papan PCB LM741 klasik dimigrasikan ke op-amp JFET TL081.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis keusangan rantai pasok (EOL/PCN) secara administratif. (Sumber: TI SNOSC25D (LM741); TI SLOS081 (TL081); ST TL081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman dunia nyata pembacaan datasheet menjelang praktik laboratorium Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua IC bertuliskan '741' atau 'TL081' dari vendor mana pun memiliki batas spesifikasi identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Tata Letak PCB, Keselamatan Laboratorium, dan Teknik Pengukuran Parameter Op-Amp</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori ke meja kerja dan papan PCB: bagaimana menjaga akurasi sinyal mikrovolt dan arus pikoampere di dunia nyata serta cara mengukur sendiri parameter utama datasheet secara aman.</p>
  <details>
  <summary><h3>A. Tata Letak PCB untuk Sinyal Presisi: Minimisasi Kapasitansi dan Arus Bocor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan desain layout papan PCB praktis guna mempertahankan spesifikasi $V_{OS}$, $I_B$, dan kestabilan op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penempatan komponen tahap masukan, jaringan umpan balik, dan cincin pelindung (<em>guard ring</em>) sederhana.</p>
  <h4>Poin bahasan</h4><p>Memendekkan jalur node IN− (summing junction sensitif kapasitansi dan EMI); melubangi/menghapus <em>ground plane</em> tepat di bawah pin IN− pada op-amp berimpedansi tinggi; membersihkan residu fluks solder yang menyebabkan kebocoran pikoampere pada TL081; konsep <em>guard ring</em> sepotensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi permukaan papan kotor $\sim 10^9\text{–}10^{10}\ \Omega$: pada beda tegangan $10\text{ V}$ sudah membocorkan $1\text{–}10\text{ nA}$ (jauh melampaui $I_B$ TL081!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata letak 5 aturan: (1) letakkan $R_1, R_f$ berimpit dekat pin 2; (2) tempatkan kapasitor bypass $0{,}1\ \mu\text{F}$ sedekat mungkin dengan pin 7 &amp; 4; (3) jauhkan jalur PWM/digital/clock dari node masukan analog; (4) bersihkan sisa fluks dengan alkohol isopropil (IPA) pada rangkaian JFET; (5) kelilingi node pA dengan <em>guard ring</em> tanpa <em>solder mask</em> bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian penguat sensor JFET TL081, seberkas residu fluks <em>no-clean</em> lembap antara pin 7 ($+15\text{ V}$) dan pin 3 (IN+) beresistansi $10^{10}\ \Omega$ langsung menyuntikkan arus bocor $1{,}5\text{ nA}$—30 kali lebih besar dari $I_B$ IC itu sendiri! Latihan: Mengapa <em>guard ring</em> harus disambungkan ke keluaran penyangga (potensial yang sama dengan IN+) alih-alih ke ground?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain PCB RF <em>microstrip/stripline</em> terkontrol impedansi (Buku 16). (Sumber: ADI Tutorial MT-037/MT-042/MT-043 (2008); Zumbahlen (2008); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menerapkan mitigasi Seebeck (Bab 8.E), kapasitansi $C_{in}$ (Bab 6.E), dan decoupling (Bab 13.C).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan soket IC plastik berkualitas rendah atau merutekan jalur clock SPI melewati bawah badan IC TL081.</p>
  </details>
  <details>
  <summary><h3>B. Keselamatan Laboratorium dan Perlindungan Alat Ukur saat Menguji Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur kerja aman pada bangku laboratorium elektronika analog untuk mencegah kerusakan IC, catu daya, maupun probe osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar periksa keselamatan sebelum menyalakan daya dan saat melakukan penyambungan probe.</p>
  <h4>Poin bahasan</h4><p>Batas arus catu bangku (<em>current limit</em> awal $20\text{–}50\text{ mA}$); larangan mencabut/memasang IC atau mengubah jumper saat daya hidup; kesadaran ground probe osiloskop yang terhubung ke <em>earth ground</em>; pemilihan probe $10\times$ ($10\text{ M}\Omega, \sim 10\text{ pF}$) vs $1\times$ ($1\text{ M}\Omega, \sim 100\text{ pF}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak probe $1\times$ pada node berimpedansi $100\text{ k}\Omega$: kapasitansi $100\text{ pF}$ menciptakan kutub di $f = 15{,}9\text{ kHz}$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman 5 langkah: (1) periksa polaritas $V^+$ (pin 7) dan $V^-$ (pin 4) dengan multimeter mode kontinuitas sebelum daya dinyalakan; (2) atur batas arus catu $\le 50\text{ mA}$; (3) pastikan jepit buaya probe osiloskop hanya dipasang ke node GND sistem; (4) gunakan probe $10\times$ terkalibrasi; (5) matikan daya sebelum menyentuh atau memindah kabel masukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang klip ground probe osiloskop ke pin 4 ($-15\text{ V}$) saat mengira itu referensi negatif akan langsung menghbung-singkatkan rel $-15\text{ V}$ ke tanah bumi melalui kabel listrik gedung! Latihan: Hitung perbedaan pembebanan DC saat mengukur tegangan keluaran pembagi $1\text{ M}\Omega/1\text{ M}\Omega$ menggunakan probe $1\times$ ($1\text{ M}\Omega$) dibandingkan probe $10\times$ ($10\text{ M}\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur keselamatan tegangan tinggi AC jala-jala (&gt; 50 V AC) maupun Lockout/Tagout industri. (Sumber: ADI Tutorial MT-037/MT-042/MT-043 (2008); Zumbahlen (2008); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali syarat keselamatan Bab 1.E ke prosedur praktik meja kerja.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan probe $1\times$ langsung ke pin IN− op-amp berumpan balik tinggi, yang langsung membuat rangkaian berosilasi akibat tambahan kapasitansi kabel $100\text{ pF}$.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Pengukuran Parametrik DC: V_OS, I_B, dan Ayunan Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan laboratorium langkah demi langkah untuk memverifikasi tiga parameter DC terpenting langsung pada sampel IC nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merakit rangkaian uji DC standar dan mengekstrak nilai $V_{OS}$, $I_B$, serta $V_{OH}/V_{OL}$ dari pembacaan DMM.</p>
  <h4>Poin bahasan</h4><p>Uji $V_{OS}$ dengan $R_1=10\ \Omega, R_f=10\text{ k}\Omega$ ($G_N=1001$, Bab 7.E); uji $I_B$ dengan menyisipkan resistor uji $R_{\text{test}}$ besar (mis. $100\text{ k}\Omega$–$1\text{ M}\Omega$ untuk BJT) lalu membaca lonjakan $\Delta V_O$; uji ayunan dengan beban $R_L = 10\text{ k}\Omega$ dan $2\text{ k}\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_B \approx \frac{|V_{O,\text{dengan } R_{\text{test}}} - V_{O,\text{awal}}|}{G_N \cdot R_{\text{test}}}$ (bila dipasang di IN+ dengan kapasitor pintas noise).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengukuran: (1) lakukan pemanasan 5 menit; (2) catat $V_O$ dasar ($R_{\text{test}}$ dihubung singkat); (3) lepas hubung singkat agar $R_{\text{test}}$ masuk seri di IN+; (4) hitung $\Delta V_O$; (5) bagi dengan $G_N \cdot R_{\text{test}}$; (6) bandingkan hasil dengan rentang Min/Max datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LM741 dengan penyangga ($G_N = 1$) dan $R_{\text{test}} = 1\text{ M}\Omega$ di IN+, jika keluaran bergeser $-80\text{ mV}$, maka $I_{B+} = 80\text{ mV}/1\text{ M}\Omega = 80\text{ nA}$ (sesuai tipikal datasheet). Untuk OP07E ($1{,}2\text{ nA}$), pergeseran $1{,}2\text{ mV}$ membutuhkan DMM resolusi $\le 0{,}1\text{ mV}$ atau penguatan $G_N = 10$. Latihan: Tentukan nilai $R_{\text{test}}$ yang cocok untuk mengukur $I_B$ TL081 ($\sim 50\text{ pA}$) dengan pergeseran terbaca minimal $5\text{ mV}$ pada $G_N = 10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian arus sub-pikoampere dengan <em>air-wiring</em> Teflon dan <em>electrometer</em>. (Sumber: ADI Tutorial MT-037/MT-042/MT-043 (2008); Zumbahlen (2008); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Menyatukan verifikasi eksperimental untuk Bab 7, Bab 9, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji $I_B$ dengan tangan menyentuh resistor $10\text{ M}\Omega$, sehingga arus tubuh dan induksi dengung $50\text{ Hz}$ merusak total pembacaan.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Pengukuran Parametrik AC: GBW, Slew Rate, dan FPBW</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode uji osiloskop untuk memverifikasi lebar pita sinyal kecil dan batas slew rate sinyal besar pada sampel LM741 dan TL081.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan sapuan frekuensi sinyal kecil untuk menemukan $f_{CL}$ ($-3\text{ dB}$) serta uji gelombang kotak sinyal besar untuk membaca $+\text{SR}$ dan $-\text{SR}$.</p>
  <h4>Poin bahasan</h4><p>Uji sapuan sinus amplitudo kecil ($V_o \le 0{,}2\text{ V}_{p-p}$) untuk menghindari pembatasan SR; uji <em>step</em> kotak amplitudo besar ($10\text{ V}_{p-p}$) pada penyangga/penguatan $A_v = +1$ atau $+2$; pembacaan $dV/dt$ dari layar antara $10\%\text{–}90\%$ atau $20\%\text{–}80\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SR} = \frac{0{,}8 \cdot V_{p-p}}{t_{10\text{-}90}}$ (untuk lereng ramp murni tanpa ringing).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji AC: (1) pastikan kabel koaksial pendek dan beban $R_L = 2\text{ k}\Omega$ atau $10\text{ k}\Omega$ terpasang; (2) mulai dari uji sinus kecil $1\text{ kHz}$ sebagai referensi $0\text{ dB}$; (3) naikkan frekuensi sampai $V_o$ turun menjadi $0{,}707\times$ referensi ($f_{CL}$); (4) ubah ke gelombang kotak $10\text{ V}_{p-p}$ ($1\text{ kHz}$), zoom tepi naik &amp; turun, ukur kemiringan linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji TL081 dengan gelombang kotak $10\text{ V}_{p-p}$ ($\pm 5\text{ V}$), jika rentang $10\%\text{–}90\%$ ($8\text{ V}$) ditempuh dalam $0{,}62\ \mu\text{s}$, maka $\text{SR} = 8\text{ V}/0{,}62\ \mu\text{s} = 12{,}9\text{ V}/\mu\text{s}$—sangat cocok dengan nilai tipikal datasheet TI ($13\text{ V}/\mu\text{s}$). Latihan: Sebutkan berapa lama waktu tempuh $10\%\text{–}90\%$ yang akan terbaca di osiloskop untuk pengujian yang sama menggunakan LM741 ($\text{SR} = 0{,}5\text{ V}/\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian menggunakan <em>Vector Network Analyzer</em> (VNA) di pita RF. (Sumber: ADI Tutorial MT-037/MT-042/MT-043 (2008); Zumbahlen (2008); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara langsung teori Bab 16 dan Bab 17 pada komponen fisik.</p>
  <h4>Kesalahan umum</h4><p>Melakukan sapuan sinus untuk mencari titik $-3\text{ dB}$ menggunakan amplitudo $10\text{ V}_p$, sehingga yang terukur justru titik jatuh FPBW akibat Slew Rate.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis Cepat Kegagalan Rangkaian Op-Amp di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa sistematis pemecahan masalah (<em>troubleshooting</em>) saat rangkaian op-amp nyata tidak bekerja seperti simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis empat gejala kegagalan paling sering: keluaran terkunci di rel catu, osilasi liar, offset DC besar, dan distorsi sinyal.</p>
  <h4>Poin bahasan</h4><p>Pohon diagnosis gejala → kemungkinan penyebab → tindakan uji (mis. keluaran mentok $+V_S$ → cek pin IN+/IN− terbalik, putus jalur umpan balik, atau $I_B$ tak punya jalan DC; osilasi → cek bypass $0{,}1\ \mu\text{F}$ dan $C_L$).</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah ukur tegangan simpul kritis: $V^+$, $V^-$, $V_{IN+}$, $V_{IN-}$, dan $V_O$ terhadap GND.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur troubleshooting: (1) ukur tegangan catu langsung di kaki 7 dan pin 4 IC; (2) ukur $|V_+ - V_-|$: jika $> 10\text{ mV}$, umpan balik tidak bekerja atau keluaran jenuh; (3) jika pakai osiloskop, periksa keluaran di mode AC-coupled rentang milivolt untuk memastikan tidak ada osilasi MHz tersembunyi yang menipu DMM!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: DMM membaca keluaran DC aneh $-2{,}3\text{ V}$ yang tak masuk akal pada penguat TL081; setelah diperiksa memakai osiloskop mode AC, ternyata op-amp sedang berosilasi sinus liar pada frekuensi $2{,}5\text{ MHz}$ dan terpotong asimetris di rel! Latihan: Susun 3 langkah verifikasi pertama jika keluaran penguat pembalik LM741 terkunci terus di $-13{,}5\text{ V}$ saat masukan dihubungkan ke GND.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan papan produksi massal menggunakan pencitraan termal IR otomatis. (Sumber: ADI Tutorial MT-037/MT-042/MT-043 (2008); Zumbahlen (2008); Jung (2005).)</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh konsep praktis Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan pembacaan DC multimeter saat menelusuri rangkaian op-amp, sehingga osilasi frekuensi tinggi sama sekali tidak terlihat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Metodologi Pemilihan Op-Amp dan Studi Kasus Anggaran Galat DC/AC Lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh buku ke dalam satu alur keputusan rekayasa pemilihan op-amp serta tiga studi kasus anggaran galat (error budget) ujung-ke-ujung yang dapat langsung diterapkan pembaca.</p>
  <details>
  <summary><h3>A. Pohon Keputusan Enam Langkah Pemilihan Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua kriteria—catu, $V_{ICM}/V_O$, DC ($V_{OS}, I_B, \text{CMRR}$), AC ($\text{GBW}, \text{SR}$), derau, dan biaya—menjadi alur seleksi berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur enam langkah sistematis untuk menyaring kandidat IC dari kebutuhan sistem nyata.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: Catu &amp; Rentang ($V_S, V_{ICM}, V_{O,\text{swing}}$); Langkah 2: Kecepatan ($\text{GBW}, \text{SR}, \text{FPBW}$); Langkah 3: Anggaran Galat DC ($V_{OS}, TCV_{OS}, I_B R_s, A_{OL}, \text{CMRR}, \text{PSRR}$); Langkah 4: Derau ($e_n, i_n R_s$); Langkah 5: Fitur &amp; Beban ($C_L$, <em>phase reversal</em>, $I_{SC}$, termal); Langkah 6: Biaya, paket, &amp; ketersediaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh kriteria diuji memakai nilai <strong>Min/Max</strong> datasheet pada rentang suhu kerja aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) tulis spesifikasi target dalam tabel angka; (2) eliminasi kandidat yang melanggar batas keras (catu, ayunan, GBW, SR); (3) hitung anggaran galat total kandidat tersisa; (4) pilih yang memenuhi spesifikasi dengan margin dan biaya paling wajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aplikasi sensor DC $1\text{ mV}$ berimpedansi $1\text{ k}\Omega$, Langkah 3 langsung menyingkirkan LM741 dan TL081 karena $V_{OS}$ mV menenggelamkan sinyal, mengarahkan ke OP07E (atau op-amp <em>auto-zero</em> modern bila butuh lebih presisi lagi). Latihan: Jalankan keenam langkah tersebut untuk memilih satu dari tiga IC acuan bagi penguat sinyal audio $20\text{ kHz}$, $V_{o,p} = 8\text{ V}$, $A_v = +10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan katalog ribuan IC pabrikan spesifik secara dinamis (prinsip umum berlaku untuk semua vendor). (Sumber: Franco (2015); TI SNOSC25D; TI SLOS081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis operasional dari seluruh Bab 1–20.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemilihan op-amp dari harga termurah atau kebiasaan lama di laboratorium tanpa terlebih dahulu memeriksa $V_S$, $V_{ICM}$, dan FPBW.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 1: Anggaran Galat DC Lengkap Penguat Sinyal DC Presisi (OP07E)</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan perhitungan anggaran galat DC total ujung-ke-ujung (worst-case dan RSS) pada penguat tak-pembalik $A_v = +100\text{ V/V}$ ($0^\circ\text{C}\text{–}70^\circ\text{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel anggaran galat DC lengkap yang menggabungkan $V_{OS}$, $TCV_{OS}$, $I_B$, $A_{OL}$, CMRR, dan PSRR.</p>
  <h4>Poin bahasan</h4><p>Kombinasi galat <em>referred-to-input</em> (RTI): $V_{OS}(25^\circ\text{C})$, drif suhu $\Delta T = 45^\circ\text{C}$, $I_B R_s$, $V_{CM}/\text{CMRR}$, $\Delta V_S/\text{PSRR}$, serta galat penguatan $A_{OL}$ dan rasio resistor.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{err,worst}} = \sum |e_k|$; $V_{\text{err,RSS}} = \sqrt{\sum e_k^2}$ (galat acak tak-berkorelasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur anggaran galat: (1) bawa semua sumber galat ke titik yang sama (RTI atau RTO); (2) gunakan nilai Min/Max datasheet OP07E (`VS = ±15 V`); (3) hitung jumlah absolut (jaminan penuh) dan RSS (estimasi realistis); (4) tampilkan sebagai persentase dari sinyal penuh skala ($V_{FS}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk OP07E pada $A_v = +100$, $R_s = 1\text{ k}\Omega$, $V_{in,\max} = 50\text{ mV}$, $\Delta T = 45^\circ\text{C}$, $\Delta V_S = 0{,}2\text{ V}$: $V_{OS} = 75\ \mu\text{V}$; drif $= 1{,}3\times 45 = 58{,}5\ \mu\text{V}$; $I_B R_s = 4\text{ nA}\times 1\text{ k}\Omega = 4\ \mu\text{V}$; CMRR ($106\text{ dB}$) $= 50\text{ mV}/2\times 10^5 = 0{,}25\ \mu\text{V}$; PSRR ($20\ \mu\text{V/V}$) $= 4\ \mu\text{V}$. Total RTI kasus terburuk $= 141{,}75\ \mu\text{V}$ ($0{,}28\%$ dari $50\text{ mV}$); RSS $= 95{,}3\ \mu\text{V}$ ($0{,}19\%$). Latihan: Tambahkan kontribusi penuaan 1 tahun ($1{,}5\times\sqrt{12}\ \mu\text{V}$) dan rasio resistor $0{,}1\%$ ke anggaran galat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan galat kalibrasi ADC pasca-penguat. (Sumber: Franco (2015); TI SNOSC25D; TI SLOS081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan rumus dari Bab 3.D, 5.B, 7.B, 8.A, 8.C, 9.D, 12.A, dan 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung galat hanya dari $V_{OS}$ pada $25^\circ\text{C}$ sambil mengabaikan drif suhu dan toleransi resistor yang sering mendominasi.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 2: Penguat Sinyal Impedansi Tinggi pada Suhu Menengah (TL081)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan analisis penguat penyangga dan penguat $A_v = +5$ untuk sensor pH/piezo berimpedansi tinggi ($R_s = 10\text{ M}\Omega$) menggunakan TL081 serta memantau efek suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kinerja TL081 terhadap sumber $10\text{ M}\Omega$ pada $25^\circ\text{C}$ dan $65^\circ\text{C}$ beserta batas bandwidth akibat $C_{in}$.</p>
  <h4>Poin bahasan</h4><p>Galat DC dari $V_{OS}$ vs $I_B(T) R_s$ pada dua titik suhu; pembatasan lebar pita pasif dari $R_s C_{in}$; alasan keunggulan TL081 atas LM741 dan OP07 pada suhu ruang serta batasannya di suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $R_s = 10\text{ M}\Omega$ dan $C_{in} = 5\text{ pF}$: $f_{p,\text{in}} = \frac{1}{2\pi R_s C_{in}} = 3{,}18\text{ kHz}$; kenaikan suhu $+40^\circ\text{C}$ mengalikan $I_B$ JFET dengan $2^4 = 16$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) bandingkan $V_{OS}$ vs $I_B(25^\circ\text{C}) R_s$; (2) hitung ulang $I_B(65^\circ\text{C}) R_s$ dengan hukum pelipatan dua per $10^\circ\text{C}$; (3) hitung kutub masukan $f_{p,\text{in}}$; (4) evaluasi perlindungan <em>phase reversal</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $25^\circ\text{C}$, bila $I_B = 50\text{ pA}$, maka $I_B R_s = 0{,}5\text{ mV}$ (jauh lebih kecil dari $V_{OS,\max} = 6\text{ mV}$). Pada $65^\circ\text{C}$ ($+40^\circ\text{C}$), $I_B$ naik $16\times$ menjadi $800\text{ pA}$, sehingga $I_B R_s$ melonjak menjadi $8\text{ mV}$ (melebihi $V_{OS,\max}$!). Latihan: Bandingkan galat $I_B R_s$ OP07E ($4\text{ nA}$) dan LM741 ($500\text{ nA}$) pada sensor $10\text{ M}\Omega$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguat <em>electrometer</em> femtoampere (mis. LMC6001) secara detail. (Sumber: Franco (2015); TI SNOSC25D; TI SLOS081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6.E, 9.C, 11.B, dan 19.C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa resistansi sumber $10\text{ M}\Omega$ membentuk filter lolos-rendah pasif di $3{,}18\text{ kHz}$ bersama kapasitansi masukan $5\text{ pF}$.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 3: Penguat Sinyal AC Lebar Pita &amp; Amplitudo Besar (Mengapa LM741 Gagal)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lewat perhitungan menyeluruh kapan LM741 gagal memenuhi target sinyal AC ($20\text{ kHz}$, $V_{o,p} = 10\text{ V}$, $A_v = +10$) dan bagaimana TL081 menyelesaikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji kelayakan AC lengkap mencakup $f_{CL}$, galat amplitudo, galat fasa, FPBW, dan arus beban keluaran.</p>
  <h4>Poin bahasan</h4><p>Perbandingan langsung LM741 vs TL081 pada $f = 20\text{ kHz}, V_{o,p} = 10\text{ V}, A_v = +10, R_L = 2\text{ k}\Omega$: pengecekan $f_{CL}$, $\text{GE}(20\text{ kHz})$, $\Delta \phi$, FPBW, dan $I_p = 5\text{ mA}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji lulus: $f_{\text{FPBW}} \ge f_{s,\max}$, $\text{GE}(f_{s,\max}) \le \text{target}$, dan $I_p \le I_{SC,\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi AC: (1) hitung FPBW untuk $V_{o,p} = 10\text{ V}$; (2) hitung $f_{CL} = \text{GBW}/G_N$; (3) hitung galat amplitudo dan fasa pada $20\text{ kHz}$; (4) cek ayunan $V_O$ dan disipasi daya pada $R_L = 2\text{ k}\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LM741 gagal telak pada FPBW ($7{,}96\text{ kHz} < 20\text{ kHz}$, distorsi segitiga!) dan fasa ($f_{CL} \approx 100\text{ kHz} \implies \Delta\phi = -11{,}3^\circ$). TL081 ($\text{GBW} = 3\text{ MHz}$, $\text{SR} = 13\text{ V}/\mu\text{s}$) memberikan $f_{\text{FPBW}} = 207\text{ kHz}$ (margin $> 10\times$), $f_{CL} = 300\text{ kHz}$, galat amplitudo hanya $-0{,}22\%$, dan $\Delta\phi = -3{,}8^\circ$. Latihan: Hitung pengurangan galat fasa bila penguatan $+10$ tersebut diubah menjadi kaskade dua tahap ($3{,}16 \times 3{,}16$) memakai TL081.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tahap penguat daya akhir untuk mengemudikan loudspeaker $8\ \Omega$ (Buku 11). (Sumber: Franco (2015); TI SNOSC25D; TI SLOS081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menutup demonstrasi perbandingan langsung antara LM741, TL081, dan OP07.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim TL081 pasti 'cukup presisi' untuk segala hal setelah melihatnya menang telak pada studi kasus AC ini—tanpa mengecek offset DC mV-nya.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Beralih dari Trio Klasik (LM741/TL081/OP07) ke Keluarga Modern</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta jalan realistis mengenai keterbatasan ketiga IC acuan klasik pada desain abad ke-21 dan mengarahkan pembaca ke kategori modern yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pemicu desain yang mengharuskan beralih ke op-amp <em>rail-to-rail</em>, <em>auto-zero/chopper</em>, atau <em>low-voltage CMOS</em>.</p>
  <h4>Poin bahasan</h4><p>Pemicu pindah: catu daya rendah ($+3{,}3\text{ V}$ atau $+5\text{ V}$ tunggal) → <em>rail-to-rail I/O</em> (RRIO) CMOS; offset $< 10\ \mu\text{V}$ tanpa trim → <em>auto-zero/chopper</em>; arus bias $< 1\text{ pA}$ → CMOS <em>electrometer</em>; beban $> 50\text{ mA}$ atau frekuensi $> 50\text{ MHz}$ → penguat daya/kecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemicu: $V_S < 7\text{ V}$, atau $V_{OS,\max} < 25\ \mu\text{V}$, atau $I_B < 1\text{ pA}$, atau $\text{GBW} > 10\text{ MHz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eskalasi: (1) jika trio klasik gagal pada batas keras catu/offset/kecepatan, tentukan <em>satu</em> kategori modern yang menjawab hambatan tersebut; (2) tetap gunakan metodologi pembacaan datasheet (Bab 19) dan anggaran galat (Bab 21.B–D) yang sama persis!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem IoT bertenaga baterai $+3{,}3\text{ V}$ tidak dapat memakai LM741, TL081, maupun OP07 karena tegangan catu terlalu rendah dan ketiganya bukan RRIO. Namun konsep <em>noise gain</em>, $V_{OS}$, $I_B$, CMRR, PSRR, GBW, SR, dan decoupling tetap berlaku $100\%$ pada op-amp RRIO modern. Latihan: Tentukan kategori op-amp modern yang paling tepat untuk (a) timbangan beban DC tanpa kalibrasi tahunan, (b) sensor gas elektrokimia $3\text{ V}$, dan (c) buffer video HD.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam lembar data ribuan seri op-amp RRIO/auto-zero spesifik. (Sumber: Franco (2015); TI SNOSC25D; TI SLOS081; ADI OP07 Rev. G.)</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup yang jujur sekaligus jembatan menuju buku lanjutan di rumpun Elektronika Analog dan Penguat (Buku 10–16).</p>
  <h4>Kesalahan umum</h4><p>Beranggapan pengetahuan yang dipelajari dari LM741, TL081, dan OP07 sudah usang; padahal metode analisis non-idealitas dan pembacaan datasheet-nya tetap berlaku universal pada seluruh generasi op-amp.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Kunci &amp; Sumber Datasheet Primer</h2></summary>
<p><strong>Catatan:</strong> Seluruh parameter komponen, persamaan, dan pedoman desain dalam blueprint ini merujuk langsung pada datasheet resmi pabrikan dan buku teks standar industri berikut:</p>
<ul>
<li>Texas Instruments (2015). <em>LM741 Operational Amplifier Datasheet</em> (Rev. D, <code>SNOSC25D</code>). <a href="https://www.ti.com/lit/ds/symlink/lm741.pdf">https://www.ti.com/lit/ds/symlink/lm741.pdf</a></li>
<li>Texas Instruments. <em>TL08xx FET-Input Operational Amplifiers Datasheet</em> (<code>SLOS081</code> &amp; halaman produk <code>TL081</code>). <a href="https://www.ti.com/product/TL081">https://www.ti.com/product/TL081</a></li>
<li>STMicroelectronics. <em>TL081, TL081A, TL081B General Purpose JFET Single Operational Amplifiers Datasheet</em>. <a href="https://www.st.com/resource/en/datasheet/tl081.pdf">https://www.st.com/resource/en/datasheet/tl081.pdf</a></li>
<li>Analog Devices (Rev. G). <em>OP07 Ultralow Offset Voltage Operational Amplifier Data Sheet</em>. <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/op07.pdf">https://www.analog.com/media/en/technical-documentation/data-sheets/op07.pdf</a></li>
<li>Franco, S. (2015). <em>Design with Operational Amplifiers and Analog Integrated Circuits</em> (4th ed.). McGraw-Hill Education. ISBN: 978-0-07-802816-8.</li>
<li>Sedra, A. S., Smith, K. C., Chan Carusone, T., &amp; Gaudet, V. (2020). <em>Microelectronic Circuits</em> (8th ed.). Oxford University Press. ISBN: 978-0-19-085346-4.</li>
<li>Carter, B., &amp; Brown, T. R. (2016). <em>Handbook of Operational Amplifier Applications</em> (Rev. B, Application Report <code>SBOA092B</code>). Texas Instruments. <a href="https://www.ti.com/lit/an/sboa092b/sboa092b.pdf">https://www.ti.com/lit/an/sboa092b/sboa092b.pdf</a></li>
<li>Jung, W. (Ed.). (2005). <em>Op Amp Applications Handbook</em>. Elsevier/Newnes. ISBN: 978-0-7506-7844-5.</li>
<li>Zumbahlen, H. (2008). <em>Linear Circuit Design Handbook</em>. Elsevier/Newnes. ISBN: 978-0-7506-8703-4.</li>
<li>Analog Devices (2008). <em>Tutorial MT-037: Op Amp Input Offset Voltage</em>.</li>
<li>Analog Devices (2008). <em>Tutorial MT-042: Op Amp Common-Mode Rejection Ratio (CMRR)</em>.</li>
<li>Analog Devices (2008). <em>Tutorial MT-043: Op Amp Power Supply Rejection Ratio (PSRR) and Supply Voltages</em>. <a href="https://www.analog.com/MT-043">https://www.analog.com/MT-043</a></li>
</ul>
</details>

