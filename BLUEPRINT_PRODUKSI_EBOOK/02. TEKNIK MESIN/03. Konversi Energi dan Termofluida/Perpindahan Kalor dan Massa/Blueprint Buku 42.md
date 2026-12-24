<h1>Penukar Panas: LMTD dan NTU-Effectiveness</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 03. Konversi Energi dan Termofluida | Rumpun Perpindahan Kalor dan Massa | Nomor Berkas: Blueprint Buku 42.md (No. 203 pada Tracker Bidang 02).</p>

<p><strong>Ringkasan &amp; Posisi Kurikulum:</strong> Blueprint ini menyajikan cetak biru buku teknik mesin tingkat sarjana dan praktisi mengenai analisis termal, pemilihan, serta perancangan dasar penukar panas dua fluida: klasifikasi dan arsitektur utama (<em>double-pipe</em>, <em>shell-and-tube</em>, pelat bergasket/PHE, dan <em>finned air cooler</em>), neraca energi dan sifat termofisika, metode <em>Log-Mean Temperature Difference</em> (LMTD) dan faktor koreksi <em>F</em> untuk aliran multi-lintasan serta aliran silang, metode efektivitas–NTU (&epsilon;-NTU) untuk evaluasi kinerja tanpa temperatur keluar, koefisien perpindahan kalor menyeluruh (<em>U</em>) dan resistansi termal, korelasi konveksi paksa sisi tabung (Dittus–Boelter, Sieder–Tate, Gnielinski, laminar Graetz) dan sisi cangkang (Kern dan pengantar Bell–Delaware), penurunan tekanan (&Delta;<em>P</em>) dan daya pompa/kipas, mekanisme dan pengelolaan pengotoran (<em>fouling</em>), desain dasar <em>shell-and-tube</em> berstandar TEMA, PHE, <em>finned air cooler</em>, studi kasus industri, pemeliharaan dan keselamatan isolasi energi, <em>troubleshooting</em> serta uji penerimaan kinerja, hingga optimasi tekno-ekonomi siklus hidup.</p>

<p><strong>Batas Cakupan:</strong> Fokus utama berada pada perancangan dan analisis termal–hidrolik penukar panas dua fluida non-refrigerasi. Buku ini <strong>TIDAK</strong> membahas konfigurasi dan pemilihan penukar panas khusus refrigerasi (DX, <em>flooded</em>, kondensor evaporatif) karena menjadi cakupan <strong>Buku 52</strong> (Konversi Energi dan Termofluida), <strong>TIDAK</strong> membahas desain mekanis rinci bejana tekan, perhitungan ketebalan dinding, flens, dan pengelasan penuh menurut ASME BPVC Section VIII Division 1 (hanya dirujuk sebagai konteks batas keselamatan/tekanan desain), serta <strong>TIDAK</strong> membahas optimasi jaringan penukar panas pabrik penuh (<em>Pinch Analysis</em> / HEN).</p>

<p><strong>Konvensi Satuan &amp; Notasi:</strong> Seluruh besaran memakai satuan SI (m, m/s, kg/m<sup>3</sup>, Pa, kPa, N, W, kW, J/(kg&middot;K), W/(m&middot;K), W/(m<sup>2</sup>&middot;K), m<sup>2</sup>&middot;K/W, K) kecuali satuan industri lazim seperti &deg;C untuk beda/skala temperatur praktis dan BWG/NPS untuk referensi standar ukuran tabung. Koma desimal ditulis mengikuti kaidah Bahasa Indonesia baku.</p>

<h2>Daftar Bab Buku 42</h2>

<details>
<summary><h2>Bab 1: Klasifikasi, Fungsi, dan Arsitektur Penukar Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan taksonomi penukar panas industri menurut mekanisme perpindahan kalor, susunan aliran, kerapatan luas permukaan, serta konstruksi mekanis utama sebagai fondasi pemilihan awal.</p>
  <details>
  <summary><h3>A. Klasifikasi berdasarkan mekanisme perpindahan kalor dan jumlah fluida</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penukar panas kontak langsung, rekuperator kontak tak langsung, dan regenerator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan penukar panas ke dalam kategori kontak langsung, kontak tak langsung (rekuperator), dan regenerator beserta contoh penerapannya di industri.</p>
  <h4>Poin bahasan</h4><p>Definisi penukar panas kontak langsung (cooling tower, kondensor barometrik); prinsip rekuperator dua fluida terpisah dinding; regenerator berkala dan rotari; kriteria pemilihan berdasarkan kemurnian fluida dan beda tekanan. Sumber: Shah & Sekulić (2023); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Rekuperator: fluida panas dan dingin mengalir simultan di sisi berlawanan dinding padat. Regenerator: media penyimpan panas (matriks) menyerap kalor lalu melepaskannya secara bergantian. $Q$: laju perpindahan kalor (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) periksa apakah pencampuran fluida diperbolehkan; (2) periksa kontinuitas operasi; (3) tentukan kebutuhan pemisahan tekanan antar-fluida; (4) pilih kategori mekanisme dasar sebelum menetapkan tipe geometri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: minyak pelumas turbin tidak boleh bercampur air pendingin sehingga wajib memakai rekuperator. Latihan: klasifikasikan lima alat proses pabrik (air radiator, kondensor permukaan PLTU, menara pendingin basah, preheater udara Ljungström, dan penukar panas pelat susu).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada klasifikasi konseptual dua fluida; tidak membahas reaktor kimia berjaket maupun penukar panas refrigerasi DX (Buku 52).</p>
  <h4>Keterkaitan</h4><p>Membuka Bab 1 dan menjadi dasar pemilihan tipe pada Bab 12–15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan regenerator dengan rekuperator hanya karena keduanya menaikkan temperatur udara pembakaran.</p>
  </details>
  <details>
  <summary><h3>B. Susunan aliran: paralel, berlawanan, silang, dan multi-lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan geometri lintasan aliran dan dampaknya terhadap beda temperatur efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil temperatur dan karakteristik aliran sejajar (parallel flow), berlawanan arah (counterflow), aliran silang (crossflow), serta multi-lintasan (multipass).</p>
  <h4>Poin bahasan</h4><p>Arah relatif kecepatan kedua fluida; terjadinya temperature cross pada aliran berlawanan; kondisi mixed vs unmixed pada aliran silang; fungsi lintasan ganda pada shell-and-tube. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{h,i}, T_{h,o}$: temperatur masuk/keluar fluida panas (K atau °C); $T_{c,i}, T_{c,o}$: temperatur masuk/keluar fluida dingin; temperature cross: kondisi $T_{c,o} > T_{h,o}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi susunan aliran dari diagram P&ID: gambar sumbu $x$ sepanjang jalur alir, plot $T_h(x)$ dan $T_c(x)$, lalu evaluasi apakah $T_{c,o}$ dapat melampaui $T_{h,o}$ (hanya mungkin pada counterflow atau multi-shell yang memadai).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendinginan minyak 110 °C menjadi 70 °C dengan air 25 °C menjadi 51,79 °C menghasilkan $\Delta T_1 = 58{,}21\text{ K}$ dan $\Delta T_2 = 45{,}00\text{ K}$ pada counterflow. Latihan: sketsa profil temperatur keempat susunan untuk kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya kualitatif dan topologi aliran; rumus LMTD dan faktor koreksi F dibahas pada Bab 3 dan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat analisis LMTD (Bab 3) dan efektivitas-NTU (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran silang selalu sama dengan aliran berlawanan dalam hal kemampuan temperature cross.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi menurut kerapatan luas permukaan dan kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter kerapatan luas $\beta$ dan batas penukar panas kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kerapatan luas perpindahan kalor $\beta$ dan membedakan penukar panas konvensional dari penukar panas kompak.</p>
  <h4>Poin bahasan</h4><p>Definisi area density $\beta = A/V$; ambang tipikal $\beta \ge 700\text{ m}^2/\text{m}^3$ untuk gas-ke-gas kompak; peran sirip (extended surface) untuk mengkompensasi koefisien konveksi gas rendah. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta$: kerapatan luas permukaan ($\text{m}^2/\text{m}^3$); $A$: total luas permukaan perpindahan kalor ($\text{m}^2$); $V$: volume total matriks/inti penukar panas ($\text{m}^3$); $D_h = 4A_c/P_w$: diameter hidraulik (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $A$ total termasuk sisi bersirip jika relevan, bagi dengan volume inti $V$, lalu bandingkan dengan rentang: shell-and-tube 50–100 $\text{m}^2/\text{m}^3$, plate 120–660 $\text{m}^2/\text{m}^3$, plate-fin 700–1500 $\text{m}^2/\text{m}^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inti bersirip dengan $A = 240\text{ m}^2$ dan $V = 0{,}25\text{ m}^3$ memiliki $\beta = 960\text{ m}^2/\text{m}^3$ sehingga tergolong kompak. Latihan: bandingkan $\beta$ untuk radiator otomotif terhadap kondensor cangkang-dan-tabung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur aditif atau kanal mikro secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pembahasan finned air cooler (Bab 14) dan PHE (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan volume ruang luar skid sebagai $V$, bukan volume inti perpindahan kalor.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi utama: pipa ganda, shell-and-tube, pelat, dan bersirip</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan cepat empat arsitektur utama yang menjadi cakupan buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kandidat tipe penukar panas awal berdasarkan tekanan, temperatur, viskositas, kecenderungan pengotoran, dan ruang instalasi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik double-pipe/hairpin, shell-and-tube (TEMA R/C/B), gasketed plate heat exchanger (PHE), dan finned air cooler (API 661/ISO 13706); kelebihan dan keterbatasan masing-masing. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10/11.</p>
  <h4>Definisi &amp; notasi</h4><p>TEMA (Tubular Exchanger Manufacturers Association): standar nomenklatur tiga huruf (misal AES, BEM, AKT) untuk front-end, shell, dan rear-end. Kelas R (berat/migas), C (komersial), B (kimia).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks seleksi awal: bila beban kecil (\lt  150 kW) dan tekanan tinggi pertimbangkan double-pipe; bila fluida bersih, temperatur sedang (\lt  180 °C) dan ruang sempit pertimbangkan PHE; bila beban besar dan tekanan/temperatur ekstrem pilih shell-and-tube.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar panas kilang 2,5 MW pada 4,0 MPa dan 280 °C dipilih tipe shell-and-tube kelas TEMA R. Latihan: tentukan tipe awal untuk tiga skenario pabrik kelapa sawit, pendingin oli hidrolik, dan pemanas udara pembakaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail desain mekanis sambungan las, ketebalan pelat, atau flens menurut ASME BPVC Sec. VIII Div. 1.</p>
  <h4>Keterkaitan</h4><p>Diterapkan lebih rinci pada Bab 12 (shell-and-tube), Bab 13 (PHE), dan Bab 14 (air cooler).</p>
  <h4>Kesalahan umum</h4><p>Memilih PHE bergasket untuk fluida di atas 250 °C atau uap bertekanan tinggi melampaui batas elastomer.</p>
  </details>
  <details>
  <summary><h3>E. Datasheet proses dan informasi minimum perancangan</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan input yang wajib tersedia sebelum memulai perhitungan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa data proses minimum untuk sizing dan rating penukar panas.</p>
  <h4>Poin bahasan</h4><p>Laju alir massa, temperatur masuk/keluar, tekanan operasi/desain, sifat termofisika ($c_p, \rho, \mu, k, \text{Pr}$), fouling allowance yang diizinkan, batas penurunan tekanan $\Delta P_{\text{max}}$, dan klasifikasi fluida berbahaya. Sumber: API 660 (2015); ISO 16812:2019.</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}$: laju alir massa (kg/s); $c_p$: kalor jenis tekanan konstan (J/(kg·K)); $\Delta P_{\text{max}}$: penurunan tekanan maksimum yang diizinkan (Pa atau kPa); $R_f$: resistansi pengotoran ($\text{m}^2\cdot\text{K/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kelengkapan datasheet: (1) lakukan uji neraca energi $\dot{m}_h c_{p,h} \Delta T_h = \dot{m}_c c_{p,c} \Delta T_c$; (2) tetapkan margin fouling dan $\Delta P$; (3) tandai bila ada perubahan fasa atau fluida korosif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: datasheet minyak $\dot{m}_h = 2{,}0\text{ kg/s}$, $c_{p,h} = 2100\text{ J/(kg}\cdot\text{K)}$, $110\to 70\text{ °C}$ memberi $Q = 168.000\text{ W}$ sehingga air $1{,}5\text{ kg/s}$ ($c_{p,c}=4180\text{ J/(kg}\cdot\text{K)}$) keluar pada $51{,}79\text{ °C}$. Latihan: audit sebuah datasheet yang memiliki selisih neraca energi 8%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penyusunan spesifikasi pengadaan (requisition) atau dokumen kontrak EPC penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik masuk numerik langsung ke Bab 2 (Neraca Energi dan Sifat Fluida).</p>
  <h4>Kesalahan umum</h4><p>Memulai perhitungan luas $A$ memakai sifat fluida pada temperatur masuk saja tanpa mengevaluasi temperatur rata-rata bulk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Neraca Energi, Kapasitas Laju Panas, dan Sifat Termofisika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan persamaan konservasi energi satu dimensi, definisi kapasitas laju panas $C$ dan rasionya $C_r$, serta strategi pemilihan sifat termofisika pada temperatur film/bulk.</p>
  <details>
  <summary><h3>A. Hukum Pertama Termodinamika untuk volume atur penukar panas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan beban kalor $Q$ dari neraca energi tunak adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dan menerapkan persamaan neraca energi volume atur untuk fluida satu fasa dan dua fasa.</p>
  <h4>Poin bahasan</h4><p>Asumsi aliran tunak (steady-state), selubung luar adiabatik, perubahan energi kinetik dan potensial diabaikan, tidak ada kerja poros. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = \dot{m}_h (h_{h,i} - h_{h,o}) = \dot{m}_c (h_{c,o} - h_{c,i})$; $h$: entalpi spesifik (J/kg); untuk satu fasa dengan $c_p$ konstan: $Q = \dot{m}_h c_{p,h}(T_{h,i}-T_{h,o}) = \dot{m}_c c_{p,c}(T_{c,o}-T_{c,i})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi satuan ke SI (W, kg/s, J/(kg·K), K). Untuk uap jenuh mengembun atau cairan mendidih pada tekanan konstan, gunakan $\dot{m} h_{fg}$ sebagai pengganti $\dot{m} c_p \Delta T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\dot{m}_h = 2{,}0\text{ kg/s}$, $c_{p,h} = 2100\text{ J/(kg}\cdot\text{K)}$, $\Delta T_h = 40\text{ K}$ menghasilkan $Q = 168\text{ kW}$. Dengan $\dot{m}_c = 1{,}5\text{ kg/s}$ dan $c_{p,c} = 4180\text{ J/(kg}\cdot\text{K)}$, kenaikan temperatur air adalah $26{,}79\text{ K}$. Latihan: hitung $Q$ dan laju aliran uap jenuh bila kalor laten $h_{fg} = 2257\text{ kJ/kg}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kehilangan panas ke lingkungan atau reaksi kimia eksoterm/endoterm.</p>
  <h4>Keterkaitan</h4><p>Digunakan di seluruh perhitungan sizing LMTD (Bab 3) dan rating NTU (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan kJ/s dengan W atau melupakan bahwa $\Delta T$ dalam °C identik dengan K sedangkan $T$ mutlak tidak.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas laju panas, rasio kapasitas, dan laju perpindahan kalor maksimum</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $C_h, C_c, C_{\min}, C_{\max}, C_r$, dan $Q_{\max}$ untuk analisis sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan fluida $C_{\min}$ dan $C_{\max}$, menghitung $C_r$, serta menetapkan batas termodinamika $Q_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Makna fisik fluida yang mengalami perubahan temperatur lebih besar ($C_{\min}$); kasus khusus perubahan fasa ($C_{\max} \to \infty$, sehingga $C_r = 0$); kasus balanced counterflow ($C_r = 1$). Sumber: Bergman dkk. (2018); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_h = \dot{m}_h c_{p,h}$, $C_c = \dot{m}_c c_{p,c}$ (W/K); $C_{\min} = \min(C_h, C_c)$; $C_{\max} = \max(C_h, C_c)$; $C_r = C_{\min}/C_{\max} \in [0, 1]$; $Q_{\max} = C_{\min}(T_{h,i} - T_{c,i})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C_h$ dan $C_c$, identifikasi yang lebih kecil sebagai $C_{\min}$, hitung $C_r$, lalu evaluasi $Q_{\max}$. Pastikan $Q_{\text{aktual}} \le Q_{\max}$ sebagai uji kewajaran termodinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari Bab 2A, $C_h = 4200\text{ W/K}$ dan $C_c = 6270\text{ W/K}$, sehingga $C_{\min} = 4200\text{ W/K}$, $C_r = 4200/6270 = 0{,}6699$, dan $Q_{\max} = 4200(110 - 25) = 357.000\text{ W}$. Latihan: hitung $Q_{\max}$ untuk kondensor uap jenuh 100 °C dengan air pendingin 25 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk dua fluida tanpa pencabangan aliran internal.</p>
  <h4>Keterkaitan</h4><p>Parameter inti pada seluruh korelasi efektivitas-NTU (Bab 5–6).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $Q_{\max}$ menggunakan $C_{\max}$ sehingga menghasilkan nilai yang melanggar Hukum Kedua Termodinamika.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan temperatur sifat termofisika dan viskositas dinding</h3></summary>
  <p><strong>Catatan:</strong> Menangani variasi $c_p, \rho, \mu, k$ terhadap temperatur terutama pada minyak dan fluida kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi sifat fluida pada temperatur rata-rata bulk $T_m$ dan menerapkan faktor koreksi viskositas Sieder–Tate.</p>
  <h4>Poin bahasan</h4><p>Definisi $T_m = (T_i + T_o)/2$; efek perubahan viskositas tajam pada minyak pelumas; koreksi $(\mu/\mu_s)^{0{,}14}$ pada konveksi dan faktor gesek; iterasi pembaruan sifat. Sumber: Bergman dkk. (2018); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{h,m} = (T_{h,i}+T_{h,o})/2$; $\mu_s$: viskositas dinamik fluida pada temperatur permukaan dinding $T_s$ (Pa·s); faktor koreksi viskositas: $(\mu/\mu_s)^{0{,}14}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika temperatur keluar belum diketahui (rating), tebak $T_o$, hitung $T_m$, ambil sifat fluida dari tabel terverifikasi, hitung $h$, $U$, dan $T_o$ baru, lalu ulangi hingga $|\Delta T_o| \lt 0{,}5\text{ K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: minyak pada $T_m = 90\text{ °C}$ didinginkan dinding $T_s = 60\text{ °C}$ memiliki $\mu/\mu_s \lt 1$, sehingga koefisien perpindahan kalor turun dibanding pemanasan. Latihan: rancang skema iterasi sifat untuk fluida berviskositas tinggi pada tiga langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluida non-Newtonian (pseudoplastik/dilatan).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam korelasi konveksi Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan $\mu$ dan $\mu_s$ saat mendinginkan minyak berat sehingga ukuran penukar panas menjadi kurang (undersized).</p>
  </details>
  <details>
  <summary><h3>D. Profil temperatur dinding dan kasus fluida isotermal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan resistansi termal kedua sisi dengan temperatur permukaan dinding pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi temperatur dinding pipa $T_s$ dan mengenali perilaku asimtotik saat satu sisi mengalami perubahan fasa.</p>
  <h4>Poin bahasan</h4><p>Pembagian beda temperatur sebanding dengan resistansi termal; temperatur dinding cenderung mendekati sisi berkoefisien $h$ lebih tinggi; kasus kondensasi dan pendidihan isotermal. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{s,i} = T_{h,m} - Q R_{\text{panas}}$; jika salah satu sisi mendidih/mengembun pada tekanan tetap, $T_s$ mendekati temperatur jenuh $T_{\text{sat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rasio $R_i : R_w : R_o$, hitung jatuh temperatur pada tiap resistansi, dan periksa apakah $T_s$ memicu pembekuan, korosi titik embun, atau pendidihan tak diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $R_i = 0{,}000288$, $R_w = 0{,}000040$, $R_o = 0{,}000556\text{ m}^2\cdot\text{K/W}$, jatuh temperatur terbesar berada di sisi luar pipa (fluida $h$ lebih kecil). Latihan: hitung $T_{s,o}$ untuk fluida panas 120 °C dan dingin 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya perkiraan rata-rata stasioner; tidak memodelkan gradien aksial dinding secara numerik.</p>
  <h4>Keterkaitan</h4><p>Mendukung perhitungan resistansi menyeluruh $U$ (Bab 7) dan risiko fouling termal (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menganggap temperatur dinding selalu sama dengan rata-rata aritmetik $(T_{h,m}+T_{c,m})/2$.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakseimbangan neraca energi dan validasi data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber galat pengukuran pada pengujian kinerja penukar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi deviasi neraca panas lapangan dan memutuskan kelayakan data uji untuk rating.</p>
  <h4>Poin bahasan</h4><p>Sumber selisih $Q_h$ dan $Q_c$: kehilangan panas lingkungan, kebocoran internal, kesalahan kalibrasi RTD/termokopel, galat flowmeter; batas toleransi uji industri tipikal (±5%). Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta Q = \frac{|Q_h - Q_c|}{\frac{1}{2}(Q_h + Q_c)} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $Q_h$ dan $Q_c$ dari data sensor, tentukan $\delta Q$, lalu bila $\delta Q > 5\%$ lakukan pemeriksaan ulang nol sensor, insulasi, dan kemungkinan bypass/fouling tidak merata sebelum mempercayai nilai $U_{\text{uji}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika uji lapangan menunjukkan $Q_h = 175\text{ kW}$ dan $Q_c = 165\text{ kW}$, maka $\delta Q = 10/170 = 5{,}88\%$, menandakan perlunya verifikasi insulasi atau kalibrasi sensor. Latihan: analisis galat propagate dari ketidakpastian temperatur $\pm 0{,}3\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan analisis ketidakpastian statistik GUM secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi performa dan commissioning pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $Q_h$ langsung untuk menghitung $U$ tanpa mengecek konsistensi dengan $Q_c$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Metode Log-Mean Temperature Difference (LMTD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan beda temperatur rata-rata logaritmik (LMTD) untuk aliran sejajar dan berlawanan arah serta menunjukkan aplikasinya pada perhitungan ukuran (sizing).</p>
  <details>
  <summary><h3>A. Penurunan analitis LMTD untuk aliran sejajar dan berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $\Delta T_{\text{lm}}$ dari persamaan diferensial perpindahan kalor lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan $\Delta T_{\text{lm}}$ dari hukum kekekalan energi diferensial dan menyatakan asumsi berlakunya.</p>
  <h4>Poin bahasan</h4><p>Elemen diferensial $dQ = U (T_h - T_c) dA$; integrasi dari ujung 1 ke ujung 2; daftar asumsi klasik LMTD ($U$ konstan, $c_p$ konstan, aliran tunak, adiabatik, tanpa konduksi aksial). Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}$ (K); $\Delta T_1$ dan $\Delta T_2$ adalah beda temperatur kedua fluida di masing-masing ujung penukar panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk counterflow: $\Delta T_1 = T_{h,i} - T_{c,o}$, $\Delta T_2 = T_{h,o} - T_{c,i}$. Untuk parallel flow: $\Delta T_1 = T_{h,i} - T_{c,i}$, $\Delta T_2 = T_{h,o} - T_{c,o}$. Kasus khusus $\Delta T_1 = \Delta T_2$: $\Delta T_{\text{lm}} = \Delta T_1$ (uji limit L'Hôpital).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Bab 1B ($110\to 70\text{ °C}$ vs $25\to 51{,}79\text{ °C}$), counterflow memberi $\Delta T_{\text{lm}} = (58{,}21 - 45{,}00)/\ln(58{,}21/45{,}00) = 51{,}32\text{ K}$, sedangkan parallel flow memberi $43{,}35\text{ K}$. Latihan: buktikan limit $\Delta T_1 \to \Delta T_2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk aliran satu lintasan sejajar/berlawanan dengan $U$ dan $c_p$ konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar faktor koreksi $F$ pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetik $(\Delta T_1 + \Delta T_2)/2$ ketika rasio $\Delta T_1/\Delta T_2 > 2$, sehingga luas $A$ terhitung terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan efisiensi termal counterflow terhadap parallel flow</h3></summary>
  <p><strong>Catatan:</strong> Menguantifikasi keunggulan luas permukaan aliran berlawanan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan luas permukaan $A$ dengan memilih konfigurasi counterflow dibanding parallel flow pada beban $Q$ yang sama.</p>
  <h4>Poin bahasan</h4><p>Rasio luas $A_{\text{pf}}/A_{\text{cf}} = \Delta T_{\text{lm,cf}}/\Delta T_{\text{lm,pf}}$; kemampuan temperature cross hanya pada counterflow; efek pendekatan pinch kecil. Sumber: Bergman dkk. (2018); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = U A \Delta T_{\text{lm}}$; $\text{pendekatan temperatur (approach)} = \min(\Delta T_1, \Delta T_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta T_{\text{lm}}$ untuk kedua susunan pada beban $Q$ dan nilai $U$ yang sama, lalu hitung $A = Q/(U \Delta T_{\text{lm}})$ dan persentase penghematan luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $Q = 168\text{ kW}$ dan $U = 500\text{ W/(m}^2\cdot\text{K)}$, counterflow memerlukan $A = 6{,}547\text{ m}^2$ sementara parallel flow memerlukan $A = 7{,}751\text{ m}^2$ (lebih besar 18,4%). Latihan: tunjukkan apa yang terjadi bila $T_{c,o}$ diminta menjadi 75 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan keunggulan perpindahan kalor lokal bila salah satu fluida sensitif terhadap temperatur dinding ekstrem (kasus khusus parallel flow).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Bab 1B ke pemilihan efektif pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa parallel flow tetap berguna bila temperatur dinding minimum/maksimum harus dijaga aman dari titik beku atau degradasi termal.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur sizing langkah demi langkah dengan metode LMTD</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan algoritma terstruktur menghitung luas perpindahan kalor $A$ dari spesifikasi proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur sizing lengkap memakai metode LMTD untuk penukar panas satu lintasan maupun multi-lintasan.</p>
  <h4>Poin bahasan</h4><p>Urutan sizing: verifikasi datasheet → hitung $Q$ → hitung temperatur keluar keempat → hitung $\Delta T_{\text{lm}}$ → estimasi awal $U$ → hitung $A$ → pilih geometri → hitung $h_i, h_o$, $U_{\text{baru}}$, dan $\Delta P$ → iterasi. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{req}} = \frac{Q}{U_{\text{design}} F \Delta T_{\text{lm,cf}}}$; $N_t = \frac{A_{\text{req}}}{\pi d_o L}$ untuk penukar panas tabung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari tabel $U$ awal konservatif, hitung $A_{\text{req}}$, tetapkan diameter tabung dan panjang standar (misal $d_o = 19{,}05\text{ mm}$, $L = 4\text{–}6\text{ m}$), perbarui $U$, dan pastikan kelebihan luas (overdesign) berada di kisaran 10–20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $Q = 168\text{ kW}$, $U = 500\text{ W/(m}^2\cdot\text{K)}$, dan $\Delta T_{\text{lm}} = 51{,}32\text{ K}$, dibutuhkan $A = 6{,}547\text{ m}^2$. Jika memakai pipa $d_o = 0{,}01905\text{ m}$ sepanjang 4 m, dibutuhkan sekitar 28 tabung. Latihan: susun diagram alir iterasi sizing.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguraikan algoritma termal; detail mekanis penentuan jumlah baffled/tie-rod dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Diperluas dengan faktor koreksi $F$ di Bab 4 dan metode rating $\varepsilon$-NTU di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada estimasi $U$ tabel awal tanpa memverifikasi ulang koefisien konveksi $h_i$ dan $h_o$ aktual.</p>
  </details>
  <details>
  <summary><h3>D. LMTD pada kasus perubahan fasa dan sifat fluida variabel</h3></summary>
  <p><strong>Catatan:</strong> Menangani kurva $T$–$Q$ tidak linear seperti desuperheating, kondensasi, dan subcooling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi penukar panas menjadi beberapa zona termal (piecewise LMTD) saat sifat atau fasa fluida berubah.</p>
  <h4>Poin bahasan</h4><p>Bahaya memakai satu LMTD tunggal pada fluida yang mengalami perubahan fasa; pemisahan zona desuperheating, kondensasi isotermal, dan subcooling; konsep weighted MTD. Sumber: Shah & Sekulić (2023); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{tot}} = \sum_{k} Q_k$; $A_{\text{tot}} = \sum_{k} \frac{Q_k}{U_k \Delta T_{\text{lm},k}}$; $\text{WMTD} = \frac{Q_{\text{tot}}}{\sum (Q_k / \Delta T_{\text{lm},k})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi duty menjadi segmen linear pada kurva entalpi vs temperatur, hitung $Q_k$, $U_k$, dan $\Delta T_{\text{lm},k}$ tiap segmen, lalu jumlahkan luas $A_k$ untuk mendapatkan $A_{\text{tot}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondensor uap panas lanjut 150 °C → jenuh 100 °C → cair jenuh 100 °C → subcooled 85 °C wajib dihitung dalam tiga zona terpisah karena $U$ kondensasi jauh lebih besar daripada $U$ gas/cair satu fasa. Latihan: hitung galat jika seluruh duty dihitung dalam satu zona.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan hukum konduksi/pendidihan nukleat mikroskopis secara rinci.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk evaluasi kondensor/reboiler di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Delta T_{\text{lm}}$ langsung dari $T_{h,i}$ uap panas lanjut ke $T_{h,o}$ subcooled dan mengabaikan titik pinch di titik jenuh.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan praktis metode LMTD pada masalah rating</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa metode LMTD menjadi iteratif ketika temperatur keluar belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan metode LMTD kurang efisien dibandingkan metode efektivitas-NTU.</p>
  <h4>Poin bahasan</h4><p>Kasus sizing (keempat temperatur diketahui) vs rating (hanya $T_{h,i}, T_{c,i}, U, A$ diketahui); kebutuhan tebakan awal $T_{h,o}$ dan loop konvergensi pada LMTD; kriteria beralih ke $\varepsilon$-NTU. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Sizing: diketahui $(T_{h,i}, T_{h,o}, T_{c,i}, T_{c,o}, \dot{m}, U) \to$ cari $A$. Rating: diketahui $(T_{h,i}, T_{c,i}, \dot{m}, U, A) \to$ cari $(T_{h,o}, T_{c,o}, Q)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi variabel input: jika dua temperatur keluar belum diketahui dan $F$ juga bergantung padanya, hentikan pendekatan LMTD manual dan gunakan metode $\varepsilon$-NTU (Bab 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menilai performa penukar panas bekas yang sudah terpasang ($A = 12\text{ m}^2$) saat debit fluida berubah memerlukan 4–6 iterasi LMTD, tetapi hanya 1 evaluasi langsung dengan $\varepsilon$-NTU. Latihan: buat tabel keputusan pemilihan metode LMTD vs $\varepsilon$-NTU.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan efisiensi aljabar kedua metode; keduanya secara matematis setara bila asumsi identik.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode LMTD dan $\varepsilon$-NTU memberikan hasil numerik berbeda untuk penukar panas yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Contoh terpadu sizing LMTD pada pendingin fluida proses</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan neraca energi, LMTD counterflow, dan estimasi awal luas tabung dalam satu soal tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan satu rangkaian sizing LMTD dari data laju alir hingga estimasi jumlah tabung standar.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan neraca energi dua sisi; evaluasi $\Delta T_{\text{lm}}$ pada counterflow dan parallel; pemilihan $U_{\text{design}}$; penentuan panjang dan jumlah tabung $N_t$. Sumber: Bergman dkk. (2018); Kaka&ccedil; dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = \dot{m}_h c_{p,h} \Delta T_h$; $A = Q/(U \Delta T_{\text{lm}})$; $N_t = A/(\pi d_o L)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan secara berurutan: (1) pastikan $Q_h = Q_c$, (2) hitung $\Delta T_1$ dan $\Delta T_2$, (3) hitung $\Delta T_{\text{lm}}$, (4) hitung $A$, (5) bulatkan $N_t$ ke atas ke bilangan genap untuk lintasan tabung ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: minyak 2,0 kg/s ($110\to 70\text{ °C}$) didinginkan air 1,5 kg/s ($25\to 51{,}79\text{ °C}$), $Q = 168\text{ kW}$, $\Delta T_{\text{lm,cf}} = 51{,}32\text{ K}$, $U = 500\text{ W/(m}^2\cdot\text{K)}$ menghasilkan $A = 6{,}547\text{ m}^2$. Dengan tabung $d_o = 19{,}05\text{ mm}$ dan $L = 4{,}0\text{ m}$ ($A_1 = 0{,}239\text{ m}^2$), diperoleh $N_t = 28$ tabung (overdesign tipis ~2,3%; naikkan ke 32 tabung untuk margin 17%). Latihan: ulangi bila panjang tabung diubah menjadi $3{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan verifikasi ulang $h_i, h_o$, dan $\Delta P$ (dilakukan pada Bab 8–10).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan verifikasi numerik penuh sebelum melangkah ke faktor $F$ Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $N_t$ ke angka ganjil untuk penukar panas 2-pass yang seharusnya simetris per lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Faktor Koreksi F untuk Multi-Lintasan dan Aliran Silang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan faktor koreksi $F$ terhadap LMTD counterflow untuk penukar panas shell-and-tube multi-lintasan dan aliran silang, termasuk batas desain $F \ge 0{,}75$–$0{,}80$.</p>
  <details>
  <summary><h3>A. Definisi parameter R, P, dan faktor koreksi F</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan variabel tak berdimensi efisiensi temperatur $P$ dan rasio kapasitas $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R$ dan $P$ dari temperatur fluida serta menafsirkan arti fisis faktor koreksi $F$.</p>
  <h4>Poin bahasan</h4><p>Persamaan umum $Q = U A F \Delta T_{\text{lm,cf}}$; definisi $P$ dan $R$ untuk sisi cangkang dan tabung; sifat $0 \lt F \le 1$ dengan $F=1$ untuk aliran berlawanan murni atau perubahan fasa. Sumber: Bergman dkk. (2018); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$R = \frac{T_1 - T_2}{t_2 - t_1}$ (rasio rentang temperatur cangkang terhadap tabung); $P = \frac{t_2 - t_1}{T_1 - t_1}$ (efektivitas temperatur sisi tabung); $F = \frac{\Delta T_m}{\Delta T_{\text{lm,cf}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan indeks huruf kapital $T$ untuk sisi shell dan huruf kecil $t$ untuk sisi tube (konvensi TEMA), hitung $R$ dan $P$, lalu baca grafik atau hitung rumus analitis $F(R,P)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: minyak gas (shell) $160\to 100\text{ °C}$ dan air (tube) $30\to 70\text{ °C}$ memberi $R = (160-100)/(70-30) = 1{,}5000$ dan $P = (70-30)/(160-30) = 0{,}3077$. Latihan: tukar penempatan fluida (air di shell) dan periksa apakah nilai $F$ tetap sama.</p>
  <h4>Batas Cakupan</h4><p>Konvensi TEMA hanya berlaku untuk kasus standar dengan aliran homogen dan tanpa kebocoran antar-lintasan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perhitungan shell-and-tube 1–2 di Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi $R$ dan $P$ saat membaca grafik $F$ standar sehingga salah menentukan jumlah cangkang seri.</p>
  </details>
  <details>
  <summary><h3>B. Rumus analitis faktor F untuk penukar panas shell-and-tube 1–2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menghitung persamaan tertutup $F$ untuk 1 shell pass dan $2n$ tube pass.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $F$ secara analitis untuk penukar panas 1–2 tanpa bergantung pada pembacaan grafik manual.</p>
  <h4>Poin bahasan</h4><p>Persamaan Underwood/Bowman–Mueller–Nagle untuk 1–2 pass ($R \ne 1$ dan kasus batas $R = 1$); sensitivitas terhadap lonjakan nilai $P$; fenomena asimtot vertikal. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$S = \sqrt{R^2 + 1}$; untuk $R \ne 1$: $F = \frac{S \ln[(1-P)/(1-RP)]}{(R-1) \ln\left[\frac{2 - P(R+1-S)}{2 - P(R+1+S)}\right]}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $S$, periksa syarat logaritma positif $2 - P(R+1+S) > 0$, lalu evaluasi $F$. Bila $R = 1$, gunakan bentuk limit $F = \frac{\sqrt{2} P/(1-P)}{\ln\left[\frac{2-P(2-\sqrt{2})}{2-P(2+\sqrt{2})}\right]}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R = 1{,}5000$ dan $P = 0{,}3077$ (data Bab 4A), diperoleh $F = 0{,}9331$. Dengan $\Delta T_{\text{lm,cf}} = 79{,}58\text{ K}$, beda temperatur efektifnya adalah $F \Delta T_{\text{lm,cf}} = 74{,}25\text{ K}$. Latihan: hitung $F$ saat $P$ naik menjadi $0{,}45$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk susunan 1–2 pass (atau kelipatan genap lintasan tabung $2, 4, 6$ yang ekuivalen praktis).</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada perancangan shell-and-tube Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung $\ln$ dari angka negatif ketika kombinasi $(R, P)$ berada di luar batas fisik 1–2 pass.</p>
  </details>
  <details>
  <summary><h3>C. Batas desain F ≥ 0,75–0,80 dan strategi multi-shell seri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria praktis penolakan desain dengan $F$ terlalu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kapan 1 cangkang tidak lagi layak dan menentukan jumlah minimum cangkang seri $N_s$.</p>
  <h4>Poin bahasan</h4><p>Mengapa daerah curam kurva $F$ tidak aman (sensitif terhadap variasi kecil sifat/fouling); aturan praktis industri $F \ge 0{,}75$ (umum) atau $F \ge 0{,}80$ (kilang ketat); hubungan $P_N$ untuk $N_s$ cangkang seri. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $N_s$ cangkang seri identik ($R \ne 1$): $W = \left(\frac{1-PR}{1-P}\right)^{1/N_s}$, lalu $P_1 = \frac{1-W}{R-W}$ per cangkang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $F(R,P) \lt 0{,}75$, naikkan $N_s = 2$, hitung $P_1$ per cangkang, lalu evaluasi $F(R, P_1)$. Ulangi menaikkan $N_s$ hingga $F \ge 0{,}80$ atau pilih konfigurasi true counterflow (seperti double-pipe atau PHE).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada duty dengan temperature cross dalam ($T_h: 150\to 80\text{ °C}$, $T_c: 40\to 100\text{ °C}$), 1 cangkang 1–2 tidak layak secara termodinamika; membagi menjadi 2 cangkang seri menaikkan $F$ ke zona aman. Latihan: tentukan $N_s$ minimum untuk kasus $R=1, P=0{,}65$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya tambahan pipa penghubung dan nozzle antar-cangkang seri.</p>
  <h4>Keterkaitan</h4><p>Menentukan arsitektur shell-and-tube Bab 12 dan dibandingkan dengan PHE di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan 1 cangkang pada $F = 0{,}62$ hanya dengan memperbesar luas permukaan $A$ tanpa menambah cangkang seri.</p>
  </details>
  <details>
  <summary><h3>D. Faktor koreksi F untuk aliran silang (crossflow)</h3></summary>
  <p><strong>Catatan:</strong> Membahas grafik dan pendekatan $F$ untuk penukar panas bersirip dan radiator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai $F$ antara konfigurasi both unmixed serta one mixed / one unmixed pada aliran silang.</p>
  <h4>Poin bahasan</h4><p>Makna fisik pencampuran lateral (mixing) dalam saluran tunggal vs tabung terpisah; urutan efisiensi (unmixed/unmixed > one mixed > both mixed); relevansi untuk air cooler. Sumber: Bergman dkk. (2018); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluida unmixed: temperatur bervariasi tegak lurus arah aliran dalam tiap kanal terpisah. Fluida mixed: temperatur seragam di setiap penampang akibat pencampuran melintang penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kondisi pencampuran kedua sisi dari struktur inti (misal tabung bersirip datar: udara unmixed karena terpisah sirip, air dalam tabung juga unmixed). Gunakan grafik $F$ atau konversi via relasi $\varepsilon$-NTU (Bab 6).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada radiator mobil (tabung rata + sirip kontinu), kedua fluida diperlakukan sebagai unmixed sehingga $F$ mendekati lebih tinggi dibanding aliran melintasi berkas tabung tanpa sirip. Latihan: identifikasi kondisi mixing pada tiga model penukar panas gas-cair.</p>
  <h4>Batas Cakupan</h4><p>Korelasi empiris untuk both unmixed merupakan hampiran dengan galat tipikal \lt 2% pada rentang umum.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Bab 6B (efektivitas crossflow) dan Bab 14 (finned air cooler).</p>
  <h4>Kesalahan umum</h4><p>Menganggap udara yang mengalir di antara sirip pelat datar bebas bercampur secara lateral.</p>
  </details>
  <details>
  <summary><h3>E. Efek penyimpangan asumsi pada faktor F: kebocoran baffle dan maldistribusi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa performa aktual lapangan bisa berada di bawah kurva $F$ teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh bypass aliran, kebocoran baffle, dan ketidakseragaman temperatur masuk terhadap penurunan $F_{\text{aktual}}$.</p>
  <h4>Poin bahasan</h4><p>Aliran bypass celah bundel-cangkang; kebocoran celah baffle-tabung dan baffle-cangkang (model Bell–Delaware); maldistribusi nozzle sisi tabung; cara mengantisipasi dengan toleransi mekanis TEMA. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran efektif melintasi tabung ($\dot{m}_{\text{cross}}$) lebih kecil daripada laju alir total cangkang akibat fraksi bypass dan kebocoran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koreksi Bell–Delaware (Bab 9) bila perbedaan diameter dalam cangkang dan bundel besar atau jumlah lintasan ganjil. Verifikasi bahwa penyekat pass-partition tidak bocor secara internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran celah baffle sebesar 20% dapat menurunkan temperatur efektif dan membuat $F_{\text{aktual}}$ menyimpang 5–10% dari grafik Bowman ideal. Latihan: sebutkan dua tanda operasional adanya kebocoran pass-partition pada penukar panas 1–2.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan mekanisme fisis dan mitigasi desain; model penuh Bell–Delaware dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori ideal Bab 4 dengan desain nyata Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan korelasi konveksi $h_o$ padahal penyebab sebenarnya adalah kebocoran baffle atau pass-partition.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode Efektivitas–NTU (ε-NTU) untuk Analisis Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metode $\varepsilon$-NTU sebagai alat utama untuk masalah rating (evaluasi kinerja tanpa mengetahui temperatur keluar).</p>
  <details>
  <summary><h3>A. Konsep efektivitas ε dan Number of Transfer Units (NTU)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan dua bilangan tak berdimensi inti pada metode Kays dan London.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan, menghitung, dan menginterpretasikan arti fisis efektivitas $\varepsilon$ dan NTU.</p>
  <h4>Poin bahasan</h4><p>Definisi $\varepsilon = Q / Q_{\max}$; definisi $\text{NTU} = U A / C_{\min}$; makna NTU sebagai ukuran kapasitas perpindahan panas tak berdimensi relatif terhadap kapasitas fluida pembatas. Sumber: Kays & London (1984); Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon = \frac{Q}{Q_{\max}} = \frac{C_h(T_{h,i}-T_{h,o})}{C_{\min}(T_{h,i}-T_{c,i})} = \frac{C_c(T_{c,o}-T_{c,i})}{C_{\min}(T_{h,i}-T_{c,i})}$; $\text{NTU} = \frac{U A}{C_{\min}}$ (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C_{\min}$ dan $C_r$, hitung $\text{NTU} = U A / C_{\min}$, tentukan fungsi $\varepsilon = f(\text{NTU}, C_r)$ sesuai konfigurasi aliran, hitung $Q = \varepsilon C_{\min}(T_{h,i} - T_{c,i})$, lalu peroleh $T_{h,o}$ dan $T_{c,o}$ tanpa iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $C_{\min} = 4200\text{ W/K}$, $T_{h,i}=110\text{ °C}$, $T_{c,i}=25\text{ °C}$, dan $\varepsilon = 0{,}6600$, diperoleh $Q = 0{,}6600 \times 4200 \times 85 = 235{,}6\text{ kW}$. Latihan: hitung $T_{h,o}$ dan $T_{c,o}$ untuk contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku langsung untuk $U$ dan $c_p$ konstan sepanjang penukar panas.</p>
  <h4>Keterkaitan</h4><p>Mengatasi keterbatasan iteratif LMTD yang diuraikan pada Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Membagi $U A$ dengan $C_{\max}$ alih-alih $C_{\min}$ saat menghitung NTU.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan ε-NTU untuk counterflow dan parallel flow</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk analitis eksak untuk kedua susunan aliran dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\varepsilon$ dari NTU dan $C_r$ (serta bentuk invers NTU dari $\varepsilon$) untuk aliran berlawanan dan sejajar.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\varepsilon$ untuk counterflow ($C_r \lt 1$ dan limit $C_r = 1$: $\text{NTU}/(1+\text{NTU})$); persamaan $\varepsilon$ untuk parallel flow; nilai asimtot $\varepsilon_{\max}$ saat $\text{NTU} \to \infty$. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Counterflow: $\varepsilon = \frac{1 - \exp[-\text{NTU}(1-C_r)]}{1 - C_r \exp[-\text{NTU}(1-C_r)]}$. Parallel flow: $\varepsilon = \frac{1 - \exp[-\text{NTU}(1+C_r)]}{1+C_r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa kasus $C_r = 1$ pada counterflow agar tidak terjadi pembagian nol ($0/0$). Untuk desain ukuran (invers), gunakan rumus $\text{NTU}(\varepsilon, C_r)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\text{NTU} = 1{,}5$ dan $C_r = 0{,}6699$, counterflow memberi $\varepsilon = 0{,}6600$, sedangkan parallel flow hanya $\varepsilon = 0{,}5499$. Latihan: buktikan bahwa pada $\text{NTU} \to \infty$, parallel flow dibatasi $\varepsilon_{\max} = 1/(1+C_r) = 0{,}5988$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengaruh konduksi aksial dinding pada alat mikro/kriogenik ber-NTU sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur efisiensi maksimum terhadap konfigurasi shell-and-tube dan crossflow di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan luas $A$ tak terbatas pada parallel flow akan selalu mendekatkan $\varepsilon$ ke 1,0.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk invers NTU(ε, Cr) untuk perancangan ukuran cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode $\varepsilon$-NTU untuk sizing tanpa perlu menghitung LMTD terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan NTU dan luas $A = \text{NTU} \cdot C_{\min}/U$ secara langsung dari target efektivitas $\varepsilon$.</p>
  <h4>Poin bahasan</h4><p>Alur invers untuk counterflow ($C_r \lt 1$ dan $C_r = 1$), parallel flow, dan kasus perubahan fasa ($C_r = 0$); perbandingan kesetaraan hasil terhadap LMTD. Sumber: Bergman dkk. (2018); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Counterflow ($C_r \lt 1$): $\text{NTU} = \frac{1}{C_r - 1} \ln\left(\frac{\varepsilon - 1}{\varepsilon C_r - 1}\right)$; ($C_r = 1$): $\text{NTU} = \frac{\varepsilon}{1 - \varepsilon}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\varepsilon$ target dari $Q/(C_{\min}\Delta T_{\max})$, evaluasi $\text{NTU}$ sesuai konfigurasi, lalu kalikan dengan $C_{\min}/U$ untuk memperoleh $A$. Bandingkan dengan hasil metode LMTD sebagai verifikasi ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_r = 0{,}6699$ dan target $\varepsilon = 0{,}6600$ (counterflow), rumus invers mengembalikan $\text{NTU} = 1{,}50$, membuktikan konsistensi penuh dengan Bab 5B. Latihan: hitung $A$ jika $U = 500\text{ W/(m}^2\cdot\text{K)}$ dan $C_{\min} = 4200\text{ W/K}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan invers gagal jika $\varepsilon$ melampaui batas asimtot konfigurasi terpilih.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi hasil sizing Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mencari $\ln$ argumen negatif akibat memasukkan target $\varepsilon$ yang tidak mungkin dicapai oleh susunan aliran tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus perubahan fasa (Cr = 0) untuk kondensor dan evaporator</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penyederhanaan universal saat satu fluida berada pada temperatur konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan tunggal $\varepsilon = 1 - \exp(-\text{NTU})$ untuk seluruh konfigurasi saat terjadi kondensasi atau pendidihan isotermal.</p>
  <h4>Poin bahasan</h4><p>Mengapa $C_{\max} \to \infty \Rightarrow C_r = 0$; independensi terhadap susunan aliran (counterflow, parallel, shell-and-tube, crossflow menghasilkan rumus sama). Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon = 1 - \exp(-\text{NTU})$; $\text{NTU} = -\ln(1 - \varepsilon)$; berlaku untuk semua geometri penukar panas isotermal satu sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan fasa satu sisi benar-benar jenuh tanpa superheat atau subcooling besar; hitung $\text{NTU} = U A / C_{\min}$ menggunakan kapasitas fluida satu fasa; hitung $\varepsilon$ dan $Q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\text{NTU} = 1{,}5$, seluruh konfigurasi pada $C_r = 0$ menghasilkan $\varepsilon = 1 - e^{-1{,}5} = 0{,}7769$, jauh di atas counterflow satu fasa ($0{,}6600$). Latihan: hitung luas $A$ kondensor uap 100 °C yang memanaskan air 25 °C menjadi 75 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk campuran zeotropik yang memiliki temperature glide besar atau kondensasi bertekanan turun tajam.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 3D dan evaluasi kondensor PLTU/proses pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai rumus faktor koreksi $F$ pada kondensor isotermal murni padahal $F = 1$ secara eksak.</p>
  </details>
  <details>
  <summary><h3>E. Hukum pengurangan hasil (diminishing returns) pada NTU tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertukaran tekno-ekonomi antara penambahan luas $A$ dan kenaikan efektivitas $\varepsilon$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mengapa rancangan industri jarang melampaui NTU 3–4 meskipun luas ditambah besar-besaran.</p>
  <h4>Poin bahasan</h4><p>Kemiringan kurva $d\varepsilon/d(\text{NTU})$ yang melandai cepat pada NTU > 3; dampak kenaikan biaya modal dan $\Delta P$ terhadap pengembalian energi. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas $\frac{\partial \varepsilon}{\partial \text{NTU}}$ sebagai ukuran produktivitas tambahan luas permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\varepsilon$ vs NTU untuk $C_r$ kasus desain; hitung tambahan $\Delta Q$ per m² tambahan luas saat NTU dinaikkan dari 1→2 dibandingkan 3→4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus isotermal ($C_r=0$), menaikkan NTU dari 1 ke 2 menaikkan $\varepsilon$ sebesar $0{,}233$ ($63{,}2\% \to 86{,}5\%$), tetapi dari 3 ke 4 hanya naik $0{,}032$ ($95{,}0\% \to 98{,}2\%$). Latihan: hitung rasio biaya-manfaat sederhana untuk kedua rentang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kurva tarif energi jangka panjang atau analisis LCC penuh (dibahas ringkas pada Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan optimasi ukuran penukar panas di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Merancang penukar panas pada NTU = 6 demi mengejar $\varepsilon = 0{,}99$ tanpa menghitung lonjakan biaya modal dan pressure drop.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Efektivitas–NTU untuk Shell-and-Tube dan Aliran Silang</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi rumus $\varepsilon$-NTU untuk konfigurasi kompleks industri: shell-and-tube 1–2, multi-shell seri, dan tiga konfigurasi aliran silang.</p>
  <details>
  <summary><h3>A. Persamaan ε-NTU untuk shell-and-tube 1–2 dan kelipatan genap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan persamaan tertutup Kays–London untuk penukar panas shell-and-tube 1–2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efektivitas $\varepsilon$ dan NTU invers untuk konfigurasi 1 shell pass dan $2n$ tube pass.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\varepsilon_1$ dengan parameter $S = \sqrt{1 + C_r^2}$; nilai batas asimtot $\varepsilon_{\max}$ pada $\text{NTU} \to \infty$ yang lebih rendah dari counterflow. Sumber: Bergman dkk. (2018); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_1 = 2\left\{1 + C_r + \sqrt{1+C_r^2}\,\frac{1 + \exp(-\text{NTU}\sqrt{1+C_r^2})}{1 - \exp(-\text{NTU}\sqrt{1+C_r^2})}\right\}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C_r$, hitung $S = \sqrt{1+C_r^2}$, evaluasi $\varepsilon_1$. Untuk beberapa cangkang seri identik ($N_s$), gunakan $\varepsilon = \frac{[(1-\varepsilon_1 C_r)/(1-\varepsilon_1)]^{N_s} - 1}{[(1-\varepsilon_1 C_r)/(1-\varepsilon_1)]^{N_s} - C_r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\text{NTU} = 1{,}5$ dan $C_r = 0{,}6699$, konfigurasi 1–2 shell-and-tube menghasilkan $\varepsilon_1 = 0{,}5975$ (lebih rendah dari counterflow $0{,}6600$, namun lebih tinggi dari parallel $0{,}5499$). Latihan: hitung $\varepsilon$ untuk 2 cangkang seri dengan NTU total 3,0.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan temperatur fluida sisi shell seragam di setiap penampang melintang cangkang.</p>
  <h4>Keterkaitan</h4><p>Setara secara analitis dengan metode faktor $F$ pada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai NTU total untuk satu cangkang saat menghitung $\varepsilon_1$ pada susunan $N_s$ cangkang seri (seharusnya $\text{NTU}_1 = \text{NTU}_{\text{tot}}/N_s$).</p>
  </details>
  <details>
  <summary><h3>B. Efektivitas aliran silang: both unmixed vs one mixed</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga model klasik crossflow secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan menghitung rumus $\varepsilon$-NTU yang tepat untuk aliran silang unmixed/unmixed, $C_{\max}$ mixed, dan $C_{\min}$ mixed.</p>
  <h4>Poin bahasan</h4><p>Hampiran numerik akurat Bergman–Incropera untuk unmixed/unmixed; rumus eksak untuk $C_{\max}$ mixed/$C_{\min}$ unmixed dan $C_{\min}$ mixed/$C_{\max}$ unmixed; pengaruh pencampuran terhadap $\varepsilon$. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Both unmixed: $\varepsilon = 1 - \exp\left[\frac{\text{NTU}^{0{,}22}}{C_r}\left(\exp(-C_r \text{NTU}^{0{,}78}) - 1\right)\right]$. $C_{\max}$ mixed: $\varepsilon = \frac{1}{C_r}(1-\exp\{-C_r[1-\exp(-\text{NTU})]\})$. $C_{\min}$ mixed: $\varepsilon = 1-\exp\left(-\frac{1}{C_r}\{1-\exp(-C_r\text{NTU})\}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa fluida mana yang $C_{\min}$ dan apakah ia terpisah kanal (unmixed) atau bercampur bebas (mixed), lalu terapkan persamaan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\text{NTU} = 1{,}5$ dan $C_r = 0{,}6699$, diperoleh $\varepsilon_{\text{unmixed}} = 0{,}6251$, $\varepsilon_{C_{\min}\text{ mixed}} = 0{,}6118$, dan $\varepsilon_{C_{\max}\text{ mixed}} = 0{,}6057$. Latihan: jelaskan mengapa kedua fluida unmixed selalu memberi $\varepsilon$ tertinggi di antara ketiganya.</p>
  <h4>Batas Cakupan</h4><p>Rumus hampiran unmixed/unmixed memiliki akurasi terbaik pada rentang $\text{NTU} \le 5$.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan kinerja finned air cooler dan radiator (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus $C_{\max}$ mixed dengan $C_{\min}$ mixed ketika kapasitas laju panas udara dan air berbeda jauh.</p>
  </details>
  <details>
  <summary><h3>C. Konversi langsung antara faktor F dan pasangan (ε, NTU, Cr)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan matematis penuh antara metode LMTD–F dan $\varepsilon$-NTU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi $F$ langsung dari parameter $(\varepsilon, \text{NTU}, C_r)$ untuk memeriksa konsistensi perhitungan.</p>
  <h4>Poin bahasan</h4><p>Hubungan $F = \frac{\text{NTU}_{\text{cf}}}{\text{NTU}}$ untuk duty dan $(\varepsilon, C_r)$ yang sama; kegunaan sebagai validasi silang perangkat lunak termal. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$F = \frac{\text{NTU}_{\text{counterflow}}(\varepsilon, C_r)}{\text{NTU}_{\text{konfigurasi}}(\varepsilon, C_r)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk suatu rancangan konfigurasi kompleks, hitung $\varepsilon$ dari NTU, kemudian masukkan $(\varepsilon, C_r)$ ke rumus invers counterflow untuk memperoleh $\text{NTU}_{\text{cf}}$, lalu bagi dengan NTU asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika shell-and-tube 1–2 memiliki $\text{NTU}=1{,}5, C_r=0{,}6699 \Rightarrow \varepsilon=0{,}5975$, maka $\text{NTU}_{\text{cf}}$ untuk $\varepsilon=0{,}5975$ lebih kecil dari $1{,}5$; rasionya tepat sama dengan $F$ desain. Latihan: verifikasi angka tersebut dengan Python/kalkulator.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak bila seluruh asumsi dasar ($U, c_p$ konstan, tanpa kehilangan panas) terpenuhi di kedua sisi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kerangka Bab 4 dan Bab 5–6 menjadi satu sistem analitis utuh.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan kecil akibat pembulatan sebagai kesalahan teori.</p>
  </details>
  <details>
  <summary><h3>D. Susunan paralel dan seri multi-unit penukar panas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kinerja jaringan sederhana dua hingga tiga unit identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan efektivitas gabungan $\varepsilon_{\text{gab}}$ dari unit identik yang disusun seri overall counterflow atau parallel flow.</p>
  <h4>Poin bahasan</h4><p>Manfaat penyusunan seri untuk mendekati kinerja counterflow murni; penurunan $\Delta P$ dengan penyusunan paralel (membagi laju alir); trade-off antara efisiensi termal dan tekanan. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua unit seri counterflow dengan kapasitas sama memiliki $\varepsilon_{\text{gab}} = \frac{1 - [(1-\varepsilon_1 C_r)/(1-\varepsilon_1)]^2}{C_r - [(1-\varepsilon_1 C_r)/(1-\varepsilon_1)]^2}$ (atau bentuk ekuivalennya).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $\Delta P$ berlebih, uji pembagian paralel (debit turun setengah, $\Delta P$ turun hampir seperempat namun $h$ ikut turun). Bila $F$ terlalu rendah, uji penyusunan seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membagi aliran air pendingin secara paralel ke dua penukar panas identik memangkas $\Delta P$ drastis namun menurunkan kecepatan di dalam pipa sehingga perlu pemeriksaan ulang risiko fouling. Latihan: bandingkan $U$ saat kecepatan turun dari 1,6 m/s menjadi 0,8 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis jaringan penukar panas pabrik penuh (Pinch Analysis / HEN).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke optimasi sistem Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan efektivitas dua unit seri secara linear ($\varepsilon_{\text{tot}} = 2\varepsilon_1$), yang bisa menghasilkan nilai > 1.</p>
  </details>
  <details>
  <summary><h3>E. Studi perbandingan cepat seluruh konfigurasi pada NTU dan Cr tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan kinerja komparatif lintas enam konfigurasi standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan peringkat efektivitas berbagai geometri pada titik operasi $(\text{NTU}, C_r)$ tertentu.</p>
  <h4>Poin bahasan</h4><p>Perbandingan numerik terverifikasi pada $\text{NTU}=1{,}5, C_r=0{,}6699$; posisi isotermal ($C_r=0$), counterflow, crossflow, shell-and-tube 1–2, dan parallel flow. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar peringkat $\varepsilon$ pada kondisi referensi: $C_r=0$ vs $C_r=0{,}6699$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel pembanding ini untuk melakukan sanity check cepat saat meninjau hasil simulasi komersial: $\varepsilon_{\text{parallel}} \lt \varepsilon_{1-2} \lt \varepsilon_{\text{cross,unmixed}} \lt \varepsilon_{\text{counterflow}} \lt \varepsilon_{\text{isothermal}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (terverifikasi): pada $\text{NTU}=1{,}5, C_r=0{,}6699$: parallel $0{,}5499 \lt $ shell 1–2 $0{,}5975 \lt $ cross ($C_{\max}$ mix) $0{,}6057 \lt $ cross ($C_{\min}$ mix) $0{,}6118 \lt $ cross (unmixed) $0{,}6251 \lt $ counterflow $0{,}6600 \lt $ isotermal $0{,}7769$. Latihan: ulangi pemeringkatan pada $\text{NTU}=3{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada basis UA yang sama, bukan volume atau biaya yang sama.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis metode makro termal sebelum masuk ke perhitungan $U$ detail (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Memilih konfigurasi hanya dari peringkat $\varepsilon$ tertinggi tanpa menimbang kemudahan pembersihan fouling dan batas tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Koefisien Perpindahan Kalor Menyeluruh (U) dan Resistansi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan jaringan resistansi termal dari fluida panas ke fluida dingin, termasuk konduksi dinding silinder, fouling dalam/luar, serta efisiensi permukaan bersirip.</p>
  <details>
  <summary><h3>A. Jaringan resistansi termal seri untuk dinding datar dan silinder</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan $UA$ menyeluruh berbasis luas dalam $A_i$ maupun luas luar $A_o$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $U_o$ dan $U_i$ secara tepat dengan memasukkan resistansi konveksi, konduksi dinding, dan fouling.</p>
  <h4>Poin bahasan</h4><p>Analogi rangkaian listrik seri; kesetaraan $U_i A_i = U_o A_o = 1/R_{\text{tot}}$; keharusan memilih satu basis luas yang konsisten ($A_o$ lazim untuk shell-and-tube). Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{U_o} = \frac{d_o}{d_i h_i} + \frac{d_o}{d_i} R_{f,i} + \frac{d_o \ln(d_o/d_i)}{2 k_w} + R_{f,o} + \frac{1}{h_o}$ ($\text{m}^2\cdot\text{K/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh diameter dan ketebalan dinding dalam meter. Hitung kelima suku resistansi secara terpisah agar mudah mengenali resistansi pengendali (controlling resistance).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung baja karbon 3/4 in OD, 16 BWG ($d_o=19{,}05\text{ mm}, d_i=15{,}75\text{ mm}, k_w=45\text{ W/(m}\cdot\text{K)}$), $h_i=4200, h_o=1800\text{ W/(m}^2\cdot\text{K)}$, $R_{f,i}=0{,}00018, R_{f,o}=0{,}00035\text{ m}^2\cdot\text{K/W}$ memberi $U_{o,\text{bersih}} = 1131{,}5$ dan $U_{o,\text{kotor}} = 688{,}9\text{ W/(m}^2\cdot\text{K)}$ (turun 39,1%). Latihan: hitung $U_i$ untuk data yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan radiasi termal kecuali pada aplikasi tungku suhu sangat tinggi (> 500 °C).</p>
  <h4>Keterkaitan</h4><p>Menyatukan koefisien konveksi Bab 8–9 dan fouling Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $1/h_i$ dan $R_{f,i}$ dengan rasio luas $d_o/d_i$ ketika menghitung $U_o$.</p>
  </details>
  <details>
  <summary><h3>B. Konsep resistansi pengendali (controlling resistance)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sisi mana yang paling efektif ditingkatkan untuk menaikkan nilai $U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis persentase kontribusi masing-masing suku resistansi dan memprioritaskan usaha peningkatan perpindahan kalor.</p>
  <h4>Poin bahasan</h4><p>Contoh resistansi gas vs cairan; mengapa menaikkan $h$ pada sisi yang sudah tinggi hampir tidak menaikkan $U$; strategi pemasangan sirip hanya di sisi gas. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi resistansi ke-$j$: $f_j = R_j / R_{\text{tot}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel lima resistansi beserta persentasenya. Tingkatkan perpindahan kalor (kecepatan, sirip, turbulator) pada sisi yang menyumbang > 50% resistansi total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Bab 7A (kondisi kotor), $R_o = 0{,}000556$ (38,3%) dan $R_{f,o} = 0{,}000350$ (24,1%) mendominasi total $0{,}001452\text{ m}^2\cdot\text{K/W}$, sementara dinding logam $R_w = 0{,}000040$ hanya 2,8%. Mengganti tabung dengan tembaga mahal hampir tidak menaikkan $U_o$. Latihan: hitung kenaikan $U_o$ jika $h_i$ digandakan vs $h_o$ digandakan.</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis termal; tidak mengevaluasi ketahanan korosi material.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan penggunaan sirip di air cooler (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengganti baja karbon dengan tembaga demi menaikkan $U$ pada penukar panas udara–air.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan bersirip dan efisiensi permukaan total (ηo)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan luas dan efisiensi sirip ke dalam persamaan $UA$ menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi sirip tunggal $\eta_f$ dan efisiensi permukaan total $\eta_o$ untuk penukar panas gas-cair.</p>
  <h4>Poin bahasan</h4><p>Definisi $A_t = A_b + A_f$; rumus efisiensi permukaan keseluruhan $\eta_o$; pengaruh konduktivitas termal dan ketebalan sirip. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_o = 1 - \frac{A_f}{A_t}(1 - \eta_f)$; resistansi sisi bersirip: $R_o = \frac{1}{\eta_o h_o A_t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efisiensi sirip tunggal $\eta_f$ sesuai geometri (persegi panjang/annular), hitung fraksi luas sirip $A_f/A_t$, peroleh $\eta_o$, lalu masukkan ke $1/(UA)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sirip menyumbang 85% total luas ($A_f/A_t = 0{,}85$) dengan $\eta_f = 0{,}82$, maka $\eta_o = 1 - 0{,}85(1-0{,}82) = 0{,}847$. Latihan: hitung $1/(UA)$ jika $A_t = 50\text{ m}^2$ dan $h_o = 60\text{ W/(m}^2\cdot\text{K)}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan koefisien konveksi $h_o$ seragam di sepanjang sirip dan pangkal tanpa fouling tidak merata.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 14 (finned air cooler).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh luas sirip $A_f$ ke persamaan $Q = U A \Delta T_{\text{lm}}$ dengan asumsi $\eta_f = 1{,}0$.</p>
  </details>
  <details>
  <summary><h3>D. Rentang nilai tipikal koefisien U dan margin desain berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan estimasi awal $U$ berdasarkan pasangan fluida serta batas overdesign.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai tebakan awal $U$ yang realistis untuk berbagai pasangan fluida dan mengevaluasi persentase overdesign.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal: gas–gas (10–50 $\text{W/(m}^2\cdot\text{K)}$), air–gas (20–100), minyak–air (100–400), air–air (800–1500), air–air PHE (2500–5000), kondensor uap–air (1500–4000); definisi % overdesign. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Overdesign} = \left(\frac{U_{\text{clean}} A_{\text{design}}}{Q/\Delta T_m} - 1\right) \times 100\%$ atau $\left(\frac{A_{\text{provided}}}{A_{\text{required}}} - 1\right) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rentang tabel hanya untuk estimasi awal sizing; jangan pernah merilis spesifikasi akhir tanpa perhitungan korelasi $h_i, h_o$ dan verifikasi $\Delta P$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar panas air–minyak dengan $A_{\text{required}} = 6{,}55\text{ m}^2$ yang disediakan $A_{\text{provided}} = 7{,}50\text{ m}^2$ memiliki overdesign $14{,}5\%$, berada di rentang aman 10–20%. Latihan: jelaskan risiko overdesign 60% pada pendingin air laut (kecepatan rendah memicu biofouling).</p>
  <h4>Batas Cakupan</h4><p>Nilai tipikal sangat bergantung pada batas $\Delta P$ yang diizinkan dan kekentalan fluida.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur sizing Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan overdesign berlebihan (> 30%) karena mengira makin besar luas selalu makin aman tanpa sadar kecepatan aliran turun dan memperparah fouling.</p>
  </details>
  <details>
  <summary><h3>E. Resistansi kontak termal pada tabung bi-metal dan sirip lilit</h3></summary>
  <p><strong>Catatan:</strong> Membahas gangguan perpindahan kalor tambahan pada sambungan mekanis antar-logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal resistansi kontak dan dampaknya pada penukar panas bersirip lilit (tension-wound) dibanding extruded.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mechanical tension-wound, embedded, dan extruded finned tube; risiko celah udara akibat ekspansi termal siklik; mitigasi material dan suhu kerja. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{kontak}}$: resistansi tambahan per satuan luas kontak antarmuka sirip–tabung ($\text{m}^2\cdot\text{K/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa temperatur operasi maksimum yang diizinkan produsen tabung bersirip sebelum memilih tipe mekanis vs metalurgis (brazed/welded/extruded).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu > 150 °C, sirip aluminium yang dililit secara mekanis di atas tabung baja dapat mengendur akibat perbedaan koefisien muai termal sehingga $U$ turun drastis. Latihan: bandingkan batas temperatur tipe L-footed, embedded, dan extruded.</p>
  <h4>Batas Cakupan</h4><p>Data numerik $R_{\text{kontak}}$ sangat bergantung pada pabrikan dan harus diambil dari datasheet uji.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk Bab 14 (air cooler) dan Bab 16 (pemeliharaan).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas temperatur sambungan sirip–tabung saat memilih tabung bersirip murah untuk udara panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Korelasi Konveksi Paksa Sisi Tabung (Internal Flow)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode penentuan koefisien perpindahan kalor konveksi $h_i$ di dalam tabung untuk aliran laminar, transisi, dan turbulen.</p>
  <details>
  <summary><h3>A. Bilangan tak berdimensi: Reynolds, Prandtl, dan Nusselt</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan fondasi kemiripan aliran internal dalam pipa melingkar dan non-melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $Re$, $Pr$, dan mengonversi $Nu$ menjadi koefisien $h_i$ pada diameter hidraulik $D_h$.</p>
  <h4>Poin bahasan</h4><p>Kriteria rezim aliran pipa: laminar ($Re \lt 2300$), transisi ($2300 \le Re \le 4000$–$10000$), turbulen ($Re > 10000$); definisi diameter hidraulik $D_h = 4A_c/P_w$. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$Re_D = \frac{\rho v D_h}{\mu}$; $Pr = \frac{c_p \mu}{k}$; $Nu_D = \frac{h_i D_h}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas penampang satu lintasan $A_{t,1} = N_{t,\text{pass}} \frac{\pi}{4} d_i^2$, hitung kecepatan $v_t = \dot{m}_t/(\rho A_{t,1})$, lalu evaluasi $Re_D$ dan $Pr$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air pada $50\text{ °C}$ ($\rho=988\text{ kg/m}^3, \mu=0{,}000547\text{ Pa}\cdot\text{s}, k=0{,}644\text{ W/(m}\cdot\text{K)}, Pr=3{,}55$) mengalir $1{,}6\text{ m/s}$ dalam tabung $d_i=15{,}75\text{ mm}$ memberi $Re_D = 45{,}517$ (turbulen penuh). Latihan: hitung $D_h$ untuk anulus pipa ganda $d_{i,\text{luar}}=52\text{ mm}, d_{o,\text{dalam}}=33{,}4\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi aliran Newtonian satu fasa tanpa efek kavitasi atau perubahan densitas gas besar.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi Bab 8B–8D dan perhitungan $\Delta P$ di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai diameter luar $d_o$ alih-alih diameter dalam $d_i$ ketika menghitung $Re_D$ dan $h_i$ di dalam tabung.</p>
  </details>
  <details>
  <summary><h3>B. Aliran turbulen penuh: korelasi Dittus–Boelter dan Sieder–Tate</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan korelasi klasik paling banyak dipakai untuk perhitungan cepat sisi tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $Nu_D$ dan $h_i$ memakai Dittus–Boelter dan Sieder–Tate beserta rentang validitasnya.</p>
  <h4>Poin bahasan</h4><p>Eksponen $n = 0{,}4$ (pemanasan) vs $n = 0{,}3$ (pendinginan) pada Dittus–Boelter; koreksi $(\mu/\mu_s)^{0{,}14}$ pada Sieder–Tate; syarat $Re \ge 10000$, $0{,}6 \le Pr \le 160$, $L/D \ge 10$. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Dittus–Boelter: $Nu_D = 0{,}023 Re_D^{0{,}8} Pr^n$. Sieder–Tate: $Nu_D = 0{,}027 Re_D^{0{,}8} Pr^{1/3} (\mu/\mu_s)^{0{,}14}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas validitas $Re_D$, $Pr$, dan $L/D$. Bila beda temperatur fluida–dinding besar (misal minyak), wajib pakai Sieder–Tate atau Gnielinski terkoreksi viskositas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data Bab 8A ($Re_D=45{,}517, Pr=3{,}55$, pemanasan $n=0{,}4$), Dittus–Boelter memberi $Nu_D = 203{,}4$ sehingga $h_i = 203{,}4 \times 0{,}644 / 0{,}01575 = 8317\text{ W/(m}^2\cdot\text{K)}$. Latihan: hitung ulang jika air didinginkan ($n=0{,}3$).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan Dittus–Boelter dapat mencapai 15–20%, terutama pada beda temperatur tinggi atau fluida berviskositas besar.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan korelasi Gnielinski yang lebih akurat pada Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Memakai Dittus–Boelter pada daerah transisi $Re_D = 3500$ sehingga overestimasi koefisien konveksi.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Gnielinski untuk transisi dan turbulen presisi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan korelasi modern standar industri untuk rentang $3000 \le Re_D \le 5\times 10^6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor gesek Petukhov $f$ dan bilangan Nusselt Gnielinski secara tepat.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Gnielinski pada bilangan Reynolds rendah–menengah ($Re_D$ 3000–10000); integrasi langsung faktor gesek Darcy $f$; syarat validitas $0{,}5 \le Pr \le 2000$. Sumber: Bergman dkk. (2018); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$f = (0{,}790 \ln Re_D - 1{,}64)^{-2}$; $Nu_D = \frac{(f/8)(Re_D - 1000)Pr}{1 + 12{,}7(f/8)^{1/2}(Pr^{2/3} - 1)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $f$ Petukhov terlebih dahulu (atau gunakan faktor gesek pipa kasar bila relevan), masukkan ke rumus Gnielinski, lalu konversikan $h_i = Nu_D k / d_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Bab 8A ($Re_D=45{,}517, Pr=3{,}55$), diperoleh $f = 0{,}02142$, $Nu_D = 226{,}0$, dan $h_i = 9240\text{ W/(m}^2\cdot\text{K)}$ (sekitar 11% lebih tinggi dari Dittus–Boelter). Latihan: uji perbedaan keduanya pada $Re_D = 4000$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan sifat pipa halus standar kecuali $f$ diganti dengan korelasi kekasaran relatif (Colebrook/Haaland).</p>
  <h4>Keterkaitan</h4><p>Menjadi rekomendasi utama perhitungan modern dan dihubungkan ke $\Delta P$ di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara faktor gesek Fanning ($f_F = f/4$) dan Darcy ($f$) saat mensubstitusi ke persamaan Gnielinski.</p>
  </details>
  <details>
  <summary><h3>D. Aliran laminar dan efek panjang masuk termal (Graetz)</h3></summary>
  <p><strong>Catatan:</strong> Menangani cairan kental (sirup, minyak berat, polimer) yang beroperasi pada $Re_D \lt 2300$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $Nu_D$ untuk aliran laminar berkembang penuh maupun berkembang (entry region).</p>
  <h4>Poin bahasan</h4><p>Nilai eksak berkembang penuh ($Nu_D = 3{,}66$ untuk $T_s$ konstan; $4{,}36$ untuk $q_s''$ konstan); korelasi Sieder–Tate laminar untuk entry length termal; peran insert turbulator. Sumber: Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$Nu_D = 1{,}86\left(\frac{Re_D Pr}{L/D}\right)^{1/3}\left(\frac{\mu}{\mu_s}\right)^{0{,}14}$ (untuk $(Re_D Pr D/L)^{1/3}(\mu/\mu_s)^{0{,}14} > 2$ dan $L/D$ pendek).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung angka Graetz $Gz = Re_D Pr D/L$. Jika $Gz$ besar (pipa pendek/fluida kental), gunakan korelasi Sieder–Tate laminar; jika sangat kecil, batas bawahnya adalah $3{,}66$ ($T_s$ konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: minyak pelumas dingin dengan $Re_D = 600, Pr = 250, L/D = 120$ menghasilkan suku $1{,}86(600\times 250/120)^{1/3} = 20{,}0$, jauh lebih besar daripada nilai asimtot $3{,}66$. Latihan: hitung dampak pemasangan twisted-tape turbulator terhadap $h_i$ dan $\Delta P$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan konveksi alami gabungan (mixed convection) di dalam pipa horizontal berdiameter besar.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pendingin oli dan penukar panas industri pangan/polimer.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai $Nu = 3{,}66$ pada tabung pendek untuk minyak kental tanpa mengecek efek panjang masuk termal.</p>
  </details>
  <details>
  <summary><h3>E. Aliran dalam anulus pipa ganda dan peningkatan kecepatan lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan diameter ekuivalen perpindahan kalor dan gesekan untuk anulus double-pipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan diameter hidraulik $D_h$ (gesekan) dan diameter ekuivalen termal $D_e$ (perpindahan kalor) pada anulus.</p>
  <h4>Poin bahasan</h4><p>Geometri pipa ganda konsentris; perbedaan $D_h = D_i - d_o$ vs $D_e = (D_i^2 - d_o^2)/d_o$; teknik menaikkan jumlah lintasan tabung untuk menaikkan $h_i$. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$D_h = D_i - d_o$ (untuk $Re$ dan $\Delta P$); $D_e = \frac{D_i^2 - d_o^2}{d_o}$ (untuk korelasi perpindahan kalor anulus Kern).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan aliran di anulus dari $A_a = \frac{\pi}{4}(D_i^2 - d_o^2)$, evaluasi $Re$ dengan $D_h$ untuk gesekan dan dengan $D_e$ untuk $h_o$ sesuai korelasi yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: anulus $D_i = 52{,}5\text{ mm}, d_o = 33{,}4\text{ mm}$ memberi $D_h = 19{,}1\text{ mm}$ dan $D_e = 49{,}1\text{ mm}$. Latihan: hitung perubahan kecepatan dan $\Delta P$ saat jumlah lintasan tabung digandakan dari 2 ke 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pipa ganda bersirip longitudinal secara detail.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan double-pipe exchanger dan jembatan ke sisi cangkang (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $D_e$ untuk menghitung penurunan tekanan gesek pipa ganda (seharusnya $D_h$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Korelasi Konveksi Sisi Cangkang: Metode Kern dan Bell–Delaware</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan evaluasi koefisien perpindahan kalor sisi cangkang ($h_o$) mulai dari metode Kern klasik hingga pengantar koreksi arus nyata Bell–Delaware.</p>
  <details>
  <summary><h3>A. Geometri bundel tabung: pitch, susunan segitiga, dan persegi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tata letak tabung terhadap kerapatan, turbulensi, dan pembersihan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan susunan tabung triangular (30°/60°) dan square (90°/45°) serta menghitung celah antar-tabung $C'$.</p>
  <h4>Poin bahasan</h4><p>Rasio pitch tipikal $P_T / d_o = 1{,}25$ (minimum TEMA); keunggulan kerapatan luas pada susunan segitiga vs jalur pembersihan mekanis lurus pada susunan persegi; syarat fouling berat. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_T$: jarak pusat ke pusat tabung (m); celah antar-tabung $C' = P_T - d_o$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih triangular pitch untuk fluida bersih dengan tuntutan $h_o$ tinggi dan ruang kompak; pilih square atau rotated square pitch jika sisi cangkang harus dibersihkan secara mekanis (water jet/rodding).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tabung $d_o = 19{,}05\text{ mm}$ dengan $P_T = 23{,}81\text{ mm}$ ($P_T/d_o = 1{,}25$), celah antar-tabung hanya $C' = 4{,}76\text{ mm}$. Latihan: hitung luas cangkang yang dibutuhkan untuk 100 tabung pada susunan triangular vs square.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak tabung khusus seperti twisted tube atau helical baffle.</p>
  <h4>Keterkaitan</h4><p>Menjadi input geometri dasar bagi metode Kern (Bab 9B) dan evaluasi pemeliharaan (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai triangular pitch untuk fluida cangkang yang sangat kotor sehingga bundel mustahil dibersihkan secara mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Diameter ekuivalen dan luas aliran silang metode Kern</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan besaran geometri dasar untuk menghitung kecepatan massa sisi shell $G_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $D_e$, $A_s$, dan $G_s$ sisi cangkang pada metode Kern untuk susunan square dan triangular.</p>
  <h4>Poin bahasan</h4><p>Persamaan $D_e$ untuk susunan 90° (square) dan 30° (triangular); definisi luas aliran silang di garis tengah cangkang $A_s = D_s C' B / P_T$; jarak baffle $B$. Sumber: Kern (1950); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Square: $D_e = \frac{4(P_T^2 - \pi d_o^2/4)}{\pi d_o}$. Triangular: $D_e = \frac{4(0{,}43 P_T^2 - 0{,}5\pi d_o^2/4)}{0{,}5\pi d_o}$. $A_s = \frac{D_s C' B}{P_T}$; $G_s = \dot{m}_s / A_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $D_e$ sesuai susunan pitch, hitung $A_s$ memakai diameter dalam cangkang $D_s$ dan jarak baffle $B$ ($0{,}2 D_s \le B \le D_s$), lalu evaluasi $Re_s = G_s D_e / \mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $D_s = 0{,}387\text{ m}$, $B = 0{,}15\text{ m}$, $d_o = 0{,}01905\text{ m}$, $P_T = 0{,}02381\text{ m}$ (triangular), diperoleh $C' = 0{,}00476\text{ m}$, $D_e = 0{,}0138\text{ m}$, dan $A_s = 0{,}0116\text{ m}^2$. Latihan: hitung $G_s$ untuk $\dot{m}_s = 4{,}0\text{ kg/s}$.</p>
  <h4>Batas Cakupan</h4><p>Metode Kern hanya berlaku akurat untuk baffle cut standar 25% tanpa penyimpangan kebocoran ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada perhitungan $h_o$ Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak baffle $B \lt 0{,}2 D_s$ sehingga memicu lonjakan $\Delta P$ dan risiko getaran akibat kecepatan silang berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi perpindahan kalor sisi cangkang metode Kern</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien konveksi $h_o$ menggunakan korelasi empiris Kern ($j_H$ / persamaan pangkat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $h_o$ sisi cangkang metode Kern dan memahami rentang ketidakpastiannya.</p>
  <h4>Poin bahasan</h4><p>Bentuk persamaan Kern $Nu_s = 0{,}36 Re_s^{0{,}55} Pr^{1/3} (\mu/\mu_s)^{0{,}14}$ (rentang $2000 \lt Re_s \lt 10^6$); faktor ketidakpastian ±20% dibanding data uji komersial. Sumber: Kern (1950); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$h_o = 0{,}36 \frac{k}{D_e} \left(\frac{D_e G_s}{\mu}\right)^{0{,}55} \left(\frac{c_p \mu}{k}\right)^{1/3} \left(\frac{\mu}{\mu_s}\right)^{0{,}14}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $D_e$, $G_s$, serta sifat termofisika fluida cangkang pada temperatur rata-rata bulk. Gunakan hasil Kern untuk estimasi awal atau studi pendidikan sebelum verifikasi akhir Bell–Delaware/HTRI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk minyak dengan $G_s = 345\text{ kg/(m}^2\cdot\text{s)}$, $D_e = 0{,}0138\text{ m}$, $\mu = 0{,}0012\text{ Pa}\cdot\text{s}$, $k=0{,}13\text{ W/(m}\cdot\text{K)}$, $Pr=18$, diperoleh $Re_s = 3968$ dan $h_o \approx 850\text{ W/(m}^2\cdot\text{K)}$ (dengan $\mu/\mu_s = 1$). Latihan: uji sensitivitas $h_o$ saat jarak baffle $B$ diperkecil 30%.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan aliran bypass cangkang-bundel secara eksplisit; dapat melebih-lebihkan $h_o$ pada cangkang berjarak celah lebar.</p>
  <h4>Keterkaitan</h4><p>Menyuplai $h_o$ ke perhitungan $U_o$ Bab 7 dan dibandingkan dengan Bell–Delaware di Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil metode Kern memiliki akurasi tinggi pada aliran laminar sisi cangkang atau baffle cut ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar koreksi aliran nyata metode Bell–Delaware</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dekomposisi aliran cangkang menjadi lima jalur paralel A, B, C, E, dan F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi kelima faktor koreksi Bell–Delaware ($J_c, J_l, J_b, J_s, J_r$) terhadap koefisien bank tabung ideal.</p>
  <h4>Poin bahasan</h4><p>Identifikasi aliran: A (kebocoran tabung–baffle), B (aliran silang utama), C (bypass bundel–cangkang), E (kebocoran cangkang–baffle), F (bypass celah lintasan tabung); faktor koreksi $J_c, J_l, J_b, J_s, J_r$. Sumber: Bell (1963); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$h_o = h_i^{\text{ideal}} \cdot J_c \cdot J_l \cdot J_b \cdot J_s \cdot J_r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Bell–Delaware (atau perangkat lunak berbasis metode ini seperti HTRI/Aspen EDR) untuk verifikasi akhir desain industri: evaluasi tiap faktor $J$ guna mendeteksi kebocoran atau bypass dominan (produk $J$ tipikal 0,55–0,75).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penukar panas dengan celah bypass besar tanpa sealing strip, $J_b$ dapat turun hingga 0,65 sehingga memangkas $h_o$ efektif sebesar 35%. Latihan: jelaskan bagaimana pemasangan sealing strip memperbaiki $J_b$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel/persamaan penuh kelima faktor koreksi geometri Bell–Delaware (diberikan secara ringkas sebagai peta konsep).</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kelemahan idealisasi metode Kern (Bab 9C) dan terhubung ke analisis getaran (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran celah bundel-cangkang pada tipe floating-head (TEMA S/T) sehingga overestimasi $h_o$ secara signifikan.</p>
  </details>
  <details>
  <summary><h3>E. Efek baffle cut dan risiko zona stagnan di sisi cangkang</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kinerja perpindahan kalor, penurunan tekanan, dan fouling lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pilihan baffle cut (tipikal 20–35%) untuk mencegah zona mati dan meminimalkan fouling.</p>
  <h4>Poin bahasan</h4><p>Pengaruh baffle cut terlalu kecil (kecepatan tinggi, $\Delta P$ besar) vs terlalu besar (zona stagnan belakang baffle, fouling menumpuk, $h_o$ turun); jenis baffle segmental, double-segmental, dan rod baffle. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Baffle cut ($BC$): rasio tinggi bukaan jendela baffle terhadap diameter dalam cangkang ($D_s$), dinyatakan dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $BC$ 20–25% untuk cairan satu fasa umum; pertimbangkan double-segmental atau no-tubes-in-window bila $\Delta P$ sisi cangkang terlalu tinggi atau ada risiko getaran aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengubah $BC$ dari 25% menjadi 45% memang mengurangi $\Delta P$, namun memperbesar zona resirkulasi mati yang mempercepat deposisi lumpur. Latihan: pilih jenis baffle untuk uap bertekanan rendah yang memiliki batas $\Delta P$ ketat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan CFD 3D sisi cangkang.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perhitungan penurunan tekanan sisi cangkang di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang baffle cut melebihi 35% pada fluida berlumpur sehingga menciptakan area mati tempat sedimen menumpuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penurunan Tekanan (Pressure Drop) dan Daya Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan kehilangan tekanan sisi tabung dan sisi cangkang, konversi menuju daya pemompaan, serta trade-off hidrolik terhadap koefisien perpindahan kalor.</p>
  <details>
  <summary><h3>A. Penurunan tekanan sisi tabung: gesekan lurus dan belokan balik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\Delta P_t$ total menggunakan persamaan Darcy–Weisbach dan kerugian belokan lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan tekanan gesek, kerugian belokan balik (return loss), dan total $\Delta P_t$ pada penukar panas tabung.</p>
  <h4>Poin bahasan</h4><p>Komponen $\Delta P_t$: gesekan lurus pada $N_p$ lintasan + kerugian kontraksi/ekspansi nozzle + belokan balik (4 velocity heads per pass menurut Kern); peran viskositas $(\mu/\mu_s)^{0{,}14}$. Sumber: Kakaç dkk. (2020); Kern (1950).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P_t = \left[ f \frac{L N_p}{d_i} + 4 N_p \right] \frac{\rho v_t^2}{2}$ (Pa); $f$: faktor gesek Darcy; $N_p$: jumlah lintasan tabung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $f$ Darcy dari Petukhov/Haaland (bukan Fanning tanpa faktor 4). Evaluasi $\Delta P_{\text{gesek}}$ dan $\Delta P_{\text{return}}$ terpisah agar terlihat komponen dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $f=0{,}02142$, $L=4{,}0\text{ m}$, $N_p=2$, $d_i=0{,}01575\text{ m}$, $\rho=988\text{ kg/m}^3$, $v_t=1{,}6\text{ m/s}$ diperoleh $\Delta P_{\text{fric}} = 13{,}76\text{ kPa}$, $\Delta P_{\text{ret}} = 10{,}12\text{ kPa}$, dan $\Delta P_{\text{tot}} = 23{,}87\text{ kPa}$. Latihan: hitung ulang jika $N_p$ dinaikkan menjadi 4 pada luas total tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan penurunan tekanan pada pipa penghubung eksternal menuju header pabrik.</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai $f$ Petukhov dari Bab 8C dan menjadi dasar perhitungan daya pompa Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor gesek Fanning langsung ke dalam persamaan Darcy–Weisbach sehingga $\Delta P$ terhitung seperempat nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan tekanan sisi cangkang metode Kern</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi $\Delta P_s$ pada aliran melintasi bundel tabung dan jendela baffle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan tekanan sisi cangkang menggunakan persamaan Kern dan batas kecepatan aman.</p>
  <h4>Poin bahasan</h4><p>Jumlah penyeberangan bundel $N_b + 1 = L/B$; faktor gesek cangkang Kern $f_s = \exp(0{,}576 - 0{,}19\ln Re_s)$ untuk $400 \lt Re_s \lt 10^6$; batasan erosi dan getaran. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P_s = \frac{f_s G_s^2 D_s (N_b + 1)}{2 \rho D_e (\mu/\mu_s)^{0{,}14}}$ (Pa); $N_b$: jumlah baffle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $N_b + 1$, evaluasi $f_s$ (atau baca grafik Kern), substitusikan $G_s$ dan $D_e$ dari Bab 9B, lalu bandingkan $\Delta P_s$ terhadap $\Delta P_{\max}$ pada datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $D_s = 0{,}387\text{ m}$, $B = 0{,}15\text{ m}$, $L = 3{,}0\text{ m}$ ($N_b+1=20$), mempersempit $B$ menjadi $0{,}10\text{ m}$ menaikkan $G_s$ 1,5× dan $N_b+1$ 1,5× sehingga $\Delta P_s$ melonjak lebih dari 3×. Latihan: evaluasi trade-off $B$ pada batas $\Delta P_s \le 50\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Akurasi metode Kern lebih konservatif untuk $\Delta P_s$ dibanding $h_o$; untuk proyek kritis verifikasi dengan Bell–Delaware.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan evaluasi $h_o$ metode Kern (Bab 9C).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa penurunan tekanan nozzle masuk/keluar sisi cangkang ($\rho v_n^2$) terhadap batas erosi TEMA.</p>
  </details>
  <details>
  <summary><h3>C. Daya pemompaan, blower, dan biaya operasi hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penurunan tekanan fluida langsung ke konsumsi listrik motor pompa atau kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya hidraulik dan daya poros pompa/blower yang dibutuhkan untuk mengatasi $\Delta P$ penukar panas.</p>
  <h4>Poin bahasan</h4><p>Persamaan daya pompa/kipas dari laju alir volumetrik $\dot{V}$ dan efisiensi total $\eta_p$; konsekuensi biaya energi tahunan akibat desain $\Delta P$ terlalu tinggi. Sumber: Kakaç dkk. (2020); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$W_{\text{pump}} = \frac{\dot{V} \Delta P}{\eta_p} = \frac{\dot{m} \Delta P}{\rho \eta_p}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah $\Delta P$ ke Pa, hitung $\dot{V} = \dot{m}/\rho$ ($\text{m}^3/\text{s}$), bagi dengan efisiensi pompa/motor gabungan $\eta_p$ (tipikal 0,65–0,80 untuk cairan, 0,55–0,70 untuk kipas udara).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari Bab 10A ($\Delta P_{\text{tot}} = 23{,}87\text{ kPa}$), jika $\dot{V} = 0{,}015\text{ m}^3/\text{s}$ dan $\eta_p = 0{,}72$, maka $W_{\text{pump}} = 497{,}4\text{ W}$. Latihan: hitung biaya listrik tahunan (8000 jam/tahun) pada tarif Rp1.445/kWh jika $\Delta P$ turun 10 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kenaikan $\Delta P$ akibat fouling selama siklus operasi (wajib diberi margin 15–25%).</p>
  <h4>Keterkaitan</h4><p>Menyuplai komponen biaya operasi (OPEX) ke Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efisiensi pompa/motor ($\eta_p$) sehingga daya listrik terhitung lebih rendah daripada kebutuhan aktual.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan fluida optimal dan batas erosi/korosi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jendela kecepatan kerja yang mencegah fouling sekaligus erosi dinding tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang kecepatan aliran yang aman di dalam tabung untuk air, minyak, dan gas.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal cairan di dalam tabung: air bersih 1,0–2,5 m/s (baja karbon), 1,5–3,0 m/s (baja tahan karat/titanium); minyak kental 0,5–1,5 m/s; batas $\rho v^2$ nozzle TEMA untuk mencegah erosi impingement. Sumber: API 660 (2015); ISO 16812:2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Momentum fluks nozzle: $\rho v_n^2$ ($\text{kg/(m}\cdot\text{s}^2)$ atau Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $v_t$ berada di atas batas minimum (mencegah pengendapan sedimen) dan di bawah batas maksimum (mencegah erosi/kavitasi). Pasang impingement plate di bawah nozzle masuk bila $\rho v_n^2$ melampaui ambang TEMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air laut pada kecepatan 0,4 m/s dalam tabung kuningan/Cu-Ni memicu penempelan biofouling cepat, sedangkan kecepatan 4,0 m/s berisiko memicu erosion-corrosion. Latihan: periksa $\rho v_n^2$ untuk nozzle masuk air 100 mm pada debit 0,025 $\text{m}^3/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Ambang erosi bergantung kuat pada material tabung dan kandungan padatan tersuspensi.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pengendalian fouling (Bab 11) dan getaran mekanis (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan \lt 0,6 m/s pada air pendingin menara hanya untuk mengejar $\Delta P$ rendah.</p>
  </details>
  <details>
  <summary><h3>E. Rasio manfaat termal-hidrolik (j/f) dan pemilihan U optimal</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan koefisien $U$ yang lebih tinggi dengan lonjakan daya pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efektivitas beberapa opsi kecepatan/geometri menggunakan rasio $Q/W_{\text{pump}}$ atau faktor $j/f$.</p>
  <h4>Poin bahasan</h4><p>Skala fisika: pada aliran turbulen $h \propto v^{0{,}8}$, sedangkan $W_{\text{pump}} \propto v^{2{,}8}$–$v^3$; mengapa mengejar $U$ setinggi mungkin secara membabi buta merugikan secara ekonomi. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kinerja termal-hidrolik: $\text{PEC} = \frac{Q}{W_{\text{pump}}}$ (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi minimal tiga titik kecepatan operasi, plot kurva biaya modal (turun seiring $U$ naik) terhadap biaya pompa (naik kubik), lalu cari titik minimum biaya total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan kecepatan tabung sebesar 50% menaikkan $h_i$ sekitar 38% ($1{,}5^{0{,}8}$), tetapi menaikkan daya pompa sekitar 211% ($1{,}5^{2{,}8}$). Latihan: hitung rasio perubahan $U_o$ dan $W_{\text{pump}}$ pada data Bab 7A dan Bab 10A.</p>
  <h4>Batas Cakupan</h4><p>Hanya mempertimbangkan biaya operasional fluida satu sisi dalam satu penukar panas.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis keekonomian terpadu pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan desain kompak ber-$\Delta P$ tinggi pada pompa sentrifugal lama yang tidak memiliki head cadangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengotoran (Fouling), Mekanisme, dan Pengelolaan Resistansi Rf</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas enam mekanisme utama fouling, pemodelan pertumbuhan asimtotik terhadap waktu, data standar resistansi fouling TEMA, serta strategi pengendalian operasional.</p>
  <details>
  <summary><h3>A. Enam mekanisme utama fouling pada penukar panas industri</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jenis endapan agar strategi mitigasi dan pembersihan tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi mekanisme fouling berdasarkan jenis fluida, temperatur dinding, dan kondisi operasi.</p>
  <h4>Poin bahasan</h4><p>Fouling partikulat (sedimentasi), kristalisasi (scaling garam CaCO3/CaSO4), reaksi kimia (polimerisasi/coking), korosi, biologis (biofouling/alga), dan pembekuan (solidification). Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_f(t) = \frac{1}{U(t)} - \frac{1}{U_{\text{clean}}}$ ($\text{m}^2\cdot\text{K/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sampel endapan atau identifikasi sifat kimia fluida, temperatur dinding ($T_s$), dan kecepatan alir untuk memetakan mekanisme dominan sebelum memilih inhibitor kimia atau metode pembersihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endapan kerak keras putih pada sisi air pendingin bersuhu dinding > 60 °C mengindikasikan fouling kristalisasi (CaCO3), sedangkan lendir hijau/cokelat pada air sungai menandakan biofouling. Latihan: tentukan mekanisme dominan pada pendingin minyak mentah 280 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika kimia rinci untuk setiap aditif antiscalant komersial.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke perawatan dan pembersihan (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu jenis pembersih asam untuk seluruh jenis fouling termasuk endapan coking organik atau biofilm.</p>
  </details>
  <details>
  <summary><h3>B. Model pertumbuhan fouling Kern–Seaton (asimtotik)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan laju pengendapan terhadap laju pelepasan akibat tegangan geser aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan kurva asimtotik Kern–Seaton untuk meramalkan penurunan $U(t)$ sepanjang waktu operasi.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan laju deposisi ($\dot{m}_d$) dan laju erosi/pelepasan ($\dot{m}_r$); makna nilai asimtot $R_f^*$; waktu paruh fouling; efek positif kecepatan aliran tinggi terhadap penurunan $R_f^*$. Sumber: Kern & Seaton (1959); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_f(t) = R_f^*(1 - e^{-t/\tau})$; $\tau$: konstanta waktu fouling (jam atau hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan parameter $R_f^*$ dan $\tau$ dari data historis penurunan $U(t)$, lalu jadwalkan pembersihan saat $Q$ aktual hampir gagal memenuhi target beban minimum proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $R_f^* = 0{,}00040\text{ m}^2\cdot\text{K/W}$ dan $\tau = 90\text{ hari}$, maka setelah 90 hari fouling mencapai 63,2% nilai asimtot ($0{,}000253\text{ m}^2\cdot\text{K/W}$). Latihan: hitung kapan $R_f(t)$ mencapai 90% nilai $R_f^*$.</p>
  <h4>Batas Cakupan</h4><p>Tidak semua sistem mencapai asimtot; beberapa fouling reaksi kimia (coking) bertumbuh linear hingga menyumbat total.</p>
  <h4>Keterkaitan</h4><p>Menentukan interval pembersihan preventif di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan laju fouling selalu konstan linear sepanjang masa pakai penukar panas.</p>
  </details>
  <details>
  <summary><h3>C. Nilai standar resistansi fouling TEMA dan risikonya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan angka $R_f$ industri serta bahaya over-specifying fouling factor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $R_f$ yang proporsional dari referensi TEMA dan memahami paradoks penambahan $R_f$ berlebih.</p>
  <h4>Poin bahasan</h4><p>Nilai referensi: air menara pendingin olahan ($0{,}00018\text{–}0{,}00035\text{ m}^2\cdot\text{K/W}$), air laut (\lt  50 °C: $0{,}00009\text{–}0{,}00018$), minyak solar/ringan ($0{,}00035$), minyak mentah ($0{,}00053\text{–}0{,}00088$), uap bersih ($0{,}00009$). Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{f,\text{design}} = R_{f,i}(d_o/d_i) + R_{f,o}$ ($\text{m}^2\cdot\text{K/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi apakah nilai $R_f$ dari klien wajar terhadap kualitas fluida; hindari menumpuk margin ganda (misal $R_f$ sangat besar sekaligus overdesign luas 25%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Bab 7A, menambahkan $R_{f,i}=0{,}00018$ dan $R_{f,o}=0{,}00035$ menurunkan $U_o$ dari $1131{,}5$ menjadi $688{,}9\text{ W/(m}^2\cdot\text{K)}$ (-39,1%). Latihan: bandingkan dampak $R_f = 0{,}0002$ pada PHE ($U_{\text{clean}} = 4000$) dibanding penukar panas gas–gas ($U_{\text{clean}} = 40$).</p>
  <h4>Batas Cakupan</h4><p>Angka TEMA bersifat pedoman historis umum, bukan jaminan kinerja atau batas hukum.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perhitungan $U$ Bab 7A dan evaluasi PHE Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai $R_f$ besar pada PHE sehingga luas bertambah 100%, kecepatan turun, dan justru mempercepat laju fouling aktual.</p>
  </details>
  <details>
  <summary><h3>D. Dampak temperatur dinding dan kecepatan aliran pada fouling</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan termal dengan laju penumpukan kerak dan degradasi fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodifikasi penempatan fluida (shell vs tube) dan batas temperatur dinding untuk menekan fouling.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas coking/scaling terhadap kenaikan $T_s$ eksponensial (Arrhenius); efek penyapuan mekanis tegangan geser tinggi pada sisi tabung; aturan umum fluida lebih kotor ditempatkan di sisi tabung. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser dinding: $\tau_w = \frac{f}{8}\rho v^2$ (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan fluida yang lebih kotor/berisiko kerak di dalam tabung karena kecepatan lebih mudah dikontrol dan pembersihan mekanis jauh lebih mudah dibanding sisi cangkang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan kecepatan air dari 1,0 ke 2,0 m/s menaikkan tegangan geser $\tau_w$ hampir empat kali lipat, sehingga menunda penumpukan lumpur secara signifikan. Latihan: putuskan penempatan shell vs tube untuk pasangan air sungai berlumpur dan uap bersih.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan berlebih di atas batas erosi (Bab 10D) justru merusak lapisan pasivasi logam.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan pertimbangan penempatan fluida pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaruh air pendingin berkualitas buruk di sisi cangkang hanya karena lebih murah untuk satu kali fabrikasi.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan fouling daring melalui faktor kebersihan (CF)</h3></summary>
  <p><strong>Catatan:</strong> Melacak kondisi penukar panas selama beroperasi tanpa harus membuka unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung cleanliness factor (CF) dari data sensor operasi dan menafsirkannya untuk jadwal perawatan.</p>
  <h4>Poin bahasan</h4><p>Definisi $CF = U_{\text{aktual}}/U_{\text{bersih}}$ atau perbandingan resistansi; tren penurunan $CF$ bersama kenaikan $\Delta P$; indikator pemicu pembersihan. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$CF = \frac{U_{\text{aktual}}(t)}{U_{\text{clean}}} \times 100\%$; atau fouling resistance $R_f(t) = \frac{1}{U_{\text{aktual}}(t)} - \frac{1}{U_{\text{clean}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat data stabil harian ($\dot{m}, T_{h,i}, T_{h,o}, T_{c,i}, T_{c,o}, \Delta P$), validasi neraca energi (Bab 2E), hitung $U_{\text{aktual}}$, lalu plot tren $R_f(t)$ dan $CF$ terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari Bab 7A, kondisi desain kotor ($688{,}9 / 1131{,}5$) setara $CF = 60{,}9\%$. Jika operasi turun di bawah $CF = 55\%$, penjadwalan pembersihan harus segera dilakukan. Latihan: interpretasikan kondisi ketika $CF$ turun tetapi $\Delta P$ tidak naik (kemungkinan bypass atau kesalahan sensor).</p>
  <h4>Batas Cakupan</h4><p>Sensitif terhadap kebocoran termal atau kesalahan kalibrasi termokopel.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada pemantauan commissioning dan maintenance Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan kenaikan $\Delta P$ sebagai indikator fouling tanpa memantau penurunan $U_{\text{aktual}}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perancangan Termal Penukar Panas Shell-and-Tube</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan nomenklatur TEMA, penempatan fluida shell vs tube, prosedur desain penuh, dan tinjauan batas mekanis/getaran aliran sebagai konteks keselamatan.</p>
  <details>
  <summary><h3>A. Nomenklatur TEMA tiga huruf dan pemilihan tipe utama</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sistem kode standar TEMA untuk bagian depan, cangkang, dan kepala belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode TEMA (AES, BEM, AKT, NEN) dan memilih kombinasi yang tepat bagi kebutuhan ekspansi termal serta pembersihan.</p>
  <h4>Poin bahasan</h4><p>Arti kode front-end (A, B, N), shell (E, F, G, H, J, K, X), rear-end (L, M, N, S, T, U); tipe fixed tubesheet (BEM) vs U-tube (BEU) vs floating head (AES). Sumber: TEMA Edisi ke-10/11; API 660 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Kode TEMA: `[Front][Shell][Rear]` (contoh: `AES` = Channel & removable cover / One-pass shell / Floating head with backing device).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga kriteria utama: (1) selisih temperatur fluida (> 50 °C memerlukan ekspansi termal: U-tube/floating head/expansion joint); (2) kebutuhan pembersihan luar (removable bundle); (3) biaya dan risiko kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk minyak panas 260 °C dengan fouling berat di kedua sisi, tipe `AES` atau `AET` dipilih karena bundel dapat ditarik keluar dan bebas memuai. Latihan: jelaskan mengapa `BEM` cocok untuk fluida bersih dengan beda temperatur kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail perhitungan ketebalan tubesheet, flens, dan baut.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan gambaran umum Bab 1D ke standar industri aktual.</p>
  <h4>Kesalahan umum</h4><p>Memakai fixed tubesheet (`BEM`) pada beda temperatur besar (> 80 °C) tanpa expansion joint sehingga memicu kegagalan sambungan tabung–tubesheet.</p>
  </details>
  <details>
  <summary><h3>B. Aturan penempatan fluida: sisi tabung vs sisi cangkang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penempatan optimum dua fluida guna menyeimbangkan keselamatan, korosi, biaya, dan kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan fluida mana yang mengalir di dalam tabung dan di luar tabung menggunakan hierarki pertimbangan rekayasa.</p>
  <h4>Poin bahasan</h4><p>Urutan prioritas: (1) fluida bertekanan tinggi di sisi tabung (dinding tipis lebih hemat); (2) fluida korosif di sisi tabung (membatasi material paduan mahal); (3) fluida kotor di sisi tabung; (4) fluida berviskositas tinggi/laju kecil di sisi cangkang agar turbulen lebih mudah tercapai. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tunggal; menggunakan matriks keputusan berjenjang berbasis risiko dan biaya material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau kelima kriteria secara berurutan; bila terjadi konflik (misal fluida bertekanan tinggi sekaligus sangat kental), evaluasi opsi biaya dan kebutuhan pembersihan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air pendingin korosif bertekanan 0,5 MPa dan minyak pelumas kental 0,3 MPa ditempatkan air di sisi tabung dan minyak di sisi cangkang. Latihan: tentukan penempatan untuk uap jenuh 2,0 MPa yang memanaskan larutan asam sulfat encer 0,4 MPa.</p>
  <h4>Batas Cakupan</h4><p>Hanya aturan panduan awal; studi kasus khusus dapat memerlukan pengecualian.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11D terkait mitigasi fouling.</p>
  <h4>Kesalahan umum</h4><p>Menaruh fluida bertekanan sangat tinggi di sisi cangkang sehingga membutuhkan cangkang tebal yang sangat mahal.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur iterasi desain lengkap shell-and-tube (sizing & rating)</h3></summary>
  <p><strong>Catatan:</strong> Merangkai seluruh komponen termal dan hidrolik menjadi satu alur kerja sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi iterasi perancangan penukar panas shell-and-tube hingga memenuhi syarat $U$, overdesign, dan $\Delta P$.</p>
  <h4>Poin bahasan</h4><p>Tahapan: tetapkan tipe TEMA → estimasi $U$ awal → hitung $A$ dan jumlah tabung ($N_t$) → pilih $D_s$ dari tabel tube count → pilih $B$ → hitung $h_i, h_o, U_o$ → hitung $\Delta P_t, \Delta P_s$ → sesuaikan $N_p, L, B$ hingga lulus seluruh batas. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Overdesign aman: 10–20%; kecepatan tabung air: 1,0–2,5 m/s; batas $\Delta P$: sesuai datasheet (tipikal 30–70 kPa untuk cairan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengubah lebih dari satu parameter geometri dalam satu iterasi tanpa mencatat efek berantainya pada $h$, $\Delta P$, dan jumlah lintasan tabung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\Delta P_t$ melampaui batas tetapi $\Delta P_s$ longgar, kurangi jumlah lintasan tabung $N_p$ (misal 4 → 2) atau pakai tabung lebih pendek dan cangkang lebih besar. Latihan: susun lembar kerja Excel/Python untuk 1 kasus desain penuh.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi getaran dan desain mekanis tetap harus diselesaikan oleh insinyur mekanikal/software spesialis sebelum fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3, 4, 7, 8, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $B$ dan $N_p$ bersamaan tanpa memeriksa apakah $h_o$ jatuh terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>D. Batas keselamatan mekanis dan getaran akibat aliran (FIV)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan batasan mekanis TEMA/ASME sebagai pagar keselamatan desain termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali fenomena getaran akibat aliran (flow-induced vibration) dan parameter batas desain bejana tekan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme FIV: vortex shedding, fluidelastic instability, turbulent buffeting, acoustic resonance; batas kecepatan kritis di jendela baffle; rujukan kode ASME BPVC Sec. VIII Div. 1 (2025) & ISO 16812:2019 sebagai konteks keselamatan (bukan desain mekanis penuh). Sumber: TEMA; ASME BPVC Sec. VIII Div. 1 (2025); ISO 16812:2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pelepasan pusaran (vortex shedding): $f_v = St \cdot \frac{v}{d_o}$; $St$: bilangan Strouhal (tipikal 0,2–0,3 untuk susunan berkas tabung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan bentang tak tertopang tabung (unsupported span) tidak melampaui batas maksimum TEMA dan periksa agar kecepatan aliran silang di bawah kecepatan kritis fluidelastic.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara berkecepatan tinggi melintasi tabung ramping pada bentang baffle 1,5 m dapat memicu resonansi suara dan kegagalan lelah tabung di tepi bafflesheet. Latihan: hitung frekuensi vortex shedding untuk tabung $d_o = 19{,}05\text{ mm}$ pada $v = 1{,}2\text{ m/s}$ dan $St = 0{,}22$.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas desain mekanis rinci (ketebalan dinding bejana tekan, perancangan flens, dan pengelasan penuh ASME Sec. VIII Div. 1).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan keselamatan pada akhir perancangan shell-and-tube.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar jarak baffle $B$ secara berlebihan demi memangkas $\Delta P_s$ tanpa menyadari risiko getaran dan kelelahan tabung.</p>
  </details>
  <details>
  <summary><h3>E. Alat bantu modern: HTRI, Aspen EDR, dan audit hasil simulasi</h3></summary>
  <p><strong>Catatan:</strong> Menekankan peran verifikasi manual terhadap keluaran perangkat lunak komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kewajaran hasil simulasi perangkat lunak penukar panas memakai perhitungan dasar LMTD, $U$, dan $\Delta P$.</p>
  <h4>Poin bahasan</h4><p>Mengapa perangkat lunak (HTRI Xchanger Suite, Aspen EDR) menjadi standar industri; daftar periksa audit keluaran simulasi (neraca energi, distribusi aliran A–F, kecepatan nozzle, getaran, overdesign, kurva fouling). Sumber: Kakaç dkk. (2020); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Error check: deviasi $Q_{\text{software}}$ vs $Q_{\text{manual}}$, kewajaran $F$ dan $\Delta P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan sanity check tangan terhadap (1) neraca energi $Q$, (2) LMTD dan $F$, (3) nilai $U$ terhadap rentang fisika, dan (4) batas $\rho v^2$ nozzle sebelum menandatangani datasheet akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: input satuan kPa yang keliru sebagai bar di software langsung menghasilkan overdesign tidak wajar atau kegagalan $\Delta P$; audit manual langsung menangkapnya. Latihan: buat checklist audit 8 butir untuk review printout HTRI/EDR.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengoperasian antarmuka perangkat lunak berlisensi tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh teori Bab 1–12 ke praktik industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil simulasi perangkat lunak secara mentah tanpa memvalidasi input sifat fluida dan batas fouling.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan pertimbangan sambungan tabung–tubesheet dan akses perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tipe sambungan mekanis terhadap keandalan termal dan kemudahan perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sambungan rolled-expanded, strength-welded, dan seal-welded pada tubesheet beserta implikasi pemeliharaannya.</p>
  <h4>Poin bahasan</h4><p>Jenis sambungan: ekspansi mekanis (roller expanded) untuk tekanan rendah–sedang; las + ekspansi untuk fluida bertekanan tinggi atau berbahaya; kebutuhan ruang tarik bundel (bundle pull clearance). Sumber: API 660 (2015); ISO 16812:2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; fokus pada prinsip keandalan sambungan dan tata letak perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bersama tim mekanikal apakah fluida berbahaya memerlukan seal-weld agar mencegah kebocoran internal di antarmuka tabung–tubesheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penukar panas uap bertekanan 4,0 MPa atau fluida beracun, sambungan roller-expanded saja tidak memadai sehingga wajib memakai strength-welded dan expanded joint sesuai API 660. Latihan: sebutkan konsekuensi tata letak bila jarak bebas di depan channel cover kurang dari panjang tabung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kualifikasi prosedur las (WPS/PQR) maupun parameter torsi roller expansion rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju perawatan dan inspeksi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan ruang bebas tarik bundel pada desain tata letak skid pabrik sehingga tabung tidak bisa dikeluarkan saat turnaround.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Penukar Panas Pelat Bergasket (Gasketed Plate Heat Exchanger)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi pelat chevron bergelombang, korelasi perpindahan kalor dan penurunan tekanan tinggi pada PHE, serta batas temperatur/tekanan elastomer.</p>
  <details>
  <summary><h3>A. Arsitektur pelat chevron, pola aliran, dan keunggulan kompak</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan anatomi gasketed PHE dan alasan koefisien $U$ yang 3–5 kali lipat shell-and-tube.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan struktur pelat bergelombang (chevron angle $\beta$), saluran tipis, distribusi paralel/seri, dan keunggulan pembersihan serta modularitas PHE.</p>
  <h4>Poin bahasan</h4><p>Anatomi frame, pelat tekan, pelat chevron, elastomer gasket, port corner; efek sudut chevron lunak (30°) vs keras (60°); pendekatan temperatur sangat kecil (1–2 K). Sumber: Kakaç dkk. (2020); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut chevron $\beta$: sudut alur gelombang terhadap arah aliran utama; jarak antar-pelat $b$ (tipikal 2–5 mm); diameter hidraulik $D_h \approx 2b / \phi$ ($\phi$: faktor pembesaran luas permukaan, tipikal 1,15–1,25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi susunan lintasan (pass arrangement, misal 1-1 atau 2-2) sesuai rasio debit kedua fluida dan batas $\Delta P$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jarak celah $b = 3{,}0\text{ mm}$ dan $\phi = 1{,}20$, diameter hidraulik PHE hanya $D_h = 5{,}0\text{ mm}$, memicu turbulensi dini bahkan pada $Re \approx 400\text{–}800$. Latihan: jelaskan mengapa PHE sangat populer di industri pangan/pasteurisasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas brazed PHE (BPHE) untuk refrigerasi (Buku 52) atau welded plate khusus tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan tipe Bab 1D dan kontras terhadap shell-and-tube Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PHE selalu lebih murah tanpa menghitung biaya penggantian berkala gasket elastomer.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi perpindahan kalor dan gesekan sisi pelat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien konveksi $h$ dan faktor gesek $f$ berbasis diameter hidraulik $D_h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan bentuk korelasi empiris Nusselt dan Fanning/Darcy khusus pelat bergelombang.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum $Nu = C_h Re^n Pr^{1/3} (\mu/\mu_s)^{0{,}14}$ dan $f = K_p / Re^m$; ketergantungan kuat konstanta $C_h, n, K_p, m$ pada sudut chevron $\beta$ dan data spesifik pabrikan. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$Nu = \frac{h D_h}{k} = C_h Re^n Pr^{1/3} (\mu/\mu_s)^{0{,}14}$; nilai tipikal sudut $\beta = 45^\circ$: $C_h \approx 0{,}26\text{–}0{,}30$, $n \approx 0{,}65\text{–}0{,}72$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil konstanta $(C_h, n)$ sesuai sudut chevron pelat terpilih; hitung $Re = G_{ch} D_h / \mu$ di dalam satu kanal; evaluasi $h$, kemudian hitung $U$ dengan memperhitungkan resistansi pelat tipis ($k_w$ baja tahan karat ~15 W/(m·K), tebal 0,5–0,8 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $h_i = 9000$, $h_o = 8500\text{ W/(m}^2\cdot\text{K)}$, pelat SS316 tebal 0,6 mm ($R_w = 0{,}00004$), dan fouling ringan ($R_{f,\text{tot}} = 0{,}00006$), diperoleh $U \approx 3040\text{ W/(m}^2\cdot\text{K)}$. Latihan: bandingkan jumlah pelat yang diperlukan untuk $Q = 500\text{ kW}$ dibanding shell-and-tube.</p>
  <h4>Batas Cakupan</h4><p>Konstanta korelasi bervariasi antar-merek; desain akhir wajib divalidasi dengan katalog pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mengikuti logika resistansi menyeluruh Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan korelasi Dittus–Boelter pipa lurus untuk saluran bergelombang PHE.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan tekanan port, kanal, dan koreksi efek ujung</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pembatasan hidrolik akibat kecepatan tinggi di port corner dan celah tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen penurunan tekanan kanal bergelombang dan port manifold pada PHE.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\Delta P_{\text{ch}}$ dan $\Delta P_{\text{port}} = 1{,}4 N_p \frac{\rho v_p^2}{2}$; fenomena maldistribusi pada jumlah pelat terlalu banyak; batas $\Delta P$ umum. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P_{\text{tot}} = \Delta P_{\text{ch}} + \Delta P_{\text{port}} + \Delta P_{\text{elev}}$ (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa agar $\Delta P_{\text{port}}$ tidak mendominasi (> 20–30% total) agar aliran merata ke seluruh pelat paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambah 50% jumlah pelat paralel menurunkan kecepatan di kanal tetapi dapat memperburuk maldistribusi jika ukuran port inlet terlalu kecil. Latihan: identifikasi gejala maldistribusi pada paket 120 pelat.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan distribusi tekanan numerik per kanal secara CFD.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan evaluasi hidrolik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan $\Delta P_{\text{port}}$ saat menaikkan laju alir pada PHE berkapasitas besar.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan material pelat dan batas operasi gasket elastomer</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keamanan kimia, tekanan, dan temperatur kerja bagi gasket PHE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi material pelat (SS316L, Titanium, Hastelloy) dan gasket (NBR, EPDM, Viton/FKM).</p>
  <h4>Poin bahasan</h4><p>Batas temperatur dan tekanan umum gasketed PHE ($\le 2{,}5\text{ MPa}$, $\le 160\text{–}180\text{ °C}$ tergantung elastomer); kompatibilitas kimia (NBR untuk minyak, EPDM untuk air/glikol/uap ringan, FKM untuk suhu tinggi/kimia keras). Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; menggunakan tabel kompatibilitas fluida dan kurva P–T material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan fluida panas dan dingin terhadap kedua sisi gasket; bila salah satu fluida mengandung hidrokarbon aromatik atau suhu > 180 °C, pertimbangkan semi-welded/welded PHE atau kembali ke shell-and-tube.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemakaian gasket EPDM untuk minyak pelumas hidrolik menyebabkan pembengkakan cepat dan kebocoran eksternal berbahaya. Latihan: tentukan pasangan pelat dan gasket untuk pendingin air laut (klorida tinggi) terhadap air tawar tertutup.</p>
  <h4>Batas Cakupan</h4><p>Batas suhu dan tekanan spesifik mengikuti sertifikasi produsen gasket.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi keselamatan proses dengan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelat baja tahan karat 316L untuk air laut hangat tanpa mengecek risiko pitting corrosion.</p>
  </details>
  <details>
  <summary><h3>E. Fouling rendah pada PHE dan keuntungan ekspansi modular</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fouling factor desain PHE harus jauh lebih kecil daripada TEMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan tegangan geser tinggi menekan fouling di PHE dan menghitung fleksibilitas penambahan pelat.</p>
  <h4>Poin bahasan</h4><p>Peran turbulensi kuat ($Re$ kritis rendah) mencegah deposisi; bahaya penyumbatan oleh serat/partikel kasar (> 1–2 mm) sehingga wajib memakai strainer; kemampuan menambah/mengurangi pelat pada frame yang sama. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin $R_f$ tipikal PHE: $0{,}00001\text{–}0{,}00005\text{ m}^2\cdot\text{K/W}$ (jauh di bawah shell-and-tube).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang Y-strainer berukuran mesh halus di sisi inlet air sungai/menara pendingin; rencanakan panjang frame cadangan bila kapasitas pabrik berpotensi diperluas 15–25%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan nilai TEMA $0{,}00035\text{ m}^2\cdot\text{K/W}$ pada PHE dengan $U_{\text{clean}} = 4000\text{ W/(m}^2\cdot\text{K)}$ akan menaikkan luas permukaan desain hampir 2,4× lipat secara keliru. Latihan: hitung kenaikan luas tersebut secara eksak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pembongkaran/perakitan CIP (dibahas di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11C dengan desain praktis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyambung PHE langsung ke air sungai tanpa strainer sehingga saluran 3 mm tersumbat serat dalam hitungan hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Penukar Panas Berpendingin Udara Bersirip (Finned Air Cooler)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan desain dasar air-cooled heat exchanger (ACHE) untuk lokasi minim air pendingin, mencakup geometri sirip, konveksi udara, daya kipas, serta kontrol musim/malam.</p>
  <details>
  <summary><h3>A. Konstruksi, keunggulan, dan aplikasi finned air cooler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen utama ACHE tipe forced-draft vs induced-draft.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan konfigurasi forced-draft dan induced-draft pada ACHE berdasarkan kebutuhan perawatan dan resirkulasi udara panas.</p>
  <h4>Poin bahasan</h4><p>Komponen: finned tube bundle, header box, plenum, fan & louver, motor/belt drive; perbandingan forced-draft (kipas di bawah, dingin, mudah dirawat) vs induced-draft (kipas di atas, sebaran udara merata, minim resirkulasi). Sumber: Kakaç dkk. (2020); API 661 / ISO 13706.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe `forced-draft` (kipas mendorong udara ambient ke bundel) vs `induced-draft` (kipas menarik udara keluar dari atas bundel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih induced-draft untuk temperatur proses tinggi atau area berisiko resirkulasi udara panas tinggi; pilih forced-draft jika suhu udara buang rendah dan akses perawatan motor/kipas menjadi prioritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di kilang atau PLTP beriklim panas, ACHE menggantikan cooling tower saat sumber air tawar terbatas atau biaya water treatment tinggi. Latihan: identifikasi kelebihan kebisingan dan proteksi matahari pada tipe induced-draft.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kondensor udara vakum raksasa (ACC) pembangkit uap secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur crossflow (Bab 6B) dan sirip (Bab 7C).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jarak bebas tanah dan arah angin dominan yang menyebabkan resirkulasi udara panas masuk kembali ke kipas.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi sirip annular dan luas permukaan eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menguantifikasi peningkatan luas perpindahan kalor akibat sirip melingkar pada tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio luas sirip terhadap tabung polos dan dampak ketebalan/jarak sirip terhadap perpindahan kalor udara.</p>
  <h4>Poin bahasan</h4><p>Geometri sirip melingkar (diameter luar $d_f$, jarak fin pitch, jumlah sirip per meter 275–433 fins/m); efisiensi sirip $\eta_f$ untuk baja karbon vs aluminium; rasio ekstensi luas (15–25×). Sumber: Bergman dkk. (2018); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter sirip: $m = \sqrt{\frac{2 h_o}{k_f t_f}}$ ($\text{m}^{-1}$); efisiensi permukaan total $\eta_o = 1 - \frac{A_f}{A_t}(1 - \eta_f)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kepadatan sirip moderat (sekitar 315–394 fins/m) agar tidak mudah tersumbat debu/serangga dan $\Delta P_{\text{air}}$ tetap terkendali; gunakan aluminium (k ~200 W/(m·K)) agar $\eta_f$ tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $h_o = 55\text{ W/(m}^2\cdot\text{K)}$, sirip aluminium $t_f = 0{,}4\text{ mm}$ ($k_f = 200$) memberi $m = 37{,}1\text{ m}^{-1}$, menghasilkan $\eta_f$ jauh lebih tinggi dibanding sirip baja karbon ($k_f = 45, m = 78{,}2\text{ m}^{-1}$). Latihan: hitung perbandingan $\eta_o$ jika $A_f/A_t = 0{,}92$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi Bessel analitis penuh untuk sirip annular (menggunakan grafik/hampiran Schmidt).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 7C pada geometri nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih kerapatan sirip terlalu rapat di lingkungan berdebu sehingga celah tersumbat dan kapasitas pendinginan anjlok.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien perpindahan kalor udara dan model crossflow</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan udara muka (face velocity) dengan $h_o$, $\Delta P_{\text{air}}$, dan $\varepsilon$-NTU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi laju alir udara yang dibutuhkan serta temperatur keluar udara menggunakan metode crossflow unmixed.</p>
  <h4>Poin bahasan</h4><p>Rentang face velocity tipikal (2,5–3,5 m/s); kenaikan temperatur udara tipikal (10–25 K); korelasi Briggs–Young / Robinson–Briggs untuk bank tabung bersirip; pendekatan temperatur desain ($T_{p,o} - T_{\text{amb}} \ge 10\text{–}15\text{ K}$). Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_{\text{air}} = \rho_{\text{air}} A_{\text{face}} v_{\text{face}}$; $Q = \dot{m}_{\text{air}} c_{p,\text{air}}(T_{\text{air},o} - T_{\text{air},i})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan temperatur ambien desain (misal persentil ke-98 lokasi lokal, seperti 35 °C di iklim tropis Indonesia), hitung $\Delta T$ udara yang diizinkan, hitung $\dot{m}_{\text{air}}$, lalu evaluasi $\varepsilon$-NTU crossflow both unmixed.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendinginan minyak $Q = 168\text{ kW}$ dengan $\Delta T_{\text{air}} = 15\text{ K}$ memerlukan $\dot{m}_{\text{air}} = 168{,}000/(1005\times 15) = 11{,}14\text{ kg/s}$ ($\approx 9{,}7\text{ m}^3/\text{s}$). Pada $v_{\text{face}} = 3{,}0\text{ m/s}$, luas muka dibutuhkan $3{,}23\text{ m}^2$. Latihan: cek dampak kenaikan $T_{\text{amb}}$ dari 30 °C menjadi 38 °C terhadap kapasitas $Q$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan penyempitan aliran akibat dinding plenum atau sudut serang kipas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6B secara langsung pada peralatan berskala industri.</p>
  <h4>Kesalahan umum</h4><p>Merancang ACHE dengan temperatur ambien rata-rata tahunan (27 °C) sehingga gagal memenuhi kapasitas pada puncak siang hari (36 °C).</p>
  </details>
  <details>
  <summary><h3>D. Daya kipas, efisiensi penggerak, dan kendali aliran udara</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimasi konsumsi listrik kipas berdaya besar melalui kontrol variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya kipas ACHE dan membandingkan kontrol louver, auto-variable pitch, serta VFD.</p>
  <h4>Poin bahasan</h4><p>Persamaan daya kipas $W_{\text{fan}} = \dot{V} \Delta P_{\text{air}} / \eta_{\text{fan}}$; penghematan daya kubik melalui VFD (affinity laws: $W \propto N^3$); batas kebisingan ujung bilah kipas (tip speed \lt 50–60 m/s). Sumber: Kakaç dkk. (2020); API 661 / ISO 13706.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum afinitas kipas: $W_2 / W_1 = (N_2 / N_1)^3$ untuk putaran kipas $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila beban pendinginan atau temperatur malam turun drastis, gunakan VFD atau variable-pitch fan alih-alih mencekik louver agar daya listrik turun tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan putaran kipas menjadi 75% melalui VFD memangkas laju alir udara 25% tetapi menurunkan konsumsi listrik menjadi $0{,}75^3 = 42{,}2\%$ (hemat 57,8%). Latihan: bandingkan daya kipas pada $\Delta P_{\text{air}} = 150\text{ Pa}$ dan debit $9{,}7\text{ m}^3/\text{s}$ ($\eta = 0{,}65$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis akustik kipas detail sesuai standar uji pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip daya pompa Bab 10C ke fluida gas.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan louver mekanis tertutup sebagian dengan kipas putaran penuh sehingga boros listrik dan memicu kebisingan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Fouling luar udara, pembersihan berkala, dan perlindungan korosi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kinerja ACHE di lingkungan berdebu, pesisir garam, atau area kilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan pemilihan pelapis anti-korosi dan teknik pembersihan sirip yang aman tanpa membengkokkan sirip.</p>
  <h4>Poin bahasan</h4><p>Pengotoran luar (debu, serat, minyak atmosferik, serangga); pencucian air tekanan sedang (jangan terlalu tinggi agar sirip aluminium tidak rebah); proteksi galvanik antara tabung baja dan sirip aluminium di udara laut. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; fokus pada prosedur perawatan preventif dan seleksi pelapis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan semprotan air pembersih tegak lurus sejajar celah sirip dari arah berlawanan aliran udara normal. Gunakan pelapis epoksi atau sirip berlapis khusus di wilayah pesisir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyemprot sirip aluminium dengan high-pressure jet 150 bar secara miring akan menekuk sirip, menutup lintasan udara, dan menaikkan $\Delta P_{\text{air}}$ permanen. Latihan: susun daftar periksa pemeliharaan semesteran ACHE di lokasi tropis pesisir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembersihan kimia uap sisi dalam tabung secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen pemeliharaan terpadu pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan potensi korosi celah di pangkal sirip aluminium akibat kelembapan tropis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Industri Terpilih dan Studi Kasus Terintegrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan penerapan langsung metode LMTD dan $\varepsilon$-NTU pada empat aplikasi utama di luar bidang refrigerasi: double-pipe, minyak–air kilang, kondensor permukaan, dan pemulihan panas gas buang.</p>
  <details>
  <summary><h3>A. Penukar panas pipa ganda (double-pipe / hairpin) tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan arsitektur counterflow sejati untuk beban kecil hingga sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran panjang total pipa ganda dan menentukan kebutuhan konfigurasi hairpin seri/paralel.</p>
  <h4>Poin bahasan</h4><p>Keunggulan true counterflow ($F = 1$); kemampuan menahan tekanan sangat tinggi; kemudahan perakitan modular; aplikasi pendingin sampel, pemanas bahan bakar, dan proses kecil. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$A = \pi d_o L_{\text{tot}}$; panjang standar 1 hairpin $\approx 2 L_{\text{leg}}$ (biasanya $L_{\text{leg}} = 3\text{–}6\text{ m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diameter ekuivalen $D_e$ untuk $h_o$ dan $D_h$ untuk $\Delta P$ di anulus (Bab 8E); evaluasi apakah panjang total dapat dipenuhi dengan 1–4 modul hairpin seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Bab 3B ($Q = 168\text{ kW}, U = 500\text{ W/(m}^2\cdot\text{K)}, \Delta T_{\text{lm}} = 51{,}32\text{ K}, A = 6{,}547\text{ m}^2$), dengan pipa dalam $d_o = 0{,}0483\text{ m}$ (1,5 in Sch 40), dibutuhkan panjang total $43{,}1\text{ m}$ ($\approx 4$ modul hairpin dengan kaki 5,4 m). Latihan: cek kecepatan di dalam pipa dan anulus.</p>
  <h4>Batas Cakupan</h4><p>Tidak ekonomis untuk beban besar yang memerlukan luas > 50–100 $\text{m}^2$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3A dan Bab 8E secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan tekanan pada tikungan balik (U-bend) hairpin saat menyusun banyak modul seri.</p>
  </details>
  <details>
  <summary><h3>B. Pendingin minyak pelumas (lube oil cooler) pada sistem turbin</h3></summary>
  <p><strong>Catatan:</strong> Menangani fluida berviskositas tinggi dan sensitivitas temperatur dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan kinerja pendingin oli saat temperatur air pendingin musiman berubah.</p>
  <h4>Poin bahasan</h4><p>Mengapa sisi oli umumnya mengendalikan $U$ (resistansi pengendali); koreksi viskositas $(\mu/\mu_s)^{0{,}14}$ pada pendinginan; evaluasi rating memakai $\varepsilon$-NTU saat $T_{c,i}$ naik. Sumber: Kakaç dkk. (2020); Bergman dkk. (2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = \varepsilon C_{\min} (T_{\text{oil},i} - T_{w,i})$; $U$ berkurang saat viskositas oli meningkat pada start-up dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan rating ganda: kondisi panas desain ($T_{w,i}$ tertinggi) untuk menjamin temperatur oli keluar tidak melampaui batas bantalan, dan kondisi dingin untuk memeriksa lonjakan $\Delta P_{\text{oil}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pendingin oli dirancang pada $T_{w,i} = 28\text{ °C}$, kenaikan ke $33\text{ °C}$ saat musim kemarau memotong $\Delta T_{\max}$ dari 42 K ke 37 K (~12%); jika tidak ada margin, temperatur bantalan turbin berisiko melampaui ambang alarm. Latihan: hitung kenaikan laju alir air yang dibutuhkan untuk mengkompensasi kenaikan $T_{w,i}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pompa dan katup bypass termostatik pelumasan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2C (viskositas), Bab 5 (rating NTU), dan Bab 7B (controlling resistance).</p>
  <h4>Kesalahan umum</h4><p>Menilai kecukupan oil cooler hanya pada temperatur air rata-rata tanpa mengecek kasus puncak musiman.</p>
  </details>
  <details>
  <summary><h3>C. Kondensor permukaan dan pemanas air umpan (feedwater heater) pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan analisis penukar panas dua fasa sisi luar dengan $C_r = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode $\varepsilon$-NTU isotermal untuk kondensor uap dan mengidentifikasi efek gas tak terkondensasi.</p>
  <h4>Poin bahasan</h4><p>Model kondensasi isotermal ($T_{\text{sat}}$ konstan, $C_r = 0$); fungsi air ejector/pompa vakum membuang udara bocor; dampak film gas tak terkondensasi terhadap anjloknya $h_o$; batas kecepatan tabung air laut. Sumber: Bergman dkk. (2018); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{NTU} = \frac{UA}{\dot{m}_w c_{p,w}}$; $T_{w,o} = T_{\text{sat}} - (T_{\text{sat}} - T_{w,i})e^{-\text{NTU}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan temperatur jenuh uap dari tekanan vakum kondensor, evaluasi $U$ (HEI Standards atau korelasi kondensasi Nusselt), lalu hitung laju air pendingin dan $\Delta T_{\text{approach}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menumpuknya 1% massa udara tak terkondensasi di dekat permukaan tabung kondensor dapat memangkas koefisien perpindahan kalor sisi uap lebih dari 50%, menaikkan tekanan balik turbin dan menurunkan efisiensi PLTU. Latihan: hitung kenaikan $T_{w,o}$ jika $\text{NTU}$ naik dari 1,0 menjadi 1,5 pada $T_{\text{sat}} = 40\text{ °C}$ dan $T_{w,i} = 28\text{ °C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem vakum kondensor atau termodinamika siklus Rankine penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5D ($C_r = 0$).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan vakum berlebih tanpa sadar bahwa kenaikan laju air pendingin bisa melampaui manfaat daya turbin.</p>
  </details>
  <details>
  <summary><h3>D. Pemulihan panas gas buang (waste heat recovery) industri</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan batas korosi titik embun asam dengan analisis efektivitas-NTU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang target pendinginan gas buang yang aman di atas temperatur titik embun asam sulfat/air.</p>
  <h4>Poin bahasan</h4><p>Mengapa sisi gas adalah resistansi pengendali (memerlukan sirip); batas temperatur keluar gas buang (tipikal > 140–160 °C untuk bahan bakar mengandung sulfur); perhitungan potensi penghematan bahan bakar. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{rec}} = \dot{m}_g c_{p,g} (T_{g,i} - T_{g,o})$; pastikan $T_{s,\min} > T_{\text{dew,asam}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $T_{s,\min}$ pada ujung masuk air dingin (Bab 2D), pastikan masih aman di atas titik embun asam, lalu baru tentukan target $T_{g,o}$ dan ukuran NTU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang 300 °C yang didinginkan hingga 150 °C dengan laju 4,0 kg/s ($c_p = 1050\text{ J/(kg}\cdot\text{K)}$) memulihkan $Q = 630\text{ kW}$, namun menurunkan suhu dinding di bawah 120 °C dapat memicu korosi asam sulfat cepat. Latihan: hitung $Q_{\text{rec}}$ dan periksa apakah air umpan 60 °C aman untuk dinding economizer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan optimasi jaringan terpadu pabrik penuh (Pinch Analysis).</p>
  <h4>Keterkaitan</h4><p>Menekankan batas keselamatan korosi bersama Bab 2D dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengejar efisiensi termal maksimum dengan menurunkan gas buang serendah mungkin hingga terjadi kondensasi asam di cerobong.</p>
  </details>
  <details>
  <summary><h3>E. Pendingin sirkulasi reaktor kimia dan pengendalian temperatur</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode rating $\varepsilon$-NTU untuk menjaga kestabilan reaksi eksoterm pada loop eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rasio luas dan laju air pendingin agar temperatur keluar loop reaktor tetap aman saat beban panas naik.</p>
  <h4>Poin bahasan</h4><p>Alasan pemakaian penukar panas eksternal (bukan sekadar jaket reaktor) untuk kapasitas besar; pengendalian bypass tiga arah; antisipasi lonjakan viskositas dan fouling polimerisasi ringan; margin keamanan pendinginan darurat. Sumber: Kaka&ccedil; dkk. (2020); Shah &amp; Sekuli&cacute; (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{reaktor}} = \varepsilon C_{\min}(T_{r,i} - T_{w,i})$; margin kapasitas cadangan $M = (Q_{\text{max,desain}} - Q_{\text{normal}})/Q_{\text{normal}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan skenario beban panas maksimum reaksi, hitung $\text{NTU}$ tersedia pada unit terpasang, lalu periksa apakah laju alir air pendingin masih cukup menjaga $T_{r,o}$ di bawah batas keselamatan termal reaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loop pendingin eksternal membuang 250 kW pada kondisi normal ($Q = \varepsilon C_{\min} \Delta T_{\max}$). Bila beban reaksi naik 20% menjadi 300 kW saat $T_{w,i}$ tetap, penyesuaian katup bypass saja mungkin tidak cukup tanpa menaikkan laju alir air pendingin atau menambah luas. Latihan: hitung kenaikan $\text{NTU}$ yang diperlukan pada kondisi $C_r = 0{,}60$ untuk menaikkan $\varepsilon$ dari 0,55 menjadi 0,66.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika reaksi kimia eksoterm atau sistem pelepas tekanan darurat (PSV).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 15 dan menyiapkan transisi menuju pemeliharaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya jaket reaktor pada skala besar atau mengabaikan margin pendinginan ketika temperatur air menara naik di musim kemarau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pemeliharaan, Pembersihan, dan Inspeksi Integritas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemeliharaan preventif dan korektif untuk menjaga nilai $U$, memperpanjang umur pakai bundel/gasket, serta prosedur keselamatan isolasi energi.</p>
  <details>
  <summary><h3>A. Pembersihan mekanis vs pembersihan kimia (CIP)</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode pembersihan berdasarkan jenis endapan dan geometri penukar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan teknik pembersihan yang aman dan efektif untuk shell-and-tube, PHE, dan ACHE.</p>
  <h4>Poin bahasan</h4><p>Mekanis: hydroblasting/water jet, brushing, rodding (khusus susunan square/straight tube). Kimia: CIP asam encer (kerak mineral), basa/deterjen (minyak/organik), biosida (biofouling); keharusan netralisasi limbah. Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; memakai matriks kesesuaian metode terhadap jenis fouling dan material logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode mekanis bila endapan keras/tidak larut dan geometri dapat diakses; pilih CIP bila susunan U-tube, triangular pitch rapat, atau PHE agar tidak perlu dibongkar total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan asam klorida pekat pada baja tahan karat 316L memicu retak korosi tegangan klorida (chloride SCC); gunakan asam sitrat atau inhibitor yang kompatibel. Latihan: susun prosedur pembersihan kerak CaCO3 pada kondensor tembaga-nikel.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan formulasi kimia aditif berpemilik secara rinci.</p>
  <h4>Keterkaitan</h4><p>Tindak lanjut operasional langsung dari pemetaan mekanisme fouling Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Memakai water jet terlalu kuat pada tabung dinding tipis hingga menggores lapisan oksida pelindung.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan pembersihan berbasis penurunan performa (CBM)</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan waktu pembersihan untuk meminimalkan total biaya downtime dan kehilangan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan penukar panas harus dibersihkan berdasarkan tren $R_f(t)$ dan biaya energi terbuang.</p>
  <h4>Poin bahasan</h4><p>Pendekatan Condition-Based Maintenance (CBM) memakai pemantauan $CF$ dan $\Delta P$ (Bab 11E); trade-off biaya pembersihan vs rugi efisiensi energi tahunan akibat fouling. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya siklus = biaya energi hilang + biaya pembersihan + biaya downtime produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat biaya 1 kali pembersihan dan laju rugi energi harian akibat penurunan $U$; jadwalkan pembersihan saat akumulasi rugi energi mendekati biaya satu kali shutdown pembersihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila penurunan $CF$ dari 100% ke 60% membebani bahan bakar tambahan Rp2 juta/hari dan biaya pembersihan Rp40 juta, pembersihan dioptimalkan sekitar selang waktu saat kerugian kumulatif menyamai biaya pembersihan (sesuai profil kurva $R_f$). Latihan: bandingkan CBM terhadap jadwal tetap tahunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan risiko pengurangan keandalan mendadak pada unit tanpa cadangan (standby).</p>
  <h4>Keterkaitan</h4><p>Menerapkan metrik cleanliness factor dari Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan penukar panas terlalu sering (boros biaya shutdown) atau menunggu hingga tersumbat total.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi energi aman (LOTO), venting, dan draining sebelum buka unit</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur keselamatan kerja wajib sebelum pembongkaran penukar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan kerja aman untuk mengisolasi tekanan, temperatur, dan fluida berbahaya sebelum perawatan.</p>
  <h4>Poin bahasan</h4><p>Prinsip Lockout/Tagout (LOTO); penutupan katup isolasi ganda (double block and bleed) atau blind flange; depresurisasi, pendinginan ke suhu aman, flushing gas/cairan beracun, serta uji kebocoran sebelum izin kerja panas/buka. Sumber: OSHA/praktik keselamatan kilang; TEMA.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; checklist keselamatan berurutan wajib lulus 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tekanan gauge terbaca nol dan jalur drain/vent terbuka bebas sumbatan sebelum melonggarkan baut flens (longgarkan baut sisi terjauh dari operator terlebih dahulu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuka channel cover penukar panas minyak panas tanpa menunggu pendinginan dan flushing berisiko memicu luka bakar fatal atau kebakaran flash. Latihan: identifikasi tiga bahaya tersembunyi saat membuka sisi tube penukar panas bekas uap.</p>
  <h4>Batas Cakupan</h4><p>Hanya prinsip keselamatan rekayasa umum; prosedur resmi mengikuti SOP/PTW fasilitas masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menjamin keselamatan kerja pada aktivitas inspeksi dan pembersihan Bab 16A–16D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu katup gerbang (gate valve) yang bisa merembes tanpa memasang spade/blind flange.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi tabung, uji kebocoran, dan penyumbatan tabung (plugging)</h3></summary>
  <p><strong>Catatan:</strong> Menangani tabung bocor agar penukar panas tetap beroperasi aman sampai turnaround berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih teknik uji tak rusak (NDT) dasar untuk mendeteksi kebocoran tabung dan mengevaluasi batas plugging tabung.</p>
  <h4>Poin bahasan</h4><p>Metode inspeksi: uji hidrostatik sisi shell/tube, eddy current testing (ECT) untuk tabung non-feromagnetik/feromagnetik khusus, uji visual borescope; aturan plugging tabung bocor dan batas kehilangan luas (tipikal max 10%). Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi tabung tersumbat: $f_{\text{plug}} = \frac{N_{\text{plug}}}{N_t} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji tekanan untuk mengidentifikasi tabung bocor, pasang tirus plug yang kompatibel materialnya di kedua ujung (kecuali U-tube dipastikan satu jalur terisolasi), lalu hitung ulang $v_t$, $\Delta P_t$, dan $Q$ tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyumbat 10 dari 100 tabung (10%) mengurangi luas sebesar 10% tetapi menaikkan kecepatan di 90 tabung tersisa sebesar 11,1% dan menaikkan $\Delta P_t$ sekitar 23%. Latihan: periksa apakah kenaikan $\Delta P_t$ melampaui batas pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik las perbaikan tubesheet secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan aspek mekanis TEMA Bab 12D dengan pengurangan kinerja rating NTU Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyumbat satu sisi tabung bocor tanpa menyumbat ujung lainnya atau tidak menandai peta tubesheet untuk riwayat perawatan.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan khusus gasketed PHE dan penggantian elastomer</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kerapatan dan umur pakai paket pelat PHE selama perakitan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti prinsip pengencangan silang merata dan pengukuran dimensi kompresi paket pelat $A$-dimension.</p>
  <h4>Poin bahasan</h4><p>Pencucian tanpa merusak alur gasket; pemeriksaan keretakan mikro pelat dengan dye penetrant; pengukuran panjang paket terkompresi $A_{\min} \le A \le A_{\max}$ sesuai spesifikasi pabrikan; pengencangan baut tie-rod secara bertahap dan silang. Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi kompresi $A$: jarak antar permukaan dalam frame tetap dan pelat tekan bergerak (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur dimensi $A$ di keempat sudut frame saat mengencangkan agar pelat tekan tetap sejajar (selisih paralelisme \lt 1–2 mm). Jangan melebihi batas $A_{\min}$ karena dapat merusak gasket dan memicu bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengencangkan satu sudut tie-rod lebih dulu menyebabkan pelat tekan miring, menekan gasket tidak rata, dan menimbulkan kebocoran saat uji hidrostatik. Latihan: susun daftar periksa perakitan ulang PHE.</p>
  <h4>Batas Cakupan</h4><p>Torsi dan dimensi $A$ wajib mengacu pada nameplate resmi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13D dan 13E.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan ulang baut tie-rod saat PHE masih bertekanan atau panas untuk menghentikan rembesan sementara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Troubleshooting Operasional, Commissioning, dan Uji Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur lapangan mendiagnosis penurunan kinerja, melakukan komisioning awal yang aman, dan menjalankan uji penerimaan kinerja termal.</p>
  <details>
  <summary><h3>A. Matriks diagnosis gejala penurunan kinerja penukar panas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gejala temperatur dan tekanan lapangan ke akar masalah yang paling mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis lima penyebab umum kegagalan performa (fouling, bypass, udara terjebak, debit kurang, kebocoran internal).</p>
  <h4>Poin bahasan</h4><p>Pola gejala: $Q$ turun + $\Delta P$ naik (fouling/sumbatan); $Q$ turun + $\Delta P$ turun (bypass/kebocoran baffle/pass-partition); $Q$ turun + suara gemericik (gas/udara terjebak); approach terlalu besar. Sumber: Kakaç dkk. (2020); Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tunggal; menggunakan tabel matriks gejala–akar masalah–verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren $Q, T_o, \Delta P$, dan neraca energi terhadap baseline commissioning. Uji terlebih dahulu penyebab paling sederhana (katup, strainer, udara terjebak) sebelum menjadwalkan buka bundel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tiba-tiba $T_{h,o}$ naik tajam sementara $\Delta P_t$ justru turun di penukar panas 1–2, curigai kebocoran pelat partisi (pass-partition) yang membuat fluida dingin langsung shortcut ke nozzle keluar. Latihan: diagnosa tiga skenario kasus lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerusakan mekanis berat seperti patah batang penyangga.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2E, Bab 4E, dan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan fouling dan membongkar bundel padahal strainer atau katup kontrol hanya terbuka sebagian.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan udara terjebak (air binding) dan pemanasan awal bertahap</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan sirkulasi dan kejutan termal saat start-up unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang urutan pengisian dan pembuangan udara (venting) yang aman untuk mencegah thermal shock dan water hammer.</p>
  <h4>Poin bahasan</h4><p>Mengapa kantong udara memblokir permukaan perpindahan kalor dan memicu korosi lokal; bahaya water hammer pada sistem uap; aturan menaikkan temperatur bertahap (maksimum laju tipikal 2–5 °C/menit untuk unit besar). Sumber: Kakaç dkk. (2020); TEMA Edisi ke-10 (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; mengikuti urutan operasional start-up.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan fluida dingin terlebih dahulu, buka titik vent tertinggi hingga keluar aliran cair penuh bebas gelembung, baru naikkan fluida panas perlahan sambil memantau ekspansi dan kebocoran flens.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan uap panas bertekanan langsung ke bundel dingin penuh kondensat menyebabkan dentuman water hammer yang dapat merusak sambungan tabung–tubesheet. Latihan: susun langkah start-up untuk pendingin minyak 150 °C.</p>
  <h4>Batas Cakupan</h4><p>Laju pemanasan maksimum spesifik bergantung pada ketebalan tubesheet dan kode desain.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan keselamatan operasi Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menutup vent terlalu cepat saat start-up atau memasukkan fluida panas sebelum sirkulasi pendingin berjalan penuh.</p>
  </details>
  <details>
  <summary><h3>C. Uji penerimaan kinerja (Performance Acceptance Test)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa unit baru terpasang terhadap garansi termal pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji kinerja lapangan dan mengoreksi hasil ke kondisi desain menggunakan $U$ dan $\Delta P$.</p>
  <h4>Poin bahasan</h4><p>Persyaratan kondisi tunak (fluktuasi temperatur \lt ±0,5 °C selama minimal 1 jam); kalibrasi sensor; pencatatan debit, temperatur, tekanan; konversi $U_{\text{uji}}$ ke kondisi bersih/kotor. Sumber: ASME PTC 12.5; Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Kapasitas teruji} = \frac{Q_{\text{uji}}}{Q_{\text{desain}}}$ setelah koreksi perbedaan kondisi masuk terhadap basis desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa deviasi neraca energi $\delta Q \lt 5\%$ (Bab 2E), hitung $U_{\text{uji}}$ bersih, lalu bandingkan dengan $U_{\text{clean}}$ datasheet untuk membuktikan unit tidak kurang ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika unit baru memberi $U_{\text{uji}} = 1090\text{ W/(m}^2\cdot\text{K)}$ pada kondisi bersih terhadap janji $1131\text{ W/(m}^2\cdot\text{K)}$, deviasinya -3,6% (umumnya masih di dalam toleransi jaminan ±5%). Latihan: evaluasi apakah uji dengan selisih $Q_h$ vs $Q_c$ sebesar 12% sah untuk klaim garansi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara penuh aturan kontrak legalitas klaim garansi ASME PTC 12.5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2E, Bab 3/5, dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menguji penukar panas ketika beban pabrik baru 40% lalu mengklaim performa pasti lulus pada beban 100%.</p>
  </details>
  <details>
  <summary><h3>D. Kebocoran internal (tube-to-tubesheet & pin-hole) dan deteksinya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahaya kontaminasi silang antar-fluida proses dan utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan deteksi dini kebocoran internal dengan memantau arah gradien tekanan dan sifat kimia fluida.</p>
  <h4>Poin bahasan</h4><p>Arah aliran bocor selalu dari sisi bertekanan lebih tinggi ke sisi lebih rendah; strategi desain menjaga tekanan fluida bersih lebih tinggi bila memungkinkan; penggunaan analisa laboratorium (kandungan minyak dalam air pendingin / klorida dalam kondensat). Sumber: Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $P_{\text{side A}} > P_{\text{side B}}$, kebocoran akan mengkontaminasi sisi B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji sampel berkala pada sisi bertekanan rendah dan pantau perubahan level tangki ekspansi atau konduktivitas air secara kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan konduktivitas air umpan boiler mengindikasikan kebocoran kecil air pendingin ke sisi kondensat vakum di kondensor permukaan. Latihan: tentukan bahaya keselamatan bila terjadi kebocoran tabung pada penukar panas asam–air.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan las bawah air atau sleeving khusus.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke inspeksi tabung Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan kebocoran kecil tak ditangani hingga memicu korosi meluas atau bahaya keselamatan proses.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi as-built dan riwayat kinerja siklus hidup</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengetahuan desain dan hasil operasi tersimpan rapi untuk rekayasa ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun berkas riwayat penukar panas yang lengkap (datasheet as-built, peta tubesheet, log pembersihan, tren $CF$).</p>
  <h4>Poin bahasan</h4><p>Isi berkas: datasheet akhir, gambar GA & tubesheet, sertifikat uji hidrostatik, peta tabung tersumbat, laporan inspeksi ECT, log penggantian gasket, dan grafik $U_{\text{aktual}}$ tahunan. Sumber: API 660 (2015); TEMA.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; fokus pada tata kelola dokumen rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui peta tubesheet setiap kali terjadi plugging dan lampirkan laporan uji pembersihan pada buku riwayat unit agar tren penurunan performa antar-siklus dapat diprediksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: riwayat lima tahun menunjukkan siklus pembersihan makin pendek (dari 12 bulan ke 6 bulan), menandakan kegagalan program water treatment atau kerusakan pelapis permukaan. Latihan: daftar 6 dokumen wajib pada arsip as-built penukar panas baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak CMMS tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus operasional dan menjadi umpan balik evaluasi ekonomi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak memperbarui datasheet saat melakukan modifikasi jarak baffle atau jenis gasket sehingga perhitungan ulang menjadi keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Optimasi Tekno-Ekonomi dan Sintesis Pemilihan Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum integrasi desain termal, hidrolik, perawatan, dan biaya siklus hidup (LCC) untuk menghasilkan keputusan pemilihan penukar panas yang rasional dan siap bangun.</p>
  <details>
  <summary><h3>A. Biaya modal (CAPEX) terhadap biaya operasi (OPEX)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan evaluasi biaya investasi awal dengan biaya pemompaan, pembersihan, dan energi hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun perbandingan Total Annualized Cost (TAC) sederhana antara dua atau lebih kandidat desain.</p>
  <h4>Poin bahasan</h4><p>Komponen CAPEX (pembelian alat, instalasi, struktur penyangga, pompa lebih besar); komponen OPEX (listrik pompa/kipas, bahan kimia perawatan, pembersihan/downtime, umur pakai gasket). Sumber: Shah & Sekulić (2023); Kakaç dkk. (2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TAC} = \text{CAPEX} \cdot \text{CRF} + \text{OPEX}_{\text{tahunan}}$; $\text{CRF} = \frac{i(1+i)^n}{(1+i)^n - 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan umur ekonomis $n$ (misal 15–20 tahun) dan tingkat diskonto $i$, hitung $\text{CRF}$, konversikan CAPEX ke biaya tahunan, lalu jumlahkan dengan OPEX tahunan tiap alternatif desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alternatif PHE mungkin lebih murah 30% di CAPEX dan hemat ruang, tetapi membutuhkan biaya penggantian gasket berkala; gunakan TAC untuk membuktikan opsi terbaik pada horizon 10 tahun. Latihan: hitung nilai CRF untuk $i = 10\%, n = 15\text{ tahun}$ dan bandingkan dua kandidat.</p>
  <h4>Batas Cakupan</h4><p>Estimasi harga vendor bersifat spesifik proyek dan waktu; wajib dimintakan penawaran resmi sebelum keputusan investasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan nilai daya pompa Bab 10C dan jadwal perawatan Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Memilih penukar panas semata-mata berdasarkan harga pembelian awal terendah (lowest CAPEX).</p>
  </details>
  <details>
  <summary><h3>B. Analisis sensitivitas terhadap fouling, temperatur ambien, dan debit</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketangguhan (robustness) desain terpilih terhadap perubahan kondisi masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji sensitivitas sederhana pada parameter paling tidak pasti untuk melihat batas aman kapasitas.</p>
  <h4>Poin bahasan</h4><p>Parameter sensitivitas kritis: $+50\%$ fouling factor, $+5\text{ K}$ temperatur fluida pendingin masuk, $-15\%$ laju alir pompa, dan variasi viskositas minyak. Sumber: Shah & Sekulić (2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan kapasitas relatif: $\frac{\Delta Q}{Q_{\text{desain}}}$ akibat variasi satu parameter pada luas $A$ tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode $\varepsilon$-NTU untuk mensimulasikan ulang penukar panas yang sudah dipilih pada skenario terburuk (worst-case); pastikan margin overdesign mampu menahan variasi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menguji skenario terburuk $T_{w,i} = 33\text{ °C}$ dan $R_f$ naik 30% secara langsung menunjukkan apakah unit tetap memenuhi target pendinginan proses atau memerlukan unit cadangan. Latihan: lakukan uji sensitivitas $\pm 20\%$ terhadap $h_o$ pada kasus Bab 7A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi Monte Carlo probabilistik penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kecepatan kalkulasi $\varepsilon$-NTU dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji satu titik operasi nominal (design point) tanpa memeriksa kondisi turndown atau puncak musiman.</p>
  </details>
  <details>
  <summary><h3>C. Matriks keputusan pemilihan akhir antar keempat tipe utama</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan sintesis akhir antara double-pipe, shell-and-tube, PHE, dan finned air cooler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempertahankan pemilihan tipe penukar panas akhir secara objektif berdasarkan persyaratan teknis, keselamatan, ruang, dan perawatan.</p>
  <h4>Poin bahasan</h4><p>Rangkuman komparatif lintas tipe: rentang $U$, batas tekanan/temperatur, kemampuan tahan fouling, ukuran/berat, kemudahan perawatan, dan ketergantungan air utilitas. Sumber: Kakaç dkk. (2020); TEMA; API 660/661.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tunggal; menggunakan rubrik pembobotan terstruktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi terlebih dahulu tipe yang melanggar batas keras (tekanan, temperatur, korosi, ketersediaan air), lalu beri peringkat kandidat tersisa berdasarkan TAC dan kemudahan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pendinginan minyak 168 kW pada pabrik dengan keterbatasan air, ACHE mengalahkan shell-and-tube+cooling tower meski CAPEX awalnya lebih tinggi. Latihan: bangun matriks keputusan untuk kasus baru di fasilitas tempat pembaca bekerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penukar panas khusus refrigerasi (Buku 52) atau cryogenic brazed plate-fin.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan Bab 1, 12, 13, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai kebiasaan masa lalu (selalu shell-and-tube) tanpa mengevaluasi opsi PHE atau ACHE yang lebih efisien.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang desain dengan perangkat lunak dan tinjauan sejawat</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan gerbang mutu terakhir sebelum gambar desain diterbitkan untuk fabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan daftar periksa tinjauan desain (design review) mencakup akurasi termal, hidrolik, keselamatan, dan batas cakupan.</p>
  <h4>Poin bahasan</h4><p>Verifikasi tiga lapis: (1) perhitungan tangan/Python (LMTD & $\varepsilon$-NTU), (2) simulasi perangkat lunak komersial, (3) review sejawat terkait keselamatan tekanan, getaran, dan akses perawatan (bundle pulling space). Sumber: API 660 (2015); ISO 16812:2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa kelulusan desain akhir (Design Freeze Gate).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua catatan asumsi sifat fluida, faktor fouling, dan batas erosi terdokumentasi tertulis dan ditandatangani sebelum pemesanan material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang tarik bundel (bundle pull clearance) sepanjang minimal $1{,}0\times$ panjang tabung sering terlupakan pada tata letak skid hingga menyulitkan perawatan di pabrik. Latihan: lengkapi 10 butir daftar periksa design review.</p>
  <h4>Batas Cakupan</h4><p>Dokumen ini bukan sertifikasi rekayasa berlisensi ASME/API.</p>
  <h4>Keterkaitan</h4><p>Menutup alur perancangan Bab 12E dan mendokumentasikan arsip Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Meneruskan datasheet ke vendor tanpa memverifikasi ruang pemeliharaan dan arah sambungan nozzle.</p>
  </details>
  <details>
  <summary><h3>E. Peta kelanjutan belajar: refrigerasi, optimasi jaringan, dan CFD</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas akhir buku ini dan arah studi lanjutan bagi pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan topik lanjutan di luar buku ini ke sumber atau volume seri yang relevan.</p>
  <h4>Poin bahasan</h4><p>Topik lanjutan: penukar panas refrigerasi DX/flooded/evaporatif (Buku 52), desain mekanis penuh bejana tekan ASME BPVC Sec. VIII Div. 1 & 2, analisis Pinch/sintesis jaringan penukar panas (HEN), serta pemodelan CFD 3D sisi cangkang. Sumber: Shah & Sekulić (2023); ASME BPVC (2025).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan kurikulum lintas cabang Teknik Mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku ini sebagai fondasi termal-hidrolik sebelum masuk ke pemodelan perubahan fasa kompleks, optimasi jaringan pabrik penuh, atau simulasi numerik lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin merancang kondensor chiller R-410A harus melanjutkan ke Buku 52, sedangkan pembaca yang ingin mengoptimasi 20 penukar panas kilang perlu mempelajari metode Pinch Analysis (Linnhoff). Latihan: pilih satu proyek studi lanjutan dan rangkum prasyarat yang sudah dikuasai dari buku ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas materi lanjutan tersebut secara substantif.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Bab 1–18 secara utuh dan konsisten dengan Batas Cakupan awal berkas.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan optimasi jaringan pabrik penuh hanya dengan mengandalkan rumus satu unit LMTD secara terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama (Terverifikasi)</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan di bawah ini telah diverifikasi terhadap katalog resmi penerbit dan standar industri terkait.</p>
<ol>
  <li><strong>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2018).</strong> <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons. ISBN 978-1-119-35388-1 (eBook/cetak 2018; loose-leaf 2020: ISBN 978-1-119-72248-9). URL: https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881</li>
  <li><strong>Kaka&ccedil;, S., Liu, H., &amp; Pramuanjaroenkij, A. (2020).</strong> <em>Heat Exchangers: Selection, Rating, and Thermal Design</em> (ed. ke-4). CRC Press / Routledge. ISBN 978-1-138-60186-4 (cetak) / 978-0-429-46986-2 (eBook). URL: https://www.routledge.com/Heat-Exchangers-Selection-Rating-and-Thermal-Design-Fourth-Edition/Kakac-Liu-Pramuanjaroenkij/p/book/9781138601864</li>
  <li><strong>Shah, R. K., &amp; Sekuli&cacute;, D. P. (2003; ed. ke-2, 2023).</strong> <em>Fundamentals of Heat Exchanger Design</em>. John Wiley &amp; Sons. Ed. ke-1: ISBN 978-0-471-32171-2; Ed. ke-2 (Oktober 2023): ISBN 978-1-119-88328-9 (eBook) / 978-1-119-88326-5 (hardcover). URL: https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-exchanger-design-2nd-edition-p-9781119883289</li>
  <li><strong>Tubular Exchanger Manufacturers Association (TEMA).</strong> <em>Standards of the Tubular Exchanger Manufacturers Association</em> (Edisi ke-10 &amp; ke-11; Kelas R, C, dan B). Tarrytown, NY: TEMA, Inc.</li>
  <li><strong>API Std 660 (ed. ke-9, 2015) &amp; ISO 16812:2019 (dikonfirmasi ulang 2024).</strong> <em>Petroleum, petrochemical and natural gas industries &mdash; Shell-and-tube heat exchangers</em>. American Petroleum Institute / International Organization for Standardization. (Konteks batas teknis dan keselamatan mekanis sisi shell-and-tube).</li>
  <li><strong>ASME BPVC Section VIII, Division 1 (Edisi 2025).</strong> <em>Rules for Construction of Pressure Vessels</em>. American Society of Mechanical Engineers. (Rujukan batas keselamatan tekanan desain; di luar cakupan perhitungan ketebalan dinding rinci pada buku ini).</li>
  <li><strong>Kern, D. Q. (1950) &amp; Kays, W. M., &amp; London, A. L. (1984).</strong> Rujukan klasik metode Kern (<em>Process Heat Transfer</em>, McGraw-Hill) dan kerangka &epsilon;-NTU (<em>Compact Heat Exchangers</em>) yang disarikan dalam Bergman dkk. (2018), Kaka&ccedil; dkk. (2020), dan Shah &amp; Sekuli&cacute; (2023).</li>
</ol>
</details>
