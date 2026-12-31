<h1>Generator Sinkron untuk Jaringan Distribusi 20 kV</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN · Cabang 03. Mesin Listrik, Motor, dan Transformator · Rumpun Mesin Sinkron dan Generator · Buku 14 (No. 107).</p>
<p><strong>Batas Cakupan:</strong> Generator distribusi (0,4–20 kV); antarmuka transformator penaik tegangan (step-up transformer); sinkronisasi dan operasi paralel pada tingkat distribusi; interkoneksi jaringan utilitas 20 kV; proteksi anti-islanding dan koordinasi relai interkoneksi. TIDAK membahas transmisi tegangan tinggi (dibahas pada Bidang 04 Kelistrikan, rumpun <em>Transmisi dan Distribusi</em>).</p>

<h2>Sumber Acuan Utama</h2>
<ul>
  <li>[S1] Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (Edisi ke-5). McGraw-Hill.</li>
  <li>[S2] Fitzgerald, A. E., Kingsley, C. Jr., &amp; Umans, S. D. (2003). <em>Electric Machinery</em> (Edisi ke-6, ISBN 0-07-112193-5). McGraw-Hill.</li>
  <li>[S3] IEEE Std 1547-2018. <em>IEEE Standard for Interconnection and Interoperability of Distributed Energy Resources with Associated Electric Power Systems Interfaces</em>. Institute of Electrical and Electronics Engineers.</li>
  <li>[S4] IEEE Std C37.95-2014. <em>IEEE Guide for Protective Relaying of Utility-Consumer Interconnections</em>. Institute of Electrical and Electronics Engineers.</li>
  <li>[S5] PUIL 2020 (SNI 0225) &amp; Aturan Jaringan Distribusi 20 kV (SPLN/PLN). Badan Standardisasi Nasional &amp; PT PLN (Persero).</li>
  <li>[S6] IEC 60034-1:2022 &amp; IEC 60909-0:2016. <em>Rotating electrical machines — Rating and performance; Short-circuit currents in three-phase AC systems</em>. International Electrotechnical Commission.</li>
</ul>

<h2>Daftar Bab Buku 14</h2>
<ul>
  <li>Bab 1: Peran Generator Sinkron dalam Sistem Distribusi 20 kV (5 subbab)</li>
  <li>Bab 2: Antarmuka Transformator Penaik Tegangan (Step-Up Transformer) (5 subbab)</li>
  <li>Bab 3: Rangkaian Ekuivalen dan Parameter Listrik Generator Distribusi (5 subbab)</li>
  <li>Bab 4: Diagram Kapabilitas P-Q Generator Distribusi (5 subbab)</li>
  <li>Bab 5: Sinkronisasi dan Paralleling pada Tingkat Distribusi (5 subbab)</li>
  <li>Bab 6: Operasi Paralel dan Pembagian Beban Aktif/Reaktif (6 subbab)</li>
  <li>Bab 7: Interkoneksi ke Jaringan Utilitas 20 kV (Grid Code & IEEE 1547) (5 subbab)</li>
  <li>Bab 8: Regulasi Tegangan PCC dan Pengendalian Daya Reaktif (5 subbab)</li>
  <li>Bab 9: Deteksi dan Proteksi Anti-Islanding (5 subbab)</li>
  <li>Bab 10: Analisis Hubung Singkat pada Sistem Distribusi dengan DG (5 subbab)</li>
  <li>Bab 11: Sistem Proteksi Generator Distribusi (ANSI 87G, 51V, 67, 59N) (5 subbab)</li>
  <li>Bab 12: Pentanahan Netral dan Proteksi Gangguan Tanah Sisi 0,4–20 kV (5 subbab)</li>
  <li>Bab 13: Pelepasan Beban (UFLS), Black Start, dan Pemulihan Sistem (5 subbab)</li>
  <li>Bab 14: Pengujian dan Komisioning Generator Distribusi 20 kV (6 subbab)</li>
  <li>Bab 15: Pemeliharaan Preventif dan Diagnostik Prediktif (5 subbab)</li>
  <li>Bab 16: Studi Kasus 1: PLTD 3×2 MVA Terhubung ke Penyulang 20 kV (5 subbab)</li>
  <li>Bab 17: Studi Kasus 2: PLTM 4,5 MW pada Penyulang Pedesaan Panjang (5 subbab)</li>
  <li>Bab 18: Studi Kasus 3: Kogenerasi Biogas/Biomassa di Pabrik Sawit (5 subbab)</li>
  <li>Bab 19: Spesifikasi Teknis, Standar, dan Manajemen Risiko (5 subbab)</li>
  <li>Bab 20: Integrasi Masa Depan: Mikrogrid, Baterai, dan Smart Distribution (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Peran Generator Sinkron dalam Sistem Distribusi 20 kV</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi pembangkit terdistribusi (PLTD, PLTM, PLTMG, biogas) yang terhubung ke penyulang 20 kV.</p>
  <details>
  <summary><h3>A. Arsitektur Pembangkit Terdistribusi (DG) 0,4–20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arsitektur pembangkit terdistribusi (dg) 0,4–20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topologi koneksi generator tegangan rendah dan menengah ke jaringan distribusi 20 kV.</p>
  <h4>Poin bahasan</h4><p>Unit di bawah 1 MVA umumnya membangkitkan 400 V lalu dinaikkan ke 20 kV melalui trafo step-up, sedangkan unit di atas 2 MVA dapat langsung 6,3–20 kV [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_gen tegangan terminal (kV), V_pcc tegangan Point of Common Coupling (kV), S_n daya semu (MVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus saluran nominal sisi 20 kV dihitung I_n = S_n × 1.000 / (√3 × 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Pembangkit PLTM 4,0 MVA yang dihubungkan ke penyulang 20 kV memiliki arus saluran nominal I_n = 4.000 ÷ (√3 × 20) = 115,5 A. Latihan: hitung arus nominal sisi 20 kV untuk PLTMG 6,5 MVA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas saluran transmisi 70–500 kV.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta dasar bagi Bab 2 (antarmuka trafo) dan Bab 7 (interkoneksi).</p>
  <h4>Kesalahan umum</h4><p>Menyambung generator 400 V langsung ke jaringan 20 kV tanpa verifikasi rugi dan rating trafo.</p>
  </details>
  <details>
  <summary><h3>B. Profil Beban Penyulang dan Aliran Daya Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis profil beban penyulang dan aliran daya dua arah pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perubahan profil tegangan penyulang radial saat pembangkit terdistribusi menyuntikkan daya aktif.</p>
  <h4>Poin bahasan</h4><p>Injeksi daya DG membalik arah aliran daya saat beban lokal rendah sehingga tegangan ujung penyulang meningkat [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_DG daya injeksi (MW), P_load beban lokal (MW), R, X impedansi penyulang (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV_pu ≈ (P_net × R + Q_net × X) / V² dengan P_net = P_DG − P_load.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyulang 20 kV (R = 2,2 Ω, X = 1,8 Ω) dengan P_net = +3,0 MW dan Q_net = 0 mengalami kenaikan tegangan ΔV ≈ 3×10⁶ × 2,2 ÷ 20.000² = 1,65%. Latihan: hitung ΔV bila P_net = +4,5 MW.</p>
  <h4>Batas Cakupan</h4><p>Model linier berlaku untuk perubahan tegangan di bawah 10%.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 8 (regulasi tegangan PCC).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan penyulang selalu turun sepanjang jarak dari gardu induk.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Tegangan Generator: 400 V, 6,3 kV, 11 kV, vs 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pemilihan tegangan generator: 400 v, 6,3 kv, 11 kv, vs 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi, biaya isolasi, dan ukuran arus antara generator LV dan MV.</p>
  <h4>Poin bahasan</h4><p>Tegangan generator yang lebih tinggi memangkas arus kabel hingga 50× dibanding 400 V sehingga kabel jauh lebih ringkas [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_LV, I_MV arus terminal (A), P_loss rugi kabel (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada daya sama, rasio arus I_400V / I_20kV = 20.000 / 400 = 50.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 1.200 kVA pada 400 V menarik 1.732 A, sedangkan pada 20 kV hanya 34,6 A. Latihan: hitung arus generator 2.500 kVA pada 6,3 kV vs 11 kV.</p>
  <h4>Batas Cakupan</h4><p>Biaya switchgear MV dan arrester tetap perlu diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan trafo step-up di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih generator 400 V untuk kapasitas 3 MW yang memicu arus di atas 4.300 A.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Penggerak Mula: Diesel, Gas, Mikrohidro, dan Biomassa</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis perbedaan penggerak mula: diesel, gas, mikrohidro, dan biomassa pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan karakteristik respons kecepatan dan inersia masing-masing penggerak mula distribusi.</p>
  <h4>Poin bahasan</h4><p>Mesin gas/diesel memiliki inersia kecil namun respons governor cepat, sedangkan hidro memiliki inersia lebih besar dan sensitivitas water hammer [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>H konstanta inersia (s), R_droop pengaturan droop (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_droop = (f_nl − f_fl) / f_n × 100%; umumnya disetel 3%–5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator PLTD dengan frekuensi tanpa beban 51,5 Hz dan beban penuh 49,5 Hz pada nominal 50 Hz memiliki droop R = (51,5−49,5) ÷ 50 × 100% = 4,0%. Latihan: hitung frekuensi beban penuh bila droop 5%.</p>
  <h4>Batas Cakupan</h4><p>Dinamika hidraulik pipa pesat dirujuk ke teknik mesin.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada kontrol daya aktif Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan droop 0% (isochronous) pada dua unit paralel di jaringan distribusi.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Kapasitas dan Persyaratan Interkoneksi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis klasifikasi kapasitas dan persyaratan interkoneksi dasar pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kategori kapasitas pembangkit kecil, menengah, dan besar menurut IEEE 1547 dan aturan utilitas.</p>
  <h4>Poin bahasan</h4><p>Semakin besar rasio kapasitas DG terhadap beban minimum penyulang, semakin ketat persyaratan proteksi dan komunikasi SCADA [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>k_penetrasi rasio penetrasi (%), P_DG (MW), P_min beban minimum penyulang (MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>k_penetrasi = (P_DG / P_min) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyulang dengan beban minimum 2,5 MW dan PLTM 1,8 MW memiliki rasio penetrasi 72,0%. Latihan: hitung rasio bila kapasitas DG naik menjadi 2,2 MW.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan izin operasi mengikuti regulasi ketenagalistrikan nasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar Bab 9 (anti-islanding).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi beban minimum penyulang saat mengevaluasi arus balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Antarmuka Transformator Penaik Tegangan (Step-Up Transformer)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan rating, grup vektor, impedansi, dan tap changer trafo penghubung generator ke bus 20 kV.</p>
  <details>
  <summary><h3>A. Pemilihan Rating kVA dan Margin Overload Transformator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pemilihan rating kva dan margin overload transformator pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas trafo step-up agar menampung rating kontinu generator ditambah beban bantu lokal.</p>
  <h4>Poin bahasan</h4><p>Rating trafo lazimnya dipilih 105%–115% dari rating MVA generator agar tahan operasi PF 0,80 dan suhu ambien tropis [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>S_gen (MVA), S_tx rating trafo (MVA), k_margin faktor cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_tx ≥ k_margin × S_gen.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 3,2 MVA dengan faktor margin 1,12 memerlukan trafo minimum S_tx = 3,2 × 1,12 = 3,58 MVA (pilih standar 4,0 MVA). Latihan: pilih rating standar untuk generator 5,0 MVA bermargin 1,10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas desain pendinginan trafo daya transmisi 500 kV.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1C menuju Bab 2B (grup vektor).</p>
  <h4>Kesalahan umum</h4><p>Memakai rating kW generator sebagai kVA trafo tanpa membagi dengan PF.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Grup Vektor (Dyn11, YNd11, YNyn0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konfigurasi grup vektor (dyn11, ynd11, ynyn0) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih hubungan belitan untuk mengisolasi gangguan tanah dan menyelaraskan pentanahan jaringan 20 kV.</p>
  <h4>Poin bahasan</h4><p>Pemilihan grup vektor (seperti Dyn11 dengan HV delta dan LV bintang-pentanahan, atau YNd11 dengan HV bintang-pentanahan) menentukan apakah arus urutan nol dapat menembus ke sisi generator [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>D/d belitan delta, Y/y bintang, n/N netral keluar, angka jam pergeseran 30°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran fasa Dyn11 adalah +30° (sisi LV tertinggal/mendahului sesuai konvensi jam IEC).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hubungan Dyn11 (pergeseran 30°), jika arus fasa sekunder adalah 1.000 A pada tegangan 400 V, tegangan fasa-netral sisi LV adalah 400 ÷ √3 = 230,9 V. Latihan: hitung rasio tegangan lilitan fasa pada trafo 20 kV/0,4 kV Dyn11.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kompatibilitas dengan pentanahan gardu induk PLN.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan proteksi 59G/64G di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan trafo YNyn0 tanpa memeriksa jalur harmonisa ke-3.</p>
  </details>
  <details>
  <summary><h3>C. Impedansi Persen (%Z) dan Pembatasan Arus Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis impedansi persen (%z) dan pembatasan arus hubung singkat pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan kebutuhan pembatasan arus gangguan dengan jatuh tegangan regulasi trafo.</p>
  <h4>Poin bahasan</h4><p>Nilai %Z yang lebih besar menekan arus hubung singkat di sisi 20 kV tetapi memperbesar rugi tegangan beban penuh [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>%Z impedansi persen, I_sc arus hubung singkat sekunder (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_sc ≈ I_n / (%Z / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Trafo 4 MVA, 20 kV (I_n = 115,5 A) dengan %Z = 6% memiliki kontribusi gangguan maksimum sisi 20 kV sebesar 115,5 ÷ 0,06 = 1,93 kA. Latihan: hitung I_sc bila %Z = 8%.</p>
  <h4>Batas Cakupan</h4><p>Asumsi sumber tegangan tak terhingga di sisi primer.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan studi hubung singkat Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih %Z sangat kecil tanpa mengecek kapasitas pemutusan switchgear.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan Tap Changer (OCT vs OLTC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengaturan tap changer (oct vs oltc) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rasio tegangan trafo terhadap variasi tegangan jaringan distribusi 20 kV.</p>
  <h4>Poin bahasan</h4><p>Trafo step-up distribusi kecil biasanya memakai Off-Circuit Tap Changer (±2×2,5%), sedangkan gardu besar memakai OLTC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_step langkah tap (%), V_nom (kV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang tegangan ±5% pada 20 kV memberi jendela 19,0–21,0 kV.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tap +2,5% pada trafo 20 kV, tegangan sisi HV tanpa beban naik menjadi 20 × 1,025 = 20,50 kV. Latihan: hitung tegangan HV pada tap −5,0%.</p>
  <h4>Batas Cakupan</h4><p>Jangan mengubah posisi OCT saat trafo masih bertegangan.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke regulasi tegangan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai tap ekstrem terus-menerus sehingga memicu over-fluxing inti trafo.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Inti, Rugi Tembaga, dan Efisiensi Transformator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis rugi inti, rugi tembaga, dan efisiensi transformator pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan energi bersih antara terminal generator dan PCC 20 kV.</p>
  <h4>Poin bahasan</h4><p>Total rugi trafo terdiri dari rugi tanpa beban (P_0) yang konstan dan rugi beban (P_k) yang sebanding kuadrat beban [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_0 rugi inti (kW), P_k rugi tembaga beban penuh (kW), α faktor pembebanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss(α) = P_0 + α² P_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Trafo 2.500 kVA dengan P_0 = 3,2 kW dan P_k = 22 kW pada beban α = 0,80 mengalami rugi total 3,2 + 0,64 × 22 = 17,28 kW. Latihan: hitung rugi pada beban α = 0,50.</p>
  <h4>Batas Cakupan</h4><p>Efek suhu belitan di atas 75 °C tidak dimodelkan rinci.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke evaluasi rugi jaringan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi beban trafo secara linier terhadap α.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rangkaian Ekuivalen dan Parameter Listrik Generator Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas model fasor, per-unit, serta parameter reaktansi sumbu d-q generator tegangan menengah.</p>
  <details>
  <summary><h3>A. Konvensi Generator dan Persamaan Tegangan Internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konvensi generator dan persamaan tegangan internal pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan generator sebagai sumber tegangan internal E_f di belakang impedansi R_a + j X_s.</p>
  <h4>Poin bahasan</h4><p>Arus keluar dari terminal menghasilkan E_f = V_t + I_a (R_a + j X_s) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_t tegangan fasa (V), E_f GGL medan (V), X_s reaktansi sinkron (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_f∠δ = V_t∠0° + I_a∠−θ × (R_a + j X_s) untuk beban lagging.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 6,3 kV (V_t = 3.637 V), I_a = 100 A (PF = 0,85 lagging), R_a = 0,3 Ω, X_s = 15 Ω: komponen riil 4.453 V, imajiner 1.259 V, |E_f| = 4.627 V. Latihan: hitung |E_f| pada PF 1,0.</p>
  <h4>Batas Cakupan</h4><p>Model linier mengabaikan saturasi jenuh tinggi.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi analisis kurva regulasi tegangan Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda minus milik konvensi motor.</p>
  </details>
  <details>
  <summary><h3>B. Regulasi Tegangan (Voltage Regulation) Generator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis regulasi tegangan (voltage regulation) generator pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase kenaikan tegangan saat beban penuh dilepas pada eksitasi tetap.</p>
  <h4>Poin bahasan</h4><p>Regulasi tegangan beban induktif bernilai positif dan dipengaruhi besar kecilnya X_s [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_NL tegangan tanpa beban (V), V_FL tegangan beban penuh (V), VR (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>VR = ((V_NL − V_FL) / V_FL) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator dengan V_FL = 400 V dan V_NL = 492 V saat eksitasi tetap memiliki VR = (492−400) ÷ 400 × 100% = 23,0%. Latihan: hitung VR jika V_NL = 468 V.</p>
  <h4>Batas Cakupan</h4><p>Di lapangan AVR mencegah lonjakan tegangan permanen.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan respons AVR Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membagi selisih tegangan dengan V_NL bukan V_FL.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Per-Unit Lintas Generator dan Trafo Step-Up</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konversi per-unit lintas generator dan trafo step-up pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan impedansi generator dan trafo pada satu basis daya sistem 20 kV.</p>
  <h4>Poin bahasan</h4><p>Menyatukan basis S_base dan V_base mempermudah perhitungan impedansi total sampai PCC [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>x_new impedansi per-unit baru, S_old, S_new (MVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>x_new = x_old × (S_new / S_old) × (V_old / V_new)².</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 3,2 MVA dengan X''_d = 0,16 pu dikonversi ke basis sistem 10 MVA (tegangan sama): x_new = 0,16 × (10 / 3,2) = 0,50 pu. Latihan: konversi trafo 4 MVA %Z = 6% ke basis 10 MVA.</p>
  <h4>Batas Cakupan</h4><p>Pastikan basis tegangan disesuaikan rasio trafo aktual.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung di Bab 10 (hubung singkat).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai pu dari rating berbeda tanpa konversi basis.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Hubung Singkat (SCR) dan Implikasinya pada Jaringan Lemah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis rasio hubung singkat (scr) dan implikasinya pada jaringan lemah pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai stabilitas tegangan generator distribusi berdasarkan perbandingan arus medan OCC/SCC.</p>
  <h4>Poin bahasan</h4><p>SCR rendah berarti X_s besar dan regulasi tegangan lebih sensitif terhadap lonjakan beban reaktif [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>SCR rasio hubung singkat, I_f,OCC, I_f,SCC (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>SCR = I_f(OCC) / I_f(SCC) ≈ 1 / X_d(sat, pu).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I_f(OCC) = 18 A dan I_f(SCC) = 27 A, maka SCR = 0,67 dan X_d(sat) ≈ 1,50 pu. Latihan: hitung X_d bila SCR = 0,58.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi kestabilan transien sudut penuh.</p>
  <h4>Keterkaitan</h4><p>Menunjang desain AVR Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan respons tegangan kaku dari generator ber-SCR sangat rendah.</p>
  </details>
  <details>
  <summary><h3>E. Parameter Urutan Positif, Negatif, dan Nol (Z₁, Z₂, Z₀)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis parameter urutan positif, negatif, dan nol (z₁, z₂, z₀) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun data impedansi urutan untuk analisis gangguan tak simetris pada penyulang 20 kV.</p>
  <h4>Poin bahasan</h4><p>Impedansi urutan nol generator umumnya jauh lebih kecil daripada urutan positif sehingga arus gangguan tanah-fasa bisa tinggi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>X_1, X_2, X_0 reaktansi urutan (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya X_2 ≈ (X''_d + X''_q)/2 dan X_0 ≈ 0,05–0,15 pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator dengan X''_d = 0,14 pu dan X''_q = 0,18 pu memiliki estimasi X_2 = (0,14+0,18)÷2 = 0,16 pu. Latihan: hitung X_2 bila X''_d = 0,12 pu dan X''_q = 0,20 pu.</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan untuk analisis gangguan tidak seimbang.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada Bab 10–11 (proteksi gangguan tanah).</p>
  <h4>Kesalahan umum</h4><p>Menganggap Z_0 generator sama dengan Z_1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Diagram Kapabilitas P-Q Generator Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan batas operasi aman daya aktif dan reaktif unit generator pada penyulang 20 kV.</p>
  <details>
  <summary><h3>A. Batas Daya Penggerak Mula (MW Maksimum)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis batas daya penggerak mula (mw maksimum) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan garis vertikal batas daya aktif berdasarkan rating mesin diesel, gas, atau turbin hidro.</p>
  <h4>Poin bahasan</h4><p>Meskipun kVA generator mencukupi, output kW tidak boleh melewati kapasitas kontinu prime mover [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_max batas daya aktif (kW), P_der derating site (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_elec = η_gen × P_mech.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel 1.800 kWm memutar generator berefisiensi 95,5% sehingga output listrik maksimum adalah 1.800 × 0,955 = 1.719 kW. Latihan: hitung output listrik bila η = 96,2%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kurva konsumsi bahan bakar spesifik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 4B (batas stator).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan generator pada PF 1,0 melebihi kapasitas mesin penggerak.</p>
  </details>
  <details>
  <summary><h3>B. Batas Arus Stator dan Arus Medan Rotor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis batas arus stator dan arus medan rotor pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan lingkaran MVA stator dengan busur panas medan rotor.</p>
  <h4>Poin bahasan</h4><p>Operasi PF di bawah 0,80 lagging memaksa pembatasan daya aktif demi mencegah panas lebih belitan medan [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>S_nom (kVA), P (kW), Q (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_stator = √(S_nom² − P²).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 2.500 kVA beroperasi pada P = 1.600 kW; batas reaktif statornya √(2.500²−1.600²) = 1.921 kVAr. Latihan: hitung Q_stator saat P = 2.000 kW.</p>
  <h4>Batas Cakupan</h4><p>Wajib dikonfirmasi terhadap kurva batas medan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Dasar koordinasi setpoint AVR Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melewati batas arus medan saat menaikkan tegangan PCC terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Batas Under-Excited dan End-Iron Heating</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis batas under-excited dan end-iron heating pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko pemanasan inti ujung stator saat generator menyerap VAr berlebihan.</p>
  <h4>Poin bahasan</h4><p>Penyerapan VAr tinggi mendistorsi fluks bocor di ujung inti stator dan memperkecil margin pull-out [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_min batas serap reaktif (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga operasi leading di dalam garis batas Under-Excitation Limiter (UEL).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 2.000 kVA yang dibatasi penyerapan VAr 35% dari rating memiliki batas leading −700 kVAr. Latihan: hitung batas unit 3.500 kVA berasio 30%.</p>
  <h4>Batas Cakupan</h4><p>Rincian fluks bocor inti ujung dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke relai kehilangan eksitasi (40).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit beroperasi leading ekstrem saat beban penyulang sepi.</p>
  </details>
  <details>
  <summary><h3>D. Derating Suhu Ambien Tropis dan Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis derating suhu ambien tropis dan ketinggian pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan output izin generator di ruang mesin panas atau dataran tinggi.</p>
  <h4>Poin bahasan</h4><p>Suhu ambien ruang PLTD Indonesia sering melampaui 40 °C sehingga kapasitas kontinu wajib diturunkan [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>T_amb (°C), alt (mdpl), k_der faktor derating.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh indikatif: penurunan ~1% per 100 m di atas 1.000 mdpl dan penyesuaian suhu sesuai IEC 60034-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 1.500 kW pada suhu ambien 48 °C dengan faktor derating termal 0,94 menghasilkan kapasitas efektif 1.410 kW. Latihan: hitung kapasitas bila faktor derating 0,91.</p>
  <h4>Batas Cakupan</h4><p>Rujuk tabel resmi pabrikan generator dan mesin.</p>
  <h4>Keterkaitan</h4><p>Menentukan jaminan daya kontrak PPA.</p>
  <h4>Kesalahan umum</h4><p>Memakai rating ISO 25 °C untuk ruang genset tanpa ventilasi memadai.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi Cadangan Daya Reaktif untuk Penyulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis alokasi cadangan daya reaktif untuk penyulang pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisihkan margin kVAr bagi dukungan tegangan saat terjadi kedip atau gangguan lokal.</p>
  <h4>Poin bahasan</h4><p>Standar IEEE 1547 meminta kemampuan operasi di rentang PF 0,90 leading hingga 0,90 lagging [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_req kebutuhan kVAr (±).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_req = P × tan(arccos 0,90) ≈ 0,484 × P.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memenuhi syarat IEEE 1547 pada P = 3,0 MW, generator harus sanggup menyuplai/menyerap Q sebesar ±3,0 × 0,484 = ±1,45 MVAr. Latihan: hitung Q_req pada P = 4,5 MW.</p>
  <h4>Batas Cakupan</h4><p>Disesuaikan jika aturan jaringan lokal menetapkan rentang PF 0,85.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 5 (sinkronisasi distribusi).</p>
  <h4>Kesalahan umum</h4><p>Memilih generator PF 1,0 murni yang tidak memenuhi aturan interkoneksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sinkronisasi dan Paralleling pada Tingkat Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas persyaratan, peralatan, dan prosedur aman penyambungan generator ke bus 20 kV aktif.</p>
  <details>
  <summary><h3>A. Empat Syarat Sinkronisasi (ΔV, Δf, Δφ, Urutan Fasa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis empat syarat sinkronisasi (δv, δf, δφ, urutan fasa) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesesuaian parameter listrik antara generator masuk dan penyulang.</p>
  <h4>Poin bahasan</h4><p>Penutupan CB di luar batas toleransi memicu arus hentak dan torsi poros berbahaya [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV (%), Δf (Hz), Δφ (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi IEEE 1547 untuk unit 1,5–10 MVA: ΔV ≤ 3%, Δf ≤ 0,1 Hz, Δφ ≤ 10°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bus 20,0 kV, batas ΔV ≤ 3% mengizinkan tegangan generator antara 19,40 kV dan 20,60 kV. Latihan: hitung jendela tegangan untuk batas ΔV ≤ 5%.</p>
  <h4>Batas Cakupan</h4><p>Urutan fasa wajib diverifikasi sekali saat komisioning awal.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum Bab 5B (perangkat sinkronisasi).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek voltmeter tanpa memverifikasi beda sudut fasa.</p>
  </details>
  <details>
  <summary><h3>B. Relai Synchrocheck (25) dan Auto-Synchronizer</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis relai synchrocheck (25) dan auto-synchronizer pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi pengawas pasif (25) dengan pengendali aktif kecepatan/tegangan.</p>
  <h4>Poin bahasan</h4><p>Auto-synchronizer mengatur governor dan AVR secara tertutup serta mengompensasi waktu tutup pemutus [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_cb waktu tutup pemutus (ms), Δφ_lead sudut antisipasi (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δφ_lead = 360° × Δf × t_cb.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan selisih frekuensi Δf = 0,10 Hz dan waktu tutup CB 80 ms, sinyal tutup harus dikirim 2,88° sebelum sudut nol. Latihan: hitung sudut antisipasi bila Δf = 0,15 Hz dan t_cb = 100 ms.</p>
  <h4>Batas Cakupan</h4><p>Gunakan 25 sebagai interlock keras pada mode manual.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan synchrocheck saat terburu-buru memulihkan daya.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Arus dan Torsi Salah-Sinkronisasi (Out-of-Phase)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dampak arus dan torsi salah-sinkronisasi (out-of-phase) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung risiko kerusakan saat pemutus menutup pada beda fasa 90°–180°.</p>
  <h4>Poin bahasan</h4><p>Kesalahan 180° menggandakan tegangan efektif sehingga arus gangguan melampaui hubung singkat 3 fasa terminal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_diff tegangan selisih (pu), Δφ (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_diff = 2 V × sin(Δφ / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beda sudut 60°, V_diff = 2 × sin 30° = 1,00 pu; pada 180°, V_diff = 2,00 pu. Latihan: hitung V_diff pada beda sudut 30°.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas analisis kelelahan poros detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pentingnya relai 25 di Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengira beda fasa 45° masih aman untuk pemutus 20 kV.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi di Sisi Tegangan Rendah vs Sisi 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis sinkronisasi di sisi tegangan rendah vs sisi 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lokasi CB sinkronisasi terbaik sesuai konfigurasi trafo dan beban lokal.</p>
  <h4>Poin bahasan</h4><p>Sinkronisasi di sisi 20 kV menyertakan impedansi trafo sebagai pembatas arus dan mempermudah isolasi unit [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>CB_LV pemutus generator, CB_HV pemutus interkoneksi 20 kV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan jumlah unit paralel dan kebutuhan black-start beban bantu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu trafo 4 MVA melayani 2 genset 1,8 MVA, sinkronisasi masing-masing genset di LV (arus 2.598 A) memerlukan CB LV berkapasitas besar, sementara sisi 20 kV hanya 115,5 A. Latihan: hitung arus sisi 20 kV bila kapasitas 8 MVA.</p>
  <h4>Batas Cakupan</h4><p>Interlock antar-pemutus harus jelas pada single-line diagram.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 6 (operasi paralel).</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan pergeseran fasa 30° trafo Dyn11 saat mengambil referensi PT.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Komisioning Sinkronisasi Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis daftar periksa komisioning sinkronisasi pertama pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah uji urutan fasa, polaritas PT, dan simulasi tutup kering.</p>
  <h4>Poin bahasan</h4><p>Uji fasa-ke-fasa (voltage difference test) memastikan pembacaan nol pada fasa sepasang sebelum uji paralel langsung [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>V_AA, V_BB, V_CC tegangan lintas kutub CB terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketiga pasangan sefasa harus terbaca mendekati 0 V, sedangkan pasangan silang mendekati tegangan fasa-fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 20 kV (sekunder PT 110 V), pasangan sefasa normal terbaca di bawah 2 V dan pasangan silang terbaca sekitar 110 V. Latihan: tentukan indikasi jika pasangan A–B terbaca 0 V.</p>
  <h4>Batas Cakupan</h4><p>Wajib diawasi bersama operator utilitas di PCC.</p>
  <h4>Keterkaitan</h4><p>Menutup bab sinkronisasi menuju pembagian beban Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan verifikasi sekunder PT setelah perbaikan panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Operasi Paralel dan Pembagian Beban Aktif/Reaktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengendalian frekuensi, droop daya aktif, dan pembagian daya reaktif antar-generator di sistem distribusi.</p>
  <details>
  <summary><h3>A. Operasi Paralel dengan Grid Tak Terhingga (Utility Grid)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis operasi paralel dengan grid tak terhingga (utility grid) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana frekuensi dan tegangan dikunci oleh jaringan utilitas 20 kV.</p>
  <h4>Poin bahasan</h4><p>Pada mode paralel grid, governor mengatur daya aktif MW sementara AVR mengatur daya reaktif MVAr atau PF [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_set setpoint daya aktif (MW), PF_set setpoint PF.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_grid = P_load − P_gen.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila beban lokal pabrik 3,8 MW dan generator menyuplai 2,5 MW, maka impor dari jaringan PLN adalah 1,3 MW. Latihan: hitung aliran daya jika generator memproduksi 4,4 MW (ekspor).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat grid utilitas dalam keadaan normal.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 6B (operasi pulau/island).</p>
  <h4>Kesalahan umum</h4><p>Mengubah setelan eksitasi sambil berharap keluaran MW ikut bertambah.</p>
  </details>
  <details>
  <summary><h3>B. Operasi Pulau (Island Mode) dan Mode Isochronous</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis operasi pulau (island mode) dan mode isochronous pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur kestabilan frekuensi saat terputus dari jaringan utama untuk melayani beban esensial.</p>
  <h4>Poin bahasan</h4><p>Satu unit terbesar (master) disetel isochronous (droop 0%) untuk menjaga tepat 50 Hz, unit lain tetap droop [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_island frekuensi pulau (Hz), P_master beban unit master.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan cadangan putar (spinning reserve) cukup menghadapi step-load.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban esensial 2,2 MW dipikul unit master 1,5 MW dan slave 1,0 MW (droop 4%), unit slave terkunci di 0,7 MW dan master menyesuaikan tepat 1,5 MW pada 50,00 Hz. Latihan: hitung beban master jika beban naik menjadi 2,4 MW.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pelepasan beban otomatis bertahap (UFLS) di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 6C (pembagian beban droop).</p>
  <h4>Kesalahan umum</h4><p>Menyetel dua generator paralel sama-sama isochronous tanpa load-sharing line.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Daya Aktif Menggunakan Governor Droop</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pembagian daya aktif menggunakan governor droop pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian beban proporsional antar-unit berbeda kapasitas.</p>
  <h4>Poin bahasan</h4><p>Dengan droop persen sama, setiap generator memikul fraksi beban yang sebanding dengan rating kW masing-masing [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>s_p kemiringan droop (kW/Hz), P_1, P_2 (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_i = s_pi × (f_nl,i − f_sys).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 1 (2.000 kW, droop 4%) dan Unit 2 (1.000 kW, droop 4%) sama-sama memiliki f_nl = 51,0 Hz; pada f_sys = 50,0 Hz, Unit 1 memikul 1.000 kW dan Unit 2 500 kW. Latihan: hitung beban pada f_sys = 49,5 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hanya kondisi tunak frekuensi sama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memakai droop berbeda tanpa memperhitungkan ketidakseimbangan pembebanan.</p>
  </details>
  <details>
  <summary><h3>D. Pembagian Daya Reaktif dengan Reactive Droop</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pembagian daya reaktif dengan reactive droop pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah arus sirkulasi reaktif antar-generator yang terhubung ke bus sama.</p>
  <h4>Poin bahasan</h4><p>Penurunan setpoint tegangan sebanding arus reaktif (reactive droop) membagi beban MVAr secara stabil [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_droop (%), Q_1, Q_2 (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih setpoint tegangan AVR yang kecil sekalipun dapat memicu arus sirkulasi besar bila droop = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua unit 1 MVA paralel dengan droop tegangan 3% pada Q_max = 600 kVAr: bila Unit 1 menyuplai 400 kVAr, tegangan referensinya turun 2,00%. Latihan: hitung penurunan pada 500 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Kompensasi jatuh tegangan kabel (line drop) tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Mencegah trip over-current akibat arus sirkulasi.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tegangan dua AVR paralel secara manual tanpa mengaktifkan droop/kVAr share.</p>
  </details>
  <details>
  <summary><h3>E. Arus Sirkulasi Harmonisa ke-3 pada Netral Paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arus sirkulasi harmonisa ke-3 pada netral paralel pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi arus netral akibat perbedaan bentuk gelombang GGL antar-merek generator.</p>
  <h4>Poin bahasan</h4><p>Arus harmonisa ke-3 dari dua generator berbeda pitch gulungan dapat mengalir lewat netral bersama [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_N arus netral (A), R_N resistansi pembatas netral (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pentanahan satu titik (single-point) atau reaktor/resistor netral terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila tegangan harmonisa ke-3 berbeda 12 V pada impedansi loop netral 2,4 Ω, arus sirkulasi mencapai 5,0 A. Latihan: hitung arus bila impedansi dinaikkan dengan resistor netral 6 Ω.</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan untuk generator yang terhubung langsung tanpa trafo delta.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke desain pentanahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan solid semua netral generator berbeda merek ke satu busbar.</p>
  </details>
  <details>
  <summary><h3>F. Load Ramp Rate dan Pengurangan Beban Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis load ramp rate dan pengurangan beban terkendali pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur laju kenaikan dan penurunan daya untuk menghindari hentakan tegangan/frekuensi.</p>
  <h4>Poin bahasan</h4><p>Laju ramp tipikal 5%–15% P_n per menit saat masuk paralel maupun sebelum pelepasan CB [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>r_ramp laju ramp (kW/s), t_ramp waktu penuh (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_ramp = P_target / r_ramp.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menaikkan beban 3.000 kW dengan laju ramp 10% per menit (300 kW/menit), diperlukan waktu tepat 10 menit. Latihan: hitung waktu ramp untuk 4.500 kW pada laju 15%/menit.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan khusus turbin gas cepat dapat berbeda.</p>
  <h4>Keterkaitan</h4><p>Menutup bab operasi paralel menuju antarmuka PCC.</p>
  <h4>Kesalahan umum</h4><p>Memutus beban penuh seketika tanpa ramp-down yang memicu overspeed.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Interkoneksi ke Jaringan Utilitas 20 kV (Grid Code & IEEE 1547)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan ketentuan teknis interkoneksi pembangkit terdistribusi ke penyulang utilitas 20 kV.</p>
  <details>
  <summary><h3>A. Arsitektur Titik Interkoneksi (PCC) dan Panel Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arsitektur titik interkoneksi (pcc) dan panel proteksi pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan batas tanggung jawab kepemilikan dan pemutus isolasi antara pemilik DG dan utilitas.</p>
  <h4>Poin bahasan</h4><p>PCC harus dilengkapi pemutus otomatis, titik isolasi terlihat (visible disconnect), dan metering dua arah [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>PCC Point of Common Coupling, PT/CT metering.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan proteksi sisi utilitas tidak menghambat pelepasan isolasi darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Panel interkoneksi 20 kV untuk PLTM 5 MVA (I_n = 144,3 A) lazim memakai CT rasio standar 200/5 A atau 250/5 A. Latihan: pilih rasio CT untuk DG 3 MVA.</p>
  <h4>Batas Cakupan</h4><p>Prosedur izin paralel resmi mengikuti perjanjian koneksi setempat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknis Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan relai interkoneksi di sisi LV tanpa memantau tegangan 20 kV.</p>
  </details>
  <details>
  <summary><h3>B. Batas Kualitas Daya: Kedip, Flicker, dan Harmonisa (IEEE 519)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis batas kualitas daya: kedip, flicker, dan harmonisa (ieee 519) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontrol distorsi arus dan fluktuasi tegangan yang disuntikkan ke penyulang.</p>
  <h4>Poin bahasan</h4><p>Injeksi arus harmonisa total (TDD) dijaga di bawah 5% untuk menjaga kualitas daya pelanggan lain [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>TDD total demand distortion (%), I_sc/I_L rasio hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin kecil rasio I_sc/I_L, semakin ketat batas harmonisa individu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I_sc = 3.600 A dan arus beban maksimum I_L = 120 A, rasio I_sc/I_L = 30 (kategori 20–50, batas TDD 8,0% atau sesuai standar utilitas). Latihan: hitung rasio bila I_L = 200 A.</p>
  <h4>Batas Cakupan</h4><p>Generator sinkron murni hampir tidak menghasilkan harmonisa tanpa VFD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan evaluasi harmonisa akibat rectifier eksiter atau beban bantu.</p>
  </details>
  <details>
  <summary><h3>C. Ketentuan Voltage dan Frequency Ride-Through (VRT/FRT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ketentuan voltage dan frequency ride-through (vrt/frt) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kebutuhan bertahan terhadap gangguan singkat sesuai IEEE 1547-2018.</p>
  <h4>Poin bahasan</h4><p>Standar modern membedakan kategori abnormal voltage ride-through agar DG tidak trip massal saat kedip sesaat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_clear waktu trip (s), V_pu tegangan residu (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat batas waktu trip wajib (mandatory tripping) vs area ride-through.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila tegangan jatuh ke 0,55 pu selama 0,25 s pada kurva ride-through 0,50 s, generator tetap terhubung; jika berlanjut melewati 0,50 s, relai wajib trip. Latihan: evaluasi kejadian 0,40 pu selama 0,30 s.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kompatibilitas dengan kebijakan anti-islanding utilitas setempat.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung ke Bab 9 (anti-islanding) dan Bab 11 (relai 27/59/81).</p>
  <h4>Kesalahan umum</h4><p>Menyetel relai 27 instan 0 ms yang memutus DG setiap kedip kecil.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Energi Dua Arah (Net Metering / Export-Import)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengukuran energi dua arah (net metering / export-import) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem metering kelas akurasi tinggi untuk transaksi energi ekspor-impor.</p>
  <h4>Poin bahasan</h4><p>Meter energi 4-kuadran mencatat kWh ekspor, kWh impor, serta kVArh lagging/leading secara terpisah [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>kWh_exp, kWh_imp, kelas akurasi 0,2S atau 0,5S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya bersih = kWh_exp − kWh_imp.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu bulan PLTMG mengekspor 1.420 MWh dan mengimpor 85 MWh untuk beban bantu; energi bersih ekspor adalah 1335 MWh. Latihan: hitung bila impor naik ke 110 MWh.</p>
  <h4>Batas Cakupan</h4><p>Aspek tarif komersial di luar cakupan teknis.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemantauan kinerja Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai meter satu arah yang salah menjumlahkan daya ekspor.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi SCADA, Telemetri, dan Pemutusan Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis komunikasi scada, telemetri, dan pemutusan jarak jauh pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan status pemutus, MW, MVAr, tegangan, dan frekuensi ke pusat kendali distribusi.</p>
  <h4>Poin bahasan</h4><p>Protokol standar seperti IEC 60870-5-104 atau DNP3 memungkinkan utilitas memantau dan memutus DG saat pemeliharaan [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_poll siklus pembaruan (s), RTT latensi komunikasi (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan proteksi lokal tetap bekerja mandiri jika jalur komunikasi putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan siklus telemetri 2 s, status CB dan MW diperbarui sebanyak 30 kali per menit. Latihan: hitung jumlah pembaruan per jam pada siklus 5 s.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan keamanan siber jaringan SCADA berada di rumpun komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup bab interkoneksi menuju kualitas tegangan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perintah trip SCADA sebagai pengganti relai proteksi lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Regulasi Tegangan PCC dan Pengendalian Daya Reaktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis cara menjaga tegangan penyulang 20 kV dalam batas ±5% saat pembangkitan berubah.</p>
  <details>
  <summary><h3>A. Pengaruh R/X Rasio Penyulang 20 kV pada Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengaruh r/x rasio penyulang 20 kv pada tegangan pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa daya aktif DG lebih kuat menaikkan tegangan dibanding jaringan transmisi.</p>
  <h4>Poin bahasan</h4><p>Pada penyulang distribusi, rasio R/X mendekati 0,8–2,0 sehingga P sangat memengaruhi ΔV [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>R, X impedansi penyulang (Ω), R/X rasio.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV ≈ (P R + Q X) / V².</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R = 2,5 Ω dan X = 1,5 Ω (rasio R/X = 1,67), suntikan P = 2 MW memberi efek tegangan 1,67× lebih besar dibanding suntikan Q = 2 MVAr. Latihan: hitung rasio untuk R = 3,0 Ω, X = 2,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Asumsi beban terpusat di ujung penyulang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan kontrol Q di Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen resistansi R penyulang distribusi seperti di transmisi.</p>
  </details>
  <details>
  <summary><h3>B. Mode Kontrol Volt-VAr dan Droop Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis mode kontrol volt-var dan droop tegangan pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kurva otomatis Q(V) agar generator menyerap VAr saat tegangan tinggi.</p>
  <h4>Poin bahasan</h4><p>Fungsi Volt-VAr IEEE 1547-2018 otomatis menekan kenaikan tegangan berlebih di penyulang panjang [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>V_1..V_4 titik tekuk tegangan (pu), Q_max (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di atas V_3, generator menyerap Q negatif secara proporsional hingga −Q_max pada V_4.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V_3 = 1,02 pu, V_4 = 1,06 pu, Q_max = 0,44 pu: pada V = 1,04 pu, perintah penyerapan adalah −0,44 × (1,04−1,02)/(1,06−1,02) = −0,22 pu. Latihan: hitung Q pada V = 1,05 pu.</p>
  <h4>Batas Cakupan</h4><p>Pastikan deadband mencegah osilasi dengan regulator tegangan utilitas.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 8C (koordinasi OLTC).</p>
  <h4>Kesalahan umum</h4><p>Menyetel generator selalu PF 0,80 lagging di ujung penyulang tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi AVR Generator dengan OLTC Gardu Induk</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis koordinasi avr generator dengan oltc gardu induk pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah perburuan (hunting) antara pengatur tap trafo GI dan pengatur eksitasi generator.</p>
  <h4>Poin bahasan</h4><p>Berikan waktu tunda OLTC lebih lama (30–60 s) daripada respons AVR (1–5 s) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_OLTC waktu tunda OLTC (s), t_AVR waktu respons AVR (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan bandwidth tegangan OLTC dan deadband AVR tidak saling tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika OLTC bertunda 45 s dan respons Volt-VAr 5 s, rasio pemisahan waktu adalah 9:1 sehingga konflik kontrol terhindari. Latihan: evaluasi t_OLTC = 30 s vs t_AVR = 10 s.</p>
  <h4>Batas Cakupan</h4><p>Sinyal arus balik pada line-drop compensator OLTC tetap perlu ditinjau.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel OLTC dan Volt-VAr berkecepatan hampir sama.</p>
  </details>
  <details>
  <summary><h3>D. Batas Kenaikan Tegangan Saat Pelepasan Beban Mendadak</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis batas kenaikan tegangan saat pelepasan beban mendadak pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi lonjakan tegangan sesaat ketika penyulang terputus dari GI.</p>
  <h4>Poin bahasan</h4><p>Tegangan terminal sesaat bisa naik melampaui 1,10–1,20 pu sebelum AVR menurunkan eksitasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_rise kenaikan tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Relai 59 harus memutus unit sebelum tegangan merusak arrester atau isolasi trafo.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tegangan naik dari 20,0 kV menjadi 22,6 kV, persentase kenaikan adalah 13,0% (melampaui batas 110%). Latihan: hitung nilai kV untuk batas 112%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas dinamika transien magnetik inti trafo.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke proteksi 59 Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koordinasi arrester 20 kV terhadap overvoltage.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Stabilisasi Penyulang 20 kV dengan PLTM 3 MW</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis studi kasus stabilisasi penyulang 20 kv dengan pltm 3 mw pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pengurangan rugi dan perbaikan profil tegangan ujung penyulang.</p>
  <h4>Poin bahasan</h4><p>Menjaga PF mendekati 0,98–1,0 atau menyerap VAr tipis sering mengoptimalkan tegangan dan rugi sekaligus [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_ujung tegangan ujung penyulang (kV), P_loss rugi saluran (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kondisi sebelum dan sesudah integrasi DG pada beban puncak dan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil tegangan ujung naik dari 18,4 kV (−8,0%) menjadi 19,5 kV (−2,5%) setelah PLTM 3 MW beroperasi pada PF 0,98 leading/penyerapan terkendali. Latihan: hitung persen deviasi dari 20 kV jika tegangan menjadi 20,7 kV.</p>
  <h4>Batas Cakupan</h4><p>Hasil studi kasus bergantung pada panjang kabel dan profil beban.</p>
  <h4>Keterkaitan</h4><p>Menutup bab regulasi menuju proteksi anti-islanding.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan injeksi kVAr berlebihan saat beban puncak sudah terlayani.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Deteksi dan Proteksi Anti-Islanding</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bahaya operasi pulau tak terencana (unintentional islanding) dan metode deteksi pasif maupun aktif.</p>
  <details>
  <summary><h3>A. Bahaya Keselamatan dan Kerusakan Akibat Islanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis bahaya keselamatan dan kerusakan akibat islanding pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko kejut listrik bagi petugas utilitas dan reclosing tak sinkron.</p>
  <h4>Poin bahasan</h4><p>Jika penyulang tetap bertegangan oleh DG setelah CB GI terbuka, petugas mengira jaringan padam padahal hidup [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_clear batas waktu pemutusan anti-islanding (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>IEEE 1547-2018 menetapkan pemutusan pulau tak terencana maksimum dalam 2,0 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika recloser utilitas menutup ulang dalam 0,8 detik, proteksi anti-islanding wajib memutus DG lebih cepat (misalnya di bawah 0,5 detik). Latihan: hitung margin waktu bila recloser 1,2 s dan DG trip 0,6 s.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan intentional islanding terencana pada mikrogrid.</p>
  <h4>Keterkaitan</h4><p>Menjadi fokus utama proteksi interkoneksi.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kembali DG otomatis segera tanpa menunggu stabilitas grid 5 menit.</p>
  </details>
  <details>
  <summary><h3>B. Metode Pasif: ROCOF (81R) dan Vector Shift (78VS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis metode pasif: rocof (81r) dan vector shift (78vs) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi perubahan mendadak frekuensi atau sudut tegangan saat hubungan grid terputus.</p>
  <h4>Poin bahasan</h4><p>Ketakseimbangan ΔP memicu laju perubahan frekuensi df/dt = (f_n × ΔP) / (2 H S_n) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ROCOF (Hz/s), H konstanta inersia (s), ΔP ketakseimbangan daya (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>df/dt = (f_n × ΔP) / (2 H).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_n = 50 Hz, H = 2,0 s, dan ketakseimbangan daya ΔP = 0,10 pu: ROCOF = (50 × 0,10) ÷ (2 × 2,0) = 1,25 Hz/s. Latihan: hitung ROCOF bila H = 1,5 s dan ΔP = 0,08 pu.</p>
  <h4>Batas Cakupan</h4><p>Zona mati (NDZ) muncul jika ΔP dan ΔQ mendekati nol.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 9C (transfer trip).</p>
  <h4>Kesalahan umum</h4><p>Menyetel ROCOF terlalu sensitif hingga trip saat gangguan transmisi jauh.</p>
  </details>
  <details>
  <summary><h3>C. Metode Komunikasi: Direct Transfer Trip (DTT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis metode komunikasi: direct transfer trip (dtt) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan zona mati (NDZ) dengan sinyal trip langsung dari CB gardu induk.</p>
  <h4>Poin bahasan</h4><p>DTT menjamin pemutusan pasti dalam hitungan milidetik meski beban lokal persis sama dengan output DG [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_DTT waktu tunda komunikasi + relai (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan saluran fiber optik atau komunikasi terdedikasi dengan fail-safe.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sinyal fiber memakan 15 ms, relai 20 ms, dan buka CB 55 ms, total pemutusan DTT adalah 90 ms. Latihan: hitung total waktu jika media komunikasi 65 ms.</p>
  <h4>Batas Cakupan</h4><p>Biaya investasi DTT tinggi untuk penyulang sangat panjang.</p>
  <h4>Keterkaitan</h4><p>Solusi andal untuk DG kapasitas besar di atas 2–5 MVA.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan saluran nirkabel seluler umum tanpa redundansi untuk DTT.</p>
  </details>
  <details>
  <summary><h3>D. Zona Mati Deteksi (Non-Detection Zone / NDZ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis zona mati deteksi (non-detection zone / ndz) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kombinasi kecil ΔP dan ΔQ saat relai 27/59/81 gagal mengenali kondisi island.</p>
  <h4>Poin bahasan</h4><p>Semakin rapat keseimbangan beban lokal terhadap produksi DG, semakin lambat perubahan frekuensi dan tegangan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>NDZ area ΔP–ΔQ yang tak terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi batas ΔP ≈ ±2%–5% pada pengujian anti-islanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 2,0 MW di penyulang dengan beban lokal 1,98 MW memiliki ΔP hanya 1,0% (masuk zona mati deteksi pasif murni). Latihan: hitung ΔP persen jika beban lokal 1,85 MW.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan dinamis diperlukan untuk validasi akhir.</p>
  <h4>Keterkaitan</h4><p>Mendorong penerapan DTT pada unit besar.</p>
  <h4>Kesalahan umum</h4><p>Menyangka kombinasi relai 27/59/81 saja sudah 100% bebas zona mati.</p>
  </details>
  <details>
  <summary><h3>E. Interlock Auto-Reclose Utilitas dengan Status DG</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis interlock auto-reclose utilitas dengan status dg pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemutus GI tidak menutup ulang ketika tegangan DG masih hidup.</p>
  <h4>Poin bahasan</h4><p>Gunakan dead-line check pada recloser utilitas atau pemutusan cepat DG sebelum siklus reclose pertama [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_dead waktu mati recloser (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_trip_DG harus jauh di bawah t_dead minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan t_dead = 1,0 s dan margin aman 0,4 s, batas waktu pemutusan maksimum DG adalah 0,6 s. Latihan: tentukan batas DG bila t_dead = 0,7 s dan margin 0,25 s.</p>
  <h4>Batas Cakupan</h4><p>Wajib disepakati bersama dalam studi koordinasi utilitas.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan anti-islanding menuju studi hubung singkat.</p>
  <h4>Kesalahan umum</h4><p>Menyetel DG bertahan hingga 2,0 s pada penyulang ber-recloser 0,5 s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Analisis Hubung Singkat pada Sistem Distribusi dengan DG</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perubahan arus gangguan, blinding proteksi, dan sympathetic tripping saat generator sinkron hadir.</p>
  <details>
  <summary><h3>A. Kenaikan Arus Hubung Singkat Bus 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kenaikan arus hubung singkat bus 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penjumlahan arus kontribusi utilitas dan generator sinkron pada titik gangguan.</p>
  <h4>Poin bahasan</h4><p>Generator sinkron menambah arus gangguan simetris awal sebesar V / (X''_d + X_tx) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_k,grid, I_k,DG (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_k,total = I_k,grid + I_k,DG (pendekatan skalar konservatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Bus 20 kV memiliki arus gangguan awal 10,5 kA; tambahan PLTM 5 MVA dengan X''_d+X_tx = 0,22 pu (I_base = 144,3 A) menyumbang 0,66 kA sehingga total ≈ 11,16 kA. Latihan: hitung kontribusi jika X_total = 0,18 pu.</p>
  <h4>Batas Cakupan</h4><p>Analisis sudut fasa penuh memakai IEC 60909.</p>
  <h4>Keterkaitan</h4><p>Verifikasi kapasitas breaking CB Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi DG karena mengira kapasitasnya terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Efek Blinding of Protection pada Feeder Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis efek blinding of protection pada feeder utama pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan berkurangnya arus yang dilihat relai GI akibat pembagian arus oleh DG.</p>
  <h4>Poin bahasan</h4><p>Saat gangguan terjadi di hilir DG, kenaikan tegangan lokal mengurangi kontribusi arus dari GI [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_GI arus terbaca relai gardu induk (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ulang sensitivitas pick-up relai OCR 51 di GI.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tanpa DG arus gangguan ujung adalah 1,8 kA dan setelah DG masuk kontribusi GI turun menjadi 1,35 kA (−25,0%), relai ber-pickup 1,5 kA tidak akan bekerja. Latihan: hitung penurunan persen jika I_GI turun ke 1,2 kA.</p>
  <h4>Batas Cakupan</h4><p>Gunakan relai arah (67) bila blinding parah.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Tidak meninjau ulang setelan GI setelah DG besar beroperasi.</p>
  </details>
  <details>
  <summary><h3>C. Sympathetic Tripping (False Tripping) Antar-Penyulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis sympathetic tripping (false tripping) antar-penyulang pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis arus balik DG ke gangguan yang terjadi di penyulang tetangga.</p>
  <h4>Poin bahasan</h4><p>Arus balik generator dapat memicu relai arus lebih tak berarah (50/51) pada penyulang yang sebenarnya sehat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_rev arus balik DG (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relai arus lebih berarah (67) untuk membedakan arah arus gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyulang sehat memiliki beban normal 120 A tetapi menyalurkan arus balik gangguan 680 A ke penyulang tetangga (5,7× beban). Latihan: tentukan apakah relai non-arah pickup 450 A akan salah trip.</p>
  <h4>Batas Cakupan</h4><p>Koordinasi sudut karakteristik 67 (RCA) wajib tepat.</p>
  <h4>Keterkaitan</h4><p>Solusi dirinci di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai OCR 51 non-arah pada penyulang dengan DG besar.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Fasa-ke-Tanah dan Pengaruh Grup Vektor Trafo</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis gangguan fasa-ke-tanah dan pengaruh grup vektor trafo pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perbedaan arus gangguan tanah antara trafo YNd11 dan Dyn11.</p>
  <h4>Poin bahasan</h4><p>Sisi delta memutus jalur arus urutan nol dari sisi generator menuju gangguan tanah 20 kV kecuali sisi 20 kV ditanahkan [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_g arus gangguan tanah (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pentanahan sisi 20 kV menentukan sensitivitas relai 50N/51N.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan NGR 40 Ω pada sistem 20 kV (V_LN = 11.547 V), arus gangguan tanah maksimum adalah 288,7 A. Latihan: hitung arus bila NGR 100 Ω.</p>
  <h4>Batas Cakupan</h4><p>Perhitungkan potensi overvoltage fasa sehat saat gangguan satu fasa.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2B menuju Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan proteksi 59N/59G pada sisi delta tak ditanahkan.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Kapasitas Pemutusan Switchgear dan Fuse Saving</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis verifikasi kapasitas pemutusan switchgear dan fuse saving pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan fuse cut-out dan recloser penyulang tetap bekerja selektif.</p>
  <h4>Poin bahasan</h4><p>Arus hubung singkat tambahan dari DG dapat merusak skema fuse saving di percabangan distribusi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_breaking rating pemutusan CB (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_k,total ≤ 0,85 × I_breaking untuk margin keamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>CB 20 kV rating 16 kA memiliki batas aman praktis 0,85 × 16 = 13,6 kA; jika I_k,total = 11,2 kA maka aman. Latihan: evaluasi CB 12,5 kA terhadap arus 11,2 kA.</p>
  <h4>Batas Cakupan</h4><p>Termasuk pemeriksaan rating arus tahan termal (kA, 1–3 s).</p>
  <h4>Keterkaitan</h4><p>Menutup bab hubung singkat menuju koordinasi proteksi.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya rating arus normal switchgear tanpa rating kA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Proteksi Generator Distribusi (ANSI 87G, 51V, 67, 59N)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci pemilihan dan setelan relai pengaman inti pada unit generator dan antarmuka 20 kV.</p>
  <details>
  <summary><h3>A. Proteksi Diferensial (87G) dan Arus Lebih Terkendali Tegangan (51V)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi diferensial (87g) dan arus lebih terkendali tegangan (51v) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih proteksi utama stator sesuai kapasitas unit generator distribusi.</p>
  <h4>Poin bahasan</h4><p>Unit di atas 1–2 MVA lazim memakai 87G, sedangkan unit kecil memakai 51V agar tetap sensitif saat arus gangguan meluruh [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_pickup(87G), kurva 51V voltage-restrained/controlled.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode 51V, ambang arus turun saat tegangan jatuh di bawah 80%.</p>
  <h4>Contoh &amp; latihan</h4><p>Relai 51V ber-pickup dasar 1,3× I_n (130 A) dikendalikan jatuh tegangan 0,5 pu menjadi 0,5 × 130 = 65 A. Latihan: hitung pickup bila tegangan 0,6 pu pada I_n = 180 A.</p>
  <h4>Batas Cakupan</h4><p>Setelan pasti mengikuti studi koordinasi dan kurva termal pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 10 ke proteksi fisik.</p>
  <h4>Kesalahan umum</h4><p>Memakai OCR 51 biasa yang gagal mendeteksi gangguan saat X_d mendominasi.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Arus Lebih Berarah (67) dan Daya Balik (32)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi arus lebih berarah (67) dan daya balik (32) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah gangguan dari penyulang tetangga serta mencegah motoring penggerak mula.</p>
  <h4>Poin bahasan</h4><p>Relai 32 melindungi mesin diesel/gas/hidro dari arus balik daya aktif yang mengubah generator menjadi motor [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_rev ambang daya balik (%), t_32 waktu tunda (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang tipikal 32: mesin diesel 5%–10% P_n dengan tunda 10–20 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator PLTD 2.000 kW dengan setelan 32 sebesar 8% memiliki ambang trip 160 kW daya balik. Latihan: hitung ambang untuk turbin gas 3.500 kW pada 4%.</p>
  <h4>Batas Cakupan</h4><p>Jangan dipakai terlalu sensitif pada generator yang memang dirancang impor singkat.</p>
  <h4>Keterkaitan</h4><p>Terkait ke Bab 6 (operasi paralel).</p>
  <h4>Kesalahan umum</h4><p>Menyetel t_32 terlalu pendek hingga trip saat ayunan sinkronisasi.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Tegangan Lebih Netral (59N / 59G) pada Gangguan Tanah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi tegangan lebih netral (59n / 59g) pada gangguan tanah pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi gangguan satu fasa ke tanah di sisi 20 kV yang terisolasi oleh trafo delta.</p>
  <h4>Poin bahasan</h4><p>Tiga PT open-delta mengukur tegangan residu 3V_0 yang muncul saat satu fasa menyentuh tanah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_res tegangan residu (V), Rasio PT open-delta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat gangguan tanah penuh, 3V_0 = 3 × V_LN (atau sesuai belitan sekunder PT open-delta).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 20 kV (PT 20 kV/√3 : 110 V/3), gangguan tanah penuh memunculkan 3V_0 sekunder sebesar 110 V. Latihan: hitung ambang pickup bila disetel 25% dari tegangan residu penuh.</p>
  <h4>Batas Cakupan</h4><p>Tambahkan tunda koordinasi terhadap proteksi penyulang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang resistor peredam ferroresonance pada sekunder PT open-delta.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Tegangan Lebih/Kurang (59/27) dan Frekuensi (81O/81U)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi tegangan lebih/kurang (59/27) dan frekuensi (81o/81u) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga batas operasi aman IEEE 1547 terhadap penyimpangan tegangan dan frekuensi.</p>
  <h4>Poin bahasan</h4><p>Dual-stage pickup (tahap 1 tunda lambat, tahap 2 cepat) menghindari trip palsu tanpa mengorbankan keselamatan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>V_27, V_59 (%), f_81U, f_81O (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh 50 Hz: 81U tahap 1 di 49,0 Hz (5 s), tahap 2 di 47,5 Hz (0,2 s).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bus 20 kV, setelan 59 tahap 1 (110%) adalah 22,0 kV dan 27 tahap 1 (85%) adalah 17,0 kV. Latihan: hitung ambang 59 tahap 2 pada 120%.</p>
  <h4>Batas Cakupan</h4><p>Nilai aktual wajib disesuaikan aturan jaringan PLN.</p>
  <h4>Keterkaitan</h4><p>Koordinasi langsung dengan Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu tahap saja tanpa membedakan gangguan parah vs ringan.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Urutan Negatif (46) dan Kehilangan Eksitasi (40)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi urutan negatif (46) dan kehilangan eksitasi (40) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi rotor generator distribusi terhadap ketidakseimbangan fasa jaringan 20 kV.</p>
  <h4>Poin bahasan</h4><p>Putusnya satu konduktor overhead 20 kV menciptakan arus urutan negatif tinggi yang membakar damper/rotor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_2 ambang (%), K batas I_2²t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alarm 46 umumnya disetel 10%–12% I_n, trip pada 15%–20% I_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 144 A dengan alarm I_2 10% terpicu pada 14,4 A; jika I_2 = 0,20 pu berlangsung 30 s, I_2²t = 1,20 pu²·s. Latihan: hitung I_2²t bila 0,30 pu selama 20 s.</p>
  <h4>Batas Cakupan</h4><p>Selalu koordinasikan dengan profil beban satu fasa penyulang.</p>
  <h4>Keterkaitan</h4><p>Menutup bab proteksi menuju pentanahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan potensi putus satu fasa (open-phase) di penyulang udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pentanahan Netral dan Proteksi Gangguan Tanah Sisi 0,4–20 kV</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pentanahan generator, NGR, dan pengamanan arc-flash pada gardu pembangkit distribusi.</p>
  <details>
  <summary><h3>A. Pemilihan Nilai NGR (Neutral Grounding Resistor) 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pemilihan nilai ngr (neutral grounding resistor) 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi NGR untuk membatasi arus gangguan tanah sekaligus menjamin deteksi relai.</p>
  <h4>Poin bahasan</h4><p>Di jaringan 20 kV, arus NGR lazim berkisar 40–300 A (atau hingga 500 A sesuai standar wilayah) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>R_N (Ω), I_g (A), P_N rating daya termal (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_N = V_LN / I_g dan P_N = I_g² R_N × duty factor.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membatasi arus tanah ke 100 A pada 20 kV (V_LN = 11.547 V), diperlukan R_N = 115,5 Ω dengan daya sesaat 1.155 kW (rating 10 s). Latihan: hitung R_N untuk batas 40 A.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi kelas waktu NGR (10 s atau kontinu).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar koordinasi relai 51G.</p>
  <h4>Kesalahan umum</h4><p>Memakai NGR berkapasitas kontinu terlalu kecil sehingga terbakar sebelum trip.</p>
  </details>
  <details>
  <summary><h3>B. Pentanahan Generator Tegangan Rendah 400 V</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pentanahan generator tegangan rendah 400 v pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sistem TN-S, TN-C-S, dan HRG pada unit 400 V terhubung ke trafo step-up.</p>
  <h4>Poin bahasan</h4><p>Unit 400 V tunggal memakai pentanahan netral solid atau HRG tergantung kebutuhan kontinuitas beban lokal [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_g,LV arus tanah LV (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tahanan pentanahan elektroda memenuhi syarat PUIL 2020 (≤ 5 Ω atau lebih rendah untuk gardu).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tegangan 400 V (V_LN = 231 V), gangguan tanah di jalur berimpedansi loop 0,35 Ω memicu arus 660 A. Latihan: hitung arus bila impedansi loop 0,50 Ω.</p>
  <h4>Batas Cakupan</h4><p>Gunakan RCD selektif bila melayani beban gedung.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan netral generator 400 V terhubung ke dua titik tanah terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Core-Balance CT (CBCT) pada Kabel Penyulang 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis core-balance ct (cbct) pada kabel penyulang 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemasangan sensor arus sisa tanpa dipengaruhi ketidakcocokan CT fasa.</p>
  <h4>Poin bahasan</h4><p>CBCT menangkap arus urutan nol langsung sehingga sensitif terhadap gangguan tanah berimpedansi tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>3I_0 arus sisa (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pickup disetel di atas arus kapasitif penyulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika arus kapasitif total penyulang kabel bawah tanah adalah 8 A, setelan pickup 51G dipilih aman pada 2,5× = 20 A. Latihan: hitung pickup bila I_c = 12 A.</p>
  <h4>Batas Cakupan</h4><p>Kabel pentanahan layar logam wajib dikembalikan lewat jendela CBCT.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan shield kabel dari lintasan fluks CBCT.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Arrester Surja Petir pada Antarmuka 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi arrester surja petir pada antarmuka 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi isolasi trafo dan generator dari surja petir saluran udara 20 kV.</p>
  <h4>Poin bahasan</h4><p>Surge arrester ZnO dipasang sedekat mungkin dengan bushing HV trafo step-up [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>U_c tegangan kontinu (kV), U_r rating arrester (kV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rating arrester 20 kV lazimnya 24 kV untuk sistem berpentanahan impedansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 20 kV dengan faktor kenaikan tegangan sementara 1,2, tegangan kerja kontinu minimum arrester adalah 14,5 kV. Latihan: periksa apakah U_c = 19,5 kV memadai.</p>
  <h4>Batas Cakupan</h4><p>Gunakan kawat pentanahan sependek dan lurus mungkin.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan gardu.</p>
  <h4>Kesalahan umum</h4><p>Memasang arrester terlalu jauh dari bushing trafo sehingga menurunkan perlindungan.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Kerja LOTO dan Proteksi Arc-Flash</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis keselamatan kerja loto dan proteksi arc-flash pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko energi insiden di panel switchgear 20 kV dan batas PPE.</p>
  <h4>Poin bahasan</h4><p>Pengurangan waktu pemutusan relai secara drastis menurunkan energi insiden arc-flash [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>E_inc energi insiden (cal/cm²), t_arc durasi busur (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_inc berbanding lurus dengan durasi t_arc.</p>
  <h4>Contoh &amp; latihan</h4><p>Mempercepat waktu pemutusan gangguan busbar dari 0,50 s menjadi 0,15 s menurunkan energi insiden sebesar 70%. Latihan: hitung persen pengurangan jika turun dari 0,80 s ke 0,20 s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan IEEE 1584 lengkap berada di standar terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pentanahan menuju pelepasan beban & pemulihan.</p>
  <h4>Kesalahan umum</h4><p>Bekerja pada panel 20 kV tanpa verifikasi tegangan nol dan grounding clamp.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pelepasan Beban (UFLS), Black Start, dan Pemulihan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas skenario darurat ketika jaringan utilitas padam dan pembangkit distribusi melayani beban prioritas.</p>
  <details>
  <summary><h3>A. Skema Under-Frequency Load Shedding (UFLS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis skema under-frequency load shedding (ufls) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tahapan pelepasan beban non-esensial agar generator tidak trip saat transisi ke island.</p>
  <h4>Poin bahasan</h4><p>Tahapan UFLS mencegah frekuensi anjlok melewati batas trip turbin/mesin diesel [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_stage ambang frekuensi (Hz), %P_shed beban dilepas (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh 3 tahap: 49,2 Hz (15%), 48,8 Hz (20%), 48,3 Hz (25%).</p>
  <h4>Contoh &amp; latihan</h4><p>Beban lokal 4.000 kW dengan tahap 1 melepas 15% memutus 600 kW beban non-prioritas, menyisakan 3.400 kW. Latihan: hitung sisa beban setelah tahap 2 melepas 20% beban awal.</p>
  <h4>Batas Cakupan</h4><p>Jangan memasukkan beban kritis keselamatan ke tahap 1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi operasi island Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ambang frekuensi trip generator di atas ambang UFLS.</p>
  </details>
  <details>
  <summary><h3>B. Kemampuan Black Start Unit PLTD/PLTM</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kemampuan black start unit pltd/pltm pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan pengaktifan unit tanpa suplai utilitas menggunakan baterai DC dan genset bantu.</p>
  <h4>Poin bahasan</h4><p>Urutan dimulai dari suplai kontrol DC, start penggerak mula, eksitasi awal, hingga pemberian tegangan bertahap ke beban [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_BS waktu pemulihan (menit), P_step langkah beban (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi langkah beban awal maksimum 25%–35% rating generator agar kedip tegangan terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit black-start 1.500 kW dengan batas step-load 30% menerima blok beban maksimum 450 kW pada langkah pertama. Latihan: hitung langkah maksimum unit 2.200 kW pada 25%.</p>
  <h4>Batas Cakupan</h4><p>Periksa inrush arus magnetisasi trafo saat energisasi awal.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menyambung seluruh beban gedung sekaligus saat tegangan baru hidup.</p>
  </details>
  <details>
  <summary><h3>C. Beban Inrush Trafo dan Cold Load Pickup</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis beban inrush trafo dan cold load pickup pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi lonjakan arus sesaat saat menghidupkan penyulang yang lama padam.</p>
  <h4>Poin bahasan</h4><p>Energi magnetisasi trafo dapat mencapai 6–10× I_n selama beberapa siklus pertama [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_inrush arus puncak inrush (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fitur harmonic restraint harmonisa ke-2 pada relai diferensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Trafo 2 MVA, 20 kV (I_n = 57,7 A) saat energisasi dengan faktor 8× menimbulkan puncak awal ≈ 462 A. Latihan: hitung puncak untuk trafo 3,15 MVA pada faktor 7×.</p>
  <h4>Batas Cakupan</h4><p>Berikan jeda 10–30 detik antar-blok penyulang.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 2 dan Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan blokir harmonisa ke-2 sehingga gagal energisasi.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi Sinkronisasi Kembali ke Jaringan PLN</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis rekonstruksi sinkronisasi kembali ke jaringan pln pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengembalikan operasi pulau ke mode paralel grid tanpa memadamkan beban.</p>
  <h4>Poin bahasan</h4><p>Dilakukan menggunakan synchrocheck (25) setelah utilitas mengonfirmasi tegangan dan frekuensi pulih stabil [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_stab waktu tunggu stabilisasi (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>IEEE 1547 mewajibkan penundaan pemulihan minimal 5 menit (atau sesuai kebijakan utilitas).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah grid pulih pukul 10:12, waktu tercepat diizinkannya paralel ulang dengan tunda 5 menit adalah pukul 10:17. Latihan: hitung jam paralel ulang bila grid stabil pukul 14:28 dengan tunda 300 s.</p>
  <h4>Batas Cakupan</h4><p>Koordinasikan dengan operator gardu induk sebelum menutup CB PCC.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pemulihan darurat.</p>
  <h4>Kesalahan umum</h4><p>Menutup CB PCC tanpa menunggu konfirmasi stabilitas utilitas.</p>
  </details>
  <details>
  <summary><h3>E. Uji Simulasi Blackout Berkala</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji simulasi blackout berkala pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadwalkan latihan transisi grid-ke-island dan evaluasi waktu pemulihan.</p>
  <h4>Poin bahasan</h4><p>Uji berkala 6–12 bulan sekali memastikan baterai DC, katup bahan bakar, dan logika PLC tetap andal [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_recovery waktu pemulihan total (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat deviasi tegangan dan frekuensi minimum selama transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Target pemulihan 10 menit dengan pencapaian aktual 7,5 menit memberi margin 2,5 menit. Latihan: hitung persentase margin bila target 12 menit dan aktual 9,6 menit.</p>
  <h4>Batas Cakupan</h4><p>Lakukan di luar jam beban puncak produksi.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemeliharaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menguji skema transfer sejak komisioning awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengujian dan Komisioning Generator Distribusi 20 kV</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum protokol uji pabrik, uji pra-paralel, dan uji fungsi relai proteksi interkoneksi.</p>
  <details>
  <summary><h3>A. Uji Tahanan Isolasi (IR/PI) dan Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji tahanan isolasi (ir/pi) dan tegangan tinggi pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi integritas belitan stator, rotor, dan kabel 20 kV sebelum energisasi.</p>
  <h4>Poin bahasan</h4><p>PI minimal 2,0 mengindikasikan isolasi kering dan layak menerima tegangan kerja [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>R_1min, R_10min (MΩ), PI.</p>
  <h4>Rumus &amp; prosedur</h4><p>PI = R_10min / R_1min.</p>
  <h4>Contoh &amp; latihan</h4><p>Stator 6,3 kV mencatat R_1min = 500 MΩ dan R_10min = 1.250 MΩ sehingga PI = 2,50. Latihan: hitung PI bila R_1min = 380 MΩ dan R_10min = 720 MΩ.</p>
  <h4>Batas Cakupan</h4><p>Lakukan pembuangan muatan (discharge) setelah pengujian DC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat uji tanpa beban Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor kelembapan udara dan suhu saat uji.</p>
  </details>
  <details>
  <summary><h3>B. Uji Injeksi Sekunder Relai Interkoneksi (27/59/81/67/87G)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji injeksi sekunder relai interkoneksi (27/59/81/67/87g) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap relai bekerja sesuai ambang pickup dan waktu tunda desain.</p>
  <h4>Poin bahasan</h4><p>Uji injeksi menggunakan alat uji relai terkalibrasi dengan dokumentasi kurva waktu [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_test, t_ukur (s), toleransi error (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Error waktu dan pickup lazimnya harus di bawah ±5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Relai 27 ber-setelan 17,0 kV (sekunder 93,5 V) bekerja di 92,8 V sehingga deviasi = -0,75% (lulus). Latihan: evaluasi bacaan 96,0 V pada setelan 93,5 V.</p>
  <h4>Batas Cakupan</h4><p>Simpan berita acara uji untuk inspeksi utilitas.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setelan tanpa memperbarui file konfigurasi backup.</p>
  </details>
  <details>
  <summary><h3>C. Uji Fungsi Anti-Islanding dan Trip DTT</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji fungsi anti-islanding dan trip dtt pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi waktu pemutusan aktual CB interkoneksi saat jalur GI dibuka.</p>
  <h4>Poin bahasan</h4><p>Pengukuran total mencakup waktu relai, media komunikasi, dan pembukaan mekanis CB [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_total waktu buka aktual (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan t_total di bawah batas waktu kontrak interkoneksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji lapangan mencatat sinyal DTT hingga CB terbuka penuh sebesar 112 ms (batas 200 ms, margin 88 ms). Latihan: hitung margin bila aktual 145 ms.</p>
  <h4>Batas Cakupan</h4><p>Dilakukan pada simulasi beban ringan.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji sinyal kontak tanpa benar-benar membuka CB utama.</p>
  </details>
  <details>
  <summary><h3>D. Uji Beban Bertahap (25%, 50%, 75%, 100%) dan Kenaikan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji beban bertahap (25%, 50%, 75%, 100%) dan kenaikan suhu pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau kestabilan termal stator, bantalan, dan trafo step-up selama operasi kontinu.</p>
  <h4>Poin bahasan</h4><p>Catat pembacaan RTD stator, suhu minyak/belitan trafo, dan getaran pada tiap tingkat beban [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>T_max suhu puncak (°C), ΔT kenaikan (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Stabilitas tercapai bila perubahan suhu di bawah 1 K per jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu stator stabil di 118 °C pada ambien 38 °C sehingga kenaikan suhu ΔT = 80 K (di bawah batas kelas F 105 K). Latihan: evaluasi suhu 149 °C pada ambien 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Uji beban 110% selama 1 jam sesuai kontrak bila disyaratkan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 15 (pemeliharaan).</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri uji beban setelah 30 menit saja.</p>
  </details>
  <details>
  <summary><h3>E. Uji Pelepasan Beban (Load Rejection Test)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji pelepasan beban (load rejection test) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kinerja governor dan AVR menahan lonjakan kecepatan dan tegangan.</p>
  <h4>Poin bahasan</h4><p>Pelepasan 50% dan 100% beban harus tidak memicu trip overspeed mekanis [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Δn_max lonjakan kecepatan (%), ΔV_max lonjakan tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target umum: Δn_max di bawah 10%–12% dan kembali stabil dalam 5–10 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban 100% dilepas pada 1.500 rpm, kecepatan melonjak ke 1.635 rpm (+9,0%). Latihan: hitung lonjakan persen bila kecepatan puncak 1.680 rpm.</p>
  <h4>Batas Cakupan</h4><p>Pastikan proteksi overspeed terkalibrasi sebelum pengujian.</p>
  <h4>Keterkaitan</h4><p>Tahap akhir sebelum serah terima komersial.</p>
  <h4>Kesalahan umum</h4><p>Melakukan load rejection 100% tanpa kesiapan pemadam/LOTO darurat.</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi As-Built dan Serah Terima Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dokumentasi as-built dan serah terima operasi pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum gambar satu garis, lembar setelan relai, dan data baseline pengujian.</p>
  <h4>Poin bahasan</h4><p>Dokumen baseline mempermudah investigasi gangguan dan audit pemeliharaan bertahun-tahun kemudian [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>SLD, daftar setelan relai, laporan FAT/SAT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan dalam bentuk digital dan cetak di ruang kontrol gardu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 15 dokumen komisioning wajib, ketersediaan 14 dokumen menunjukkan kelengkapan 93,3%; 1 dokumen kurang wajib dilengkapi sebelum COD. Latihan: hitung kelengkapan bila 12 dari 15 selesai.</p>
  <h4>Batas Cakupan</h4><p>Perbarui tiap kali ada perubahan rasio CT atau tap trafo.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pengujian.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setelan relai aktual berbeda dengan dokumen gambar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemeliharaan Preventif dan Diagnostik Prediktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas jadwal inspeksi rutin, perawatan sistem pendingin, dan analisis tren minyak trafo step-up.</p>
  <details>
  <summary><h3>A. Jadwal Inspeksi Berkala Generator dan Switchgear 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis jadwal inspeksi berkala generator dan switchgear 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur interval bulanan, tahunan, dan overhaul besar unit pembangkit distribusi.</p>
  <h4>Poin bahasan</h4><p>Pemeliharaan terjadwal menekan unplanned outage dan memperpanjang usia isolasi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>PM preventive maintenance, MTTR waktu rata-rata perbaikan (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan jadwal terhadap jam operasi (running hours) dan jumlah start.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit yang beroperasi 7.200 jam/tahun dengan interval servis minor 1.500 jam menjalani 4,8 kali servis per tahun (bulatkan ke atas 5 kali atau sesuaikan jadwal). Latihan: hitung untuk 6.000 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Rujuk jadwal resmi OEM penggerak mula.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 15B (termografi).</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian filter udara saat ruang mesin berdebu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Termografi Inframerah pada Terminasi Kabel dan Busbar</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis termografi inframerah pada terminasi kabel dan busbar pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi sambungan longgar atau korosi melalui pemetaan panas tanpa memutus beban.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu ΔT di atas 15 °C dibanding fasa sehat mengindikasikan resistansi kontak tinggi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT beda suhu antar-fasa (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemindaian pada beban minimal 50% agar hotspot terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Terminasi kabel fasa R tercatat 78 °C sementara fasa S 56 °C dan fasa T 55 °C; selisih maksimum ΔT = 23 °C (perlu perbaikan segera). Latihan: evaluasi bacaan 62 °C, 58 °C, 59 °C.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan pengaturan emisivitas permukaan logam mengilap.</p>
  <h4>Keterkaitan</h4><p>Mencegah kebakaran panel 20 kV.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemindaian saat panel sedang berbeban sangat ringan 5%.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Gas Terlarut (DGA) dan Uji BDV Minyak Trafo Step-Up</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis analisis gas terlarut (dga) dan uji bdv minyak trafo step-up pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau kesehatan isolasi kertas dan minyak trafo secara berkala.</p>
  <h4>Poin bahasan</h4><p>Peningkatan gas hidrogen (H₂), metana (CH₄), atau asetilen (C₂H₂) menandakan busur api atau hotspot internal [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>BDV tegangan tembus (kV), ppm konsentrasi gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>BDV minyak trafo 20 kV dalam operasi umumnya dijaga di atas 40–50 kV (gap 2,5 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran BDV menurun dari 62 kV menjadi 44 kV (−29,0%) sehingga diperlukan filtrasi/purifikasi minyak segera. Latihan: hitung persen penurunan dari 58 kV ke 39 kV.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi lanjutan menggunakan metode Duval Triangle.</p>
  <h4>Keterkaitan</h4><p>Melindungi aset trafo Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menunggu BDV jatuh di bawah 25 kV sebelum merencanakan pemurnian.</p>
  </details>
  <details>
  <summary><h3>D. Perawatan Sistem Eksitasi, Dioda Putar, dan AVR</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis perawatan sistem eksitasi, dioda putar, dan avr pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kegagalan tiba-tiba tegangan akibat debu konduktif atau koneksi getar.</p>
  <h4>Poin bahasan</h4><p>Bersihkan papan AVR dan periksa kekencangan terminasi PMG serta varistor pelindung dioda [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>R_diode resistansi maju/balik dioda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dioda sehat menunjukkan konduksi satu arah dan terbuka di arah sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 6 dioda jembatan tiga fasa, 1 dioda short meningkatkan arus eksiter lebih dari 30% dan harus segera diganti bersama pengecekan snubber. Latihan: hitung kenaikan bila arus 4,5 A melonjak ke 6,3 A.</p>
  <h4>Batas Cakupan</h4><p>Hanya dilakukan dalam kondisi mesin diam dan LOTO.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti satu dioda rusak tanpa memeriksa penyebab lonjakan tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Indikator Keandalan (EAF, EFOR, dan Availabilitas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis evaluasi indikator keandalan (eaf, efor, dan availabilitas) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur performa ketersediaan pembangkit distribusi untuk pelaporan kontrak energi.</p>
  <h4>Poin bahasan</h4><p>Availabilitas tinggi memastikan pendapatan dan keandalan pasokan listrik pelanggan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>EAF Equivalent Availability Factor (%), EFOR Equivalent Forced Outage Rate (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Availabilitas = ((Total jam − Jam gangguan − Jam PM) / Total jam) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam setahun (8.760 jam), unit mengalami gangguan 120 jam dan PM 240 jam sehingga availabilitas = (8.760−360) ÷ 8.760 = 95,89%. Latihan: hitung availabilitas bila gangguan 200 jam dan PM 300 jam.</p>
  <h4>Batas Cakupan</h4><p>Indikator ekonomi rinci di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemeliharaan ke studi kasus Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pemadaman terencana sebagai EFOR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: PLTD 3×2 MVA Terhubung ke Penyulang 20 kV</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan perhitungan kapasitas, trafo step-up, sinkronisasi, dan proteksi untuk PLTD skala sedang.</p>
  <details>
  <summary><h3>A. Profil Beban, Kapasitas Total, dan Pemilihan Trafo</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis profil beban, kapasitas total, dan pemilihan trafo pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang konfigurasi 3 unit paralel 2 MVA, 400 V menuju bus 20 kV.</p>
  <h4>Poin bahasan</h4><p>Tiga unit paralel memberi fleksibilitas N−1 untuk menjaga pasokan saat satu unit diservis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>S_unit 2,0 MVA, S_total 6,0 MVA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih trafo step-up 2×4,0 MVA atau 3×2,5 MVA sesuai skema keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus total sisi 20 kV saat ketiga unit beroperasi penuh (6,0 MVA) adalah I = 6.000 ÷ (√3 × 20) = 173,2 A. Latihan: hitung arus pada beban 2 unit (4,0 MVA).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus parametris ilustratif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu trafo 6 MVA tunggal tanpa mempertimbangkan titik kegagalan tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Arus Hubung Singkat dan Pemilihan Switchgear</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis perhitungan arus hubung singkat dan pemilihan switchgear pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rating pemutusan CB 20 kV dengan kontribusi gabungan 3 unit.</p>
  <h4>Poin bahasan</h4><p>Kontribusi arus ketiga unit dijumlahkan dengan arus hubung singkat jaringan PLN 20 kV [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_sc,PLN, I_sc,3unit (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_sc,tot = I_sc,PLN + I_sc,3unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila I_sc,PLN = 9,2 kA dan tiap unit (2 MVA, X''_d+X_tx = 0,20 pu) menyumbang 0,29 kA, maka total ≈ 10,07 kA (aman di bawah CB 16 kA). Latihan: hitung bila 1 unit tambahan dipasang.</p>
  <h4>Batas Cakupan</h4><p>Asumsi penjumlahan skalar konservatif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan evaluasi arus tahan termal 1 detik kabel.</p>
  </details>
  <details>
  <summary><h3>C. Setelan Droop Frekuensi dan Pembagian Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis setelan droop frekuensi dan pembagian beban pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur beban proporsional ketika dua unit berbeda tingkat efisiensi dijalankan.</p>
  <h4>Poin bahasan</h4><p>Setelan droop 4% seragam menjaga pembagian kW dan kVAr tetap seimbang sepanjang hari [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_nl 51,0 Hz, droop 4%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada f_sys = 50,0 Hz, tiap unit 1,6 MW memikul 800 kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga unit masing-masing 1.600 kW (PF 0,80) berjalan pada beban total 3.600 kW; beban merata tiap unit adalah 1200 kW (75%). Latihan: hitung arus per unit pada 400 V.</p>
  <h4>Batas Cakupan</h4><p>Pada mode grid paralel, f_sys dikunci 50 Hz.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan 3 unit di beban 25% yang boros bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Proteksi 51V, 32, 81O/81U, dan 59N</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis koordinasi proteksi 51v, 32, 81o/81u, dan 59n pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas koordinasi waktu proteksi unit terhadap pemutus PCC.</p>
  <h4>Poin bahasan</h4><p>Pemutus unit bekerja lebih cepat daripada pemutus incoming PCC agar gangguan lokal tidak memutus seluruh PLTD [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>CTI = 0,30 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan waktu trip dari cabang terjauh menuju PCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika relai 51V unit disetel 0,35 s dan CTI = 0,30 s, maka relai incoming PCC disetel minimum 0,65 s. Latihan: hitung waktu PCC bila unit 0,45 s.</p>
  <h4>Batas Cakupan</h4><p>Setelan akhir diverifikasi simulasi ETAP/DIgSILENT.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Tidak memasang relai daya balik 32 pada PLTD paralel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Evaluasi Kepatuhan Grid Code</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ringkasan evaluasi kepatuhan grid code pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemenuhan syarat tegangan, harmonisa, dan anti-islanding.</p>
  <h4>Poin bahasan</h4><p>Seluruh parameter utama (PF, ΔV, t_trip) diverifikasi lulus sebelum izin operasi komersial [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 5 aspek kepatuhan utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: rentang PF, ΔV ≤ ±5%, anti-islanding ≤ 2 s, THD ≤ 5%, DTT aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan tegangan ujung penyulang terukur +3,1% (di bawah batas +5,0%, margin 1,9%). Latihan: evaluasi margin bila kenaikan aktual +4,6%.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi teknis non-komersial.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke studi kasus 2 (PLTM).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji DTT sebelum pengoperasian penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: PLTM 4,5 MW pada Penyulang Pedesaan Panjang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan kenaikan tegangan ekstrem dan proteksi pada pembangkit mikrohidro di ujung penyulang.</p>
  <details>
  <summary><h3>A. Evaluasi Profil Tegangan Penyulang 18 km</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis evaluasi profil tegangan penyulang 18 km pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan tegangan ketika PLTM menyuntikkan daya penuh saat beban lokal rendah.</p>
  <h4>Poin bahasan</h4><p>Penyulang pedesaan berpenampang kecil memiliki resistansi R besar sehingga rawan tegangan lebih [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>L = 18 km, r = 0,25 Ω/km, R = 4,5 Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV ≈ P × R / V².</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan R = 4,5 Ω dan injeksi 4,5 MW (Q = 0), kenaikan tegangan ΔV ≈ 4,5×10⁶ × 4,5 ÷ 20.000² = 5,06% (melampaui batas 5%). Latihan: hitung ΔV bila injeksi dibatasi 3,5 MW.</p>
  <h4>Batas Cakupan</h4><p>Diperparah saat beban pedesaan turun malam hari.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menyambung PLTM penuh tanpa studi tegangan beban minimum.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Penyerapan VAr Melalui Volt-VAr AVR</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis solusi penyerapan var melalui volt-var avr pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kenaikan tegangan menggunakan kapasitas under-excited generator.</p>
  <h4>Poin bahasan</h4><p>Penyerapan Q negatif memangkas kenaikan tegangan di penyulang berimpedansi campuran [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>X = 0,32 Ω/km (5,76 Ω), Q = −1,8 MVAr.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV = (P R + Q X) / V².</p>
  <h4>Contoh &amp; latihan</h4><p>Saat PLTM menyerap Q = −1,8 MVAr, komponen Q×X menurunkan tegangan sebesar 2,59% sehingga ΔV bersih turun menjadi 2,47%. Latihan: hitung ΔV bila Q = −1,2 MVAr.</p>
  <h4>Batas Cakupan</h4><p>Pastikan titik kerja tetap berada di dalam batas UEL.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi batas kestabilan rotor saat menyerap VAr tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Tegangan Generator 6,3 kV dan Trafo 6 MVA</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pemilihan tegangan generator 6,3 kv dan trafo 6 mva pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan rating generator hidro kutub menonjol terhadap beban penuh PF 0,85.</p>
  <h4>Poin bahasan</h4><p>Generator 4,5 MW pada PF 0,85 membutuhkan daya semu minimum 5,29 MVA sehingga dipilih trafo 6 MVA [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>S_gen = 4,5 / 0,85 = 5,29 MVA.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_LV = S / (√3 × 6,3) dan I_HV = S / (√3 × 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Arus sisi generator 6,3 kV adalah 485,2 A, sedangkan sisi 20 kV hanya 152,8 A. Latihan: hitung arus bila tegangan generator dipilih 11 kV.</p>
  <h4>Batas Cakupan</h4><p>Rujuk dimensi transportasi jalan pegunungan untuk trafo.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai trafo 5 MVA yang terus-menerus overload.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Anti-Islanding dan Recloser Jaringan Pedesaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi anti-islanding dan recloser jaringan pedesaan pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang proteksi ROCOF + DTT karena penyulang rawan gangguan pohon dan petir.</p>
  <h4>Poin bahasan</h4><p>Keberadaan recloser otomatis 3 kali percobaan menuntut pemutusan cepat PLTM sebelum reclose pertama [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_reclose = 0,8 s, t_DG = 0,35 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sediakan dead-line check di recloser penyulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Margin pengaman antara trip PLTM (0,35 s) dan reclose (0,80 s) adalah 0,45 s. Latihan: evaluasi margin bila t_reclose = 0,60 s.</p>
  <h4>Batas Cakupan</h4><p>Saluran petir harus dilengkapi arrester kelas distribusi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koordinasi recloser penyulang pedesaan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Evaluasi Kinerja Tahunan PLTM</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ringkasan evaluasi kinerja tahunan pltm pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai faktor kapasitas (Capacity Factor) dan rugi saluran setelah mitigasi.</p>
  <h4>Poin bahasan</h4><p>Optimalisasi tegangan dan pengendalian rugi memaksimalkan penjualan energi bersih tahunan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>CF capacity factor (%), E_thn energi (MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>CF = E_thn / (P_nom × 8.760) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTM 4,5 MW yang memproduksi 24.500 MWh/tahun memiliki CF = 24.500 ÷ (4,5 × 8.760) = 62,2%. Latihan: hitung CF bila produksi 27.600 MWh.</p>
  <h4>Batas Cakupan</h4><p>Musim kemarau menurunkan debit air dan output.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke studi kasus 3 (pembangkit biogas/kogen).</p>
  <h4>Kesalahan umum</h4><p>Memproyeksikan produksi tahunan dengan asumsi CF 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 3: Kogenerasi Biogas/Biomassa di Pabrik Sawit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas generator sinkron yang beroperasi hibrida bersama jaringan PLN dan beban pabrik fluktuatif.</p>
  <details>
  <summary><h3>A. Karakteristik Beban Pabrik Sawit dan Surplus Ekspor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis karakteristik beban pabrik sawit dan surplus ekspor pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kebutuhan uap, daya aktif proses, dan kelebihan daya untuk diekspor ke 20 kV.</p>
  <h4>Poin bahasan</h4><p>Fluktuasi start motor sterilizer dan screw press menuntut dukungan cadangan daya reaktif lokal [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_gen, P_mill, P_exp (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_exp = P_gen − P_mill.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat turbin biogas menghasilkan 3.200 kW dan beban pabrik 1.950 kW, surplus ekspor ke 20 kV adalah 1250 kW. Latihan: hitung surplus bila beban pabrik naik menjadi 2.650 kW.</p>
  <h4>Batas Cakupan</h4><p>Tergantung ketersediaan bahan baku tandan/POME.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan proteksi ekspor/impor saat beban pabrik turun tiba-tiba.</p>
  </details>
  <details>
  <summary><h3>B. Mitigasi Kedip Tegangan dari Motor Proses Besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis mitigasi kedip tegangan dari motor proses besar pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dukungan daya reaktif generator saat motor berdaya besar start DOL.</p>
  <h4>Poin bahasan</h4><p>Generator sinkron ber-AVR cepat membantu menekan kedip tegangan bus pabrik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_dip kedip tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan margin MVA untuk menyuplai lonjakan arus reaktif start.</p>
  <h4>Contoh &amp; latihan</h4><p>Lonjakan start 1.200 kVAr di bus 400 V (X_sys = 0,012 Ω) menyebabkan kedip ΔV ≈ 1.200.000 × 0,012 ÷ 400² = 9,0%. Latihan: hitung ΔV bila dukungan generator memangkas X_sys ke 0,009 Ω.</p>
  <h4>Batas Cakupan</h4><p>Koordinasikan dengan soft starter pada motor terbesar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan bank kapasitor lambat untuk meredam kedip start.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Pengalihan Otomatis ke Mode Pulau (Island)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi pengalihan otomatis ke mode pulau (island) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertahankan proses pabrik tetap hidup ketika jaringan 20 kV PLN padam.</p>
  <h4>Poin bahasan</h4><p>Relai frekuensi dan ROCOF melepas CB PCC sambil mempertahankan beban prioritas pabrik [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_island waktu pemisahan (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban non-kritis dilepas oleh UFLS saat transfer.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemisahan PCC berlangsung dalam 180 ms dan pelepasan 2 motor bantu 450 kW menjaga frekuensi minimum di 49,3 Hz (di atas trip 48,0 Hz). Latihan: hitung margin frekuensi terhadap trip 48,0 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pastikan governor beralih halus ke mode isochronous.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6B dan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Memutus seluruh pabrik setiap kali grid eksternal kedip singkat.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Harmonisa dan Kompensasi PF Gabungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kontrol harmonisa dan kompensasi pf gabungan pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga faktor daya PCC di atas 0,90 untuk menghindari penalti utilitas.</p>
  <h4>Poin bahasan</h4><p>Pabrik dengan banyak VFD membutuhkan koordinasi AVR generator dan filter pasif [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_PCC faktor daya di titik ukur PLN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan Q_gen agar daya reaktif impor mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban pabrik menyerap 1.200 kVAr dan generator menyuplai 950 kVAr, impor kVAr dari PLN tersisa 250 kVAr. Latihan: hitung PF_PCC bila impor P = 800 kW.</p>
  <h4>Batas Cakupan</h4><p>Ukur TDD di PCC secara berkala.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan generator PF 1,0 ketika pabrik dikenai denda kVArh.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Penghematan Biaya Energi Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis evaluasi penghematan biaya energi tahunan pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reduksi tagihan listrik melalui pemanfaatan daya internal.</p>
  <h4>Poin bahasan</h4><p>Kombinasi pengurangan impor kWh dan penghindaran denda PF memberikan payback menarik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_hemat (MWh/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan = ΔE_hemat × tarif rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian impor 8.400 MWh/tahun dengan tarif Rp1.100/kWh menghasilkan penghematan bruto Rp9.240 juta/tahun. Latihan: hitung untuk 6.500 MWh/tahun pada tarif Rp1.200/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya O&M dan depresiasi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus industri.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penghematan tanpa menyertakan rugi trafo dan beban bantu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Spesifikasi Teknis, Standar, dan Manajemen Risiko</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum penyusunan dokumen tender generator distribusi, standar wajib, dan identifikasi risiko proyek.</p>
  <details>
  <summary><h3>A. Daftar Periksa Lembar Data Generator 0,4–20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis daftar periksa lembar data generator 0,4–20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan parameter elektrikal, mekanis, eksitasi, dan antarmuka grid dalam satu tabel spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi lengkap mencegah ketidaksesuaian standar antara pembeli dan pemasok [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>kVA, V, f, PF, X''_d, SCR, kelas isolasi, IP, tipe AVR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan syarat kepatuhan IEEE 1547-2018 dan kurva kapabilitas P-Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar data standar memuat 14 parameter kunci; kelengkapan 13 parameter memberi skor 92,9% (1 parameter hilang wajib dilengkapi). Latihan: hitung skor untuk 11 dari 14 parameter.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti kontrak hukum pengadaan.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1–18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencantumkan kVA dan tegangan tanpa parameter reaktansi.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Standar Resmi (IEEE 1547, IEC 60034, PUIL 2020)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pemetaan standar resmi (ieee 1547, iec 60034, puil 2020) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks standar wajib untuk desain, instalasi, uji, dan interkoneksi.</p>
  <h4>Poin bahasan</h4><p>Setiap standar mengatur domain spesifik: mesin (IEC 60034), interkoneksi (IEEE 1547), dan instalasi lokal (PUIL 2020) [S3] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 60034, IEEE 1547, PUIL 2020, IEEE C37.95.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan edisi terbaru digunakan dalam dokumen kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 dokumen acuan utama proyek, 3 menggunakan standar internasional (75%) dan 1 standar nasional (25%). Latihan: petakan satu standar untuk tiap tahap desain, instalasi, dan uji.</p>
  <h4>Batas Cakupan</h4><p>Peraturan lokal selalu menjadi acuan tertinggi bila terjadi perbedaan.</p>
  <h4>Keterkaitan</h4><p>Menunjang audit keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Mengutip edisi standar usang yang sudah ditarik.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Risiko Teknis dan Mitigasi Proyek</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis identifikasi risiko teknis dan mitigasi proyek pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan risiko kegagalan sinkronisasi, kenaikan tegangan, dan trip anti-islanding palsu.</p>
  <h4>Poin bahasan</h4><p>Setiap risiko dinilai berdasarkan dampak dan peluang terjadinya untuk menetapkan mitigasi dini [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>RPN indeks risiko = Peluang × Dampak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan mitigasi untuk skor risiko tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Risiko salah-sinkronisasi (Peluang 2 × Dampak 5 = 10) ditekan dengan auto-synchronizer + synchrocheck menjadi Peluang 1 × Dampak 5 = 5. Latihan: hitung penurunan persen skor risiko.</p>
  <h4>Batas Cakupan</h4><p>Kualitatif-kuantitatif sederhana.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menunda studi koordinasi proteksi hingga tahap konstruksi selesai.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Kepatuhan untuk Izin Operasi Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dokumentasi kepatuhan untuk izin operasi utilitas pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun paket teknis untuk pemeriksaan dan persetujuan paralel resmi.</p>
  <h4>Poin bahasan</h4><p>Paket mencakup SLD, studi hubung singkat, studi aliran daya, koordinasi relai, dan rencana uji komisioning [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>5 dokumen wajib paket pengajuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selaraskan nomenklatur bus dan CB dengan penomoran utilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Peninjauan 5 dokumen yang memerlukan revisi 2 putaran dengan waktu 5 hari/putaran memakan 10 hari kerja. Latihan: hitung total hari bila 3 putaran.</p>
  <h4>Batas Cakupan</h4><p>Jadwal perizinan bervariasi antar-wilayah.</p>
  <h4>Keterkaitan</h4><p>Memperlancar jadwal COD.</p>
  <h4>Kesalahan umum</h4><p>Mengajukan dokumen tanpa tanda tangan tenaga ahli bersertifikat.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pra-Energisasi (Pre-Energization Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis daftar periksa pra-energisasi (pre-energization checklist) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh uji kelistrikan dan mekanis lulus sebelum penutupan CB pertama.</p>
  <h4>Poin bahasan</h4><p>Pengecekan independen meminimalkan risiko kecelakaan saat energisasi gardu 20 kV [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>10 item keselamatan pra-energisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib ditandatangani oleh tim komisioning dan pengawas operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 9 dari 10 item terpenuhi dan 1 item pentanahan belum lulus, status adalah HOLD (90%) hingga item tersebut tuntas. Latihan: tentukan status untuk 10/10 item lulus.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengesampingkan izin kerja harian.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke bab penutup Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melakukan energisasi pertama tanpa membersihkan alat kerja di dalam panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Integrasi Masa Depan: Mikrogrid, Baterai, dan Smart Distribution</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memetakan peran generator sinkron bersama BESS dan kendali modern pada sistem distribusi 20 kV.</p>
  <details>
  <summary><h3>A. Hibridisasi Generator Sinkron dengan BESS (Baterai)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis hibridisasi generator sinkron dengan bess (baterai) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan baterai untuk menyerap lonjakan beban cepat dan menjaga efisiensi mesin.</p>
  <h4>Poin bahasan</h4><p>Kombinasi BESS dan generator menekan jam operasi beban rendah dan menghemat bahan bakar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>P_BESS (MW), E_BESS (MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Durasi penuh t = E_BESS / P_BESS.</p>
  <h4>Contoh &amp; latihan</h4><p>BESS 1,5 MW / 3,0 MWh sanggup memasok puncak selama 2,0 jam untuk menunda penyalaan unit PLTD kedua. Latihan: hitung durasi untuk 2,0 MW / 5,0 MWh.</p>
  <h4>Batas Cakupan</h4><p>Topologi inverter grid-forming dirinci di buku elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Menutup evolusi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang BESS tanpa koordinasi kurva droop terhadap generator.</p>
  </details>
  <details>
  <summary><h3>B. Peran Inersia Alami Generator di Era Inverter-Based Resources</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis peran inersia alami generator di era inverter-based resources pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan nilai tambah massa putar generator saat penetrasi PLTS meningkat.</p>
  <h4>Poin bahasan</h4><p>Generator sinkron memberikan respons inersia seketika dan arus hubung singkat yang membantu proteksi [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>H_eq inersia ekuivalen sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>H_eq = Σ(H_i S_i) / ΣS_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem gabungan generator 4 MVA (H = 2,5 s) dan PLTS 4 MVA (H = 0 s) memiliki H_eq = (2,5×4 + 0×4) ÷ 8 = 1,25 s. Latihan: hitung H_eq bila kapasitas generator 6 MVA.</p>
  <h4>Batas Cakupan</h4><p>Synthetic inertia inverter modern mulai berkembang sebagai pelengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9B (ROCOF).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sumber MW memiliki kontribusi inersia sama.</p>
  </details>
  <details>
  <summary><h3>C. Automasi Distribusi (ADMS) dan Optimasi Daya Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis automasi distribusi (adms) dan optimasi daya reaktif pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan pengaturan Q generator ke sistem manajemen jaringan otomatis.</p>
  <h4>Poin bahasan</h4><p>Optimasi terpusat menyelaraskan seluruh DG, kapasitor, dan OLTC untuk meminimalkan rugi total [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_loss penurunan rugi (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rugi jaringan sebelum dan sesudah optimasi ADMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika optimasi Volt-VAr menurunkan rugi penyulang dari 145 kW menjadi 112 kW, penghematan adalah 33 kW (22,8%). Latihan: hitung penghematan persen dari 180 kW ke 144 kW.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan komunikasi dua arah andal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kontrol terpusat tanpa fallback otomatis saat komunikasi putus.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Emisi dan Transisi Bahan Bakar (Biogas/Biodiesel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis evaluasi emisi dan transisi bahan bakar (biogas/biodiesel) pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penurunan intensitas karbon pembangkit distribusi berbasis bahan bakar terbarukan.</p>
  <h4>Poin bahasan</h4><p>Penggantian sebagian diesel fosil ke biodiesel atau biogas memangkas emisi CO₂ siklus hidup [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>EF faktor emisi (kg CO₂/kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Emisi = E_produksi × EF.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTMG biogas 3 MW memproduksi 18.000 MWh/tahun menggantikan diesel (EF = 0,72 kg/kWh) sehingga menurunkan emisi sekitar 12.960 ton CO₂/tahun. Latihan: hitung untuk 12.000 MWh/tahun.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan LCA penuh berada di bidang ilmu lingkungan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan perawatan minyak pelumas akibat sulfur biogas.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Integrasi Cepat Desain Unit 2,5 MVA pada 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis contoh integrasi cepat desain unit 2,5 mva pada 20 kv pada generator distribusi 0,4–20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alur desain numerik ringkas dari daya poros hingga setelan arus PCC.</p>
  <h4>Poin bahasan</h4><p>Integrasi berurutan memverifikasi konsistensi P, S, arus LV/HV, rating trafo, dan proteksi dasar [S1] [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out 2,0 MW, PF 0,80 lagging, V_gen 6,3 kV, V_PCC 20 kV.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = P / PF, I = S / (√3 V), S_tx ≥ 1,10 × S.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penggerak menghasilkan P = 2,0 MW (PF 0,80) → S = 2,50 MVA; arus sisi 6,3 kV = 229,1 A; arus sisi 20 kV = 72,2 A; pilih trafo step-up standar 3,15 MVA. Latihan: hitung ulang arus kedua sisi untuk P = 3,2 MW pada PF 0,85.</p>
  <h4>Batas Cakupan</h4><p>Angka hanya sebagai ilustrasi verifikasi terpadu.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Melompati pengecekan arus sisi 20 kV dan batas PCC sebelum rilis desain.</p>
  </details>
</details>

