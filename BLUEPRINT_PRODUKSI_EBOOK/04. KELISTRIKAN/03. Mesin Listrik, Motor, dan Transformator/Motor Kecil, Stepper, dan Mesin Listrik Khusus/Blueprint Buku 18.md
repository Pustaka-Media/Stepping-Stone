<h1>Motor AC Universal: Mesin Cuci dan Vacuum</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Universal motor (series wound, AC/DC); high speed (10.000-20.000 rpm); torque; aplikasi vacuum cleaner; mesin cuci; blender; mixer. TIDAK membahas motor induksi (di rumpun Motor dan Generator Induksi), motor PMDC bersikat (Buku 15), motor stepper (Buku 16), motor servo closed-loop (Buku 17), BLDC (Buku 19), motor linear (Buku 20), maupun synchro/resolver (Buku 21).</p>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN &bull; Cabang 03. Mesin Listrik, Motor, dan Transformator &bull; Rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus &bull; Buku 18.</p>
<p><strong>Ringkasan Arsitektur:</strong> Cetak biru standar produksi yang mengulas prinsip kerja motor seri AC/DC berkecepatan ultra-tinggi, konstruksi laminasi penuh dan sikat karbon AC, rangkaian ekuivalen fasor dan faktor daya, kurva hiperbolik torsi&ndash;kecepatan dan arus starting, rugi daya dan kelas isolasi IEC 60335, peredaman EMI/RFI, kendali fase TRIAC dan closed-loop tachometer, tiga kelompok aplikasi utama (vacuum, mesin cuci, blender/mixer/perkakas), mekanika bantalan &amp; balancing, diagnostik servis aman, hingga proyek integrasi penggerak vacuum 1.000 W.</p>
<ul>
<li>Bab 1: Prinsip Kerja Motor AC Universal (Seri AC/DC) (5 subbab)</li>
<li>Bab 2: Konstruksi Stator Laminasi dan Belitan Medan (5 subbab)</li>
<li>Bab 3: Jangkar, Belitan, Komutator, dan Sikat Karbon (5 subbab)</li>
<li>Bab 4: Rangkaian Ekuivalen AC vs DC dan Diagram Fasor (5 subbab)</li>
<li>Bab 5: Karakteristik Torsi–Kecepatan dan Arus Starting (5 subbab)</li>
<li>Bab 6: Rugi Daya, Efisiensi, dan Evaluasi Termal (5 subbab)</li>
<li>Bab 7: Reaksi Jangkar, Percikan Sikat, dan Emisi EMI/RFI (5 subbab)</li>
<li>Bab 8: Pengendalian Kecepatan TRIAC (Phase-Angle Control) (5 subbab)</li>
<li>Bab 9: Kendali Kecepatan Closed-Loop dengan Sensor Tachometer (5 subbab)</li>
<li>Bab 10: Keselamatan Listrik IEC 60335 dan Proteksi Motor (5 subbab)</li>
<li>Bab 11: Pengukuran, Uji Bangku, dan Karakterisasi (5 subbab)</li>
<li>Bab 12: Aplikasi Vacuum Cleaner: Turbin dan Aliran Udara (5 subbab)</li>
<li>Bab 13: Aplikasi Mesin Cuci: Kecepatan Ganda dan Spin Tinggi (5 subbab)</li>
<li>Bab 14: Aplikasi Blender, Mixer, dan Peralatan Dapur (5 subbab)</li>
<li>Bab 15: Aplikasi Perkakas Listrik Tangan (Bor, Gerinda, Gergaji) (5 subbab)</li>
<li>Bab 16: Bantalan, Getaran, Poros, dan Keseimbangan Mekanis (5 subbab)</li>
<li>Bab 17: Diagnosis Kerusakan, Servis Aman, dan Pemeliharaan (5 subbab)</li>
<li>Bab 18: Proyek Integrasi: Audit, Desain Pengendali, dan Uji Motor Universal (6 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Prinsip Kerja Motor AC Universal (Seri AC/DC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan motor DC seri dapat beroperasi pada catu daya AC maupun DC dan keunggulannya mencapai kecepatan sangat tinggi.</p>
  <details>
  <summary><h3>A. Mengapa Arah Torsi Tetap Searah pada Tegangan AC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembalikan serempak polaritas fluks stator dan arus jangkar tiap setengah siklus AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara matematis mengapa torsi rata-rata motor seri bernilai positif pada sumber sinus 50 Hz.</p>
  <h4>Poin bahasan</h4><p>Koneksi seri belitan medan dan jangkar [S1]; pembalikan arus I(t) dan fluks Φ(t) terjadi bersamaan setiap 10 ms (50 Hz) [S2]; torsi sebanding kuadrat arus T ∝ k·I² [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Motor universal: motor komutator belitan seri yang dirancang mampu beroperasi baik pada tegangan DC maupun AC satu fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>T(t) = K · Φ(t) · I_a(t) ≈ K_s · I(t)²; untuk arus sinus I(t) = √2·I_rms·sin(ωt), nilai rata-rata T_avg = K_s · I_rms².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tegangan jala-jala AC 220 V 50 Hz, arus berbalik arah 100 kali per detik; karena kedua kutub stator dan jangkar ikut terbalik bersamaan, hasil kali (−I)×(−I) = +I² tetap menghasilkan torsi searah. Jika I_rms naik dari 2,0 A menjadi 3,0 A, torsi rata-rata (sebelum saturasi besi) naik (3/2)² = 2,25 kali lipat. Latihan: Buktikan rasio perubahan T_avg apabila arus turun 20%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor induksi sangkar tupai (dibahas pada rumpun Motor dan Generator Induksi).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi konstruksi laminasi Bab 2 dan perbandingan AC vs DC Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira membalik kabel colokan AC di stopkontak akan membalik arah putaran motor universal.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Tinggi 10.000–20.000 rpm dan Kepadatan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa peralatan rumah tangga kompak (vacuum, blender, bor) mengandalkan motor universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan batas kecepatan sinkron motor induksi 2-kutub (3.000 rpm) terhadap kecepatan tinggi motor universal.</p>
  <h4>Poin bahasan</h4><p>Rentang kecepatan kerja khas 15.000–20.000 rpm [S4]; kebebasan motor komutator dari batas sinkron frekuensi jala-jala 50 Hz [S1]; pengurangan ukuran dan bobot drastis untuk daya keluaran yang sama [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan daya (W/kg): rasio daya mekanis keluaran terhadap massa total motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = T · ω (W); untuk daya tetap 600 W, menaikkan kecepatan dari 3.000 rpm ke 18.000 rpm (6×) memangkas torsi dan ukuran inti besi hingga ~1/6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum cleaner berdaya 1.000 W membutuhkan motor sangat kompak. Pada 3.000 rpm (motor induksi), torsi harus 1.000 / 314,2 = 3,18 N·m (berat &amp; besar). Pada 18.000 rpm (motor universal), torsi yang dibutuhkan hanya 1.000 / 1.885 = 0,53 N·m sehingga sangat ringan dan murah. Latihan: Hitung torsi yang dibutuhkan blender 450 W pada kecepatan 15.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor BLDC kecepatan tinggi (lihat Buku 19).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A. Terkait langsung dengan aplikasi vacuum (Bab 12) dan blender (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan daya motor universal langsung dengan motor induksi 50 Hz tanpa memperhitungkan kecepatan operasinya.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Kecepatan Berlebih (Runaway) Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat khas motor seri yang melesat sangat cepat ketika beban mekanis terlepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis hubungan ω ≈ V / (k·I) saat beban mendekati nol.</p>
  <h4>Poin bahasan</h4><p>Penurunan arus I menyebabkan fluks Φ menyusut sehingga E_b menuntut kecepatan melonjak ekstrem [S1]; risiko kerusakan mekanis bantalan dan terlepasnya kawat jangkar akibat gaya sentrifugal [S2]; peran kipas internal sebagai beban minimum alami [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Runaway speed: kondisi lonjakan kecepatan berbahaya saat torsi beban jatuh terlalu kecil pada motor seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = (V − I · R_tot) / (K · Φ); karena Φ ∝ I, ketika I → 0 maka ω → ∞ secara teoretis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal vacuum cleaner dibatasi aman pada ~22.000 rpm karena kipas turbin selalu memikul beban aerodinamis. Jika poros dilepas dari impeler atau sabuk penggerak mesin cuci putus tanpa proteksi tachometer/governor, kecepatan dapat melampaui 30.000 rpm dan menghancurkan komutator. Latihan: Jelaskan mengapa motor universal bor listrik atau blender selalu memiliki bilah kipas pendingin terpasang kaku di poros.</p>
  <h4>Batas Cakupan</h4><p>Faktor keamanan gaya sentrifugal rotor diulas lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A–1B. Penting untuk keselamatan operasi Bab 10 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menguji motor universal mesin cuci berdaya penuh tanpa beban mekanis atau tanpa kontroler pembatas kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan dengan Motor Induksi, PMDC, dan BLDC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi motor AC universal di antara alternatif penggerak peralatan rumah tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis motor yang tepat berdasarkan biaya, kebisingan, umur sikat, dan kebutuhan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Keunggulan universal: biaya produksi rendah, torsi start besar, operasi AC langsung 220 V tanpa rectifier [S3]; kelemahan: sikat aus, bising tinggi, emisi percikan EMI [S4]; pergeseran mesin cuci modern menuju motor BLDC/direct drive [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang umur khas motor universal peralatan rumah tangga sekitar 500–2.000 jam kerja akibat keausan sikat karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks 4 kriteria: kecepatan maks, torsi start, kebutuhan elektronik drive, dan umur pakai bebas perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blender dapur yang dipakai 5 menit/hari (~30 jam/tahun) sangat cocok dengan motor universal murah (umur pakai belasan tahun). Sebaliknya, mesin cuci front-loading premium yang menuntut hening dan efisiensi tinggi mulai beralih ke motor inverter BLDC/induksi. Latihan: Beri dua alasan mengapa vacuum cleaner portabel baterai kini memakai BLDC (Buku 19) alih-alih motor universal.</p>
  <h4>Batas Cakupan</h4><p>Topologi motor PMDC tegangan rendah dibahas di Buku 15 dan motor BLDC di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B. Membuka rincian konstruksi stator/rotor Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor universal untuk kipas angin kamar tidur yang beroperasi 10 jam nonstop setiap malam.</p>
  </details>
  <details>
  <summary><h3>E. Peta Batas Cakupan Buku 18</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan buku terhadap rumpun Mesin Listrik lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan alur belajar Bab 2–18 sesuai kebutuhan desain maupun servis peralatan rumah tangga.</p>
  <h4>Poin bahasan</h4><p>Batas cakupan: motor universal seri AC/DC, 10.000–20.000 rpm, torsi, vacuum cleaner, mesin cuci, blender, dan mixer [S4]; pengecualian eksplisit motor induksi AC, PMDC (Buku 15), Stepper (Buku 16), Servo (Buku 17), dan BLDC (Buku 19) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rumpun kerja: Motor Kecil, Stepper, dan Mesin Listrik Khusus pada Bidang 04. KELISTRIKAN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan belajar: Prinsip &amp; Konstruksi (Bab 1–3) → Analisis AC/DC &amp; Rugi (Bab 4–7) → Kendali &amp; Proteksi (Bab 8–11) → Aplikasi &amp; Diagnostik (Bab 12–18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi yang ingin memperbaiki pengatur kecepatan TRIAC pada bor/mixer langsung merujuk Bab 8–10, kemudian memeriksa pola keausan sikat pada Bab 17. Latihan: Tentukan lima bab prioritas untuk merancang pengendali putaran lembut (soft-start) vacuum cleaner 1.200 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instalasi listrik gedung atau PUIL (dibahas terpisah di cabang Instalasi dan Proteksi).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke Bab 2: Konstruksi Laminasi Stator dan Belitan Medan.</p>
  <h4>Kesalahan umum</h4><p>Mengira buku ini membahas perbaikan papan inverter AC 3-fasa mesin cuci modern.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konstruksi Stator Laminasi dan Belitan Medan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas modifikasi inti besi stator agar mampu menangani fluks bolak-balik 50 Hz tanpa panas arus eddy ekstrem.</p>
  <details>
  <summary><h3>A. Laminasi Penuh Stator dan Penekanan Rugi Arus Eddy</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa stator motor universal wajib berlaminasi tipis berbeda dari stator besi padat motor DC biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek ketebalan pelat laminasi terhadap rugi arus eddy pada frekuensi jala-jala 50 Hz.</p>
  <h4>Poin bahasan</h4><p>Fluks magnet bolak-balik 50 Hz memicu arus pusar besar bila rangka stator dibuat dari besi pejal [S1]; penggunaan tumpukan pelat baja silikon 0,35–0,50 mm berisolasi [S2]; hubungan P_e terhadap kuadrat tebal laminasi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi arus eddy P_e (W): disipasi panas akibat arus pusar yang terinduksi di dalam inti besi stator oleh fluks AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_e = k_e · B_m² · f² · t_lam² · V_inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti ketebalan pelat laminasi stator dari 1,0 mm menjadi 0,50 mm memangkas rugi arus eddy menjadi (0,50/1,0)² = 0,25 (turun 75%!). Jika motor didesain untuk 60 Hz dan dijalankan di 50 Hz pada fluks sama, P_e turun dengan rasio (50/60)² = 0,694. Latihan: Hitung persentase kenaikan P_e bila tebal laminasi berubah dari 0,35 mm menjadi 0,50 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji metalurgi Epstein frame untuk kurva B–H baja silikon.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A. Berhubungan dengan evaluasi rugi inti Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menukar stator motor DC seri besi pejal ke tegangan AC 220 V sehingga stator langsung panas ekstrem dalam beberapa menit.</p>
  </details>
  <details>
  <summary><h3>B. Dua Kutub Salient, Belitan Medan Seri, dan Penurunan Reaktansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan desain belitan stator dengan lilitan relatif sedikit dan celah udara kecil untuk menjaga faktor daya AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan jumlah lilitan medan AC dibuat lebih sedikit dibanding motor DC seri sekelas.</p>
  <h4>Poin bahasan</h4><p>Konstruksi 2-kutub menonjol (salient pole) pada mayoritas motor universal [S1]; kompromi antara kebutuhan MMF torsi dan penurunan tegangan reaktansi X_f = 2π·f·L_f [S2]; pembagian dua koil medan simetris kiri–kanan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Reaktansi medan X_f (Ω): hambatan induktif belitan stator yang menurunkan tegangan efektif jangkar pada catu AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>X_f = 2π · f · L_f; dengan L_f ∝ N_f² (mengurangi N_f sebesar 30% menurunkan X_f hingga ~51%!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah belitan medan memiliki L_f = 45 mH pada f = 50 Hz sehingga X_f = 2π × 50 × 0,045 = 14,1 Ω. Jika jumlah lilitan dikurangi agar L_f turun ke 25 mH, maka X_f turun menjadi 7,85 Ω, secara nyata meningkatkan faktor daya dan kecepatan AC motor. Latihan: Hitung X_f untuk koil medan berinduktansi L_f = 60 mH pada frekuensi 50 Hz dan 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pembagian lilitan simetris kiri–kanan juga berfungsi sebagai choke peredam EMI alami.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A. Dasar rangkaian ekuivalen Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi lilitan stator dengan menambah lilitan terlalu banyak sehingga reaktansi AC menjatuhkan torsi kerja.</p>
  </details>
  <details>
  <summary><h3>C. Belitan Kompensasi (Compensating Winding) untuk Daya Besar</h3></summary>
  <p><strong>Catatan:</strong> Mengenal teknik penempatan belitan tambahan di stator untuk meniadakan reaksi jangkar dan meningkatkan faktor daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan motor universal tak terkompensasi (vacuum kecil) dari motor terkompensasi (daya besar).</p>
  <h4>Poin bahasan</h4><p>Pengurangan reaktansi jangkar X_a dan perbaikan komutasi melalui belitan kompensasi seri yang berlawanan arah MMF jangkar [S1]; peningkatan kinerja kecepatan dan faktor daya pada daya di atas 500–800 W [S2]; contoh bor dan gergaji industri [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Belitan kompensasi: kumparan tambahan yang ditanam di slot permukaan kutub stator seri terhadap jangkar untuk membatalkan fluks lintang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Induktansi efektif total berkurang dari L_a + L_f menjadi mendekati L_f + L_bocor saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor universal tanpa kompensasi dengan X_a = 18 Ω dan X_f = 12 Ω (total X = 30 Ω), pemasangan belitan kompensasi memangkas reaktansi lintang hingga X_efektif ≈ 14 Ω, sehingga torsi dan faktor daya AC melonjak tajam mendekati mode DC. Latihan: Sebutkan satu alasan biaya mengapa motor blender 250 W murah jarang memakai belitan kompensasi.</p>
  <h4>Batas Cakupan</h4><p>Mayoritas vacuum cleaner dan mixer rumah tangga ekonomis memakai desain 2-kutub tanpa belitan kompensasi terpisah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B. Menghubungkan langsung ke analisis percikan sikat Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi polaritas sambungan belitan kompensasi saat merakit ulang motor besar.</p>
  </details>
  <details>
  <summary><h3>D. Desain Celah Udara, Geometri Kutub, dan Toleransi Pembuatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ukuran celah udara kecil khas motor universal dan dampaknya pada kebutuhan MMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi keseimbangan antara celah udara sempit (menurunkan arus eksitasi) dan keandalan mekanis.</p>
  <h4>Poin bahasan</h4><p>Menjaga celah udara g sesempit mungkin (0,3–0,6 mm) untuk meminimalkan reluktansi dan jumlah lilitan medan [S1]; risiko gesekan rotor bila bantalan aus [S3]; pemotongan ujung sepatu kutub (chamfering) untuk melembutkan fluks [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Reluktansi celah udara ℛ_g = g / (μ_0 · A_g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Memperbesar g dari 0,4 mm ke 0,8 mm menggandakan ℛ_g sehingga menuntut hampir 2× lilitan/arus untuk fluks sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal vacuum memiliki g = 0,40 mm dan luas kutub A_g = 1,2 × 10⁻³ m². Reluktansi ℛ_g = 0,0004 / (1,2566×10⁻⁶ × 0,0012) = 2,65 × 10⁵ A/Wb. Bila celah melebar karena dudukan bantalan kendor ke 0,60 mm, reluktansi melonjak 50% menjadi 3,98 × 10⁵ A/Wb. Latihan: Hitung ℛ_g jika A_g = 1,5 × 10⁻³ m² dan g = 0,50 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi elemen hingga (FEA) kebocoran ujung kutub.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A–2B. Menjadi dasar pengecekan mekanis Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang rotor pengganti dengan diameter luar sedikit berbeda sehingga celah udara terlalu lebar atau menggesek stator.</p>
  </details>
  <details>
  <summary><h3>E. Tap Kecepatan pada Belitan Stator (Multi-Speed Blender &amp; Mixer)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis teknik tradisional pengaturan 2–3 kecepatan dengan men-tap jumlah lilitan medan stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca skema tombol kecepatan mekanis blender/mixer berbasis tap belitan medan.</p>
  <h4>Poin bahasan</h4><p>Prinsip menambah atau mengurangi jumlah lilitan medan seri untuk mengubah rasio fluks dan reaktansi [S3]; skema 3 kecepatan (Low, Med, High) pada mixer dapur [S4]; perbandingan terhadap dimmer TRIAC modern [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Tap medan: cabang keluaran kawat tambahan di tengah lilitan stator yang dapat dipilih sakelar tombol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menambahkan lilitan medan memperbesar X_f dan Φ sehingga kecepatan motor turun; menggunakan lebih sedikit lilitan (High) mempercepat putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mixer dapur memiliki koil medan bertap 180 lilitan (High), 240 lilitan (Med), dan 300 lilitan (Low). Saat sakelar ditekan ke Low, reaktansi induktif dan fluks lebih besar sehingga putaran turun mulus tanpa komponen elektronik TRIAC. Latihan: Mengapa teknik tap stator sangat tahan terhadap panas dan lonjakan tegangan dibanding modul elektronik murah?</p>
  <h4>Batas Cakupan</h4><p>Detail sakelar mekanis interlock hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka pembahasan rotor jangkar serta komutator Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua tombol kecepatan sekaligus pada mixer tanpa interlock sehingga memicu hubung singkat sebagian koil medan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Jangkar, Belitan, Komutator, dan Sikat Karbon</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur rotor berkecepatan sangat tinggi, jenis belitan jangkar, serta tantangan komutasi AC yang memicu percikan sikat.</p>
  <details>
  <summary><h3>A. Inti Rotor, Pengikatan Kawat Email, dan Kekuatan Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstruksi rotor yang sanggup bertahan pada kecepatan 20.000 rpm tanpa terlepasnya kawat belitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya sentrifugal pada kawat slot rotor dan memahami fungsi vernis impregnasi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan baja laminasi tipis untuk menekan rugi besi di rotor [S1]; pemakaian baji slot (slot wedge), tali pengikat ujung (lacing cord), dan resin/vernis pengeras [S3]; kelas isolasi kawat email Kelas F (155 °C) / H (180 °C) pada vacuum modern [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal kawat F_c = m · r · ω² (N): meningkat kuadratik terhadap kecepatan putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada n = 18.000 rpm (ω = 1.885 rad/s) dan jari-jari slot r = 0,018 m, percepatan sentrifugal mencapai r·ω² = 63.958 m/s² (~6.520 g!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kawat tembaga seberat m = 1,0 g (0,001 kg) di slot jangkar jari-jari 18 mm pada 18.000 rpm menerima tarikan sentrifugal F_c = 0,001 × 0,018 × 1.885² = 64,0 N (~6,5 kgf per gram kawat!). Itulah sebabnya rotor wajib divernis keras dan diikat rapi. Latihan: Hitung percepatan sentrifugal (dalam satuan g) pada rotor jari-jari 22 mm berputar 15.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji keseimbangan dinamis dua bidang di mesin pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Terkait langsung dengan kebisingan dan getaran Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggulungan ulang jangkar (rewinding) tanpa vernis pengunci dan penyeimbangan ulang rotor.</p>
  </details>
  <details>
  <summary><h3>B. Belitan Jangkar Lap vs Wave dan Koneksi Riser Komutator</h3></summary>
  <p><strong>Catatan:</strong> Memahami susunan kumparan rotor 2-kutub dan sambungan kawat email ke tangkai segmen komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri jalur arus paralel pada rotor 2-kutub dan mendeteksi putus riser.</p>
  <h4>Poin bahasan</h4><p>Struktur dua jalur paralel arus pada motor 2-kutub (a = 2) [S1]; jumlah segmen komutator umumnya 12, 16, atau 24 segmen [S3]; kerapuhan sambungan crimp/hot-staking riser terhadap suhu tinggi dan getaran [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Riser (hook) komutator: kait tembaga kecil di ujung segmen komutator tempat kawat email kumparan disambung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan antar segmen rata-rata V_seg = E_b / (N_seg / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rotor vacuum cleaner memiliki N_seg = 24 segmen (12 segmen per kutub) dengan E_b ≈ 170 V. Tegangan rata-rata antar dua segmen bersebelahan adalah 170 / 12 = 14,2 V (masih aman dari lompatan busur melingkar / flashover bila celah mika bersih!). Latihan: Hitung V_seg rata-rata jika N_seg = 12 segmen pada E_b = 180 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor industri 4-kutub ke atas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A. Dasar uji multimeter drop segmen Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan debu karbon menumpuk di celah antar segmen hingga memicu flashover cincin api (ring fire).</p>
  </details>
  <details>
  <summary><h3>C. Tantangan Komutator AC: Tegangan Transformator pada Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber percikan tambahan pada motor universal yang tidak ada pada motor DC biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan transformator e_t yang terinduksi di kumparan yang sedang dihubung-singkat sikat.</p>
  <h4>Poin bahasan</h4><p>Fluks AC 50 Hz yang berdenyut menginduksi e_t = 4,44·f·N_c·Φ di dalam kumparan yang sedang dihubung-singkat oleh sikat [S1]; alasan sikat karbon motor universal dibuat beresistansi lebih tinggi untuk meredam arus sirkulasi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan transformator e_t (V): tegangan induksi bolak-balik di kumparan terhubung-singkat sikat meskipun rotor diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>e_t = 4,44 · f · N_c · Φ_m (V); berbanding lurus dengan frekuensi AC f dan fluks maksimum Φ_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kumparan tunggal memiliki N_c = 15 lilitan, f = 50 Hz, dan Φ_m = 0,8 mWb. Maka e_t = 4,44 × 50 × 15 × 0,0008 = 2,66 V RMS. Nilai inilah yang menyebabkan percikan sikat pada motor AC selalu lebih terang daripada saat motor dijalankan dengan DC. Latihan: Hitung e_t bila frekuensi dinaikkan ke 60 Hz dengan parameter sama.</p>
  <h4>Batas Cakupan</h4><p>Sikat resistansi tinggi membantu menekan arus pendek akibat e_t tanpa mengorbankan konduktivitas utama secara berlebihan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B. Menghubungkan langsung ke pemilihan sikat Bab 3D dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sikat karbon asli motor AC dengan sikat tembaga-grafit beresistansi sangat rendah sehingga percikan meledak hebat.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Grade Sikat Karbon untuk Arus Tinggi 220 V</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sikat elektrografit, karbon-grafit keras, dan mekanisme pemutus otomatis saat sikat habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sikat pengganti yang aman bagi komutator vacuum dan mesin cuci.</p>
  <h4>Poin bahasan</h4><p>Penggunaan sikat karbon-grafit beresistansi sedang–tinggi pada motor universal AC [S3]; mekanisme pin pegas pemutus arus otomatis (auto-stop brush) agar per logam tidak menggores komutator [S5]; toleransi celah holder sikat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Auto-stop brush: sikat karbon yang ditanami pin isolator pegas sehingga memutus kontak otomatis sebelum karbon benar-benar habis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas aman keausan sikat: ganti saat panjang karbon tersisa kurang dari 25–30% panjang semula (atau minimal ~6 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sikat mesin cuci yang aus di bawah 5 mm tanpa auto-stop mulai kehilangan tekanan pegas sehingga timbul busur api panas yang menghancurkan permukaan tembaga komutator dan merusak rotor. Mengganti sepasang sikat seharga murah tepat waktu menyelamatkan rotor mahal. Latihan: Sebutkan dua bahaya apabila memasang sikat pengganti yang ukurannya terlalu sesak di dalam rumah sikat kuningan.</p>
  <h4>Batas Cakupan</h4><p>Selalu ganti kedua sikat secara berpasangan (kiri dan kanan) secara bersamaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C. Diperluas pada Bab 17 (pemeliharaan sikat).</p>
  <h4>Kesalahan umum</h4><p>Mengganti hanya satu sisi sikat yang habis saja sementara sisi lainnya dibiarkan pendek.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Paksa dengan Kipas Sentrifugal Internal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran kipas plastik/aluminium di poros dalam menjaga suhu belitan pada arus tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai penurunan kapasitas pendinginan apabila aliran udara tersumbat atau kecepatan turun drastis.</p>
  <h4>Poin bahasan</h4><p>Kipas internal mendorong udara melewati celah antara stator dan jangkar [S3]; penurunan drastis pendinginan ketika kecepatan diturunkan pakai dimmer TRIAC pada torsi tinggi [S4]; integrasi jalur udara hisap pada vacuum cleaner [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pembuangan panas konveksi paksa bergantung kuat pada kecepatan putar poros (aliran udara ∝ n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi panas T_belitan melonjak cepat ketika arus tetap tinggi namun putaran turun menjadi setengahnya (airflow turun 50%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor bor/mixer yang dipakai terus pada putaran rendah di bawah 30% rpm dengan beban berat dapat mengalami overheating meski arusnya masih di bawah arus penuh karena kipas internal hampir tidak menghembuskan udara. Latihan: Mengapa vacuum cleaner cepat panas jika kantong debu atau filter HEPA sudah tersumbat penuh?</p>
  <h4>Batas Cakupan</h4><p>Pada vacuum tipe bypass, motor memiliki kipas pendingin udara bersih terpisah dari aliran debu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka pemodelan listrik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menutup lubang ventilasi casing motor dengan kain untuk meredam kebisingan suara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rangkaian Ekuivalen AC vs DC dan Diagram Fasor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan model rangkaian ekuivalen motor universal sehingga perbedaan kecepatan dan torsi saat diberi sumber AC versus DC dapat dihitung tepat.</p>
  <details>
  <summary><h3>A. Persamaan Tegangan DC versus Fasor AC</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hukum tegangan pada mode DC murni terhadap mode AC sinus 50 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram fasor motor universal dan menghitung besar tegangan efektif jangkar.</p>
  <h4>Poin bahasan</h4><p>Persamaan DC: V = E_b,dc + I·(R_a + R_f) [S1]; persamaan AC fasor: V_ac = E_b,ac + I·(R_tot + j·X_tot) [S2]; mengapa kecepatan AC selalu sedikit lebih rendah dibanding DC pada tegangan RMS sama [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>R_tot = R_a + R_f (Ω); X_tot = X_a + X_f = 2π·f·(L_a + L_f) (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Magnitudo tegangan: V_ac = √[(E_b,ac + I · R_tot)² + (I · X_tot)²].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal memiliki R_tot = 6,0 Ω dan X_tot = 16,0 Ω pada 50 Hz. Pada arus kerja I = 3,5 A dan tegangan 220 V: pada mode DC, E_b,dc = 220 − 3,5×6,0 = 199,0 V. Pada mode AC, E_b,ac = √(220² − (3,5×16,0)²) − 3,5×6,0 = 212,75 − 21,0 = 191,75 V (lebih rendah 3,6%!). Latihan: Hitung E_b,ac dan E_b,dc bila arus beban naik menjadi 5,0 A.</p>
  <h4>Batas Cakupan</h4><p>Model fasor mengabaikan saturasi inti besi dan harmonisa non-sinus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B. Dasar perhitungan faktor daya Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus DC V = E_b + I·R secara mentah untuk sumber AC 220 V tanpa memasukkan komponen reaktansi X_tot.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Daya (cos φ) dan Pengaruh Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor daya motor universal pada berbagai beban serta alasan kinerja membaik di beban ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut fase φ, faktor daya, dan daya nyata dari parameter R, X, dan E_b.</p>
  <h4>Poin bahasan</h4><p>Hubungan sudut fase cos φ = (E_b + I·R_tot) / V_ac [S1]; faktor daya mendekati tinggi (0,85–0,95) pada beban normal vacuum cepat [S2]; penurunan drastis faktor daya saat motor start (E_b = 0) atau berputar pelan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor daya (PF = cos φ): rasio daya aktif P (W) terhadap daya semu S (VA) yang ditarik dari jala-jala AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>cos φ = (E_b + I · R_tot) / V_ac; daya aktif P = V_ac · I · cos φ (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari contoh Subbab 4A (V_ac = 220 V, I = 3,5 A, E_b = 191,75 V, R_tot = 6,0 Ω): cos φ = (191,75 + 21,0) / 220 = 0,967 (sangat baik!) sehingga P = 220 × 3,5 × 0,967 = 745 W. Saat start (E_b = 0), arus melonjak dan faktor daya jatuh menjadi cos φ = 6 / √(6² + 16²) = 0,351! Latihan: Hitung daya aktif P dan daya semu S bila cos φ = 0,88, V = 220 V, dan I = 4,2 A.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan dimmer TRIAC menurunkan faktor daya nyata akibat gelombang terpotong (distorsi harmonisa).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Berdampak pada ukuran arus start Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya aktif PLN dengan mengalikan V × I tanpa memasukkan faktor daya cos φ.</p>
  </details>
  <details>
  <summary><h3>C. GGL Balik, Torsi Rata-Rata, dan Pengaruh Saturasi Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan hubungan torsi dari kuadratik (T ∝ I²) ke mendekati linier (T ∝ I) saat inti besi jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan daerah linier (beban ringan) dan daerah saturasi (beban berat/start).</p>
  <h4>Poin bahasan</h4><p>Linieritas Φ ∝ I pada arus rendah [S1]; pendataran kurva magnetisasi B–H saat inti stator jenuh pada arus tinggi [S2]; proteksi alami penurunan lonjakan torsi start berlebih akibat saturasi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Saturasi magnetik: kondisi peningkatan arus yang tidak lagi menghasilkan kenaikan fluks sebanding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daerah linier: T ∝ I²; daerah saturasi berat: Φ ≈ konstan sehingga T ∝ I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor universal blender berarus rating 2,0 A, menggandakan arus ke 4,0 A saat terkena es batu keras mungkin menaikkan torsi bukan 4× lipat melainkan hanya ~2,8× lipat akibat inti besi mulai jenuh. Latihan: Mengapa kurva magnetisasi stator berbahan baja silikon sangat penting saat memperkirakan arus stall motor?</p>
  <h4>Batas Cakupan</h4><p>Model perhitungan sederhana mengasumsikan nilai konstanta fluks lokal untuk tiap titik beban.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A. Melandasi kurva kecepatan–torsi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus T = k·I² tetap akurat tanpa batas pada arus start 6× rating nominal.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Parameter DC–AC dan Alasan Motor 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan toleransi motor universal saat digunakan di jaringan 50 Hz (Indonesia) maupun 60 Hz (AS/Jepang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan kecil kecepatan dan suhu bila motor 60 Hz dipakai pada 50 Hz (tegangan sama).</p>
  <h4>Poin bahasan</h4><p>Kenaikan reaktansi sebesar 20% saat frekuensi berpindah dari 50 Hz ke 60 Hz [S2]; perubahan jatuh tegangan reaktansi terhadap kecepatan putar [S1]; kewajiban kesesuaian tegangan nominal (220–240 V vs 110–120 V) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>X_60 / X_50 = 60 / 50 = 1,20 (X_tot naik 20% pada 60 Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk V_ac sama, frekuensi lebih rendah (50 Hz) sedikit menurunkan X_tot sehingga E_b dan kecepatan sedikit lebih tinggi dibanding 60 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal 220 V yang dirancang untuk 60 Hz (X_tot = 19,2 Ω) ketika dipasang pada jaringan 50 Hz (X_tot = 16,0 Ω) akan memiliki jatuh tegangan reaktansi lebih kecil sehingga berputar beberapa persen lebih kencang dengan arus sedikit lebih tinggi. Latihan: Mengapa motor universal 110 V 60 Hz tetap langsung terbakar bila dicolokkan ke 220 V 50 Hz meski labelnya bertuliskan AC/DC?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pengecekan kelas suhu isolasi pada perangkat impor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A–4B. Menyiapkan bahasan torsi–kecepatan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kemampuan 'AC/DC' sebagai kemampuan 'bebas tegangan 110 V–220 V'.</p>
  </details>
  <details>
  <summary><h3>E. Model Daya dan Pengukuran dengan Wattmeter</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya masuk nyata P_in dan membedakannya dari rating label 'Max Watt' vacuum cleaner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan daya masukan listrik P_in (W) dari daya mekanis poros P_out dan daya hisap airwatt.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mencolok rating konsumsi listrik label (mis. 1.200 W) terhadap daya mekanis poros (~700 W) dan airwatt hisap (~250–350 AW) [S4]; kebutuhan wattmeter True-RMS saat diukur melalui pengendali TRIAC [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Airwatt (AW): satuan daya hisap aerodinamis efektif vacuum cleaner hasil kali laju aliran udara dan tekanan vakum.</p>
  <h4>Rumus &amp; prosedur</h4><p>η_motor = P_out / P_in; η_total_vacuum = AW / P_in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah vacuum cleaner bertanda 1.200 W menarik arus 5,4 A pada 220 V (cos φ = 0,95 → P_in = 1.129 W). Dengan efisiensi motor universal 62%, daya poros ke turbin adalah 700 W; dengan efisiensi impeler 42%, daya hisap efektifnya ≈ 294 AW. Latihan: Hitung efisiensi total motor bila P_in = 850 W dan P_out = 510 W.</p>
  <h4>Batas Cakupan</h4><p>Alat ukur clamp meter non-True-RMS memberi pembacaan keliru pada beban terkontrol TRIAC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar langsung ke karakteristik torsi–kecepatan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira vacuum cleaner berlabel 1.500 W otomatis memiliki daya hisap lebih besar daripada vacuum 1.000 W berefisiensi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Karakteristik Torsi–Kecepatan dan Arus Starting</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kurva hiperbolik torsi–kecepatan motor universal, torsi start besar, dan perilaku arus saat beban tertahan.</p>
  <details>
  <summary><h3>A. Kurva Hiperbolik Torsi–Kecepatan Motor Seri</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemiringan kurva curam motor universal terhadap kurva datar motor PMDC atau induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan kecepatan tajam saat torsi beban naik atau turun pada mixer dan bor.</p>
  <h4>Poin bahasan</h4><p>Hubungan berbanding terbalik n terhadap √T pada daerah linier [S1]; sifat adaptasi diri kecepatan melambat saat beban berat sehingga daya tetap moderat [S3]; perbedaan tajam dari kurva linier kaku motor PMDC (Buku 15) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Regulasi kecepatan motor universal bersifat lunak (soft regulation): kecepatan turun tajam seiring naiknya torsi beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>n ∝ 1 / √T (daerah tanpa saturasi); misalnya torsi beban naik 4× membuat kecepatan turun mendekati separuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bor listrik universal berputar 2.500 rpm saat beban ringan torsi 0,4 N·m. Ketika mata bor menggigit kayu keras sehingga torsi melonjak ke 1,6 N·m (4×), kecepatan otomatis melambat mendekati ~1.250 rpm sambil menjaga arus dan daya tetap terkendali. Latihan: Jelaskan mengapa karakteristik ini justru sangat ideal untuk blender dan mixer adonan.</p>
  <h4>Batas Cakupan</h4><p>Bentuk kurva pasti bergantung derajat saturasi magnetik inti.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4C. Dasar perbandingan aplikasi Bab 12–15.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan motor universal mempertahankan kecepatan konstan tanpa kontroler tachometer saat beban berubah drastis.</p>
  </details>
  <details>
  <summary><h3>B. Torsi Starting Tinggi dan Rasio Inrush AC vs DC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus starting sesaat saat ω = 0 dan membandingkan pembatasan induktansi pada catu AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus start AC dari impedansi |Z| = √(R_tot² + X_tot²).</p>
  <h4>Poin bahasan</h4><p>Pada ω = 0 (E_b = 0), arus start dibatasi impedansi total Z [S1]; rasio I_start / I_nom umumnya 3× hingga 6× pada AC (lebih rendah dibanding DC murni karena adanya X_tot!) [S2]; lonjakan torsi start besar untuk menggerakkan drum cucian atau es batu [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_start,ac = V_ac / √(R_tot² + X_tot²); bandingkan dengan I_start,dc = V_dc / R_tot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio redaman reaktansi: I_start,ac / I_start,dc = R_tot / √(R_tot² + X_tot²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal vacuum (R_tot = 6,0 Ω, X_tot = 16,0 Ω, |Z| = 17,1 Ω) pada 220 V AC memiliki arus start I_start,ac = 220 / 17,1 = 12,9 A (rasio ~3,7× terhadap I_nom = 3,5 A). Jika dicolok ke DC 220 V, arus start melonjak ke 220 / 6,0 = 36,7 A! Latihan: Hitung arus start AC motor blender dengan R_tot = 12 Ω dan X_tot = 18 Ω pada 220 V.</p>
  <h4>Batas Cakupan</h4><p>Nilai aktual dipengaruhi resistansi kabel colokan dan kontak MCB rumah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A. Menjadi alasan pemakaian soft-start Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan vacuum 1.400 W bersama pemanas air di satu stopkontak cabang lalu heran MCB langsung trip saat start.</p>
  </details>
  <details>
  <summary><h3>C. Titik Kerja Interseksi Beban Kipas, Drum, dan Pisau Blender</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik kecepatan tunak dari perpotongan kurva motor universal dan kurva beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mengapa perubahan beban kecil pada pisau blender mengubah kecepatan drastis.</p>
  <h4>Poin bahasan</h4><p>Titik stabil perpotongan T_motor(n) = T_beban(n) [S2]; perilaku aman beban kipas vacuum kuadratis T ∝ n² [S3]; kenaikan drastis kecepatan saat blender selesai menghancurkan es menjadi cairan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik operasi tunak: kecepatan di mana torsi motor tepat mengimbangi torsi gesek/aerodinamis beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat percepatan dari diam: T_start &gt; T_gesek_statis seluruh mekanisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat blender menghancurkan es batu, beban pisau tinggi sehingga motor melambat ke ~8.000 rpm dan arus naik. Begitu es hancur halus, torsi beban turun tajam sehingga motor langsung melesat naik ke ~16.000 rpm disertai naiknya suara nyaring. Latihan: Mengapa vacuum cleaner berbunyi lebih nyaring (putaran naik!) saat ujung selang isap ditutup rapat tangan?</p>
  <h4>Batas Cakupan</h4><p>Kasus selang vacuum tertutup menurunkan massa udara terpompa sehingga beban aerodinamis justru turun!</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A. Dibahas khusus pada Bab 12 (vacuum).</p>
  <h4>Kesalahan umum</h4><p>Mengira menutup lubang selang vacuum cleaner menaikkan beban motor hingga macet (padahal kecepatan naik dan motor kurang pendingin!).</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Stall/Macet Mekanis dan Bahaya Termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu aman sebelum belitan terbakar ketika pisau blender atau drum cucian macet total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan laju pemanasan tembaga saat motor mengalami locked rotor.</p>
  <h4>Poin bahasan</h4><p>Disipasi panas I_start²·R_tot terpusat tanpa airflow kipas [S1]; pentingnya thermal cutout / sekering termal terbenam di belitan stator [S5]; bahaya menekan tombol pulse blender saat pisau tersangkut [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Locked rotor: kondisi rotor tertahan penuh (n = 0) sementara tegangan AC penuh masih tersambung.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_panas_stall = I_start,ac² · R_tot (W); misalnya I = 12,9 A pada R = 6,0 Ω membuang 998 W panas langsung di kumparan!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor blender (I_start = 9,5 A, R_tot = 12 Ω), daya panas saat pisau macet oleh tulang/kayu adalah 9,5² × 12 = 1.083 W tanpa pendinginan kipas. Tanpa thermal fuse/bimetal, isolasi kawat email akan berasap dalam 5–15 detik. Latihan: Hitung daya panas stall bila R_tot = 8,5 Ω dan I_start = 11,0 A.</p>
  <h4>Batas Cakupan</h4><p>Detail komponen proteksi termal dibahas tuntas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5B. Terhubung langsung ke proteksi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tetap menahan sakelar blender beberapa puluh detik saat pisau tidak berputar karena mengira motor butuh waktu untuk lepas.</p>
  </details>
  <details>
  <summary><h3>E. Efek Fluktuasi Tegangan Jala-Jala (±10%) pada Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan kecepatan, torsi, dan suhu motor saat tegangan PLN turun ke 198 V atau naik ke 242 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan sensitivitas peralatan rumah tangga terhadap tegangan drop malam hari.</p>
  <h4>Poin bahasan</h4><p>Standar variasi tegangan distribusi +5%/−10% [S5]; penurunan kecepatan dan daya hisap vacuum pada 198 V [S4]; risiko kenaikan arus dan panas lebih saat tegangan naik ke 242 V [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio perubahan daya semu kira-kira sebanding dengan kuadrat rasio tegangan bila impedansi dominan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika V turun 10% (faktor 0,90), torsi start turun menjadi ~0,90² = 0,81 (−19%!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor blender berdesain 220 V yang dipakai di ujung jaringan bertegangan 198 V (−10%) kehilangan hampir 19% torsi start sehingga lebih rentan macet saat menghancurkan bahan keras. Latihan: Hitung persentase kenaikan torsi start (abaikan saturasi) jika tegangan naik dari 220 V ke 240 V.</p>
  <h4>Batas Cakupan</h4><p>Mesin cuci berkecepatan elektronik (closed-loop tachometer) dapat mengompensasi fluktuasi tegangan secara otomatis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka bahasan rugi daya &amp; efisiensi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan tegangan 10% hanya menurunkan torsi start sebesar 10%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Rugi Daya, Efisiensi, dan Evaluasi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rincian kehilangan daya pada motor universal berkecepatan tinggi dan alasan efisiensinya lebih rendah daripada motor induksi/BLDC.</p>
  <details>
  <summary><h3>A. Rincian Rugi Tembaga, Inti Besi, Sikat, dan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan lima komponen rugi utama di dalam motor universal berkecepatan 15.000 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai sumber panas dominan pada kondisi beban penuh vs beban ringan.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga I²·(R_a + R_f), rugi kontak sikat (2·V_b·I ≈ 2–4 V × I), rugi inti besi (histeresis &amp; eddy), serta rugi gesek sikat &amp; angin (windage tinggi pada 15.000+ rpm) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi motor universal tipikal berada di kisaran 40–70% (jauh di bawah BLDC 85%+).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss = I²·(R_a + R_f) + V_b·I + P_inti + P_gesek_sikat + P_windage.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal vacuum menarik P_in = 1.000 W (I = 4,8 A, R_tot = 6,0 Ω, V_b total = 3,0 V). Rugi tembaga = 4,8²×6,0 = 138,2 W; rugi sikat = 3,0×4,8 = 14,4 W; bila rugi inti + gesek + angin = 200 W, total rugi = 352,6 W sehingga efisiensi η = (1.000 − 352,6)/1.000 = 64,7%. Latihan: Hitung persentase rugi tembaga terhadap P_in apabila arus naik menjadi 6,0 A (V tetap).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan eksperimental rugi angin memerlukan uji lepas sikat atau penggerak eksternal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4E. Dasar evaluasi termal Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh selisih P_in − P_out hanya rugi tembaga dan melupakan besarnya rugi angin pada 18.000 rpm.</p>
  </details>
  <details>
  <summary><h3>B. Kelas Isolasi Termal IEC (B, F, H) dan Kenaikan Suhu Aman</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas suhu kerja maksimum kawat email dan bodi plastik peralatan rumah tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kecukupan kelas isolasi terhadap suhu terukur belitan.</p>
  <h4>Poin bahasan</h4><p>Batas suhu IEC 60335 / kelas isolasi: Kelas B (130 °C), Kelas F (155 °C), Kelas H (180 °C) [S5]; aturan Arrhenius umur isolasi berkurang separuh tiap kenaikan +10 °C di atas batas [S3]; kenaikan suhu lebih tinggi pada siklus S2 vacuum/blender [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas isolasi: rating ketahanan panas maksimum titik terpanas (hot-spot) belitan tembaga agar isolasi tidak retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_hot-spot = T_amb + ΔT_uji_resistansi (dari kenaikan resistansi tembaga R_panas/R_dingin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran resistansi belitan stator setelah 20 menit pemakaian menunjukkan R naik dari 3,00 Ω (pada 25 °C) menjadi 4,06 Ω. ΔT = [(4,06/3,00) − 1] / 0,00393 = 89,9 °C; sehingga T_belitan = 25 + 89,9 = 114,9 °C (aman untuk Kelas B 130 °C dan sangat lega untuk Kelas F 155 °C!). Latihan: Hitung T_belitan bila R dingin 5,0 Ω (25 °C) naik menjadi 7,2 Ω saat panas.</p>
  <h4>Batas Cakupan</h4><p>Metode perubahan resistansi mengukur suhu rata-rata; titik terpanas lokal bisa +10–15 °C lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Kritis untuk keselamatan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh casing luar plastik lalu menyimpulkan belitan dalam masih dingin.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Kerja Intermiten (S2) pada Peralatan Dapur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa blender dan mixer kecil diizinkan memakai motor bertorsi sangat padat dibanding ukuran fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan rating kontinu S1 (mesin cuci) dari rating waktu singkat S2 (blender/mixer).</p>
  <h4>Poin bahasan</h4><p>Rating S2-3 mnt atau S2-5 mnt pada blender/mixer rumah tangga [S5]; pemanfaatan kapasitas panas massa besi untuk menyerap rugi sesaat [S3]; bahaya memaksa blender beroperasi 20 menit nonstop [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus S2-X menit: perangkat hanya diizinkan beroperasi beban penuh maksimal X menit lalu wajib didinginkan hingga suhu ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada operasi intermiten, daya keluaran puncak dapat 1,5–2× lebih besar dari batas kontinu termal S1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah hand mixer berlabel 300 W (S2-5 mnt) menggunakan stator kecil ringan. Jika dipakai mengaduk adonan berat selama 15 menit nonstop, suhu melampaui batas isolasi dan memicu sekering termal putus. Latihan: Sebutkan peralatan rumah tangga lain yang wajib memakai rating kontinu S1 dibanding S2.</p>
  <h4>Batas Cakupan</h4><p>Selalu baca label waktu operasi maksimum pada buku petunjuk perangkat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6B. Langsung diterapkan pada Bab 14 (blender &amp; mixer).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mixer kue rumah tangga S2-5 mnt untuk produksi adonan roti usaha kecil berjam-jam.</p>
  </details>
  <details>
  <summary><h3>D. Kerugian Windage dan Akustik pada Putaran Ultra-Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan rugi gesek udara dan bising pada rotor &gt;15.000 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sumber bising sikat, kipas pendingin, dan turbulensi slot rotor.</p>
  <h4>Poin bahasan</h4><p>Hubungan kubik daya angin P_windage ∝ ω³ [S1]; sifat suara nyaring khas vacuum cleaner (70–85 dBA) [S4]; kontribusi utama bising berasal dari gesek sikat dan aliran udara berkecepatan tinggi [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi windage (W): energi mekanis yang habis mengaduk udara di dalam casing motor dan celah slot rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika putaran dinaikkan 20% (rasio 1,2), rugi windage melonjak sebesar 1,2³ = 1,73 (+73%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor 18.000 rpm dengan rugi windage 60 W, menurunkan kecepatan ke 14.400 rpm (rasio 0,8) menurunkan rugi windage menjadi 60 × 0,8³ = 30,7 W (hemat hampir 30 W panas sekaligus jauh lebih senyap!). Latihan: Hitung persentase perubahan P_windage saat putaran turun dari 20.000 rpm ke 15.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Peredaman akustik housing plastik diulas terpisah pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Terkait langsung dengan desain vacuum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan uji demi suara lebih kencang tanpa menyadari panas gesek udara melonjak kubik.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Pemakaian pada DC vs AC terhadap Efisiensi Total</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi sebuah motor universal saat diuji pada sumber DC 220 V vs AC 220 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan efisiensi AC selalu beberapa persen lebih rendah dibanding DC.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan rugi histeresis dan eddy stator pada DC [S1]; hilangnya jatuh tegangan reaktansi X_f/X_a pada DC [S2]; tambahan percikan komutasi AC akibat tegangan transformator e_t [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Δη = η_dc − η_ac (persen): selisih kerugian akibat fluks bolak-balik 50 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk motor universal kecil, Δη umumnya berkisar antara 3% hingga 8%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor universal yang menghasilkan efisiensi 66% pada sumber AC 220 V dapat mencapai ~72% saat dijalankan pada tegangan DC setara karena rugi inti stator dan arus sirkulasi sikat hilang. Latihan: Sebutkan dua alasan praktis mengapa peralatan rumah tangga tetap dicolok AC langsung tanpa penyearah jembatan dioda.</p>
  <h4>Batas Cakupan</h4><p>Bila motor universal dipasang penyearah penuh tanpa kapasitor besar, arusnya masih berdenyut 100 Hz.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan membuka pembahasan percikan sikat &amp; EMI Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira menyearahkan 220 V AC dengan dioda + kapasitor elektrolit besar menghasilkan 220 V DC (hasilnya 311 V DC yang membakar motor!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Reaksi Jangkar, Percikan Sikat, dan Emisi EMI/RFI</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyebab bunga api komutator pada catu AC 220 V dan strategi komponen filter untuk lulus standar gangguan elektromagnetik IEC.</p>
  <details>
  <summary><h3>A. Pergeseran Bidang Netral dan Percikan Mekanis–Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kombinasi reaksi jangkar, tegangan reaktansi, dan tegangan transformator pada busur api sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tingkat percikan wajar (bunga api kecil halus) dari percikan berbahaya (cincin api panjang).</p>
  <h4>Poin bahasan</h4><p>Skala keparahan percikan sikat (kelas 1–1½ normal hingga flashover merusak) [S1]; dampak getaran sikat akibat komutator lonjong/excentric [S3]; pergeseran sikat mekanis untuk arah putar tunggal vacuum [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Flashover (ring fire): loncatan busur api melingkar menyambungkan sikat (+) dan (−) mengelilingi seluruh komutator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi percikan membesar sebanding dengan beban arus dan frekuensi pembalikan arah arus komutasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum cleaner berputar satu arah memakai sudut sikat tergeser tetap untuk meminimalkan percikan pada arus kerja normal. Bila sikat mulai memercikkan api kuning panjang hingga berbunyi kretek keras, segera matikan karena tanda hubungan singkat rotor atau komutator aus parah. Latihan: Mengapa motor mesin cuci yang bolak-balik arah tidak boleh memakai sudut pergeseran sikat mekanis?</p>
  <h4>Batas Cakupan</h4><p>Detail uji visual segmen komutator dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3C–3D. Dasar perancangan filter EMI Subbab 7B–7C.</p>
  <h4>Kesalahan umum</h4><p>Menghiraukan percikan api terang yang melingkar penuh karena mengira semua motor universal memang selalu berapi.</p>
  </details>
  <details>
  <summary><h3>B. Sumber Gangguan Radio (RFI) dan Standar Kompatibilitas (EMC)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lonjakan dI/dt sikat dengan gangguan televisi, radio AM, dan mikrokontroler mesin cuci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan jalur rambat gangguan konduktif di kabel PLN maupun radiasi ke udara.</p>
  <h4>Poin bahasan</h4><p>Spektrum gangguan pita lebar 150 kHz–30 MHz akibat busur api komutator [S5]; standar batas emisi CISPR 14-1 / IEC 60335 untuk alat rumah tangga [S5]; kerentanan papan kontrol digital mesin cuci di dekat motor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Gangguan konduktif: derau frekuensi tinggi yang merambat balik melalui kabel colokan listrik 220 V ke perangkat tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Derau diferensial terjadi antara fasa (L) dan netral (N); derau mode umum terjadi antara L/N terhadap ground/casing (E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blender dapur murah tanpa filter EMI langsung menimbulkan garis-garis bintik pada layar TV atau mengacaukan sinyal radio saat dinyalakan. Pemasangan filter X/Y dan choke ferit memotong derau konduktif di bawah ambang regulasi. Latihan: Bedakan jalur gangguan mode diferensial vs mode umum pada colokan 3-pin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji laboratorium chamber anechoic secara rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A. Mengarah ke pemilihan komponen filter Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mencopot dan tidak memasang kembali kapasitor X2/Y2 saat servis karena menganggap motor tetap bisa berputar tanpanya.</p>
  </details>
  <details>
  <summary><h3>C. Jaringan Filter EMI: Kapasitor X2, Y2, dan Induktor Choke</h3></summary>
  <p><strong>Catatan:</strong> Menyusun konfigurasi filter 3-kapasitor dan dua induktor seri tepat di dekat rumah sikat motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi keselamatan kapasitor kelas X2 (L–N) dan kelas Y2 (L/N–casing).</p>
  <h4>Poin bahasan</h4><p>Kewajiban memakai kapasitor kelas keselamatan X2 (275 V AC) melintasi L–N dan Y2 melintasi L/N–casing agar tidak terbakar/menyengat bila gagal [S5]; fungsi dua choke induktor seri meredam lonjakan dI/dt [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor X2: dirancang gagal terbuka (self-healing) di tegangan jala-jala; Y2: isolasi tinggi agar tidak pernah gagal hubung-singkat ke casing sentuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh rangkaian klasik: X2 = 0,1–0,22 μF (275 V AC), dua Y2 = 2,2–4,7 nF, dan dua choke ferit 100–500 μH.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin vacuum 220 V, kapasitor X2 0,1 μF/275 V AC dipasang paralel di terminal masuk, sementara dua kapasitor Y2 2,2 nF menghubungkan masing-masing kutub ke rangka besi/casing (jika berground) untuk memangkas pancaran RFI ke kabel listrik. Latihan: Mengapa sangat berbahaya mengganti kapasitor Y2 rusak dengan kapasitor keramik biasa berating 400 V DC?</p>
  <h4>Batas Cakupan</h4><p>Pada peralatan insulasi ganda (Kelas II tanpa pin ground), posisi sambungan Y2 mengikuti skema pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7B. Wajib terpasang pada desain vacuum (Bab 12) dan mesin cuci (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengganti kapasitor X2/Y2 dengan kapasitor elektronik biasa yang tidak memiliki sertifikasi keselamatan AC.</p>
  </details>
  <details>
  <summary><h3>D. Snubber RC dan Varistor MOV untuk Perlindungan Sakelar</h3></summary>
  <p><strong>Catatan:</strong> Melindungi kontak sakelar mekanis dan modul TRIAC dari lonjakan tegangan transien induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi dasar snubber RC seri dan memilih rating tegangan varistor MOV.</p>
  <h4>Poin bahasan</h4><p>Penggunaan jaringan RC snubber (mis. 47–100 Ω + 0,047–0,1 μF X2) paralel TRIAC untuk menekan laju dV/dt [S3]; penggunaan MOV 275 V/300 V AC (mis. 14D431K) untuk menjepit lonjakan surja [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>dV/dt (V/μs): laju kenaikan tegangan melintasi TRIAC yang dapat memicu penyalaan palsu tanpa perintah gate.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas tegangan kerja kontinu MOV pada PLN 220–240 V: pilih V_RMS ≥ 275 V AC (kode 14D431K atau 14D471K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat motor universal berinduktansi tinggi dimatikan oleh sakelar tombol, energi induktif ½·L·I² memicu bunga api di kontak sakelar. Rangkaian snubber RC menyerap lonjakan dV/dt dan memperpanjang umur sakelar serta mencegah pemicuan liar TRIAC. Latihan: Sebutkan akibat bila varistor MOV 14D241K (rating terlalu rendah) dipasang pada jaringan PLN 230 V.</p>
  <h4>Batas Cakupan</h4><p>Gunakan resistor tipe flameproof/fusible pada jaringan snubber.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7C. Terhubung langsung dengan pengendalian TRIAC Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor snubber tanpa resistor seri sehingga terjadi lonjakan arus pelepasan yang merusak sakelar.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan Kebersihan Komutator dan Bahaya Debu Karbon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tumpukan debu karbon konduktif di sekitar celah isolasi endbell dan papan PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan pembersihan debu karbon aman untuk mencegah kebocoran arus ke casing.</p>
  <h4>Poin bahasan</h4><p>Debu sikat karbon bersifat konduktif dan dapat membentuk jembatan arus ke bodi logam (earth leakage) [S5]; pembersihan dengan kuas kering/udara bertekanan rendah [S3]; larangan menggunakan pelumas oli di komutator [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Creepage distance: jarak rambat permukaan terpendek antara bagian bertegangan 220 V dan logam luar yang bisa tersentuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tahanan isolasi (megger 500 V DC) antara terminal–casing harus tetap jauh di atas 2 MΩ (sehat: &gt;50 MΩ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cuci yang sudah beroperasi 6 tahun memicu trip ELCB/RCCB 30 mA rumah secara acak. Pemeriksaan menemukan lapisan debu karbon tebal lembap melapisi dudukan sikat hingga ke braket logam ground. Pembersihan menyeluruh mengembalikan tahanan isolasi ke &gt;100 MΩ. Latihan: Mengapa kebocoran arus sekecil 25 mA sudah wajib diwaspadai pada mesin cuci di kamar mandi lembap?</p>
  <h4>Batas Cakupan</h4><p>Detail pengujian isolasi penuh diuraikan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka bahasan kendali kecepatan elektronik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan cairan pembersih berminyak ke permukaan komutator dan ruang sikat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengendalian Kecepatan TRIAC (Phase-Angle Control)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode paling populer mengatur kecepatan motor universal AC 220 V dengan memotong sudut fasa gelombang sinus menggunakan TRIAC.</p>
  <details>
  <summary><h3>A. Prinsip Pemotongan Sudut Fasa (Phase-Angle Dimming)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan sudut penyulutan α (0°–180°) terhadap tegangan RMS efektif yang dikirim ke motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan RMS keluaran TRIAC pada berbagai sudut penyulutan α.</p>
  <h4>Poin bahasan</h4><p>Penyalaan TRIAC tiap setengah siklus AC pada sudut α lalu padam otomatis saat arus melewati nol (zero crossing) [S3]; pengubahan daya motor mulus dari ~20% hingga 100% [S4]; kesederhanaan rangkaian dengan DIAC DB3 dan potensiometer [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut penyulutan α (°): jeda fase setelah titik nol gelombang AC sebelum pulsa gate menyalakan TRIAC.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_rms(α) = V_s · √[1 − (α / π) + (sin(2α) / (2π))].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sudut penyulutan α = 90° (π/2 rad), tegangan RMS keluaran menjadi V_s × √(1 − 0,5 + 0) = 0,707 × 220 = 155,6 V (setengah daya resistif). Pada α = 120° (2π/3 rad), tegangan turun ke 0,442 × 220 = 97,3 V. Latihan: Hitung V_rms bila α = 60° (π/3 rad) pada suplai 220 V.</p>
  <h4>Batas Cakupan</h4><p>Untuk beban induktif motor, arus tertinggal sedikit sehingga sudut padam melampaui 180°.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A dan 7D. Dasar rangkaian praktis Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut α = 90° memotong tegangan RMS tepat separuh menjadi 110 V (nilainya sebenarnya 155,6 V!).</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Klasik TRIAC–DIAC dan Pemilihan Rating Komponen</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian pengatur kecepatan analog sederhana seperti pada vacuum cleaner dan bor tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rating tegangan/arus TRIAC (mis. BTA16-600B) dan ukuran heatsink.</p>
  <h4>Poin bahasan</h4><p>Penggunaan DIAC DB3 (~32 V breakover) untuk memicu gate TRIAC simetris [S3]; keunggulan seri BTA (tab terisolasi) vs BTB (tab terhubung ke MT2 — berbahaya tersengat!) [S5]; kerugian panas P_triac ≈ V_on × I_rms [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>BTA series: paket TO-220 berisolasi listrik antara pelat logam mounting dan terminal listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_disipasi ≈ 1,2 V · I_rms (W); pada I_rms = 5,0 A, TRIAC membuang panas ~6,0 W sehingga wajib memakai heatsink!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum cleaner 1.100 W (I_rms = 5,0 A) memakai TRIAC BTA16-600B (16 A, 600 V, tab terisolasi). Disipasi panas ≈ 6,0 W membutuhkan heatsink aluminium kecil di dalam jalur aliran udara isap motor agar suhu junction tetap jauh di bawah 125 °C. Latihan: Hitung disipasi panas perkiraan TRIAC (V_on = 1,2 V) pada blender berarus 2,5 A.</p>
  <h4>Batas Cakupan</h4><p>Batas tegangan 600 V (atau 800 V) dipilih untuk margin terhadap lonjakan transien jala-jala 220 V.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A. Dilengkapi kontrol digital Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Memasang TRIAC tipe BTB (non-isolated) langsung ke sasis logam perangkat tanpa lembaran isolator mika.</p>
  </details>
  <details>
  <summary><h3>C. Kendali Digital Berbasis Mikrokontroler dan Zero-Crossing Detector</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan antarmuka optocoupler isolasi antara papan kontrol 5 V dan jaringan AC 220 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi zero-crossing detector (ZCD) dan opto-TRIAC MOC3021 (random-phase).</p>
  <h4>Poin bahasan</h4><p>Mengapa phase-angle control wajib memakai opto-TRIAC non-zero-crossing (MOC3021/3023), bukan MOC3041 [S3]; isolasi keselamatan optik minimal 2,5–5 kV antara logika sentuh pengguna dan tegangan 220 V [S5]; pewaktuan tunda t_d = (α / 180°) × 10 ms [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>MOC3021: opto-TRIAC random-phase yang dapat dipicu di titik fase mana pun setelah sinyal ZCD terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi 50 Hz (1 setengah siklus = 10 ms): t_tunda = (α / 180°) × 10.000 (μs).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyulut TRIAC di sudut α = 72° pada 50 Hz, mikrokontroler menunggu interupsi ZCD lalu menunda t_d = (72 / 180) × 10.000 = 4.000 μs (4,0 ms), kemudian mengirim pulsa gate singkat 50 μs melalui MOC3021. Latihan: Hitung t_tunda (μs) untuk α = 108° pada 50 Hz dan pada 60 Hz (setengah siklus = 8.333 μs).</p>
  <h4>Batas Cakupan</h4><p>Rangkaian ZCD bertegangan AC 220 V wajib menggunakan resistor seri berdaya dan jarak isolasi PCB aman.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8B. Inti kendali mesin cuci modern Bab 9 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai opto-TRIAC bertipe zero-crossing (MOC3041) untuk dimming motor sehingga kecepatan hanya bisa 0% atau 100%.</p>
  </details>
  <details>
  <summary><h3>D. Fitur Soft-Start pada Vacuum Cleaner dan Bor Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ramping sudut α dari 140° ke 0° dalam 1–2 detik saat sakelar ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang profil soft-start untuk menekan arus start dan hentakan mekanis.</p>
  <h4>Poin bahasan</h4><p>Pengurangan arus lonjakan start hingga di bawah 50% [S4]; mencegah hentakan suara keras dan trip MCB rumah berdaya 900–1.300 VA [S3]; perpanjangan umur sabuk, roda gigi, dan sikat karbon [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Soft-start ramp: penurunan bertahap sudut penyulutan α menuju 0° selama 0,5–2,0 detik setelah tombol daya ditekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misal 100 setengah-siklus (1,0 detik pada 50 Hz): α(k) = 135° − 1,35° · k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum 1.200 W di rumah berdaya listrik 1.300 VA sering menjatuhkan MCB saat start langsung. Menambahkan modul soft-start ramp 1,2 detik memangkas lonjakan awal dari 16 A ke ~6–7 A dan menjaga MCB tetap stabil. Latihan: Hitung jumlah setengah-siklus pada 50 Hz untuk waktu ramp soft-start selama 1,5 detik.</p>
  <h4>Batas Cakupan</h4><p>Fitur soft-start tidak menggantikan proteksi stall jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8C. Sangat berguna pada desain vacuum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan sudut mulai terlalu besar (misal 170°) sehingga motor diam terlalu lama sebelum mulai berputar.</p>
  </details>
  <details>
  <summary><h3>E. Harmonisa Arus dan Degradasi Faktor Daya oleh TRIAC</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dampak gelombang arus terpotong terhadap pemanasan motor dan kualitas daya jala-jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan gelombang arus sinus murni vs gelombang terpotong TRIAC.</p>
  <h4>Poin bahasan</h4><p>Munculnya harmonisa ke-3, ke-5, dan ke-7 saat α besar [S3]; peningkatan rasio I_rms/I_avg yang menaikkan panas tembaga pada kecepatan rendah [S2]; perlunya filter EMI/choke tambahan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>THD (Total Harmonic Distortion): ukuran persentase penyimpangan gelombang arus dari sinus murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk arus tidak sinus membuat faktor daya total PF = Faktor_Daya_Pergeseran × Faktor_Distorsi turun tajam di kecepatan lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum yang diturunkan ke daya 30% dengan TRIAC (α tinggi) memperlihatkan lonjakan puncak arus tajam disertai dengung listrik kasar. Di sinilah filter choke seri dan kapasitor X2 mutlak meredam efek gangguan harmonisa ke jaringan rumah. Latihan: Mengapa motor universal lebih berbunyi berdengung saat dipelankan dengan dimmer TRIAC dibanding saat kecepatan penuh?</p>
  <h4>Batas Cakupan</h4><p>Alternatif frekuensi tinggi DC-PWM setelah penyearah jembatan mengurangi dengung namun lebih kompleks.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar ke kendali closed-loop tachometer Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan keluaran dimmer TRIAC dengan multimeter rata-rata murah lalu bingung mengapa angkanya aneh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kendali Kecepatan Closed-Loop dengan Sensor Tachometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menstabilkan putaran motor universal (terutama mesin cuci dan mixer premium) agar kecepatan tetap konstan saat beban berubah.</p>
  <details>
  <summary><h3>A. Mengapa Open-Loop TRIAC Gagal pada Beban Berubah Drastis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masalah motor terlalu kencang saat beban ringan dan melambat/mati saat beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perlunya umpan balik kecepatan pada putaran peras (spin) mesin cuci dan adonan roti.</p>
  <h4>Poin bahasan</h4><p>Sifat lunak kurva torsi–kecepatan motor seri [S1]; kebutuhan kecepatan presisi saat pengeringan pakaian (mis. 800–1.200 rpm drum) [S3]; risiko guncangan mekanis ekstrem bila motor terlalu cepat saat beban tidak seimbang [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik kecepatan (closed-loop): membandingkan kecepatan aktual sensor terhadap setpoint lalu menyesuaikan sudut penyulutan α otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Error kecepatan e(t) = n_target − n_aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mode pengeringan mesin cuci, ketika pakaian masih berat basah, motor butuh torsi besar (α kecil). Begitu air keluar dan beban menjadi ringan, kontroler otomatis memperbesar α untuk menahan kecepatan tetap tepat 1.000 rpm tanpa runaway. Latihan: Mengapa fitur ini juga sangat membantu pada mixer adonan roti saat tepung ditambahkan bertahap?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma tuning servo posisi presisi (Buku 17).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A dan 8C. Dasar sensor tacho Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan potensiometer manual saja pada mesin cuci berkapasitas besar.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Sensor Tachometer Koil Magnet (Tacho-Generator)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur sensor koil 8–16 kutub magnet kecil di ujung belakang poros motor mesin cuci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi dan memeriksa kesehatan koil tachometer dengan multimeter.</p>
  <h4>Poin bahasan</h4><p>Cincin magnet permanen multi-kutub dipasang di belakang poros dan dikelilingi koil stator kecil [S3]; keluaran tegangan AC yang frekuensi dan amplitudonya proporsional kecepatan [S3]; nilai resistansi koil tacho normal (umumnya 50–250 Ω) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Tachogenerator AC mini: sensor pasif tanpa catu daya luar yang membangkitkan sinyal AC proporsional kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_tacho = (p_tacho / 2) · (n / 60) (Hz); tegangan V_tacho ∝ n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor mesin cuci memiliki cincin magnet tacho 8-kutub (4 pasang kutub). Saat motor berputar pada kecepatan cuci 1.200 rpm (20 putaran/s), sinyal tacho memiliki frekuensi 4 × 20 = 80 Hz. Saat mode spin 12.000 rpm, frekuensinya naik 10× menjadi 800 Hz! Latihan: Hitung frekuensi tacho bila cincin magnet 16-kutub berputar pada 9.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Beberapa model modern memakai sensor Hall effect aktif sebagai pengganti koil magnet.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9A. Digunakan dalam pengendali PI Subbab 9C.</p>
  <h4>Kesalahan umum</h4><p>Memvonis papan modul elektronik rusak padahal magnet cincin tacho retak atau bergeser terlepas dari poros.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma Kendali PI Sederhana pada IC TDA1085C / MCU</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur modul pengendali kecepatan klasik mesin cuci (TDA1085C) maupun mikrokontroler modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi bagian proporsional (P), integral (I), dan pembatas arus (current limit).</p>
  <h4>Poin bahasan</h4><p>Prinsip pengatur PI menghitung sudut α baru tiap setengah siklus AC berdasarkan selisih kecepatan [S3]; fungsi ramp start terkendali untuk mencegah hentakan [S3]; deteksi kegagalan tacho (hilang sinyal → langsung hentikan TRIAC!) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan tacho (tacho fault): kondisi motor menyala 100% penuh seketika akibat kontroler membaca kecepatan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>U_koreksi = K_p · e + K_i · ∫ e dt; hasil diklem ke rentang aman α ∈ [0°, 150°].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika koil tachometer putus pada mesin cuci saat mencuci pelan, mikrokontroler menerima pembacaan 0 rpm sehingga mengirim daya 100% penuh (α = 0°)! Karena itu, firmware wajib dilengkapi pengaman timeout: bila arus besar tapi sinyal tacho tetap nol selama &gt;1 detik, TRIAC langsung dimatikan dan tampil kode error. Latihan: Jelaskan mengapa kontrol D (derivatif) biasanya tidak dipakai pada kontroler TRIAC 50 Hz yang beriak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode register lengkap untuk mikrokontroler spesifik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9B. Diterapkan pada aplikasi mesin cuci Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjembatani atau melepas kabel sensor tachometer saat uji coba tanpa pengawasan.</p>
  </details>
  <details>
  <summary><h3>D. Pembalikan Arah Putar Drum Menggunakan Dua Relai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengkabelan pembalikan arah jangkar terhadap medan stator secara aman saat motor berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan skema relai pembalik arah (reversing relay) pada motor universal mesin cuci.</p>
  <h4>Poin bahasan</h4><p>Syarat pembalikan arah: balik polaritas salah satu saja (jangkar ATAU medan stator, bukan keduanya!) [S1]; jeda mati wajib (dwell time) 1–3 detik agar poros berhenti penuh sebelum relai berpindah [S3]; pencegahan busur las kontak relai [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dwell time pembalikan: jeda waktu TRIAC dimatikan sepenuhnya sebelum relai membalik sambungan fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: matikan TRIAC → tunggu kecepatan = 0 (dari tacho) → alihkan relai arah → mulai ramp soft-start.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama siklus pencucian bolak-balik mesin cuci, drum berputar kanan 12 detik, berhenti 3 detik (relai berpindah saat arus nol), lalu berputar kiri 12 detik. Berpindah relai saat motor masih berputar kencang langsung menghasilkan lonjakan arus plugging dan mengelas kontak relai. Latihan: Apa yang terjadi bila polaritas stator dan jangkar sama-sama dibalik secara bersamaan?</p>
  <h4>Batas Cakupan</h4><p>Relai pembalik selalu dirancang berpindah dalam keadaan tidak berarus (zero-current switching).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9C. Kritis untuk keamanan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membalik kedua pasangan kabel motor (masuk fasa &amp; netral) untuk membalik arah putaran motor universal.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Ketidakseimbangan Beban (Unbalance Detection) via Arus</h3></summary>
  <p><strong>Catatan:</strong> Mengenal pemanfaatan fluktuasi sinyal tacho dan arus untuk mendeteksi cucian menggumpal sebelum spin tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara kontroler menurunkan kecepatan spin otomatis saat terdeteksi getaran berlebih.</p>
  <h4>Poin bahasan</h4><p>Gumpalan pakaian basah menyebabkan variasi periodik torsi beban tiap 1 putaran drum [S3]; pembacaan riak kecepatan pada sensor tacho sebagai detektor unbalance murah tanpa akselerometer [S4]; percobaan ulang distribusi cucian (redistribution) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Unbalance detection: mekanisme proteksi mesin cuci untuk mencegah guncangan keras saat pemerasan kecepatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika amplitudo riak Δn melewati ambang batas, mesin membatalkan ramp spin lalu memutar pelan bolak-balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum naik ke 1.000 rpm, mesin cuci berputar pelan ~100 rpm sambil mengukur riak sinyal tacho. Jika satu selimut basah menggumpal di satu sisi, kontroler mendeteksi lonjakan beban berulang tiap 0,6 detik dan mengulang penguraian cucian sebelum mencoba spin ulang. Latihan: Sebutkan satu alasan mekanis mengapa spin penuh dalam keadaan tidak seimbang sangat berbahaya bagi bantalan drum.</p>
  <h4>Batas Cakupan</h4><p>Beberapa model premium menambahkan sensor akselerometer MEMS di bodi tangki.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka bahasan keselamatan &amp; proteksi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin cuci yang berhenti mengulang putaran lambat saat spin sedang mengalami kerusakan motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Keselamatan Listrik IEC 60335 dan Proteksi Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas standar keselamatan alat rumah tangga bertegangan 220 V: insulasi ganda, sekering termal, proteksi arus lebih, dan proteksi sentuh.</p>
  <details>
  <summary><h3>A. Insulasi Dasar, Insulasi Ganda (Kelas II), dan Pembumian (Kelas I)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perlindungan anti-sengat pada vacuum plastik (Kelas II) vs rangka logam mesin cuci (Kelas I).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali simbol kotak ganda dan menentukan persyaratan kabel ground pengaman.</p>
  <h4>Poin bahasan</h4><p>Standar IEC 60335-1: alat Kelas I mengandalkan isolasi dasar + ground pelindung (PE) [S5]; alat Kelas II (blender/vacuum plastik) mengandalkan isolasi ganda atau diperkuat tanpa pin ground [S5]; perlindungan RCCB/ELCB 30 mA di ruang basah [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas II (Double Insulation): memiliki dua lapis penghalang isolasi terpisah sehingga bagian logam luar tidak dapat bertegangan meski lapisan pertama gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahan uji tegangan dielektrik (hi-pot) tipikal Kelas I ≈ 1.000–1.500 V AC; Kelas II ≈ 2.500–3.000 V AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bodi mesin cuci logam wajib menggunakan colokan 3-pin ber-ground (Kelas I) sehingga bila kabel internal terkelupas menyentuh rangka, arus gangguan mengalir ke ground dan memutus MCB/RCCB seketika. Sebaliknya, hand mixer berpelapis plastik tebal menggunakan colokan 2-pin berlogo kotak ganda. Latihan: Mengapa sangat berbahaya memotong pin ground colokan 3-pin mesin cuci?</p>
  <h4>Batas Cakupan</h4><p>Standar pengujian laboratorium penuh mengikuti IEC 60335-2-2 (vacuum), -2-7 (mesin cuci), dan -2-14 (alat dapur).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7E. Menjamin keselamatan pengguna akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh bodi logam mesin cuci tanpa ground saat sedang berdiri telanjang kaki di lantai kamar mandi basah.</p>
  </details>
  <details>
  <summary><h3>B. Sekering Termal Sekali-Pakai (TCO) versus Bimetal Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengaman panas terbenam di lilitan stator yang memutus arus saat suhu kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis proteksi termal yang tepat untuk motor blender, mixer, dan vacuum.</p>
  <h4>Poin bahasan</h4><p>TCO (Thermal Cutoff / sekering termal) sekali-pakai umum di blender/kipas murah [S5]; sakelar bimetal klik otomatis (auto-reset) atau manual-reset pada vacuum dan mixer berat [S5]; bahaya reset otomatis pada perangkat berpisau tajam bila colokan tidak dicabut! [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu fungsi T_f (°C): ambang suhu tepat saat sekering termal meleleh atau bimetal membuka kontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan T_f berada sedikit di bawah batas degradasi isolasi (mis. 115–130 °C untuk stator Kelas B/F).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blender yang macet es memutus sakelar bimetal manual-reset (tombol merah di bawah alas). Karena reset bersifat manual, pisau tidak akan tiba-tiba menyala kembali secara mengejutkan setelah motor dingin dan membahayakan jari pengguna yang sedang membersihkan wadah. Latihan: Mengapa dilarang keras menjembatani (bypass) sekering termal putus dengan kawat langsung?</p>
  <h4>Batas Cakupan</h4><p>Pada motor mesin cuci, sensor termal sering terpasang langsung di blok terminal stator seri terhadap jangkar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D dan 6B. Bagian penting servis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sekering termal putus di blender tanpa menyelidiki apakah rotor atau bantalan yang menyebabkan panas berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Arus Lebih (MCB, Sekering Kaca, dan Soft-Fuse)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan koordinasi arus pengaman agar tahan lonjakan start normal namun cepat putus saat hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rating sekering slow-blow (tipe T) sesuai daya perangkat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sekering tipe F (fast) vs tipe T (time-lag/slow-blow) untuk menahan inrush start motor [S5]; proteksi hubung singkat papan elektronik TRIAC agar tidak meledak [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_n sekering tipe T umumnya dipilih sekitar 1,25–1,6× arus kerja nominal I_rms motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk vacuum 1.100 W (I_nom = 5,0 A pada 220 V), pilih sekering lambat T 6,3 A atau T 8 A / 250 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila vacuum 1.100 W dipasangi sekering cepat F 5 A, arus start 13 A langsung memutus sekering di tarikan pertama. Memakai sekering lambat T 8 A menahan lonjakan start singkat namun tetap memutus cepat saat terjadi hubung singkat lilitan (&gt;40 A). Latihan: Tentukan jenis dan rating sekering yang cocok untuk blender 440 W pada 220 V (cos φ = 0,90).</p>
  <h4>Batas Cakupan</h4><p>Pastikan kapasitas pemutusan (breaking capacity) sekering memadai untuk jaringan PLN.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5B. Terhubung ke pengujian Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekering 20 A di dalam kabel blender kecil sehingga kabel meleleh sebelum sekering sempat putus.</p>
  </details>
  <details>
  <summary><h3>D. Pengaman Mekanis: Interlock Tutup Blender dan Pintu Mesin Cuci</h3></summary>
  <p><strong>Catatan:</strong> Memahami kewajiban sakelar interlock listrik untuk mencegah akses ke bagian berputar 15.000 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara kerja micro-switch interlock dan risiko memodifikasinya.</p>
  <h4>Poin bahasan</h4><p>Sakelar micro-switch tutup wadah blender dan pengunci pintu (door lock PTC) mesin cuci [S5]; kewajiban memutus motor dalam waktu sangat singkat saat tutup dibuka [S5]; bahaya menjembatani interlock demi kemudahan servis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock keselamatan: sakelar mekanis/elektrik yang menjamin motor tidak dapat berputar saat penutup pelindung terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mesin cuci front-loading, kunci pintu PTC menahan pintu tetap tertutup 1–2 menit setelah daya mati hingga drum benar-benar diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blender modern tidak akan mau menyala bila gelas tidak terkunci penuh menekan pin micro-switch interlock. Pada mesin cuci, jika kunci pintu PTC gagal mengunci, papan kontrol menolak memulai siklus spin demi keselamatan pengguna. Latihan: Sebutkan dua bahaya serius bila seseorang mengganjal sakelar interlock blender agar tetap menyala tanpa tutup.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas prinsip keselamatan mekanis–elektrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A–10C. Kritis bagi operasional aman Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengganjal sakelar interlock pintu mesin cuci atau tutup blender saat pemakaian harian.</p>
  </details>
  <details>
  <summary><h3>E. Jarak Bebas, Creepage PCB, dan Kabel Tahan Panas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan tata letak jarak konduktor 220 V di dalam perangkat kompak dan lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa jarak aman (clearance/creepage) minimum jalur 220 V AC pada papan driver TRIAC.</p>
  <h4>Poin bahasan</h4><p>Persyaratan minimum jarak rambat permukaan ~2,5–3,0 mm antara jalur L dan N (polusi tingkat 2) [S5]; slot isolasi udara di bawah optocoupler [S5]; pemakaian kabel tahan panas silikon/fiberglass di dekat belitan stator [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Clearance: jarak terpendek melalui udara; Creepage: jarak terpendek sepanjang permukaan papan isolator PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sisi isolasi diperkuat antara 220 V AC dan tombol logika 5 V sentuh pengguna, jarak rambat minimum umumnya ≥ 6,0–8,0 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan kontrol mesin cuci melapisi seluruh PCB dengan conformal coating (pernis pelindung lembap) agar uap air sabun tidak menjembatani jalur 220 V dan jalur 5 V tombol panel. Latihan: Jelaskan fungsi celah potongan (routing slot) memanjang di bawah optocoupler MOC3021 pada PCB AC–DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan panduan standar desain PCB tegangan tinggi penuh IEC 60664.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka bahasan pengujian parameter Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kabel PVC biasa menempel langsung ke rangka stator motor panas hingga isolasi meleleh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengukuran, Uji Bangku, dan Karakterisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur pengukuran aman parameter resistansi, impedansi, isolasi, dan kecepatan pada motor universal bertegangan 220 V.</p>
  <details>
  <summary><h3>A. Pengukuran Resistansi Terpisah Stator dan Jangkar</h3></summary>
  <p><strong>Catatan:</strong> Memetakan resistansi kedua koil stator serta resistansi jangkar lewat sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketidakseimbangan koil stator dan putus segmen jangkar dengan multimeter.</p>
  <h4>Poin bahasan</h4><p>Pengukuran koil stator kiri vs kanan (deviasi sehat di bawah 3–5%) [S1]; pengukuran jangkar di beberapa posisi putar [S3]; pengujian resistansi rendah akibat lilitan terhubung singkat (shorted turn) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan koil stator: R_f1 ≈ R_f2 (menjamin simetri fluks dan kinerja redaman EMI sama di kedua kutub).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_tot = R_f1 + R_f2 + R_a (diukur pada suhu ruang 25 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor vacuum yang terasa lemah dan sangat panas memperlihatkan R_f1 = 1,8 Ω dan R_f2 = 0,7 Ω. Penurunan tajam di koil kedua membuktikan adanya shorted turn parah sehingga stator wajib diganti. Latihan: Hitung total resistansi R_tot bila R_f1 = 2,4 Ω, R_f2 = 2,5 Ω, dan R_a terukur rata-rata 3,2 Ω.</p>
  <h4>Batas Cakupan</h4><p>Selalu pastikan colokan listrik dicabut sepenuhnya sebelum mengukur resistansi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A. Dipakai langsung dalam diagnostik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya dari ujung colokan 220 V tanpa memisahkan pemeriksaan koil stator dan jangkar.</p>
  </details>
  <details>
  <summary><h3>B. Uji Drop Tegangan Antar-Segmen Komutator (Bar-to-Bar Test)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lilitan jangkar putus atau terhubung singkat dengan injeksi arus DC rendah aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan bar-to-bar test pada komutator dan membaca anomali tegangan milivolt.</p>
  <h4>Poin bahasan</h4><p>Injeksi arus DC kecil (mis. 0,5–1,0 A) lewat dua sikat lalu ukur tegangan mV antar tiap pasangan segmen bersebelahan [S3]; pembacaan seragam = sehat, mendekati 0 mV = segmen short, melonjak tinggi = kumparan/riser putus [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bar-to-bar test: metode diagnostik paling presisi untuk memeriksa kesehatan seluruh kumparan rotor tanpa membongkar lilitan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normal: deviasi tegangan antar semua segmen di bawah ±5–10% dari nilai rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran bar-to-bar pada rotor 12-segmen menunjukkan rata-rata 110 mV per pasang, tetapi pada pasangan segmen 7–8 terbaca 15 mV (short antar lilitan) dan pada 3–4 terbaca 950 mV (putus kawat di riser!). Latihan: Jelaskan mengapa uji bar-to-bar jauh lebih akurat daripada sekadar mengecek resistansi dari kedua sikat saja.</p>
  <h4>Batas Cakupan</h4><p>Untuk rotor rusak di dalam, umumnya lebih ekonomis diganti rotor utuh atau motor lengkap.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3B. Metode andalan bengkel servis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira warna permukaan komutator bersih menjamin tidak ada kumparan internal yang putus.</p>
  </details>
  <details>
  <summary><h3>C. Uji Tahanan Isolasi (Insulation Resistance / Megger Test)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keamanan kebocoran arus ke bodi logam menggunakan tegangan uji 500 V DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan kriteria lulus/gagal uji isolasi stator dan rotor terhadap poros/casing.</p>
  <h4>Poin bahasan</h4><p>Pemakaian megger 500 V DC antar konduktor listrik terhadap inti besi stator dan poros rotor [S5]; ambang standar minimum pasca-servis &gt;2 MΩ (sehat: &gt;50–100 MΩ) [S5]; larangan menyentuh probe saat uji berlangsung [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Insulation Resistance (IR, MΩ): ukuran kualitas bahan isolasi email, kertas slot, dan plastik penahan dari kebocoran arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kabel sensor tacho dan papan elektronik TRIAC terputus sebelum melakukan uji 500 V DC!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor mesin cuci lembap setelah kebocoran seal air terbaca IR = 0,4 MΩ ke bodi (GAGAL — berbahaya menyengat dan akan memutus ELCB!). Setelah dikeringkan oven hangat 70 °C selama beberapa jam, IR kembali naik ke 85 MΩ. Latihan: Mengapa uji ohmmeter biasa 3 V dari multimeter saku sering gagal mendeteksi kerusakan isolasi 220 V?</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah menguji papan PCB elektronik dengan tegangan 500 V DC megger.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7E dan 10A. Menjamin keamanan kerja sebelum uji daya.</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali motor lembap ber-IR rendah ke mesin cuci karena ohmmeter biasa tidak menunjukkan hubung singkat penuh.</p>
  </details>
  <details>
  <summary><h3>D. Uji Daya Aman Menggunakan Seri Bohlam (Dim-Bulb Tester)</h3></summary>
  <p><strong>Catatan:</strong> Teknik bengkel berbiaya murah untuk mencegah ledakan MCB saat pertama kali menguji motor pasca-perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan nyala bohlam pijar seri saat pengujian awal motor universal.</p>
  <h4>Poin bahasan</h4><p>Pemasangan lampu pijar filamen 100 W–150 W seri terhadap motor 220 V [S3]; nyala redup atau menyala terang lalu meredup = normal; nyala terang terus-menerus = ada hubung singkat berat! [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Dim-bulb tester: pembatas arus uji alami berbasis filamen lampu pijar non-linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus uji dibatasi aman oleh resistansi filamen panas sehingga mencegah kerusakan berantai pada papan TRIAC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mengganti TRIAC rusak pada mesin cuci, pengujian pertama dilakukan lewat bohlam seri 100 W. Saat dinyalakan, bohlam menyala sebentar lalu redup sementara motor berputar pelan — menandakan aman sebelum dihubungkan ke 220 V langsung. Latihan: Apa yang diindikasikan jika bohlam seri menyala sangat terang dan motor tidak berputar sama sekali?</p>
  <h4>Batas Cakupan</h4><p>Wajib memakai lampu pijar filamen lama (bukan LED atau CFL!).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11C. Melindungi papan kontrol Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghubungkan papan TRIAC baru ke jaringan PLN 220 V tanpa memeriksa apakah motor di baliknya masih korslet.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kecepatan, Arus True-RMS, dan Daya Aktif</h3></summary>
  <p><strong>Catatan:</strong> Mengukur titik kerja nyata motor universal pada beban terpasang dengan alat ukur yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur n (rpm) dengan tachometer optik tanpa kontak dan membaca daya aktif sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tachometer laser/optik berjarak aman dari bilah berputar 15.000 rpm [S3]; pembacaan clamp meter True-RMS dan wattmeter AC [S4]; pencatatan kurva uji suhu 15 menit [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>True-RMS: kemampuan alat ukur menghitung nilai efektif sejati gelombang arus non-sinus/terpotong TRIAC.</p>
  <h4>Rumus &amp; prosedur</h4><p>PF = P_watt / (V_rms · I_rms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji beban vacuum cleaner menunjukkan V = 221 V, I_rms = 4,90 A, P = 1.015 W, dan kecepatan 17.800 rpm. Faktor daya aktual PF = 1.015 / (221 × 4,90) = 0,937 (sangat baik untuk beban berkecepatan tinggi!). Latihan: Hitung faktor daya terukur bila wattmeter membaca 320 W, V = 220 V, dan I_rms = 1,85 A pada blender yang dikendalikan TRIAC.</p>
  <h4>Batas Cakupan</h4><p>Jangan memakai tachometer kontak mekanis di kecepatan 20.000 rpm karena berisiko terlempar berbahaya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka tiga bab aplikasi utama (Bab 12–14).</p>
  <h4>Kesalahan umum</h4><p>Mengukur kecepatan motor universal tanpa beban untuk membandingkannya dengan spesifikasi berbeban katalog.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Vacuum Cleaner: Turbin dan Aliran Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori motor universal berkecepatan ultra-tinggi pada sistem kipas turbin,pendinginan aliran udara, dan kontrol daya isap vacuum cleaner.</p>
  <details>
  <summary><h3>A. Tipe Aliran Udara: Flow-Through versus Bypass Cooling</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur udara hisap debu pada vacuum kering biasa dari vacuum basah/kering (wet &amp; dry).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa motor vacuum basah wajib bertipe bypass cooling.</p>
  <h4>Poin bahasan</h4><p>Pada tipe flow-through (vacuum rumah kering), udara debu tersaring melewati stator dan mendinginkan motor [S3]; pada tipe bypass (wet/dry), kipas terpisah mengisap udara luar bersih untuk mendinginkan motor sehingga tahan uap air [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bypass motor: motor vacuum yang memisahkan ruang udara kerja basah dari ruang listrik belitan dan sikat karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Risiko tipe flow-through: jika filter HEPA robek atau menyedot air, motor langsung kotor, berkarat, dan hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum cleaner cuci karpet atau industri basah selalu memakai motor bypass dua jalur agar air yang terisap ke tangki tidak pernah menyentuh sikat karbon 220 V. Latihan: Jelaskan mengapa pada vacuum flow-through, kantong debu yang tersumbat penuh sekaligus mengurangi pendinginan motor.</p>
  <h4>Batas Cakupan</h4><p>Detail desain tangki dan pemisah siklon berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3E dan 5C. Dasar analisis impeler Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Memakai vacuum cleaner rumah tipe flow-through untuk menyedot genangan air di lantai.</p>
  </details>
  <details>
  <summary><h3>B. Interaksi Motor Universal dan Impeler Sentrifugal Multi-Tahap</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan putaran 18.000–25.000 rpm dengan tekanan vakum (kPa) dan aliran udara (L/s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva vakum–aliran udara dan dampak penyumbatan selang.</p>
  <h4>Poin bahasan</h4><p>Impeler tunggal (aliran besar, vakum sedang) vs dua/tiga tahap seri (vakum tinggi) [S4]; sifat paradoks vacuum: daya hisap tertinggi (airwatt maks) tercapai di pertengahan bukaan, bukan saat tertutup rapat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Airwatt = Aliran udara (m³/s) × Tekanan vakum (Pa) × 1 (atau L/s × kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat selang ditutup rapat (Q = 0), beban udara turun sehingga kecepatan motor naik tinggi (mendengung melengking) dan arus turun ~25–35%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum memiliki tekanan maksimum 22 kPa (saat tertutup) dan aliran maks 45 L/s (saat terbuka penuh). Titik airwatt maksimum terjadi kira-kira di tengah (mis. Q = 25 L/s, ΔP = 12 kPa → 25 × 12 = 300 AW). Latihan: Hitung daya hisap (AW) jika pada bukaan kerja terukur Q = 30 L/s dan vakum ΔP = 10,5 kPa.</p>
  <h4>Batas Cakupan</h4><p>Vacuum modern berbasis baterai umumnya menggunakan motor BLDC super-kecil (100.000 rpm, lihat Buku 19).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A. Menghubungkan ke kontrol daya Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menilai kekuatan vacuum cleaner hanya dari angka 'Max Watt' stiker bodi alih-alih nilai vakum (kPa) dan aliran (L/s).</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan Daya Isap TRIAC dan Manajemen Panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemasangan modul dimmer TRIAC geser di bodi vacuum untuk mengatur kekuatan isap gorden vs karpet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kecukupan aliran pendingin saat daya diturunkan melalui TRIAC.</p>
  <h4>Poin bahasan</h4><p>Pemakaian potensiometer geser + BTA16-600B untuk menggeser kecepatan dari 50% ke 100% [S3]; integrasi soft-start agar start mulus pada MCB 900 VA [S4]; penempatan heatsink TRIAC di jalur udara masuk [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode rendah (50%), arus dan panas turun tetapi kecepatan kipas juga turun sehingga keseimbangan termal wajib diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya input ≈ 1.200 W (penuh) → ~500 W (mode gorden lembut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menyedot tirai tipis, menurunkan slider daya vacuum ke ~45% menurunkan tekanan vakum drastis agar kain tidak tersangkut di ujung nozel sambil memangkas suara bising secara signifikan. Latihan: Mengapa modul TRIAC vacuum biasanya dipasang tepat di jalur aliran udara dingin sebelum melewati motor?</p>
  <h4>Batas Cakupan</h4><p>Detail skema PCB pengatur fase telah dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8B dan 8D. Menjamin umur komponen.</p>
  <h4>Kesalahan umum</h4><p>Memasang modul TRIAC pengganti di luar jalur aliran udara pendingin sehingga cepat overheat dan rusak.</p>
  </details>
  <details>
  <summary><h3>D. Filter HEPA, Penyumbatan, dan Proteksi Termal Vacuum</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek kenaikan hambatan filter terhadap suhu motor flow-through dan kerja katup bypass mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi katup pengaman vakum (relief valve) pada selang atau bodi vacuum.</p>
  <h4>Poin bahasan</h4><p>Katup pegas relief valve terbuka otomatis saat selang tersumbat agar udara segar tetap mendinginkan motor [S3]; kenaikan tajam suhu belitan bila filter debu penuh debu semen halus [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Relief valve mekanis: katup pegas yang membuka jalur udara bantu saat tekanan vakum melampaui batas aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembersihan filter secara rutin menjaga arus dan suhu motor tetap stabil sesuai spesifikasi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum yang dipakai menyedot debu gypsum/semen halus langsung menyumbat pori filter HEPA dalam beberapa menit. Tanpa aliran udara pendingin, sakelar termal bimetal memutus daya dalam 5–8 menit untuk mencegah motor terbakar. Latihan: Jelaskan mengapa debu semen sangat cepat merusak sikat dan bantalan bola vacuum rumah biasa.</p>
  <h4>Batas Cakupan</h4><p>Gunakan vacuum industri ber-filter cyclone atau kantong kertas khusus untuk debu halus bangunan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A–12C. Melengkapi perawatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengganjal katup pengaman udara (relief valve) agar tidak terbuka saat selang tersumbat.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terhitung: Analisis Daya &amp; Suara Vacuum 1.200 W</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perhitungan lengkap arus, efisiensi, kecepatan, dan proteksi vacuum cleaner rumah tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun profil audit kelistrikan satu unit vacuum cleaner siap uji.</p>
  <h4>Poin bahasan</h4><p>Data kasus: V = 220 V, P_in = 1.150 W, PF = 0,94, kecepatan kerja 18.000 rpm, I_start AC = 13,5 A [S4]; verifikasi ukuran kabel, sekering, filter EMI X2/Y2, dan soft-start [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan menyeluruh: I_rms = P_in / (V · PF).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_rms = 1.150 / (220 × 0,94) = 5,56 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan I_rms = 5,56 A, dipilih kabel daya minimal 0,75–1,0 mm² (2×0,75 mm² isolasi ganda), sekering lambat T 8 A, filter X2 0,22 μF + 2× Y2 3,3 nF, dan soft-start ramp 1,0 s. Daya rugi motor ≈ 420 W dibuang oleh aliran udara dingin ~25 L/s (kenaikan suhu udara hanya ~14 °C!). Latihan: Hitung kenaikan suhu udara pendingin bila laju aliran udara turun separuh menjadi 12,5 L/s (asumsi c_p·ρ ≈ 1,2 kJ/(m³·°C)).</p>
  <h4>Batas Cakupan</h4><p>Angka aliran merupakan estimasi sistem tipikal rumah tangga.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan beralih ke aplikasi mesin cuci pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel ekstensi tipis panjang berdiameter 0,5 mm² yang tergulung saat vacuum 1.200 W menyala lama hingga gulungan meleleh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Mesin Cuci: Kecepatan Ganda dan Spin Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan motor AC universal pada mesin cuci front-loading klasik yang sanggup beralih mulus dari kecepatan cuci pelan ke spin ribuan rpm.</p>
  <details>
  <summary><h3>A. Rasio Pulley Sabuk Besar dan Rentang Kecepatan Drum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konversi putaran motor 500–16.000 rpm ke kecepatan drum 45–1.200 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio puli penggerak dan kebutuhan kecepatan motor di mode cuci vs peras.</p>
  <h4>Poin bahasan</h4><p>Rasio transmisi puli V-belt/poly-V khas 1:10 hingga 1:14 [S3]; kecepatan cuci lembut 40–55 rpm drum (motor ~500–700 rpm) vs spin tinggi 1.000–1.400 rpm drum (motor ~12.000–16.000 rpm) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio puli i = D_drum / D_motor; pada pulley 280 mm dan 22 mm, i = 12,73.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_motor = i · n_drum; T_drum = T_motor · i · η_belt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cuci ber-rasio i = 12,5 (η_belt = 0,92). Saat mencuci pada 48 rpm drum, motor cukup berputar 600 rpm sambil menyediakan torsi drum berlipat ganda. Saat spin 1.000 rpm drum, motor melesat ke 12.500 rpm. Latihan: Hitung kecepatan motor bila rasio puli i = 11,5 dan target spin 1.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Sabuk poly-V bergalur menjaga tidak terjadinya selip pada beban start basah berat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9A–9B. Menjelaskan tantangan kontrol torsi Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan sabuk terlalu kaku sehingga membebani bantalan depan motor secara radial berlebihan.</p>
  </details>
  <details>
  <summary><h3>B. Profil Siklus Cuci, Distribusi, dan Peras (Spin)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perubahan kebutuhan torsi dan kecepatan di tiap fase siklus pencucian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan beban arus dan perilaku kontroler TRIAC di seluruh fase pencucian.</p>
  <h4>Poin bahasan</h4><p>Fase cuci (bolak-balik tiap 12–15 detik dengan jeda 3 detik) [S3]; fase distribusi (~90–120 rpm agar cucian menempel merata di dinding drum) [S3]; fase spin tinggi (ramp bertahap hingga 1.000+ rpm) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Mode distribusi: kecepatan kritis sentrifugal saat gaya sentrifugal cucian tepat mengimbangi gravitasi (ω²·r &gt; g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan kritis drum jari-jari r = 0,25 m: n_kritis = (60/2π)·√(9,81/0,25) ≈ 59,8 rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar pakaian mulai menempel rata di dinding drum berjari-jari 0,25 m tanpa jatuh menumpuk, kecepatan wajib melampaui 60 rpm (umumnya dipilih 95–110 rpm selama fase distribusi). Latihan: Hitung kecepatan kritis drum berjari-jari r = 0,28 m.</p>
  <h4>Batas Cakupan</h4><p>Nilai kecepatan aktual diatur oleh firmware sesuai berat cucian.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A. Terhubung dengan unbalance detection Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengira lonjakan arus tinggi saat baru mulai spin menandakan kerusakan motor padahal itu beban akselerasi air basah.</p>
  </details>
  <details>
  <summary><h3>C. Pengkabelan Konektor 6–8 Pin Motor Mesin Cuci Universal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi kabel standar motor mesin cuci (2× tacho, 2× sikat/jangkar, 2× medan, + opsional tap/termal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji seluruh pin konektor motor mesin cuci di meja servis secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Pemetaan konektor umum 6-pin: pin 1–2 koil tachometer (~50–250 Ω), pin 3–4 sikat/jangkar (~2–6 Ω), pin 5–6 medan stator (~1,5–4 Ω) [S5]; penyambungan uji seri jangkar + stator lewat satu jembatan kabel [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal cutout terintegrasi umumnya terpasang seri pada jalur belitan stator atau di blok terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji jalan motor secara singkat di bangku: hubungkan pin 3 ke 5 (seri), lalu beri tegangan uji rendah ke pin 4 dan 6 (lewat dim-bulb!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan konektor 6-pin menemukan pasangan 1–2 = 185 Ω (tacho ok), 3–4 = OL (sikat habis!), dan 5–6 = 2,2 Ω (stator ok). Cukup mengganti sepasang sikat karbon tanpa mengganti motor! Latihan: Jika pasangan 5–6 (stator) terukur OL, komponen apa di dalam stator yang wajib diperiksa pertama kali?</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah menghubungkan pin koil tachometer ke tegangan AC 220 V!</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9B dan 11A. Sangat praktis untuk teknisi servis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Salah menghubungkan tegangan 220 V ke pin tachometer sehingga langsung membakar koil sensor dan modul PCB.</p>
  </details>
  <details>
  <summary><h3>D. Peran Peredam Getaran dan Keselarasan Rangka</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlindungan motor dari guncangan cucian tidak seimbang serta bahaya kebocoran air seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai pengaruh kerusakan shock absorber dan bearing drum terhadap beban motor.</p>
  <h4>Poin bahasan</h4><p>Kebocoran seal poros drum memicu tetesan air tepat ke konektor motor di bawah drum [S5]; bearing drum macet menaikkan arus dan memicu keausan sikat ekstrem [S3]; peredam getaran rusak menyebabkan kabel motor lelah patah [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Beban terseret (drag load): torsi gesek berlebih dari bantalan drum yang berkarat sehingga motor bekerja di atas arus rating.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan cepat: lepas sabuk lalu putar drum dengan tangan; drum harus berputar mulus dan hening.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 7 tahun, bearing drum mesin cuci mulai kasar sehingga bunyi mesin seperti pesawat terbang saat spin. Beban gesek naik memaksa motor menarik arus berlebih dan cepat menghabiskan sikat baru dalam hitungan bulan. Latihan: Mengapa disarankan selalu melepaskan sabuk untuk membedakan suara bearing drum vs suara bearing motor?</p>
  <h4>Batas Cakupan</h4><p>Pembongkaran bearing drum berada di luar lingkup motor listrik buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A. Mendukung pencegahan kerusakan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Terus mengganti sikat motor yang cepat habis tanpa memperbaiki kebocoran air atau bearing drum yang seret.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Mesin Cuci Modern ke Motor Inverter BLDC</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi energi, suara, dan ketiadaan sikat antara universal konvensional dan BLDC inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan produsen beralih ke direct-drive BLDC pada model hemat energi.</p>
  <h4>Poin bahasan</h4><p>Eliminasi sikat karbon menghilangkan debu hitam dan suara desis komutator [S3]; penghematan daya listrik hingga 20–40% berkat efisiensi motor lebih tinggi [S4]; penghilangan sabuk pada arsitektur direct-drive [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelebihan motor universal tetap terletak pada harga suku cadang murah dan kemudahan perbaikan tanpa mengganti papan inverter mahal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujukan detail motor BLDC terdapat pada Buku 19.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cuci universal berisik ~72 dBA saat spin namun harga motor dan sikatnya sangat terjangkau. Mesin cuci BLDC inverter menekan bising spin ke ~62–65 dBA dan menghemat energi, tetapi kerusakan papan inverter biayanya lebih tinggi. Latihan: Sebutkan dua keunggulan praktis motor universal bagi layanan servis di daerah terpencil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema pengendali FOC inverter 3-fasa (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan beralih ke aplikasi dapur: Blender dan Mixer (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua mesin cuci front-loading otomatis memakai motor inverter tanpa sikat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi Blender, Mixer, dan Peralatan Dapur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas motor universal kompak berdaya 150–1.000 W pada peralatan dapur dengan beban kejut, siklus S2, dan pengaturan kecepatan tombol/tap.</p>
  <details>
  <summary><h3>A. Beban Kejut Pisau Blender dan Torsi Pemecah Es</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan arus saat pisau blender menghantam potongan es atau bumbu keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung torsi dan kebutuhan daya cadangan pada blender berkecepatan 12.000–20.000 rpm.</p>
  <h4>Poin bahasan</h4><p>Profil beban impulsif sesaat diikuti putaran ringan cepat [S4]; fungsi tombol 'Pulse' untuk memecah beban keras tanpa memanaskan belitan berlama-lama [S3]; kopling karet/gigi nilon sebagai pengaman putus mekanis (sacrificial gear) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sacrificial drive coupling: kopling gigi karet/plastik yang sengaja patah/selip saat pisau macet penuh untuk menyelamatkan motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi potong puncak T_pk ≈ P_maks / ω_beban; pada 600 W dan 10.000 rpm (1.047 rad/s), T_pk ≈ 0,57 N·m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menghancurkan es batu, arus blender 400 W melonjak dari 1,4 A menjadi 4,2 A selama 0,3 detik. Jika pengguna menekan tombol Pulse (ON 1 detik, OFF 2 detik), pemanasan rata-rata tetap aman di bawah batas sekering termal. Latihan: Hitung arus RMS ekuivalen apabila arus 4,0 A ditarik 2 detik lalu mati 6 detik.</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan wadah dan interlock telah dibahas di Bab 10D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A dan 6C. Dasar analisis mixer Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Memasang kopling logam kaku sebagai pengganti kopling karet asli blender yang sengaja dirancang mudah putus saat macet.</p>
  </details>
  <details>
  <summary><h3>B. Mixer Dapur (Hand &amp; Stand Mixer): Torsi Rendah vs Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan putaran lambat bertorsi tinggi untuk adonan roti dengan putaran cepat pengocok telur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penggunaan girboks cacing (worm gear) di dalam mixer untuk menurunkan kecepatan dan menaikkan torsi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan motor universal kecil 12.000 rpm yang diturunkan oleh roda gigi cacing rasio 1:15 hingga 1:30 ke pengocok [S3]; fungsi tap belitan stator atau modul TRIAC [S3]; beban torsi tinggi kontinu saat mengaduk adonan kental [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Worm gear (gigi cacing): pasangan gigi reduksi kompak yang memberi rasio besar sekaligus bersifat tidak mudah berputar balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rasio i = 20 dan efisiensi η_g = 0,70, torsi pengocok T_out = 20 × 0,70 × T_motor = 14 · T_motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hand mixer memiliki motor 12.000 rpm bertorsi kerja 0,12 N·m dengan girboks cacing i = 20 (η = 0,70). Pengocok berputar pada 600 rpm dengan torsi kuat 1,68 N·m untuk mengaduk adonan kue. Latihan: Hitung kecepatan pengocok dan torsi keluaran jika rasio girboks diganti 1:25 (η = 0,68).</p>
  <h4>Batas Cakupan</h4><p>Pelumas gemuk food-grade wajib dipakai pada girboks mixer agar aman dari kebocoran ke makanan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14A. Terhubung ke perlindungan panas Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan terlalu banyak adonan keras melebihi kapasitas mixer hingga gigi cacing plastik/nilon rontok.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan Kecepatan: Sakelar Tap Stator vs Dioda Setengah Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga metode murah pengaturan kecepatan alat dapur: tap stator, dioda seri, dan TRIAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana sebuah dioda penyearah seri menurunkan kecepatan blender/hair dryer hingga ~30%.</p>
  <h4>Poin bahasan</h4><p>Metode dioda seri memotong setengah siklus AC sehingga tegangan efektif V_rms turun menjadi V_s / √2 (0,707·V_s) [S3]; biaya sangat murah namun menimbulkan komponen DC kecil yang menambah saturasi inti bila tak sesuai [S2]; perbandingan terhadap tap stator Bab 2E [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Setengah gelombang (half-wave): melewatkan hanya puncak positif AC sehingga daya resistif turun menjadi 50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_rms,half = V_ac / √2 = 0,707 × 220 = 155,6 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada hair dryer atau mixer sederhana berkecepatan Low/High, posisi Low menambahkan satu dioda 1N5408 (3 A/1.000 V) seri dengan motor. Tegangan efektif turun menjadi 155,6 V tanpa memerlukan potensiometer atau rangkaian DIAC. Latihan: Hitung daya aktif perkiraan beban resistif murni 600 W saat dioda seri diaktifkan.</p>
  <h4>Batas Cakupan</h4><p>Dioda seri jarang dipakai pada motor berdaya besar (&gt;600 W) karena ketidakseimbangan arus setengah gelombang di trafo distribusi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2E dan 8A. Melengkapi aspek proteksi peralatan dapur.</p>
  <h4>Kesalahan umum</h4><p>Mengira dioda seri pada mixer 220 V sedang rusak karena pembacaan multimeter AC standar tampak tidak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Kebisingan dan Desain Sirkulasi Udara Bodi Plastik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur udara masuk–keluar pada bodi plastik tertutup agar panas tidak terperangkap di ruang sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dampak penyumbatan ventilasi bawah blender oleh tumpahan tepung atau kain lap.</p>
  <h4>Poin bahasan</h4><p>Pola pendinginan bawah-ke-atas pada alas blender [S3]; bahaya meletakkan blender menyala di atas alas kain atau serbet yang menutup lubang hisap udara [S5]; pengaruh dudukan karet anti-getar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Recirculation overheating: udara panas buangan terisap kembali ke lubang masuk sehingga suhu motor naik terus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga jarak aman ruang ventilasi bawah alas perangkat ≥ 10–15 mm dari permukaan meja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blender yang ditaruh di atas taplak meja plastik atau serbet kain saat menghaluskan bumbu langsung menutup lubang ventilasi bawah sehingga suhu internal melonjak +35 °C lebih cepat dan memicu sekering termal putus. Latihan: Sebutkan dua tindakan perawatan agar lubang ventilasi motor mixer tetap bebas penyumbatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akustik bodi plastik secara matematis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3E dan 6B. Melengkapi panduan pengguna aman.</p>
  <h4>Kesalahan umum</h4><p>Mencuci seluruh bodi mesin blender di bawah keran air mengalir sehingga memicu korosi dan korsleting listrik.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terhitung: Verifikasi Motor Blender 500 W</h3></summary>
  <p><strong>Catatan:</strong> Menyusun audit lengkap arus, torsi, proteksi termal, dan kabel untuk blender rumah tangga 500 W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter listrik dan proteksi minimum dari spesifikasi label blender.</p>
  <h4>Poin bahasan</h4><p>Data: 220 V, 50 Hz, 500 W (S2-3 mnt), PF = 0,90, n = 16.000 rpm, I_start = 8,2 A [S4]; pilihan TCO 120 °C, sekering T 4 A, dan kabel 2×0,75 mm² [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_rms = P / (V · PF); T_poros = (P · η) / ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_rms = 500 / (220 × 0,90) = 2,53 A; pada η = 0,60, T_poros = 300 / (16.000×2π/60) = 0,179 N·m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk blender 500 W, arus beban penuh hanya 2,53 A namun lonjakan macet mencapai 8,2 A. Dipasang sekering lambat T 4 A, TCO 120 °C terikat langsung di lilitan stator, kapasitor X2 0,1 μF, dan kopling karet pengaman pisau. Latihan: Hitung daya mekanis dan torsi poros bila efisiensi motor naik menjadi 68% pada 15.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Untuk blender komersial berkecepatan 30.000 rpm, daya dapat mencapai 1.500–2.000 W.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka ulasan perkakas listrik Subbab 15.</p>
  <h4>Kesalahan umum</h4><p>Menguji blender tanpa mengisi cairan/beban selama lebih dari beberapa menit hingga mencapai suhu berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Perkakas Listrik Tangan (Bor, Gerinda, Gergaji)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi lain motor AC universal berdaya padat: bor listrik, gerinda sudut (angle grinder), dan gergaji bundar.</p>
  <details>
  <summary><h3>A. Tuntutan Torsi Padat dan Bobot Ringan pada Perkakas Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan motor universal mendominasi perkakas kabel 220 V selama puluhan tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan rasio gigi pada gerinda sudut dan bor listrik kabel.</p>
  <h4>Poin bahasan</h4><p>Gerinda sudut 4 inci (100 mm) memakai motor ~25.000 rpm yang diturunkan gigi bevel rasio ~1:2,5 ke 10.000–11.000 rpm cakram [S4]; bor listrik memakai reduksi planet/heliks rasio besar 1:10 hingga 1:20 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bevel gear: pasangan roda gigi kerucut 90° untuk mengubah arah sumbu putar motor ke cakram gerinda.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_cakram = n_motor / i_bevel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gerinda sudut 750 W berputar 28.000 rpm pada motor dengan gigi bevel rasio 2,55:1 sehingga cakram potong berputar tepat ~11.000 rpm (sesuai batas kecepatan aman cakram potong 4 inci!). Latihan: Hitung kecepatan putar mata bor bila motor 20.000 rpm memakai girboks rasio 1:16.</p>
  <h4>Batas Cakupan</h4><p>Perkakas tanpa kabel (cordless) modern telah bergeser ke PMDC/BLDC baterai 18–20 V (Buku 15 &amp; 19).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan 14B. Melengkapi spektrum aplikasi motor universal.</p>
  <h4>Kesalahan umum</h4><p>Memasang cakram potong dengan batas kecepatan lebih rendah dari kecepatan keluaran gerinda.</p>
  </details>
  <details>
  <summary><h3>B. Beban Macet Mendadak (Kickback) dan Kopling Pengaman</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahaya torsi hentak mendadak ketika mata gerinda atau mata bor terjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi kopling selip mekanis dan pengereman elektronik pada perkakas tangan.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik rotor 25.000 rpm dilepas seketika saat cakram terjepit memicu kickback berbahaya [S4]; penggunaan kopling pengaman mekanis pada bor beton/SDS [S3]; kontrol current limit elektronik pada perkakas profesional [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kickback: lonjakan torsi balik yang menghempaskan bodi perkakas ke arah berlawanan putaran cakram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya dorong kejut bertambah cepat jika operator menekan alat terlalu keras hingga kecepatan jatuh drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menekan gerinda sudut 750 W secara paksa menurunkan kecepatan dari 11.000 rpm ke 5.000 rpm, menaikkan arus dua kali lipat dan memanaskan rotor cepat. Menggunakan tekanan sedang menjaga kecepatan tetap tinggi dan pendinginan optimal. Latihan: Sebutkan dua tindakan keselamatan wajib agar tidak terjadi kickback saat memakai gerinda sudut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemotongan material logam secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D. Terhubung ke pengendali tombol Subbab 15C.</p>
  <h4>Kesalahan umum</h4><p>Melepas pelindung cakram (guard) gerinda demi kemudahan sudut potong.</p>
  </details>
  <details>
  <summary><h3>C. Sakelar Pelatuk (Trigger Switch) TRIAC dan Tuas Arah Bor</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur sakelar pengatur kecepatan variabel dalam gagang bor listrik kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami fungsi potensiometer geser di dalam pelatuk bor dan tuas pembalik sikat.</p>
  <h4>Poin bahasan</h4><p>Integrasi DIAC/TRIAC dan heatsink miniatur langsung di dalam modul pelatuk bor [S3]; penggunaan dudukan sikat berputar (rotating brush ring) untuk membalik arah bor sambil menjaga timing komutasi! [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rotating brush ring: mekanisme mekanis memutar pasangan sikat 180°/bergeser kecil agar torsi maju dan mundur bor tetap optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin dalam pelatuk ditekan, nilai resistansi R turun sehingga sudut penyulutan α mengecil ke 0° (bypass kontak penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bor listrik kualitas baik, menekan pelatuk penuh menutup sakelar mekanis bypass yang melintasi TRIAC sehingga tidak ada lagi rugi panas V_on·I di dalam gagang bor saat kerja berat. Latihan: Mengapa kontak bypass mekanis pada sakelar pelatuk bor sangat memperpanjang umur modul TRIAC?</p>
  <h4>Batas Cakupan</h4><p>Detail servis mekanisme pegas pelatuk bervariasi tiap merek.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8B. Menghubungkan langsung ke perawatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menekan bor terus-menerus di posisi setengah pelatuk pada beban pengeboran berat hingga modul pelatuk meleleh.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Debu Abrasif dan Perlindungan Belitan (Epoxy Coating)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi pelapisan epoksi tebal pada ujung lilitan motor gerinda pemotong batu/logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami mengapa gerinda beton/logam butuh pelapis pelindung lilitan ekstra.</p>
  <h4>Poin bahasan</h4><p>Debu logam/batu yang tersedot kipas berkecepatan 25.000 rpm bertindak seperti amplas tajam yang mengikis kawat email [S4]; pelapisan resin epoksi zig-zag atau perban pelindung serat kaca di rotor/stator [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Abrasion resistance: kemampuan lapisan isolasi belitan menahan hantaman partikel debu keras berkecepatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain aliran udara terarah (air labyrinth) mengarahkan debu kasar keluar tanpa menghantam gulungan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rotor gerinda profesional dilapisi resin epoksi tebal berwarna gelap di seluruh belitan ujung dan diikat serat nilon. Tanpa lapisan ini, percikan serbuk besi dapat melukai kawat email hingga memicu hubung singkat dalam beberapa minggu pemakaian berat. Latihan: Sebutkan perawatan sederhana setiap selesai memakai gerinda untuk memotong beton.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada konstruksi ketahanan motor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A. Mendukung keandalan jangka panjang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Meniup debu kasar dari lubang ventilasi dengan udara tekanan terlalu tinggi sambil menahan poros tidak berputar.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Singkat Perkakas Kabel 220 V vs Baterai 18 V</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi batasan daya kontinu kabel AC terhadap kepraktisan baterai modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang kapan motor universal kabel tetap lebih unggul dari perkakas BLDC baterai.</p>
  <h4>Poin bahasan</h4><p>Daya kontinu stabil tanpa batas runtime pada bor/gerinda kabel 220 V [S4]; biaya investasi awal lebih rendah dibanding baterai litium berkapasitas besar [S3]; keunggulan mobilitas dan bebas risiko sengatan listrik pada alat baterai [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian aplikasi: pekerjaan bengkel tetap berat vs pekerjaan lapangan tanpa stopkontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban 1.200 W kontinu selama 1 jam dibutuhkan baterai 18 V berkapasitas sangat besar (~70 Ah!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pemotongan ubin/beton berjam-jam di lokasi tersedia PLN, gerinda kabel motor universal 1.200 W masih sangat ekonomis dan bertenaga tanpa jeda ganti baterai. Untuk pemasangan furnitur ringan berpindah-pindah, bor baterai BLDC jauh lebih efisien. Latihan: Sebutkan dua alasan keselamatan mengapa perkakas baterai lebih aman dipakai di tempat kerja basah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain BMS paket baterai 18 V.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka bahasan aspek mekanis Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira bor baterai murah selalu memiliki daya tahan kontinu setara bor kabel 800 W.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Bantalan, Getaran, Poros, dan Keseimbangan Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perawatan mekanis bagian berputar berkecepatan 10.000–25.000 rpm agar tidak cepat aus atau menimbulkan getaran berbahaya.</p>
  <details>
  <summary><h3>A. Pemilihan Bantalan Bola Kecepatan Tinggi vs Bushing Sinter</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rugi gesek, batas rpm, dan perlindungan debu bantalan pada motor universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kode penutup bantalan (ZZ vs 2RS) yang tepat untuk vacuum dan mesin cuci.</p>
  <h4>Poin bahasan</h4><p>Penggunaan bantalan bola tertutup pelat baja (ZZ) untuk putaran ultra-tinggi vacuum/gerinda [S3]; penggunaan bantalan segel karet (2RS) untuk lingkungan lembap/debu mesin cuci [S3]; keterbatasan bushing sinter pada &gt;10.000 rpm [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Penanda bantalan: ZZ (shield baja celah kecil — gesekan rendah, rpm tinggi) vs 2RS (seal karet kontak — tahan debu/air).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kecepatan di atas 15.000 rpm, gemuk (grease) terlalu penuh justru memanaskan bantalan akibat gaya aduk (churning).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan bola depan vacuum cleaner 20.000 rpm menggunakan kode 608ZZ atau 6000ZZ berpelumas tipis tahan panas. Menggantinya dengan bantalan 2RS murahan berpelumas kental dapat memicu kenaikan suhu bantalan drastis. Latihan: Mengapa bantalan drum mesin cuci justru lebih cocok memakai tipe segel karet (2RS) dibanding ZZ?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan umur kelelahan ISO 281 berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A. Penting dalam penggantian bantalan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengganti bantalan bola rusak di gerinda dengan mengetuk cincin luar secara miring menggunakan palu besi.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakseimbangan Rotor (Unbalance) dan Gaya Getar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya sentrifugal getaran akibat sedikit saja massa tak seimbang pada 20.000 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami bekas gerinda penyeimbang (balancing cut) di laminasi rotor dan pentingnya kebersihan bilah kipas.</p>
  <h4>Poin bahasan</h4><p>Rumus gaya getar F_u = m_u·r·ω² yang melonjak kuadratik terhadap rpm [S3]; bahaya serpihan kotoran menempel di satu sisi kipas turbin vacuum [S4]; pentingnya lubang bor balancing pabrik di inti rotor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Balancing cut: celah gergaji/bor kecil di tepi tumpukan laminasi rotor yang sengaja dibuat pabrik untuk menyeimbangkan massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_u = m_u · r · ω² (N).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Segumpal debu lembap seberat hanya m_u = 0,10 g (0,0001 kg) menempel di tepi impeler vacuum jari-jari r = 0,045 m pada 18.000 rpm (ω = 1.885 rad/s). Gaya penggetar mencapai F_u = 0,0001 × 0,045 × 1.885² = 16,0 N (setara beban 1,6 kg memukul poros 300 kali per detik!). Latihan: Hitung gaya getar bila massa kotoran yang sama menempel pada 10.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik dynamic balancing laser profesional.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A. Menjelaskan penyebab cepat hancurnya bantalan vacuum.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan kipas turbin vacuum hanya di separuh bilah saja sehingga justru menciptakan ketidakseimbangan baru.</p>
  </details>
  <details>
  <summary><h3>C. Keselarasan Dudukan Sikat (Brush Holder) dan Keausan Alur</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi posisi tegak lurus holder terhadap komutator untuk menghindari pantulan sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keausan sudut holder dan kekuatan pegas penekan sikat.</p>
  <h4>Poin bahasan</h4><p>Celah samping sikat ideal (~0,1–0,2 mm) agar bergerak bebas saat memuai panas namun tidak bergoyang [S3]; masalah permukaan komutator beralur dalam (grooved) yang memicu percikan [S3]; pengaruh getaran rangka [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Brush chatter/bounce: lompatan mikro sikat menjauhi permukaan komutator akibat getaran atau tekanan pegas lemah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan pegas sehat umumnya menjaga kontak rata di seluruh lebar lengkung muka sikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mengganti sikat baru pada bor listrik, bunyi motor kasar dan percikan besar karena muka sikat baru masih datar belum mengikuti lengkung silinder komutator. Masa pakai ringan 10–15 menit tanpa beban (seating) meratakan bidang kontak sikat. Latihan: Sebutkan akibat bila holder sikat kotor kerak karbon hingga sikat macet di tengah.</p>
  <h4>Batas Cakupan</h4><p>Hindari penggunaan amplas besi kasar untuk meratakan komutator; gunakan batu halus pembersih komutator non-konduktif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D. Terhubung langsung ke perawatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengikis komutator memakai amplas silikon karbida yang tertinggal butiran abrasifnya di sela segmen.</p>
  </details>
  <details>
  <summary><h3>D. Resurfacing Komutator dan Undercutting Celah Isolasi Mika</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan permukaan komutator masih layak dibubut tipis dan kewajiban memotong rendah isolasi mika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya 'high mica' yang mendorong sikat terangkat dan berpercikan hebat.</p>
  <h4>Poin bahasan</h4><p>Pembubutan sangat tipis (skimming) hanya pada komutator beralur atau lonjong [S3]; pemotongan celah mika (undercutting) sedalam 0,5–1,0 mm di bawah permukaan tembaga [S3]; penghilangan burrs tepi segmen [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>High mica: kondisi lembar isolasi mika di antara segmen tembaga menonjol lebih tinggi karena tembaga di sebelahnya telah aus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedalaman ideal parit celah antar segmen = 0,5–1,0 mm dan benar-benar bebas serpihan tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rotor mesin cuci tua, tembaga telah aus 0,4 mm sehingga mika menyentuh sikat terlebih dahulu dan memicu bunga api biru melingkar. Melakukan bubut tipis + undercutting celah mika mengembalikan kondisi komutator mendekati baru. Latihan: Mengapa serpihan logam hasil pengikiran celah mika wajib ditiup bersih dan dicek ulang dengan ohmmeter?</p>
  <h4>Batas Cakupan</h4><p>Jika diameter komutator sudah mendekati batas tipis minimum pabrik, rotor wajib diganti utuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16C. Hanya dilakukan pada motor berdaya sedang–besar yang ekonomis diremajakan.</p>
  <h4>Kesalahan umum</h4><p>Membubut komutator tanpa melakukan pembersihan dan undercutting mika sesudahnya.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Kelelahan Kabel dan Getaran pada Terminal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sambungan kabel internal motor dari putus lelah akibat getaran 300 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan penahan kabel (cable clamp/zip-tie) dan terminal crimp berkualitas.</p>
  <h4>Poin bahasan</h4><p>Pemasangan pengikat kabel pada rangka stator untuk menghentikan rambatan getaran ke konektor [S3]; keunggulan terminal crimp kuningan berinsulasi dibanding lilitan solder kaku yang mudah retak di area getar [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Fretting corrosion: kerusakan oksidasi halus pada pin konektor akibat getaran mikro terus-menerus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kabel memiliki sedikit kelonggaran lengkung (service loop) tanpa menegang dan tidak menyentuh bagian berputar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor mesin cuci yang bergetar keras setiap spin sering mengalami putus satu kabel di pangkal terminal konektor. Menggunakan kabel multi-serabut fleksibel yang dijepit kuat di bodi plastik samping mencegah patah lelah. Latihan: Mengapa sambungan puntir tanpa crimp atau selongsong tahan panas tidak diperbolehkan di dalam bodi motor 220 V?</p>
  <h4>Batas Cakupan</h4><p>Selalu gunakan selongsong heat-shrink atau tabung fiberglass di sekitar sambungan kabel dekat stator panas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka panduan diagnostik &amp; perawatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel internal menegang melintasi dekat kipas pendingin rotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Diagnosis Kerusakan, Servis Aman, dan Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun panduan langkah demi langkah mendiagnosis kerusakan umum vacuum, mesin cuci, blender, dan gerinda dengan aman.</p>
  <details>
  <summary><h3>A. Pohon Diagnosis: Motor Mati Total</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa berurutan dari colokan listrik, sekering, sakelar, interlock, sikat, hingga belitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan penyebab utama motor mati total dalam kurang dari 10 menit secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Urutan aman tanpa listrik: (1) kontinuitas kabel colokan &amp; sekering → (2) sakelar daya &amp; interlock → (3) panjang sikat karbon → (4) resistansi stator &amp; TCO termal → (5) resistansi jangkar [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon diagnosis: alur eliminasi biner dari komponen paling mudah diakses menuju komponen terdalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pertama wajib: cabut steker dari stopkontak PLN sebelum membuka casing!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blender mati total. Steker &amp; kabel normal (0,3 Ω), sakelar tombol normal, tetapi pin input–output sakelar bimetal/TCO di lilitan stator terbaca OL (putus). Pemeriksaan lanjutan memastikan poros macet sisa serat bumbu sehingga memicu putusnya TCO. Latihan: Susun 4 langkah pertama pemeriksaan bila vacuum cleaner tiba-tiba mati saat sedang dipakai.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan kemungkinan adanya kapasitor filter X2 menyimpan muatan sisa sesaat setelah dimatikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11A dan 10B. Melengkapi diagnosis khusus Subbab 17B–17C.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar rotor dan membuang motor padahal penyebabnya sekadar kabel colokan putus di dekat pangkal karet.</p>
  </details>
  <details>
  <summary><h3>B. Pohon Diagnosis: Motor Berputar Lemah, Panas, dan Berbau Gosong</h3></summary>
  <p><strong>Catatan:</strong> Membedakan shorted turn, sikat macet, bearing seret, dan kebocoran arus ke bodi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kerusakan gulungan dalam tanpa membuka seluruh gulungan kawat.</p>
  <h4>Poin bahasan</h4><p>Tanda shorted turn: arus naik tajam, putaran lambat, bodi cepat panas dalam hitungan detik, dan warna email menghitam [S3]; pemeriksaan putar manual poros untuk menyingkirkan faktor bearing kering [S3]; uji bar-to-bar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Over-current thermal runaway: pemanasan berlanjut yang merusak semakin banyak isolasi email hingga sekering putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deviasi resistansi koil stator kiri–kanan &gt;10% atau bau sangit resin menjadi indikasi kuat gulungan rusak permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vacuum cleaner tetap berputar tetapi suara melambat berat, arus melonjak dari 4,8 A ke 9,2 A, dan keluar asap tipis dari ventilasi belakang. Pembongkaran menunjukkan salah satu kumparan jangkar terhubung singkat akibat panas berlebih. Solusi ekonomis: ganti unit motor baru. Latihan: Sebutkan dua tanda yang membedakan kerusakan bearing seret dari kerusakan shorted turn.</p>
  <h4>Batas Cakupan</h4><p>Lilitan terbakar mengeluarkan uap berbahaya; lakukan pemeriksaan di ruangan berventilasi baik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B. Menghubungkan langsung ke analisis percikan Subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Terus menekan tombol hidup berulang kali pada motor yang sudah mengeluarkan bau gosong.</p>
  </details>
  <details>
  <summary><h3>C. Pohon Diagnosis: Percikan Besar, Bunyi Kasar, dan Trip MCB/RCCB</h3></summary>
  <p><strong>Catatan:</strong> Menangani tiga gejala paling mencemaskan pengguna peralatan rumah tangga berdaya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisolasi penyebab percikan cincin api dan trip pengaman listrik rumah.</p>
  <h4>Poin bahasan</h4><p>Percikan besar: sikat habis, mika menonjol, atau rotor short [S3]; trip RCCB/ELCB: kebocoran arus ke ground akibat debu karbon lembap atau seal bocor (IR rendah) [S5]; trip MCB seketika: hubung singkat penuh kabel/X2/stator [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan utama: MCB trip = arus berlebih/short L–N; RCCB/ELCB trip = arus bocor ke bumi (≥30 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: cabut kabel motor dari bodi, periksa IR terhadap ground (megger 500 V DC) dan cek kondisi X2/Y2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cuci langsung menjatuhkan ELCB 30 mA rumah tepat saat colokan dimasukkan bahkan sebelum tombol Start ditekan. Ini mengarah langsung pada kapasitor filter EMI Y2 bocor atau kabel listrik lembap menyentuh sasis logam, bukan kerusakan rotor. Latihan: Sebutkan dua penyebab yang membedakan trip MCB langsung saat colok vs trip MCB saat motor baru berputar cepat.</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah mengakal-akali RCCB/ELCB agar tidak trip dengan melepas kawat ground!</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7E dan 11C. Menjaga keselamatan instalasi rumah.</p>
  <h4>Kesalahan umum</h4><p>Mengganti MCB rumah ke rating ampere lebih besar saat mesin cuci terus menjatuhkan pengaman.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Penggantian Sikat Karbon dan Masa Run-In Aman</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah penggantian sikat berpasangan yang benar dan penyesuaian lengkung kontak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti sikat karbon vacuum/mesin cuci dengan ukuran tepat dan melakukan run-in aman.</p>
  <h4>Poin bahasan</h4><p>Pemilihan grade karbon, ukuran dimensi penampang, panjang kawat fleksibel, dan jenis konektor yang sesuai [S3]; membersihkan debu karbon lama dari holder dan komutator [S3]; uji jalan ringan 5–10 menit untuk seating sikat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Seating sikat: proses penyesuaian awal bentuk permukaan kontak sikat karbon agar menempel penuh pada silinder komutator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus pasca-ganti sikat: suara halus, percikan halus kecil (tanpa api panjang), dan arus kembali normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah sikat baru mesin cuci dipasang, kabel pegas dipastikan bergerak bebas tanpa terlipat, lalu motor diuji lewat dim-bulb terlebih dahulu sebelum uji spin tanpa beban 5 menit. Percikan yang semula agak terang perlahan meredup saat sikat telah menapak penuh. Latihan: Mengapa tidak boleh mengamplas kawat holder sikat dengan terlalu keras hingga menjadi longgar?</p>
  <h4>Batas Cakupan</h4><p>Selalu pastikan arah orientasi miring (bevel) sikat baru menghadap sudut yang benar terhadap komutator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D dan 16C. Perawatan paling umum di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memaksa sikat karbon yang terlalu lebar masuk ke holder dengan mengikir asal miring sehingga sikat macet saat panas.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Perawatan Berkala dan Kapan Mengganti Unit Motor Utuh</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria ekonomis perbaikan (ganti sikat/bantalan) vs penggantian motor utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi keputusan servis yang jujur berdasarkan kondisi komutator, stator, dan biaya suku cadang.</p>
  <h4>Poin bahasan</h4><p>Jadwal inspeksi sikat &amp; pembersihan filter tiap 6–12 bulan pada alat pemakaian berat [S4]; mengganti sikat + bantalan bila komutator masih mulus (di bawah 15% biaya motor baru) [S3]; mengganti motor utuh bila jangkar short/komutator aus parah (&gt;60% biaya unit baru) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis kelayakan servis (repair vs replace): membandingkan biaya suku cadang + waktu kerja terhadap umur sisa alat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika IR gagal permanen atau segmen komutator terangkat (high bar), penggantian unit utuh adalah pilihan paling aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada vacuum cleaner berusia 3 tahun dengan bodi mulus, penggantian sikat seharga kecil memperpanjang umur hingga 3–4 tahun lagi. Sebaliknya, bila jangkar dan stator sama-sama gosong serta bantalan meleleh, membeli motor assembly utuh baru lebih aman dan ekonomis. Latihan: Sebutkan 3 tanda kerusakan yang membuat motor universal tidak layak diperbaiki lagi.</p>
  <h4>Batas Cakupan</h4><p>Untuk perangkat berusia sangat tua dengan bodi plastik getas, pertimbangkan faktor keselamatan isolasi ganda.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka proyek integrasi akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan rewinding manual rotor kecil berkecepatan 20.000 rpm tanpa fasilitas dynamic balancing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Proyek Integrasi: Audit, Desain Pengendali, dan Uji Motor Universal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh materi Buku 18 dalam satu proyek integrasi lengkap: perancangan modul kontrol soft-start/dimmer TRIAC, proteksi, dan verifikasi uji aman pada motor vacuum 1.000 W.</p>
  <details>
  <summary><h3>A. Perumusan Spesifikasi Proyek dan Karakterisasi Motor Target</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan parameter motor target dan kebutuhan fungsi kendali serta keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis lembar spesifikasi proyek lengkap dengan target arus, tegangan, dan batas suhu.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi target: motor vacuum universal 220 V AC, 50 Hz, daya 1.000 W (PF = 0,94), arus nominal 4,84 A, arus start tanpa soft-start ~13 A, kecepatan penuh 18.000 rpm [S4]; kebutuhan soft-start 1,0 s, atur daya 40–100%, filter EMI, dan sekering [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Target desain: menekan arus start di bawah 7,5 A dan menjaga suhu heatsink TRIAC di bawah 75 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_nom = 1.000 / (220 × 0,94) = 4,84 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor target diukur awal di bangku uji: R_f1 = 2,1 Ω, R_f2 = 2,1 Ω, R_a = 2,5 Ω (R_tot = 6,7 Ω), tahanan isolasi IR = 120 MΩ (LULUS), dan sikat tersisa 85% (LULUS). Latihan: Hitung arus start teoretis bila reaktansi total motor X_tot = 15,5 Ω pada 220 V AC.</p>
  <h4>Batas Cakupan</h4><p>Seluruh pengerjaan wajib mengikuti disiplin isolasi tegangan 220 V AC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11 dan 12. Langkah 1 proyek integrasi.</p>
  <h4>Kesalahan umum</h4><p>Merancang rangkaian kontrol TRIAC tanpa terlebih dahulu mengukur arus kerja nyata dan resistansi motor target.</p>
  </details>
  <details>
  <summary><h3>B. Desain Skema Daya: TRIAC, Snubber, Filter EMI, dan Sekering</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar komponen (BOM) proteksi dan pensaklaran lengkap dengan rating tegangan/arus aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih komponen TRIAC, MOV, kapasitor X2/Y2, snubber RC, dan heatsink secara terhitung.</p>
  <h4>Poin bahasan</h4><p>Pilihan TRIAC BTA16-600B (terisolasi), snubber 68 Ω (2 W flameproof) + 47 nF/275 V AC X2, MOV 14D431K, filter EMI X2 0,22 μF + 2× Y2 3,3 nF, 2× choke 220 μH, dan sekering lambat T 8 A [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>BOM daya: daftar terverifikasi komponen keselamatan AC berstandar IEC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Disipasi panas TRIAC: P_d ≈ 1,2 V × 4,84 A = 5,81 W; pilih heatsink R_th ≤ (75 − 35) / 5,81 = 6,88 °C/W (atau lebih kecil dengan airflow).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang heatsink aluminium kecil (R_th ≈ 5,0 °C/W saat terkena aliran udara pendingin) menjaga suhu casing TRIAC sekitar 35 + (5,81×5,0) = 64 °C (di bawah batas target 75 °C). Latihan: Hitung R_th maksimum heatsink bila arus kerja naik menjadi 6,0 A pada suhu ruang 40 °C dan target casing maks 80 °C.</p>
  <h4>Batas Cakupan</h4><p>Jarak rambat PCB jalur L–N dijaga minimal 3,0 mm dan dilapisi conformal coating bila perlu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18A dan Bab 7–8. Input langsung ke logika kendali Subbab 18C.</p>
  <h4>Kesalahan umum</h4><p>Memilih TRIAC 400 V tanpa margin lonjakan atau melupakan snubber RC pada beban induktif.</p>
  </details>
  <details>
  <summary><h3>C. Desain Logika Kendali Soft-Start dan Pengaturan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur waktu tunda sudut α dari 135° menuju sudut target selama 1,0 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tabel jeda penyulutan t_d (μs) untuk berbagai tingkat kecepatan.</p>
  <h4>Poin bahasan</h4><p>Pemakaian ZCD terisolasi dan opto-TRIAC MOC3021 (random-phase) [S3]; tabel sudut α vs t_d pada 50 Hz (10.000 μs per setengah siklus) [S3]; pembatasan sudut minimum dan maksimum agar motor stabil [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Soft-start linear: α(k) diturunkan dari 135° ke α_target secara mulus tiap setengah siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_d(μs) = (α / 180°) × 10.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mode Rendah (α = 108°, t_d = 6.000 μs), Mode Sedang (α = 72°, t_d = 4.000 μs), Mode Penuh (α = 0°, t_d = 0 μs). Saat tombol start ditekan menuju Mode Penuh, 100 setengah siklus menurunkan α dari 135° ke 0° secara mulus (1,0 detik). Latihan: Hitung t_d untuk Mode Lembut α = 126° pada 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kabel sinyal tegangan rendah 5 V sepenuhnya terisolasi dari pengguna.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18B dan Bab 8C. Melanjutkan ke protokol uji Subbab 18D.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai jeda 50 Hz pada perangkat yang akan dioperasikan di jaringan 60 Hz tanpa penyesuaian konstanta.</p>
  </details>
  <details>
  <summary><h3>D. Protokol Pengujian Bertahap: Dim-Bulb hingga Beban Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pengujian keselamatan berurutan mulai dari tanpa tegangan hingga uji 30 menit kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi checklist uji lulus/gagal dengan aman dan memverifikasi fungsi proteksi.</p>
  <h4>Poin bahasan</h4><p>Tahapan uji: (1) inspeksi visual jarak rambat PCB → (2) uji IR 500 V DC → (3) uji pertama seri bohlam 100 W → (4) uji tegangan penuh 220 V &amp; catat arus start/tunak → (5) uji suhu 30 menit [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: I_start ≤ 7,5 A, suhu heatsink ≤ 75 °C, suhu casing motor aman, tidak ada percikan cincin api.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan probe terisolasi dan kacamata pengaman saat mengukur di ruang terbuka bertegangan 220 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil uji menunjukkan I_start turun dari 13,0 A (tanpa soft-start) menjadi 6,4 A (LULUS), arus tunak 4,85 A (LULUS), suhu heatsink stabil di 61 °C (LULUS), dan percikan sikat halus normal (LULUS). Latihan: Sebutkan dua bahaya apabila langsung melompati tahap uji dim-bulb pada prototipe baru.</p>
  <h4>Batas Cakupan</h4><p>Untuk produksi massal komersial, pengujian EMC CISPR 14-1 dan hi-pot wajib dilakukan di laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18C dan Bab 11. Menuju penutupan dokumentasi Subbab 18E.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh heatsink TRIAC dengan tangan telanjang untuk mengecek panas saat sistem sedang terhubung ke 220 V.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Respons Proteksi Termal dan Keamanan Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa sekering, interlock, dan batas suhu benar-benar memutus daya saat kondisi gangguan disimulasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi waktu trip pengaman saat aliran udara pendingin ditutup terkendali.</p>
  <h4>Poin bahasan</h4><p>Uji penutupan aliran udara terawasi hingga bimetal/TCO memutus [S5]; pemeriksaan tidak terjadinya bau asap menyengat atau perubahan bentuk plastik [S5]; verifikasi reset aman setelah dingin [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kondisi gangguan abnormal (abnormal operation test): syarat inti keselamatan IEC 60335.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: perangkat wajib memutus arus aman sebelum muncul api, lelehan plastik, atau bahaya sentuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat lubang hisap ditutup sebagian dan suhu stator naik mendekati ambang 125 °C, sakelar bimetal membuka rangkaian dengan bunyi klik tegas dalam ~4 menit dan suhu puncak casing plastik luar tetap aman di bawah 65 °C. Latihan: Mengapa pengujian proteksi tidak boleh dilakukan dengan menutup total kipas selama berjam-jam tanpa pengawasan?</p>
  <h4>Batas Cakupan</h4><p>Selalu siapkan alat pemadam listrik (CO₂/APAR kering) saat pengujian kegagalan berdaya 1 kW.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18D dan Bab 10. Melengkapi paket serah terima Subbab 18F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alat sudah aman hanya karena lulus uji nyala normal tanpa pernah menguji kondisi penyumbatan.</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi Akhir dan Ringkasan Penguasaan Buku 18</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arsitektur berkas desain/servis motor AC universal serta menjembatani ke motor BLDC (Buku 19).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dokumentasi akhir proyek dan memetakan langkah lanjut ke elektronika komutasi BLDC.</p>
  <h4>Poin bahasan</h4><p>Paket dokumentasi: data resistansi/IR awal, skema &amp; BOM lengkap, tabel α vs t_d, laporan suhu 30 menit, dan jadwal inspeksi sikat [S3][S5]; jembatan pembelajaran menuju Buku 19 (Brushless DC / BLDC Motor) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta rumpun: Buku 15 (PMDC kecil) → Buku 16 (Stepper) → Buku 17 (Servo) → Buku 18 (AC Universal) → Buku 19 (BLDC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai verifikasi utuh: Prinsip AC/DC → Konstruksi Laminasi → Model Fasor → Kendali TRIAC/Tacho → Proteksi IEC 60335 → Uji Bangku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arsip teknis akhir mencantumkan R_tot = 6,7 Ω, IR = 120 MΩ, BTA16-600B + MOC3021, sekering T 8 A, arus start 6,4 A, dan rekomendasi cek sikat setiap 200 jam kerja. Latihan: Buat satu paragraf perbandingan kapan Anda memilih motor AC universal vs motor BLDC untuk produk vacuum baru.</p>
  <h4>Batas Cakupan</h4><p>Penutup seluruh 18 bab (92 subbab) Blueprint Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Blueprint Buku 18 secara lengkap.</p>
  <h4>Kesalahan umum</h4><p>Melupakan arsip nilai ukur resistansi awal stator/jangkar yang sangat membantu pemeliharaan di tahun-tahun berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<p>Seluruh teori mesin seri AC/DC, batas kecepatan tinggi, keselamatan alat rumah tangga, dan peredaman EMI merujuk pada daftar pustaka terverifikasi berikut.</p>
<ul>
  <li><strong>[S1]</strong> Chapman, S. J. (2012). Electric Machinery Fundamentals (5th ed.). New York: McGraw-Hill. (Bab Mesin DC Seri &amp; Motor Universal).</li>
  <li><strong>[S2]</strong> Fitzgerald, A. E., Kingsley, C., &amp; Umans, S. D. (2003). Electric Machinery (6th ed.). New York: McGraw-Hill.</li>
  <li><strong>[S3]</strong> Hughes, A., &amp; Drury, B. (2019). Electric Motors and Drives: Fundamentals, Types and Applications (5th ed.). Oxford: Newnes/Elsevier.</li>
  <li><strong>[S4]</strong> U.S. Department of Energy (DOE). (2014). Energy Savings Potential and Opportunities for High-Efficiency Electric Motors in Residential and Commercial Equipment (Universal Motors 15.000–20.000 rpm).</li>
  <li><strong>[S5]</strong> International Electrotechnical Commission (IEC). (2017). IEC 60335-1: Household and Similar Electrical Appliances — Safety (Part 1: General Requirements, Insulation Class &amp; EMI). Geneva: IEC.</li>
  <li><strong>[S6]</strong> Sen, P. C. (2013). Principles of Electric Machines and Power Electronics (3rd ed.). Hoboken: Wiley.</li>
</ul>
</details>
