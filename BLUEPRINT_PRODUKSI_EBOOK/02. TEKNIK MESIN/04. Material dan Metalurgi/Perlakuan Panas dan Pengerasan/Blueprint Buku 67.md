<h1>Blueprint Buku 67 — Austempering dan Martempering: Minimalkan Distorsi dan Retak</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Material dan Metalurgi<br>
<strong>Rumpun:</strong> Perlakuan Panas dan Pengerasan<br>
<strong>Nomor / Berkas:</strong> Buku 67 — <code>Blueprint Buku 67.md</code><br>
<strong>Judul:</strong> Austempering dan Martempering: Minimalkan Distorsi dan Retak<br>
<strong>Target Pembaca:</strong> Mahasiswa teknik mesin/metalurgi, insinyur perlakuan panas, perencana proses manufaktur, dan praktisi kendali mutu komponen presisi.<br>
<strong>Prasyarat:</strong> Dasar diagram TTT/CCT, transformasi martensit dan bainit, serta konsep kekerasan dan kekuatan tarik logam.</p>

<p><strong>Tujuan Buku:</strong> Memberikan panduan rekayasa lengkap dan operasional tentang dua proses pendinginan bertahap/isotermal dalam garam cair—<em>austempering</em> (penahanan isotermal di atas suhu awal martensit <em>M<sub>s</sub></em> untuk menghasilkan bainit bawah atau <em>ausferrite</em> pada besi cor nodular) dan <em>martempering</em> / <em>marquenching</em> (penyetaraan suhu di sekitar atau tepat di atas <em>M<sub>s</sub></em> diikuti pendinginan udara terkendali)—agar perencana proses dapat memilih media celup, suhu penangas, waktu tahan, dan kelas baja atau ADI yang paling efektif dalam menekan distorsi dan risiko retak celup pada komponen tipis maupun presisi.</p>

<p><strong>Batas Cakupan:</strong> Austempering: bainit yang ulet dan tahan aus; martempering (step quench) di atas Ms lalu pendinginan udara; kontrol distorsi dan retak pada komponen tipis dan presisi; perbandingan dengan quench konvensional; keterbatasan (waktu tekan, ukuran); baja yang cocok untuk kedua proses. TIDAK membahas kinetika bainit penuh (milik Buku 26 (Material dan Metalurgi)), dan tidak membahas pemilihan baja perkakas (milik Buku 34 (Material dan Metalurgi)).</p>

<h2>Daftar Bab Buku 67</h2>
<ol>
<li>Bab 1: Posisi Austempering dan Martempering dalam Perlakuan Panas</li>
<li>Bab 2: Mekanisme Pembentukan Distorsi dan Retak saat Quenching</li>
<li>Bab 3: Suhu Kritis Transformasi dan Estimasi <em>M<sub>s</sub></em> untuk Penentuan Penangas</li>
<li>Bab 4: Prinsip dan Jalur Termal Austempering pada Baja</li>
<li>Bab 5: Prinsip dan Jalur Termal Martempering (<em>Marquenching</em>)</li>
<li>Bab 6: Pemilihan Media Celup: Garam Nitrat-Nitrit, Minyak Panas, dan Logam Cair</li>
<li>Bab 7: Peralatan Tungku Austenisasi, Penangas Garam, dan Sistem Agitasi</li>
<li>Bab 8: Baja Karbon dan Paduan Rendah yang Cocok untuk Austempering</li>
<li>Bab 9: Baja yang Cocok untuk Martempering dan Persyaratan Kemampuan Keras</li>
<li>Bab 10: Austempering Besi Cor Nodular (ADI) Menurut ASTM A897/A897M-22</li>
<li>Bab 11: Pengendalian Distorsi pada Komponen Tipis, Panjang, dan Bergeometri Rumit</li>
<li>Bab 12: Pencegahan Retak Celup dan Pengelolaan Tegangan Sisa</li>
<li>Bab 13: Perbandingan Kinerja Mekanik dan Ekonomi dengan Quench Konvensional</li>
<li>Bab 14: Keterbatasan Proses: Ukuran Penampang, Waktu Siklus, dan Kapasitas Penangas</li>
<li>Bab 15: Pengujian Mutu Mikrostruktur, Kekerasan, dan Uji Impak Pasca-Proses</li>
<li>Bab 16: Keselamatan Penangas Garam Cair, Penanganan Limbah, dan Lingkungan Kerja</li>
<li>Bab 17: Studi Kasus Industri: Pegas Daun, Roda Gigi Presisi, dan Komponen Otomotif</li>
<li>Bab 18: Integrasi Spesifikasi Proses, Standar SAE AMS 2759, dan Audit Mutu</li>
</ol>

<details>
<summary><h2>Bab 1: Posisi Austempering dan Martempering dalam Perlakuan Panas</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan perbedaan jalur pendinginan isotermal dan bertahap dibandingkan celup langsung, serta kriteria pemilihan awal komponen industri.</p>
  <details>
  <summary><h3>A. Peta proses austempering, martempering, dan celup konvensional</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan ketiga jalur pendinginan pada diagram suhu terhadap waktu secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan profil termal austempering, martempering, dan celup konvensional serta produk mikrostruktural akhirnya.</p>
  <h4>Poin bahasan</h4><p>Definisi jalur pendinginan langsung (direct quench), penahanan isotermal di atas M_s (austempering), dan penyetaraan suhu diikuti pendinginan udara (martempering); tujuan utama penekanan tegangan termal dan transformasi; acuan ASM Handbook Vol. 4A (2013).</p>
  <h4>Definisi &amp; notasi</h4><p>T_γ = suhu austenisasi (°C); M_s = suhu awal transformasi martensit (°C); M_f = suhu akhir transformasi martensit (°C); T_b = suhu penangas garam (°C); t_h = waktu tahan isotermal atau penyetaraan (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga jalur dengan langkah: (1) pastikan T_γ berada pada daerah austenit homogen; (2) periksa laju pendinginan melewati hidung perlit (pearlite nose); (3) klasifikasikan apakah T_b ditahan hingga transformasi bainit selesai (austempering) atau hanya sampai suhu inti dan permukaan seragam lalu didinginkan udara (martempering).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk komponen pegas tipis AISI 1060 (tebal 2,5 mm), identifikasi tiga alasan mengapa austempering pada 315 °C lebih dipilih daripada celup minyak diikuti temper. Latihan: buat tabel perbandingan profil waktu-suhu ketiga proses untuk poros berdiameter 20 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan posisi proses secara makro; tidak membahas kinetika nukleasi dan pertumbuhan bainit secara rinci (milik Buku 26 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Bab 2 (mekanisme distorsi dan retak) serta dirinci pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan martempering sebagai bagian dari proses temper; martempering adalah prosedur quenching bertahap sebelum temper akhir.</p>
  </details>

  <details>
  <summary><h3>B. Indikator kebutuhan proses bertahap pada gambar teknik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fitur geometri komponen dengan keputusan memakai garam cair dibanding minyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi fitur geometri yang memicu kegagalan jika dicelup konvensional dan menjustifikasi transisi ke step quench.</p>
  <h4>Poin bahasan</h4><p>Rasio ketebalan ekstrem (bagian tipis bertemu bos tebal), lubang buta atau alur pasak tajam, toleransi kerataan ketat (<0,05 mm/100 mm), dan komponen pasca-mesin presisi yang meminimalkan biaya gerinda akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>R_t = rasio ketebalan maksimum terhadap minimum penampang (tanpa satuan); ΔT = beda suhu permukaan–inti (°C); K_t = faktor konsentrasi tegangan geometrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penyaringan geometri: jika R_t ≥ 3,0 atau terdapat sudut tajam tanpa radius fillet ≥ 1,0 mm serta toleransi distorsi di bawah kapasitas minyak cepat, tandai komponen sebagai kandidat martempering atau austempering dengan verifikasi kemampuan keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pelat katup baja AISI 4140 memiliki tebal tepi 1,8 mm dan bos tengah 7,2 mm (R_t = 4,0) dengan kerataan akhir ≤ 0,04 mm. Latihan: evaluasi apakah pelat tersebut layak diproses dengan celup air, minyak, atau martempering beserta justifikasinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis elemen hingga (FEA) termomekanik; berfokus pada penyaringan awal perencana proses.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep Bab 1.A dan menjadi masukan bagi Bab 11 (pengendalian distorsi komponen tipis). Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan biaya gerinda korektif pasca-quench ketika membandingkan biaya operasional penangas garam versus tangki minyak.</p>
  </details>

  <details>
  <summary><h3>C. Karakteristik produk akhir: bainit versus martensit temper</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kombinasi kekerasan, keuletan, dan ketahanan impak kedua jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara mikrostruktur bainit bawah (austempering) dan martensit temper (martempering + temper) sesuai spesifikasi mekanik komponen.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kekerasan kerja tipikal (austempering umumnya 35–55 HRC untuk baja karbon/paduan rendah; martempering + temper dapat menjangkau hingga 58–62 HRC tergantung karbon dan suhu temper); energi impak Charpy; ketahanan aus lekat dan kelelahan lentur.</p>
  <h4>Definisi &amp; notasi</h4><p>HRC = kekerasan Rockwell skala C; CVN = energi impak Charpy V-notch (J); σ_y = kekuatan luluh (MPa); σ_u = kekuatan tarik maksimum (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur seleksi cepat berdasarkan target kekerasan: (1) target 40–52 HRC dengan ketangguhan tinggi pada penampang tipis → evaluasi austempering; (2) target ≥ 55 HRC atau penampang lebih tebal dengan distorsi rendah → evaluasi martempering yang diikuti tempering.</p>
  <h4>Contoh &amp; latihan</h4><p>Berdasarkan ASM Handbook Vol. 4D (2014), pegas pengait AISI 1060 yang diaustemper pada 48 HRC umumnya menunjukkan keuletan lentur lebih tinggi dibandingkan kondisi quench-temper pada 48 HRC. Latihan: tentukan jalur yang lebih tepat untuk bilah pisau pemotong yang menuntut 57 HRC dan jelaskan batasnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan baja perkakas paduan tinggi (milik Buku 34 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 1.A dan menjadi acuan bagi perbandingan ekonomi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih austempering untuk target kekerasan di atas 58 HRC pada baja karbon biasa yang secara metalurgis membutuhkan martensit temper.</p>
  </details>

  <details>
  <summary><h3>D. Peran standar internasional SAE AMS 2759 dan ASTM A897/A897M-22</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rujukan resmi industri kedirgantaraan, otomotif, dan pengecoran untuk kedua proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan dokumen standar yang mengatur persyaratan umum perlakuan panas baja dan spesifikasi besi cor nodular austemper (ADI).</p>
  <h4>Poin bahasan</h4><p>SAE AMS 2759 (persyaratan umum perlakuan panas bagian baja termasuk media celup dan kendali proses); ASTM A897/A897M-22 (spesifikasi resmi pengecoran ADI, 6 kelas standar/campuran); ASM Handbook Vol. 4A (2013) dan Vol. 4D (2014).</p>
  <h4>Definisi &amp; notasi</h4><p>Grade ADI menurut ASTM A897/A897M-22 dinyatakan dalam format SI [σ_u / σ_y / EL%], misalnya 900/650/09 dan 1050/750/07.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menyusun lembar perintah kerja (routing sheet): (1) identifikasi apakah material berupa baja tempa/rol atau besi cor nodular; (2) tautkan klausul kontrol suhu tungku dan sertifikasi uji mekanik ke standar terkait; (3) cantumkan verifikasi kekerasan wajib atau informasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada spesifikasi gambar tertulis 'ADI Grade 1050/750/07 per ASTM A897/A897M-22', maka batas minimum kuat tarik adalah 1050 MPa, luluh 750 MPa, dan elongasi 50 mm minimal 7%. Latihan: tentukan nilai minimum untuk Grade 1200/850/04.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan ruang lingkup standar tingkat dokumen; detail klausul audit dan dokumentasi dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke Bab 10 (ADI) dan Bab 18 (audit mutu).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan inch-pound dan SI dalam satu klaim kesesuaian ASTM A897/A897M-22 tanpa memperhatikan aturan pemisahan sistem satuan.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan istilah kunci dwibahasa industri perlakuan panas</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan terminologi Bahasa Indonesia baku dan padanan Inggris di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan istilah teknis dwibahasa secara konsisten agar tidak terjadi salah tafsir pada instruksi kerja dan laporan uji.</p>
  <h4>Poin bahasan</h4><p>Padanan istilah: step quench (celup bertahap), marquenching (martempering), bainitic holding (penahanan bainitik), pearlite nose (hidung perlit), quench cracking (retak celup), retained austenite (austenit sisa), salt bath drag-out (bawaan garam cair).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah resmi ditulis dalam format Bahasa Indonesia baku diikuti istilah Inggris miring pada pemunculan pertama; simbol suhu memakai °C (bukan C atau degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi dokumen: periksa bahwa setiap instruksi kerja tidak mencampur istilah 'martempering' dengan 'maraging' atau 'tempering', serta menyebut suhu absolut dan toleransi (°C ± toleransi).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam laporan inspeksi pabrik, istilah 'ausferrite' harus dibedakan dari 'bainit' klasik karena besi cor nodular austemper mengandung matriks ferit asikular dan austenit karbon tinggi tanpa karbida masif (ASTM A897/A897M-22). Latihan: koreksi lima kalimat instruksi kerja yang memakai istilah ambigu.</p>
  <h4>Batas Cakupan</h4><p>Daftar istilah dibatasi pada domain austempering dan martempering; istilah tungku vakum atau induksi diserahkan ke buku lain.</p>
  <h4>Keterkaitan</h4><p>Berlaku konsisten untuk seluruh Bab 2 hingga Bab 18. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Menulis 'mar-tempering' sebagai proses pemanasan ulang setelah celup penuh ke suhu ruang, padahal inti prosesnya adalah penyetaraan suhu di atas M_s.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme Pembentukan Distorsi dan Retak saat Quenching</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan gaya pendorong fisik—tegangan termal dan tegangan transformasi—yang membuat austempering dan martempering efektif.</p>
  <details>
  <summary><h3>A. Tegangan termal akibat perbedaan laju pendinginan permukaan dan inti</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gradien suhu memicu pelengkungan dan tegangan tarik sementara di permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi regangan termal elastis dan menjelaskan arah tegangan pada awal celup cepat.</p>
  <h4>Poin bahasan</h4><p>Kontraksi termal kulit luar saat inti masih panas dan plastis; peran konduktivitas termal baja (k ≈ 30–50 W/m·K pada suhu austenisasi); pengaruh koefisien perpindahan panas media celup (h).</p>
  <h4>Definisi &amp; notasi</h4><p>ε_th = α · ΔT (regangan termal); σ_th ≈ E · α · ΔT / (1 − ν) (batas elastis sederhana); α ≈ 12–14 × 10^-6 /°C untuk baja; E = modulus elastisitas (GPa); ν = rasio Poisson ≈ 0,3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan estimasi urutan besaran: (1) tentukan ΔT antara permukaan dan inti selama fase pendidihan uap/konveksi; (2) hitung ε_th = α·ΔT; (3) bandingkan tegangan elastis perkiraan dengan kekuatan luluh austenit pada suhu tersebut untuk menilai apakah terjadi luluh plastis permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permukaan komponen baja berada pada 200 °C sementara inti masih 600 °C (ΔT = 400 °C) dengan α = 13 × 10^-6 /°C, regangan termal bebas ε_th ≈ 5,2 × 10^-3 (0,52%). Latihan: bandingkan penurunan ΔT ketika komponen ditahan pada penangas garam 260 °C dibanding air 25 °C.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan analitik satu dimensi; perhitungan numerik transien penuh bukan ruang lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman manfaat penangas garam pada Bab 5 dan Bab 11. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa retak celup selalu disebabkan oleh tegangan termal awal semata tanpa memperhitungkan ekspansi volume saat transformasi martensit.</p>
  </details>

  <details>
  <summary><h3>B. Tegangan transformasi dan ekspansi volume austenit ke martensit</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan volume spesifik saat terbentuknya martensit yang tidak serentak antara kulit dan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan perubahan dimensi dan timbulnya tegangan tarik permukaan saat inti bertransformasi belakangan.</p>
  <h4>Poin bahasan</h4><p>Ekspansi volume transformasi austenit (FCC) menjadi martensit (BCT) sekitar 4% (tergantung kadar karbon); urutan transformasi kulit-lebih-dulu vs inti-lebih-dulu; perbedaan ekspansi bainit dibanding martensit.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV/V ≈ 3–4,5% untuk transformasi austenit → martensit pada baja karbon menengah-tinggi; ε_tr ≈ (1/3)·(ΔV/V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis urutan transformasi: (1) identifikasi kapan kulit melewati M_s; (2) perkirakan selisih waktu sebelum inti melewati M_s; (3) jika kulit sudah keras/getas lalu inti memuai karena transformasi martensit, kulit menerima tegangan tarik puncak yang memicu retak memanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros baja karbon 0,6% C yang dicelup air, permukaan cepat membentuk kulit martensit kaku sementara inti masih austenit. Ketika inti berubah belakangan dan memuai ±1,3% secara linier, kulit terbelah. Latihan: jelaskan mengapa penyetaraan suhu di atas M_s pada martempering memotong risiko ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika difusi karbon atau struktur kristalografi detail martensit-bainit.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2.A dan menjadi inti justifikasi proses martempering di Bab 5. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pendinginan yang seragam di atas M_s menghapus ekspansi volume martensit; ekspansi tetap terjadi, tetapi berlangsung jauh lebih serentak di seluruh penampang.</p>
  </details>

  <details>
  <summary><h3>C. Kurva pendinginan tiga tahap pada media cair konvensional</h3></summary>
  <p><strong>Catatan:</strong> Mengulas fase selubung uap, pendidihan nukleat, dan konveksi pada air/minyak dibanding ketiadaan fase uap pada garam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa film uap yang tidak stabil memperparah distorsi komponen tipis.</p>
  <h4>Poin bahasan</h4><p>Tiga tahap pendinginan media mudah menguap: (1) vapor blanket (selubung uap lambat), (2) nucleate boiling (pendinginan paling agresif), (3) convective cooling (konveksi lambat); keunggulan garam cair yang tidak mendidih (single-phase liquid).</p>
  <h4>Definisi &amp; notasi</h4><p>h = koefisien perpindahan panas permukaan (W/m²·K); q = h · (T_s − T_m) (fluks kalor lokal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kestabilan laju pendinginan: (1) cek apakah media celup membentuk gelembung uap; (2) jika ya, variasi lokal ketebalan selubung uap menciptakan gradien suhu tak simetris; (3) pada garam cair nitrat-nitrit, perpindahan panas berlangsung satu fasa sehingga lebih seragam di seluruh permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen pelat tipis yang dicelup vertikal ke minyak panas dapat memiliki bagian yang masih tertutup film uap sementara bagian lain sudah memasuki pendidihan nukleat, sehingga pelat melengkung seperti busur. Latihan: jelaskan pengaruh agitasi ringan pada garam cair terhadap keseragaman h.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pada mekanisme perpindahan panas kualitatif dan semikuantitatif; desain mekanis agitator berada di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.A ke pemilihan media di Bab 6. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa garam cair selalu lebih lambat daripada minyak; garam cair teragitasi di 200–250 °C sering kali mendinginkan lebih cepat dari minyak pada rentang suhu tinggi karena tidak memiliki selubung uap.</p>
  </details>

  <details>
  <summary><h3>D. Superposisi tegangan termal dan transformasi terhadap modus distorsi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan distorsi ukuran (size distortion) dari distorsi bentuk (shape distortion).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis apakah perubahan dimensi komponen terutama berasal dari fraksi fasa (volume) atau ketidakseragaman laju pendinginan (bentuk).</p>
  <h4>Poin bahasan</h4><p>Perubahan ukuran isotropik akibat jumlah martensit vs austenit sisa; perubahan bentuk anisotropik (warping, out-of-roundness, cupping, taper) akibat gradien termal, gravitasi, dan tegangan sisa awal dari pemesinan.</p>
  <h4>Definisi &amp; notasi</h4><p>δ_size = perubahan dimensi rata-rata karena transformasi fasa (mm); δ_shape = penyimpangan kerataan/kebulatan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis distorsi pasca-quench: (1) ukur diameter rata-rata sebelum dan sesudah proses untuk memisahkan δ_size; (2) ukur runout atau kerataan untuk mengisolasi δ_shape; (3) periksa apakah δ_shape berkorelasi dengan posisi rak/gantungan atau arah aliran agitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi berlubang mengalami pertumbuhan diameter luar +0,08 mm secara merata (size distortion) sekaligus ketidakbulatan 0,15 mm (shape distortion). Latihan: tentukan tindakan korektif berbeda untuk masing-masing jenis distorsi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur koreksi pelurusan mekanis (straightening) pasca-perlakuan panas secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode kontrol geometri dan fixturing di Bab 11. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengoreksi distorsi bentuk hanya dengan menurunkan suhu austenisasi tanpa memperbaiki cara penataan komponen pada rak celup.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria pemicu retak celup (quench cracking) dan lokasi kritis</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi lokasi rawan retak berdasarkan kombinasi tegangan tarik puncak dan cacat permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan titik paling rentan retak pada gambar komponen sebelum percobaan perlakuan panas.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi tegangan pada lubang melintang, sudut dalam tajam, batas transisi massa, bekas stamping identifikasi, dan inklusi non-logam memanjang; retak langsung vs retak tunda (delayed cracking) jika komponen dibiarkan dingin tanpa temper.</p>
  <h4>Definisi &amp; notasi</h4><p>K_I = Y · σ · √(π · a) (faktor intensitas tegangan); K_Ic = ketangguhan retak material (MPa·√m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit pra-quench lima titik: (1) beri chamfer/radius pada sudut tajam; (2) tutup lubang kecil atau alur dalam yang tak perlu pendinginan ekstrem; (3) pastikan bebas retak awal pemesinan; (4) hindari stamping keras di zona tarik tinggi; (5) jadwalkan temper sesegera mungkin setelah martempering mencapai suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros alur pasak dengan radius sudut 0,1 mm sering mengalami retak memanjang tepat di dasar alur setelah celup langsung. Latihan: usulkan tiga modifikasi desain minor dan satu perubahan proses ke martempering untuk menurunkan risiko retak.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pencegahan retak akibat perlakuan panas; mekanika retak kelelahan dinamis di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan terhubung langsung ke Bab 12 (pencegahan retak celup). Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Menunda proses tempering selama 24 jam pada komponen martempering karbon tinggi sehingga tegangan transformasi akhir memicu retak tunda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Suhu Kritis Transformasi dan Estimasi Ms untuk Penentuan Penangas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan dasar perhitungan empiris suhu awal martensit (Ms) serta batas validitas rumus untuk menentukan suhu penangas garam yang aman.</p>
  <details>
  <summary><h3>A. Pengaruh unsur paduan terhadap posisi kurva TTT dan Ms</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan komposisi kimia baja dengan kemudahan menghindari hidung perlit dan letak suhu M_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi secara kualitatif apakah penambahan unsur paduan menaikkan atau menurunkan suhu M_s serta waktu tunda perlit.</p>
  <h4>Poin bahasan</h4><p>Karbon sebagai penentu paling dominan penurun M_s; pengaruh Mn, Ni, Cr, Mo, dan Si terhadap pergeseran hidung perlit ke kanan (peningkatan kemampuan keras) dan penurunan suhu M_s (Krauss, 2015).</p>
  <h4>Definisi &amp; notasi</h4><p>wt% = persentase massa unsur paduan; t_nose = waktu minimum mencapai awal transformasi perlit/ferit pada diagram TTT (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis: (1) kenaikan karbon memperpanjang waktu tunda namun menurunkan M_s drastis (~423 °C per 1 wt% C dalam model linear Andrews); (2) Mo dan Cr memperlebar jendela pemrosesan austempering/martempering dengan menggeser hidung perlit ke kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja AISI 4140 (0,40% C, 0,95% Cr, 0,20% Mo) memiliki hidung perlit lebih lambat dibanding AISI 1040 sehingga lebih mudah dicelup ke garam cair tanpa terbentuk perlit. Latihan: jelaskan efek penaikan kadar Mn dari 0,40% ke 0,90% terhadap suhu M_s dan pilihan suhu penangas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan data dilatometer atau diagram TTT/CCT resmi pabrikan baja.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke perhitungan kuantitatif Ms di Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diagram TTT baja AISI 1045 untuk merancang proses baja AISI 4140 hanya karena kadar karbonnya hampir sama.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan empiris Andrews (1965) dan batas selubung validitasnya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan persamaan standar estimasi M_s beserta peringatan ketat mengenai rentang komposisi yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi suhu M_s dari sertifikat kimia (MTC) baja dan menandai apakah baja berada di luar rentang kalibrasi rumus.</p>
  <h4>Poin bahasan</h4><p>Persamaan linear Andrews (1965) dengan tambahan suku Si dan Co dari Kung & Rayment (1982); selubung validitas (validity envelope): C ≤ 0,60 wt%, Mn ≤ 2,0 wt%, Cr ≤ 2,5 wt%, Ni ≤ 5,0 wt%, Mo ≤ 1,0 wt%; konsekuensi ekstrapolasi pada baja karbon tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>M_s (°C) = 539 − 423·C − 30,4·Mn − 17,7·Ni − 12,1·Cr − 7,5·Mo − 7,5·Si + 10·Co (semua unsur dalam wt%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan terverifikasi: (1) salin komposisi aktual dari MTC (bukan nominal rentang katalog); (2) periksa setiap unsur terhadap selubung validitas; (3) hitung M_s dengan persamaan di atas; (4) jika C > 0,60 wt%, beri label peringatan 'ekstrapolasi' dan wajib validasi dengan literatur TTT atau uji metalografi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja AISI 4140 nominal (0,40% C, 0,88% Mn, 0,95% Cr, 0,20% Mo, 0,25% Si), M_s = 539 − 423(0,40) − 30,4(0,88) − 12,1(0,95) − 7,5(0,20) − 7,5(0,25) = 328,2 °C (di dalam selubung validitas). Untuk AISI 4340 (0,40% C, 0,70% Mn, 1,83% Ni, 0,80% Cr, 0,25% Mo, 0,25% Si), M_s = 302,7 °C. Untuk AISI 1060 (0,60% C, 0,75% Mn, 0,25% Si), M_s = 260,5 °C. Untuk AISI 5160 (0,60% C, 0,88% Mn, 0,80% Cr, 0,25% Si), M_s = 246,9 °C. Latihan: hitung M_s untuk AISI 1050 (0,50% C, 0,75% Mn, 0,25% Si) dan AISI 4150 (0,50% C, 0,88% Mn, 0,95% Cr, 0,20% Mo, 0,25% Si).</p>
  <h4>Batas Cakupan</h4><p>Persamaan empiris tidak valid sebagai angka tunggal mutlak untuk baja perkakas, baja bantalan (misalnya 52100 dengan C ≈ 1,00%), atau baja tahan karat martensitik.</p>
  <h4>Keterkaitan</h4><p>Hasil angka M_s dipakai langsung untuk menetapkan suhu penangas pada Bab 4, Bab 5, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Andrews pada baja AISI 1095 (C = 0,95%, hasil ekstrapolasi kasar 123,1 °C) atau AISI 52100 (C = 1,00%, hasil ekstrapolasi kasar 85,9 °C) tanpa menyertakan peringatan keluar dari selubung validitas C ≤ 0,60%.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan M_s, M_f, dan suhu penangas martempering maupun austempering</h3></summary>
  <p><strong>Catatan:</strong> Menentukan margin aman suhu penangas garam terhadap M_s agar transformasi tidak dimulai prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan rentang suhu kerja penangas garam (T_b) dengan margin aman operasional.</p>
  <h4>Poin bahasan</h4><p>Margin tipikal martempering: T_b sekitar M_s hingga M_s + 20…40 °C (atau sedikit di bawah M_s untuk modified martempering yang terkendali); margin austempering: T_b di atas M_s (umumnya 230–400 °C tergantung kelas baja dan target kekerasan bainit); perkiraan M_f ≈ M_s − 215 °C (aturan praktis).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_margin = T_b − M_s (°C); M_f = suhu akhir transformasi martensit (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penetapan T_b: (1) pastikan T_b berada di atas M_s untuk austempering penuh agar tidak terbentuk martensit segar; (2) perhitungkan kenaikan suhu lokal penangas ketika beban panas masuk (heat load spike ±5–15 °C); (3) perhitungkan batas titik beku dan stabilitas termal garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja AISI 4150 (M_s ≈ 285,9 °C), penangas austempering pada 315–345 °C memberi margin 30–60 °C di atas M_s sehingga transformasi berlangsung ke bainit tanpa memicu martensit getas. Latihan: tentukan rentang suhu penangas martempering untuk AISI 4340 (M_s ≈ 302,7 °C).</p>
  <h4>Batas Cakupan</h4><p>Margin akhir wajib disesuaikan dengan kapasitas pendinginan tangki dan variasi kimia antar-heat baja.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3.B ke desain siklus di Bab 4 dan Bab 5. Sumber: Andrews (1965); Kung &amp; Rayment (1982); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menyetel suhu penangas tepat pada angka M_s teoritis tanpa margin toleransi sensor tungku dan lonjakan panas beban.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari hidung perlit (pearlite nose) pada penampang tebal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi waktu kritis lintasan suhu 700–500 °C agar inti komponen tidak berubah menjadi perlit lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca waktu pendinginan inti komponen terhadap posisi hidung perlit pada diagram TTT/CCT.</p>
  <h4>Poin bahasan</h4><p>Jendela suhu paling rawan perlit (sekitar 500–650 °C untuk baja karbon/paduan rendah); perbedaan laju pendinginan permukaan vs inti (Efek Biot); penggunaan kurva kemampuan keras Jominy sebagai pendekatan praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>t_8/5 = waktu pendinginan dari 800 °C ke 500 °C (detik); t_nose = waktu hidung perlit (detik); syarat bebas perlit: t_8/5 (inti) < t_nose.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek cepat: (1) peroleh diagram TTT atau kurva CCT baja yang dipakai; (2) estimasi t_8/5 inti dari tebal penampang dan agitasi penangas garam; (3) jika t_8/5 inti mendekati atau melampaui t_nose, tingkatkan agitasi, kurangi tebal/tumpukan beban, atau ganti baja ke paduan yang lebih mampu keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja karbon biasa AISI 1060 memiliki t_nose sangat singkat (sekitar ~1 detik), sehingga hanya bagian tipis (<4–5 mm) yang berhasil melewati hidung perlit di dalam garam cair. Latihan: bandingkan batasan tebal AISI 1060 terhadap AISI 5160.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan simulasi numerik difusi panas; detail keterbatasan ukuran penampang dikupas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pemilihan baja pada Bab 8 dan Bab 9. Sumber: Andrews (1965); Kung &amp; Rayment (1982); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penangas garam yang tidak teragitasi sanggup mengeraskan poros berdiameter 40 mm dari baja karbon polos AISI 1050.</p>
  </details>

  <details>
  <summary><h3>E. Dampak segregasi kimia dan variasi antar-heat (heat-to-heat variation)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari mengapa dua lot baja berkode sama dapat menghasilkan nilai kekerasan atau distorsi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rentang M_s dari batas atas dan batas bawah komposisi standar untuk menilai sensitivitas proses.</p>
  <h4>Poin bahasan</h4><p>Segregasi karbon dan mangan di inti baja gulungan/cor; perbedaan aktual C ±0,04% dapat menggeser M_s sekitar ±17 °C; pentingnya menyimpan MTC setiap batch produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔM_s ≈ −423 · ΔC − 30,4 · ΔMn (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis sensitivitas: (1) hitung M_s pada batas bawah (lean heat) dan batas atas (rich heat) spesifikasi; (2) rancang T_b di atas nilai M_s tertinggi bila ingin mencegah martensit pada semua lot; (3) verifikasi bahwa pada M_s terendah waktu transformasi bainit tidak melampaui kapasitas waktu siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua batch baja AISI 4140 memiliki kadar karbon 0,38% dan 0,43% (ΔC = 0,05%), selisih M_s akibat karbon saja mencapai ~21 °C. Latihan: jelaskan penyesuaian T_b yang aman jika pemasok hanya menjamin batas standar lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian spektrometri OES secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan dirujuk kembali pada pengendalian mutu lot di Bab 18. Sumber: Andrews (1965); Kung &amp; Rayment (1982); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Merancang proses sekali jalan berdasarkan komposisi tengah katalog tanpa memeriksa variasi MTC dari lot berikutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Prinsip dan Jalur Termal Austempering pada Baja</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan tahapan lengkap proses austempering baja untuk memperoleh bainit yang ulet, kuat, dan berdistorsi rendah.</p>
  <details>
  <summary><h3>A. Tahap austenisasi homogen dan pencegahan dekarburisasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan suhu, waktu tahan, dan atmosfer protektif sebelum pemindahan ke garam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan suhu dan durasi austenisasi awal tanpa memicu pertumbuhan butir berlebih maupun dekarburisasi permukaan.</p>
  <h4>Poin bahasan</h4><p>Suhu austenisasi umum: Ac_3 + 30–50 °C untuk baja hipoeutektoid dan Ac_1 + 30–50 °C untuk baja hipereutektoid (ASM Handbook Vol. 4A, 2013); keseragaman suhu beban; kontrol atmosfer endotermik, nitrogen, atau garam netral.</p>
  <h4>Definisi &amp; notasi</h4><p>T_γ = suhu austenisasi (°C); t_soak = waktu rendam austenisasi (menit, aturan awal ~2 menit/mm tebal efektif setelah suhu merata).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur austenisasi: (1) panaskan komponen bertahap bila geometri kompleks untuk meminimalkan distorsi pemanasan; (2) tahan di T_γ hingga austenit homogen; (3) pastikan waktu transfer dari tungku ke penangas garam sesingkat mungkin (<3–5 detik untuk baja karbon tipis) guna mencegah penurunan suhu sebelum celup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas sabuk AISI 1060 tebal 2,0 mm diaustenisasi pada 815–830 °C dalam tungku sabuk berpelindung atmosfer endotermik lalu dijatuhkan langsung dalam <2 detik ke penangas garam. Latihan: hitung risiko bila waktu transfer molor menjadi 12 detik pada baja berkarbon tipis.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada persiapan austenisasi khusus jalur austempering; tidak mengulas teori tungku secara luas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3 dan terhubung ke tahapan pendinginan cepat di Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu austenisasi terlalu tinggi sehingga ukuran butir austenit membesar dan menurunkan ketangguhan impak bainit.</p>
  </details>

  <details>
  <summary><h3>B. Pendinginan cepat melewati hidung perlit menuju suhu T_b</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan agitasi dan rasio massa garam terhadap beban agar suhu komponen turun mulus ke suhu penangas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan rasio minimum massa garam terhadap massa beban agar suhu penangas tidak melonjak keluar spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Neraca energi perpindahan panas dari beban panas ke garam cair; peran agitasi mekanik/impeler; mencegah pembentukan lapisan perlit atau ferit proeutektoid selama transfer turun.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_bath ≈ (m_steel · c_p,steel · (T_γ − T_b)) / (m_salt · c_p,salt); c_p,steel ≈ 0,60 kJ/kg·K (rata-rata suhu tinggi); c_p,salt ≈ 1,50 kJ/kg·K (garam nitrat-nitrit tipikal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kapasitas termal penangas: (1) hitung kalor yang dilepas beban m_steel; (2) pastikan kenaikan suhu sesaat ΔT_bath ≤ 5–10 °C; (3) gunakan panduan rasio massa garam:baja minimal ~20:1 hingga 30:1 untuk lonjakan kecil pada produksi kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban baja 50 kg turun dari 840 °C ke 320 °C (ΔT = 520 °C) dan masuk ke 1.500 kg garam cair (rasio 30:1), kalor lepas ≈ 50 × 0,60 × 520 = 15.600 kJ, sehingga ΔT_bath ≈ 15.600 / (1.500 × 1,50) ≈ 6,9 °C. Latihan: hitung ΔT_bath jika rasio diturunkan menjadi 10:1.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengabaikan kehilangan panas dinding tangki dan pendingin oli/air eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.A ke penahanan isotermal di Bab 4.C. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan keranjang beban berkapasitas berlebih secara serentak sehingga suhu garam melonjak 25 °C dan mengubah kekerasan bainit menjadi terlalu lunak.</p>
  </details>

  <details>
  <summary><h3>C. Penahanan isotermal untuk transformasi bainit lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menentukan waktu rendam optimum agar transformasi bainit tuntas tanpa meninggalkan austenit tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan durasi penahanan isotermal (t_h) berdasarkan diagram TTT dan verifikasi metalografi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu T_b terhadap waktu penyelesaian bainit (suhu lebih tinggi mendekati 400 °C menghasilkan bainit atas yang lebih lunak; 260–320 °C menghasilkan bainit bawah yang kuat dan ulet); risiko penghentian terlalu dini yang membentuk martensit segar saat dingin ke suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>t_h = waktu tahan isotermal (menit); f_B = fraksi volume bainit (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan t_h: (1) baca titik 99% transformasi bainit pada diagram TTT untuk T_b terpilih; (2) tambahkan faktor pengaman 20–30% untuk variasi penampang dan kimia lot; (3) lakukan uji kekerasan dan pengamatan mikrostruktur sampel uji sebelum mengunci waktu tahan produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja AISI 1060 pada penangas 315 °C, penahanan tipikal berkisar 15–30 menit bergantung pada keseragaman suhu beban, sementara baja paduan tinggi atau AISI 4140/4340 bisa memerlukan 30–60+ menit. Latihan: jelaskan konsekuensi mekanik bila t_h dipangkas separuh dari waktu selesai TTT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika persamaan Avrami/JMAK secara matematis penuh (milik Buku 26 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Mengarahkan langsung ke pendinginan akhir di Bab 4.D. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Mencabut komponen dari penangas garam terlalu cepat hanya karena termokopel penangas sudah kembali stabil, padahal transformasi bainit di inti belum selesai.</p>
  </details>

  <details>
  <summary><h3>D. Pendinginan akhir ke suhu ruang dan pencucian residu garam</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tahap keluar dari penangas aman secara metalurgi dan bebas korosi akibat sisa garam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang tahap pendinginan pasca-penahanan dan pembilasan residu garam sebelum inspeksi.</p>
  <h4>Poin bahasan</h4><p>Pendinginan di udara diam atau hembusan ringan ke suhu ruang; karena transformasi bainit sudah selesai, laju pendinginan akhir tidak memengaruhi kekerasan; pencucian air panas untuk menghilangkan kerak garam nitrat-nitrit yang higroskopis dan korosif.</p>
  <h4>Definisi &amp; notasi</h4><p>T_rinse ≈ 60–80 °C (air bilas panas); waktu tiris minimum sebelum pencelupan ke bak bilas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan akhir: (1) angkat keranjang dan tiriskan di atas penangas untuk menekan drag-out garam; (2) dinginkan hingga suhu aman (<60–80 °C) agar tidak memicu percikan uap berlebih saat bilas; (3) bilas dalam air panas beragitasi, lalu keringkan dan beri pelapis anti-karat sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas klip yang tidak dibilas tuntas setelah austempering sering mengalami bintik karat merah dalam 48 jam penyimpanan akibat residu nitrat menyerap kelembapan udara. Latihan: susun langkah penanganan air bilas agar residu garam dapat diolah sesuai aturan lingkungan.</p>
  <h4>Batas Cakupan</h4><p>Detail pengolahan limbah kimia dibahas khusus di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian Bab 4 dan menghubungkan ke pengujian mutu di Bab 15. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan komponen hasil austempering langsung ke kantong plastik tertutup ketika masih lembap dan mengandung residu garam.</p>
  </details>

  <details>
  <summary><h3>E. Apakah komponen austempering memerlukan tempering lanjutan?</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan metalurgi mengapa baja hasil austempering umumnya langsung siap pakai tanpa temper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memutuskan kapan austempering tidak membutuhkan temper dan kapan penyesuaian termal ringan diperlukan.</p>
  <h4>Poin bahasan</h4><p>Sifat baja bainit yang sudah mengalami dekomposisi dan pelepasan tegangan saat penahanan isotermal pada 250–400 °C; pengecualian kecil untuk stabilisasi dimensi ultra-presisi atau jika terdeteksi fraksi martensit sisa kecil akibat penghentian prematur.</p>
  <h4>Definisi &amp; notasi</h4><p>HRC_aust = kekerasan langsung setelah pendinginan udara dari penangas austempering.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan pasca-proses: (1) jika mikrostruktur terverifikasi 100% bainit dan kekerasan dalam spesifikasi → lewati temper; (2) jika dijumpai sedikit martensit segar akibat t_h kurang, koreksi proses hulu alih-alih bergantung pada temper; (3) lakukan stress relief ringan hanya bila ada spesifikasi kestabilan dimensi jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu keunggulan utama austempering (ASM Handbook Vol. 4A, 2013) adalah menghilangkan operasi temper terpisah sehingga memangkas total waktu siklus untuk target 35–55 HRC. Latihan: hitung penghematan energi lini bila satu tahap tungku temper dihilangkan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk baja austemper; tidak membahas tempering martensit (milik Buku 62 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 ke analisis biaya di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan siklus temper 2 jam secara otomatis untuk semua komponen austempering hanya karena kebiasaan SOP lini celup minyak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Prinsip dan Jalur Termal Martempering (Marquenching)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci jalur step quench di atas Ms dengan penyetaraan suhu diikuti pendinginan udara terkendali dan tempering.</p>
  <details>
  <summary><h3>A. Tahap celup henti (step quench) tepat di atas suhu Ms</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tujuan menghentikan pendinginan sementara di atas M_s sebelum martensit terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan fungsi termal penyetaraan suhu inti dan permukaan untuk menekan distorsi dan retak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan filosofis martempering vs austempering: martempering TIDAK bertujuan membentuk bainit, melainkan menyamakan suhu permukaan dan inti tepat sebelum transformasi martensit; penggunaan penangas garam nitrat-nitrit atau minyak panas khusus (hot oil).</p>
  <h4>Definisi &amp; notasi</h4><p>T_b ≈ M_s + (10…30) °C untuk martempering klasik; t_eq = waktu penyetaraan suhu permukaan dan inti (detik hingga menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dasar martempering: (1) celup cepat dari T_γ ke T_b melewati hidung perlit; (2) tahan selama t_eq agar ΔT permukaan–inti mendekati nol; (3) hindari menahan terlalu lama hingga menyentuh awal kurva bainit; (4) angkat sebelum transformasi bainit dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komponen poros berstep AISI 4140 (M_s ≈ 328 °C), penahanan sementara di garam 340–350 °C selama 3–5 menit cukup menyamakan suhu penampang 18 mm tanpa mengubahnya menjadi bainit. Latihan: jelaskan perbedaan tujuan waktu tahan pada martempering vs austempering.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan desain rak dan penopang komponen tipis (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan kontras bagi Bab 4 dan pengantar bagi variasi modified martempering di Bab 5.D. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Menahan beban martempering terlalu lama (misal 45 menit) di atas M_s sehingga sebagian austenit berubah menjadi bainit dan kekerasan akhir pasca-temper turun di bawah target.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan waktu penyetaraan suhu (equalization time) yang presisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung atau memperkirakan waktu minimum agar inti komponen mencapai suhu penangas garam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan t_eq aman berdasarkan ketebalan penampang dan menghindari batas awal transformasi bainit.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antara terlalu singkat (inti masih jauh lebih panas daripada permukaan sehingga tetap memicu distorsi) versus terlalu lama (bainit mulai terbentuk); pengaruh geometri silinder, pelat, dan rak bertumpuk.</p>
  <h4>Definisi &amp; notasi</h4><p>t_eq ≈ f(R², α_th, Bi); α_th = difusivitas termal baja (~5–7 × 10^-6 m²/s pada suhu sedang); aturan praktis industri: sekitar 1–2 menit per 25 mm penampang efektif setelah permukaan stabil (ASM Handbook Vol. 4A, 2013), disesuaikan untuk geometri tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penentuan t_eq: (1) pasang termokopel inti pada komponen uji (sacrificial dummy part); (2) catat waktu sampai selisih suhu inti dan penangas ≤ 5–10 °C; (3) bandingkan waktu tersebut dengan garis B_s (bainite start) pada diagram TTT baja yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat setebal 6 mm, penyetaraan suhu dalam garam cair teragitasi sering tercapai dalam 1–2 menit; membiarkannya 30 menit hanya meningkatkan risiko pembentukan bainit yang tidak diinginkan. Latihan: gambarkan kurva pendinginan permukaan dan inti selama t_eq.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan aliran CFD antar-rak dalam keranjang padat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5.A dan berhubungan erat dengan pemilihan baja pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan waktu penyetaraan seragam 15 menit untuk semua jenis komponen dari tebal 2 mm hingga 40 mm tanpa uji termokopel.</p>
  </details>

  <details>
  <summary><h3>C. Pendinginan udara terkendali melintasi zona Ms–Mf</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pendinginan lambat di udara memungkinkan transformasi martensit berlangsung serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengendalikan laju pendinginan udara dan penempatan komponen agar tidak terjadi pelengkungan susulan.</p>
  <h4>Poin bahasan</h4><p>Proses pendinginan di udara diam (still air) setelah keluar dari penangas; transformasi austenit ke martensit berlangsung hampir seragam antara permukaan dan inti sehingga tegangan dalam jauh berkurang; menjaga aliran udara simetris agar komponen tipis tidak miring dinginnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pendinginan udara diam tipikal jauh lebih rendah dibanding minyak atau garam cair (≈ 0,2–1 °C/s tergantung rasio luas permukaan/volume).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pendinginan udara: (1) letakkan keranjang di area bebas embusan angin kipas satu arah; (2) jaga jarak antar-benda tipis; (3) biarkan suhu seluruh komponen turun hingga suhu ruang atau suhu hand-warm (~40–50 °C) agar transformasi martensit selesai sebelum temper.</p>
  <h4>Contoh &amp; latihan</h4><p>Memposisikan poros panjang secara vertikal di rak berventilasi merata saat pendinginan udara mencegah perbedaan laju dingin antara sisi bawah dan atas sehingga runout tetap di bawah 0,03 mm. Latihan: identifikasi bahaya mengarahkan kipas pabrik langsung ke satu sisi rak roda gigi panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlakuan kriogenik di bawah suhu ruang untuk menurunkan austenit sisa.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan langsung ke kewajiban tempering pada Bab 5.E. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mencelup komponen martempering dari garam cair langsung ke air dingin untuk 'mempercepat produksi', yang justru membatalkan seluruh keunggulan martempering dan memicu retak.</p>
  </details>

  <details>
  <summary><h3>D. Modified martempering (sedikit di bawah Ms) dengan minyak panas</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan variasi industri ketika baja berkarbon/paduan rendah tidak memiliki kemampuan keras cukup untuk garam di atas Ms.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan martempering klasik di atas M_s dari modified martempering pada minyak panas 120–180 °C.</p>
  <h4>Poin bahasan</h4><p>Modified martempering: suhu penangas 10–40 °C di bawah M_s menggunakan hot quench oil; peningkatan kecepatan pendinginan melewati hidung perlit untuk baja paduan sangat rendah; trade-off berupa sedikit fraksi martensit awal sebelum penyetaraan suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>T_b,mod = M_s − (10…40) °C; rentang hot oil tipikal 120–180 °C (dibatasi titik nyala minyak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria memilih modified martempering: (1) baja tidak sanggup menghindari hidung perlit jika T_b > M_s; (2) target kekerasan tinggi (>55 HRC) dengan penampang sedang; (3) tetap lakukan pencucian/pengeringan sebelum masuk tungku temper untuk menghindari asap minyak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk roda gigi baja karburasi tertentu, modified martempering dalam minyak panas 140–160 °C mampu menekan distorsi secara drastis sambil mempertahankan laju dingin cukup cepat di inti. Latihan: bandingkan batas keamanan kebakaran minyak panas 160 °C dengan garam cair 250 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan konsep modified martempering; detail kimia aditif minyak dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 5 dengan pemilihan media minyak panas di Bab 6.B. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan minyak panas mendekati titik nyalanya tanpa pemantauan suhu puncak dan proteksi gas inert.</p>
  </details>

  <details>
  <summary><h3>E. Kewajiban tempering segera setelah martempering</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa produk akhir martempering adalah martensit belum ditemper (untempered martensite) yang tetap getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang jeda waktu maksimum dan alur pemindahan menuju tungku temper.</p>
  <h4>Poin bahasan</h4><p>Struktur martensit hasil pendinginan udara dari T_b tetap rapuh dan menyimpan tegangan mikro; aturan operasional: segera temper setelah suhu komponen mencapai ~50–65 °C (aman dari penundaan terlalu lama) untuk menurunkan risiko retak tunda; penyesuaian suhu temper terhadap kekerasan target.</p>
  <h4>Definisi &amp; notasi</h4><p>t_delay = jeda waktu antara pencapaian suhu hand-warm dan masuknya komponen ke tungku temper (target operasional sesingkat mungkin, umumnya <1–2 jam untuk baja karbon tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pasca-martempering: (1) verifikasi suhu permukaan seluruh komponen sudah turun cukup rendah agar transformasi martensit berjalan (jangan terburu-buru masuk temper sebelum dingin); (2) cuci cepat bila perlu jika residu garam mengganggu tungku temper; (3) jalankan siklus temper sesuai spesifikasi kekerasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komponen pisau atau pegas presisi yang dimartempering, penundaan temper hingga akhir pekan meningkatkan insiden retak tunda. Latihan: jelaskan mengapa komponen yang baru didinginkan sampai 150 °C tidak boleh langsung dimasukkan ke tungku temper 200 °C.</p>
  <h4>Batas Cakupan</h4><p>Detail pemilihan suhu temper dan penggetasan temper bukan fokus utama (milik Buku 62 (Material dan Metalurgi)); sementara protokol rinci manajemen batas waktu tunda (t_max,delay), pelabelan stempel waktu, dan rencana kontingensi diserahkan kepada Bab 12.B.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan dasar perbandingan ekonomi terhadap austempering di Bab 13. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen hasil martempering langsung ulet seperti hasil austempering sehingga melewati proses temper.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pemilihan Media Celup: Garam Nitrat-Nitrit, Minyak Panas, dan Logam Cair</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan sifat termofisika, rentang suhu operasi, stabilitas kimia, dan keterbatasan media celup bertahap.</p>
  <details>
  <summary><h3>A. Garam nitrat-nitrit cair: komposisi dan rentang suhu kerja</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan media paling umum untuk austempering dan martempering pada suhu 150–550 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih komposisi garam nitrat-nitrit sesuai titik lebur, suhu kerja maksimum, dan stabilitas termal.</p>
  <h4>Poin bahasan</h4><p>Campuran garam alkali nitrat-nitrit (mis. NaNO_3 / KNO_3 / NaNO_2); titik lebur sekitar 140–150 °C; suhu kerja tipikal 160–540 °C (ASM Handbook Vol. 4A, 2013); sifat satu fasa tanpa selubung uap; bahaya reaksi eksotermik hebat bila tercampur dengan garam sianida atau bahan organik.</p>
  <h4>Definisi &amp; notasi</h4><p>T_melt = titik lebur campuran garam (°C); T_max = batas atas suhu operasi aman (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi dan perawatan garam: (1) pastikan T_b sekurang-kurangnya 25–35 °C di atas T_melt untuk viskositas rendah; (2) pantau penumpukan karbonat/oksida yang mengentalkan garam; (3) larang keras kontaminasi minyak, jelaga, atau garam sianida ke dalam penangas nitrat-nitrit.</p>
  <h4>Contoh &amp; latihan</h4><p>Garam nitrat-nitrit eutectic yang melebur sekitar 142 °C cocok untuk penangas austempering baja pada 260–370 °C maupun ADI pada 230–400 °C dengan laju dingin seragam. Latihan: sebutkan dua konsekuensi jika suhu kerja penangas melampaui 550 °C.</p>
  <h4>Batas Cakupan</h4><p>Aspek keselamatan tanggap darurat garam cair dikupas lebih dalam di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan utama untuk peralatan tungku garam pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan komponen berminyak atau berkarbonisasi kotor langsung dari tungku minyak/karburasi ke penangas garam nitrat-nitrit panas tanpa pembersihan.</p>
  </details>

  <details>
  <summary><h3>B. Minyak celup panas (hot quench oil) dan batas titik nyala</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi peran minyak panas pada martempering suhu lebih rendah dan modified martempering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai batas termal, viskositas, oksidasi, dan syarat keselamatan saat memakai minyak panas.</p>
  <h4>Poin bahasan</h4><p>Rentang operasi umum 100–180 °C (dibatasi jauh di bawah titik nyala/flash point); stabilitas oksidasi terhadap umur pakai; kebutuhan selimut atmosfer atau ruang tertutup di atas permukaan minyak; kemudahan pencucian dibanding garam.</p>
  <h4>Definisi &amp; notasi</h4><p>T_flash = titik nyala minyak (°C); syarat keamanan umum: T_operasi ≤ T_flash − 50 °C (tergantung aditif dan desain tangki).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pemakaian minyak panas: (1) cek viskositas kinematik pada suhu kerja; (2) pastikan bebas kontaminasi air (>0,05% air memicu buih/boil-over); (3) jadwalkan analisis oksidasi/TAN (Total Acid Number) secara berkala; (4) terapkan pemanas awal terukur sebelum agitasi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak panas bertitik nyala 260 °C dapat dioperasikan stabil sekitar 130–170 °C untuk modified martempering roda gigi otomotif. Latihan: bandingkan keunggulan dan kekurangan minyak panas terhadap garam cair pada suhu 170 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi minyak celup dingin konvensional untuk celup ruang.</p>
  <h4>Keterkaitan</h4><p>Mendukung opsi modified martempering dari Bab 5.D. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kadar air terkondensasi di dasar tangki minyak panas saat start-up pagi, yang memicu luapan berbahaya begitu suhu melewati 100 °C.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh penambahan air terkendali pada garam nitrat-nitrit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik klasik meningkatkan laju pendinginan garam cair untuk baja berpenampang lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mekanisme peningkatan koefisien perpindahan panas melalui penambahan air terukur serta risikonya.</p>
  <h4>Poin bahasan</h4><p>Air dalam jumlah kecil (mis. 0,5–2% berat pada suhu operasi rendah hingga ~260 °C) menurunkan titik lebur dan meningkatkan ketajaman quench (quench severity) secara tajam; perlunya sistem dosing tertutup agar tidak terjadi percikan atau penguapan liar.</p>
  <h4>Definisi &amp; notasi</h4><p>w_H2O = fraksi massa air dalam garam cair (%); H = indeks ketajaman quench Grossmann relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontrol penambahan air: (1) ukur kadar air aktual menggunakan metode titik beku atau probe konduktivitas; (2) tambahkan air hanya lewat nozzle terdistribusi di zona agitasi dingin-terkontrol saat penangas berada pada suhu aman; (3) hentikan penambahan di atas suhu ~280 °C karena laju penguapan terlalu ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan 1% air pada penangas garam 230–250 °C untuk austempering besi cor nodular (ADI) meningkatkan laju pendinginan awal sehingga inti coran bertebal 20 mm terhindar dari perlit. Latihan: jelaskan risiko menuangkan air dari ember langsung ke permukaan garam 250 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguraikan prinsip proses; SOP K3 penuh dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.A ke aplikasi penampang tebal ADI di Bab 10. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan air pada penangas martempering 340 °C yang menyebabkan semburan uap instan dan tidak memberi efek pendinginan terkendali.</p>
  </details>

  <details>
  <summary><h3>D. Logam cair, fluidized bed, dan gas bertekanan tinggi sebagai alternatif</h3></summary>
  <p><strong>Catatan:</strong> Meninjau media non-garam untuk aplikasi khusus yang menuntut permukaan sangat bersih atau bebas residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kapan media alternatif seperti fluidized bed atau gas tekanan tinggi masuk akal secara teknis dan ekonomis.</p>
  <h4>Poin bahasan</h4><p>Timah/paduan logam cair (historis, kendala toksisitas dan densitas tinggi); unggun terfluidisasi (fluidized bed) menggunakan partikel alumina; gas nitrogen/helium bertekanan tinggi (HPGQ) untuk baja kemampuan keras tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>h_fluidized ≈ 300–600 W/m²·K (tergantung aliran gas dan ukuran partikel); p_gas = tekanan ruang HPGQ (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi alternatif: (1) periksa apakah limbah garam atau risiko korosi residu tidak dapat ditoleransi (misal komponen medis/kedirgantaraan); (2) pastikan baja memiliki kemampuan keras cukup untuk HPGQ atau fluidized bed; (3) bandingkan CAPEX peralatan terhadap biaya operasi pengolahan limbah garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen kedirgantaraan tipis dari baja paduan tinggi kerap dialihkan ke tungku vakum HPGQ agar bebas pencucian garam, namun untuk baja karbon pegas AISI 1060 laju dingin gas tidak cukup melewati hidung perlit. Latihan: susun matriks pro-kontra 3 media alternatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami desain tungku vakum atau dinamika fluida HPGQ.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks luas bagi Bab 13 (perbandingan ekonomi). Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengaustempering baja karbon polos AISI 1050 di tungku vakum nitrogen 10 bar dan mengharapkan struktur bainit penuh.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria kesesuaian media terhadap jenis baja dan suhu operasi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan matriks pemilihan media praktis agar perencana proses cepat mengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencocokkan target suhu penangas dan jenis material terhadap media celup paling aman dan stabil.</p>
  <h4>Poin bahasan</h4><p>Matriks rentang suhu: 120–180 °C (minyak panas atau garam titik lebur rendah), 180–540 °C (garam nitrat-nitrit dengan atau tanpa air terkendali), aplikasi bebas residu paduan tinggi (HPGQ/fluidized bed); kompatibilitas dengan perlakuan permukaan pra-celup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria utama: rentang T_b, laju pendinginan di 700–500 °C, residu permukaan, risiko kebakaran/ledakan, dan biaya operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan tiga langkah: (1) tentukan T_b dari M_s dan target sifat mekanik; (2) periksa laju pendinginan kritis baja terhadap kemampuan media; (3) eliminasi media yang gagal syarat keselamatan kebakaran, kontaminasi, atau biaya cuci.</p>
  <h4>Contoh &amp; latihan</h4><p>Garam nitrat-nitrit teragitasi menjadi pilihan baku untuk austempering pegas baja pada 315 °C dan ADI pada 360 °C, sedangkan minyak panas lebih sering muncul pada modified martempering 150 °C. Latihan: tentukan media terbaik untuk tiga kasus komponen berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fluida polimer akuatik (PAG) karena tidak cocok sebagai penangas isotermal di atas suhu didih air.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi input bagi rekayasa peralatan pada Bab 7. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Memilih minyak panas untuk proses austempering 300 °C padahal suhu tersebut melampaui titik nyala sebagian besar minyak celup.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Peralatan Tungku Austenisasi, Penangas Garam, dan Sistem Agitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan elemen rekayasa perangkat keras yang menentukan keseragaman suhu dan kestabilan laju pendinginan.</p>
  <details>
  <summary><h3>A. Konfigurasi lini produksi: batch versus kontinu (belt/shaker hearth)</h3></summary>
  <p><strong>Catatan:</strong> Memilih tata letak tungku sesuai volume produksi, variasi komponen, dan waktu tahan isotermal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kesesuaian lini batch (keranjang) terhadap lini kontinu (sabuk/meja getar) untuk austempering dan martempering.</p>
  <h4>Poin bahasan</h4><p>Tungku batch integral/external salt quench cocok untuk variasi ukuran dan waktu tahan panjang (seperti ADI atau poros); lini kontinu mesh-belt atau shaker-hearth sangat efisien untuk jutaan pegas, klip, dan pengikat tipis dengan t_h seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_prod = kapasitas produksi (kg/jam); t_cycle = waktu siklus total termasuk austenisasi, celup, tahan, dan bilas (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi konfigurasi: (1) hitung keragaman kelas baja dan tebal komponen harian; (2) bila produk tunggal bervolume tinggi dan t_h < 30–45 menit → evaluasi lini kontinu; (3) bila job-shop beragam dengan t_h 1–3 jam → gunakan lini batch modular.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik klip otomotif berproduksi 400 kg/jam dengan baja AISI 1065 memilih lini shaker-hearth kontinu yang langsung menjatuhkan klip ke konveyor dalam penangas garam 310 °C. Latihan: jelaskan alasan lini batch lebih cocok bagi pengecoran ADI dengan berat coran 2–25 kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan tata letak pabrik atau perhitungan sipil fondasi tungku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 ke desain tangki dan agitator di Bab 7.B–C. Sumber: Totten (2006); SAE AMS 2759 / AMS 2750.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lini sabuk kontinu untuk komponen dengan ukuran massa sangat bervariasi sehingga bagian tipis selesai jauh sebelum bagian tebal.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi tangki garam, pemanas, dan pendingin terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan pemanasan saat start-up sekaligus pendinginan aktif saat produksi puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan fungsi ganda sistem kontrol termal pada penangas garam produksi.</p>
  <h4>Poin bahasan</h4><p>Penangas garam harus memanaskan garam hingga meleleh saat start-up (elemen listrik celup atau pembakar tabung radiasi), namun harus MEMBUANG panas saat produksi berjalan karena beban baja panas masuk terus-menerus; penukar kalor udara-paksa atau jaket pendingin eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_net = Q_load + Q_pump − Q_loss (beban kalor bersih yang wajib dibuang pendingin, kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa siklus termal penangas: (1) hitung kalor masuk dari Q_prod · c_p,steel · (T_γ − T_b); (2) kurangi rugi panas insulasi dinding; (3) pastikan kapasitas blower/pendingin eksternal sanggup menjaga suhu T_b dalam toleransi ±3–5 °C pada beban puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju produksi 300 kg/jam baja turun dari 840 °C ke 315 °C (ΔT = 525 °C), beban panas masuk ≈ (300/3600) × 0,60 × 525 ≈ 26,3 kW yang harus dibuang secara kontinu agar suhu garam tidak merangkak naik. Latihan: hitung beban panas bila kapasitas dinaikkan menjadi 500 kg/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi kelistrikan panel kontrol pemanas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7.A dan terkait langsung dengan akurasi pirometri di Bab 7.D. Sumber: Totten (2006); SAE AMS 2759 / AMS 2750.</p>
  <h4>Kesalahan umum</h4><p>Mendesain tangki garam tanpa sistem pendingin aktif sehingga setelah 2 jam produksi suhu penangas naik 30 °C dan menghasilkan bainit terlalu lunak.</p>
  </details>

  <details>
  <summary><h3>C. Desain agitasi impeler dan pengaruhnya terhadap keseragaman celup</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arah aliran, kecepatan fluida lokal, dan pencegahan zona mati di dalam keranjang beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai tata letak pengaduk/impeler dan penempatan sekat (baffle) untuk menjamin laju dingin merata.</p>
  <h4>Poin bahasan</h4><p>Peran impeler aksial/propeller dan baffle untuk membentuk aliran vertikal seragam melewati keranjang; laju aliran garam minimum untuk menyapu film panas di sekitar permukaan komponen; bahaya agitasi terlalu keras satu arah yang mendorong komponen tipis melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>v_flow = kecepatan aliran garam lokal melewati beban (m/s); Re = bilangan Reynolds lokal aliran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit aliran: (1) arahkan aliran garam melalui pengarah sekat agar menembus seluruh tinggi keranjang dari bawah ke atas atau atas ke bawah; (2) hindari tumpukan pelat yang sejajar rapat tanpa celah aliran; (3) periksa suhu di minimal empat sudut tangki dengan beban dummy.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang dua impeler simetris di ruang samping bersekat dengan aliran balik ke bawah melalui keranjang roda gigi menurunkan selisih kekerasan antar-sudut keranjang dari 4 HRC menjadi <1 HRC. Latihan: jelaskan mengapa arah aliran menyilang pada pelat tipis bisa meningkatkan kelengkungan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi CFD tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Berperan krusial pada pengendalian distorsi di Bab 11. Sumber: Totten (2006); SAE AMS 2759 / AMS 2750.</p>
  <h4>Kesalahan umum</h4><p>Menaruh beban padat langsung di depan semburan langsung impeler sehingga sisi depan dingin jauh lebih cepat daripada sisi belakang.</p>
  </details>

  <details>
  <summary><h3>D. Pirometri, keseragaman suhu (TUS), dan akurasi sensor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kendali pengukuran suhu di tungku austenisasi maupun penangas garam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kebutuhan survei keseragaman suhu (TUS) dan uji akurasi sistem (SAT) pada peralatan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan termokopel tipe K atau N berselubung tahan korosi garam nitrat-nitrit; penempatan sensor kontrol vs sensor batas lebih (over-temperature); acuan keseragaman suhu produksi (±5 °C atau lebih ketat untuk proses presisi sesuai praktik SAE AMS 2750/2759).</p>
  <h4>Definisi &amp; notasi</h4><p>TUS = Temperature Uniformity Survey; SAT = System Accuracy Test; ΔT_zone = rentang suhu maksimum–minimum zona kerja (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendali suhu: (1) kalibrasi termokopel kontrol secara berkala terhadap standar tertelusur; (2) lakukan SAT sesuai frekuensi jadwal mutu; (3) laksanakan TUS di dalam ruang tungku dan pemetaan multipoint di penangas garam saat komisioning atau pasca-perbaikan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor penangas garam terbaca 310 °C tetapi sebenarnya mengalami drift +12 °C (suhu asli 322 °C), kekerasan bainit pegas dapat turun 2–3 HRC di luar spesifikasi. Latihan: buat daftar tiga lokasi penempatan titik ukur pemetaan suhu pada tangki garam panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas seluruh kelas instrumen AMS 2750H secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 ke audit mutu di Bab 18. Sumber: Totten (2006); SAE AMS 2759 / AMS 2750.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu termokopel tua di dinding tangki tanpa pernah memverifikasi suhu aktual di tengah zona kerja keranjang.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan penangas: pembersihan lumpur dan pemisahan kontaminan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan penumpukan oksida, kerak, dan karbonat agar laju pendinginan tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang jadwal perawatan preventif pembuangan sludge dan pemeriksaan komposisi garam.</p>
  <h4>Poin bahasan</h4><p>Lumpur besi oksida (scale/sludge) mengendap di dasar tangki dan dapat mengganggu perpindahan panas serta merusak pompa; pembentukan nitrit/karbonat seiring usia operasi; sistem bak pengendap (settling zone) atau filter kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>m_sludge = massa endapan yang dikeluarkan per periode; ρ_salt = kerapatan garam cair (≈ 1,8–1,9 g/cm³ tergantung suhu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rutinitas pemeliharaan: (1) tiris/keruk sludge dari zona tenang dasar tangki secara periodik; (2) lakukan uji titik beku atau analisis kimia nitrat/nitrit secara berkala; (3) lakukan penambahan garam segar (make-up) untuk mengganti drag-out.</p>
  <h4>Contoh &amp; latihan</h4><p>Penangas yang menampung 20 cm lumpur oksida di dasar mengalami penurunan efisiensi pendingin dan lonjakan kekerasan tidak menentu karena partikel keras terikut ke permukaan benda tipis. Latihan: susun daftar periksa pemeliharaan mingguan penangas garam.</p>
  <h4>Batas Cakupan</h4><p>Aspek pembuangan limbah beracun/oksida garam dikupas terpisah pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mendasari keandalan operasi jangka panjang. Sumber: Totten (2006); SAE AMS 2759 / AMS 2750.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan level garam turun jauh akibat drag-out tanpa kompensasi, sehingga rasio massa garam:baja jatuh dan suhu melonjak setiap kali beban masuk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Baja Karbon dan Paduan Rendah yang Cocok untuk Austempering</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kelas baja yang ekonomis dan efektif diubah menjadi bainit seragam pada ketebalan industri.</p>
  <details>
  <summary><h3>A. Kriteria kemampuan keras dan kadar karbon ideal untuk austempering</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas bawah dan atas kadar karbon serta unsur paduan agar tidak terjadi perlit maupun martensit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan baja karbon sangat rendah (<0,40% C) umumnya kurang ideal dibanding 0,50–0,95% C untuk austempering baja tempa.</p>
  <h4>Poin bahasan</h4><p>Baja berkarbon 0,50–0,95% C mampu mencapai rentang 35–55 HRC dalam kondisi bainit bawah yang ulet; karbon terlalu rendah memicu hidung perlit sangat cepat dan kekerasan bainit rendah; paduan Cr/Mn/Mo memperbesar tebal penampang maksimum yang sanggup mengeras.</p>
  <h4>Definisi &amp; notasi</h4><p>t_max = ketebalan penampang maksimum yang bebas perlit saat dicelup garam (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyaringan baja kandidat: (1) cek apakah target kekerasan kerja 35–55 HRC; (2) periksa t_nose terhadap tebal komponen; (3) bila t_max baja karbon tidak mencukupi, naikkan ke baja paduan rendah (mis. 5160, 4140, atau 4150).</p>
  <h4>Contoh &amp; latihan</h4><p>Baja pegas karbon AISI 1060 hingga 1095 sangat cocok untuk komponen tipis (umumnya ≤ 4–5 mm), sedangkan baja AISI 4140/4340 memperluas aplikasi hingga penampang lebih tebal. Latihan: jelaskan mengapa baja karbon rendah AISI 1020 hampir tidak pernah diaustemper secara konvensional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan baja perkakas paduan tinggi (milik Buku 34 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembahasan kelas baja spesifik di Bab 8.B–D. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Memilih baja karbon polos tipis hanya dari harga per kilogram tanpa memverifikasi kemampuan kerasnya terhadap tebal komponen aktual.</p>
  </details>

  <details>
  <summary><h3>B. Baja karbon pegas: AISI 1050, 1060, 1070, dan 1095</h3></summary>
  <p><strong>Catatan:</strong> Mengulas keluarga baja karbon yang paling sering diaustemper untuk komponen tipis tahan kelelahan lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencocokkan masing-masing kelas baja karbon terhadap ketebalan aman dan rentang kekerasan bainit tipikal.</p>
  <h4>Poin bahasan</h4><p>Aplikasi klasik: klip pegas, ring penahan (retaining rings), bilah gergaji tipis, pengikat baja pegas; estimasi kekerasan bainit tipikal sekitar 42–52 HRC tergantung suhu penangas 260–350 °C; batas tebal efektif akibat t_nose cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 1050/1060/1070/1095 (kadar karbon nominal 0,50%, 0,60%, 0,70%, 0,95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan kelas: (1) gunakan 1050–1060 untuk klip/pegas dengan lenturan besar (prioritas keuletan); (2) gunakan 1070–1095 untuk komponen tipis yang menuntut kekuatan dan batas lelah lebih tinggi (dengan kontrol ketat agar bebas perlit dan martensit).</p>
  <h4>Contoh &amp; latihan</h4><p>Klip pengunci dari AISI 1060 (M_s Andrews ≈ 260,5 °C) tebal 1,5 mm diaustemper pada 315 °C mencapai 45–48 HRC dengan ketahanan terhadap tekuk ulang jauh melampaui quench-temper konvensional. Latihan: bandingkan risiko ekstrapolasi M_s pada 1095 dibanding 1060.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas baja pegas tahan karat presipitasi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 8.A dan dibandingkan dengan baja paduan rendah di Bab 8.C. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan AISI 1095 pada pelat setebal 10 mm lalu mengharapkan 100% bainit merata di inti tanpa penambahan paduan.</p>
  </details>

  <details>
  <summary><h3>C. Baja paduan rendah: AISI 4140, 4150, 4340, dan 5160</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran kromium, molibdenum, dan nikel dalam memperbesar ketebalan komponen yang dapat diaustemper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih baja paduan rendah ketika ketebalan komponen melebihi kapasitas baja karbon polos.</p>
  <h4>Poin bahasan</h4><p>AISI 5160 (Cr ~0,80%) populer untuk pegas daun/suspensi yang lebih tebal; AISI 4140/4150 (Cr-Mo) untuk poros, lengan, dan komponen otomotif; AISI 4340 (Ni-Cr-Mo) untuk penampang terbesar dengan ketangguhan puncak; perbedaan waktu tahan bainit yang lebih panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>DI = diameter ideal Grossmann (indikator kemampuan keras); t_h,alloy > t_h,carbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) verifikasi penampang efektif terhadap kemampuan keras; (2) perhitungkan bahwa unsur paduan (terutama Cr, Mo, Ni) memperpanjang waktu penyelesaian bainit di penangas sehingga waktu siklus naik; (3) sesuaikan kapasitas tangki atau jumlah keranjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja AISI 4140 (M_s ≈ 328,2 °C) dan AISI 4340 (M_s ≈ 302,7 °C) mampu menghasilkan struktur bainit seragam pada ketebalan yang jauh lebih besar dibanding 1060, namun membutuhkan penahanan isotermal lebih lama. Latihan: bandingkan trade-off harga material versus biaya waktu siklus penangas antara 5160 dan 4340.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas detail kimia baja maraging atau baja tahan karat duplex.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 8 ke bahasan keterbatasan ukuran di Bab 14. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Memilih baja paduan tinggi 4340 untuk austempering lalu menggunakan waktu tahan singkat milik 1060, sehingga transformasi belum selesai.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan suhu penangas terhadap kekerasan dan keuletan baja</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pola perubahan kekerasan bainit akibat variasi T_b pada kelas baja yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi arah perubahan kekerasan, kuat luluh, dan ketangguhan ketika suhu penangas digeser naik atau turun.</p>
  <h4>Poin bahasan</h4><p>Suhu T_b lebih rendah (mendekati M_s, 260–310 °C) menghasilkan lath bainit bawah yang lebih halus, kekerasan dan kuat tarik lebih tinggi; suhu T_b lebih tinggi (350–400 °C) menghasilkan bainit atas yang lebih lunak dan berisiko menurunkan ketangguhan impak pada baja tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Tren umum: T_b ↑ ⇒ HRC ↓ (dalam rezim bainit baja karbon/paduan rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi sifat mekanik: (1) tentukan rentang kekerasan target gambar; (2) lakukan kurva uji coba pada 3 suhu penangas (misal 290 °C, 320 °C, 350 °C); (3) pilih titik dengan keseimbangan optimal antara kekerasan, energi impak, dan durasi siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baja AISI 4140 atau 5160, menggeser penangas dari 315 °C ke 370 °C menurunkan kekerasan akhir secara terukur dan meningkatkan kelenturan pegas, tetapi juga menuntut evaluasi agar tidak masuk zona bainit atas yang kurang tangguh. Latihan: jelaskan mengapa suhu di atas 400 °C tidak selalu meningkatkan ketangguhan baja karbon.</p>
  <h4>Batas Cakupan</h4><p>Pola kekerasan spesifik bergantung pada komposisi heat aktual dan harus divalidasi uji sampel.</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur pengujian mutu di Bab 15. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu penangas secara sembarangan untuk memperpendek waktu siklus tanpa memeriksa apakah kekerasan jatuh di bawah batas bawah gambar.</p>
  </details>

  <details>
  <summary><h3>E. Matriks kompatibilitas baja yang kurang cocok untuk austempering</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kelas baja yang secara metalurgis atau ekonomis tidak ideal untuk austempering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menolak permintaan austempering yang keliru sebelum membuang waktu uji coba di lini produksi.</p>
  <h4>Poin bahasan</h4><p>Baja karbon rendah (≤ 0,30% C) tanpa paduan; baja berpaduan sangat tinggi yang waktu selesai bainitnya mencapai belasan jam atau hari; komponen yang menuntut kekerasan permukaan > 60 HRC.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria penolakan: t_h terlalu lama untuk ekonomi lini, gagal menghindari perlit, atau target kekerasan melampaui kapabilitas bainit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga pertanyaan penyaringan penolakan: (1) apakah t_nose terlalu singkat bagi tebal komponen?; (2) apakah t_h > 4 jam secara ekonomis tidak masuk akal dibanding martempering?; (3) apakah target kekerasan > 56–58 HRC?</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pelanggan meminta komponen tebal 50 mm dari AISI 1018 diaustemper hingga 48 HRC, permintaan tersebut secara metalurgis mustahil. Latihan: berikan alternatif proses (misal karburasi + martempering atau ganti material) untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas baja perkakas khusus (milik Buku 34 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengarahkan ke opsi baja martempering pada Bab 9. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengaustemper semua komponen pabrik tanpa memeriksa kurva TTT hanya karena lini garam sudah tersedia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Baja yang Cocok untuk Martempering dan Persyaratan Kemampuan Keras</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pemilihan baja untuk step quench di atas Ms yang kemudian berubah menjadi martensit temper berdistorsi rendah.</p>
  <details>
  <summary><h3>A. Syarat kemampuan keras minimum untuk pendinginan garam di atas Ms</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa baja martempering umumnya menuntut kemampuan keras lebih tinggi daripada celup air/minyak dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai apakah baja kandidat mampu melewati hidung perlit dalam media garam cair teragitasi di atas M_s.</p>
  <h4>Poin bahasan</h4><p>Pengurangan selisih suhu pendorong (T_γ − T_b) dibandingkan celup suhu ruang membuat laju pendinginan di inti lebih lambat; oleh karena itu baja paduan (Cr, Mn, Mo, Ni) lebih banyak dipakai dibanding baja karbon polos untuk martempering komponen sedang–besar.</p>
  <h4>Definisi &amp; notasi</h4><p>t_8/5,salt = waktu dingin inti dalam penangas garam dari 800 °C ke 500 °C (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kemampuan keras: (1) periksa diameter/tebal maksimum komponen; (2) cocokkan dengan data kekerasan inti katalog baja atau uji Jominy ekuivalen; (3) jika inti lunak (>10% perlit), pertimbangkan modified martempering (minyak panas lebih dingin) atau tingkatkan grade baja.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros berdiameter 35 mm berbahan AISI 4340 sangat sesuai untuk martempering garam cair 320 °C, sedangkan AISI 1045 berdiameter sama akan mengalami penurunan kekerasan inti drastis. Latihan: jelaskan batas dimensi martempering bagi baja AISI 4140 dibanding 4340.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode perhitungan kurva Jominy penuh.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan Bab 5 dan Bab 3.D. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Memindahkan proses celup air baja karbon polos AISI 1045 secara langsung ke martempering garam 330 °C tanpa mengevaluasi kurva CCT.</p>
  </details>

  <details>
  <summary><h3>B. Baja paduan konstruksi dan otomotif: AISI 4140, 4340, 5140, dan 8640</h3></summary>
  <p><strong>Catatan:</strong> Memetakan keluarga baja paduan menengah yang paling sukses untuk martempering poros, tuas, dan roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kelas baja paduan menengah berdasarkan ketebalan penampang dan kebutuhan ketangguhan.</p>
  <h4>Poin bahasan</h4><p>AISI 4140 (Cr-Mo) sebagai tulang punggung komponen presisi serbaguna; AISI 4340 (Ni-Cr-Mo) untuk penampang tebal dan beban impak tinggi; AISI 5140 dan 8640 untuk roda gigi dan komponen transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang karbon nominal 0,38–0,43% C; M_s sekitar 300–335 °C (dalam selubung validitas Andrews).</p>
  <h4>Rumus &amp; prosedur</h4><p>Seleksi berbasis penampang: (1) penampang kecil–sedang → 4140 atau 5140; (2) penampang besar atau rasio massa timpang → 4340; (3) tetapkan T_b sekitar M_s + 15–25 °C dan verifikasi waktu penyetaraan suhu t_eq.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk roda gigi spline AISI 4140 (M_s ≈ 328,2 °C), martempering di 345 °C diikuti pendinginan udara dan temper 540 °C menghasilkan kekerasan merata ~32–36 HRC dengan distorsi gigi jauh lebih rendah dari celup minyak dingin. Latihan: rancang T_b awal untuk komponen poros AISI 4340.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas baja tahan karat martensitik kelas 410/420 secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan material untuk studi kasus roda gigi di Bab 17. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu temper terlalu tinggi untuk menutupi kekerasan yang sebenarnya tidak seragam akibat perlit inti.</p>
  </details>

  <details>
  <summary><h3>C. Baja bantalan (AISI 52100) dan baja pegas karbon tinggi dalam martempering</h3></summary>
  <p><strong>Catatan:</strong> Meninjau aplikasi martempering untuk menekan perubahan bentuk cincin bantalan dan bilah tipis keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan pemakaian martempering/modified martempering pada AISI 52100 dan kendala suhu M_s rendah.</p>
  <h4>Poin bahasan</h4><p>Cincin bantalan AISI 52100 (≈ 1,00% C, 1,45% Cr) sangat sensitif terhadap retak dan ovalitas; austenisasi khas sekitar 840–860 °C meninggalkan karbida bulat halus; perhatian pada kandungan austenit sisa akibat M_s rendah dan batas ekstrapolasi Andrews.</p>
  <h4>Definisi &amp; notasi</h4><p>M_s aktual AISI 52100 bergantung pada suhu austenisasi (kadar karbon terlarut dalam austenit, umumnya dilaporkan ~200–250 °C pada austenisasi parsial dengan karbida sisa, bukan 85,9 °C hasil ekstrapolasi kasar matriks penuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontrol khusus 52100: (1) jaga suhu austenisasi akurat agar karbida tidak larut berlebihan (yang menurunkan M_s drastis dan memperbanyak austenit sisa); (2) gunakan penangas garam atau minyak panas 160–220 °C sesuai spesifikasi; (3) jadwalkan temper tepat setelah pendinginan udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Cincin luar bantalan berdinding tipis AISI 52100 yang dimartempering memiliki penyimpangan kebulatan (out-of-roundness) lebih kecil dibanding celup minyak konvensional, sehingga memangkas stok gerinda akhir. Latihan: jelaskan mengapa estimasi Andrews dengan C = 1,00% meleset jauh pada 52100 yang diaustenisasi 845 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas baja perkakas paduan tinggi (milik Buku 34 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peringatan validitas Andrews Bab 3.B ke praktik industri nyata. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan M_s hasil ekstrapolasi penuh C = 1,00% untuk mengatur suhu garam baja 52100, sehingga suhu penangas jauh melenceng.</p>
  </details>

  <details>
  <summary><h3>D. Komponen hasil karburasi (case-hardened) yang dimartempering</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan martempering untuk menurunkan distorsi lapisan kaya karbon pada roda gigi dan poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan tantangan dua nilai M_s berbeda antara kulit karburasi (~0,80% C) dan inti rendah karbon (~0,20% C).</p>
  <h4>Poin bahasan</h4><p>Kulit karburasi memiliki M_s rendah (~180–230 °C) sementara inti memiliki M_s tinggi (~380–420 °C); penangas garam/minyak panas sekitar 160–210 °C menyamakan suhu kulit tepat di atas atau dekat M_s kulit saat inti sudah mulai bertransformasi sebagian.</p>
  <h4>Definisi &amp; notasi</h4><p>M_s,case < M_s,core; ΔM_s dapat mencapai 150–200 °C pada baja AISI 8620/4320 karburasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip penyetelan: (1) tetapkan T_b berdasarkan keseimbangan distorsi kulit tanpa mengorbankan kekuatan inti; (2) jaga waktu tahan singkat agar karburasi permukaan tidak mengalami dekomposisi bainit berlebih jika target 60–62 HRC.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi bevel AISI 8620 pasca-karburasi kerap dicelup ke hot quench oil 150–170 °C (modified martempering) untuk menjaga toleransi profil gigi sebelum proses lapping. Latihan: jelaskan perbedaan arah tegangan sisa kulit antara martempering dan celup langsung komponen karburasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur atau kinetika karburasi (milik Buku 64 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi dengan jalur pengerasan permukaan dan Bab 11. Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menentukan suhu penangas martempering komponen karburasi hanya menggunakan kadar karbon inti tanpa memperhitungkan M_s lapisan kulit.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria pemilihan antara austempering dan martempering pada baja yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pohon keputusan praktis untuk baja yang dapat diproses melalui kedua jalur (misal AISI 4140 atau 5160).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengambil keputusan proses berbasis data untuk baja dual-capable.</p>
  <h4>Poin bahasan</h4><p>Jika target kekerasan 38–52 HRC dan keuletan/ketangguhan impak pada ketebalan tipis paling utama → pertimbangkan austempering (tanpa temper); jika target kekerasan > 54 HRC, penampang lebih tebal, atau waktu siklus lebih cepat pada paduan → pilih martempering + temper.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan berparameter: HRC_target, tebal efektif t, t_h,bainit, dan toleransi distorsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) periksa apakah kekerasan target berada dalam jendela bainit baja tersebut; (2) bandingkan total waktu di dalam penangas garam; (3) hitung total biaya operasi per kilogram termasuk langkah temper tambahan pada martempering.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja AISI 5160 tebal 6 mm dengan spesifikasi 48 HRC, austempering menghemat satu operasi temper dan memberi ketangguhan lentur unggul; sedangkan untuk baja 4140 diameter 40 mm dengan spesifikasi 34 HRC, martempering + temper lebih cepat dan lebih mudah dikendalikan. Latihan: pilih jalur untuk poros AISI 4340 Ø25 mm target 53 HRC.</p>
  <h4>Batas Cakupan</h4><p>Merangkum baja tempa/rol; kasus besi cor nodular (ADI) dikhususkan di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar langsung ke Bab 10 (ADI). Sumber: ASM Handbook Vol. 4D (2014); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Memutuskan metode hanya dari kebiasaan departemen tanpa membandingkan total waktu siklus dan tingkat scrap distorsi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Austempering Besi Cor Nodular (ADI) Menurut ASTM A897/A897M-22</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kelas, mikrostruktur ausferrite, dan kendali proses austempering khusus pada besi cor nodular (ADI).</p>
  <details>
  <summary><h3>A. Perbedaan mikrostruktur ausferrite pada ADI terhadap bainit baja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan matriks ferit asikular dan austenit karbon tinggi yang memberi ADI kekuatan tinggi sekaligus keuletan baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan struktur ausferrite bebas karbida masif dari bainit klasik pada baja karbon.</p>
  <h4>Poin bahasan</h4><p>Transformasi dua tahap pada besi cor nodular ber-Si tinggi (~2,4–2,8% Si): tahap I menghasilkan ferit asikular + austenit kaya karbon (ausferrite) yang diinginkan; penahanan terlalu lama memicu tahap II (dekomposisi menjadi ferit + karbida) yang menurunkan keuletan dan impak (ASTM A897/A897M-22).</p>
  <h4>Definisi &amp; notasi</h4><p>t_w = processing window (jendela waktu aman antara akhir tahap I dan awal tahap II pada penahanan isotermal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengendalian jendela proses: (1) pastikan kadar Si dan paduan pengontrol kemampuan keras (Ni, Cu, Mo) mencukupi; (2) hentikan penahanan isotermal di dalam jendela t_w sebelum tahap II dimulai; (3) verifikasi bebas perlit dan batas rendah martensit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komponen suspensi ADI, menembus batas tahap II selama penahanan berlebih menyebabkan penurunan drastis elongasi dan energi impak Charpy meskipun kekerasan mungkin tidak banyak berubah. Latihan: gambarkan perbedaan fase tahap I dan tahap II secara skematis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi peleburan dan proses nodularisasi (magnesium treatment) di foundry.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4 dan menjadi dasar bagi pembahasan kelas ASTM A897/A897M-22 di Bab 10.B. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4D (2014).</p>
  <h4>Kesalahan umum</h4><p>Menyebut ADI sebagai 'bainitic ductile iron' tanpa memahami bahwa keberadaan karbida bainitik justru harus dihindari dalam ausferrite ideal.</p>
  </details>

  <details>
  <summary><h3>B. Enam kelas ADI standar dan campuran pada ASTM A897/A897M-22</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan batas minimum kuat tarik, kuat luluh, elongasi, dan kekerasan informasional seluruh kelas ASTM A897/A897M-22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kelas ADI yang sesuai spesifikasi beban komponen dan memahami ketentuan satuan SI versus inch-pound.</p>
  <h4>Poin bahasan</h4><p>Tabel 1 (Grade 1–5): 900/650/09 (269–341 HBW), 1050/750/07 (302–375 HBW), 1200/850/04 (341–444 HBW), 1400/1100/02 (388–477 HBW), 1600/1300/01 (402–512 HBW). Tabel 2 (campuran): 750/500/11 (241–302 HBW). Catatan standar: kekerasan HBW bersifat informasional (tidak wajib) dan satuan SI vs inch-pound harus dipakai terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kelas SI [σ_u / σ_y / EL%], dengan σ_u dan σ_y dalam MPa serta EL dalam % pada panjang ukur 50 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi kelas: (1) tetapkan kombinasi minimum σ_y dan EL% dari perhitungan desain komponen; (2) cocokkan ke Tabel 1 atau Tabel 2 ASTM A897/A897M-22; (3) cantumkan klausul ketebalan penampang (>30 mm dapat menurunkan tarik dan elongasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi penggerak alat berat biasanya memakai Grade 1200/850/04 (min. 1200 MPa tarik, 850 MPa luluh, 4% elongasi) atau 1400/1100/02 untuk ketahanan aus permukaan tinggi. Latihan: bandingkan sifat minimum Grade 750/500/11 dengan Grade 900/650/09.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan edisi ASTM A897/A897M-22 (30 September 2022); cek pembaruan edisi bila dipakai untuk kontrak komersial baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.D dan Bab 10.A ke pengujian penerimaan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menolak lot ADI semata-mata berdasarkan angka HBW informasional padahal hasil uji tarik kupon memenuhi persyaratan minimum standar.</p>
  </details>

  <details>
  <summary><h3>C. Desain paduan (Ni, Cu, Mo) dan batas ketebalan coran ADI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan pemaduan agar inti coran bertebal > 12–30 mm lolos dari hidung perlit dalam garam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan pengaruh ketebalan penampang terhadap kebutuhan paduan austemperability.</p>
  <h4>Poin bahasan</h4><p>Saran Carbon Equivalent (CE) per Tabel X1.1 ASTM A897/A897M-22: 4,4–4,6 (0–13 mm) dan 4,3–4,6 (13–51 mm); degradasi kekuatan tarik dan elongasi dapat terjadi pada ketebalan di atas 30 mm (1,2 in.) bila kemampuan keras kurang; larangan perbaikan las (welding repair) pada ADI menurut standar.</p>
  <h4>Definisi &amp; notasi</h4><p>CE = Carbon Equivalent; t_sec = tebal penampang coran kritis (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penerimaan coran sebelum austempering: (1) pastikan mutu nodularity grafit memenuhi syarat tanpa porositas/terak; (2) verifikasi paduan Ni/Cu/Mo terhadap ketebalan t_sec; (3) pastikan tidak ada perbaikan las tersembunyi pada coran.</p>
  <h4>Contoh &amp; latihan</h4><p>Coran braket suspensi setebal 35 mm membutuhkan penambahan Ni-Cu-Mo agar tidak terbentuk perlit di tengah dinding saat dicelup ke garam 360 °C. Latihan: jelaskan mengapa perbaikan las dilarang pada coran ADI sesuai ASTM A897/A897M-22.</p>
  <h4>Batas Cakupan</h4><p>Rincian takaran elemen paduan ditentukan bersama antara foundry, heat treater, dan pembeli.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke keterbatasan penampang pada Bab 14. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4D (2014).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengaustemper besi cor nodular tanpa paduan pada ketebalan 40 mm sehingga inti berubah menjadi perlit lunak.</p>
  </details>

  <details>
  <summary><h3>D. Jendela suhu austenisasi dan penangas garam untuk tiap kelas ADI</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan antara suhu austempering dan kelas mekanik ADI yang dihasilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih arah penyetelan suhu penangas garam untuk bergeser antara kelas ulet (Grade 1) dan kelas keras-aus (Grade 5).</p>
  <h4>Poin bahasan</h4><p>Austenisasi interkritis atau penuh umumnya sekitar 840–930 °C (tergantung apakah Grade campuran 750/500/11 atau standar 900–1600 MPa); penangas austempering tinggi (~360–400 °C) menghasilkan kelas lebih ulet/tinggi elongasi (Grade 1–2); suhu lebih rendah (~235–315 °C) menghasilkan kekuatan dan kekerasan tinggi (Grade 4–5).</p>
  <h4>Definisi &amp; notasi</h4><p>T_γ,ADI = suhu austenisasi ADI (°C); T_b,ADI = suhu penangas garam austempering ADI (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyesuaian parameter: (1) pastikan atmosfer austenisasi netral atau terkendali karbon bila komponen sudah dimesin pra-perlakuan panas (sesuai ketentuan ASTM A897/A897M-22); (2) jaga waktu tahan berada di dalam jendela proses t_w; (3) pantau konsistensi nodul grafit dan batas martensit sisa pada Grade 4–5.</p>
  <h4>Contoh &amp; latihan</h4><p>Grade 1600/1300/01 umumnya diproses pada suhu penangas rendah (~240–275 °C) dengan sedikit penambahan air terkendali agar laju pendinginan tajam, dan sejumlah kecil martensit diizinkan atas kesepakatan sesuai klausul 5.4 ASTM A897/A897M-22. Latihan: tentukan arah perubahan T_b untuk berpindah dari Grade 2 ke Grade 1.</p>
  <h4>Batas Cakupan</h4><p>Resep tepat waktu dan suhu wajib divalidasi dengan kupon uji tiap foundry.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.B dan menjadi masukan bagi studi kasus komponen otomotif di Bab 17. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4D (2014).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu austempering hingga melampaui batas wajar dengan harapan mempersingkat siklus, padahal mempercepat tahap II atau menimbulkan perlit.</p>
  </details>

  <details>
  <summary><h3>E. Pemesinan pra-austempering vs pasca-austempering pada ADI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan memotong biaya pahat dengan memproses mesin sebelum austempering karena pertumbuhan dimensi yang dapat diprediksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun urutan operasi manufaktur coran ADI agar beban pemesinan akhir minimal.</p>
  <h4>Poin bahasan</h4><p>Sifat kerja pengerasan (work hardening) austenit sisa pada ADI yang membuat pemesinan pasca-austempering jauh lebih sulit pada Grade 3–5; praktik pemesinan pra-perlakuan panas diikuti perlindungan atmosfer agar tidak terjadi dekarburisasi/karburisasi dan kompensasi pertumbuhan linier.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔL/L = persentase pertumbuhan dimensi tipikal ADI akibat transformasi ausferrite (wajib dikompensasi dari uji lot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi urutan kerja: (1) lakukan pemesinan fitur utama saat kondisi as-cast/feritik-perlitik; (2) sisakan kelonggaran gerinda kecil hanya pada permukaan referensi ultra-presisi; (3) gunakan atmosfer terkendali saat austenisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk roda gigi ADI Grade 1200/850/04, memotong gigi sebelum austempering lalu finishing gerinda ringan memangkas waktu pemesinan drastis dibanding memotong gigi pasca-austempering. Latihan: identifikasi fitur komponen yang tetap memerlukan finishing akhir setelah keluar dari penangas garam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter kecepatan potong atau jenis insert karbida secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menghubungkan langsung ke strategi dimensi Bab 11. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4D (2014).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan baja/coran ADI Grade 5 yang sudah jadi keras untuk operasi pengeboran lubang dalam yang seharusnya dikerjakan sebelum austempering.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pengendalian Distorsi pada Komponen Tipis, Panjang, dan Bergeometri Rumit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode praktis fixturing, orientasi celup, dan penghilangan tegangan awal untuk menekan perubahan bentuk.</p>
  <details>
  <summary><h3>A. Penghilangan tegangan awal (stress relieving) sebelum perlakuan panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tegangan sisa dari rolling, stamping, atau pemesinan ikut terlepas tidak merata saat pemanasan austenisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan komponen presisi memerlukan tahap stress relieving pra-austenisasi.</p>
  <h4>Poin bahasan</h4><p>Tegangan sisa pemesinan/pembentukan dingin mendorong pelengkungan begitu kekuatan luluh baja turun saat dipanaskan; rekomendasi suhu stress relieving baja karbon/paduan rendah umumnya 550–700 °C (di bawah Ac_1, ASM Handbook) diikuti pendinginan lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>T_SR = suhu pelepas tegangan (550–700 °C); σ_res,init = tegangan sisa awal pra-perlakuan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan: (1) periksa apakah komponen tipis telah melalui pemesinan berat satu sisi atau cold stamping tajam; (2) jadwalkan stress relieving pada 550–650 °C sebelum pemesinan akhir presisi dan sebelum martempering/austempering; (3) ukur kerataan sebelum masuk tungku austenisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat baja AISI 4140 yang digiling tipis satu sisi kerap melengkung saat dipanaskan ke 850 °C meski dicelup martempering paling halus sekalipun. Menambahkan stress relief 600 °C sebelum finish machining menurunkan distorsi akhir secara signifikan. Latihan: jelaskan bedanya distorsi pemanasan versus distorsi quenching.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus annealing penuh atau normalizing (milik Buku 63 (Material dan Metalurgi)).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.D ke langkah penataan rak di Bab 11.B. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan penangas garam atas semua pelengkungan padahal penyebab utama adalah tegangan sisa stamping atau pemesinan satu sisi yang belum dilepas.</p>
  </details>

  <details>
  <summary><h3>B. Orientasi pencelupan dan tata letak rak/keranjang beban</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan arah masuknya komponen ke garam cair dan jarak bebas antar-benda untuk pendinginan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan orientasi masuk paling aman bagi poros panjang, pelat tipis, dan cincin.</p>
  <h4>Poin bahasan</h4><p>Prinsip orientasi sumbu panjang masuk vertikal/tegak lurus permukaan fluida agar dua sisi mendingin seragam; jarak celah antar-komponen minimal untuk mencegah kantong panas (hot spot); menghindari tumpukan datar saling menempel.</p>
  <h4>Definisi &amp; notasi</h4><p>d_gap = jarak bebas minimum antar-permukaan komponen pada rak (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan penataan: (1) gantung poros dan pelat tipis secara vertikal bila memungkinkan; (2) letakkan cincin/roda gigi sejajar bidang horizontal dengan penyangga tiga titik atau vertikal berjarak; (3) hindari menghalangi jalur aliran impeler garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros ramping Ø12 × 300 mm yang diletakkan mendatar di dasar keranjang kawat melengkung karena gravitasi saat austenisasi dan pendinginan tak simetris; menggantungnya vertikal di fixture menurunkan runout secara drastis. Latihan: gambar sketsa tata letak aman untuk 20 buah cakram tipis berdiameter 150 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan kekuatan mekanis struktur keranjang paduan tahan panas.</p>
  <h4>Keterkaitan</h4><p>Bekerja sinergi dengan desain agitasi Bab 7.C. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Melempar komponen tipis secara curah (bulk dump) ke dalam keranjang padat sehingga komponen bawah mendingin lambat dan bengkok.</p>
  </details>

  <details>
  <summary><h3>C. Fixturing, press quenching terbatas, dan mandrel penahan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan alat bantu mekanis penahan geometri digunakan selama pemanasan maupun pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kelayakan penggunaan fixture mekanis atau mandrel untuk komponen ultra-presisi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pelat penjepit datar untuk pelat tipis atau mandrel internal untuk cincin/roda gigi tipis; kompensasi ekspansi termal fixture (gunakan baja tahan panas yang tidak mengikat komponen); keseimbangan antara biaya fixture dan biaya gerinda.</p>
  <h4>Definisi &amp; notasi</h4><p>α_fixture ≈ α_part (menghindari tegangan jepit berlebih saat pemanasan/pendinginan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi fixture: (1) pastikan proses martempering bebas-fixture sudah diuji optimasinya terlebih dahulu; (2) bila masih gagal memenuhi toleransi, desain fixture ringan yang tetap meloloskan aliran garam ke seluruh permukaan kritis; (3) perhitungkan massa termal fixture dalam perhitungan rasio garam:baja.</p>
  <h4>Contoh &amp; latihan</h4><p>Cincin gigi berdiameter 250 mm dengan dinding 6 mm memerlukan mandrel penahan agar ovalitas pasca-martempering tetap <0,05 mm. Latihan: jelaskan risiko bila fixture terlalu masif sehingga menghalangi laju pendinginan di permukaan kontak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip penggunaan fixture ringan di penangas garam; mesin press-quench hidrolik khusus tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.B dan terhubung ke analisis biaya Bab 13. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Memakai pelat penjepit rapat tanpa lubang sirkulasi sehingga bagian tengah pelat tertutup dari garam cair dan berubah menjadi perlit lunak.</p>
  </details>

  <details>
  <summary><h3>D. Strategi kompensasi dimensi (pre-machining allowance)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keterulangan ukuran (repeatability) proses austempering dan martempering untuk meminimalkan stok gerinda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan kelonggaran dimensi pemesinan berdasarkan data pertumbuhan rata-rata lot produksi.</p>
  <h4>Poin bahasan</h4><p>Keunggulan utama austempering/martempering dibanding celup minyak konvensional bukan hanya distorsi lebih kecil, melainkan sebaran distorsi (variasi) jauh lebih sempit sehingga dapat dikompensasi saat pemesinan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>C_p / C_pk = indeks kapabilitas proses dimensi pasca-perlakuan panas; ΔD_mean = pergeseran diameter rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kompensasi: (1) proses batch uji 30 komponen dengan parameter beku; (2) ukur dimensi sebelum dan sesudah pada titik yang sama; (3) hitung rata-rata ΔD_mean dan standar deviasi; (4) geser nominal pemesinan pra-perlakuan panas sebesar −ΔD_mean bila variasi sudah kecil dan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batch uji 30 roda gigi martempering menunjukkan diameter lubang konsisten tumbuh +0,035 ± 0,006 mm, perencana proses dapat memperkecil diameter pra-celup sebesar 0,035 mm dan memangkas jam gerinda akhir. Latihan: tentukan apakah kompensasi layak bila ΔD = +0,035 ± 0,040 mm.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan pencatatan mutu konsisten lintas batch heat baja.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 ke pengendalian statistik mutu di Bab 18. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengubah ukuran pemesinan awal berdasarkan pengukuran satu komponen sampel tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Manajemen pemanasan bertahap (preheating) pada komponen bersekat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan distorsi awal akibat gradien suhu selama fase pemanasan menuju austenisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang tahap preheating sebelum komponen dimasukkan ke tungku austenisasi suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Jika komponen tebal-tipis langsung masuk ke 850 °C, bagian tipis memuai jauh lebih cepat daripada inti tebal sehingga terjadi deformasi plastis panas sebelum celup dimulai; preheating pada 400–600 °C meratakan suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>T_pre = suhu pemanasan awal (°C); t_pre = waktu tahan penyetaraan suhu pemanasan awal (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis preheating: (1) terapkan minimal satu tahap preheating (500–600 °C) untuk komponen presisi atau ber-R_t > 3; (2) pastikan komponen benar-benar kering dan bebas pelumas/air sebelum masuk garam austenisasi suhu tinggi; (3) naikkan ke T_γ setelah suhu merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan presisi baja paduan dan bilah lebar tipis menunjukkan penurunan kelengkungan signifikan saat dipanaskan bertahap di 550 °C sebelum masuk zona 845 °C. Latihan: identifikasi dua bahaya keselamatan jika komponen lembap langsung dicelup ke tungku garam suhu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Detail pemanasan bertahap baja perkakas khusus dirujuk ke Buku 34 (Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan melengkapi persiapan menuju Bab 12 (retak celup). Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan pengendalian distorsi hanya pada tahap celup turun sementara membiarkan kejutan termal ekstrem saat pemanasan naik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pencegahan Retak Celup dan Pengelolaan Tegangan Sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pencegahan retak seketika, retak tunda, serta evaluasi tegangan sisa pada kedua proses.</p>
  <details>
  <summary><h3>A. Mekanisme penghapusan puncak tegangan saat step quench</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan evolusi tegangan permukaan–inti antara celup langsung, martempering, dan austempering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan fisik penurunan kejadian retak celup pada komponen bergeometri tajam.</p>
  <h4>Poin bahasan</h4><p>Pada celup langsung, tegangan termal dan transformasi bertumpuk serentak di suhu rendah; pada martempering, tegangan termal diselesaikan terlebih dahulu saat komponen masih berupa austenit ulet di atas M_s; pada austempering, ekspansi volume transformasi bainit berlangsung isotermal dan lebih bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_total = σ_thermal + σ_transformation (superposisi tegangan transien).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis penurunan risiko retak: (1) pisahkan komponen dengan sejarah retak celup tinggi; (2) audit apakah retak muncul di zona perubahan ketebalan atau sudut tajam; (3) bandingkan waktu lintasan suhu terhadap M_s saat beralih ke penangas garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi berlubang kecil yang mengalami tingkat reject retak >5% pada celup minyak dingin turun drastis mendekati nol setelah dialihkan ke martempering garam cair di atas M_s diikuti temper segera. Latihan: jelaskan mengapa austenit masih mampu menahan tegangan termal dengan risiko retak rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin nol retak apabila terdapat cacat material awal seperti lipatan tempa (seams) atau inklusi berat.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 2.E dan menyiapkan langkah inspeksi Bab 12.D. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa martempering mampu memperbaiki komponen yang sudah memiliki retak mikro bawaan dari pemesinan atau bahan baku.</p>
  </details>

  <details>
  <summary><h3>B. Pencegahan retak tunda (delayed cracking) pada martempering</h3></summary>
  <p><strong>Catatan:</strong> Mengelola risiko komponen patah atau retak beberapa jam setelah pendinginan udara selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan batas waktu aman penundaan temper dan penanganan suhu ruang pasca-martempering.</p>
  <h4>Poin bahasan</h4><p>Martensit segar menyimpan tegangan mikro tinggi dan rentan terhadap embrittlement ringan atau retak tunda, terutama pada baja karbon >0,50% C atau komponen berlekuk tajam; pendinginan hingga hand-warm (~50 °C) wajib segera disusul temper.</p>
  <h4>Definisi &amp; notasi</h4><p>t_max,delay = jeda maksimum yang diizinkan sebelum komponen masuk tungku temper (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian: (1) pasang label stempel waktu ketika keranjang keluar dari tahap pendinginan udara; (2) tetapkan batas keras t_max,delay di SOP (mis. <1–2 jam untuk baja karbon tinggi/rawan retak); (3) jangan menumpuk beban berat di atas komponen belum ditemper.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen pegas/pisau AISI 1070 hasil martempering yang dibiarkan semalaman menunggu shift pagi sering retak memanjang tanpa beban luar. Latihan: susun prosedur kontingensi jika tungku temper tiba-tiba mengalami gangguan saat beban martempering sedang dingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena penggetasan hidrogen akibat electroplating pasca-perlakuan panas secara detail.</p>
  <h4>Keterkaitan</h4><p>Menguatkan aturan Bab 5.E. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan komponen dingin melewati akhir pekan sebelum ditemper karena menganggap 'sudah aman karena dimartempering'.</p>
  </details>

  <details>
  <summary><h3>C. Desain ulang geometri ramah perlakuan panas (heat-treat-friendly design)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan perancang mekanik dengan keberhasilan perlakuan panas tanpa retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengusulkan modifikasi geometri minor yang langsung menurunkan faktor konsentrasi tegangan K_t.</p>
  <h4>Poin bahasan</h4><p>Penambahan radius fillet yang memadai pada bahu poros dan alur pasak; menghindari lubang melintang yang terlalu dekat dengan tepi luar; menyeimbangkan distribusi massa (lubang pengurang beban simetris); chamfer pada tepi tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>K_t = faktor konsentrasi tegangan akibat diskontinuitas geometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjauan desain bersama (DFM review): (1) identifikasi semua sudut tajam r < 0,5 mm; (2) cari pertemuan bagian sangat tipis dan sangat tebal (R_t > 3); (3) ajukan modifikasi radius atau alur pelepas tegangan (relief groove) kepada tim desain sebelum proses dijalankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbesar radius akar alur pasak poros dari 0,1 mm menjadi 0,8 mm menurunkan faktor konsentrasi tegangan lokal secara signifikan dan meningkatkan margin aman dari retak celup maupun retak lelah. Latihan: sebutkan tiga aturan geometri ramah-quench untuk komponen pelat berlubang.</p>
  <h4>Batas Cakupan</h4><p>Perubahan geometri wajib tetap lolos persyaratan fungsional dan rakitan gambar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1.B dan mendukung kolaborasi tim desain-manufaktur. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mendesain komponen dengan dinding tajam tanpa radius lalu membebankan seluruh tanggung jawab pencegahan retak kepada operator tungku.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi retak pasca-proses dengan uji tak merusak (NDT)</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode deteksi retak permukaan yang cepat dan akurat untuk komponen berisiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan inspeksi MPI (partikel magnetik) atau LPI (penetrant cair) wajib diterapkan.</p>
  <h4>Poin bahasan</h4><p>Retak celup sering berupa garis rambut tipis berwarna gelap (jika terjadi saat panas/oksidasi) yang sulit terlihat mata telanjang; uji MPI untuk baja feromagnetik (paling cepat dan peka untuk retak permukaan/sub-permukaan dangkal); LPI untuk verifikasi tambahan; inspeksi 100% pada fase awal validasi proses baru.</p>
  <h4>Definisi &amp; notasi</h4><p>MPI = Magnetic Particle Inspection; LPI = Liquid Penetrant Inspection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur NDT pasca-proses: (1) pastikan permukaan komponen sudah bebas kerak garam dan bersih setelah bilas; (2) lakukan inspeksi visual awal diikuti MPI basah fluoresen untuk komponen kritis keselamatan; (3) lakukan demagnetisasi setelah MPI selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros kemudi otomotif hasil martempering diinspeksi MPI 100% sebelum masuk tahap gerinda akhir untuk mencegah lolosnya retak mikro ke jalur perakitan. Latihan: bandingkan keunggulan MPI dibanding LPI untuk batch produksi 1.000 poros baja per hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan panduan sertifikasi personel NDT (seperti ISO 9712 atau SNT-TC-1A).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian destruktif dan kekerasan di Bab 15. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Melakukan inspeksi visual hanya sebelum pencucian garam sehingga residu menutupi retak rambut.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tegangan sisa tekan vs tarik pada permukaan komponen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak arah tegangan sisa akhir terhadap umur lelah komponen yang beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan secara kualitatif apakah profil tegangan sisa permukaan menguntungkan atau merugikan ketahanan lelah.</p>
  <h4>Poin bahasan</h4><p>Tegangan sisa tarik di permukaan mempercepat propagasi retak kelelahan; tegangan sisa tekan meningkatkan batas lelah; pengaruh pengerasan tambahan seperti shot peening pada pegas hasil austempering/martempering.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_res > 0 (tarik); σ_res < 0 (tekan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi akhir: (1) pastikan tidak ada dekarburisasi permukaan (yang melemahkan kulit dan menurunkan tegangan tekan efektif); (2) pertimbangkan shot peening pasca-perlakuan panas untuk pegas yang menuntut umur lelah tertinggi; (3) verifikasi profil tegangan dengan difraksi sinar-X (XRD) bila diperlukan untuk komponen kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi austempering dan shot peening pada pegas daun AISI 5160 memberikan lonjakan umur kelelahan lentur jauh di atas komponen tanpa shot peening. Latihan: jelaskan efek lapisan dekarburisasi tipis 0,1 mm terhadap umur lelah komponen pegas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengukuran XRD secara instrumen detail.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menghubungkan ke performa industri Bab 13. Sumber: Krauss (2015); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cek kedalaman dekarburisasi padahal permukaan yang kehilangan karbon kehilangan kekuatan dan tegangan sisa tekan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan Kinerja Mekanik dan Ekonomi dengan Quench Konvensional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara objektif keunggulan teknis, penghematan biaya total, dan kondisi kapan quench konvensional tetap menang.</p>
  <details>
  <summary><h3>A. Matriks perbandingan mekanik: austempering, martempering, dan quench-temper</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan keuletan, impak, kekerasan, dan distorsi dalam satu kerangka evaluatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun argumen berbasis data teknis saat mengusulkan konversi proses dari minyak ke garam.</p>
  <h4>Poin bahasan</h4><p>Pada kekerasan sama (sekitar 40–52 HRC), baja austempering umumnya memiliki elongasi, reduksi penampang, dan ketangguhan impak lebih tinggi dibanding quench-temper konvensional (ASM Handbook Vol. 4A/4D); martempering menghasilkan sifat mekanik setara quench-temper pada kekerasan tinggi namun dengan distorsi dan retak jauh lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembanding: HRC, σ_u, EL%, CVN (J), tingkat distorsi, dan risiko retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara menyusun matriks perbandingan: (1) pastikan perbandingan dilakukan pada tingkat kekerasan yang SETARA (mis. sama-sama 48 HRC); (2) gunakan data sampel dari batch baja yang sama; (3) catat pula tingkat penolakan (scrap rate) dan waktu rework.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada klip baja karbon pegas, austempering dan quench-temper pada 48 HRC menunjukkan perilaku berbeda dalam uji tekuk hingga patah, di mana austempering mampu melengkung lebih jauh sebelum patah. Latihan: buat tabel perbandingan lima baris untuk ketiga proses pada baja AISI 4140.</p>
  <h4>Batas Cakupan</h4><p>Angka pasti sifat mekanik selalu bergantung pada heat baja, tebal, dan suhu uji.</p>
  <h4>Keterkaitan</h4><p>Memperkuat justifikasi pemilihan awal di Bab 1.C. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan keuletan austempering 45 HRC dengan quench-temper 58 HRC sehingga kesimpulan menjadi bias.</p>
  </details>

  <details>
  <summary><h3>B. Analisis total biaya kepemilikan (Total Cost of Ownership) per komponen</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan biaya tersembunyi seperti gerinda korektif, pelurusan, dan scrap ke dalam hitungan ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung apakah biaya penangas garam dan pencucian terbayar oleh penghematan pasca-perlakuan panas.</p>
  <h4>Poin bahasan</h4><p>Komponen biaya langsung: energi pemanas/pendingin, konsumsi garam drag-out, air bilas & pengolahan limbah, biaya pemeliharaan tangki. Komponen penghematan: penghilangan operasi temper (pada austempering), pengurangan stok gerinda, penghapusan pelurusan manual, dan penurunan scrap retak.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO_part = C_HT + C_wash + C_waste + C_grind + C_straighten + C_scrap (satuan mata uang/unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis finansial: (1) kumpulkan biaya perlakuan panas saja (C_HT); (2) tambahkan biaya proses hilir yang berubah akibat distorsi (C_grind, C_straighten, C_scrap); (3) hitung titik impas volume produksi jika diperlukan investasi tangki garam baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi skematis, celup minyak dengan C_HT = Rp5.000, C_straighten + C_grind = Rp8.000, dan C_scrap = Rp2.000 menghasilkan TCO = Rp15.000/unit, sedangkan martempering garam dengan C_HT + C_wash + C_waste = Rp8.500, C_grind = Rp2.500, dan C_scrap = Rp200 (tanpa pelurusan) menghasilkan TCO = Rp11.200/unit (hemat Rp3.800/unit atau 25,3%). Latihan: susun lembar perhitungan sederhana untuk membandingkan celup minyak (scrap 4%) vs martempering (scrap 0,3%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan perhitungan depresiasi pajak lokal yang berubah antar-perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengambilan keputusan manajerial lintas divisi. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Menilai keekonomian austempering/martempering hanya dari tarif per kilogram perlakuan panas tanpa menghitung penghematan gerinda dan scrap.</p>
  </details>

  <details>
  <summary><h3>C. Konsumsi energi dan efisiensi siklus termal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kebutuhan daya antara austempering satu tahap terhadap quench + temper dua tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan faktor-faktor yang menentukan efisiensi energi lini penangas garam.</p>
  <h4>Poin bahasan</h4><p>Austempering meniadakan pemanasan ulang tungku temper terpisah (menjadi salah satu rute paling singkat dan hemat energi untuk 35–55 HRC per ASM Handbook Vol. 4A, 2013); kerugian energi akibat radiasi permukaan penangas terbuka yang harus ditutup saat idle.</p>
  <h4>Definisi &amp; notasi</h4><p>SEC = Specific Energy Consumption (kWh/kg produk).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara menekan SEC: (1) pasang penutup insulasi pada permukaan garam selama jam istirahat/idle; (2) optimalkan jadwal produksi batch agar tangki tetap pada beban termal tinggi tanpa sering mendingin-panas; (3) manfaatkan panas buang penukar kalor pendingin bila ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjaga penangas garam terbuka pada 320 °C selama shift malam kosong membuang energi listrik signifikan; penggunaan penutup berinsulasi menurunkan kehilangan panas permukaan secara drastis. Latihan: bandingkan jumlah tahapan pemanasan ulang antara austempering dan quench-temper konvensional.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kWh aktual bergantung pada ukuran tangki dan efisiensi insulasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 7.B mengenai kapasitas pemanas/pendingin.</p>
  <h4>Kesalahan umum</h4><p>Mematikan dan membekukan penangas garam setiap akhir hari untuk 'menghemat listrik' yang justru memperpanjang waktu leleh ulang dan berisiko merusak tangki akibat ekspansi garam saat mencair.</p>
  </details>

  <details>
  <summary><h3>D. Kapan quench konvensional tetap menjadi pilihan terbaik?</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas rekayasa dengan memetakan batas di mana garam cair tidak ekonomis atau tidak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi skenario di mana celup air, polimer, atau minyak dingin lebih rasional.</p>
  <h4>Poin bahasan</h4><p>Komponen bergeometri sederhana/simetris dengan toleransi lebar yang tetap di-machining ulang; komponen sangat masif sehingga tidak muat atau gagal menghindari hidung perlit di garam cair; baja karbon sangat rendah yang memerlukan pendinginan air agresif; produksi sangat kecil yang tak menutupi biaya perawatan garam.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria rasional: toleransi longgar, penampang > batas mampu keras garam, atau volume rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik cepat: tanyakan (1) apakah distorsi dan retak benar-benar menjadi masalah pada celup minyak?; (2) apakah penghematan hilir lebih besar dari biaya pengelolaan garam & limbah?; (3) jika tidak, pertahankan celup konvensional.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut konstruksi besar atau balok kasar baja karbon rendah yang akan dibubut penuh setelah perlakuan panas lebih efisien diproses dengan celup minyak/polimer daripada penangas garam. Latihan: berikan dua contoh komponen yang sebaiknya TIDAK dialihkan ke austempering.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan bahwa setiap metode memiliki domain optimum masing-masing.</p>
  <h4>Keterkaitan</h4><p>Mengimbangi fokus Bab 1–12 agar pemilihan proses tetap objektif. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan seluruh komponen pabrik dipindahkan ke jalur garam cair tanpa memisahkan komponen kritis dan non-kritis.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi dampak lingkungan dan jejak limbah (garam vs uap minyak)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan profil risiko limbah cair nitrat-nitrit terhadap kabut asap, risiko kebakaran, dan oli bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan beban kepatuhan lingkungan antara kedua teknologi sebelum membeli lini baru.</p>
  <h4>Poin bahasan</h4><p>Risiko penangas minyak: kabut oli (oil mist), kebakaran kolam besar, limbah oli bekas; risiko penangas garam: air bilas yang mengandung nitrat/nitrit terlarut yang memerlukan pengolahan sebelum dibuang; opsi sistem penguapan-kondensasi air bilas tertutup (closed-loop) untuk menghemat garam.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero liquid discharge (ZLD) sebagai konsep pemulihan garam bilas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lingkungan: (1) petakan kebutuhan ventilasi lokal untuk kedua media; (2) hitung biaya pengolahan air limbah nitrat/nitrit tahunan; (3) bandingkan dengan premi asuransi kebakaran dan pengelolaan limbah oli bekas.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini austempering modern dengan sistem bilas bertingkat (counter-flow rinse) meminimalkan volume air limbah dan memungkinkan garam pekat dikembalikan ke penangas. Latihan: identifikasi satu risiko utama masing-masing pada media garam dan media minyak.</p>
  <h4>Batas Cakupan</h4><p>Standar baku mutu air limbah mengikuti regulasi lingkungan setempat (di Indonesia merujuk ketentuan KLHK).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar ke detail keterbatasan di Bab 14 serta K3 di Bab 16. Sumber: ASM Handbook Vol. 4A (2013); Dossett (2024).</p>
  <h4>Kesalahan umum</h4><p>Menganggap garam cair sepenuhnya bebas limbah padahal air bilas mengandung ion nitrat/nitrit yang tidak boleh dibuang langsung ke saluran umum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Keterbatasan Proses: Ukuran Penampang, Waktu Siklus, dan Kapasitas Penangas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan batas fisik dan operasional agar proses tidak dipaksakan pada kondisi yang memicu kegagalan inti atau hambatan produksi.</p>
  <details>
  <summary><h3>A. Batas ukuran penampang efektif terhadap hidung perlit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketebalan berlebih menyebabkan inti komponen berubah menjadi perlit lunak di penangas garam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi batas tebal praktis untuk baja karbon polos dan baja paduan rendah.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal baja yang terbatas membuat laju pendinginan di tengah benda tebal ditentukan oleh difusi panas internal (bilangan Biot), bukan hanya kecepatan agitasi garam; baja karbon polos umumnya terbatas pada tebal sangat tipis (<4–5 mm) untuk austempering penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Bi = h · L_c / k (bilangan Biot); L_c = panjang karakteristik = Volume / Luas Permukaan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek batas ukuran: (1) hitung L_c komponen; (2) periksa diagram CCT/TTT untuk memastikan t_8/5 di inti < t_nose; (3) jika gagal, opsi perbaikannya adalah mengganti ke baja paduan lebih mampu keras, menambah sedikit air pada garam (suhu rendah), atau beralih ke martempering/modified martempering.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat baja karbon AISI 1060 tebal t = 10 mm (aproksimasi pelat luas tak hingga), panjang karakteristiknya L_c ≈ t/2 = 5 mm = 0,005 m; pelat ini akan membentuk perlit di bagian tengah meski permukaan luar tampak bainit, beralih ke baja paduan rendah seperti 5160 atau 4140 memulihkan keseragaman mikrostruktur. Latihan: hitung nilai L_c untuk pelat tebal 6 mm lebar 100 mm panjang 200 mm.</p>
  <h4>Batas Cakupan</h4><p>Batas tebal numerik pasti harus diuji pada sampel aktual karena bergantung komposisi heat dan agitasi tangki.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3.D dan Bab 8.C. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mempercepat pendinginan inti komponen sangat tebal hanya dengan mengganti pompa impeler lebih besar, padahal hambatan utama sudah berada di dalam baja itu sendiri.</p>
  </details>

  <details>
  <summary><h3>B. Hambatan waktu tekan (holding time) panjang pada baja paduan dan ADI</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsekuensi throughput ketika waktu tahan mencapai 1–3 jam di dalam penangas garam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas tangki yang diperlukan untuk mempertahankan target produksi jam-an.</p>
  <h4>Poin bahasan</h4><p>Baja paduan (Cr, Mo, Ni) dan ADI membutuhkan waktu penahanan isotermal jauh lebih panjang dibanding baja karbon tipis; kebutuhan jumlah keranjang bersamaan di dalam tangki (Work in Process / WIP); dampak terhadap biaya investasi garam dan ruang lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>M_WIP = Q_prod · (t_h / 60) (massa komponen yang harus berada di dalam penangas secara bersamaan, kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan ukuran penangas: (1) tentukan target Q_prod (kg/jam) dan t_h (menit); (2) hitung M_WIP; (3) kalikan M_WIP dengan faktor rasio garam:baja minimum agar suhu tetap stabil saat pemasukan berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lini produksi harus memproses 200 kg/jam komponen dengan t_h = 90 menit (1,5 jam), maka M_WIP di dalam penangas mencapai 300 kg. Jika digunakan rasio garam:baja 20:1, dibutuhkan kapasitas tangki garam setidaknya 6.000 kg. Latihan: hitung M_WIP jika waktu tahan dipersingkat menjadi 30 menit.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup ruang kosong untuk agitator, sekat, dan pemanas celup di dalam tangki.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.C dan Bab 10.D ke perencanaan kapasitas Bab 7. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Membeli tangki garam ukuran kecil hanya berdasarkan berat satu keranjang tanpa menghitung berapa keranjang yang menumpuk selama t_h 2 jam.</p>
  </details>

  <details>
  <summary><h3>C. Degradasi sifat akibat penahanan terlalu lama atau terlalu singkat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan efek melesetnya waktu tahan baik di sisi kurang maupun lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan cacat metalurgis akibat under-holding versus over-holding.</p>
  <h4>Poin bahasan</h4><p>Under-holding (austempering): sisa austenit tak stabil berubah jadi martensit getas saat dingin ke ruang; over-holding (ADI): masuk tahap II yang membentuk karbida dan menurunkan elongasi/impak; over-holding (martempering): sebagian austenit berubah menjadi bainit sehingga kekerasan akhir turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator batas: f_M,fresh (fraksi martensit segar), f_carbide (tahap II ADI), f_B (bainit tak diinginkan pada martempering).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis cepat pasca-uji: (1) cek apakah kekerasan jauh di atas target dan rapuh → curigai under-holding pada austempering; (2) cek apakah elongasi anjlok padahal kekerasan normal pada ADI → curigai over-holding tahap II; (3) cek apakah kekerasan martempering rendah meski temper normal → curigai over-holding menjadi bainit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada austempering baja AISI 1060, menghentikan proses setelah 3 menit menghasilkan campuran bainit + martensit segar yang sangat keras namun patah saat ditekuk. Latihan: buat matriks 3×2 membandingkan dampak under-holding vs over-holding pada austempering baja, ADI, dan martempering.</p>
  <h4>Batas Cakupan</h4><p>Validasi akhir selalu memerlukan pemeriksaan metalografi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.C, Bab 5.B, dan Bab 10.A ke inspeksi Bab 15. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa 'menahan lebih lama sedikit selalu lebih aman' untuk semua proses, padahal pada martempering dan ADI hal itu merusak sifat mekanik.</p>
  </details>

  <details>
  <summary><h3>D. Keterbatasan geometri rongga dalam dan kantong uap/udara</h3></summary>
  <p><strong>Catatan:</strong> Menangani komponen dengan lubang buta dalam atau ruang tertutup yang menghalangi sirkulasi garam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang orientasi atau lubang ventilasi agar garam cair benar-benar menyentuh seluruh permukaan dalam.</p>
  <h4>Poin bahasan</h4><p>Udara yang terjebak di lubang buta (air pocket) berfungsi sebagai isolator termal sehingga area tersebut gagal mengeras; garam kental yang membeku di celah sempit sangat sulit dibersihkan saat pencucian akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Fitur rawan: blind holes, narrow slots (<2 mm), tabung panjang tertutup satu sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan mitigasi: (1) miringkan komponen saat masuk agar gelembung udara keluar otomatis; (2) gunakan arah aliran bilas bertekanan untuk mengeluarkan residu garam dari alur sempit; (3) jika terlalu sempit untuk dibersihkan, pertimbangkan penutup sementara (masking) atau proses alternatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Cangkir logam baja berdinding tipis yang dicelup terbalik memerangkap udara di bagian dasar sehingga kekerasan dasar jauh lebih lunak daripada dinding samping. Latihan: usulkan sudut pencelupan yang aman bagi komponen berbentuk huruf L.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain masking elektrokimia.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.B dan Bab 4.D. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan residu garam terperangkap di dalam lubang ulir komponen lalu langsung merakit baut yang kemudian mengalami korosi macet di lapangan.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan kompatibilitas permukaan dan kontaminasi silang lini</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan benda apa yang tidak boleh masuk ke penangas garam nitrat-nitrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencegah kecelakaan kimia maupun cacat permukaan akibat kontaminasi sebelum masuk garam.</p>
  <h4>Poin bahasan</h4><p>Larangan kontaminasi sianida, grafit berlebih, minyak celup, serbuk kayu, atau serpihan logam aktif (seperti magnesium/aluminium) ke dalam garam nitrat-nitrit yang bersifat oksidator kuat; konsekuensi korosi atau pembakaran hebat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori kontaminan terlarang: bahan organik terbakar, garam sianida, logam reaktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontrol gerbang masuk: (1) pisahkan jalur keranjang antara tungku minyak/sianida dan tungku garam nitrat-nitrit; (2) terapkan degreasing/pencucian kering sebelum pemanasan jika komponen berminyak; (3) lakukan pelatihan pekerja untuk tidak menjatuhkan kain/sarung tangan ke tangki garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen yang baru saja dipindahkan dari bak celup sianida jika masuk ke garam nitrat-nitrit panas dapat memicu reaksi eksotermik berbahaya. Latihan: sebutkan tiga sumber kontaminan harian di bengkel yang paling sering terbawa keranjang.</p>
  <h4>Batas Cakupan</h4><p>Prosedur tanggap darurat kimia dirinci lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan menghubungkan langsung ke keselamatan Bab 16. Sumber: ASM Handbook Vol. 4A (2013); Totten (2006).</p>
  <h4>Kesalahan umum</h4><p>Memakai keranjang logam yang sama bergantian antara tungku sianida dan penangas nitrat-nitrit tanpa pencucian menyeluruh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengujian Mutu Mikrostruktur, Kekerasan, dan Uji Impak Pasca-Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan protokol verifikasi laboratorium untuk membuktikan keberhasilan transformasi bainit, ausferrite, atau martensit temper.</p>
  <details>
  <summary><h3>A. Pengujian kekerasan Rockwell, Brinell, dan profil melintang</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode uji kekerasan sesuai tebal komponen dan jenis material (baja tipis vs coran ADI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan skala uji kekerasan yang tepat dan menafsirkan keseragaman dari permukaan hingga inti.</p>
  <h4>Poin bahasan</h4><p>Rockwell C (HRC) untuk baja sedang–tebal keras; Rockwell superficial (HR15N/HR30N) atau Vickers mikro (HV) untuk pegas/pelat sangat tipis agar tidak menembus ketebalan minimum sampel; Brinell (HBW) informasional untuk ADI menurut ASTM A897/A897M-22.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat ketebalan minimum uji indentasi: tebal spesimen ≥ 10× kedalaman jejak indentor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian: (1) hilangkan lapisan oksida/dekarburisasi tipis sebelum mengukur atau lakukan potong melintang; (2) ambil minimal tiga titik pengukuran per sampel representatif; (3) pada komponen tebal, ukur profil kekerasan dari permukaan hingga inti untuk memastikan tidak ada inti lunak perlit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat pegas AISI 1060 tebal 1,0 mm terlalu tipis untuk beban HRC 150 kgf karena akan menimbulkan efek landasan (anvil effect); gunakan HR30N atau HV1 pada penampang melintang. Latihan: tentukan skala kekerasan tepat untuk poros martempering Ø25 mm target 52 HRC vs pegas 0,8 mm.</p>
  <h4>Batas Cakupan</h4><p>Acuan standar uji spesifik mengikuti ASTM E18 (Rockwell), ASTM E10 (Brinell), atau ASTM E384 (mikroindentasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap verifikasi hasil Bab 4, 5, dan 10. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji HRC langsung di atas lapisan dekarburisasi atau permukaan yang masih melengkung tanpa perataan dudukan.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan metalografi: membedakan bainit, perlit, martensit, dan ausferrite</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan identifikasi fasa di bawah mikroskop optik dengan pengetsaan Nital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menginterpretasikan foto mikrostruktur untuk memverifikasi ketuntasan transformasi.</p>
  <h4>Poin bahasan</h4><p>Preparasi standar: pemotongan basah (mencegah temper lokal), mounting, pengamplasan halus, pemolesan, dan etsa Nital 2–4%; identifikasi visual: nodul perlit gelap di batas butir (gagal hindari hidung perlit), jarum/lath bainit bawah, martensit segar terang/akikular, dan ausferrite ADI bebas karbida masif.</p>
  <h4>Definisi &amp; notasi</h4><p>f_P = fraksi perlit (%); f_B = fraksi bainit (%); f_M = fraksi martensit segar (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi mikrostruktur: (1) periksa tepi permukaan (cek dekarburisasi dan oksidasi batas butir); (2) periksa inti komponen (cek perlit sebagai tanda pendinginan kurang cepat); (3) hitung estimasi fraksi fasa menggunakan grid titik atau perangkat lunak analisis citra pada perbesaran 400–500×.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pegas AISI 1060, munculnya bercak gelap halus perlit di inti menandakan laju dingin garam kurang cepat atau waktu transfer molor, sedangkan area putih mengilap seperti kaca di antara jarum bainit menunjukkan martensit segar akibat t_h kurang. Latihan: buat daftar ciri visual tiga fasa utama setelah etsa Nital.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi austenit sisa presisi tinggi di bawah ~5% membutuhkan difraksi sinar-X (XRD), bukan sekadar mikroskop optik.</p>
  <h4>Keterkaitan</h4><p>Membantu memvalidasi waktu tahan t_h Bab 14.C. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Memotong sampel keras dengan cakram kering berkecepatan tinggi sehingga suhu panas memodifikasi mikrostruktur tepat di permukaan uji.</p>
  </details>

  <details>
  <summary><h3>C. Uji tarik dan uji impak Charpy pada kupon uji</h3></summary>
  <p><strong>Catatan:</strong> Menverifikasi kekuatan dan ketangguhan sesuai standar penerimaan komponen kritis dan ADI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan laporan uji tarik dan impak Charpy terhadap persyaratan minimum ASTM A897/A897M-22.</p>
  <h4>Poin bahasan</h4><p>Uji tarik (ASTM E8/E8M): kuat tarik σ_u, kuat luluh σ_y, dan elongasi EL%; uji impak Charpy V-notch atau unnotched (ASTM E23); penempatan kupon uji (test bar/keel block) harus diproses bersama batch produksi dalam penangas yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>CVN = energi serap patah (Joule); EL% = persen perpanjangan pada panjang ukur 50 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kupon: (1) pastikan kupon diambil dari heat dan lot perlakuan panas yang identik; (2) periksa permukaan patah (ductile dimple vs brittle cleavage); (3) catat suhu uji impak bila komponen beroperasi pada suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan uji kupon ADI Grade 1050/750/07 menunjukkan σ_u = 1120 MPa, σ_y = 810 MPa, EL = 8,5% → lolos spesifikasi; jika EL turun menjadi 4,2%, investigasi segera apakah terjadi penahanan terlalu lama (tahap II) atau nodularity buruk. Latihan: jelaskan mengapa kupon harus memiliki ketebalan setara bagian kritis coran.</p>
  <h4>Batas Cakupan</h4><p>Uji destruktif dilakukan pada sampel/kupon, bukan merusak produk jadi kecuali diminta audit khusus.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemenuhan ASTM A897/A897M-22 di Bab 10.B. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Menguji kupon tarik terpisah dari batch lain yang tidak mengalami panas austenisasi dan penangas garam yang sama.</p>
  </details>

  <details>
  <summary><h3>D. Uji tekuk/mandrel dan uji kelelahan praktis untuk komponen pegas</h3></summary>
  <p><strong>Catatan:</strong> Menilai keuletan lentur nyata komponen tipis hasil austempering yang tidak mudah diuji tarik standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji fungsional sederhana di bengkel untuk mendeteksi kerapuhan dini.</p>
  <h4>Poin bahasan</h4><p>Uji tekuk (bend test) hingga sudut tertentu atau sampai patah; uji perataan (flattening test) untuk cincin/klip; uji ketahanan patah di atas mandrel berjari-jari terukur sebagai pengganti cepat uji elongasi pada produksi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_bend = sudut tekuk minimum tanpa retak (°); R_m = radius mandrel uji (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji bengkel: (1) ambil sampel acak dari awal, tengah, dan akhir shift; (2) jepit pada ragum/fixture mandrel standar dan tekuk dengan kecepatan stabil; (3) catat apakah komponen patah getas (< sudut minimum) atau lentur ulet.</p>
  <h4>Contoh &amp; latihan</h4><p>Klip pegas baja AISI 1060 yang diaustemper tepat lulus uji tekuk 90° tanpa retak, sementara batch yang mengalami under-holding (ada martensit segar) langsung patah pada sudut <30°. Latihan: susun kriteria lulus/gagal uji mandrel sederhana untuk satu lini klip.</p>
  <h4>Batas Cakupan</h4><p>Uji tekuk fungsional tidak menggantikan sertifikasi laboratorium saat diminta kontrak pelanggan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji kekerasan Bab 15.A bagi lini komponen tipis. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Memukul klip pegas dengan palu secara acak tanpa radius mandrel dan sudut ukur standar sehingga hasilnya tidak dapat direproduksi.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran distorsi dimensi dan pelacakan tren SPC</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data pengukuran kerataan, kebulatan, dan runout menjadi umpan balik kendali proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi pergeseran proses (drift) dari grafik tren distorsi sebelum menghasilkan barang reject.</p>
  <h4>Poin bahasan</h4><p>Pengukuran dial indicator, V-block, CMM, atau pin gauge pasca-cuci; pencatatan statistik rata-rata dan rentang (X-bar & R chart); korelasi antara kenaikan distorsi dengan ausnya fixture, pergeseran agitasi, atau perubahan MTC baja.</p>
  <h4>Definisi &amp; notasi</h4><p>TIR = Total Indicator Reading (runout total, mm); UCL/LCL = batas kendali atas/bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendali: (1) ukur sampel representatif tiap keranjang kritis; (2) plot TIR atau kerataan pada grafik kendali; (3) jika terlihat tren naik atau titik melampaui UCL, hentikan pengiriman dan audit kondisi rak, aliran impeler, dan suhu garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan bertahap ovalitas cincin bantalan hasil martempering dari 0,02 mm menjadi 0,06 mm dalam satu minggu mengarahkan teknisi untuk memeriksa bantalan impeler yang mulai aus dan menurunkan kecepatan aliran satu sisi. Latihan: sebutkan dua penyebab potensial lonjakan runout mendadak pada satu keranjang.</p>
  <h4>Batas Cakupan</h4><p>Teori statistik SPC mendalam berada di disiplin kendali mutu/industri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi bukti audit pada Bab 18. Sumber: ASTM A897/A897M-22 (2022); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur lulus/gagal (go/no-go) tanpa mencatat nilai numerik aktual sehingga kehilangan kemampuan deteksi dini drift proses.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Keselamatan Penangas Garam Cair, Penanganan Limbah, dan Lingkungan Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pencegahan kecelakaan khas penangas garam nitrat-nitrit cair dan kepatuhan pengelolaan residu lingkungan.</p>
  <details>
  <summary><h3>A. Bahaya letupan uap (steam explosion) dan larangan air bebas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko fatal masuknya kelembapan tersembunyi ke dalam garam cair ratusan derajat Celsius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan aturan kerja kering ketat di seluruh area sekitar penangas garam.</p>
  <h4>Poin bahasan</h4><p>Air yang terjebak di lubang buta, keranjang basah, atau garam higroskopis dingin yang masuk ke penangas panas mengembang seketika menjadi uap (ekspansi volume >1.600×) dan menyemburkan garam cair panas; larangan membawa botol air, minuman, atau perkakas lembap ke bibir tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan mutlak: nol air bebas, semua perkakas dan beban harus kering sempurna (preheated bila perlu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan: (1) keringkan semua keranjang, kait, dan alat penggaruk lumpur sebelum dicelup; (2) periksa komponen dari sisa pendingin pemesinan atau air bilas; (3) pasang papan peringatan larangan air bebas dan sediakan pemanas pengering alat di dekat tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Sepotong kait besi yang tertinggal di lantai lembap semalam lalu langsung dicelupkan ke penangas garam 330 °C dapat memicu semburan garam cair ke wajah operator. Latihan: jelaskan perbedaan risiko air bebas pada kait basah dibanding sistem dosing uap/air mikro terkendali di Bab 6.C.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen SDS/MSDS resmi pemasok garam atau pelatihan K3 berlisensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman media garam di Bab 6 dan peralatan di Bab 7. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kain pel basah untuk membersihkan percikan garam dingin di tepi bibir tangki yang sedang menyala panas.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur start-up aman dan pelelehan ulang garam padat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan tangki dan semburan tekanan akibat pemanasan garam yang sudah membeku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan pelelehan harus berlangsung perlahan dari bagian atas atau merata.</p>
  <h4>Poin bahasan</h4><p>Garam nitrat-nitrit memuai saat berubah dari padat menjadi cair; jika pemanasan terkonsentrasi di dasar sementara lapisan permukaan masih keras membeku, tekanan di bawah dapat meretakkan tangki atau menyemburkan garam cair; penggunaan elemen pemanas vertikal atau pencairan perlahan bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pemanasan awal terkendali (mengikuti petunjuk pabrikan tangki garam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan start-up setelah pembekuan: (1) periksa secara visual tidak ada retak pada pot garam maupun genangan air; (2) gunakan tongkat ventilasi/pemanas dari atas ke bawah jika disarankan pabrikan; (3) naikkan suhu secara bertahap dan jangan menyalakan agitator sebelum seluruh garam benar-benar cair dan melewati titik lebur.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyalakan impeler saat lapisan dasar garam sudah cair tetapi sebagian dinding masih padat mematahkan poros pengaduk dan memicu lonjakan arus motor. Latihan: susun daftar periksa 4 langkah sebelum menyalakan agitator penangas garam.</p>
  <h4>Batas Cakupan</h4><p>Selalu ikuti manual spesifik OEM tungku garam pabrik Anda.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan catatan efisiensi idle di Bab 13.C. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Memanaskan pot garam beku langsung pada daya 100% dari dasar tanpa mengendalikan ventilasi lelehan atas.</p>
  </details>

  <details>
  <summary><h3>C. Alat pelindung diri (APD) khusus area garam cair</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator terlindung dari luka bakar termal dan paparan debu/uap oksidator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan set APD wajib untuk operasi harian, penarikan lumpur, dan penambahan garam segar.</p>
  <h4>Poin bahasan</h4><p>Pelindung wajah penuh (face shield) di atas kacamata keselamatan tahan percikan; sarung tangan tahan panas berpenutup lengan panjang; jaket/apron tahan api dan percikan logam/garam panas; sepatu keselamatan kulit tertutup rapat tanpa tali longgar yang bisa menampung garam jatuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi APD: perlindungan wajah, tangan, tubuh, kaki, dan pernapasan (bila menangani serbuk garam kering).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan APD sebelum shift: (1) pastikan tidak ada kain sintetis mudah meleleh di bawah apron; (2) pastikan sarung tangan benar-benar kering dan bebas robekan; (3) pastikan lokasi eyewash station dan safety shower terdekat berfungsi dan tidak terhalang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika mengisi ulang garam kristal baru ke penangas cair, debu garam oksidator dan potensi percikan menuntut operator memakai face shield penuh, sarung tangan kering panjang, dan masker debu sesuai SDS. Latihan: sebutkan dua jenis pakaian kerja yang dilarang di sekitar penangas garam.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan APD resmi wajib disesuaikan dengan penilaian risiko K3 (JSA/HIRA) perusahaan.</p>
  <h4>Keterkaitan</h4><p>Melindungi operator saat menjalankan aktivitas Bab 7.E dan Bab 16.B. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan celana kerja masuk ke dalam sepatu boot sehingga percikan garam jatuh langsung ke dalam sepatu tanpa bisa segera dilepas.</p>
  </details>

  <details>
  <summary><h3>D. Bahaya kebakaran oksidator dan pemadaman darurat</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sifat garam nitrat-nitrit sebagai oksidator kuat yang memperhebat pembakaran bahan organik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih media pemadam yang benar dan menghindari tindakan pemadaman yang justru memperparah keadaan.</p>
  <h4>Poin bahasan</h4><p>Garam nitrat-nitrit tidak terbakar sendiri, tetapi melepas oksigen saat panas dan bereaksi hebat dengan minyak, kayu, kain, kertas, atau sianida; dilarang menggunakan pemadam air atau busa langsung ke atas kolam garam cair panas; sediakan pasir kering, abu soda, atau pemadam kelas sesuai SDS untuk membendung tumpahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi bahaya: Oksidator (GHS). Media terlarang pada kolam panas: air bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tanggap darurat tumpahan/api: (1) segera matikan sumber panas listrik/gas utama; (2) evakuasi personel non-darurat dari zona percikan; (3) isolasi sumber bahan bakar organik; (4) gunakan pasir kering atau pemadam sesuai prosedur darurat resmi lokasi untuk mengendalikan tumpahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyiram kobaran kain berminyak yang terjatuh di atas penangas garam panas dengan selang air akan memicu letupan uap massal yang menyebarkan garam terbakar ke seluruh ruang. Latihan: jelaskan alasan larangan menumpuk palet kayu atau kardus di dekat tangki garam.</p>
  <h4>Batas Cakupan</h4><p>Ikuti protokol tim tanggap darurat (ERT) dan aturan pemadam kebakaran setempat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi larangan kontaminasi di Bab 14.E. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan ember air di sebelah tangki garam dengan niat 'untuk jaga-jaga bila ada percikan api'.</p>
  </details>

  <details>
  <summary><h3>E. Pengelolaan air bilas, lumpur garam (sludge), dan kepatuhan lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menangani residu nitrat-nitrit dan oksida besi sesuai prinsip keselamatan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang prinsip pengumpulan, penampungan, dan pemulihan air bilas serta limbah lumpur.</p>
  <h4>Poin bahasan</h4><p>Air bilas mengandung ion nitrat/nitrit terlarut yang berpotensi menyebabkan eutrofikasi atau kontaminasi air tanah bila dibuang sembarangan; sistem pembilasan bertingkat (cascade/counter-flow) untuk meminimalkan volume limbah; pengumpulan lumpur garam padat dalam wadah kedap air berlabel dan diserahkan ke pengelola limbah berizin.</p>
  <h4>Definisi &amp; notasi</h4><p>Limbah utama: larutan bilas nitrat-nitrit, kerak/sludge dasar tangki, filter bekas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar limbah: (1) pisahkan aliran air bilas garam dari saluran drainase air hujan; (2) pantau kadar nitrit/nitrat dan pH secara berkala di instalasi pengolahan air limbah (IPAL); (3) simpan garam sisa dan lumpur di area tertutup kering berpelindung tumpahan sekunder (secondary containment).</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan tiga bak bilas berurutan secara berlawanan arah (counter-flow) memangkas volume air limbah yang harus diolah secara signifikan sambil memungkinkan air terkaya garam dikembalikan untuk menutup penguapan tangki. Latihan: jelaskan dua alasan sludge garam harus disimpan dalam drum tertutup kering.</p>
  <h4>Batas Cakupan</h4><p>Ambang batas baku mutu pembuangan mengikuti peraturan pemerintah nasional/daerah yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan memperkuat analisis lingkungan Bab 13.E. Sumber: Totten (2006); ASM Handbook Vol. 4A (2013).</p>
  <h4>Kesalahan umum</h4><p>Menguras bak bilas garam langsung ke selokan terbuka ketika hendak mengganti air pembersihan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri: Pegas Daun, Roda Gigi Presisi, dan Komponen Otomotif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh konsep teknis dari bab sebelumnya ke dalam lima studi kasus industri terstruktur.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Klip pengunci dan pegas pipih AISI 1060</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan austempering kontinu untuk komponen tipis bervolume tinggi yang rawan patah getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang spesifikasi awal austempering untuk komponen pegas tipis dari awal hingga uji tekuk.</p>
  <h4>Poin bahasan</h4><p>Profil: baja AISI 1060 (tebal 1,8 mm), target 45–48 HRC, volume 250 kg/jam, toleransi kerataan ketat; M_s Andrews = 260,5 °C; solusi: lini shaker-hearth kontinu, austenisasi 820 °C berpelindung atmosfer, transfer <2 detik ke garam nitrat-nitrit 315 °C (margin ~54,5 °C di atas M_s), tahan ~20 menit, bilas air panas counter-flow.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci: t = 1,8 mm, T_γ = 820 °C, T_b = 315 °C, t_h ≈ 20 menit, target 45–48 HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur verifikasi kasus: (1) cek tebal 1,8 mm lolos batas hidung perlit AISI 1060; (2) pastikan bebas martensit segar lewat uji mikrostruktur dan uji tekuk 90°; (3) dokumentasikan penghapusan tungku temper untuk penghematan energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil tipikal: kerataan tetap stabil, tingkat patah uji tekuk turun drastis dibanding jalur minyak + temper, serta waktu siklus lebih pendek. Latihan: modifikasi suhu T_b yang harus diuji jika target kekerasan digeser naik menjadi 49–52 HRC.</p>
  <h4>Batas Cakupan</h4><p>Parameter pasti (menit tahan dan suhu tepat) wajib dikalibrasi pada batch sampel tungku setempat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3.B, Bab 4, Bab 7.A, Bab 8.B, dan Bab 15.D. Sumber: ASM Handbook Vol. 4D (2014); ASTM A897/A897M-22 (2022); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan waktu transfer udara lebih dari 10 detik untuk pelat setipis 1,8 mm sehingga terbentuk lapisan ferit/perlit awal di tepi.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Pegas daun suspensi kendaraan dari AISI 5160</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan kemampuan keras dan keuletan lelah pada komponen lebih tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan pemilihan AISI 5160 dan opsi pengendalian kekerasan pada pegas berbeban dinamis.</p>
  <h4>Poin bahasan</h4><p>Profil: baja AISI 5160 (0,60% C, 0,88% Mn, 0,80% Cr, 0,25% Si; M_s Andrews ≈ 246,9 °C), tebal daun 8–10 mm; keunggulan Cr terhadap kemampuan keras untuk melewati hidung perlit; opsi austempering vs martempering + temper + shot peening; fokus bebas dekarburisasi permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci: T_b austempering ~300–330 °C atau martempering ~265–285 °C diikuti temper sesuai target ~44–49 HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rekayasa kasus: (1) periksa tebal maksimum daun terhadap kemampuan keras lot 5160; (2) jadwalkan kontrol atmosfer ketat saat austenisasi guna menjaga permukaan bebas dekarburisasi; (3) lakukan uji lelah lentur dan inspeksi kedalaman dekarburisasi pada sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk daun pegas tebal 9 mm, penggunaan baja karbon polos AISI 1060 gagal mengeras di inti, sementara AISI 5160 mampu menghasilkan kekerasan dan ketangguhan merata. Latihan: jelaskan efek penambahan shot peening setelah perlakuan panas pada umur lelah pegas daun.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain suspensi kendaraan atau geometri lengkung camber penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8.C, Bab 12.E, dan Bab 14.A. Sumber: ASM Handbook Vol. 4D (2014); ASTM A897/A897M-22 (2022); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Mendesain proses tanpa membatasi dekarburisasi sehingga permukaan pegas menjadi lunak dan cepat retak lelah di jalan.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Poros presisi berstep dari AISI 4140</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan martempering garam cair untuk menekan runout dan biaya gerinda akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun urutan proses martempering + temper untuk komponen poros berdiameter tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Profil: poros Ø25 mm / bos Ø42 mm dengan alur pasak, baja AISI 4140 (M_s Andrews ≈ 328,2 °C), spesifikasi 34–38 HRC, toleransi runout TIR ≤ 0,04 mm; solusi: gantungan vertikal, preheat 550 °C, austenisasi 850 °C, martempering garam 345 °C selama t_eq terverifikasi (~4–6 menit untuk Ø42 mm via termokopel dummy), pendinginan udara diam vertikal, lalu segera temper ~540–560 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci: M_s = 328,2 °C, T_b = 345 °C, TIR ≤ 0,04 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penghematan: (1) ukur TIR pasca-martempering dibanding batch celup minyak lama; (2) verifikasi kekerasan merata di zona bos Ø42 mm; (3) hitung pengurangan biaya pelurusan manual dan jam kerja gerinda.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan martempering vertikal di 345 °C dan radius alur pasak memadai, insiden retak di dasar alur pasak ditekan mendekati nol dan sebagian besar poros langsung memenuhi batas runout tanpa press straightening. Latihan: hitung risiko bila poros ditahan 45 menit di 345 °C.</p>
  <h4>Batas Cakupan</h4><p>Temperatur temper aktual disesuaikan dengan hasil kekerasan aktual lot MTC baja.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5, Bab 9.B, Bab 11.B, Bab 12.C, dan Bab 13.B. Sumber: ASM Handbook Vol. 4D (2014); ASTM A897/A897M-22 (2022); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan poros berstep secara horizontal di atas rak datar selama pemanasan dan pendinginan udara sehingga terjadi lentur gravitasi.</p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Roda gigi dan braket suspensi ADI Grade 1050/750/07</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh alur pengecoran hingga penerimaan ASTM A897/A897M-22 untuk komponen struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rencana pengendalian mutu end-to-end bagi komponen ADI.</p>
  <h4>Poin bahasan</h4><p>Profil: coran braket tebal 15–25 mm dengan pemesinan lubang baut pra-austempering; spesifikasi ASTM A897/A897M-22 Grade 1050/750/07 (min. 1050 MPa tarik, 750 MPa luluh, 7% elongasi; 302–375 HBW informasional); atmosfer austenisasi netral/terkendali karbon; garam nitrat-nitrit dengan jendela t_w tervalidasi; uji tarik dan mikrostruktur kupon.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci: tebal 15–25 mm, kupon ASTM E8/E8M, cek larangan las.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kasus: (1) audit visual dan nodularity coran masuk; (2) lindungi permukaan ulir/lubang yang sudah dimesin dari dekarburisasi; (3) uji kupon hasil satu keranjang untuk memastikan ausferrite bebas perlit dan tahap II; (4) arsipkan laporan uji bersama MTC.</p>
  <h4>Contoh &amp; latihan</h4><p>Peralihan komponen dari baja tempa las ke coran ADI Grade 1050/750/07 mampu mengurangi bobot dan menyederhanakan langkah manufaktur dengan kekuatan kelelahan yang bersaing. Latihan: tentukan dokumen bukti yang wajib disertakan saat menerima pengiriman lot ADI dari subkontraktor.</p>
  <h4>Batas Cakupan</h4><p>Resep paduan spesifik Ni-Cu-Mo dan suhu penangas dioptimalkan bersama foundry pembuat coran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 10.A–E dan Bab 15.C. Sumber: ASM Handbook Vol. 4D (2014); ASTM A897/A897M-22 (2022); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menerima lot ADI hanya dengan angka kekerasan Brinell di permukaan tanpa sertifikat uji tarik kupon dan verifikasi mikrostruktur.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Cincin bantalan tipis AISI 52100</h3></summary>
  <p><strong>Catatan:</strong> Menangani tantangan ovalitas ekstrem dan suhu M_s yang sensitif pada baja karbon tinggi berkrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan penyesuaian austenisasi dan media panas untuk menekan distorsi cincin berdinding tipis.</p>
  <h4>Poin bahasan</h4><p>Profil: cincin berdinding 5 mm Ø120 mm, baja AISI 52100 (~1,00% C, 1,45% Cr), target 59–62 HRC, batas ovalitas ketat; catatan: rumus Andrews tidak valid untuk C = 1,00% (ekstrapolasi kasar 85,9 °C tidak berlaku untuk austenisasi parsial 845 °C dengan karbida sisa); solusi: kontrol suhu austenisasi presisi 840–855 °C, modified martempering (minyak panas 160–180 °C atau garam suhu rendah sesuai validasi), pendinginan udara, temper segera 160–180 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci: dinding 5 mm, target 59–62 HRC, kontrol austenit sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan kendali mutu: (1) pantau keseragaman suhu austenisasi agar karbida bulat tidak larut berlebih; (2) gunakan mandrel ringan bila perlu untuk batas ovalitas ekstrem; (3) segera temper setelah dingin untuk mencegah retak tunda; (4) ukur kebulatan dan lakukan uji MPI sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan modified martempering pada cincin 52100 menurunkan variasi ovalitas dibanding celup minyak dingin sehingga mengurangi waktu gerinda dalam (ID grinding) dan menekan risiko retak tepi. Latihan: jelaskan mengapa menaikkan suhu austenisasi ke 900 °C justru memperburuk kestabilan dimensi cincin 52100.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlakuan kriogenik lanjutan atau baja perkakas khusus.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan peringatan Bab 3.B, Bab 9.C, Bab 11.C, dan Bab 12.B. Sumber: ASM Handbook Vol. 4D (2014); ASTM A897/A897M-22 (2022); Krauss (2015).</p>
  <h4>Kesalahan umum</h4><p>Menunda tempering hingga keesokan hari pada cincin tipis bertegangan tinggi hasil martempering.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Spesifikasi Proses, Standar SAE AMS 2759, dan Audit Mutu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh parameter teknis menjadi lembar kerja produksi, persyaratan standar, dan kerangka audit siap pakai. (Memuat 6 subbab A–F.)</p>
  <details>
  <summary><h3>A. Menyusun lembar routing dan spesifikasi gambar teknik lengkap</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perencana proses menuliskan instruksi yang tidak ambigu pada gambar dan perintah kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis spesifikasi perlakuan panas austempering dan martempering yang siap dieksekusi tanpa tebak-tebakan.</p>
  <h4>Poin bahasan</h4><p>Elemen wajib pada gambar/routing: nama proses jelas (Austempering / Martempering + Temper), standar acuan (mis. SAE AMS 2759 atau ASTM A897/A897M-22 + kelas), target kekerasan + skala uji + lokasi ukur, batas mikrostruktur/dekarburisasi, toleransi distorsi, dan persyaratan NDT bila kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh format spesifikasi: 'AUSTEMPER per [standar/WI], 45–48 HRC (atau HR30N ekuivalen), 100% bainit, bebas perlit & retak, dekarburisasi maks. 0,05 mm'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kelengkapan gambar: (1) pastikan tidak hanya menulis 'hardened' atau 'heat treat'; (2) cantumkan apakah pengukuran dilakukan sebelum atau sesudah gerinda; (3) cantumkan syarat pencucian residu garam dan pelapis anti-karat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menuliskan 'Martempering 50 HRC' tanpa menyebutkan kewajiban temper akhir atau batas tunda temper berpotensi memicu kesalahan di lantai pabrik. Latihan: perbaiki tiga kalimat spesifikasi gambar teknik yang terlalu kabur menjadi instruksi lengkap.</p>
  <h4>Batas Cakupan</h4><p>Format dokumen akhir disesuaikan dengan sistem manajemen mutu (QMS) perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh keluaran teknis Bab 1–17 ke dalam satu antarmuka rekayasa. Sumber: SAE AMS 2759; ASM Handbook Vol. 4A (2013); ASTM A897/A897M-22 (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan perintah kerja dengan catatan lisan tanpa spesifikasi tertulis skala kekerasan dan metode NDT.</p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan proses terhadap persyaratan umum SAE AMS 2759</h3></summary>
  <p><strong>Catatan:</strong> Memetakan titik kontrol utama standar industri kedirgantaraan/presisi untuk bagian baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi aspek verifikasi proses, peralatan, dan sertifikasi yang diatur dalam kerangka AMS 2759.</p>
  <h4>Poin bahasan</h4><p>Cakupan utama SAE AMS 2759: persyaratan umum peralatan, pirometri (merujuk AMS 2750), kontrol atmosfer/media celup, kualifikasi personel/vendor, penandaan batch, dan ketertelusuran sertifikasi hasil uji mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen rujukan: SAE AMS 2759 (persyaratan umum perlakuan panas bagian baja) dan SAE AMS 2750 (pirometri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek kepatuhan dasar: (1) verifikasi sertifikat kalibrasi TUS/SAT berlaku; (2) periksa rekaman suhu–waktu (chart recorder/data logger) untuk setiap batch; (3) pastikan sertifikat kimia baja (MTC) tertaut ke nomor lot perlakuan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pelanggan kedirgantaraan sering kali gagal bukan karena kekerasan salah, melainkan karena rekaman grafik suhu penangas garam tidak mencantumkan jam masuk-keluar atau tanda tangan verifikasi operator. Latihan: sebutkan empat dokumen bukti wajib dalam satu paket sertifikasi batch.</p>
  <h4>Batas Cakupan</h4><p>Tidak mereproduksi isi lengkap dokumen standar berhak cipta SAE AMS 2759.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.D dan Bab 7.D ke pelaksanaan audit mutu. Sumber: SAE AMS 2759; ASM Handbook Vol. 4A (2013); ASTM A897/A897M-22 (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan uji kekerasan akhir yang lulus dapat menggantikan ketiadaan rekaman pirometri atau kalibrasi tungku.</p>
  </details>

  <details>
  <summary><h3>C. Validasi proses baru (PPAP / First Article Inspection)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol uji awal sebelum produksi massal komponen austempering atau martempering dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rencana validasi batch pertama untuk membuktikan kestabilan kekerasan, mikrostruktur, dan distorsi.</p>
  <h4>Poin bahasan</h4><p>Tahapan FAI/PPAP: pembekuan parameter awal (T_γ, T_b, t_eq/t_h, tata letak rak, agitasi); pengolahan batch percobaan; inspeksi penuh dimensi pra/pasca, kekerasan permukaan–inti, metalografi, NDT retak, dan uji fungsional (mis. uji tekuk/tarik); dokumentasi Control Plan.</p>
  <h4>Definisi &amp; notasi</h4><p>FAI = First Article Inspection; Control Plan = dokumen kendali parameter kritis produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan validasi: (1) jalankan minimal satu beban penuh sesuai kapasitas produksi rencana (bukan hanya 1–2 sampel tunggal); (2) ambil sampel dari sudut terdingin, terpanas, dan tengah keranjang; (3) kunci parameter hanya setelah seluruh titik memenuhi spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguji 2 buah klip pegas di tengah keranjang berhasil lulus, tetapi saat produksi penuh 500 buah klip per keranjang, lonjakan suhu garam memicu perlit pada tumpukan bagian bawah. Validasi beban penuh sejak awal mencegah masalah tersebut. Latihan: tentukan minimal 5 titik pengambilan sampel pada keranjang batch kubik.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan ukuran sampel PPAP spesifik mengikuti panduan industri pelanggan (mis. AIAG otomotif).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 11.D dan Bab 15.E ke manajemen mutu massal. Sumber: SAE AMS 2759; ASM Handbook Vol. 4A (2013); ASTM A897/A897M-22 (2022).</p>
  <h4>Kesalahan umum</h4><p>Membekukan parameter proses produksi massal hanya dari hasil uji satu potong sampel di tungku laboratorium kecil.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa audit internal lini austempering dan martempering</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kerangka kerja audit berkala agar kualitas dan keselamatan tidak menurun seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melaksanakan audit internal cepat mencakup aspek termal, kimia garam, K3, dan pencatatan mutu.</p>
  <h4>Poin bahasan</h4><p>Lima pilar audit internal: (1) Pirometri & Kontrol Suhu (SAT/TUS, alarm batas lebih); (2) Kondisi Media (level garam, sludge, larangan kontaminasi, dosing air bila ada); (3) Alur Proses (waktu transfer, waktu tahan, bilas & tunda temper); (4) Pengujian Mutu (kalibrasi alat uji, arsip kupon/foto mikrostruktur); (5) Keselamatan & Lingkungan (APD, larangan air bebas, pembuangan air bilas & drum sludge).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor audit dikelompokkan menjadi Sesuai, Observasi Minor, dan Ketidaksesuaian Mayor (wajib CAPA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara menjalankan audit: (1) telusuri satu nomor batch produksi secara mundur (back-tracking) dari laporan pengiriman hingga MTC bahan baku; (2) amati langsung satu siklus pemindahan dan pencucian oleh operator; (3) terbitkan tindakan korektif (CAPA) dengan tenggat waktu jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat audit back-tracking menemukan penutup isolasi tangki rusak dan operator tidak lagi mencatat waktu tunggu sebelum temper, temuan langsung ditindaklanjuti sebelum timbul klaim retak tunda dari pelanggan. Latihan: susun 3 pertanyaan audit langsung untuk operator bilas akhir.</p>
  <h4>Batas Cakupan</h4><p>Audit ini adalah alat operasional internal dan bukan pengganti sertifikasi eksternal Nadcap atau ISO 9001.</p>
  <h4>Keterkaitan</h4><p>Merangkum aspek operasional Bab 7, 15, 16, dan 18.B. Sumber: SAE AMS 2759; ASM Handbook Vol. 4A (2013); ASTM A897/A897M-22 (2022).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan audit internal hanya di atas kertas di ruang rapat tanpa pernah turun mengamati kondisi aktual bibir penangas garam.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan ketidaksesuaian (NCR) dan keputusan disposisi produk</h3></summary>
  <p><strong>Catatan:</strong> Mengatur tindakan sistematis ketika batch gagal memenuhi kekerasan, mikrostruktur, atau batas distorsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah batch bermasalah dapat diproses ulang (re-heat treat), diluruskan, atau wajib dibuang (scrap).</p>
  <h4>Poin bahasan</h4><p>Prinsip keputusan disposisi: komponen retak celup wajib langsung SCRAP (tidak boleh dilas atau di-reheat); komponen terlalu lunak akibat perlit atau salah suhu dapat dievaluasi untuk re-austenisasi ulang (perhatikan batas dekarburisasi dan pertumbuhan butir, maksimal jumlah siklus reheat sesuai standar); komponen ADI yang salah proses memerlukan evaluasi ketat kupon dan kontrak ASTM A897/A897M-22.</p>
  <h4>Definisi &amp; notasi</h4><p>NCR = Non-Conformance Report; CAPA = Corrective and Preventive Action.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah NCR: (1) karantina fisik seluruh batch dan beri label tahan (HOLD); (2) lakukan uji akar masalah (metalografi + cek rekaman grafik suhu + cek MTC); (3) terbitkan keputusan disposisi tertulis oleh otoritas rekayasa/mutu; (4) terapkan tindakan pencegahan permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batch pegas AISI 1060 gagal uji tekuk dan mikrostruktur menunjukkan sedikit martensit segar akibat timer penangas meleset lebih pendek, batch masih dapat dievaluasi untuk austenisasi ulang terkendali setelah memastikan bebas retak. Latihan: jelaskan mengapa komponen dengan retak mikro tidak pernah boleh diselamatkan melalui proses re-austenisasi.</p>
  <h4>Batas Cakupan</h4><p>Keputusan re-heat treat untuk komponen kedirgantaraan/kritis wajib mendapat persetujuan tertulis pelanggan.</p>
  <h4>Keterkaitan</h4><p>Berperan sebagai jaring pengaman akhir bagi seluruh proses di Bab 18. Sumber: SAE AMS 2759; ASM Handbook Vol. 4A (2013); ASTM A897/A897M-22 (2022).</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengerjaan ulang (rework) diam-diam tanpa membuka NCR dan tanpa memeriksa apakah siklus ulang menambah dekarburisasi.</p>
  </details>

  <details>
  <summary><h3>F. Peta jalan implementasi konversi proses dan ringkasan pustaka rujukan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta langkah bertahap bagi bengkel/pabrik yang beralih dari celup minyak konvensional ke austempering atau martempering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang proyek percontohan konversi proses dari seleksi komponen hingga serah terima produksi stabil.</p>
  <h4>Poin bahasan</h4><p>Tahapan peta jalan: (1) seleksi 1–2 komponen bernilai tinggi dengan masalah distorsi/retak/biaya gerinda kronis; (2) verifikasi komposisi MTC dan estimasi M_s (perhatikan batas validitas rumus); (3) uji coba pada vendor heat treatment berpengalaman sebelum investasi CAPEX sendiri; (4) ukur penghematan TCO nyata (scrap, gerinda, waktu siklus); (5) standardisasi SOP, K3, IPAL, dan audit mutu saat masuk produksi rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan transisi: Seleksi → Analisis M_s & Standar → Uji Vendor/Pilot → Evaluasi TCO → Standarisasi Penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi pertama: bentuk tim lintas fungsi (desain, produksi, metalurgi, K3, mutu) yang mengulas seluruh persyaratan gambar dan potensi penghematan hilir sebelum menyetujui uji coba pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan uji coba pada satu keluarga poros presisi AISI 4140 melalui mitra jasa perlakuan panas terlebih dahulu memungkinkan pabrik membuktikan penurunan runout dan biaya gerinda sebelum menganggarkan investasi lini garam internal. Latihan: buat kerangka proposal singkat setengah halaman untuk proyek percontohan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Mengakhiri cakupan teknis Buku 67; topik lanjutan mengenai kinetika bainit teoretis dirujuk ke Buku 26 dan baja perkakas ke Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Bab 1 hingga Bab 18 serta menautkan seluruh referensi pada Daftar Pustaka Utama.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli lini penangas garam berkapasitas besar tanpa terlebih dahulu memvalidasi kebutuhan TCO, batas ukuran penampang, dan perizinan limbah.</p>
  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>ASM International.</strong> (2013). <em>ASM Handbook, Volume 4A: Steel Heat Treating Fundamentals and Processes</em>. Materials Park, OH: ASM International. ISBN 978-1-62708-011-8. DOI: <code>10.31399/asm.hb.v04a.9781627081658</code>. <a href="https://dl.asminternational.org/handbooks/edited-volume/7/Steel-Heat-Treating-Fundamentals-and-Processes">ASM Digital Library</a>.</li>
<li><strong>ASM International (Dossett, J. L., &amp; Totten, G. E., Eds.).</strong> (2014). <em>ASM Handbook, Volume 4D: Heat Treating of Irons and Steels</em>. Materials Park, OH: ASM International. ISBN elektronik 978-1-62708-168-9 (cetak 978-1-62708-066-8). DOI: <code>10.31399/asm.hb.v04d.9781627081689</code>. <a href="https://dl.asminternational.org/handbooks/edited-volume/9/Heat-Treating-of-Irons-and-Steels">ASM Digital Library</a>.</li>
<li><strong>ASTM International.</strong> (2022). <em>ASTM A897/A897M-22: Standard Specification for Austempered Ductile Iron Castings</em> (30 September 2022). West Conshohocken, PA: ASTM International. <a href="https://standards.iteh.ai/catalog/standards/astm/511c7280-55b7-4bd2-87ad-b6232a77dd59/astm-a897-a897m-22">Katalog iTeh Standards</a>.</li>
<li><strong>Andrews, K. W.</strong> (1965). Empirical formulae for the calculation of some transformation temperatures. <em>Journal of the Iron and Steel Institute</em>, 203, 721–727 (dengan perluasan suku Si dan Co oleh Kung &amp; Rayment, 1982). Ringkasan implementasi dan batas validitas tersedia pada <a href="https://www.phase-trans.msm.cam.ac.uk/map/steel/programs/ms-empirical2014.html">Phase Transformations Group, University of Cambridge</a> dan <a href="https://metallai.com/tools/critical-temperature-calculator.html">METALLAI Ac1/Ac3/Ms Calculator</a>.</li>
<li><strong>Dossett, J. L.</strong> (2024). Chapter 8: Heat Treatment of Carbon and Low-Alloy Steels (mencakup Stress Relieving, Normalizing, Austenitizing, Austempering, dan acuan SAE AMS 2759). <em>Practical Heat Treating</em>. ASM International. <a href="https://dl.asminternational.org/technical-books/monograph/141/chapter/2419459/Heat-Treatment-of-Carbon-and-Low-Alloy-Steels">ASM Digital Library</a>.</li>
<li><strong>Krauss, G.</strong> (2015). <em>Steels: Processing, Structure, and Performance</em> (2nd ed.). Materials Park, OH: ASM International. ISBN 978-1-62708-083-5. DOI: <code>10.31399/asm.tb.spsp2.9781627082655</code>.</li>
<li><strong>SAE International.</strong> <em>SAE AMS 2759: Heat Treatment of Steel Parts, General Requirements</em> (dan rujukan pirometri <em>SAE AMS 2750</em>). Warrendale, PA: SAE International. <a href="https://webstore.ansi.org/standards/sae/saeams2759e2008ams2759e">ANSI Webstore</a>.</li>
<li><strong>Totten, G. E. (Ed.).</strong> (2006). <em>Steel Heat Treatment Handbook</em> (2nd ed., Vol. 1: Metallurgy and Technologies; Vol. 2: Equipment and Process Design). Boca Raton, FL: CRC Press. ISBN 978-0-8493-8455-4.</li>
</ol>
