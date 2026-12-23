<h1>Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h1>

<p><strong>Identitas Buku:</strong> 02. TEKNIK MESIN / 02. Kontrol Mekatronika dan Robotika / Sensor dan Aktuator / Buku 43</p>

<h2>Daftar Bab Buku 43</h2>

<p><strong>Batas Cakupan:</strong> Sensor kedekatan (proximity): induktif (target logam), kapasitif (target non-logam dan cairan), magnetik (reed switch, sensor efek Hall), ultrasonik switch, fotoelektrik (through-beam, retro-reflective, diffuse — termasuk background suppression); istilah sensing distance ($S_n, S_r, S_u, S_a$), histeresis, frekuensi switching; output NPN/PNP dan NO/NC; wiring 2-, 3-, dan 4-kawat; pemilihan terhadap target, lingkungan, dan kecepatan; debounce dan proteksi noise. Sensor jarak dan proximity dalam persepsi robot dibahas di Buku 32 (Kontrol Mekatronika dan Robotika); di sini dibahas jenis, output, dan pemasangannya. TIDAK membahas desain osilator/TX-RX di tingkat elektronik (cabang Elektronika).</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> IEC 60947-5-2:2019 (Ed. 4.0; EN IEC 60947-5-2:2020). <em>Low-voltage switchgear and controlgear – Part 5-2: Control circuit devices and switching elements – Proximity switches</em>. IEC, Geneva. (Definisi $S_n, S_r, S_u, S_a$, histeresis, frekuensi switching, tipe D BGS, Annex F).</li>
  <li><strong>[S2]</strong> Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (5th ed.). Springer. (ISBN 978-3-319-19303-8; prinsip fisika sensor induktif, kapasitif, Hall, ultrasonik, dan optik).</li>
  <li><strong>[S3]</strong> Bolton, W. (2015). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (6th ed.). Pearson. (ISBN 978-1-292-07668-3; sensor, pengkondisian sinyal, antarmuka sakelar, dan PLC).</li>
  <li><strong>[S4]</strong> Accent Sensors Technical Reference. <em>Inductive Proximity Sensor Reduction Factors</em>. (Faktor reduksi material baja tahan karat austenitik, kuningan, aluminium, dan tembaga terhadap baja karbon St37).</li>
  <li><strong>[S5]</strong> SICK AG. <em>IME18-08NPSZC0S Inductive Proximity Sensor Datasheet</em>. (Spesifikasi jarak nominal $S_n = 8\,\text{mm}$, jarak aman $S_a = 0{,}81 S_n$, keluaran PNP NO, konektor M12, dan kelas proteksi IP67).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Fungsi Proximity Switch dalam Otomasi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran sensor kedekatan tanpa kontak sebagai mata diskret mesin industri, membedakannya dari sakelar batas mekanis, serta menetapkan klasifikasi menurut standar IEC 60947-5-2:2019.</p>

  <details>
  <summary><h3>A. Sensor Tanpa Kontak vs Sakelar Batas Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan mekanis, kecepatan respons, dan batas pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan kapan proximity switch menggantikan limit switch mekanis dan menghitung estimasi umur operasi siklik.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan tanpa keausan kontak, ketahanan terhadap debu/percikan oli, tidak ada <em>contact bounce</em> mekanis, namun membutuhkan catu daya aktif dan proteksi ESD/EMC. Rujukan inti: [S1] (Sec. 3–5), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Umur mekanis $N_{\text{mek}}$, frekuensi siklus $f_c$ (siklus/jam), arus bocor <em>off-state</em> $I_r$ (mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{\text{umur}} = \frac{N_{\text{mek}}}{f_c \cdot H_{\text{op}}}$ (jam operasi atau tahun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah stasiun pencetak beroperasi $1200$ siklus/jam selama $16$ jam/hari ($300$ hari/tahun). Jika limit switch berumur $5\times 10^6$ siklus → hasil: $T_{\text{umur}} = 5\times 10^6 / (1200\cdot 4800) \approx 0{,}87$ tahun (kurang dari setahun), sehingga wajib diganti proximity switch.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan rangkaian sakelar pengaman <em>interlock</em> kategori SIL/PL penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar klasifikasi IEC 60947-5-2 pada subbab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proximity switch bebas biaya pemeliharaan tanpa memeriksa torsi pengencangan dudukan dan kebersihan permukaan sensor.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi Sensor Kedekatan Menurut IEC 60947-5-2:2019</h3></summary>
  <p><strong>Catatan:</strong> Mengenali empat keluarga utama berdasarkan prinsip fisik deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan tipe deteksi (induktif, kapasitif, magnetik, ultrasonik, dan fotoelektrik) terhadap target material yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Taksonomi IEC 60947-5-2 edisi 4.0 (2019): tipe A (induktif), tipe C (kapasitif), tipe D (fotoelektrik termasuk <em>background suppression</em>), dan tipe U (ultrasonik). Rujukan inti: [S1] (Sec. 3–5), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode klasifikasi IEC 60947-5-2, tegangan kerja nominal $U_e$ (umumnya $10\text{–}30\,\text{V DC}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih cepat: logam $\to$ induktif; non-logam/cairan $\to$ kapasitif; jarak jauh/transparan $\to$ fotoelektrik atau ultrasonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lini kemasan memiliki botol kaca bening berisi air, tutup kaleng baja, dan kardus cokelat ($200\,\text{mm}$). → hasil: tutup kaleng memakai induktif (tipe A), air dalam botol memakai kapasitif (tipe C), kardus memakai fotoelektrik (tipe D).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya klasifikasi tingkat pengguna sistem; tidak membahas detail pengujian EMC laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan mendalam masing-masing keluarga di Bab 2–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sensor induktif untuk mendeteksi botol plastik atau kardus hanya karena harganya paling ekonomis.</p>
  </details>

  <details>
  <summary><h3>C. Besaran Jarak Deteksi Standar: Sn, Sr, Su, dan Sa</h3></summary>
  <p><strong>Catatan:</strong> Membedakan empat definisi jarak operasi agar pemasangan tidak meleset di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak kerja aman $S_a$ dari jarak nominal katalog $S_n$.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan antara <em>rated operating distance</em> $S_n$, <em>effective</em> $S_r$ ($0{,}9S_n\text{–}1{,}1S_n$ pada $23^\circ\text{C}$), <em>usable</em> $S_u$ ($0{,}81S_n\text{–}1{,}21S_n$ lintas suhu), dan <em>assured operating distance</em> $S_a$ ($0\text{–}0{,}81S_n$). Rujukan inti: [S1] (Sec. 3–5), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak nominal $S_n$ (mm), jarak kerja terjamin $S_a$ (mm), batas atas $S_{a,\max} = 0{,}81\,S_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_a = 0{,}81 \, S_n$ (target standar baja lunak St37/Fe360 pada suhu dan tegangan izin penuh).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor induktif M18 katalog memiliki $S_n = 8\,\text{mm}$. Hitung batas jarak pemasangan terjamin $S_a$ untuk baja lunak → hasil: $S_a = 0{,}81\times 8 = 6{,}48\,\text{mm}$ (celah kerja mekanis wajib $\le 6{,}4\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk target standar persegi dengan sisi $\max(3S_n, D_{\text{sensor}})$ dan tebal $\ge 1\,\text{mm}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar faktor reduksi material pada Bab 2.B dan toleransi mekanis di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel celah mekanis tepat di angka $S_n$ katalog sehingga sensor gagal mendeteksi saat suhu ruang naik atau tegangan turun.</p>
  </details>

  <details>
  <summary><h3>D. Histeresis dan Zona Pergantian (Differential Travel)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sinyal bergetar (chattering) ketika target bergerak lambat di tepi jarak deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung titik <em>release</em> dari titik <em>operate</em> menggunakan persentase histeresis $H$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan jarak saat keluaran menyala (<em>operate point</em> $S_{\text{on}}$) dan mati (<em>release point</em> $S_{\text{off}}$); standar IEC membatasi histeresis umumnya $1\%\text{–}20\%$ dari $S_r$. Rujukan inti: [S1] (Sec. 3–5), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Histeresis $H = \frac{S_{\text{off}} - S_{\text{on}}}{S_r} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_{\text{off}} = S_{\text{on}} + \frac{H}{100} S_r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor memiliki $S_r = 10\,\text{mm}$, $S_{\text{on}} = 9{,}0\,\text{mm}$, dan histeresis $H = 10\%$ → hasil: $S_{\text{off}} = 9{,}0 + 0{,}10(10) = 10{,}0\,\text{mm}$ (zona tenang $1{,}0\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma hysteresis perangkat lunak di dalam PLC (dibahas ringkas di Bab 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kestabilan keluaran saat terjadi getaran meja mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sensor akan menyala dan mati pada titik milimeter yang identik sehingga lupa memperhitungkan ruang gerak bebas.</p>
  </details>

  <details>
  <summary><h3>E. Batas Cakupan terhadap Buku Persepsi Robot dan Elektronika</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas agar pembaca tahu rujukan untuk topik lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan cakupan praktis pemilihan/wiring buku ini dari teori persepsi robot (Buku 32) dan desain rangkaian TX/RX elektronik.</p>
  <h4>Poin bahasan</h4>
  <p>Buku ini berfokus pada karakteristik aplikasi, jarak deteksi, output NPN/PNP, wiring, dan proteksi noise; algoritma SLAM/sensor fusion ada di Buku 32; desain osilator Colpitts/photodiode TIA berada di cabang Elektronika. Rujukan inti: [S1] (Sec. 3–5), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas sistem: terminal keluaran sensor ke modul input digital PLC/kontroler $24\,\text{V DC}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh verifikasi batas: arus beban $I_L = 24\,\text{V} / 2{,}4\,\text{k}\Omega = 10\,\text{mA}$ (batas antarmuka PLC masuk cakupan Buku 43; penguat transimpedansi internal berada di luar cakupan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga keputusan teknis—(a) memilih faktor reduksi aluminium, (b) memilih sensor LiDAR untuk pemetaan ruang robot, (c) menghitung frekuensi osilator LC internal → hasil: (a) Buku 43, (b) Buku 32, (c) cabang Elektronika.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan global lintas cabang dan rumpun.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup peta awal sebelum masuk ke prinsip kerja induktif di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari skematik internal IC ASIC sensor di dalam buku instalasi dan aplikasi industri ini.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan Sensor 24 V DC vs 100–240 V AC pada Panel Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memilih tegangan catu sensor berdasarkan jenis kontroler di panel pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan keunggulan keamanan tegangan rendah DC ($24\,\text{V DC}$) terhadap kompatibilitas langsung AC ($230\,\text{V AC}$) pada mesin lama.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor $24\,\text{V DC}$ adalah standar PLC modern karena aman disentuh, kecepatan switching tinggi ($500\text{–}5000\,\text{Hz}$), dan kebal bahaya sengatan listrik; sensor AC dipakai bila langsung menggerakkan kontaktor tanpa catu DC tambahan ($f_{\max} \le 25\,\text{Hz}$). Rujukan inti: [S1] (Sec. 3–5), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan kerja $U_e$: $10\text{–}30\,\text{V DC}$ (SELV/PELV) vs $90\text{–}250\,\text{V AC}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya beban contoh: $P_{\text{DC}} = 24\,\text{V} \times 0{,}01\,\text{A} = 0{,}24\,\text{W}$ (aman kelas SELV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin baru memakai PLC $24\,\text{V DC}$ dan memerlukan deteksi poros $200\,\text{Hz}$ → hasil: wajib <strong>sensor $24\,\text{V DC}$</strong> (tipe AC hanya mampu $\le 25\,\text{Hz}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian arus bocor sensor 2-kawat AC/DC dibahas pada Bab 9.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup peta awal Bab 1 sebelum masuk ke prinsip induktif Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor $24\,\text{V DC}$ langsung ke terminal $220\,\text{V AC}$ panel hingga meledak seketika.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Proximity Switch Induktif untuk Target Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip arus eddy pada deteksi logam, faktor reduksi material, pemasangan flush vs non-flush, dan batas jarak bebas antar-sensor.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Medan Magnet Frekuensi Tinggi dan Arus Eddy</h3></summary>
  <p><strong>Catatan:</strong> Memahami interaksi fisik kumparan sensor dengan permukaan logam tanpa menurunkan rangkaian osilator penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa target logam menyerap energi medan magnet dan menurunkan amplitudo osilasi sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Kumparan inti ferit memancarkan medan magnet bolak-balik ratusan kHz; target konduktif membangkitkan arus eddy yang menimbulkan rugi daya dan meredam osilasi sehingga rangkaian pemicu (<em>trigger</em>) mengubah status keluaran. Rujukan inti: [S1] (Sec. 4–5), [S2] (Bab 8), [S4], [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi osilasi nominal $f_{\text{osc}}$ (kHz), permeabilitas relatif $\mu_r$, konduktivitas listrik $\sigma$ (S/m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman kulit (<em>skin depth</em>) $\delta = \frac{1}{\sqrt{\pi f_{\text{osc}} \mu_0 \mu_r \sigma}}$ (mm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aluminium ($\sigma = 3{,}5\times 10^7\,\text{S/m}, \mu_r=1$) pada $f_{\text{osc}} = 500\,\text{kHz}$ → hasil: $\delta = 1/\sqrt{\pi(5\times 10^5)(4\pi\times 10^{-7})(3{,}5\times 10^7)} \approx 0{,}12\,\text{mm}$ (arus eddy terkonsentrasi di lapisan tipis permukaan).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika interaksi target; desain osilator elektronik internal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan munculnya faktor reduksi material di subbab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya logam feromagnetik yang terdeteksi sensor induktif, padahal tembaga dan aluminium tetap terdeteksi meski jaraknya lebih pendek.</p>
  </details>

  <details>
  <summary><h3>B. Faktor Reduksi Material: Baja, Stainless, Kuningan, Aluminium, dan Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan jarak deteksi efektif untuk logam non-feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak kerja aman terjamin $S_{a,\text{eff}}$ menggunakan tabel faktor reduksi $k_{\text{mat}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai tipikal: baja lunak St37 ($k=1{,}0$), <em>stainless</em> feritik 430 ($0{,}85\text{–}0{,}95$), <em>stainless</em> austenitik 304/316 ($0{,}70\text{–}0{,}85$), kuningan ($0{,}40\text{–}0{,}50$), aluminium ($0{,}35\text{–}0{,}45$), dan tembaga ($0{,}25\text{–}0{,}40$). Rujukan inti: [S1] (Sec. 4–5), [S2] (Bab 8), [S4], [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor reduksi material $k_{\text{mat}}$, jarak terjamin efektif $S_{a,\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_{a,\text{eff}} = 0{,}81 \, S_n \, k_{\text{mat}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor induktif M18 ($S_n = 8\,\text{mm}$) mendeteksi pelat aluminium ($k_{\text{mat}} = 0{,}40$) → hasil: $S_{a,\text{eff}} = 0{,}81\times 8\times 0{,}40 = 2{,}59\,\text{mm}$ (jauh di bawah angka katalog $8\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sensor tipe <em>Factor 1</em> (dua/tiga kumparan khusus) memberi $k_{\text{mat}}\approx 1{,}0$ tetapi tetap harus diverifikasi pada datasheet produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perhitungan wajib pada desain dudukan mekanis Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel celah deteksi aluminium sebesar $5\,\text{mm}$ pada sensor $S_n=8\,\text{mm}$ sehingga sensor mati total saat produksi.</p>
  </details>

  <details>
  <summary><h3>C. Pemasangan Flush (Shielded) vs Non-Flush (Unshielded)</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe rumah berulir agar sensor tidak terpicu oleh logam dudukan sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jarak bebas logam di samping (<em>clear zone</em>) dan memilih tipe flush atau non-flush.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor <em>flush</em> dapat ditanam rata di dalam blok logam karena medan sampingnya terlindung cincin logam; sensor <em>non-flush</em> memiliki jarak deteksi sekitar $1{,}5\text{–}2\times$ lebih jauh tetapi memerlukan zona bebas logam di sekeliling ujung aktif. Rujukan inti: [S1] (Sec. 4–5), [S2] (Bab 8), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter sensor $d$ (mm), jarak bebas samping minimum (umumnya $3d$ atau sesuai datasheet untuk non-flush).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemasangan tipikal non-flush: ruang bebas samping $\ge d\text{–}2d$ dan tinggi tonjolan ujung bebas $\ge 2S_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor M12 non-flush ($d=12\,\text{mm}, S_n=4\,\text{mm}$) dipasang pada pelat baja → hasil: tonjolan ujung aktif minimal $8\,\text{mm}$ di atas pelat dan diameter lubang bebas minimal $24\text{–}36\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka pasti <em>free zone</em> mengikuti datasheet pabrikan (SICK/Omron/Pepperl+Fuchs).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pencegahan interferensi antar-sensor di subbab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor non-flush rata di lubang logam sehingga sensor terus menyala permanen (<em>locked ON</em>).</p>
  </details>

  <details>
  <summary><h3>D. Jarak Pemasangan Minimum Antar-Sensor (Mutual Interference)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah dua sensor induktif berdekatan saling mengganggu medan magnetnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan jarak minimum pemasangan berdampingan atau berhadapan sesuai diameter $d$.</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan berdampingan (<em>side-by-side</em>) dan berhadapan (<em>face-to-face</em>) tanpa frekuensi osilasi berbeda dapat memicu denyut palsu; panduan umum memerlukan jarak $\ge 2d$ (flush) hingga $\ge 6d$ (non-flush). Rujukan inti: [S1] (Sec. 4–5), [S2] (Bab 8), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antar-sumbu $A$ (mm), jarak muka ke muka $B$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tipe flush standar: $A \ge 2d$, $B \ge 6 S_n$ (verifikasi datasheet pabrikan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua sensor M18 flush ($d=18\,\text{mm}, S_n=5\,\text{mm}$) dipasang berdampingan → hasil: jarak antar-sumbu minimum $A \ge 36\,\text{mm}$; bila dipasang berhadapan, $B \ge 30\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinkronisasi frekuensi sensor multipel khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan instalasi fisik Bab 11 dengan diagnosis noise Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk deretan sensor M12 jarak $15\,\text{mm}$ berdampingan untuk deteksi posisi rapat tanpa memilih tipe tahan interferensi.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh Ketebalan Target, Foil Tipis, dan Ukuran Geometri</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan target logam sangat tipis justru memberi jarak deteksi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi apakah ukuran pelat target memenuhi ukuran target standar IEC.</p>
  <h4>Poin bahasan</h4>
  <p>Target lebih kecil dari ukuran standar mengurangi jarak deteksi efektif; sebaliknya, foil aluminium sangat tipis dapat menghasilkan jarak sedikit lebih jauh akibat jalur arus eddy resistif. Rujukan inti: [S1] (Sec. 4–5), [S2] (Bab 8), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran target standar $L_{\text{std}} = \max(3S_n, d)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sensor M18 ($d=18\,\text{mm}$) dengan $S_n=8\,\text{mm}$ → $L_{\text{std}} = \max(24, 18) = 24\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika target yang lewat hanyalah ujung baut M6 ($10\,\text{mm}$) di depan sensor M18 ($L_{\text{std}}=24\,\text{mm}$) → hasil: jarak efektif turun drastis dan harus diuji langsung di bawah $S_{a,\text{eff}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada prosedur uji standar IEC 60947-5-2.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2.B dan menyiapkan pembahasan kapasitif di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jarak katalog tetap berlaku ketika target hanya berupa kawat tipis atau tepi pelat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Proximity Switch Kapasitif untuk Target Non-Logam dan Cairan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perubahan kapasitansi akibat konstanta dielektrik target, sensitivitas terhadap debu/kelembapan, dan teknik deteksi ketinggian cairan menembus dinding wadah.</p>

  <details>
  <summary><h3>A. Prinsip Medan Listrik dan Konstanta Dielektrik Relatif</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana target padat maupun cair mengubah kapasitansi elektroda sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurutkan kepekaan deteksi beberapa material berdasarkan permitivitas relatif $\varepsilon_r$.</p>
  <h4>Poin bahasan</h4>
  <p>Elektroda aktif membentuk kapasitor terhadap tanah/elektroda referensi; masuknya material ber-$\varepsilon_r \gt  1$ menaikkan kapasitansi $C$ dan memicu osilator keluaran. Rujukan inti: [S1] (Sec. 4.2, tipe C), [S2] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta dielektrik relatif $\varepsilon_r$: udara ($1{,}0$), plastik PE/PP ($2{,}2\text{–}2{,}4$), kayu kering ($2{,}5\text{–}4$), kaca ($4\text{–}7$), air ($\approx 80$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$C = \varepsilon_0 \varepsilon_r \frac{A}{d_g}$ (pendekatan pelat sejajar kualitatif untuk melihat ketergantungan pada $\varepsilon_r$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan perubahan kapasitansi relatif saat celah sensor terisi udara ($\varepsilon_r=1$), plastik PP ($\varepsilon_r=2{,}3$), dan air ($\varepsilon_r=80$) → hasil: air menghasilkan respons paling kuat sehingga terdeteksi pada jarak hampir penuh $S_n$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan analisis medan elektrostatis 3D elemen hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi faktor koreksi material pada subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel sensor kapasitif dengan air lalu memakainya langsung untuk pelet plastik kering tanpa penyetelan ulang.</p>
  </details>

  <details>
  <summary><h3>B. Faktor Koreksi Dielektrik untuk Jarak Deteksi Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan jarak kerja pada target ber-$\varepsilon_r$ rendah seperti plastik dan serbuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan jarak deteksi efektif material non-logam menggunakan kurva koreksi pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai koreksi tipikal terhadap target logam/air ($k=1{,}0$): kaca/keramik ($0{,}5\text{–}0{,}7$), kayu kering ($0{,}4\text{–}0{,}6$), PVC/karton ($0{,}3\text{–}0{,}5$), PE/PP ($0{,}2\text{–}0{,}35$). Rujukan inti: [S1] (Sec. 4.2, tipe C), [S2] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor koreksi kapasitif $k_C$, jarak efektif $S_{\text{eff}} = S_n \cdot k_C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_{a,\text{eff}} \approx 0{,}81 \, S_n \, k_C$ (untuk kepastian desain awal sebelum uji lapangan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor kapasitif M30 ($S_n = 15\,\text{mm}$) mendeteksi dinding tangki PVC ($k_C = 0{,}4$) → hasil: $S_{a,\text{eff}} \approx 0{,}81\times 15\times 0{,}4 = 4{,}86\,\text{mm}$ (wajib dikonfirmasi uji sampel).</p>
  <h4>Batas Cakupan</h4>
  <p>Kandungan air/kelembapan sangat memengaruhi nilai $\varepsilon_r$ bahan organik.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel dengan faktor reduksi induktif di Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua plastik memiliki jarak deteksi identik tanpa membedakan PVC, akrilik, dan polipropilen.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi Level Cairan Menembus Dinding Tangki Non-Logam</h3></summary>
  <p><strong>Catatan:</strong> Menyetel potensiometer sensitivitas agar dinding wadah diabaikan tetapi cairan terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur kalibrasi dua langkah (tangki kosong vs tangki terisi).</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip 'menembus' dinding kaca atau plastik tipis ($\varepsilon_r \approx 2\text{–}7$) dengan menurunkan sensitivitas tepat di bawah ambang dinding kosong sehingga hanya kenaikan drastis dari cairan ($\varepsilon_r \approx 80$) yang memicu output. Rujukan inti: [S1] (Sec. 4.2, tipe C), [S2] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal dinding $t_w$ (mm), syarat perbandingan $\varepsilon_{\text{cairan}} \gg \varepsilon_{\text{dinding}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang kalibrasi: $S_{\text{dinding}} \lt S_{\text{set}} \lt S_{\text{dinding+cairan}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah botol plastik PP ($t_w = 2\,\text{mm}, \varepsilon_r=2{,}3$) diisi air ($\varepsilon_r=80$). Kalibrasi dilakukan menempel di dinding kosong (LED mati), lalu diisi air (LED menyala) → hasil: rasio dielektrik $80/2{,}3 \approx 35\times$ menjamin margin pemisahan lebar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak bekerja melalui dinding tangki logam karena logam memblokir medan listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan gangguan lapisan residu pada subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendeteksi tinggi air di dalam pipa baja tahan karat dengan sensor kapasitif luar.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Kelembapan, Debu Menumpuk, dan Lapisan Residu</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi pemicuan palsu akibat kondensasi atau sisa tepung pada muka sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor ber-kompensasi lapisan (<em>film-compensation</em>) atau menyesuaikan jadwal pembersihan.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa debu basah dan embun air memiliki $\varepsilon_r$ tinggi dan dapat mengunci keluaran ON; cara menggunakan pelindung udara tekan atau orientasi pemasangan miring agar tetesan jatuh. Rujukan inti: [S1] (Sec. 4.2, tipe C), [S2] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelembapan relatif RH (%), batas suhu operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $\Delta C_{\text{residu}} \gt \Delta C_{\text{trigger}}$, sensor mengalami <em>false ON</em> permanen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada silo tepung basah, penumpukan lapisan setebal $3\,\text{mm}$ menyebabkan <em>false ON</em> → hasil: kurangi sensitivitas $15\%\text{–}25\%$, miringkan sensor $15^\circ$, atau beralih ke sensor ultrasonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek praktis lapangan; bukan pengujian standar IP69K penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan strategi pemilihan lingkungan di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel potensiometer ke kepekaan maksimum di lingkungan lembap dengan harapan jarak deteksi lebih panjang.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi Potensiometer, LED Status, dan Pemeliharaan Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan SOP kalibrasi yang dapat diulang operator pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun daftar periksa kalibrasi aman saat terjadi pergantian jenis material target.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan putar sekrup multiturn potensiometer (umumnya 15–20 putaran), fungsi LED kuning (status output) dan LED hijau (power), serta dokumentasi titik setel. Rujukan inti: [S1] (Sec. 4.2, tipe C), [S2] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah putaran potensiometer, torsi obeng kalibrasi rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur margin: hitung putaran antara titik <em>ON tanpa target</em> ($N_{\max}$) dan <em>OFF dengan target</em> ($N_{\min}$), lalu setel di titik tengah $N_{\text{set}} = \frac{N_{\max}+N_{\min}}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pergantian kemasan, LED mati pada putaran $4$ (ada target) dan menyala pada putaran $10$ (tanpa target) → hasil: titik tengah aman berada di putaran ke-$7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sensor kapasitif standar berpotensiometer mekanis; versi <em>teach-in</em> digital mengikuti tombol manual pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan kapasitif sebelum masuk ke magnetik dan ultrasonik (Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memutar potensiometer melebihi batas mekanis hingga merusak sekrup penyetel di dalamnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sensor Kedekatan Magnetik (Reed Switch, Hall) dan Ultrasonik Switch</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi keluarga sensor non-optik untuk aplikasi silinder pneumatik, target berkecepatan tinggi, serta benda padat/cair tanpa memandang warna atau transparansi.</p>

  <details>
  <summary><h3>A. Reed Switch pada Silinder Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Memahami kerja sakelar kontak magnetis sederhana untuk deteksi posisi piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kelebihan (2-kawat tanpa daya bantu) dan keterbatasan (keausan kontak, sensitif getaran) dari reed switch.</p>
  <h4>Poin bahasan</h4>
  <p>Dua bilah feromagnetik tertutup rapat dalam tabung kaca vakum/gas inert yang menempel saat magnet permanen piston melintas; tidak mengenal polaritas DC namun rentan <em>chattering</em> bila kena kejut berat. Rujukan inti: [S2] (Bab 8–9), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan aktivasi magnetik (mT atau Gauss), waktu respons ($\approx 1\,\text{ms}$), arus switching maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan proteksi beban induktif: pasang dioda <em>flyback</em> untuk DC atau rangkaian <em>snubber</em> RC untuk AC agar kontak tidak melengkung (arcing).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah reed switch menggerakkan relay $24\,\text{V DC}$ berarus $40\,\text{mA}$ pada $2\,\text{Hz}$ → hasil: pasang dioda 1N4007 paralel kumparan relay untuk membuang tegangan lonjakan balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aplikasi posisi silinder dan pintu; bukan relay daya tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan sensor Hall <em>solid-state</em> pada subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan reed switch langsung ke beban lampu pijar atau solenoid besar tanpa relay bantu sehingga kontak terbakar.</p>
  </details>

  <details>
  <summary><h3>B. Sensor Efek Hall Solid-State untuk Kecepatan dan Posisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sensor Hall digital (unipolar/latching) dari reed switch mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor Hall untuk lingkungan bergetar tinggi dan frekuensi putar cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Efek Hall menghasilkan tegangan proporsional terhadap $B$ dan arus bias; tipe <em>unipolar</em> aktif saat kutub selatan mendekat, tipe <em>bipolar latching</em> cocok untuk encoder roda magnet multipel. Rujukan inti: [S2] (Bab 8–9), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan Hall $V_H = \frac{I B}{n q t}$, kerapatan fluks aktivasi $B_{\text{op}}$ dan pelepasan $B_{\text{rp}}$ (mT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Histeresis magnetik: $B_{\text{hys}} = B_{\text{op}} - B_{\text{rp}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor Hall aktif pada $B_{\text{op}} = 4{,}5\,\text{mT}$ dan mati pada $B_{\text{rp}} = 3{,}0\,\text{mT}$ → hasil: $B_{\text{hys}} = 1{,}5\,\text{mT}$ sehingga kebal terhadap getaran poros kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keluaran sakelar digital, bukan sensor arus Hall analog presisi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sensor silinder pneumatik dan tachometer mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang magnet permanen terbalik kutub pada sensor Hall unipolar sehingga keluaran tidak pernah berubah.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip Time-of-Flight pada Ultrasonik Switch</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak pantul gelombang bunyi frekuensi tinggi tanpa terpengaruh warna target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak target $d$ dari waktu tempuh pulsa gema $t$ dan kecepatan suara $c$.</p>
  <h4>Poin bahasan</h4>
  <p>Transduser piezoelektrik memancarkan pulsa $40\text{–}400\,\text{kHz}$ dan menangkap pantulannya; keunggulan mutlak untuk mendeteksi cairan bening, kaca transparan, atau objek gelap pekat. Rujukan inti: [S2] (Bab 8–9), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan suara $c \approx 331{,}3 + 0{,}606\,T(^\circ\text{C})$ (m/s), waktu tempuh bolak-balik $t$ (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$d = \frac{c \, t}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu ruang $T = 25^\circ\text{C}$ ($c \approx 346{,}5\,\text{m/s}$), gema diterima setelah $t = 2{,}0\,\text{ms}$ → hasil: $d = (346{,}5\times 0{,}002)/2 = 0{,}3465\,\text{m}$ ($346{,}5\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya keluaran sakelar diskret (batas jendela ON/OFF), bukan sensor jarak analog presisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan batasan <em>blind zone</em> di subbab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor pembagi $2$ pada rumus $d = ct/2$ sehingga jarak terhitung menjadi dua kali lebih jauh.</p>
  </details>

  <details>
  <summary><h3>D. Zona Buta (Blind Zone), Sudut Kerucut, dan Gangguan Angin</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kegagalan baca akibat pantulan dekat dan permukaan lunak miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jarak aman pemasangan minimum di luar <em>blind zone</em> dan lebar berkas bunyi.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah memancarkan pulsa, transduser memerlukan waktu redam sebelum mendengar gema (<em>blind zone</em> biasanya $30\text{–}150\,\text{mm}$); busa, kain tebal, dan permukaan sangat miring memantulkan bunyi menjauh. Rujukan inti: [S2] (Bab 8–9), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona buta $d_{\min}$, sudut sebaran berkas $\theta_b$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar berkas pada jarak $d$: $W_b = 2 d \tan(\theta_b/2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor ultrasonik memiliki $d_{\min}=60\,\text{mm}$ dan $\theta_b = 12^\circ$ dipasang pada $d=500\,\text{mm}$ → hasil: lebar berkas $W_b = 2(500)\tan 6^\circ \approx 105\,\text{mm}$ (pastikan tidak mengenai dinding samping).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi kecepatan angin lintas ruang luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke perbandingan sensor fotoelektrik di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor ultrasonik terlalu dekat ($20\,\text{mm}$) ke target hingga jatuh ke dalam <em>blind zone</em>.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Pemilihan: Magnetik vs Ultrasonik vs Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tabel keputusan cepat lintas teknologi non-optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih satu dari empat sensor non-optik untuk skenario target, jarak, dan lingkungan tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jarak maksimum, kepekaan terhadap warna, debu, getaran, dan ketahanan terhadap suhu ekstrem. Rujukan inti: [S2] (Bab 8–9), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter pembanding: $S_n$, ketahanan debu, frekuensi switching, biaya relatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cepat: posisi silinder $\to$ reed/Hall; jarak $\gt 100\,\text{mm}$ bebas warna $\to$ ultrasonik; nempel dinding plastik $\to$ kapasitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pilih sensor untuk mendeteksi tinggi sirup bening di tangki terbuka berjarak $400\,\text{mm}$ (suhu $30^\circ\text{C}$) → hasil: <strong>ultrasonik switch</strong> ($c \approx 349{,}5\,\text{m/s}$, di luar <em>blind zone</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan kualitatif-kuantitatif dasar sebelum masuk ke sensor optik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok non-optik sebelum masuk ke Fotoelektrik Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sensor ultrasonik untuk mendeteksi posisi poros baja jarak $3\,\text{mm}$ yang jauh lebih tepat memakai sensor induktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sensor Fotoelektrik: Through-Beam, Retro-Reflective, dan Diffuse</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga mode dasar deteksi optik industri beserta konsep <em>excess gain</em> untuk bertahan di lingkungan berdebu dan metode <em>light-ON</em> vs <em>dark-ON</em>.</p>

  <details>
  <summary><h3>A. Mode Through-Beam (Pemancar dan Penerima Terpisah)</h3></summary>
  <p><strong>Catatan:</strong> Mencapai jarak deteksi terjauh dan keandalan tertinggi terhadap warna target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang pemasangan pemancar-penerima terpisah dan mengevaluasi keunggulan margin optiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Cahaya dipancarkan langsung dari unit TX ke RX; objek apa pun yang memutus berkas memicu keluaran; jarak operasi bisa mencapai puluhan meter. Rujukan inti: [S1] (Annex F), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak operasi nominal $S_n$ (m), <em>excess gain</em> (rasio intensitas cahaya diterima terhadap ambang minimum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan lingkungan: $E_G \ge 2$ untuk ruang bersih, $E_G \ge 5\text{–}10$ untuk lingkungan berdebu/berkabut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor <em>through-beam</em> berjarak $5\,\text{m}$ memiliki $E_G = 12$ pada udara bersih; jika debu meredam $70\%$ cahaya ($0{,}3\times$) → hasil: sisa $E_G = 12\times 0{,}3 = 3{,}6$ (masih bekerja stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak bekerja untuk objek sangat bening yang tidak meredam cahaya sama sekali.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur terhadap mode retro-reflective (5.B) dan diffuse (5.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang TX dan RX di dua sisi mesin tanpa memeriksa kesegarisan sumbu optik saat rangka bergetar.</p>
  </details>

  <details>
  <summary><h3>B. Mode Retro-Reflective dan Filter Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Memasang TX dan RX dalam satu rumah menggunakan cermin reflektor prisma di seberang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa filter polarisasi wajib dipakai saat mendeteksi benda mengilap (kaleng/plastik kilap).</p>
  <h4>Poin bahasan</h4>
  <p>Cahaya terpolarisasi linier diputar $90^\circ$ oleh reflektor prisma (<em>corner-cube</em>); pantulan langsung dari permukaan kaleng mengilap tidak terputar sehingga ditolak oleh filter penerima. Rujukan inti: [S1] (Annex F), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor reflektor $k_{\text{ref}}$ (bergantung luas cermin reflektor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_{\text{eff}} = S_{n,\text{ref}} \cdot k_{\text{ref}}$ (cermin kecil menurunkan jarak maksimum).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor retro-reflective berating $4\,\text{m}$ dengan reflektor standar $80\times 80\,\text{mm}$ dipasang memakai reflektor mini ($k_{\text{ref}}=0{,}5$) → hasil: jarak maksimum efektif turun menjadi $2{,}0\,\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada standar definisi IEC 60947-5-2:2019 Annex F.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perbandingan jarak ke mode diffuse di subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor retro-reflective non-terpolarisasi di depan kaleng aluminium sehingga sensor tidak pernah berubah status saat kaleng melintas.</p>
  </details>

  <details>
  <summary><h3>C. Mode Diffuse (Pantul Langsung dari Target)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi objek dari pantulan permukaannya sendiri tanpa reflektor tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung penurunan jarak deteksi berdasarkan faktor reflektansi warna permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Standar pabrikan memakai kartu putih $90\%$ reflektansi; kardus cokelat memberi $\approx 20\%\text{–}30\%$, karet hitam hanya $5\%\text{–}10\%$, sehingga jarak efektif menyusut drastis. Rujukan inti: [S1] (Annex F), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reflektansi permukaan $\rho_s$ (%), jarak standar kartu putih $S_{n,90}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan hukum kuadrat terbalik: $S_{\text{eff}} \approx S_{n,90} \sqrt{\rho_s / 0{,}90}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor diffuse memiliki $S_{n,90} = 400\,\text{mm}$ (kartu putih $90\%$) dipakai untuk karet hitam ($\rho_s = 10\%$) → hasil: $S_{\text{eff}} \approx 400\sqrt{0{,}10/0{,}90} \approx 133\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan teoretis; permukaan mengilap/specular sangat peka sudut miring.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan pentingnya <em>background suppression</em> di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel sensor diffuse pada jarak $300\,\text{mm}$ berdasarkan tes kartu putih lalu gagal mendeteksi botol hitam di jalur produksi.</p>
  </details>

  <details>
  <summary><h3>D. Mode Keluaran Light-ON (LO) versus Dark-ON (DO)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan logika aktif keluaran sesuai kebutuhan keselamatan dan kegagalan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi LO/DO agar kondisi <em>fail-safe</em> (kabel putus) terbaca sebagai sinyal bahaya atau berhenti.</p>
  <h4>Poin bahasan</h4>
  <p>Pada <em>Light-ON</em>, keluaran ON ketika penerima melihat cahaya; pada <em>Dark-ON</em>, keluaran ON ketika cahaya terputus oleh objek. Rujukan inti: [S1] (Annex F), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status logika: <em>LO</em> (energi aktif saat tanpa objek pada through-beam), <em>DO</em> (aktif saat ada objek pada through-beam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konvensi <em>through-beam</em>: gunakan <strong>Light-ON</strong> untuk deteksi berhenti mesin agar kabel putus memutus sinyal seperti halnya benda menghalangi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah konveyor memakai sensor <em>through-beam</em> untuk menghentikan mesin bila ada tangan operator masuk → hasil: pilih <strong>Light-ON</strong> (normal ON saat bebas, OFF saat terhalang atau kabel putus).</p>
  <h4>Batas Cakupan</h4>
  <p>Berhubungan dengan pilihan kontak NO/NC di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai saat integrasi input digital PLC di Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar logika LO dan DO pada mode diffuse sehingga lampu indikator menyala justru saat konveyor kosong.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh Warna LED: Merah Tampak, Inframerah, dan Laser</h3></summary>
  <p><strong>Catatan:</strong> Memilih panjang gelombang sumber cahaya sesuai kemudahan penyetelan dan ukuran objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan kemudahan penyelarasan LED merah tampak ($620\text{–}660\,\text{nm}$) terhadap inframerah ($850\text{–}940\,\text{nm}$) dan laser kelas 1/2.</p>
  <h4>Poin bahasan</h4>
  <p>LED merah mudah disejajarkan secara visual oleh teknisi; inframerah lebih kuat menembus debu tipis namun tak terlihat; laser menghasilkan titik sangat kecil untuk mendeteksi kawat atau pin tipis. Rujukan inti: [S1] (Annex F), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang $\lambda$ (nm), ukuran titik cahaya (<em>spot size</em>) $d_{\text{spot}}$ (mm), batas aman mata IEC 60825-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelas keselamatan optik: pilih <strong>Laser Kelas 1</strong> untuk area terbuka atau <strong>Kelas 2</strong> dengan label peringatan agar aman bagi mata pekerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mendeteksi jarum logam berdiameter $0{,}8\,\text{mm}$ pada jarak $100\,\text{mm}$, bandingkan LED merah ($d_{\text{spot}}=6\,\text{mm}$) vs laser ($d_{\text{spot}}=0{,}5\,\text{mm}$) → hasil: wajib <strong>laser</strong> agar target memblokir sebagian besar berkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan optik lensa kolimator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup mode dasar fotoelektrik sebelum masuk ke BGS di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sinar laser Kelas 3R tanpa pelindung di jalur operator yang sering menatap area kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Fotoelektrik Background Suppression (BGS) dan Objek Transparan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik triangulasi optik tipe D (IEC 60947-5-2:2019) untuk menekan pantulan latar belakang terang dan strategi mendeteksi kaca atau botol PET bening.</p>

  <details>
  <summary><h3>A. Prinsip Triangulasi Optik pada Background Suppression (BGS)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan posisi target dari dinding latar berdasarkan sudut jatuh berkas cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa BGS mengabaikan warna permukaan dan hanya peka pada jarak potong (<em>cut-off distance</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari diffuse standar yang mengukur intensitas cahaya, BGS memakai penerima ganda atau PSD (<em>Position Sensitive Device</em>) untuk membaca sudut pantul; objek di belakang titik potong jatuh pada piksel 'latar' sehingga ditolak. Rujukan inti: [S1] (tipe D, BGS), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak potong $S_{\text{cut}}$ (mm), pergeseran titik hitam-putih (<em>black/white shift</em>) $\Delta S_{B/W}$ (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas aman: $S_{\text{target}} \lt S_{\text{cut}}(1 - \Delta S_{B/W}/100) \lt S_{\text{latar}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor BGS memiliki $S_{\text{cut}} = 200\,\text{mm}$ dan <em>black/white shift</em> $5\%$; target hitam lewat di $160\,\text{mm}$ dan pelat baja latar mengilap di $250\,\text{mm}$ → hasil: batas potong terendah $200(0{,}95)=190\,\text{mm}$ (margin aman $30\,\text{mm}$ di depan target).</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai klasifikasi tipe D pada IEC 60947-5-2:2019.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep diffuse warna dari Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sensor diffuse berpotensiometer adalah tipe BGS, padahal tipe intensitas tetap gagal melawan dinding putih di belakang objek hitam.</p>
  </details>

  <details>
  <summary><h3>B. Foreground Suppression (FGS) vs Background Suppression (BGS)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mode menolak latar belakang dari mode menolak gangguan di depan latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih FGS ketika konveyor bermotif tetap dipakai sebagai acuan dan setiap objek di atasnya wajib terdeteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pada FGS, sensor belajar jarak sabuk konveyor ($S_{\text{latar}}$); benda apa pun—termasuk benda hitam tipis atau mengilap—yang lewat di atas sabuk memutus acuan jarak tersebut dan memicu keluaran. Rujukan inti: [S1] (tipe D, BGS), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal minimum objek $\Delta h_{\min}$ (mm) di atas permukaan sabuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat deteksi FGS: $\Delta h_{\text{objek}} \gt \Delta S_{\text{dead}}$ (zona mati mekanis permukaan sabuk).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mendeteksi lembaran karet hitam setebal $4\,\text{mm}$ di atas sabuk konveyor hijau yang bergetar $\pm 0{,}5\,\text{mm}$ → hasil: FGS membedakan selisih tinggi $4\,\text{mm}$ secara akurat tanpa bergantung pada warna karet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak bekerja jika tinggi getaran sabuk melebihi tebal benda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi opsi alternatif dari BGS di jalur pengemasan cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan BGS standar untuk benda sangat tipis yang permukaannya nyaris rata dengan sabuk bergelombang.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi Objek Transparan: Kaca Bening dan Botol PET</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi tantangan hilangnya kontras optik pada wadah bening di lini minuman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor <em>coaxial polarized retro-reflective</em> dengan ambang histeresis sempit.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor retro-reflective biasa sering gagal mendeteksi botol PET bening karena cahaya tembus hampir $90\%$; sensor khusus objek bening mendeteksi penurunan kecil ($10\%\text{–}25\%$) akibat pembiasan dan refleksi Fresnel. Rujukan inti: [S1] (tipe D, BGS), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atenuasi minimum objek bening $\alpha_t$ (%), histeresis optik khusus ($\approx 5\%\text{–}10\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih sinyal: $\Delta I = I_{\text{bebas}} - I_{\text{botol}} \gt I_{\text{ambang}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor khusus botol bening mendeteksi penurunan cahaya minimal $15\%$. Jika botol PET menyaring $28\%$ cahaya pada berkas ganda (pergi-pulang) → hasil: margin sebesar $13\%$ memastikan deteksi konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aplikasi diskret; tidak mengukur ketebalan kaca.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.B ke industri makanan/minuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor <em>through-beam</em> ber-excess gain terlalu tinggi untuk botol bening sehingga berkas tetap menembus dan output tak pernah berganti.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung Jarak Cut-Off Aman pada Jalur Bergetar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi titik potong BGS dengan memasukkan toleransi warna dan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang pemasangan sensor agar target tidak luput dan latar tidak memicu palsu.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan toleransi: jarak maksimum target ($d_{t,\max}$), <em>black/white shift</em>, getaran sasis ($\pm\delta_v$), dan pergeseran suhu. Rujukan inti: [S1] (tipe D, BGS), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak minimum latar $d_{b,\min}$, toleransi gabungan $\delta_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$d_{t,\max} + \delta_{\text{tot}} \lt S_{\text{cut}} \lt d_{b,\min} - \delta_{\text{tot}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target paling jauh di $140\,\text{mm}$, latar terdekat di $220\,\text{mm}$, dan total toleransi gabungan $\delta_{\text{tot}} = 15\,\text{mm}$ → hasil: setel $S_{\text{cut}}$ dalam rentang $155\text{–}205\,\text{mm}$ (optimal di titik tengah $180\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk benda padat buram; kaca bening memakai subbab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatu dengan strategi toleransi mekanis Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan $S_{\text{cut}}$ terlalu mepet ke permukaan dinding latar sehingga getaran rangka memicu <em>false ON</em>.</p>
  </details>

  <details>
  <summary><h3>E. Kompensasi Cahaya Sekitar dan Modulasi Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sensor optik buta akibat sorotan lampu pabrik atau sinar matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan peran modulasi LED puluhan kHz dan filter optik dalam menolak cahaya ambien.</p>
  <h4>Poin bahasan</h4>
  <p>Cahaya ruangan ($100/120\,\text{Hz}$ dari lampu neon atau DC dari matahari) disaring secara elektronik karena penerima hanya membuka kunci untuk pulsa modulasi tepat pada frekuensi pengirimnya. Rujukan inti: [S1] (tipe D, BGS), [S2] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ketahanan cahaya ambien katalog (umumnya $3000\text{–}10.000\,\text{lux}$ untuk lampu pijar, $10.000\text{–}30.000\,\text{lux}$ untuk matahari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penempatan: miringkan penerima menjauhi sudut pantul langsung sinar matahari ($\gt  20^\circ$ dari jendela pabrik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor dengan ketahanan ambien $10.000\,\text{lux}$ terkena sinar matahari langsung $50.000\,\text{lux}$ → hasil: tercapai kejenuhan fotodioda; pasang pelindung/tudung optik hitam (<em>hood</em>) atau geser sudut $30^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sirkuit demodulator <em>lock-in amplifier</em> internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk gangguan lintas-sensor (<em>crosstalk</em>) di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua sensor identik tanpa fitur anti-crosstalk saling berhadapan dalam satu sel kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Frekuensi Switching, Waktu Respons, dan Kecepatan Konveyor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kecepatan sabuk konveyor dan lebar target ke dalam kebutuhan frekuensi switching ($f_{\max}$) dan waktu tunda respons minimum sensor.</p>

  <details>
  <summary><h3>A. Definisi Frekuensi Switching Maksimum Menurut IEC 60947-5-2</h3></summary>
  <p><strong>Catatan:</strong> Memahami metode uji resmi piringan gigi berputar untuk menetapkan nilai katalog $f_{\max}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menafsirkan arti angka Hz pada lembar data (rasio lebar target terhadap celah 1:2).</p>
  <h4>Poin bahasan</h4>
  <p>Standar pengujian memakai target logam persegi berjarak pisah dua kali lebar target (<em>mark-to-space ratio</em> 1:2) pada jarak $S_n/2$ sampai amplitudo sinyal keluaran tidak lagi memenuhi syarat pulsa penuh. Rujukan inti: [S1] (metode uji $f_{\max}$), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi switching $f_{\max}$ (Hz), lebar target $w_t$ (mm), jarak antar-target $w_g$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{req}} = \frac{v}{w_t + w_g}$ (dengan $v$ dalam mm/s, $w_t, w_g$ dalam mm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sabuk konveyor bergerak $v = 1{,}5\,\text{m/s}$ ($1500\,\text{mm/s}$) membawa kaleng $w_t=60\,\text{mm}$ dengan celah $w_g=40\,\text{mm}$ → hasil: $f_{\text{req}} = 1500/(60+40) = 15\,\text{Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai katalog $f_{\max}$ berlaku untuk rasio 1:2; untuk rasio celah sempit, batas efektif lebih rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan perhitungan waktu tinggal (<em>dwell time</em>) di subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca $f_{\max}$ katalog untuk sensor induktif AC yang hanya $20\,\text{Hz}$ lalu memakainya menghitung roda gigi berputar $500\,\text{Hz}$.</p>
  </details>

  <details>
  <summary><h3>B. Waktu Tinggal (Dwell Time) dan Waktu Respons Sensor</h3></summary>
  <p><strong>Catatan:</strong> Memastikan target melintas cukup lama agar keluaran sempat menyala sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tinggal $t_d$ dan membandingkannya dengan waktu respons $t_r$ sensor dan waktu saring PLC.</p>
  <h4>Poin bahasan</h4>
  <p>Target kecil berkecepatan tinggi dapat melewati berkas sensor lebih cepat dari $t_r$; pada sistem terintegrasi, waktu pindai (<em>scan time</em>) PLC dan filter debounce wajib dihitung bersama. Rujukan inti: [S1] (metode uji $f_{\max}$), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tinggal $t_d = w_t / v$ (s), waktu respons sensor $t_r$ (ms), waktu pindai PLC $T_{\text{scan}}$ (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat deteksi andal: $t_d \ge 2 \, (t_r + T_{\text{scan}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $v=2{,}0\,\text{m/s}$, pin logam $w_t=4\,\text{mm}$ melintas → hasil: $t_d = 0{,}004/2{,}0 = 2{,}0\,\text{ms}$; sensor wajib memiliki $t_r \le 0{,}5\,\text{ms}$ dan input <em>high-speed counter</em> (bukan input biasa $T_{\text{scan}}=5\,\text{ms}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan keterlambatan mekanis katup solenoid.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis debounce di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa $f_{\max}$ dalam Hz padahal satu pulsa pin sangat tipis dapat terlewat akibat <em>dwell time</em> terlalu singkat.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan Kecepatan: Induktif DC, Induktif AC, Kapasitif, dan Fotoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang frekuensi tipikal masing-masing keluarga sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung memfilter tipe sensor berdasarkan kecepatan siklus mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang umum: induktif DC kecil ($500\text{–}5000\,\text{Hz}$), induktif AC ($10\text{–}25\,\text{Hz}$), kapasitif ($10\text{–}100\,\text{Hz}$), ultrasonik ($5\text{–}50\,\text{Hz}$), fotoelektrik ($250\text{–}2000\,\text{Hz}$). Rujukan inti: [S1] (metode uji $f_{\max}$), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi siklus tipikal $f_{\text{tipikal}}$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Margin desain praktis: pilih sensor dengan $f_{\max} \ge 2 \, f_{\text{req}}$ (untuk pulsa simetris) atau $f_{\max} \ge 3 \, f_{\text{req}}$ (bila rasio celah sempit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika aplikasi penghitung gigi roda memerlukan $f_{\text{req}} = 400\,\text{Hz}$ → hasil: pilih induktif DC ber-rating $\ge 1000\,\text{Hz}$ (kapasitif dan induktif AC tidak memadai).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka pasti bergantung model pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seleksi kecepatan sebelum masuk ke tipe keluaran di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sensor kapasitif untuk mendeteksi putaran poros motor $3000\,\text{rpm}$ ($50\,\text{Hz}$) tanpa margin.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan Jumlah Pulsa dan Lebar Gigi Encoder Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan proximity switch induktif sebagai tachometer murah di mesin pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung putaran rpm maksimum dari jumlah baut gigi dan batas $f_{\max}$ sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan pelat cakram bergigi baja di ujung poros untuk mengukur rpm melalui <em>high-speed counter</em> PLC. Rujukan inti: [S1] (metode uji $f_{\max}$), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah gigi $Z$, putaran poros $N$ (rpm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f = \frac{Z \cdot N}{60} \implies N_{\max} = \frac{60 \, f_{\max}}{Z}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cakram memiliki $Z = 12$ gigi baja dibaca sensor induktif $f_{\max} = 500\,\text{Hz}$ → hasil: $N_{\max} = 60(500)/12 = 2500\,\text{rpm}$ (dengan margin $2\times$, batasi operasi di $\le 1250\,\text{rpm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan encoder optik kuadratur resolusi tinggi untuk kendali servo.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh operasional terpadu Bab 2 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang $60$ baut pada cakram berkecepatan $1800\,\text{rpm}$ ($1800\,\text{Hz}$) pada sensor berating $300\,\text{Hz}$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan Evaluasi Tiga Konveyor Berkecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca menghitung $f_{\text{req}}$ dan $t_d$ secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan pengecekan waktu untuk tiga variasi objek dan menentukan batas kelayakan PLC.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga studi hitung berurutan: (1) kardus besar lambat, (2) botol kaca menengah, (3) tutup kaleng tipis sangat cepat. Rujukan inti: [S1] (metode uji $f_{\max}$), [S3] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter $(v, w_t, w_g, T_{\text{scan}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kombinasi $f_{\text{req}} = v/(w_t+w_g)$ dan $t_d = w_t/v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Botol diameter $w_t=65\,\text{mm}$, celah $w_g=35\,\text{mm}$ pada $v=1{,}2\,\text{m/s}$ → hasil: $f_{\text{req}} = 12\,\text{Hz}$, $t_d = 54{,}2\,\text{ms}$ (aman untuk sensor fotoelektrik standar maupun PLC biasa $T_{\text{scan}}=10\,\text{ms}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi kecepatan konveyor konstan tanpa selip.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan aspek mekanis ke sinyal elektrik di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan konversi satuan kecepatan m/s ke mm/s saat membagi dengan lebar objek dalam milimeter.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Tipe Keluaran: NPN, PNP, Normally Open, dan Normally Closed</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas arsitektur sakelar transistor <em>sinking</em> (NPN) dan <em>sourcing</em> (PNP), kode warna kabel IEC, serta kecocokannya dengan kartu input PLC.</p>

  <details>
  <summary><h3>A. Arsitektur PNP (Sourcing) vs NPN (Sinking)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah aliran arus keluaran transistor dari catu daya $24\,\text{V DC}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar jalur arus beban dari terminal sinyal hitam ke terminal umum kartu input PLC.</p>
  <h4>Poin bahasan</h4>
  <p>Pada <strong>PNP</strong>, transistor menghubungkan terminal keluaran (Hitam) ke $+24\,\text{V}$ (<em>sourcing</em>); beban terhubung antara Hitam dan $0\,\text{V}$. Pada <strong>NPN</strong>, transistor menghubungkan Hitam ke $0\,\text{V}$ (<em>sinking</em>); beban terhubung antara $+24\,\text{V}$ dan Hitam. Rujukan inti: [S1] (kode warna &amp; output), [S3] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan catu $U_s = 24\,\text{V DC}$, arus beban maks $I_{\max}$ (umumnya $100\text{–}200\,\text{mA}$), jatuh tegangan sisa $U_d$ ($\le 2\,\text{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_L = \frac{U_s - U_d}{R_L}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor PNP ($U_d = 1{,}8\,\text{V}$) dihubungkan ke input PLC dengan resistansi dalam $R_L = 3\,\text{k}\Omega$ pada $24\,\text{V DC}$ → hasil: $I_L = (24 - 1{,}8)/3000 = 7{,}4\,\text{mA}$ (terbaca HIGH valid di PLC).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi $24\,\text{V DC}$ standar industri (IEC 61131-2 tipe 1/3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat mutlak bagi wiring 3/4-kawat di Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor NPN ke kartu input PLC bertipe <em>common negative</em> ($0\,\text{V}$) sehingga input tidak pernah menyala.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi Warna Kabel Standar IEC 60947-5-2</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal penyambungan kabel sensor 3-kawat dan 4-kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung memetakan fungsi setiap warna inti kabel dan pin konektor M12.</p>
  <h4>Poin bahasan</h4>
  <p>Standar warna: <strong>Cokelat (BN / Pin 1)</strong> $= +24\,\text{V}$, <strong>Biru (BU / Pin 3)</strong> $= 0\,\text{V}$, <strong>Hitam (BK / Pin 4)</strong> $= \text{NO/output utama}$, <strong>Putih (WH / Pin 2)</strong> $= \text{NC/komplementer}$. Rujukan inti: [S1] (kode warna &amp; output), [S3] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penomoran pin konektor M12 A-coded (1=BN, 2=WH, 3=BU, 4=BK).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan polaritas: salah pasang BN ke $0\,\text{V}$ dan BU ke $+24\,\text{V}$ akan ditahan dioda proteksi <em>reverse polarity</em> internal (bila tersedia).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor PNP 4-kawat berkonektor M12 dipasang pada modul PLC → hasil: Pin 1 (Cokelat) ke $+24\,\text{V}$, Pin 3 (Biru) ke $0\,\text{V}$, Pin 4 (Hitam) ke kanal <code>I0.0</code> (NO), Pin 2 (Putih) ke kanal <code>I0.1</code> (NC).</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu cek label bodi sensor bila memakai merek non-IEC lama.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada latihan skematik Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kabel Biru dan Hitam saat perakitan panel sehingga memicu korsleting catu atau gagal baca.</p>
  </details>

  <details>
  <summary><h3>C. Normally Open (NO) vs Normally Closed (NC) untuk Keamanan</h3></summary>
  <p><strong>Catatan:</strong> Memilih kondisi kontak awal guna mendukung prinsip <em>fail-safe</em> saat kabel putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memutuskan kapan memakai NC dibanding NO berdasarkan konsekuensi kegagalan deteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor <strong>NO</strong> mengalirkan sinyal saat target terdeteksi; sensor <strong>NC</strong> mengalirkan sinyal terus-menerus dan memutus saat target terdeteksi (atau bila kabel terputus). Rujukan inti: [S1] (kode warna &amp; output), [S3] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status logika: <em>NO</em> (normal 0, deteksi 1), <em>NC</em> (normal 1, deteksi 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan <em>fail-safe</em>: gunakan <strong>NC</strong> untuk batas akhir gerak (<em>overtravel limit</em>) agar kabel putus langsung terbaca sebagai kondisi batas tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sakelar batas ujung rel meja CNC dirancang memakai sensor induktif → hasil: pilih <strong>NC</strong> agar apabila kabel terpotong geram tajam, sinyal $+24\,\text{V}$ hilang dan kontroler langsung menghentikan motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti perangkat <em>safety switch</em> tersertifikasi SIL 3 / PL e.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan prinsip <em>Light-ON/Dark-ON</em> di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor NO pada pembatas ujung gerak sehingga ketika kabel putus mesin terus menabrak penyangga akhir.</p>
  </details>

  <details>
  <summary><h3>D. Keluaran Komplementer (NO + NC) 4-Kawat untuk Diagnostik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan dua sinyal berlawanan sekaligus untuk mendeteksi kabel putus secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis logika XOR sederhana di PLC untuk memantau kesehatan kabel sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sensor 4-kawat komplementer, pin Hitam dan Putih selalu berlawanan status (<code>1-0</code> atau <code>0-1</code>); kemunculan status <code>0-0</code> atau <code>1-1</code> menandakan gangguan kabel atau sensor rusak. Rujukan inti: [S1] (kode warna &amp; output), [S3] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel input <code>X_NO</code> dan <code>X_NC</code> pada PLC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Status sehat $\iff X_{\text{NO}} \oplus X_{\text{NC}} = 1$; alarm putus kabel $\iff X_{\text{NO}} = X_{\text{NC}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor 4-kawat memberi bacaan <code>X_NO = 0</code> dan <code>X_NC = 0</code> selama $\gt  100\,\text{ms}$ → hasil: sistem membangkitkan alarm <strong>Sensor Fault / Wire Break</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membutuhkan dua kanal input digital PLC per sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan strategi diagnostik perawatan di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua kabel Hitam dan Putih ke satu terminal input yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Kompatibilitas dengan Modul Input Digital PLC (Sinking vs Sourcing)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan istilah terbalik antara 'sourcing sensor' dan 'sinking input'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan sensor PNP dengan input PLC <em>sinking</em> dan sensor NPN dengan input PLC <em>sourcing</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci pemasangan: <strong>PNP (sourcing) → Input PLC sinking (common 0 V)</strong>; <strong>NPN (sinking) → Input PLC sourcing (common +24 V)</strong>. Rujukan inti: [S1] (kode warna &amp; output), [S3] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ambang logika IEC 61131-2 Tipe 3 ($24\,\text{V DC}$): <code>OFF</code> $\le 5\,\text{V}$, <code>ON</code> $\ge 11\,\text{V}$ ($\ge 2\,\text{mA}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika memakai PNP dengan beban resistor pull-down $R_{\text{pd}}$: arus minimum $I = 24/R_{\text{pd}} \ge 2\,\text{mA} \implies R_{\text{pd}} \le 12\,\text{k}\Omega$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modul PLC Eropa memiliki terminal <code>1M</code> dihubungkan ke $0\,\text{V}$ → hasil: kartu input bersifat <em>sinking</em>, sehingga <strong>wajib memakai sensor PNP</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modul IO-Link serial (dirujuk ringkas di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan langsung untuk wiring 2-, 3-, dan 4-kawat di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap input PLC berlabel <em>Sink</em> hanya menerima sensor NPN.</p>
  </details>

  <details>
  <summary><h3>F. Tabel Referensi Cepat Kombinasi PNP/NPN dan NO/NC</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan matriks pemilihan empat kuadran keluaran sensor untuk dokumentasi panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih satu dari empat kombinasi (PNP-NO, PNP-NC, NPN-NO, NPN-NC) secara akurat saat menulis spesifikasi BOM.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan empat kombinasi standar: polaritas keluaran (PNP/NPN) menentukan kompatibilitas listrik PLC, sedangkan kondisi kontak (NO/NC) menentukan logika aktif dan keamanan <em>fail-safe</em>. Rujukan inti: [S1] (kode warna &amp; output), [S3] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi keluaran sesuai penamaan katalog IEC 60947-5-2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah dua lapis: pilih PNP/NPN dari <em>common</em> PLC; pilih NO/NC dari analisis akibat kabel putus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kartu PLC memiliki <em>common</em> $0\,\text{V}$ dan sensor menjaga batas akhir rel (<em>fail-safe</em>) → hasil: pilih <strong>PNP-NC</strong> (normal HIGH $+24\,\text{V}$, jatuh ke $0\,\text{V}$ saat target terdeteksi atau kabel putus).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan tipe keluaran sebelum masuk ke skema wiring fisik Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai acuan pada Bab 9 dan Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira simbol <code>PNP-NC</code> berarti sensor bekerja pada catu daya negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Wiring Sensor 2-Kawat, 3-Kawat, dan 4-Kawat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara praktis pengkabelan seri/paralel, rugi jatuh tegangan, arus bocor <em>off-state</em> sensor 2-kawat, serta batas daya catu panel.</p>

  <details>
  <summary><h3>A. Pengkabelan 2-Kawat DC/AC dan Bahaya Arus Bocor Off-State</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa sensor 2-kawat tetap mengalirkan arus kecil meski dalam keadaan OFF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi apakah arus bocor sensor $I_r$ aman bagi input PLC atau memerlukan resistor <em>bleed</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor 2-kawat mengambil daya operasinya sendiri melalui beban secara seri; akibatnya ada arus bocor <em>off-state</em> ($I_r \approx 0{,}5\text{–}1{,}5\,\text{mA}$) dan jatuh tegangan <em>on-state</em> ($U_d \approx 4\text{–}8\,\text{V}$). Rujukan inti: [S1] (Annex D konektor), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor $I_r$ (mA), arus ambang nyala PLC $I_{\text{on}}$ (mA), resistor <em>bleed</em> $R_b$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aman tanpa <em>false ON</em>: $I_r \lt I_{\text{off,PLC}}$; bila tidak, pasang resistor $R_b$ paralel beban sehingga $U_{\text{off}} = I_r \cdot (R_b \parallel R_{\text{PLC}}) \lt U_{\text{off,PLC}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor 2-kawat memiliki $I_r = 1{,}2\,\text{mA}$ ke input PLC yang mati bila $U \le 5\,\text{V}$ ($R_{\text{PLC}} = 3\,\text{k}\Omega$ → $U = 3{,}6\,\text{V}$); bila $R_{\text{PLC}}=10\,\text{k}\Omega$ ($12\,\text{V}$!) → hasil: pasang resistor <em>bleed</em> $R_b = 3{,}3\,\text{k}\Omega$ ($U_{\text{off}} \approx 3{,}0\,\text{V}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan disipasi daya resistor <em>bleed</em> saat sensor ON: $P = U^2 / R_b$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa sensor 3-kawat lebih disukai pada desain PLC modern (subbab 9.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor <em>bleed</em> terlalu kecil ($100\,\Omega$) sehingga resistor terbakar ($P = 5{,}76\,\text{W}$) saat sensor menyala.</p>
  </details>

  <details>
  <summary><h3>B. Pengkabelan 3-Kawat Standar (BN, BU, BK)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan catu daya sensor secara terpisah dari jalur beban sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung total konsumsi arus diam (<em>no-load current</em> $I_0$) untuk sekelompok sensor di satu MCB catu daya.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan kabel catu $+24\,\text{V}$ dan $0\,\text{V}$ mandiri, sensor 3-kawat memiliki arus bocor mendekati nol ($\lt  0{,}01\,\text{mA}$) dan jatuh tegangan rendah ($\le 2\,\text{V}$). Rujukan inti: [S1] (Annex D konektor), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus diam per sensor $I_0$ (biasanya $10\text{–}15\,\text{mA}$), jumlah sensor $N_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_{\text{total}} = N_s (I_0 + I_L)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Panel berisi $24$ sensor PNP 3-kawat ($I_0 = 12\,\text{mA}$, arus input PLC $I_L = 6\,\text{mA}$) → hasil: $I_{\text{total}} = 24(18) = 432\,\text{mA}$ (gunakan catu daya $24\,\text{V DC}$ minimal $1\,\text{A}$ dengan margin aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi penurunan tegangan kabel sangat panjang $\gt 100\,\text{m}$ secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan pembahasan 4-kawat dan koneksi seri-paralel.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung arus input PLC dan melupakan arus diam $I_0$ puluhan sensor sehingga catu daya panel kelebihan beban.</p>
  </details>

  <details>
  <summary><h3>C. Koneksi Seri (Logika AND) Sensor 3-Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan tegangan berjenjang saat beberapa sensor dipasang seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jumlah maksimum sensor yang aman dirangkai seri pada tegangan $24\,\text{V DC}$.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap sensor 3-kawat yang terpasang seri mengonsumsi jatuh tegangan $U_d$ ($\approx 1{,}5\text{–}2{,}5\,\text{V}$) dan memperkenalkan <em>turn-on delay</em> kumulatif. Rujukan inti: [S1] (Annex D konektor), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jatuh tegangan per sensor $U_d$ (V), batas tegangan nyala minimum beban $U_{\text{load,min}}$ (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$N_{\max} = \left\lfloor \frac{U_s - U_{\text{load,min}}}{U_d} \right\rfloor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U_s = 24\,\text{V DC}$, beban membutuhkan minimal $U_{\text{load,min}} = 15\,\text{V}$, dan tiap sensor memiliki $U_d = 2{,}0\,\text{V}$ → hasil: $N_{\max} = \lfloor (24-15)/2{,}0 \rfloor = 4$ sensor (di atas itu dianjurkan digabung di PLC).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sensor 2-kawat ($U_d \approx 6\,\text{V}$), koneksi seri hampir tidak pernah disarankan (maks 1–2 unit).</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari perancangan rangkaian seri panjang yang rapuh di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun $8$ sensor 3-kawat secara seri lalu heran mengapa relay akhir hanya menerima $8\,\text{V}$ dan gagal menarik.</p>
  </details>

  <details>
  <summary><h3>D. Koneksi Paralel (Logika OR) dan Dioda Pemblokir</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus balik antar-keluaran sensor saat dirangkai paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus bocor kumulatif dan memutuskan kapan dioda pemblokir diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sensor 3-kawat PNP/NPN berproteksi standar, paralel beberapa unit umum diizinkan asalkan total arus bocor aman; untuk sensor 2-kawat paralel, arus bocor berjumlah linier ($N_p \cdot I_r$). Rujukan inti: [S1] (Annex D konektor), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sensor paralel $N_p$, arus bocor total $I_{r,\text{tot}} = N_p \cdot I_r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat paralel 2-kawat: $N_p \cdot I_r \lt I_{\text{off,load}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $4$ sensor 2-kawat ($I_r=0{,}8\,\text{mA}$) diparalelkan → hasil: $I_{r,\text{tot}} = 3{,}2\,\text{mA}$ (sudah melebihi batas <em>off-state</em> $1{,}5\,\text{mA}$ banyak PLC tipe 3, sehingga input terkunci ON terus).</p>
  <h4>Batas Cakupan</h4>
  <p>Sebaiknya logika OR dilakukan di dalam program PLC dengan satu kabel per sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.C mengenai logika perangkat keras.</p>
  <h4>Kesalahan umum</h4>
  <p>Memparalelkan lima sensor 2-kawat ke satu kumparan relay kecil tanpa mengukur arus bocor kumulatif.</p>
  </details>

  <details>
  <summary><h3>E. Penggunaan Konektor M8/M12 vs Kabel Tetap (Pre-Wired)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pilihan koneksi fisik berdasarkan kemudahan perawatan dan tingkat proteksi IP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih konektor M12/M8 atau kabel langsung berdasarkan risiko pencucian (<em>washdown</em>) dan waktu henti mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Konektor M12 mempercepat penggantian sensor dari $30$ menit menjadi $2$ menit tanpa membuka panel, tetapi membutuhkan pengencangan torsi tepat ($0{,}4\text{–}0{,}6\,\text{N}\cdot\text{m}$) agar seal IP67 rapat. Rujukan inti: [S1] (Annex D konektor), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kabel maksimum tipikal tanpa repeater ($\le 30\,\text{m}$ untuk menghindari kapasitansi/noise).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi jatuh tegangan kabel: $\Delta U = 2 \cdot I \cdot \rho_{\text{Cu}} \cdot L / A_{\text{kawat}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kabel sensor $0{,}25\,\text{mm}^2$ sepanjang $L = 25\,\text{m}$ membawa arus total $I = 0{,}1\,\text{A}$ ($\rho_{\text{Cu}} = 0{,}0175\,\Omega\cdot\text{mm}^2/\text{m}$) → hasil: $\Delta U = 2(0{,}1)(0{,}0175)(25)/0{,}25 = 0{,}35\,\text{V}$ (masih aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian proteksi kabel tahan minyak/kimia berada di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan integrasi sistem pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kabel terlalu panjang ($\gt  50\,\text{m}$) sejajar kabel motor VFD tanpa perisai (<em>shield</em>).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Antarmuka Beban: Relay, Kontaktor, Solenoid, dan Input PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah batas arus beban transistor keluaran, proteksi induktif, dan skema antarmuka ke modul PLC $24\,\text{V DC}$ tipe 1 dan tipe 3.</p>

  <details>
  <summary><h3>A. Batas Arus Keluaran Maksimum dan Proteksi Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan beban tidak melampaui rating arus kontinu transistor sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus beban aktual dan memilih proteksi sekering atau sensor berfitur <em>short-circuit protection</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Keluaran transistor sensor standar mampu mengalirkan $100\text{–}200\,\text{mA}$; arus inrush kumparan kontaktor atau lampu pijar dapat mencapai $3\text{–}10\times$ arus nominal dan merusak keluaran. Rujukan inti: [S1] (rating beban), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus kerja nominal $I_n$ (mA), arus puncak <em>inrush</em> $I_{\text{inrush}}$ (mA), arus rating sensor $I_{\max}$ (mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aman: $I_{\text{inrush}} \lt I_{\max}$; bila lebih besar, sisipkan relay bantu (<em>interposing relay</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah solenoid katup $24\,\text{V DC}$ menarik $180\,\text{mA}$ kontinu ($I_{\text{inrush}}=250\,\text{mA}$) pada sensor PNP berating $100\,\text{mA}$ → hasil: wajib gunakan relay bantu ($I_{\text{koil}}=20\,\text{mA}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan driver MOSFET eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep wiring Bab 9 ke penggerak beban nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan solenoid besar langsung ke kabel hitam sensor tanpa membaca batas $I_{\max}$ katalog.</p>
  </details>

  <details>
  <summary><h3>B. Proteksi Lonjakan Tegangan Induktif (Flyback Diode & RC Snubber)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi transistor keluaran dari tegangan balik $L\frac{di}{dt}$ saat kumparan dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih dioda <em>flyback</em> DC atau <em>snubber</em> RC AC dan menghitung arus balik puncaknya.</p>
  <h4>Poin bahasan</h4>
  <p>Saat beban induktif (relay, solenoid) diputus mendadak, energi magnetik menghasilkan lonjakan ratusan volt yang dapat menembus transistor sensor; dioda paralel terbalik (DC) menjepit lonjakan ke $\approx 0{,}7\,\text{V}$. Rujukan inti: [S1] (rating beban), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan lonjakan $V_L = -L \frac{di}{dt}$, waktu tunda lepas relay akibat dioda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rating dioda <em>flyback</em>: $V_{RRM} \ge 2 U_s$ dan $I_F \ge I_{\text{load}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk relay $24\,\text{V DC}$ berarus $30\,\text{mA}$ → hasil: pasang dioda 1N4007 ($1000\,\text{V}, 1\,\text{A}$) dengan katoda di terminal $+24\,\text{V}$ (melawan arah arus normal).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemasangan dioda memperlambat pelepasan relay beberapa milidetik; untuk pelepasan cepat pakai dioda Zener seri.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerusakan berulang pada sensor induktif/fotoelektrik di panel relay.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dioda <em>flyback</em> terbalik searah arus kerja sehingga langsung menyebabkan hubung singkat saat sensor aktif.</p>
  </details>

  <details>
  <summary><h3>C. Antarmuka ke Kartu Input PLC IEC 61131-2 Tipe 1, 2, dan 3</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa tegangan ambang dan arus minimum agar PLC mengenali status ON/OFF secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kompatibilitas tegangan sisa $U_d$ dan arus bocor $I_r$ terhadap spesifikasi IEC 61131-2.</p>
  <h4>Poin bahasan</h4>
  <p>Input Tipe 3 (paling umum modern) membutuhkan minimal $2\,\text{mA}$ dan $\ge 11\,\text{V}$ untuk logika <code>1</code>, serta $\le 1{,}5\,\text{mA}$ atau $\le 5\,\text{V}$ untuk logika <code>0</code>. Rujukan inti: [S1] (rating beban), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan ON minimum $U_{\text{on,PLC}} = 11\,\text{V}$, tegangan OFF maksimum $U_{\text{off,PLC}} = 5\,\text{V}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek logika HIGH: $U_s - U_d \ge U_{\text{on,PLC}}$; cek logika LOW: $I_r \le I_{\text{off,PLC}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor 2-kawat ($U_d = 6\,\text{V}, I_r = 1{,}0\,\text{mA}$) pada $24\,\text{V DC}$ ke input Tipe 3 → hasil: $U_{\text{HIGH}} = 18\,\text{V} \ge 11\,\text{V}$ dan $I_r = 1{,}0 \le 1{,}5\,\text{mA}$ (kompatibel).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar referensi IEC 61131-2 untuk input digital $24\,\text{V DC}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan aturan Bab 8.E dan 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor 2-kawat berarus bocor $1{,}8\,\text{mA}$ ke input Tipe 1 tanpa resistor <em>bleed</em>.</p>
  </details>

  <details>
  <summary><h3>D. Menghubungkan Sensor ke Mikrokontroler 3,3 V / 5 V Secara Aman</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan level sinyal $24\,\text{V}$ ke logika digital rendah melalui optocoupler atau pembagi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai resistor pembagi tegangan atau resistor seri optocoupler untuk antarmuka MCU.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor industri umumnya bekerja pada $10\text{–}30\,\text{V DC}$ dan tidak boleh langsung masuk pin GPIO mikrokontroler; optocoupler memberikan isolasi galvanik penuh terhadap noise pabrik. Rujukan inti: [S1] (rating beban), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus LED optocoupler $I_F$ ($5\text{–}10\,\text{mA}$), jatuh tegangan LED $V_F \approx 1{,}2\,\text{V}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_{\text{seri}} = \frac{U_s - U_d - V_F}{I_F}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antarmuka sensor PNP $24\,\text{V}$ ($U_d = 1{,}8\,\text{V}$) ke optocoupler PC817 ($V_F=1{,}2\,\text{V}, I_F=10\,\text{mA}$) → hasil: $R_{\text{seri}} = (24-1{,}8-1{,}2)/0{,}010 = 2{,}1\,\text{k}\Omega$ (pilih $2{,}2\,\text{k}\Omega, 0{,}5\,\text{W}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan PCB mikrokontroler penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna untuk proyek otomasi kampus maupun mesin uji sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran PNP $24\,\text{V}$ langsung ke pin input Arduino/ESP32 hingga merusak chip.</p>
  </details>

  <details>
  <summary><h3>E. Proteksi Polaritas Terbalik dan Pembatasan Daya Catu Panel</h3></summary>
  <p><strong>Catatan:</strong> Mengatur pembagian jalur sekering per kelompok sensor agar satu kabel terjepit tidak mematikan seluruh mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemisahan sekering ($0{,}5\,\text{A}\text{–}2\,\text{A}$) untuk cabang sensor di panel kontrol.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan pemutus sirkuit elektronik khusus $24\,\text{V}$ atau sekering kaca <em>fast-blow</em> per zona mesin agar <em>troubleshooting</em> cepat dan catu daya utama PLC tidak <em>drop</em>. Rujukan inti: [S1] (rating beban), [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus hubung singkat cabang, arus total cabang $I_{\text{cabang}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih sekering: $I_{\text{sekering}} \approx 1{,}5 \text{–} 2{,}0 \times I_{\text{cabang}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu zona konveyor memakai $10$ sensor PNP ($I_0+I_L = 20\,\text{mA}$/unit, total $0{,}20\,\text{A}$) → hasil: pasang sekering <em>fast-blow</em> $0{,}5\,\text{A}$ khusus cabang sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan panel listrik penuh merujuk IEC 60204-1.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab antarmuka sebelum masuk ke pemilihan lingkungan di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan $50$ sensor ke satu sekering $10\,\text{A}$ sehingga isolasi kabel tipis meleleh duluan saat korsleting.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pemilihan Sensor terhadap Target, Lingkungan, dan Rating IP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca matriks pemilihan sensor lintas parameter: jenis material, suhu kerja, proteksi debu/air (IP65–IP69K), bahan kimia, serta getaran mekanis.</p>

  <details>
  <summary><h3>A. Matriks Pemilihan Cepat Berdasarkan Material Target</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur keputusan dari jenis benda menuju keluarga sensor paling andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor utama dan alternatif cadangan untuk tujuh jenis material industri umum.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan baja lunak, aluminium/tembaga, plastik buram, kardus, kaca bening, cairan di tangki plastik, dan objek berdebu pekat terhadap tipe A/C/D/U. Rujukan inti: [S1] (EN IEC 60947-5-2:2020), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria primer: konduktivitas, permeabilitas, $\varepsilon_r$, reflektansi optik, transparansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hierarki efisiensi biaya-keandalan: logam $\to$ induktif; buram jarak jauh $\to$ fotoelektrik; bening/cairan $\to$ ultrasonik atau kapasitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target: tutup botol aluminium pada jarak $4\,\text{mm}$ di konveyor basah → hasil: <strong>induktif Factor 1</strong> atau <strong>induktif $S_n=12\,\text{mm}$</strong> ($S_{a,\text{eff}} = 0{,}81\times 12\times 0{,}4 = 3{,}89\,\text{mm}$ dengan penyesuaian jarak $\le 3{,}5\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sensor visi kamera atau pembaca kode batang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teori Bab 2–6 menjadi alat kerja insinyur perancang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sensor fotoelektrik untuk target yang terus tertutup uap minyak pekat padahal sensor induktif lebih kebal.</p>
  </details>

  <details>
  <summary><h3>B. Tingkat Proteksi Ingress (IP65, IP67, IP68, dan IP69K)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumah sensor dengan kondisi pencucian bertekanan tinggi di industri makanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan arti digit pertama (debu) dan digit kedua (air) pada kode IP IEC 60529 dan ISO 20653.</p>
  <h4>Poin bahasan</h4>
  <p><strong>IP65</strong>: kedap debu & semprotan rendah; <strong>IP67</strong>: rendaman sementara ($1\,\text{m}, 30\,\text{mnt}$); <strong>IP68</strong>: rendaman kontinu; <strong>IP69K</strong>: semprotan air panas bertekanan tinggi ($80^\circ\text{C}, 80\text{–}100\,\text{bar}$). Rujukan inti: [S1] (EN IEC 60947-5-2:2020), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode IP67/IP69K, material bodi kuningan berlapis nikel vs <em>stainless steel</em> 316L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk area <em>washdown</em> makanan/minuman wajib pilih minimal <strong>IP68/IP69K</strong> dengan bodi stainless 316L dan kabel PUR/PTFE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengisian susu dicuci tiap hari dengan air panas $80^\circ\text{C}$ bertekanan $85\,\text{bar}$ → hasil: sensor IP65 biasa akan kemasukan uap air dalam hitungan minggu; wajib <strong>IP69K stainless 316L</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan bodi dan konektor; pengujian lab IP berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pilihan konektor M12 Bab 9.E ke keawetan lingkungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sensor berlabel IP67 otomatis tahan terhadap semprotan air panas bertekanan tinggi (<em>steam washdown</em>).</p>
  </details>

  <details>
  <summary><h3>C. Batas Suhu Operasi, Derating, dan Zona Panas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sensor tidak melenceng titik deteksinya atau rusak di dekat oven/pengecoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung pergeseran suhu (<em>temperature drift</em>) jarak operasi dari persen per $^\circ\text{C}$ di datasheet.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor standar bekerja di $-25^\circ\text{C}$ hingga $+70^\circ\text{C}$; suhu tinggi menurunkan batas arus beban ($I_{\max}$) dan menggeser titik $S_r$ hingga $\pm 10\%$. Rujukan inti: [S1] (EN IEC 60947-5-2:2020), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pergeseran suhu $\alpha_T$ (%/$^\circ\text{C}$ atau total $\pm 10\%$ rentang suhu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta S_r = S_n \cdot \frac{\Delta T \cdot \alpha_T}{100}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor dengan $S_n = 10\,\text{mm}$ bekerja pada $+65^\circ\text{C}$ ($\Delta T = +42^\circ\text{C}$ dari $23^\circ\text{C}$) dengan $\alpha_T = 0{,}2\%/^\circ\text{C}$ → hasil: pergeseran $\Delta S_r = \pm 0{,}84\,\text{mm}$ (tetap tercakup oleh margin $S_a = 0{,}81S_n$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sensor khusus suhu ekstrem ($\gt 120^\circ\text{C}$) memakai serat optik terpisah atau rumah berpendingin air.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan mengapa $S_a = 0{,}81 S_n$ selalu menjadi batas desain wajib.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor plastik standar berjarak $50\,\text{mm}$ dari pemanas <em>heat-sealer</em> $200^\circ\text{C}$.</p>
  </details>

  <details>
  <summary><h3>D. Ketahanan Bahan Kimia, Oli Pemotong, dan Selubung Kabel</h3></summary>
  <p><strong>Catatan:</strong> Memilih material jaket kabel (PVC, PUR, PTFE) yang tahan terhadap cairan pendingin mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mencocokkan jenis jaket kabel dengan paparan oli, asam pembersih, atau percikan las.</p>
  <h4>Poin bahasan</h4>
  <p><strong>PVC</strong>: murah untuk udara kering dalam ruang; <strong>PUR</strong> (<em>polyurethane</em>): tahan oli, abrasi, dan gerak tekuk kontinu; <strong>PTFE</strong>: tahan kimia agresif, suhu tinggi, dan percikan terak las. Rujukan inti: [S1] (EN IEC 60947-5-2:2020), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas radius tekuk minimum kabel ($R_{\text{bend}} \approx 5d_{\text{kabel}}$ tetap, $10d_{\text{kabel}}$ dinamis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kabel berdiameter $d_{\text{kabel}} = 5\,\text{mm}$ pada <em>drag chain</em> dinamis → $R_{\text{bend,min}} = 50\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor di mesin bubut CNC terus terkena cipratan <em>coolant</em> sintetis dan gerakan bolak-balik → hasil: ganti kabel PVC ke <strong>PUR</strong> dengan radius tekuk minimal $10d_{\text{kabel}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu verifikasi tabel kompatibilitas kimia pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan pemasangan mekanis Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel PVC murah di dalam rantai kabel (<em>drag chain</em>) sehingga jaket retak dalam beberapa bulan.</p>
  </details>

  <details>
  <summary><h3>E. Ketahanan Medan Las (Weld-Immune) dan Getaran Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan atau pemicuan palsu di sekitar mesin las titik otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana medan magnet kuat dari arus las AC/DC memicu sensor induktif biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Arus las ribuan ampere membangkitkan medan magnet frekuensi rendah yang menjenuhkan inti ferit biasa; sensor <em>weld-immune</em> memakai inti udara/khusus dan lapisan anti-percikan (<em>PTFE coating</em>). Rujukan inti: [S1] (EN IEC 60947-5-2:2020), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuat medan magnet las (mT), akselerasi getaran ($g$ atau $\text{m/s}^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standar ketahanan kejut/getaran tipikal IEC 60947-5-2: getaran $10\text{–}55\,\text{Hz}$, amplitudo $1\,\text{mm}$, kejut $30g/11\,\text{ms}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor dipasang $150\,\text{mm}$ dari capit las titik $12\,\text{kA}$ → hasil: wajib memilih tipe <strong>weld-immune berlapis PTFE</strong> dan memakai pelindung mekanis dari percikan terak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perisai Faraday struktural penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seleksi lingkungan sebelum masuk ke instalasi mekanis (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor induktif murah di sel las robotik lalu mendapati sinyal pemicu palsu setiap kali busur las menyala.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Instalasi Mekanis, Braket, Torsi Pengencang, dan Toleransi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas praktik terbaik pemasangan fisik agar celah kerja tetap berada dalam $S_a$, sensor terlindung dari benturan, dan penggantian cepat di lapangan terjamin.</p>

  <details>
  <summary><h3>A. Desain Braket Penyangga Kaku dan Penyetelan Berlubang (Slotted)</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan penyetelan celah kerja sekaligus mencegah pergeseran akibat getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang slot penyetelan dan memilih ketebalan pelat braket minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Braket sebaiknya memakai baut pengunci ganda (<em>double lock nut</em>) dan lubang memanjang (<em>slotted hole</em>) untuk kalibrasi halus celah kerja tanpa melemahkan kekakuan terhadap getaran meja. Rujukan inti: [S1] (Annex A dimensi &amp; pemasangan), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan pelat baja braket ($\ge 3\,\text{mm}$), panjang slot kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas defleksi ujung braket akibat getaran: $\delta_{\text{vib}} \lt 0{,}1 \, S_{a,\text{eff}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor M18 mendeteksi aluminium ($S_{a,\text{eff}}=2{,}6\,\text{mm}$) → hasil: getaran ujung braket wajib dibatasi $\lt  0{,}26\,\text{mm}$ agar tidak menimbulkan sinyal <em>chattering</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan analisis FEA getaran modal braket.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti perhitungan $S_a$ dari Bab 1.C dan 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor pada pelat seng tipis $1\,\text{mm}$ yang berayun seperti pegas saat konveyor berjalan.</p>
  </details>

  <details>
  <summary><h3>B. Torsi Pengencangan Mur Pengunci Silinder Berulir</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ulir rusak (<em>stripped</em>) atau keretakan rumah plastik akibat kunci pas berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan batas torsi pengencang berbeda untuk bodi kuningan/stainless dan bodi plastik.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai panduan umum: M8 plastik ($0{,}5\text{–}0{,}8\,\text{N}\cdot\text{m}$), M12 logam ($10\text{–}12\,\text{N}\cdot\text{m}$), M18 logam ($25\text{–}30\,\text{N}\cdot\text{m}$), M30 logam ($70\text{–}80\,\text{N}\cdot\text{m}$); bodi plastik selalu jauh lebih rendah. Rujukan inti: [S1] (Annex A dimensi &amp; pemasangan), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi pengencangan $T$ ($\text{N}\cdot\text{m}$), panjang lengan kunci pas $L_w$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T = F \cdot L_w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengencangkan mur M12 logam ($T_{\max} = 10\,\text{N}\cdot\text{m}$) memakai kunci pas sepanjang $L_w = 0{,}15\,\text{m}$ → hasil: gaya tangan maksimum $F = 10/0{,}15 \approx 66{,}7\,\text{N}$ ($\approx 6{,}8\,\text{kgf}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai eksak selalu mengikuti lembar instruksi pemasangan pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan bodi dan seal IP67 sensor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutar mur pengunci sensor bodi plastik M18 dengan tenaga penuh seperti baut roda hingga rumah sensor retak.</p>
  </details>

  <details>
  <summary><h3>C. Arah Pendekatan Target: Aksial vs Radial (Lateral)</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan profil medan deteksi ketika target mendekat lurus atau melintas menyamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan lebar bidang aktif dan mengestimasi pengurangan jarak efektif pada pendekatan lateral.</p>
  <h4>Poin bahasan</h4>
  <p>Kurva respons (<em>lobe diagram</em>) berbentuk lonceng; pada pendekatan menyamping, target melintas di tepi luar kurva sehingga jarak deteksi efektif lebih sempit dibandingkan pendekatan lurus di tengah sumbu. Rujukan inti: [S1] (Annex A dimensi &amp; pemasangan), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar zona deteksi efektif $W_{\text{eff}}$ pada celah kerja tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setel celah kerja $\le 0{,}6\text{–}0{,}7\,S_{a,\text{eff}}$ untuk pendekatan lateral berkecepatan tinggi guna memaksimalkan lebar pulsa <em>dwell time</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sensor M18 ($S_n=8\,\text{mm}, S_a=6{,}48\,\text{mm}$) untuk target baja yang lewat menyamping → hasil: atur celah di $4{,}0\,\text{mm}$ agar waktu tinggal sinyal maksimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya profil kurva kualitatif; angka eksak merujuk datasheet pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan <em>dwell time</em> Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang target melintas menyamping tepat di batas $0{,}81S_n$ sehingga tepi sinyal sering terputus-putus.</p>
  </details>

  <details>
  <summary><h3>D. Perlindungan dari Tabrakan Mekanis (Crash Protection)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan mahal saat operator menyenggol sensor atau komponen miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih dudukan pegas (<em>spring-loaded mount</em>), penanda garis merah, atau sensor bodi <em>full-metal face</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab #1 kematian sensor induktif di pabrik adalah benturan fisik target yang meleset; desain pengaman meliputi braket lepas-pasang cepat (<em>quick-clamp</em>) dan celah mekanis yang tak mungkin dilanggar. Rujukan inti: [S1] (Annex A dimensi &amp; pemasangan), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor jarak aman mekanis $\Delta d_{\text{crash}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat tanpa tabrakan: $S_{a,\text{eff}} \gt \text{toleransi posisional} + \Delta d_{\text{crash}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika posisi benda bergeser maksimum $\pm 1{,}0\,\text{mm}$ akibat aus rel, pilih celah kerja nominal $3{,}0\,\text{mm}$ pada sensor $S_{a,\text{eff}} = 4{,}5\,\text{mm}$ → hasil: celah tersempit masih $2{,}0\,\text{mm}$ (aman dari tabrakan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan <em>bumper</em> pneumatik penyerap energi besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keandalan desain mekanikal jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sensor berjarak sangat pendek ($S_n=1\,\text{mm}$) untuk palet kayu/baja yang meluncur dengan toleransi posisi $\pm 2\,\text{mm}$.</p>
  </details>

  <details>
  <summary><h3>E. Penandaan Garis Celah, Kalibrasi Cepat, dan Dokumentasi Tag</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pergantian komponen saat <em>shift</em> malam tanpa kesalahan penyetelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat standar penandaan label tag I/O dan jarak nominal pada gambar rakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Memberi kode tag (mis. <code>SQ101</code>), garis cat/tanda gores pada braket penyetel, dan menyimpan lembar referensi $S_a$ dan nomor seri pengganti langsung di pintu panel. Rujukan inti: [S1] (Annex A dimensi &amp; pemasangan), [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format label standar IEC 81346 (<code>-BG</code> untuk sensor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist serah terima: tiap sensor memiliki (1) tag unik, (2) tipe PNP/NPN & NO/NC, (3) jarak kerja target (mm), (4) torsi mur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lini pengemasan memiliki $16$ sensor; dengan label <code>BG101–BG116</code> dan tanda garis celah $3{,}0\,\text{mm}$ → hasil: waktu penggantian satu unit rusak turun dari $25$ menit menjadi $\lt  5$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keteraturan dokumentasi pemeliharaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan <em>troubleshooting</em> dan noise di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel sensor identik tanpa label sehingga teknisi menukar soket dua sensor yang berdekatan saat perbaikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Debounce, Proteksi Noise, dan Interferensi Lintas-Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah paling memusingkan di lapangan: pulsa ganda palsu, gangguan EMI dari motor VFD, <em>crosstalk</em> optik, dan teknik filter perangkat lunak maupun keras.</p>

  <details>
  <summary><h3>A. Debounce Perangkat Keras (RC Filter) vs Perangkat Lunak (Timer PLC)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan pemicuan berulang palsu akibat getaran target atau kontak reed switch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung konstanta waktu $\tau = RC$ dan mengatur waktu debounce PLC tanpa memotong pulsa sah.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kontak reed atau objek yang bergetar saat tiba di depan sensor, sinyal bisa berdenyut $1\text{–}5\,\text{ms}$; filter debounce menahan perubahan status sampai sinyal stabil selama waktu tunda $t_{\text{deb}}$. Rujukan inti: [S1] (Tabel 9–10 EMC), [S3] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu debounce $t_{\text{deb}}$ (ms), waktu tinggal pulsa sah $t_d$ (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: $t_{\text{noise}} \lt t_{\text{deb}} \lt 0{,}5 \, t_d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika getaran berlangsung $2\,\text{ms}$ dan pulsa objek sah berdurasi $t_d = 30\,\text{ms}$ → hasil: pilih $t_{\text{deb}} = 5\,\text{ms}$ (atau RC: $R=1\,\text{k}\Omega, C=4{,}7\,\mu\text{F} \implies \tau = 4{,}7\,\text{ms}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Debounce yang terlalu panjang akan menghilangkan deteksi objek cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan <em>dwell time</em> Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel filter debounce PLC sebesar $20\,\text{ms}$ pada input penghitung pulsa yang durasi objeknya hanya $10\,\text{ms}$.</p>
  </details>

  <details>
  <summary><h3>B. Sumber Gangguan EMI: Kabel Motor VFD, Kontaktor, dan Pemisahan Jalur</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan tegangan induksi elektromagnetik masuk ke kabel sinyal sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan pemisahan jarak tray kabel daya dan kabel sinyal sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Kabel daya motor dengan <em>Variable Frequency Drive</em> (VFD) memancarkan noise frekuensi tinggi $dv/dt$; bila disejajarkan rapat dengan kabel sensor $24\,\text{V DC}$, arus kopling kapasitif memicu input palsu di PLC. Rujukan inti: [S1] (Tabel 9–10 EMC), [S3] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pisah minimum tray kabel $D_{\text{sep}}$ (cm), sudut perpotongan kabel ($90^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Praktik EMC industri: pisahkan kabel sensor dari kabel motor/VFD minimal $D_{\text{sep}} \ge 20\,\text{cm}$ (atau gunakan sekat logam ter-grounding); bila terpaksa bersilangan, silangkan tegak lurus $90^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua kabel sejajar sepanjang $15\,\text{m}$ berjarak $1\,\text{cm}$ menimbulkan noise palsu saat motor start → hasil: pindahkan ke <em>cable duct</em> terpisah sejauh $25\,\text{cm}$ dan gunakan kabel perisai (<em>shielded</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan filter EMC EMI-choke internal VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan panjang kabel di Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel sinyal sensor bersama kabel 3-fasa motor VFD dalam satu bundel <em>cable tie</em> demi kerapian visual.</p>
  </details>

  <details>
  <summary><h3>C. Grounding Perisai Kabel (Shielding) Satu Sisi vs Dua Sisi</h3></summary>
  <p><strong>Catatan:</strong> Membuang energi noise ke tanah tanpa menciptakan <em>ground loop</em> arus rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan kapan perisai kabel dihubungkan ke bumi hanya di sisi panel kontrol.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk gangguan frekuensi rendah dan pencegahan <em>ground loop</em> pada kabel sensor DC standar, hubungkan <em>shield</em> ke bus PE <strong>satu sisi saja (di panel kontrol)</strong> dan biarkan ujung sensor terisolasi. Rujukan inti: [S1] (Tabel 9–10 EMC), [S3] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan beda potensial tanah $\Delta V_{\text{PE}}$ (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip satu sisi: mencegah arus sirkulasi $I_{\text{loop}} = \Delta V_{\text{PE}} / R_{\text{shield}}$ pada perisai kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik dengan dua gedung terpisah berpotensi beda tanah $\Delta V_{\text{PE}} = 0{,}5\,\text{V}$ dan resistansi shield $0{,}2\,\Omega$ → hasil: grounding dua sisi akan memicu arus loop $2{,}5\,\text{A}$ yang justru merusak sinyal; gunakan grounding <strong>satu sisi</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk noise RF sangat tinggi (>MHz), terminasi $360^\circ$ di kedua ujung dipakai sesuai panduan EMC khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 13.B untuk keandalan sinyal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan perisai kabel ke terminal $0\,\text{V}$ sinyal PLC alih-alih ke bus tanah pelindung (PE).</p>
  </details>

  <details>
  <summary><h3>D. Mengatasi Crosstalk pada Sensor Fotoelektrik dan Ultrasonik Berdekatan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cahaya atau bunyi dari sensor A terbaca oleh penerima sensor B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan tiga metode pencegahan: pembalikan posisi TX/RX, jarak pisah, dan sensor berfrekuensi berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Pada <em>through-beam</em> bersebelahan, tukar posisi TX dan RX secara berselang-seling (<em>alternating</em>); pada ultrasonik, gunakan mode sinkronisasi atau multipleks waktu. Rujukan inti: [S1] (Tabel 9–10 EMC), [S3] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut bukaan optik $\theta_o$, jarak pisah minimum $A_{\text{optik}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada jarak $L$, lebar berkas cahaya $\approx 2L\tan(\theta_o/2)$; jarak antar-sumbu sensor harus melebihi lebar tersebut kecuali TX-RX ditukar selang-seling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua pasang <em>through-beam</em> berjarak kerja $L = 1{,}0\,\text{m}$ dengan sudut sebaran $6^\circ$ → hasil: lebar berkas di RX $\approx 2(1000)\tan 3^\circ \approx 105\,\text{mm}$; pasang selang-seling (<code>TX1-RX2</code> di kiri, <code>RX1-TX2</code> di kanan) jika jarak antar-lini $\lt  150\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada katalog teknis anti-crosstalk pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel dengan <em>mutual interference</em> sensor induktif Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang empat sensor fotoelektrik identik sejajar rapat $50\,\text{mm}$ menghadap arah yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Penggunaan Manik Ferit (Ferrite Bead) dan Pelindung Surge TVS</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan lapisan proteksi akhir pada lingkungan industri berat yang rentan petir atau transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih lokasi pemasangan manik ferit dan dioda TVS pada terminal panel.</p>
  <h4>Poin bahasan</h4>
  <p>Manik ferit meredam noise RF frekuensi tinggi (>30 MHz) tanpa mengurangi sinyal DC; dioda TVS (<em>Transient Voltage Suppressor</em>) menjepit lonjakan tegangan transien sangat cepat (nanodetik). Rujukan inti: [S1] (Tabel 9–10 EMC), [S3] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan <em>clamping</em> TVS $V_C$ (mis. $33\text{–}36\,\text{V}$ untuk sistem $24\,\text{V DC}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih TVS: tegangan <em>stand-off</em> $V_{RWM} \ge 28\text{–}30\,\text{V}$ dan $V_C \lt U_{\max,\text{sensor}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem sensor $24\,\text{V DC}$ (toleransi puncak $36\,\text{V}$) → hasil: pasang TVS unidireksional dengan $V_{RWM} = 28\,\text{V}$ di dekat terminal masuk panel untuk meredam transien.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti SPD (<em>Surge Protective Device</em>) utama panel distribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab noise sebelum masuk ke studi kasus terpadu Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang manik ferit di dekat motor berdaya besar alih-alih di dekat terminal input kabel sinyal yang diganggu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Pemilihan Sensor Terpadu pada Tiga Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan seluruh langkah pemilihan dari target hingga wiring pada tiga skenario otomasi nyata: pengisian botol, pengelasan bodi logam, dan mesin CNC.</p>

  <details>
  <summary><h3>A. Kasus 1: Lini Pengisian dan Penutupan Botol Minuman</h3></summary>
  <p><strong>Catatan:</strong> Merancang empat titik deteksi berbeda pada satu konveyor berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis sensor, output, rating IP, dan jarak aman untuk botol bening, tutup logam, level air, dan karton akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Satu lini memerlukan: (1) deteksi botol PET bening, (2) verifikasi tutup aluminium, (3) batas penuh cairan, (4) hitung karton cokelat di ujung. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan konveyor $v = 1{,}0\,\text{m/s}$, area <em>washdown</em> IP69K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prosedur: tentukan tipe deteksi $\to$ hitung $S_{a,\text{eff}}$ $\to$ cek $f_{\text{req}}$ & $t_d$ $\to$ pilih PNP NO/NC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol berdiameter $65\,\text{mm}$ dengan celah $35\,\text{mm}$ pada $1{,}0\,\text{m/s}$ → hasil: $f_{\text{req}}=10\,\text{Hz}$, $t_d=65\,\text{ms}$; gunakan (1) <em>retro-reflective</em> objek bening, (2) induktif Factor 1, (3) kapasitif menembus dinding, (4) fotoelektrik BGS.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aspek pemilihan dan wiring sensor; pemrograman urutan katup ada di buku PLC.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2, 3, 5, 6, 7, 8, dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu jenis sensor diffuse standar untuk seluruh keempat titik deteksi di lini minuman.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Sel Pengelasan Robotik Pelat Baja</h3></summary>
  <p><strong>Catatan:</strong> Memilih sensor tahan medan las, percikan api, dan getaran berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi pilihan sensor <em>weld-immune</em> dan proteksi kabel PUR/PTFE di sel las.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga posisi deteksi: pelat hadir di <em>jig</em>, klem pneumatik terkunci, dan lengan penjepit kembali ke <em>home</em>. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus las $10\,\text{kA}$, jarak minimal sensor ke elektroda $120\,\text{mm}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat utama: <em>weld-immune</em>, <em>PTFE-coated</em>, konektor M12 logam, dan NC untuk batas keamanan posisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelat baja $2\,\text{mm}$ berada pada jarak celah $3\,\text{mm}$ → hasil: pilih induktif <em>weld-immune</em> M18 ($S_n=8\,\text{mm}, S_a=6{,}48\,\text{mm}$) berlapis PTFE dengan braket pelindung percikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem <em>safety light curtain</em> penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan aplikasi Bab 11.E dan 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang reed switch plastik biasa tanpa perisai di samping penjepit las.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Mesin Perkakas CNC (Chip Logam dan Coolant)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi penumpukan geram aluminium/baja dan cipratan cairan pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor induktif <em>full-metal face</em> dan posisi pemasangan agar tidak tertipu geram.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor posisi pintu otomatis, <em>home switch</em> sumbu X/Y/Z, dan deteksi palet di meja berputar. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cipratan <em>coolant</em> sintetis, suhu puncak $+55^\circ\text{C}$, getaran meja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pencegahan geram: pilih sensor yang tidak peka serpihan tipis (induktif <em>chip-immune</em>) atau pasang menghadap ke samping/bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sumbu Z CNC berkecepatan $0{,}2\,\text{m/s}$, bendera baja lebar $w_t=10\,\text{mm}$ → hasil: $t_d = 50\,\text{ms}$ (aman dibaca input kontroler ber-scan $4\,\text{ms}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas ketepatan <em>repeatability</em> mikrometer skala tinggi memakai <em>glass scale</em>, bukan proximity switch.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.E dan 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor induktif menghadap lurus ke atas di lantai meja CNC hingga tertutup tumpukan geram.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan Anggaran Daya Catu 24 V DC Seluruh Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan arus seluruh sensor dalam satu studi kasus lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun tabel beban arus dan memilih ukuran PSU panel dengan cadangan $30\%$.</p>
  <h4>Poin bahasan</h4>
  <p>Rekapitulasi $I_0$, $I_L$, dan beban relay bantu seluruh sensor dari Kasus 1–3. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor cadangan desain ($\ge 1{,}3\times$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_{\text{PSU,min}} = 1{,}3 \sum (I_0 + I_L)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika total beban $32$ sensor + $8$ relay adalah $1{,}1\,\text{A}$ → hasil: $I_{\text{PSU,min}} = 1{,}3\times 1{,}1 = 1{,}43\,\text{A}$ (pilih PSU standar $24\,\text{V DC}, 2{,}5\,\text{A}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan beban PLC CPU, HMI, atau katup solenoid besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perhitungan Bab 9.B ke level mesin penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih catu daya pas-pasan tanpa cadangan arus sehingga tegangan drop saat seluruh sensor menyala serentak.</p>
  </details>

  <details>
  <summary><h3>E. Audit Kepatuhan Spesifikasi (Design Review Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa akhir sebelum pembelian (<em>BOM release</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi 10 item kunci tiap baris <em>Bill of Materials</em> sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan: (1) tipe A/C/D/U, (2) $S_{a,\text{eff}}$, (3) $f_{\max}$, (4) $t_d$, (5) PNP/NPN, (6) NO/NC, (7) 2/3/4-kawat, (8) IP rating, (9) suhu & kabel, (10) konektor. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status lolos/revisi tiap item BOM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rilis BOM: $0$ item tidak terverifikasi pada kesepuluh parameter wajib.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit satu baris BOM sensor induktif M12 ($S_n = 4\,\text{mm}$) untuk target baja tahan karat 304 ($k_{\text{mat}} = 0{,}75$, jarak kerja $3\,\text{mm}$) → hasil: $S_{a,\text{eff}} = 0{,}81(4)(0{,}75) = 2{,}43\,\text{mm} \lt 3{,}0\,\text{mm}$ (<strong>REVISI</strong>: persempit celah ke $\le 2{,}4\,\text{mm}$ atau naikkan ukuran sensor).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai templat review praktis sebelum pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk <em>troubleshooting</em> di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memesan puluhan sensor berdasarkan diameter ulir M18 tanpa memeriksa faktor reduksi dan tipe PNP/NPN.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Diagnosis Gangguan dan Troubleshooting di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu teknisi mendiagnosis gejala umum sensor mati, nyala terus (<em>stuck ON</em>), berkedip tak stabil, hingga pembacaan input PLC meleset dengan multimeter.</p>

  <details>
  <summary><h3>A. Pohon Keputusan Diagnosis: Sensor Mati Total (Always OFF)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri kegagalan secara berurutan dari sumber daya hingga celah fisik target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan penyebab catu daya putus, kabel tertukar, celah terlalu jauh, atau kerusakan internal sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan uji cepat: (1) cek LED power hijau & tegangan BN-BU ($24\,\text{V}$), (2) cek benda uji standar baja lunak dekat muka sensor, (3) ukur tegangan BK-BU ($\approx 22\,\text{V}$ PNP ON). Rujukan inti: [S1], [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan kerja normal BN-BU: $20\text{–}28\,\text{V DC}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $U_{BN-BU} \lt 10\,\text{V}$, masalah ada di catu daya/sekering, bukan di sensornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor PNP tidak menyalakan <code>I0.0</code>; terukur BN-BU $= 24{,}1\,\text{V}$, LED kuning menyala, BK-BU $= 23{,}0\,\text{V}$, tetapi di terminal PLC $= 0\,\text{V}$ → hasil: <strong>kabel sinyal hitam putus di tengah jalur</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Lakukan pengukuran dengan prosedur keselamatan tegangan rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali standar warna Bab 8.B dan ambang PLC Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti sensor baru tanpa mengukur apakah tegangan $+24\,\text{V}$ sebenarnya sudah putus di sekering.</p>
  </details>

  <details>
  <summary><h3>B. Diagnosis Gejala Nyala Terus (Always ON / Stuck ON)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pemicuan palsu dari logam sekitar, sisa residu, atau arus bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mendiagnosis tiga penyebab tersering <em>stuck ON</em> pada masing-masing tipe sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Induktif: tipe non-flush dipasang terlalu rapat di logam; Kapasitif: tumpukan debu lembap atau kalibrasi terlalu peka; Fotoelektrik: latar terang masuk di luar jarak potong atau mode LO/DO terbalik. Rujukan inti: [S1], [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor terukur $I_r$ (mA), celah bebas logam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji isolasi cepat: lepaskan sensor dari braket ke udara bebas; bila LED kuning tetap menyala tanpa target, sensor rusak atau terkontaminasi residu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor induktif M12 non-flush menyala terus meski target dijauhkan; saat dilepas dari pelat baja, LED langsung mati → hasil: <strong>pelat dudukan memasuki zona bebas logam</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup gejala elektrik (hubung singkat transistor ke $+24\,\text{V}$).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 2.C dan Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sensor <em>stuck ON</em> pasti rusak internal sebelum melepasnya dari dudukan logam.</p>
  </details>

  <details>
  <summary><h3>C. Diagnosis Berkedip Tak Stabil (Flickering / Chattering)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penyebab mekanis (getaran) dari penyebab elektrik (noise / jatuh tegangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai osiloskop atau mode <em>min/max</em> multimeter untuk menangkap <em>dip</em> tegangan catu.</p>
  <h4>Poin bahasan</h4>
  <p>Periksa apakah benda berada di batas ambang $S_n$ (bukan di dalam $S_a$), adanya getaran braket, <em>crosstalk</em> sensor tetangga, atau gangguan EMI saat motor VFD beroperasi. Rujukan inti: [S1], [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan <em>ripple</em> catu daya maksimum ($\le 10\%$ Vpp).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika <em>flickering</em> hanya muncul saat motor besar start, curigai noise EMI atau <em>voltage dip</em> catu daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penghitung botol melonjak dua kali tiap botol lewat ($200$ terbaca untuk $100$ botol fisik) → hasil: periksa <strong>getaran target di tepi batas deteksi</strong> atau tambahkan debounce $t_{\text{deb}} = 5\,\text{ms}$ (Bab 13.A).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis spektrum FFT osiloskop lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 1.D (histeresis) dan Bab 13 (debounce/EMI).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah filter debounce sangat besar untuk menyembunyikan celah pemasangan yang sebenarnya meleset jauh.</p>
  </details>

  <details>
  <summary><h3>D. Pengujian Cepat Menggunakan Multimeter (PNP vs NPN)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tipe sensor tak berlabel di gudang suku cadang dalam waktu 60 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah sensor misterius bertipe PNP/NPN dan NO/NC hanya dengan catu $24\,\text{V}$ dan voltmeter.</p>
  <h4>Poin bahasan</h4>
  <p>Sambungkan BN ke $+24\,\text{V}$ dan BU ke $0\,\text{V}$ dengan resistor uji $10\,\text{k}\Omega$ dari BK ke $0\,\text{V}$: bila tegangan BK naik ke $\approx 23\,\text{V}$ saat ada target, berarti <strong>PNP NO</strong>. Rujukan inti: [S1], [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistor uji beban $R_{\text{uji}} = 10\,\text{k}\Omega$ ($0{,}25\,\text{W}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel uji: ukur BK–BU ($+24\,\text{V}$ saat aktif $\to$ PNP); ukur BN–BK ($+24\,\text{V}$ saat aktif $\to$ NPN).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Resistor dipasang BK–BU; tanpa target terbaca $0{,}1\,\text{V}$, dengan target terbaca $22{,}8\,\text{V}$ → hasil: sensor dipastikan bertipe <strong>PNP NO</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menguji langsung arus tanpa resistor jika belum yakin tipenya (meski kebanyakan punya proteksi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur wajib di bengkel perawatan pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur terminal keluaran <em>open-collector</em> PNP/NPN dalam kondisi mengambang tanpa resistor beban.</p>
  </details>

  <details>
  <summary><h3>E. Pencatatan Log Kegagalan dan Analisis Akar Masalah (MTBF)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah perbaikan reaktif menjadi perbaikan permanen berbasis data kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MTBF sederhana dan mengklasifikasikan kegagalan fisik vs kegagalan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pencatatan posisi tag, tanggal, gejala, akar masalah (tabrakan, kabel putus, residu, salah spesifikasi), dan tindakan korektif. Rujukan inti: [S1], [S3] (Bab 2 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF (<em>Mean Time Between Failures</em>) $= \frac{\text{Total jam operasi}}{\text{Jumlah kegagalan}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $1$ sensor gagal $3$ kali dalam $4500$ jam → MTBF $= 1500$ jam (indikasi masalah desain pemasangan, bukan umur komponen).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor M18 di ujung konveyor patah $4$ kali setahun akibat benturan palet → hasil: akar masalah adalah <strong>ketiadaan crash protection</strong>, solusinya braket mundur + sensor $S_n$ lebih panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar pemeliharaan keandalan; tidak masuk ke analisis Weibull.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sisi operasional sebelum masuk ke latihan komprehensif Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus mengganti merek sensor baru ketika penyebab utamanya adalah benturan mekanis yang berulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Perancangan, Perhitungan, dan Verifikasi Wiring</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan lokakarya latihan bertingkat untuk menguji perhitungan faktor reduksi, <em>dwell time</em>, arus bocor, dan pembagian catu daya panel.</p>

  <details>
  <summary><h3>A. Level 1: Hitungan Jarak Aman Sa dengan Faktor Reduksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian pemilihan celah pemasangan untuk tiga jenis logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung $S_{a,\text{eff}}$ untuk baja tahan karat 304, kuningan, dan tembaga.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal berangka nyata memakai tabel Bab 2.B dan aturan $S_a = 0{,}81 S_n k_{\text{mat}}$. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor reduksi tipikal $k_{\text{mat}}$: SS304 ($0{,}75$), kuningan ($0{,}45$), tembaga ($0{,}30$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_{a,\text{eff}} = 0{,}81 \, S_n \, k_{\text{mat}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor M30 memiliki $S_n = 15\,\text{mm}$ untuk mendeteksi tembaga ($k_{\text{mat}} = 0{,}30$) → hasil: $S_{a,\text{eff}} = 0{,}81\times 15\times 0{,}30 = 3{,}645\,\text{mm}$. Latihan mandiri: hitung $S_{a,\text{eff}}$ sensor M12 ($S_n = 4\,\text{mm}$) untuk target kuningan ($k_{\text{mat}} = 0{,}45$) → kunci: $0{,}81\times 4\times 0{,}45 = 1{,}46\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Target memenuhi ukuran standar $L_{\text{std}}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1.C dan Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $0{,}81$ sehingga langsung mengalikan $S_n \times k_{\text{mat}}$.</p>
  </details>

  <details>
  <summary><h3>B. Level 2: Hitungan Kecepatan Konveyor, Frekuensi, dan Waktu Tinggal</h3></summary>
  <p><strong>Catatan:</strong> Menguji verifikasi gabungan $f_{\text{req}}$ dan $t_d$ terhadap waktu respons sensor dan PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah input digital PLC standar cukup atau wajib memakai <em>high-speed counter</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi kasus ukuran target tipis, kecepatan tinggi, dan rasio celah sempit. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter $(v, w_t, w_g, t_r, T_{\text{scan}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{req}} = v/(w_t+w_g)$ dan $t_d = w_t/v \ge 2(t_r + T_{\text{scan}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konveyor $v = 2{,}5\,\text{m/s}$, pelat $w_t = 15\,\text{mm}$, celah $w_g = 35\,\text{mm}$, $t_r = 1\,\text{ms}$, $T_{\text{scan}} = 5\,\text{ms}$ → hasil: $f_{\text{req}} = 50\,\text{Hz}$, $t_d = 6\,\text{ms} \lt 2(6) = 12\,\text{ms}$ (PLC biasa <strong>gagal</strong>, wajib <em>high-speed counter</em>). Latihan mandiri: jika konveyor melambat ke $v = 0{,}8\,\text{m/s}$ dengan $w_t = 20\,\text{mm}$, $w_g = 40\,\text{mm}$, $t_r = 1\,\text{ms}$, dan $T_{\text{scan}} = 4\,\text{ms}$, apakah PLC biasa cukup? → kunci: $f_{\text{req}} = 13{,}3\,\text{Hz}$, $t_d = 25\,\text{ms} \ge 2(5) = 10\,\text{ms}$ (<strong>cukup</strong>).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi gerakan tanpa selip.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 7.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa $50\,\text{Hz}$ aman untuk sensor tanpa memeriksa apakah <em>dwell time</em> cukup untuk <em>scan time</em> PLC.</p>
  </details>

  <details>
  <summary><h3>C. Level 3: Perancangan Resistor Bleed dan Antarmuka 2-Kawat</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan pengamanan arus bocor agar PLC tidak terkunci ON.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan nilai resistansi dan rating daya resistor <em>bleed</em> yang aman.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan $R_b$ paralel input PLC agar $U_{\text{off}} \lt  5\,\text{V}$ namun daya saat ON $P = U^2/R_b$ tidak membakar resistor. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tegangan mati $U_{\text{off,PLC}} = 5\,\text{V}$, daya resistor $P$ (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P = \frac{(U_s - U_d)^2}{R_b}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor 2-kawat ($I_r = 1{,}5\,\text{mA}, U_d = 5\,\text{V}$) pada $24\,\text{V DC}$ menuju input PLC impedansi tinggi ($12\,\text{k}\Omega$); dipasang $R_b = 3{,}9\,\text{k}\Omega$ → hasil: $R_{\text{tot}} = 2{,}94\,\text{k}\Omega$, $U_{\text{off}} = 4{,}42\,\text{V} \lt 5\,\text{V}$, dan daya saat ON $P = 19^2/3900 = 0{,}09\,\text{W}$ (pakai resistor $0{,}5\,\text{W}$). Latihan mandiri: jika $I_r = 1{,}8\,\text{mA}$ pada $R_{\text{PLC}} = 12\,\text{k}\Omega$ dan $R_b = 3{,}3\,\text{k}\Omega$, tentukan $U_{\text{off}}$ → kunci: $R_{\text{tot}} = 2{,}59\,\text{k}\Omega$, $U_{\text{off}} = 4{,}66\,\text{V} \lt 5\,\text{V}$ (aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi nilai standar E12/E24.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 9.A dan Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor $1/4\,\text{W}$ tepat di batas disipasinya tanpa margin termal.</p>
  </details>

  <details>
  <summary><h3>D. Level 4: Latihan Skematik Wiring 4-Kawat Komplementer dan Diagnostik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel sambungan pin M12 hingga logika deteksi putus kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 4 inti kabel ke terminal PLC dan menuliskan persamaan alarm kabel putus.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi konvensi warna IEC (BN/BU/BK/WH), jenis kartu <em>sinking</em>, dan pemeriksaan XOR. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin 1=BN, 2=WH, 3=BU, 4=BK.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alarm: $\text{Fault} = \overline{X_{\text{NO}} \oplus X_{\text{NC}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor 4-kawat PNP terhubung normal saat target hadir → hasil: <code>I0.0</code> (BK/NO) $= 1$ dan <code>I0.1</code> (WH/NC) $= 0$ (XOR $= 1$, sistem sehat). Latihan mandiri: apa arti kondisi <code>I0.0</code> $= 0$ dan <code>I0.1</code> $= 0$ selama $200\,\text{ms}$? → kunci: XOR $= 0$, memicu alarm <em>wire-break</em> atau catu sensor putus.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian diskret standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 8.B dan Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kabel Putih dan Hitam sehingga logika di PLC terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan Audit Galat Gambar Wiring Panel</h3></summary>
  <p><strong>Catatan:</strong> Menemukan lima kesalahan sengaja pada sebuah skematik panel otomasi fiktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi dan memperbaiki kesalahan PNP/NPN, tanpa dioda flyback, seri berlebih, dan kabel tak berlabel.</p>
  <h4>Poin bahasan</h4>
  <p>Studi meja pemeriksaan skematik sebelum perakitan panel dimulai. Rujukan inti: [S1], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar kesalahan klasik wiring industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan checklist 10 parameter dari Bab 14.E untuk memeriksa setiap baris skematik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skematik menampilkan sensor NPN masuk ke kartu PLC <em>common 0 V</em> → hasil: <strong>gagal baca</strong>; perbaikan: ganti ke sensor PNP atau ubah <em>common</em> kartu PLC ke $+24\,\text{V}$ (bila didukung). Latihan mandiri: sebuah katup solenoid $24\,\text{V DC}/0{,}6\,\text{A}$ dihubungkan langsung ke output sensor (batas $200\,\text{mA}$) tanpa dioda <em>flyback</em>; sebutkan dua perbaikan wajib → kunci: (1) sisipkan relay antarmuka berkapasitas $\ge 1\,\text{A}$ dan (2) pasang dioda <em>flyback</em> (mis. 1N4007) antiparalel pada koil.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan penutup sebelum masuk ke tren modern Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi audit lapangan sebenarnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan solenoid besar tersambung langsung ke kabel hitam sensor tanpa relay bantu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Transisi Menuju Sensor Cerdas: IO-Link dan Diagnostik Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara ringkas bagaimana kabel 3-kawat sensor standar yang sudah dipahami dapat ditingkatkan ke komunikasi digital titik-ke-titik IO-Link (IEC 61131-9).</p>

  <details>
  <summary><h3>A. Arsitektur IO-Link di Atas Kabel 3-Kawat Standar</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa IO-Link tidak memerlukan kabel khusus berpelindung mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan fungsi Pin 1, Pin 3, dan Pin 4 (C/Q) pada konektor M12 standar.</p>
  <h4>Poin bahasan</h4>
  <p>Protokol komunikasi serial dua arah ($4{,}8 / 38{,}4 / 230{,}4\,\text{kbps}$) berjalan langsung di atas kabel 3-kawat biasa (BN, BU, BK) tanpa perisai untuk panjang hingga $20\,\text{m}$. Rujukan inti: [S1], [S3] (antarmuka digital PLC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kabel maks $20\,\text{m}$, standar IEC 61131-9.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pin 4 berfungsi ganda: mode <strong>SIO</strong> (sakelar ON/OFF biasa) atau mode <strong>IO-Link</strong> (data digital proses + diagnostik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu sensor fotoelektrik IO-Link mengirim status deteksi ($1$ bit) sekaligus nilai intensitas pantul <em>excess gain</em> ($16$ bit) lewat kabel M12 3-kawat yang sama → hasil: tidak perlu kabel analog tambahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; pemrograman GSDML/IODD penuh dibahas di buku jaringan industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali wiring 3-kawat Bab 9.B ke masa depan pabrik cerdas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kabel IO-Link adalah protokol fieldbus multi-drop seperti Profibus/CAN, padahal ia murni titik-ke-titik ke master.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi Parameter Jarak Jauh dan Penggantian Plug-and-Play</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan keharusan memutar sekrup potensiometer manual saat penggantian sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana fitur <em>data storage</em> di IO-Link Master otomatis mengunduh setelan ke sensor baru.</p>
  <h4>Poin bahasan</h4>
  <p>Saat sensor rusak diganti dengan unit baru sejenis, master mendeteksi ID perangkat dan menulis ulang titik potong $S_{\text{cut}}$, histeresis, dan mode NO/NC secara otomatis. Rujukan inti: [S1], [S3] (antarmuka digital PLC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>File deskripsi perangkat <strong>IODD</strong> (<em>IO Device Description</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu pergantian turun mendekati waktu cabut-pasang konektor M12 tanpa penyetelan ulang mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lini kemasan dengan $3$ ukuran botol berbeda, PLC mengubah $S_{\text{cut}}$ BGS dari $120\,\text{mm}$ ke $180\,\text{mm}$ lewat IO-Link dalam $\lt  50\,\text{ms}$ → hasil: pergantian resep tanpa intervensi operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsep manfaat operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan fleksibilitas dari kalibrasi manual Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fitur penyimpanan otomatis bekerja lintas merek berbeda tanpa penyesuaian IODD.</p>
  </details>

  <details>
  <summary><h3>C. Pemeliharaan Prediktif: Alarm Kotor Lensa dan Suhu Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan data kualitas sinyal sebelum mesin benar-benar berhenti akibat gagal deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan penggunaan indikator <em>excess gain</em> digital untuk penjadwalan pembersihan lensa.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor fotoelektrik biasa hanya memberi tahu <code>1/0</code>; sensor cerdas memberi peringatan dini (<em>pre-failure alert</em>) saat debu menurunkan margin optik di bawah $50\%$. Rujukan inti: [S1], [S3] (antarmuka digital PLC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang peringatan dini <em>excess gain</em> (mis. $E_G \lt 2{,}0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $E_G$ turun dari $8{,}0$ menjadi $2{,}0$ dalam $14$ hari → jadwalkan pembersihan lensa sebelum menyentuh batas gagal $1{,}0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor memancarkan bit <code>Cleaning Required</code> saat pantulan reflektor turun ke $35\%$ → hasil: tim perawatan membersihkan lensa saat jeda istirahat, mencegah <em>downtime</em> tak terduga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model <em>machine learning</em> prediktif awan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi log pemeliharaan Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan bit diagnostik di PLC sehingga peringatan kotor terabaikan sampai mesin berhenti.</p>
  </details>

  <details>
  <summary><h3>D. Menimbang Biaya vs Manfaat: Sensor Diskret vs IO-Link</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kapan tetap memakai sensor diskret biasa dan kapan naik ke IO-Link.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya awal per titik I/O terhadap penghematan waktu <em>changeover</em> dan <em>downtime</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor diskret biasa tetap lebih ekonomis untuk tugas sederhana ON/OFF yang jarang diubah; IO-Link unggul pada mesin multi-resep, lingkungan kotor, dan panel padat. Rujukan inti: [S1], [S3] (antarmuka digital PLC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tambahan modul <em>IO-Link Master</em> per $4$ atau $8$ kanal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan seleksi sederhana: pilih IO-Link bila frekuensi ganti resep tinggi atau akses fisik sensor sulit dijangkau untuk kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $2$ sensor batas pintu panel sederhana yang tak pernah berubah → hasil: tetap pakai sensor diskret PNP standar (lebih hemat dan sederhana).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis keputusan praktis tingkat pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sisi pemilihan teknologi sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan semua sakelar batas sederhana di mesin kecil menjadi IO-Link tanpa manfaat diagnostik yang dipakai.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Standar Terkait dan Kompatibilitas ke Depan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta standar internasional yang mengawal keandalan sensor kedekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengenali peran IEC 60947-5-2, IEC 61131-2, IEC 61131-9, IEC 60529, dan ISO 20653.</p>
  <h4>Poin bahasan</h4>
  <p>Keterkaitan seluruh standar yang telah dikutip sepanjang buku agar mudah dirujuk ulang saat audit spesifikasi atau pengadaan. Rujukan inti: [S1], [S3] (antarmuka digital PLC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima standar inti industri sensor kedekatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kepatuhan lintas standar memastikan sensor lintas merek dapat saling menggantikan di lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cocokkan empat kebutuhan—(a) jarak $S_a$, (b) IP69K, (c) input PLC $24\,\text{V}$, (d) IO-Link → hasil: (a) IEC 60947-5-2, (b) ISO 20653, (c) IEC 61131-2, (d) IEC 61131-9.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan peta standar tanpa menyalin isi penuh klausul.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan sintesis penutup pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan versi tahun standar (mis. memakai edisi 2007 lama yang belum mengatur tipe D BGS secara lengkap).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Instalasi Andalan dan Peta Belajar Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum sepuluh prinsip emas pemasangan proximity switch industri dan memetakan kelanjutan studi ke buku PLC, persepsi robot, dan elektronika.</p>

  <details>
  <summary><h3>A. Sepuluh Prinsip Emas Pemilihan dan Pemasangan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Mengemas intisari seluruh 17 bab ke dalam aturan saku siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sepuluh prinsip verifikasi cepat saat meninjau desain atau masalah sensor di pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan aturan: selalu ukur dari $S_a$, terapkan faktor reduksi/koreksi, pisahkan jalur kabel VFD, pasang <em>flyback diode</em>, pilih NC/LO untuk <em>fail-safe</em>, periksa $t_d$, dan beri label tag jelas. Rujukan inti: [S1], [S2], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan 10/10 sebelum mesin diserahkan ke produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh verifikasi: jika satu mesin memenuhi seluruh 10 prinsip, risiko <em>false trigger</em> awal saat <em>commissioning</em> turun drastis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau ulang satu kasus lini pengemasan berisi $10$ sensor dengan daftar 10 prinsip → hasil: temukan celah (mis. tidak ada $R_{\text{bleed}}$ pada 2-kawat) sebelum <em>power-on</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan konseptual dan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan seluruh bab buku secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan mesin ke tim produksi tanpa uji <em>wire-break</em> dan uji margin jarak kerja.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur Komisioning (FAT / SAT) untuk Titik Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol pengujian terstruktur sebelum mesin dikirim dan saat tiba di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun lembar uji komisioning dengan bukti terukur untuk setiap tag sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Uji mekanis (celah aktual dengan <em>feeler gauge</em>), uji elektrik (tegangan BN-BU dan BK-BU), uji fungsi (target tergelap/terkecil), dan uji gagal-aman (cabut konektor). Rujukan inti: [S1], [S2], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi ukur celah ($\pm 0{,}2\,\text{mm}$ dengan <em>feeler gauge</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus SAT: $100\%$ sensor terbaca tepat di HMI/PLC dan respons kabut/cabut kabel sesuai kondisi <em>fail-safe</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji SAT sensor induktif M12 untuk target kuningan ($S_n = 4\,\text{mm},\, k_{\text{mat}} = 0{,}45,\, S_{a,\text{eff}} = 1{,}46\,\text{mm}$) menunjukkan celah aktual $1{,}1\,\text{mm}$ dan tegangan ON $22{,}5\,\text{V}$ → hasil: <strong>LULUS</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian titik sensor, bukan FAT keamanan mesin penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke log perawatan Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji sensor saat mesin diam tanpa menguji deteksi pada kecepatan produksi penuh.</p>
  </details>

  <details>
  <summary><h3>C. Manajemen Suku Cadang Kritis Berbasis Standarisasi</h3></summary>
  <p><strong>Catatan:</strong> Menekan jumlah variasi SKU sensor di gudang pabrik tanpa mengorbankan performa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun strategi standarisasi (mis. 90% PNP, konektor M12, 3-kawat, ukuran M12/M18).</p>
  <h4>Poin bahasan</h4>
  <p>Mengurangi ragam SKU (menyeragamkan merek, polaritas PNP, dan konektor M12) memangkas biaya persediaan serta mempercepat pelatihan teknisi. Rujukan inti: [S1], [S2], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio jumlah SKU terhadap total titik sensor terpasang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target praktis: $\le 1\text{–}2$ keluarga sensor per rentang diameter untuk meminimalkan variasi stok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik memiliki $80$ sensor dengan $22$ SKU berbeda → hasil: konsolidasi ke $6$ SKU standar (M12/M18 PNP M12-connector) memangkas stok cadangan hingga $50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model optimasi inventaris EOQ kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan teknis dengan efisiensi operasional pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sensor unik khusus untuk setiap sub-mesin tanpa memeriksa apakah tipe standar sudah mencukupi.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan Umum Lintas Disiplin saat Kolaborasi Mekanik-Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Mencegah benturan tanggung jawab antara perancang rangka mekanis dan teknisi panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi tiga titik serah terima wajib antara tim mekanik dan elektrik.</p>
  <h4>Poin bahasan</h4>
  <p>Titik rawan: (1) mekanik mendesain lubang flush untuk sensor non-flush, (2) elektrik memasang sensor NPN pada PLC <em>sinking</em>, (3) ketiadaan ruang gerak untuk konektor M12 siku/lurus. Rujukan inti: [S1], [S2], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin ruang belakang sensor ($L_{\text{bodi}} + 40\,\text{mm}$ untuk konektor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan gambar 3D CAD selalu memodelkan volume konektor M12 dan radius tekuk kabel ($5d_{\text{kabel}}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor M18 panjang $60\,\text{mm}$ dipasang di celah dinding $70\,\text{mm}$ → hasil: sisa $10\,\text{mm}$ tidak cukup untuk soket M12 lurus; wajib ganti ke bodi pendek atau soket siku $90^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan koordinasi lintas tim.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 12 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodelkan hanya bodi logam sensor di CAD tanpa memasukkan ruang colokan kabel.</p>
  </details>

  <details>
  <summary><h3>E. Peta Jalan Studi Lanjut Pasca-Buku 43</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku berikutnya sesuai peran rekayasa masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih tiga jalur lanjutan: PLC/SCADA, Persepsi Robot, atau Desain Elektronika Sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Rekomendasi jalur terverifikasi: (1) Buku PLC/SCADA untuk pemrograman logika, timer, dan HSC; (2) Buku 32 (<em>Robotika</em>) untuk persepsi jarak dan fusi sensor; (3) cabang Elektronika untuk desain rangkaian osilator dan penguat sinyal. Rujukan inti: [S1], [S2], [S3], [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan buku dalam cabang Kontrol Mekatronika dan Robotika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator ketuntasan: pembaca siap merancang daftar spesifikasi, wiring, dan proteksi noise untuk sistem sensor diskret $24\,\text{V DC}$ secara mandiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika proyek Anda melibatkan kamera dan LiDAR robot otonom → hasil: lanjutkan ke <strong>Buku 32</strong>; jika melibatkan pemrograman HSC dan IO-Link → hasil: lanjutkan ke rumpun <strong>PLC, SCADA, dan Otomasi Pabrik</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup buku tanpa menambah konsep baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan perjalanan belajar dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung berpindah ke perancangan sensor analog presisi tinggi atau SLAM tanpa menguasai dasar antarmuka digital $24\,\text{V DC}$.</p>
  </details>

</details>
