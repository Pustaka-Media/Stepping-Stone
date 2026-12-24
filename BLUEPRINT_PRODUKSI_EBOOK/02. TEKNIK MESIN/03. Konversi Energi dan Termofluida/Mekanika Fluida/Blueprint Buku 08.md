<h1>Gesek dan Kehilangan: Mayor–Minor Losses dan Darcy–Weisbach</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN — Cabang 03. Konversi Energi dan Termofluida — Rumpun Mekanika Fluida — Blueprint Buku 08 (Slot #169).</p>
<p><strong>Tingkat Pembaca &amp; Cakupan:</strong> Sarjana teknik mesin/sipil dan praktisi perpipaan industri. Berkas ini memuat cetak biru 18 bab (91 subbab) mengenai kehilangan head mayor dan minor, persamaan Darcy–Weisbach, hukum laminar Hagen–Poiseuille, persamaan Colebrook–White, diagram Moody, aproksimasi eksplisit, fitting dan katup, sistem pipa seri–paralel, jaringan Hardy Cross, saluran non-lingkaran, profil HGL/EGL, kurva sistem pompa, optimasi diameter ekonomi, analisis ketidakpastian, serta studi kasus terpadu.</p>

<h2>Daftar Bab Buku 08</h2>
<ol>
  <li>Bab 1: Peta Fisika Aliran Pipa dan Kehilangan Energi (6 subbab)</li>
  <li>Bab 2: Persamaan Darcy–Weisbach dan Keseimbangan Momentum (5 subbab)</li>
  <li>Bab 3: Aliran Laminar Berkembang Penuh dan Hukum Hagen–Poiseuille (5 subbab)</li>
  <li>Bab 4: Persamaan Colebrook–White dan Diagram Moody (5 subbab)</li>
  <li>Bab 5: Aproksimasi Eksplisit dan Metode Numerik Faktor Gesekan (5 subbab)</li>
  <li>Bab 6: Aliran di Pipa Kasar, Pipa Halus, dan Batas Blasius (5 subbab)</li>
  <li>Bab 7: Kehilangan Minor: Koefisien Rugi K_L dan Panjang Ekivalen (5 subbab)</li>
  <li>Bab 8: Katup, Belokan, Percabangan, dan Diffuser (5 subbab)</li>
  <li>Bab 9: Sistem Pipa Seri dan Konsep Hambatan Hidraulik (5 subbab)</li>
  <li>Bab 10: Sistem Pipa Paralel dan Distribusi Debit (5 subbab)</li>
  <li>Bab 11: Analisis Jaringan Pipa Tertutup dan Metode Hardy Cross (5 subbab)</li>
  <li>Bab 12: Saluran Tertutup Non-Lingkaran dan Fluida Khusus (5 subbab)</li>
  <li>Bab 13: Garis Derajat Hidraulik (HGL) dan Garis Energi (EGL) (5 subbab)</li>
  <li>Bab 14: Kurva Sistem Pipa dan Titik Operasi Pompa (5 subbab)</li>
  <li>Bab 15: Pemilihan Diameter Optimal dan Analisis Biaya Siklus Hidup (5 subbab)</li>
  <li>Bab 16: Ketidakpastian, Propagasi Galat, dan Pengukuran Lapangan (5 subbab)</li>
  <li>Bab 17: Studi Kasus Terpadu Instalasi Perpipaan Industri (5 subbab)</li>
  <li>Bab 18: Sintesis Konsep dan Jembatan ke Topik Lanjutan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Fisika Aliran Pipa dan Kehilangan Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan konsep dasar kehilangan head mayor dan minor dalam aliran internal tertekan, menautkan hukum kekekalan energi mekanik dengan parameter geometris dan sifat fluida.</p>
  <details>
  <summary><h3>A. Kedudukan kehilangan head dalam neraca energi mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan persamaan energi diperluas dengan komponen rugi gesek pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran suku kehilangan head h_L dalam persamaan energi tunak satu dimensi.</p>
  <h4>Poin bahasan</h4><p>Asal rugi energi mekanik menjadi energi dalam akibat viskositas; pemisahan rugi mayor dan minor; posisi pompa dan turbin dalam neraca head; konsistensi dimensi seluruh suku dalam meter.</p>
  <h4>Definisi &amp; notasi</h4><p>Head total H = p/(ρg) + αV²/(2g) + z [m]; kehilangan head total h_L = h_f + h_m [m]; ρ massa jenis fluida [kg/m³]; g = 9,81 m/s².</p>
  <h4>Rumus &amp; prosedur</h4><p>p₁/(ρg) + α₁V₁²/(2g) + z₁ + h_p = p₂/(ρg) + α₂V₂²/(2g) + z₂ + h_t + h_L. Hitung beda tekanan atau head pompa dari selisih energi total ditambah h_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 20 °C (ρ = 998 kg/m³) mengalir horizontal pada V₁ = V₂ = 2,0 m/s dengan h_L = 4,5 m dan tanpa pompa/turbin; Δp = ρg·h_L = 998 × 9,81 × 4,5 = 44.061,7 Pa ≈ 44,1 kPa. Latihan: hitung Δp jika h_L = 6,2 m dan z₂ − z₁ = 3,0 m (jawaban: 103,8 kPa).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran tunak, tak termampatkan, dan seragam pada penampang masuk-keluar tanpa perpindahan kalor signifikan ke perubahan densitas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: hukum kekekalan massa dan Bernoulli ideal (Buku 03–04). Lanjut ke 1B (pemisahan rugi mayor dan minor). Rujukan: White &amp; Xue (2021), Bab 6, §6.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kehilangan head h_L dengan perubahan elevasi semata atau melupakan faktor koreksi energi kinetik α pada aliran laminar.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan rugi mayor dan rugi minor beserta skalanya</h3></summary>
  <p><strong>Catatan:</strong> Memilah kerugian akibat gesekan dinding panjang versus gangguan geometri lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan komponen sistem perpipaan ke dalam rugi mayor h_f dan rugi minor h_m.</p>
  <h4>Poin bahasan</h4><p>Rugi mayor proporsional terhadap rasio L/D sepanjang pipa lurus; rugi minor terlokalisasi di katup, belokan, percabangan, dan transisi penampang; kriteria dominasi pipa pendek vs pipa panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>h_f kehilangan head mayor [m]; h_m kehilangan head minor [m]; L panjang pipa [m]; D diameter dalam [m]; K_L koefisien rugi lokal [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>h_L = h_f + h_m = (f·L/D + ΣK_L)·V²/(2g). Evaluasi rasio (ΣK_L)/(f·L/D) untuk menilai apakah rugi minor dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa D = 0,10 m dengan f = 0,020 dan ΣK_L = 4,0: rasio rugi minor terhadap mayor saat L = 10 m adalah 4,0 / (0,020 × 100) = 2,0 (rugi minor 2× lebih besar). Saat L = 200 m, rasionya 4,0 / 40 = 0,10. Latihan: tentukan panjang L agar rugi minor sama dengan rugi mayor jika ΣK_L = 6,0 dan f = 0,024 (jawaban: 25,0 m).</p>
  <h4>Batas Cakupan</h4><p>Asumsi superposisi linear tidak memasukkan interferensi hidrodinamik antar-fitting yang dipasang sangat berdekatan (&lt; 5D).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke 1A (neraca energi) dan menjadi dasar Bab 2 (Darcy–Weisbach) serta Bab 7 (rugi minor). Rujukan: White &amp; Xue (2021), Bab 6, §6.1 dan §6.9; Crane Co. TP-410 (2022), Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi minor pada instalasi ruang pompa atau manifold pendek hanya karena namanya 'minor'.</p>
  </details>
  <details>
  <summary><h3>C. Peran bilangan Reynolds dalam rezim gesekan pipa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan viskositas, kecepatan, dan diameter terhadap peralihan laminar–turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Reynolds dan menetapkan rezim aliran pipa lingkaran penuh.</p>
  <h4>Poin bahasan</h4><p>Definisi gaya inersia terhadap gaya viskos; batas laminar (Re &lt; 2.300), transisi (2.300 ≤ Re ≤ 4.000), dan turbulen (Re &gt; 4.000); dampak profil kecepatan terhadap tegangan geser dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Re_D = ρVD/μ = VD/ν [-]; μ viskositas dinamik [Pa·s]; ν viskositas kinematik [m²/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung luas A = πD²/4 dan kecepatan V = Q/A; 2) Evaluasi Re_D = VD/ν; 3) Klasifikasikan rezim terhadap ambang 2.300 dan 4.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 20 °C (ν = 1,004×10⁻⁶ m²/s) mengalir Q = 0,012 m³/s dalam pipa D = 0,10 m: V = 1,528 m/s dan Re_D = 1,528 × 0,10 / 1,004×10⁻⁶ = 152.180 (turbulen). Latihan: hitung Re_D untuk minyak ν = 1,5×10⁻⁴ m²/s pada V = 1,2 m/s, D = 0,05 m (jawaban: 400, laminar).</p>
  <h4>Batas Cakupan</h4><p>Ambang 2.300 berlaku untuk pipa komersial standar; pada inlet sangat mulus bebas getaran, aliran laminar dapat bertahan melampaui Re = 10.000.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat viskositas fluida (Buku 01). Menjadi input utama penentuan f pada Bab 2–5. Rujukan: White &amp; Xue (2021), Bab 6, §6.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter nominal (DN/NPS) alih-alih diameter dalam aktual ID saat menghitung kecepatan dan Re_D.</p>
  </details>
  <details>
  <summary><h3>D. Panjang masuk hidrodinamik dan syarat aliran berkembang penuh</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak yang dibutuhkan profil kecepatan sebelum menjadi stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang masuk laminar dan turbulen untuk memvalidasi pemakaian rumus h_f.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan lapisan batas dari dinding pipa hingga bertemu di sumbu; perbedaan mekanisme stabilisasi laminar vs turbulen; efek kenaikan gesekan lokal pada daerah masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>L_e panjang masuk hidrodinamik [m]; L_e/D rasio panjang masuk tak berdimensi [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Laminar: L_e/D ≈ 0,05·Re_D (White &amp; Xue memakai 0,06·Re_D). Turbulen: L_e/D ≈ 4,4·Re_D^(1/6). Pastikan L &gt;&gt; L_e sebelum mengasumsikan f konstan sepanjang pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran laminar Re_D = 1.000 di pipa D = 0,04 m, L_e ≈ 0,06 × 1.000 × 0,04 = 2,40 m. Untuk turbulen Re_D = 100.000 di pipa D = 0,10 m, L_e ≈ 4,4 × (100.000)^(1/6) × 0,10 ≈ 3,00 m. Latihan: hitung L_e turbulen untuk Re_D = 500.000 dan D = 0,20 m (jawaban: ≈ 7,85 m).</p>
  <h4>Batas Cakupan</h4><p>Persamaan korelasi mengasumsikan profil kecepatan masuk seragam (flat profile) dari reservoir berujung tumpul atau membulat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1C (bilangan Reynolds). Memandu validitas pemakaian f di Bab 2–4. Rujukan: White &amp; Xue (2021), Bab 6, §6.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor gesekan konstan di pipa sangat pendek (&lt; 10D) yang seluruhnya berada di daerah masuk.</p>
  </details>
  <details>
  <summary><h3>E. Sistem satuan SI, konversi tekanan–head, dan ketelitian numerik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi dimensi antara pascal, bar, psi, meter kolom air, dan laju alir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi besaran tekanan, head, viskositas, dan kekasaran tanpa galat skala.</p>
  <h4>Poin bahasan</h4><p>Konversi L/s dan m³/jam ke m³/s; mm ke m untuk D dan ε; hubungan Δp = ρgh_L untuk berbagai fluida; pengaruh suhu terhadap densitas dan viskositas air.</p>
  <h4>Definisi &amp; notasi</h4><p>1 bar = 10⁵ Pa; 1 m³/jam = 1/3.600 m³/s; 1 mm = 10⁻³ m; ε kekasaran absolut [mm atau m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi baku: ubah seluruh input ke SI dasar (m, s, kg, Pa) sebelum substitusi ke Darcy–Weisbach dan Colebrook–White; sajikan hasil akhir dengan 3–4 angka penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 60 °C (ρ = 983 kg/m³) mengalami Δp = 150 kPa; head ekivalen h = 150.000 / (983 × 9,81) = 15,56 m kolom air 60 °C (bukan 15,29 m jika memakai ρ = 1.000). Latihan: konversikan debit 72 m³/jam ke m³/s dan hitung V pada D = 0,15 m (jawaban: 0,020 m³/s; 1,13 m/s).</p>
  <h4>Batas Cakupan</h4><p>Nilai sifat air bergantung suhu; tabel standar 20 °C tidak boleh diterapkan langsung untuk sistem air panas atau pendingin kriogenik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A. Digunakan pada seluruh perhitungan Bab 2–18. Rujukan: White &amp; Xue (2021), Bab 6, §1.4 dan Lampiran A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa jenis air 1.000 kg/m³ untuk konversi Δp ↔ h pada fluida minyak atau air bertemperatur tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Peta batas cakupan terhadap buku lain dalam rumpun Mekanika Fluida</h3></summary>
  <p><strong>Catatan:</strong> Mengunci ruang lingkup Buku 08 agar fokus pada kehilangan head internal dan perpipaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan materi yang ditangani Buku 08 dari lapisan batas eksternal, saluran terbuka, dan kurva pompa penuh.</p>
  <h4>Poin bahasan</h4><p>Cakupan inti: Darcy–Weisbach, Colebrook–White, Moody, rugi minor, pipa seri–paralel, jaringan sederhana, dan optimasi diameter. Di luar cakupan: aliran eksternal/drag (Buku 09), saluran terbuka/Manning (Buku 10), aliran kompresibel (Buku 11), dan desain impeler pompa (cabang Turbomachinery).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva sistem H_sys(Q) = H_stat + K_sys·Q² [m]; batas rezim aliran tak termampatkan Ma &lt; 0,3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan: (1) Aliran penuh dalam pipa tak termampatkan → Buku 08; (2) Permukaan bebas → Buku 10; (3) Benda tercelup → Buku 09.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemilahan kasus: saluran drainase beton bertutup namun terisi setengah adalah aliran saluran terbuka (Buku 10), sedangkan pipa induk air bertekanan penuh masuk cakupan Buku 08. Latihan: klasifikasikan pipa kondensat penuh dan talang hujan atap menurut buku rujukannya (jawaban: Buku 08 dan Buku 10).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas water hammer transien, kavitasi detail impeler, atau aliran dua fasa gas–cair di pipa.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi pengantar Bab 2 (Penurunan Darcy–Weisbach). Rujukan: White &amp; Xue (2021), Bab 6, §6.1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rumus Manning untuk pipa air bertekanan penuh yang tidak memiliki permukaan bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Darcy–Weisbach dan Keseimbangan Momentum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan Darcy–Weisbach dari keseimbangan momentum silinder fluida dan menelaah konvensi faktor gesekan Darcy versus Fanning.</p>
  <details>
  <summary><h3>A. Penurunan Darcy–Weisbach dari volume atur silinder</h3></summary>
  <p><strong>Catatan:</strong> Membangun hubungan langsung antara tegangan geser dinding dan kehilangan head mayor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus h_f = f(L/D)(V²/2g) dari hukum kedua Newton pada segmen pipa miring.</p>
  <h4>Poin bahasan</h4><p>Gaya tekanan pada dua penampang ujung; komponen berat silinder sepanjang sumbu pipa; gaya geser dinding τ_w·πDL; definisi faktor gesekan Darcy f = 8τ_w/(ρV²).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_w tegangan geser dinding [Pa]; f faktor gesekan Darcy [-]; θ sudut kemiringan pipa terhadap horizontal [°].</p>
  <h4>Rumus &amp; prosedur</h4><p>Δ(p + ρgz)·(πD²/4) = τ_w·πDL → h_f = 4τ_w·L/(ρgD). Substitusi f = 8τ_w/(ρV²) menghasilkan h_f = f·(L/D)·(V²/2g).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air (ρ = 998 kg/m³), V = 2,5 m/s, f = 0,019: τ_w = f·ρV²/8 = 0,019 × 998 × 6,25 / 8 = 14,81 Pa. Pada L = 50 m dan D = 0,10 m, h_f = 4 × 14,81 × 50 / (998 × 9,81 × 0,10) = 3,03 m. Latihan: hitung τ_w jika f = 0,024, ρ = 1.000 kg/m³, dan V = 1,8 m/s (jawaban: 9,72 Pa).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk aliran berkembang penuh dengan tegangan geser dinding seragam di sepanjang keliling penampang lingkaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A–1D. Menjadi fondasi utama seluruh Bab 3–18. Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan head h_f hanya terjadi pada pipa horizontal dan melupakan definisi garis derajat hidraulik pada pipa miring.</p>
  </details>
  <details>
  <summary><h3>B. Faktor gesekan Darcy (f) versus faktor gesekan Fanning (f_F)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan faktor 4× yang paling sering terjadi saat membandingkan literatur teknik mesin dan teknik kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara tepat antara faktor gesekan Darcy dan Fanning beserta bentuk persamaan rugi geseknya.</p>
  <h4>Poin bahasan</h4><p>Definisi f_F = 2τ_w/(ρV²); relasi pasti f = 4f_F; kebiasaan pemakaian Darcy di teknik mesin/sipil dan Fanning di teknik kimia/perpindahan kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>f faktor gesekan Darcy (Moody) [-]; f_F faktor gesekan Fanning [-]; relasi f = 4f_F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Darcy: h_f = f·(L/D)·(V²/2g). Fanning: h_f = 4f_F·(L/D)·(V²/2g). Pada aliran laminar: f = 64/Re sedangkan f_F = 16/Re.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re = 1.600 (laminar), f_Darcy = 64/1.600 = 0,040 sedangkan f_Fanning = 16/1.600 = 0,010. Jika salah memakai f_Fanning ke rumus Darcy, h_f terhitung hanya 25% dari nilai sebenarnya. Latihan: jika f_F = 0,0055, tentukan f_Darcy dan h_f untuk L/D = 400, V = 2,0 m/s (jawaban: 0,022; 1,79 m).</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa konstanta laminar (64 vs 16) pada buku sumber atau perangkat lunak sebelum memakai tabel faktor gesekan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Penting untuk pembacaan grafik di Bab 4 dan korelasi eksplisit di Bab 5. Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai f_Fanning dari literatur perpindahan panas langsung ke rumus h_f = f(L/D)V²/(2g).</p>
  </details>
  <details>
  <summary><h3>C. Bentuk debit Darcy–Weisbach dan sensitivitas terhadap diameter</h3></summary>
  <p><strong>Catatan:</strong> Menulis ulang h_f sebagai fungsi laju alir volumetrik Q dan diameter D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak perubahan kecil diameter terhadap rugi gesek melalui hukum pangkat D⁻⁵.</p>
  <h4>Poin bahasan</h4><p>Substitusi V = 4Q/(πD²) ke Darcy–Weisbach; kemunculan faktor 8/(π²g); konsekuensi praktis penurunan diameter 10% pada rugi gesek.</p>
  <h4>Definisi &amp; notasi</h4><p>Q laju alir volumetrik [m³/s]; konstanta 8/(π²g) ≈ 0,08263 s²/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>h_f = (8·f·L·Q²) / (π²·g·D⁵). Untuk f dan Q tetap, rasio h_f2/h_f1 = (D₁/D₂)⁵.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Q = 0,02 m³/s, L = 100 m, f = 0,020, D = 0,10 m: h_f = 8 × 0,020 × 100 × 0,0004 / (π² × 9,81 × 10⁻⁵) = 6,61 m. Jika D mengecil ke 0,09 m (turun 10%), h_f melonjak menjadi 6,61 × (1/0,9)⁵ = 11,19 m (+69,3%). Latihan: hitung rasio perubahan h_f jika D diperbesar 20% dengan f tetap (jawaban: 0,402× atau turun 59,8%).</p>
  <h4>Batas Cakupan</h4><p>Hukum eksak D⁻⁵ mengasumsikan f konstan; dalam kenyataan perubahan D mengubah Re dan ε/D sehingga f ikut bergeser tipis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Dasar perhitungan pipa paralel (Bab 10) dan optimasi diameter (Bab 15). Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan head hanya berbanding terbalik dengan D² seperti luas penampang.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan kehilangan tekanan, daya gesek, dan disipasi kalor</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kerugian hidraulik menjadi kebutuhan daya pompa dan kenaikan suhu fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya mekanik yang hilang menjadi panas akibat gesekan pipa.</p>
  <h4>Poin bahasan</h4><p>Daya rugi P_loss = ρgQh_L = Q·Δp; hubungan dengan efisiensi pompa η_p; estimasi kenaikan suhu adiabatik ΔT = gh_L/c_p.</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss daya disipasi [W]; η_p efisiensi pompa [-]; c_p kalor jenis fluida [J/(kg·K)].</p>
  <h4>Rumus &amp; prosedur</h4><p>P_input = ρ·g·Q·h_L / η_p. Pada sistem tanpa pendinginan dinding, batas atas kenaikan suhu ΔT = g·h_L / c_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Air (c_p = 4.184 J/kg·K) mengalir Q = 0,05 m³/s dengan h_L = 12 m: P_loss = 998 × 9,81 × 0,05 × 12 = 5.874 W ≈ 5,87 kW. Jika η_p = 0,75, daya poros pompa untuk melawan rugi saja = 7,83 kW. Kenaikan suhu adiabatik = 9,81 × 12 / 4.184 = 0,028 °C. Latihan: hitung daya poros jika Q = 0,08 m³/s, h_L = 15 m, η_p = 0,80 (jawaban: 14,69 kW).</p>
  <h4>Batas Cakupan</h4><p>Kenaikan suhu sangat kecil pada air, tetapi menjadi signifikan pada oli hidraulik bertekanan tinggi atau fluida viskos dengan c_p rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Dipakai pada perhitungan biaya energi di Bab 15. Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian efisiensi pompa dan motor saat mengestimasi konsumsi listrik kWh dari daya hidraulik.</p>
  </details>
  <details>
  <summary><h3>E. Validitas hukum daya gesekan pada geometri tak melingkar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan batasan diameter hidraulik sebagai jembatan menuju saluran non-lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan D_h = 4A/P_w dapat menggantikan D secara memadai.</p>
  <h4>Poin bahasan</h4><p>Definisi diameter hidraulik D_h = 4A/P_w; keandalan baik untuk aliran turbulen pada saluran mendekati bulat/bujur sangkar; kegagalan akurasi pada aliran laminar berpenampang pipih atau sudut lancip.</p>
  <h4>Definisi &amp; notasi</h4><p>D_h diameter hidraulik [m]; A luas penampang basah [m²]; P_w keliling basah [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung A dan P_w; 2) D_h = 4A/P_w; 3) Untuk turbulen, pakai D_h pada Re dan ε/D_h (galat tipikal &lt; 10% untuk rasio aspek ≤ 4:1).</p>
  <h4>Contoh &amp; latihan</h4><p>Duktus persegi 0,30 m × 0,30 m memiliki A = 0,09 m² dan P_w = 1,20 m, sehingga D_h = 4(0,09)/1,20 = 0,30 m. Untuk persegi panjang 0,40 m × 0,10 m, D_h = 4(0,04)/1,00 = 0,16 m. Latihan: hitung D_h untuk celah anulus dengan D_o = 0,10 m dan D_i = 0,06 m (jawaban: 0,04 m).</p>
  <h4>Batas Cakupan</h4><p>Pada aliran laminar, penggantian D → D_h saja menghasilkan galat besar (misal pelat sejajar memberi f·Re = 96, bukan 64).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Pendalaman geometri non-lingkaran dibahas di Bab 12. Rujukan: White &amp; Xue (2021), Bab 6, §6.6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus f = 64/Re dengan D_h pada saluran laminar berbentuk persegi panjang tipis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aliran Laminar Berkembang Penuh dan Hukum Hagen–Poiseuille</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah solusi analitik eksak aliran laminar dalam pipa lingkaran sebagai tolok ukur verifikasi rumus gesekan.</p>
  <details>
  <summary><h3>A. Profil kecepatan parabolik dan kecepatan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan distribusi kecepatan radial langsung dari persamaan Navier–Stokes tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung profil kecepatan lokal u(r), kecepatan rata-rata V, dan rasio u_maks/V.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan tegangan geser Newtonian τ = −μ(du/dr) dengan gradien tekanan konstan; kondisi batas tanpa gelincir u(R) = 0; pembuktian u_maks = 2V.</p>
  <h4>Definisi &amp; notasi</h4><p>u(r) kecepatan aksial [m/s]; R = D/2 jari-jari dalam pipa [m]; r jarak radial dari sumbu [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>u(r) = u_maks·(1 − r²/R²), dengan u_maks = (−dp/dx)·R²/(4μ) dan V = u_maks/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak mengalir laminar pada pipa R = 0,025 m dengan V = 0,40 m/s; maka u_maks = 0,80 m/s dan pada r = 0,0125 m (setengah jari-jari), u(r) = 0,80 × (1 − 0,25) = 0,60 m/s. Latihan: tentukan posisi r/R di mana u(r) tepat sama dengan kecepatan rata-rata V (jawaban: r/R = 1/√2 ≈ 0,707).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk fluida Newtonian, tak termampatkan, isotermal, aliran laminar (Re_D &lt; 2.300) berkembang penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1C dan 2A. Menjadi dasar pembuktian f = 64/Re di 3B. Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio u_maks/V = 2 berlaku pada aliran turbulen (padahal turbulen jauh lebih datar, ~1,2).</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Hagen–Poiseuille dan faktor gesekan laminar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju alir Q secara eksplisit dengan pangkat empat jari-jari dan viskositas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan head laminar dan membuktikan bahwa kekasaran dinding tidak memengaruhi f laminar.</p>
  <h4>Poin bahasan</h4><p>Integrasi profil parabolik untuk memperoleh Q; hubungan Δp = 128μLQ/(πD⁴); identifikasi f = 64/Re_D.</p>
  <h4>Definisi &amp; notasi</h4><p>Q debit [m³/s]; μ viskositas dinamik [Pa·s]; Δp penurunan tekanan gesek [Pa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = π·D⁴·Δp / (128·μ·L). Dalam bentuk Darcy–Weisbach: f = 64 / Re_D, independen terhadap ε/D.</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak (μ = 0,10 Pa·s, ρ = 900 kg/m³) mengalir Q = 2,0×10⁻⁴ m³/s pada D = 0,025 m, L = 10 m: V = 0,407 m/s, Re_D = 91,7 (laminar), f = 64/91,7 = 0,698, Δp = 128 × 0,10 × 10 × 2×10⁻⁴ / (π × 0,025⁴) = 20.861 Pa. Latihan: hitung kenaikan Δp jika D diperkecil setengahnya untuk Q tetap (jawaban: 16× lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila viskositas bergantung laju geser (fluida non-Newtonian seperti polimer atau lumpur).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A. Tolok ukur batas bawah diagram Moody pada Bab 4. Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kekasaran pipa ε ke rumus laminar atau mengira peningkatan kekasaran menaikkan h_f laminar secara tajam.</p>
  </details>
  <details>
  <summary><h3>C. Faktor koreksi energi kinetik α dan momentum β pada aliran laminar</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kesalahan penggunaan kecepatan rata-rata untuk suku V²/2g pada profil parabolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai α = 2,0 dan β = 4/3 serta pengaruhnya pada pipa pendek.</p>
  <h4>Poin bahasan</h4><p>Integrasi fluks energi kinetik ∫(u³/2)dA terhadap (V³/2)A; alasan praktis α ≈ 1,05 pada turbulen dan α = 2,0 pada laminar.</p>
  <h4>Definisi &amp; notasi</h4><p>α faktor koreksi energi kinetik [-]; β faktor koreksi fluks momentum [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>α = (1/A)∫(u/V)³ dA = 2,0 (laminar); β = (1/A)∫(u/V)² dA = 4/3 (laminar).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran laminar V = 1,0 m/s, tinggi kecepatan aktual adalah αV²/(2g) = 2,0 × 1,0 / 19,62 = 0,102 m (dua kali lipat nilai tanpa koreksi 0,051 m). Latihan: hitung selisih energi kinetik per kg fluida untuk V = 1,5 m/s antara α = 2,0 dan α = 1,0 (jawaban: 1,125 J/kg).</p>
  <h4>Batas Cakupan</h4><p>Pada pipa laminar sangat panjang, suku gesek h_f jauh mendominasi sehingga dampak kesalahan α pada h_L kecil, namun penting pada evaluasi nosel atau pipa pendek.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A. Melengkapi suku α dalam persamaan energi Bab 1A. Rujukan: White &amp; Xue (2021), Bab 6, §6.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai α = 1,0 secara otomatis untuk seluruh aliran pipa tanpa mengecek bilangan Reynolds.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh suhu dan pemanasan viskos pada aliran laminar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kopling kuat antara viskositas terhadap suhu dengan penurunan tekanan pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas Δp laminar terhadap perubahan suhu oli atau gliserin.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan eksponensial μ(T) pada cairan; efek start-up dingin pada sistem pelumasan dan hidraulik; risiko salah hitung daya motor pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>μ(T) viskositas pada suhu T [Pa·s]; ν(T) = μ(T)/ρ(T) [m²/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Re dan Δp pada suhu operasi minimum (viskositas maksimum) untuk sizing pompa dan pada suhu maksimum untuk cek turbulensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika minyak pelumas mendingin sehingga μ naik dari 0,05 Pa·s menjadi 0,20 Pa·s (4× lipat) pada Q tetap dan tetap laminar, maka Δp naik tepat 4× lipat. Latihan: bila Δp desain pada 40 °C adalah 120 kPa, berapakah Δp start-up pada 15 °C jika μ naik 3,5× (jawaban: 420 kPa).</p>
  <h4>Batas Cakupan</h4><p>Profil parabolik akan terdistorsi menjadi lebih rata bila ada gradien suhu radial kuat akibat dinding pipa yang dipanaskan atau didinginkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B. Berhubungan dengan pertimbangan start-up sistem pada Bab 15. Rujukan: White &amp; Xue (2021), Bab 6, §1.7 dan §6.4.</p>
  <h4>Kesalahan umum</h4><p>Mendesain pompa minyak hidraulik hanya berdasarkan viskositas suhu kerja stabil tanpa memeriksa kondisi start-up dingin.</p>
  </details>
  <details>
  <summary><h3>E. Batas transisi laminar–turbulen dan ketidakstabilan aliran</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa rentang Re 2.300–4.000 tidak deterministik dan berbahaya bagi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani rentang transisi secara konservatif dalam perhitungan kehilangan head.</p>
  <h4>Poin bahasan</h4><p>Pembentukan puff dan slug turbulen; sensitivitas terhadap getaran, belokan, dan kekasaran masuk; lompatan f dari ~0,028 ke ~0,040.</p>
  <h4>Definisi &amp; notasi</h4><p>Re_cr = 2.300 batas kritis bawah [-]; Re_turb = 4.000 batas bawah turbulen penuh [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika 2.300 ≤ Re_D ≤ 4.000: hitung h_f pada batas bawah (laminar) dan batas atas (Colebrook/Moody), lalu desain pompa memakai nilai konservatif yang lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pipa mulus pada Re_D = 3.000: f_lam = 64/3.000 = 0,0213, sedangkan f_turb (ε/D = 0) ≈ 0,0435 — selisih lebih dari 2× lipat. Latihan: hitung rasio h_f turbulen terhadap laminar pada Re_D = 2.500 dengan ε/D = 0,001 (jawaban: ≈ 1,83×).</p>
  <h4>Batas Cakupan</h4><p>Tidak ada korelasi tunggal yang menjamin nilai f presisi di dalam pita transisi 2.300–4.000 untuk instalasi industri umum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B. Membuka jembatan ke Bab 4 (Colebrook–White dan Diagram Moody). Rujukan: White &amp; Xue (2021), Bab 6, §6.5; Moody (1944), hlm. 671–684, hlm. 671–684.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai rumus f = 64/Re pada Re = 3.200 sehingga kehilangan head pompa kurang hitung hingga separuhnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persamaan Colebrook–White dan Diagram Moody</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar empiris-teoretis persamaan Colebrook–White (1939), struktur diagram Moody (1944), dan sifat kekasaran permukaan pipa.</p>
  <details>
  <summary><h3>A. Kekasaran absolut ε, kekasaran relatif ε/D, dan sublapisan viskos</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interaksi fisis antara tinggi tonjolan dinding pipa dan tebal sublapisan viskos δ_v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pipa halus secara hidraulik, zona transisi, dan pipa kasar penuh.</p>
  <h4>Poin bahasan</h4><p>Konsep tinggi kekasaran butir pasir setara Nikuradse; ketebalan sublapisan viskos δ_v ≈ 5ν/u*; perbandingan ε terhadap δ_v; penuaan dan kerak pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>ε kekasaran absolut setara [m atau mm]; ε/D kekasaran relatif [-]; u* = √(τ_w/ρ) kecepatan gesek [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Halus hidraulik jika ε⁺ = ε·u*/ν &lt; 5; transisi jika 5 ≤ ε⁺ ≤ 70; kasar penuh jika ε⁺ &gt; 70.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air (ν = 1,0×10⁻⁶ m²/s) di pipa baja komersial (ε = 0,045 mm), jika τ_w = 10 Pa dan ρ = 1.000 kg/m³, maka u* = 0,10 m/s dan ε⁺ = 4,5×10⁻⁵ × 0,10 / 10⁻⁶ = 4,5 (masih halus hidraulik). Jika V naik 2× sehingga τ_w = 40 Pa, u* = 0,20 m/s dan ε⁺ = 9,0 (masuk zona transisi). Latihan: hitung ε⁺ untuk pipa PVC (ε = 0,0015 mm) pada u* = 0,20 m/s (jawaban: 0,30, halus).</p>
  <h4>Batas Cakupan</h4><p>Nilai ε tabel mengasumsikan pipa baru bersih; pipa tua berkarat atau berkerak dapat memiliki ε 5–20× lebih besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1C dan 3E. Dasar fisik persamaan Colebrook–White pada 4B. Rujukan: Colebrook (1939), hlm. 133–156, hlm. 133–156; White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira pipa baja komersial baru selalu bersifat 'kasar penuh' pada kecepatan aliran rendah.</p>
  </details>
  <details>
  <summary><h3>B. Struktur persamaan implisit Colebrook–White</h3></summary>
  <p><strong>Catatan:</strong> Membedah penggabungan hukum pipa halus Prandtl dan hukum pipa kasar von Kármán.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis, menafsirkan, dan menyelesaikan persamaan Colebrook–White secara iteratif.</p>
  <h4>Poin bahasan</h4><p>Suku 2,51/(Re√f) sebagai perwakilan daerah halus; suku (ε/D)/3,7 sebagai perwakilan daerah kasar; mengapa bersifat implisit dalam f.</p>
  <h4>Definisi &amp; notasi</h4><p>f faktor gesekan Darcy [-]; Re_D bilangan Reynolds [-]; ε/D kekasaran relatif [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>1/√f = −2,0·log₁₀( (ε/D)/3,7 + 2,51/(Re_D·√f) ). Iterasi titik tetap: tebak f₀ = 0,02 (atau Haaland), hitung f baru hingga |f_{k+1} − f_k| &lt; 10⁻⁶.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 100.000 dan ε/D = 0,001, iterasi Colebrook–White konvergen ke f = 0,02217. Dari tebakan awal f₀ = 0,020, iterasi 1 memberi 0,02216, iterasi 2 memberi 0,02217. Latihan: cek konvergensi untuk Re_D = 500.000 dan ε/D = 0,0002 (jawaban: f ≈ 0,0154).</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk aliran turbulen (Re_D &gt; 4.000) dan memiliki ketidakpastian eksperimental bawaan sekitar ±5% hingga ±10% terhadap data pipa komersial.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A. Menjadi standar resmi pembuatan diagram Moody (4C). Rujukan: Colebrook (1939), hlm. 133–156, hlm. 137.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma natural ln alih-alih logaritma basis 10 (log₁₀) di dalam rumus Colebrook–White.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur dan cara baca presisi Diagram Moody</h3></summary>
  <p><strong>Catatan:</strong> Membaca tiga zona utama dan menginterpolasi kurva log–log secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai f dari grafik Moody dan menghindari kesalahan baca skala logaritmik.</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal Re_D (log), sumbu vertikal f (log), keluarga kurva ε/D; garis batas zona turbulen penuh; identifikasi zona laminar, kritis, transisi, dan kasar penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala logaritmik dekade: jarak antara 1 dan 2 lebih lebar dibanding antara 8 dan 9.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung Re_D dan ε/D; 2) Tarik garis vertikal dari Re_D ke kurva ε/D (interpolasi logaritmik bila di antara dua kurva); 3) Baca f mendatar ke sumbu kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 2×10⁵ dan ε/D = 0,0004, grafik Moody menunjuk tepat di sekitar f = 0,0183. Bila kurva 0,0004 berada di antara 0,0002 dan 0,0005, interpolasi tidak boleh tepat di tengah linier. Latihan: periksa apakah Re_D = 10⁶ dan ε/D = 0,002 sudah di zona kasar penuh (jawaban: ya, f ≈ 0,0236).</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik manual umumnya hanya memiliki presisi 2–3 angka penting (±5%), kalah dari iterasi numerik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B. Dihubungkan dengan aproksimasi eksplisit pada Bab 5. Rujukan: Moody (1944), hlm. 671–684, hlm. 671–684; White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linier kasar di atas skala sumbu logaritmik sehingga menghasilkan galat 10–15%.</p>
  </details>
  <details>
  <summary><h3>D. Zona turbulen kasar penuh (hukum von Kármán)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kondisi saat bilangan Reynolds tidak lagi memengaruhi faktor gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai f asimtotik dan ambang Re tempat aliran menjadi independen terhadap viskositas.</p>
  <h4>Poin bahasan</h4><p>Suku 2,51/(Re√f) menjadi jauh lebih kecil dari (ε/D)/3,7; bentuk f_∞ = [−2 log₁₀(ε/3,7D)]⁻²; konsekuensi h_f murni proporsional Q².</p>
  <h4>Definisi &amp; notasi</h4><p>f_∞ faktor gesekan batas kasar penuh [-]; kriteria batas Moody: Re_D ≥ 3500 / (ε/D) / √f_∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat (ε/D)/3,7 &gt;&gt; 2,51/(Re_D√f), abaikan suku Re: f_∞ = 1 / [−2,0·log₁₀(ε/(3,7D))]².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ε/D = 0,004: f_∞ = 1 / [−2·log₁₀(0,004/3,7)]² = 0,0284. Bandingkan dengan Colebrook pada Re_D = 10⁷ (0,0284) — selisih &lt; 0,2%. Latihan: hitung f_∞ untuk ε/D = 0,01 (jawaban: ≈ 0,0379).</p>
  <h4>Batas Cakupan</h4><p>Pada pipa sangat halus (PVC/kaca), ambang kasar penuh sangat tinggi sehingga hampir selalu beroperasi di zona transisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B–4C. Dipakai dalam penyederhanaan model kurva sistem Bab 14. Rujukan: White &amp; Xue (2021), Bab 6, §6.5; Crane Co. TP-410 (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai f_T (turbulen penuh Crane) untuk pipa PVC mulus berdiameter besar pada kecepatan rendah.</p>
  </details>
  <details>
  <summary><h3>E. Tabel nilai kekasaran pipa komersial dan faktor penuaan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan nilai ε tipikal material rekayasa serta ketidakpastian akibat korosi dan biofilm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai ε desain yang realistis dengan margin penuaan sesuai umur layanan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kaca/PVC/tembaga (0,0015 mm), baja komersial (0,045 mm), besi cor aspal (0,12 mm), besi cor polos (0,26 mm), beton (0,3–3,0 mm); laju pertumbuhan kekasaran akibat korosi air.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_0 kekasaran awal pipa baru [mm]; ε(t) = ε_0 + α·t kekasaran fungsi waktu layanan [mm]; α laju pertumbuhan [mm/tahun].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat rentang ε dari White &amp; Xue (2021) dan Colebrook (1939); lakukan analisis sensitivitas h_f antara kondisi pipa baru (ε_0) dan pipa tua (ε_design).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pipa besi cor beraspal D = 0,30 m, jika ε naik dari 0,12 mm (ε/D = 0,0004) menjadi 1,2 mm (ε/D = 0,004) akibat kerak setelah bertahun-tahun, pada Re = 5×10⁵ faktor f melonjak dari 0,0170 menjadi 0,0286 (rugi gesek +67%). Latihan: hitung persentase kenaikan f pada Re = 10⁶ jika ε/D naik dari 0,00015 ke 0,0015 (jawaban: ≈ +61%).</p>
  <h4>Batas Cakupan</h4><p>Nilai ε literatur adalah nilai tipikal statistik; sambungan las tidak rata dan penyok mekanis dapat menaikkan rugi efektif jauh di atas tabel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A. Dipakai untuk desain konservatif pada Bab 15 dan 17. Rujukan: White &amp; Xue (2021), Bab 6, Tabel 6.1; Colebrook (1939), hlm. 133–156, hlm. 153–154.</p>
  <h4>Kesalahan umum</h4><p>Merancang pompa gedung jangka panjang 20 tahun hanya memakai kekasaran pipa baja baru tanpa faktor pengotoran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Aproksimasi Eksplisit dan Metode Numerik Faktor Gesekan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan rumus eksplisit paling populer terhadap solusi eksak Colebrook–White serta memperkenalkan teknik pemecahan tiga tipe soal pipa.</p>
  <details>
  <summary><h3>A. Korelasi eksplisit Haaland (1983)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung f langsung dalam satu langkah tanpa iterasi dengan galat di bawah 1,5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Haaland dan mengukur galat relatifnya terhadap Colebrook–White.</p>
  <h4>Poin bahasan</h4><p>Bentuk aljabar Haaland; eksponen 1,11 pada ε/D; kecepatan komputasi untuk spreadsheet dan skrip lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>f_H faktor gesekan Haaland [-]; galat relatif = |f_H − f_CW|/f_CW × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/√f_H = −1,8·log₁₀[ (ε/(3,7D))^1,11 + 6,9/Re_D ].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 10⁵ dan ε/D = 0,001: f_CW = 0,02217, sedangkan f_H = 0,02197 (galat sangat kecil). Latihan: hitung f_H untuk Re_D = 4×10⁴ dan ε/D = 0,0005 dan bandingkan terhadap diagram Moody (jawaban: f_H ≈ 0,0232).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk Re_D &gt; 4.000; jangan dipakai pada aliran laminar atau transisi bawah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B. Dibandingkan dengan Swamee–Jain pada 5B. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan balik hasil −1,8·log₁₀(...) sehingga salah mengira 1/√f sebagai f.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi eksplisit Swamee–Jain (1976)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus langsung yang luas digunakan dalam perangkat lunak teknik sipil dan hidraulika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan korelasi Swamee–Jain sesuai domain validitas Re dan ε/D-nya.</p>
  <h4>Poin bahasan</h4><p>Bentuk eksplisit f_SJ = 0,25 / [log₁₀(ε/3,7D + 5,74/Re^0,9)]²; batas validitas 5.000 ≤ Re ≤ 10⁸ dan 10⁻⁶ ≤ ε/D ≤ 10⁻².</p>
  <h4>Definisi &amp; notasi</h4><p>f_SJ faktor gesekan Swamee–Jain [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_SJ = 0,25 / [ log₁₀( (ε/D)/3,7 + 5,74/Re_D^0,9 ) ]².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 10⁵ dan ε/D = 0,001: log₁₀(0,001/3,7 + 5,74/10^4,5) = −3,345 → f_SJ = 0,02234. Bandingkan dengan f_CW = 0,02217. Latihan: cek f_SJ untuk Re_D = 2×10⁵ dan ε/D = 0,002 (jawaban: ≈ 0,0245).</p>
  <h4>Batas Cakupan</h4><p>Galat terhadap Colebrook meningkat di luar rentang 5×10³ ≤ Re_D ≤ 10⁸ atau kekasaran relatif di atas 0,05.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B dan 5A. Digunakan untuk tebakan awal pada skema iteratif 5D. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Swamee–Jain untuk Re &lt; 4.000 alih-alih f = 64/Re.</p>
  </details>
  <details>
  <summary><h3>C. Solusi langsung tipe I, II, dan III (klasifikasi masalah pipa)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga pola perhitungan klasik: mencari h_f, mencari Q, dan mencari D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan strategi solusi paling efisien sesuai variabel tak diketahui.</p>
  <h4>Poin bahasan</h4><p>Tipe I (Q, D, L, ε diketahui → cari h_f); Tipe II (h_f, D, L, ε diketahui → cari Q); Tipe III (h_f, Q, L, ε diketahui → cari D).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter konvergen Tipe II: Re√f = (D/ν)·√(2gDh_f/L) bebas dari variabel V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tipe I: hitung Re → f → h_f. Tipe II: hitung V langsung dari V = −2√(2gDh_f/L)·log₁₀[ε/(3,7D) + 2,51ν/(D√(2gDh_f/L))]. Tipe III: iterasi D dari estimasi awal f₀ = 0,02.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Tipe II (D = 0,10 m, L = 100 m, h_f = 5,0 m, ε = 0,045 mm, ν = 10⁻⁶ m²/s): √(2gDh_f/L) = √(2×9,81×0,1×5/100) = 0,3132 m/s, sehingga V = −2(0,3132)·log₁₀(0,0001216 + 0,0000801) = 2,315 m/s dan Q = 0,0182 m³/s. Latihan: cek Re_D dari hasil tersebut (jawaban: ≈ 231.500, turbulen).</p>
  <h4>Batas Cakupan</h4><p>Persamaan langsung Tipe II di atas tidak valid bila aliran ternyata laminar (cek Re_D setelah memperoleh V).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B dan 5A. Digunakan intensif pada Bab 6 (sistem pipa) dan Bab 15. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan iterasi coba-coba lambat pada soal Tipe II padahal bentuk eksplisit Colebrook menghasilkan V langsung tanpa iterasi.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi iterasi titik tetap versus Newton–Raphson</h3></summary>
  <p><strong>Catatan:</strong> Menjamin stabilitas numerik saat mengotomatisasi solver pipa di Excel, Python, atau MATLAB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan iterasi titik tetap dan memahami batas toleransi berhenti yang memadai.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tebakan awal Haaland; laju konvergensi 2–3 iterasi untuk ketelitian 10⁻⁶; kriteria berhenti relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tol toleransi relatif |f_{k+1} − f_k|/f_{k+1} [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>g(x) = −2·log₁₀(ε/(3,7D) + 2,51·x/Re_D) dengan x = 1/√f. Perbarui x_{k+1} = g(x_k) hingga |x_{k+1} − x_k| &lt; 10⁻⁷.</p>
  <h4>Contoh &amp; latihan</h4><p>Dimulai dari tebakan Haaland untuk Re = 10⁶ dan ε/D = 0,0005, iterasi ke-1 sudah cocok sampai 4 digit di belakang koma dan iterasi ke-2 stabil pada toleransi 10⁻⁸. Latihan: rancang kriteria berhenti untuk mencegah loop tak hingga jika input Re_D = 0 (jawaban: guard Re_D ≤ 0 atau maks 50 iterasi).</p>
  <h4>Batas Cakupan</h4><p>Untuk keperluan teknik sipil/mesin, konvergensi di bawah 10⁻⁵ sudah jauh melampaui akurasi data kekasaran ε (±5–10%).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5A–5C. Rujukan implementasi untuk Bab 16 (analisis ketidakpastian). Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kode tanpa guard pembagian nol saat Q = 0 (diam) pada simulasi jaringan pipa.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian silang numerik: membandingkan akurasi terhadap data eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan ketepatan desimal di bawah konteks ketidakpastian fisik yang sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perbedaan antara ketelitian matematis rumus vs akurasi prediktif lapangan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan galat Swamee–Jain/Haaland (~1%) terhadap ketidakpastian Colebrook–White (±5–10%); alasan tidak perlu melaporkan h_f hingga 6 angka desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_f ketidakpastian relatif faktor gesekan [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan propagasi linier: jika Δf/f = ±7%, maka Δh_f/h_f ≈ ±7% pada Q, L, dan D tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila h_f dihitung 12,4829 m dari Colebrook–White, penyajian jujur rekayasa adalah 12,5 m ± 0,9 m (karena ketidakpastian ε dan rumus). Latihan: jika D juga memiliki toleransi ±1%, estimasi ketidakpastian h_f akibat D saja (jawaban: ±5% karena h_f ∝ D⁻⁵).</p>
  <h4>Batas Cakupan</h4><p>Analisis galat tidak menggantikan pengukuran uji tekan (hydrotest) dan verifikasi aliran pada instalasi kritis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5A–5D. Dikembangkan penuh pada Bab 16. Rujukan: Colebrook (1939), hlm. 133–156, hlm. 133–156; White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu memperbaiki desimal kelima pada f sementara nilai kekasaran ε hanya ditebak secara kasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aliran di Pipa Kasar, Pipa Halus, dan Batas Blasius</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus batas aliran turbulen: persamaan empiris Blasius untuk pipa halus dan hukum daya tahan pipa bergelombang atau berkerak.</p>
  <details>
  <summary><h3>A. Persamaan Blasius untuk pipa halus pada Re sedang</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan perhitungan cepat faktor gesekan pipa plastik, kaca, atau tembaga baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan korelasi Blasius secara akurat pada rentang validitasnya.</p>
  <h4>Poin bahasan</h4><p>Asal empiris Blasius (1913) f = 0,3164·Re⁻⁰,²⁵; kaitannya dengan profil kecepatan hukum pangkat 1/7; batas atas Re = 10⁵.</p>
  <h4>Definisi &amp; notasi</h4><p>f_B faktor gesekan Blasius [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_B = 0,3164 / Re_D^0,25 untuk 4.000 ≤ Re_D ≤ 100.000 pada pipa halus (ε/D ≈ 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 50.000: f_B = 0,3164 / (50.000)^0,25 = 0,02116. Bandingkan dengan Colebrook pipa halus (ε/D = 0): 0,02089. Latihan: hitung f_B dan h_f pada Re_D = 20.000, L/D = 300, V = 1,0 m/s (jawaban: f_B ≈ 0,0266; h_f ≈ 0,41 m).</p>
  <h4>Batas Cakupan</h4><p>Galat Blasius membesar di atas Re_D = 10⁵; pada Re_D = 10⁶ Blasius meremehkan f secara signifikan dibanding Prandtl/Colebrook.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A–4B. Menjadi pembanding pipa komersial pada 6B. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Memakai Blasius pada pipa baja berkarat atau pada Re_D &gt; 10⁵ di pipa induk transmisi air.</p>
  </details>
  <details>
  <summary><h3>B. Hukum logaritmik Prandtl untuk pipa halus pada Re tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi keterbatasan Blasius di atas Re = 10⁵ menggunakan hukum universal dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung f pipa halus untuk seluruh rentang turbulen hingga Re = 10⁷.</p>
  <h4>Poin bahasan</h4><p>Persamaan 1/√f = 2,0·log₁₀(Re√f) − 0,8; konsistensi penuh dengan batas ε → 0 dari Colebrook–White.</p>
  <h4>Definisi &amp; notasi</h4><p>f_P faktor gesekan Prandtl pipa halus [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>1/√f = 2,0·log₁₀(Re_D·√f) − 0,8. Cocokkan dengan rumus eksplisit Haaland saat ε/D = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 10⁶, Colebrook/Prandtl (ε/D = 0) menghasilkan f = 0,01165, sedangkan Blasius memberi 0,0100 (terlalu rendah 14%). Latihan: hitung f untuk Re_D = 2×10⁶ pada pipa halus (jawaban: ≈ 0,0104).</p>
  <h4>Batas Cakupan</h4><p>Tidak ada pipa industri yang benar-benar nol kekasaran pada skala sangat besar; periksa selalu nilai ε⁺.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6A. Rujukan: White &amp; Xue (2021), Bab 6, §6.5; Colebrook (1939), hlm. 133–156, hlm. 137.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Blasius berlaku tanpa batas atas untuk pipa PVC transmisi berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh eksponen kecepatan: laminar vs Blasius vs kasar penuh</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat gesekan dengan bentuk kurva h_f(Q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan eksponen n dalam hubungan h_f = K·Qⁿ untuk masing-masing rezim aliran.</p>
  <h4>Poin bahasan</h4><p>Laminar (h_f ∝ Q¹); Blasius pipa halus (h_f ∝ Q¹'⁷⁵); turbulen kasar penuh (h_f ∝ Q²).</p>
  <h4>Definisi &amp; notasi</h4><p>n eksponen laju alir [-]; K konstanta hambatan pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi f(Re) ke Darcy–Weisbach: karena Re ∝ Q, maka f ∝ Q⁻⁰'²⁵ pada Blasius memberi h_f ∝ Q²⁻⁰'²⁵ = Q¹'⁷⁵.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat debit Q dinaikkan 2× lipat: pada laminar h_f naik 2,0×; pada Blasius naik 2¹'⁷⁵ = 3,36×; pada kasar penuh naik 4,0×. Latihan: hitung kenaikan daya pompa (∝ Q·h_f) saat Q naik 1,5× pada pipa kasar penuh (jawaban: 1,5³ = 3,375×).</p>
  <h4>Batas Cakupan</h4><p>Pada sistem nyata di zona transisi, nilai eksponen efektif berada di antara 1,75 dan 2,0.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B, 4D, dan 6A. Penting dalam pemodelan kurva sistem pompa (Bab 14). Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan afinitas Q² secara kaku untuk memprediksi rugi gesek fluida sangat viskos yang masih laminar.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi pipa bergelombang dan kekasaran ekstrim (ε/D &gt; 0,05)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan asumsi pipa sirkular Colebrook–White mulai gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali batasan ε/D &gt; 0,05 dan perlunya data uji pabrikan untuk pipa fleksibel atau bergelombang.</p>
  <h4>Poin bahasan</h4><p>Penyempitan diameter efektif; pemisahan aliran lokal berulang pada tiap alur gelombang; peningkatan kehilangan head 2–4× dibanding pipa halus.</p>
  <h4>Definisi &amp; notasi</h4><p>D_min diameter bersih dalam tonjolan [m]; rasio kekasaran tinggi ε/D &gt; 0,05.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengekstrapolasi Moody di atas ε/D = 0,05; gunakan kurva rugi gesek uji langsung dari pabrikan (dinyatakan dalam Pa/m atau m/100 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Selang fleksibel bergelombang untuk pengurasan sering memiliki rugi tekan 3× lebih besar dibanding pipa PVC mulus berdiameter nominal sama. Latihan: mengapa rumus Colebrook tidak lagi fisis jika ε/D = 0,20? (jawaban: tonjolan mendominasi penampang sehingga menimbulkan drag bentuk lokal berulang, bukan semata kekasaran dinding tipis).</p>
  <h4>Batas Cakupan</h4><p>Batas atas kurva diagram Moody standar berhenti pada ε/D = 0,05.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4C–4D. Menghubungkan efek kekasaran lokal dengan Bab 7 (rugi minor). Rujukan: Moody (1944), hlm. 671–684, hlm. 671–684.</p>
  <h4>Kesalahan umum</h4><p>Membaca garis atas diagram Moody untuk selang bergelombang lalu kaget saat debit lapangan jauh di bawah desain.</p>
  </details>
  <details>
  <summary><h3>E. Efek kekasaran sambungan dan lapisan dalam pipa komposit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konsekuensi sambungan flensa, las penetrasi, dan pelapisan epoksi/semen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keuntungan penghematan energi akibat pelapisan internal licin (internal lining).</p>
  <h4>Poin bahasan</h4><p>Penurunan ε dari baja telanjang (0,045 mm) ke epoksi (0,005–0,01 mm); tambahan hambatan oleh manik las (weld bead) di setiap 6–12 m.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh_f selisih rugi gesek tahunan [m]; penghematan daya ΔP = ρgQΔh_f [W].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan h_f pipa berpelapis dan tanpa pelapis pada Q dan L sama; konversikan ΔP ke kWh/tahun = ΔP(kW) × jam operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa air L = 1.000 m, D = 0,25 m, Q = 0,10 m³/s (Re = 5,07×10⁵), ε baja tua = 0,5 mm (f = 0,0238, h_f = 20,1 m) vs pipa dilapisi epoksi ε = 0,01 mm (f = 0,0137, h_f = 11,6 m) — hemat 8,5 m head atau 8,37 kW daya hidraulik. Latihan: jika beroperasi 6.000 jam/tahun dengan η_p = 0,75, hitung penghematan listrik (jawaban: ≈ 66.960 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Manik las berlebih pada sambungan lapangan dapat menghapus keuntungan kekasaran rendah pelapis pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4E dan 6A. Mendukung analisis ekonomi pipa pada Bab 15. Rujukan: White &amp; Xue (2021), Bab 6, §6.5; Crane Co. TP-410 (2022), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tonjolan sambungan pipa saat memperkirakan efisiensi pipa transmisi panjang berkecepatan tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kehilangan Minor: Koefisien Rugi K_L dan Panjang Ekivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik disipasi energi lokal pada fitting, katup, dan perubahan penampang serta membandingkan metode K_L, L_e/D, dan 3-K.</p>
  <details>
  <summary><h3>A. Mekanisme fisik kehilangan minor dan pemisahan aliran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gangguan geometri lokal memicu rugi energi yang jauh melampaui panjang fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal-usul koefisien rugi lokal K_L dari pembentukan pusaran dan pemisahan lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Aliran berbalik (eddy) di sisi hilir belokan dan katup; hilangnya momentum akibat turbulensi lokal; independensi relatif K_L pada Re tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>K_L koefisien rugi minor tak berdimensi [-]; h_m = K_L·V²/(2g) [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>h_m = K_L·(V² / 2g), dengan Δp_m = K_L·(ρV²/2). Gunakan kecepatan referensi yang sesuai dengan tabel K_L (umumnya kecepatan di pipa terkecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siku 90° berulir (K_L = 1,5) dengan air V = 2,0 m/s: h_m = 1,5 × 4,0 / 19,62 = 0,306 m (Δp_m ≈ 3,00 kPa). Pada V = 4,0 m/s, h_m melonjak 4× menjadi 1,22 m. Latihan: hitung h_m untuk satu gate valve setengah terbuka (K_L = 2,1) pada V = 2,5 m/s (jawaban: ≈ 0,669 m).</p>
  <h4>Batas Cakupan</h4><p>Data K_L tabel diasumsikan untuk satu fitting terisolasi dengan profil aliran berkembang penuh di hulu dan hilir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B dan 2A. Dasar seluruh Bab 8 (katup &amp; fitting). Rujukan: White &amp; Xue (2021), Bab 6, §6.9; Crane Co. TP-410 (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan K_L dua belokan rapat tanpa memperhitungkan interferensi pusaran.</p>
  </details>
  <details>
  <summary><h3>B. Metode panjang ekivalen (L_e/D) versus metode K_L langsung</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua standar industri untuk memasukkan rugi minor ke dalam persamaan Darcy–Weisbach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara tepat antara K_L dan rasio panjang ekivalen L_e/D.</p>
  <h4>Poin bahasan</h4><p>Definisi f·(L_e/D) = K_L; kemudahan metode Crane TP-410 (L_e/D konstan dengan f_T); penyederhanaan penulisan panjang total L_tot = L + ΣL_e.</p>
  <h4>Definisi &amp; notasi</h4><p>L_e panjang ekivalen pipa lurus [m]; f_T faktor gesekan batas turbulen penuh menurut Crane TP-410 [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>L_e = K_L·D / f  (atau K_L = f_T·(L_e/D)). Total head loss h_L = f·(L + ΣL_e)/D · (V²/2g).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah siku 90° standar pada pipa baja D = 0,10 m dengan f_T = 0,019 memiliki L_e/D = 30 menurut Crane, sehingga L_e = 3,0 m dan K_L = 0,019 × 30 = 0,57. Latihan: hitung L_e jika globe valve memiliki K_L = 6,5 pada D = 0,08 m dan f = 0,020 (jawaban: 26,0 m).</p>
  <h4>Batas Cakupan</h4><p>Metode L_e/D mengasumsikan f pipa sama dengan f_T; pada pipa sangat halus (PVC) atau aliran Re rendah, metode K_L langsung lebih konsisten.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A dan 4D. Rujukan utama: Crane Co. TP-410 (2022), Bab 2; White &amp; Xue (2021), Bab 6, §6.9.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang ekivalen L_e sama untuk semua diameter tanpa mengalikannya dengan D.</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan metode 2-K Hooper dan 3-K Darby</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kelemahan K_L konstan pada aliran laminar dan Re rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien rugi fitting bergantung bilangan Reynolds dan ukuran pipa.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan K_L terhadap Re pada minyak viskos; formula Hooper K = K₁/Re + K_∞(1 + 1/ID_in); perbaikan 3-K Darby K = K₁/Re + K_i(1 + K_d/D_in^0,3).</p>
  <h4>Definisi &amp; notasi</h4><p>K₁ konstanta laminar [-]; K_∞/K_i konstanta geometri turbulen [-]; K_d faktor ketergantungan ukuran pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan K_L = K₁/Re + K_∞(1 + 1/D_inci) saat Re &lt; 1.000, karena K_L meningkat tajam seiring turunnya Re.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk siku 90° standar berflensa (K₁ = 800, K_∞ = 0,25) pada pipa 4 inci: pada Re = 100.000, K_L ≈ 800/100.000 + 0,25(1,25) = 0,32; namun pada Re = 200 (oli laminar), K_L ≈ 800/200 + 0,31 = 4,31 (lebih dari 13× lebih besar!). Latihan: hitung K_L Hooper untuk siku yang sama pada Re = 1.000 (jawaban: 1,11).</p>
  <h4>Batas Cakupan</h4><p>Konstanta K₁, K_i, K_d bersifat spesifik per jenis fitting dan sumber eksperimen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B dan 7A. Mengisi kesenjangan metode Crane TP-410 untuk fluida viskos. Rujukan: Crane Co. TP-410 (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai K_L turbulen konstan 0,3 pada pipa oli dingin dengan Re = 100 sehingga rugi minor jauh kurang hitung.</p>
  </details>
  <details>
  <summary><h3>D. Rugi masuk (entrance) dan keluar (exit) dari tangki</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan head di ujung-ujung pipa yang terhubung ke reservoir besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai K_L masuk dan keluar secara tepat sesuai bentuk tepi ujung pipa.</p>
  <h4>Poin bahasan</h4><p>Pipa menjorok (re-entrant, K_L ≈ 0,78–1,0); tepi tajam rata dinding (K_L = 0,50); sedikit tumpul/chamfer (0,25); membulat penuh (r/D ≥ 0,15 → K_L ≈ 0,04); keluar terendam (K_L = 1,0).</p>
  <h4>Definisi &amp; notasi</h4><p>r/D rasio radius pembulatan mulut masuk terhadap diameter pipa [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masuk dari tangki: h_m = K_in·V²/(2g). Keluar terendam ke tangki tenang: h_m = 1,0·α·V²/(2g) (seluruh energi kinetik terdisipasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Air keluar dari tangki melalui pipa tepi tajam (K_in = 0,5) berkecepatan V = 3,0 m/s: rugi masuk = 0,5 × 9 / 19,62 = 0,229 m. Jika mulut masuk dibulatkan penuh (K_in = 0,04), rugi turun menjadi 0,018 m (hemat 92%). Latihan: hitung rugi keluar terendam saat V = 2,2 m/s (jawaban: ≈ 0,247 m).</p>
  <h4>Batas Cakupan</h4><p>Pada keluar terendam ke tangki tenang, K_exit = 1,0 selalu tetap untuk bentuk ujung apa pun karena seluruh energi kinetik berubah menjadi pusaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A. Kritis untuk pipa pendek pembuangan dan suction pompa. Rujukan: White &amp; Xue (2021), Bab 6, §6.9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ujung keluar membulat (bellmouth) mampu menurunkan K_exit dari 1,0 menjadi 0,04 pada keluaran terendam.</p>
  </details>
  <details>
  <summary><h3>E. Rugi ekspansi tiba-tiba (Borda–Carnot) dan kontraksi tiba-tiba</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus analitik ekspansi dan mengulas korelasi empiris kontraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi head akibat perubahan mendadak diameter pipa beserta kecepatan acuannya.</p>
  <h4>Poin bahasan</h4><p>Penurunan kekekalan momentum dan energi pada ekspansi tiba-tiba (Borda–Carnot); bentuk K_exp = (1 − D₁²/D₂²)²; korelasi kontraksi K_con ≈ 0,42(1 − D₂²/D₁²).</p>
  <h4>Definisi &amp; notasi</h4><p>D₁ diameter hulu [m]; D₂ diameter hilir [m]; β = D_kecil/D_besar rasio diameter [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi tiba-tiba (berdasar V₁): h_m = (1 − D₁²/D₂²)²·V₁²/(2g) = (V₁ − V₂)²/(2g). Kontraksi tiba-tiba (berdasar V₂): h_m ≈ 0,42(1 − D₂²/D₁²)·V₂²/(2g).</p>
  <h4>Contoh &amp; latihan</h4><p>Ekspansi tiba-tiba dari D₁ = 0,05 m ke D₂ = 0,10 m (β = 0,5) pada V₁ = 4,0 m/s (V₂ = 1,0 m/s): K_exp = (1 − 0,25)² = 0,5625 dan h_m = 0,5625 × 16 / 19,62 = 0,459 m. Latihan: cek (V₁ − V₂)²/(2g) untuk kasus yang sama (jawaban: 9 / 19,62 = 0,459 m).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan ekspansi tiba-tiba, kontraksi tidak dapat diturunkan murni dari momentum tanpa koefisien kontraksi vena contracta C_c.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A dan kekekalan momentum. Dasar analisis diffuser di Bab 8. Rujukan: White &amp; Xue (2021), Bab 6, §6.9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan pipa besar V₂ alih-alih V₁ pada rumus K_exp = (1 − β²)².</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Katup, Belokan, Percabangan, dan Diffuser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah karakteristik hidraulik komponen perpipaan industri spesifik mulai dari katup kontrol, belokan beradius, tee, hingga diffuser kerucut.</p>
  <details>
  <summary><h3>A. Karakteristik rugi katup: globe, gate, ball, dan butterfly</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kehilangan head dan fungsi operasi masing-masing jenis katup saat terbuka penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis katup yang tepat untuk isolasi (on–off) versus pengaturan laju alir (throttling).</p>
  <h4>Poin bahasan</h4><p>Perbedaan geometri jalur aliran: globe valve berkelok (K_L ≈ 6–10), gate valve lurus (K_L ≈ 0,15–0,2), full-port ball valve (K_L ≈ 0,05), butterfly valve (K_L ≈ 0,3–1,5), swing check valve (K_L ≈ 2,0).</p>
  <h4>Definisi &amp; notasi</h4><p>C_v koefisien aliran katup (gpm air pada Δp = 1 psi); K_v versi metrik (m³/jam pada Δp = 1 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan K_L terbuka penuh dari Crane TP-410; konversi praktis K_L ↔ C_v untuk fluida air menggunakan K_L = 891·d_inci⁴ / C_v².</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti satu globe valve (K_L = 10,0) dengan gate valve terbuka penuh (K_L = 0,2) pada jalur air V = 3,0 m/s menurunkan kehilangan head dari 4,59 m menjadi 0,09 m (hemat 4,50 m head). Latihan: hitung penghematan daya hidraulik untuk Q = 0,05 m³/s akibat penggantian katup tersebut (jawaban: ≈ 2,20 kW).</p>
  <h4>Batas Cakupan</h4><p>Nilai K_L berubah sangat drastis saat katup ditutup sebagian; kurva bukaan katup wajib merujuk data pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A–7B. Terkait dengan optimasi energi Bab 15. Rujukan: Crane Co. TP-410 (2022), Lampiran A; White &amp; Xue (2021), Bab 6, §6.9.</p>
  <h4>Kesalahan umum</h4><p>Memasang globe valve pada jalur utama berdebit besar yang selalu terbuka penuh sehingga memboroskan daya pompa terus-menerus.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh rasio radius belokan (R/D) dan aliran sekunder Dean</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan interaksi antara gaya sentrifugal dan rugi gesekan dinding pada belokan 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio radius kelengkungan R/D optimal untuk meminimalkan kehilangan head belokan.</p>
  <h4>Poin bahasan</h4><p>Terbentuknya dua pusaran kontra-rotasi (aliran sekunder Dean); trade-off antara rugi pemisahan (R/D kecil) dan rugi panjang gesek (R/D besar); nilai optimum R/D ≈ 2–4.</p>
  <h4>Definisi &amp; notasi</h4><p>R radius sumbu lengkung belokan [m]; D diameter dalam pipa [m]; De = Re_D·√(D/2R) bilangan Dean [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi total belokan = rugi lengkung lokal + rugi gesek sepanjang busur; pakai grafik K_L vs R/D White &amp; Xue atau Crane.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada belokan mitered 90° tajam (R/D ≈ 0), K_L dapat mencapai 1,1–1,5; sedangkan pada belokan mulus R/D = 4, K_L turun ke ~0,14–0,20. Latihan: hitung beda h_m antara 4 belokan tajam (K_L = 1,2) dan 4 belokan mulus (K_L = 0,2) pada V = 2,5 m/s (jawaban: ≈ 1,27 m).</p>
  <h4>Batas Cakupan</h4><p>Untuk sudut belokan selain 90° (misal 45°), K_L tidak tepat separuhnya; gunakan faktor koreksi sudut dari tabel Crane.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A. Berdampak besar pada desain manifold kompak. Rujukan: White &amp; Xue (2021), Bab 6, §6.9; Crane Co. TP-410 (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar R/D hingga tak terhingga akan membuat rugi belokan nol (padahal gesekan busur memanjang).</p>
  </details>
  <details>
  <summary><h3>C. Rugi percabangan T (tee): aliran lurus vs aliran belok</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua arah aliran pada fitting T dan pemisahan cabang pembagi/penggabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan K_L yang benar untuk jalur lurus (run) dan jalur cabang (branch) pada tee.</p>
  <h4>Poin bahasan</h4><p>Tee aliran lurus (line flow, K_L ≈ 0,2–0,4); tee aliran belok (branch flow, K_L ≈ 1,0–1,8); ketergantungan pada rasio debit Q_branch/Q_total pada percabangan penggabung atau pembagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_1 debit hulu, Q_2 debit lurus, Q_3 debit cabang; rasio pembagian aliran q = Q_3/Q_1 [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap cabang yang keluar dari tee, gunakan kecepatan pada cabang tersebut saat mengevaluasi h_m = K_L·V²/(2g).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tee standar berflensa, aliran lurus memiliki K_L ≈ 0,2 sedangkan aliran berbelok ke cabang memiliki K_L ≈ 1,0 (5× lebih besar). Pada V = 2,0 m/s, h_m lurus = 0,041 m vs h_m belok = 0,204 m. Latihan: rancang orientasi tee untuk jalur utama pompa agar rugi minimum (jawaban: arahkan jalur utama berdebit besar lurus melalui run, cabang lebih kecil lewat branch).</p>
  <h4>Batas Cakupan</h4><p>Nilai K_L tee sederhana pada buku teks tidak memodelkan pembalikan tekanan dinamis pada percabangan dengan rasio debit ekstrem.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A. Penting dalam analisis pipa paralel Bab 10. Rujukan: White &amp; Xue (2021), Bab 6, §6.9; Crane Co. TP-410 (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu nilai K_L tunggal untuk tee tanpa membedakan jalur lurus dan jalur belok.</p>
  </details>
  <details>
  <summary><h3>D. Diffuser kerucut dan pemulihan tekanan statik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan ekspansi bertahap (diffuser) menekan rugi energi dan memulihkan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi pemulihan tekanan dan memilih sudut bukaan penuh 2θ optimal diffuser.</p>
  <h4>Poin bahasan</h4><p>Trade-off antara gesekan dinding (sudut terlalu sempit) dan separasi lapisan batas (sudut terlalu lebar); sudut optimum 2θ ≈ 6°–10°.</p>
  <h4>Definisi &amp; notasi</h4><p>2θ sudut inklusi total diffuser [°]; C_p = (p₂ − p₁)/(½ρV₁²) koefisien pemulihan tekanan [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>h_m = K_diff·(1 − β²)²·V₁²/(2g) ≈ K_loss·V₁²/(2g). Untuk 2θ ≈ 7°–8°, koefisien rugi K_loss mencapai minimum (~0,15 kali rugi ekspansi tiba-tiba).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan β = 0,5 dan V₁ = 4,0 m/s, ekspansi tiba-tiba membuang h_m = 0,459 m. Dengan diffuser kerucut 2θ = 8° (K_diff ≈ 0,15), rugi turun menjadi 0,15 × 0,459 = 0,069 m (hemat 85% rugi!). Latihan: hitung kenaikan tekanan statik ideal (tanpa rugi) saat V₁ = 4,0 m/s dan V₂ = 1,0 m/s pada air (jawaban: ≈ 7,49 kPa).</p>
  <h4>Batas Cakupan</h4><p>Jika 2θ &gt; 45°–60°, rugi diffuser bertahap bisa setara atau sedikit lebih buruk daripada ekspansi tiba-tiba akibat separasi tidak stabil.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7E. Menjadi jembatan konseptual ke pemisahan lapisan batas di Buku 09. Rujukan: White &amp; Xue (2021), Bab 6, §6.9.</p>
  <h4>Kesalahan umum</h4><p>Membuat reducer balik curam (2θ = 60°) sambil berasumsi rugi tekanannya tetap rendah seperti diffuser 8°.</p>
  </details>
  <details>
  <summary><h3>E. Efek interaksi jarak dekat antar-fitting dan panjang lurus tenang</h3></summary>
  <p><strong>Catatan:</strong> Membahas penyimpangan aturan penjumlahan ΣK_L saat fitting dipasang berurutan tanpa jarak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan panjang pipa lurus minimum hulu–hilir agar komponen bekerja sesuai spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Gangguan profil kecepatan asimetris setelah belokan ganda keluar-bidang (double elbow out-of-plane); dampak pada akurasi meteran aliran (orifice, venturi, elektromagnetik).</p>
  <h4>Definisi &amp; notasi</h4><p>L_straight jarak lurus antar-fitting [m], biasanya dinyatakan dalam kelipatan D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis desain: sediakan jarak lurus ≥ 5D–10D di antara fitting besar untuk stabilitas K_L, dan ≥ 10D–20D di hulu flowmeter diferensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua siku 90° dipasang berdempetan dalam konfigurasi S atau U memiliki K_L gabungan yang bisa berbeda 20–40% dari 2×K_L satu siku tunggal. Pada pipa D = 0,15 m, jarak lurus tenang minimal 10D sebelum orifice meter adalah 1,50 m. Latihan: tentukan jarak lurus minimum hulu (15D) dan hilir (5D) untuk orifice di pipa D = 0,20 m (jawaban: 3,0 m dan 1,0 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak ada korelasi universal tunggal untuk semua kombinasi fitting ganda; kasus kritis membutuhkan uji laboratorium atau CFD.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A–7B. Terkait dengan analisis ketidakpastian pada Bab 16. Rujukan: Crane Co. TP-410 (2022), Bab 4; White &amp; Xue (2021), Bab 6, §6.9.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup pengatur atau belokan tepat di depan flensa orifice flowmeter sehingga pembacaan debit meleset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Pipa Seri dan Konsep Hambatan Hidraulik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonsolidasikan hukum konservasi massa dan penjumlahan kehilangan head untuk pipa berbeda diameter yang disusun secara berurutan.</p>
  <details>
  <summary><h3>A. Hukum dasar pipa seri: debit sama, head loss dijumlahkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan analogi kelistrikan untuk susunan pipa berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan neraca debit dan rugi head total pada sistem pipa seri multi-segmen.</p>
  <h4>Poin bahasan</h4><p>Q₁ = Q₂ = ... = Q_n; h_L,total = Σh_f,i + Σh_m,i; perbedaan kecepatan antar-segmen karena perbedaan diameter D_i.</p>
  <h4>Definisi &amp; notasi</h4><p>R_i hambatan hidraulik segmen ke-i [s²/m⁵] sehingga h_L,i = R_i·Q².</p>
  <h4>Rumus &amp; prosedur</h4><p>R_i = (8 / (π²g·D_i⁴)) · (f_i·L_i/D_i + ΣK_L,i). Total h_L = (ΣR_i)·Q².</p>
  <h4>Contoh &amp; latihan</h4><p>Dua segmen seri membawa Q = 0,01 m³/s: Segmen 1 (D₁ = 0,10 m, R₁ = 3.000 s²/m⁵) dan Segmen 2 (D₂ = 0,075 m, R₂ = 12.000 s²/m⁵). Total h_L = (3.000 + 12.000) × (0,01)² = 1,50 m. Latihan: berapa persentase total rugi yang disumbang segmen lebih sempit? (jawaban: 80%).</p>
  <h4>Batas Cakupan</h4><p>Analogi kuadratik h_L = RQ² mengasumsikan aliran turbulen dengan f mendekati konstan; jika Re bergeser jauh, R_i harus diperbarui.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2C dan 7A. Pondasi untuk pipa paralel (Bab 10) dan jaringan (Bab 11). Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kecepatan V₁ + V₂ atau mengira kecepatan di kedua segmen seri bernilai sama meskipun diameternya berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Tipe I untuk pipa seri (menentukan h_L total)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi head total langkah demi langkah termasuk rugi sambungan transisi antar-pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur perhitungan rapi tanpa melewatkan suku kontraksi atau ekspansi antar-segmen.</p>
  <h4>Poin bahasan</h4><p>Penentuan V_i, Re_i, ε/D_i, dan f_i secara independen untuk setiap segmen; memasukkan rugi masuk, keluar, dan perubahan diameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks i = 1, 2, ..., N untuk tiap segmen berdiameter seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung V_i = 4Q/(πD_i²); 2) Hitung Re_i dan f_i; 3) Evaluasi h_f,i dan h_m,i memakai V_i yang sesuai; 4) Jumlahkan seluruh h_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa seri air (ν = 10⁻⁶ m²/s) Q = 0,02 m³/s: Segmen 1 (L = 50 m, D = 0,15 m, V₁ = 1,13 m/s, f₁ = 0,018) → h_f1 = 0,39 m; Segmen 2 (L = 30 m, D = 0,10 m, V₂ = 2,55 m/s, f₂ = 0,019) → h_f2 = 1,89 m; Kontraksi tiba-tiba (β = 2/3, K_con = 0,233) → h_con = 0,077 m. Total tanpa masuk/keluar = 2,36 m. Latihan: tambahkan rugi masuk tajam di Segmen 1 (K_in = 0,5) dan keluar terendam di Segmen 2 (K_out = 1,0) (jawaban: +0,033 + 0,331 = 2,72 m total).</p>
  <h4>Batas Cakupan</h4><p>Pastikan K_con dan K_exp merujuk kecepatan pada segmen yang benar (kecepatan pipa kecil).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A dan 7E. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu nilai f tunggal dari segmen pertama lalu memakainya untuk seluruh segmen berbeda diameter.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Tipe II untuk pipa seri (menentukan debit Q)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan debit sistem dua tangki terhubung pipa seri ketika beda elevasi diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan iterasi konvergen untuk menemukan Q dari Δz atau Δp yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan H_avail = Σ(R_i·Q²); teknik tebakan awal dari f_∞ (kasar penuh); pembaruan Re_i dan f_i.</p>
  <h4>Definisi &amp; notasi</h4><p>H_avail beda head total penggerak antar-ujung sistem [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tebak semua f_i = 0,02; 2) Hitung Q = √(H_avail / ΣR_i); 3) Hitung V_i, Re_i, dan perbarui f_i via Colebrook/Haaland; 4) Ulangi hingga |ΔQ|/Q &lt; 10⁻⁴.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan H_avail = 10,0 m dan tebakan awal ΣR_i = 10.000 s²/m⁵, Q₀ = √(10/10.000) = 0,0316 m³/s. Setelah pembaruan f_i memberi ΣR_i = 9.400, Q₁ = √(10/9.400) = 0,0326 m³/s (perubahan 3%, konvergen cepat dalam 2–3 iterasi). Latihan: jika H_avail dinaikkan 4× menjadi 40 m, kira debit barunya bila f dianggap tetap (jawaban: 2× lipat, ≈ 0,065 m³/s).</p>
  <h4>Batas Cakupan</h4><p>Jika fluida sangat viskos (laminar), R bergantung linier pada Q sehingga persamaan menjadi linier tanpa iterasi f.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5C dan 9B. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembaruan f pada pipa halus saat Q bergeser jauh dari tebakan awal.</p>
  </details>
  <details>
  <summary><h3>D. Konsep pipa ekivalen tunggal (L_eq, D_eq)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan deretan pipa seri yang rumit menjadi satu pipa representatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi beberapa segmen pipa seri menjadi panjang ekivalen pada satu diameter referensi.</p>
  <h4>Poin bahasan</h4><p>Menyamakan hambatan hidraulik (f·L/D⁵)_eq = Σ(f_i·L_i/D_i⁵); manfaat untuk sketsa cepat jaringan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>D_ref diameter acuan pilihan [m]; L_eq panjang pipa ekivalen pada D_ref [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>L_eq = D_ref⁵ · Σ [ (f_i·L_i)/(f_ref·D_i⁵) ] (jika f dianggap sama, cukup kalikan (D_ref/D_i)⁵).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah segmen 10 m pipa D = 0,05 m yang diserikan dengan pipa acuan D_ref = 0,10 m (f sama) setara dengan panjang L_eq = 10 × (0,10/0,05)⁵ = 320 m pipa D = 0,10 m! Latihan: hitung L_eq dari 50 m pipa D = 0,20 m dalam ukuran pipa acuan D_ref = 0,10 m (jawaban: 50 × 0,5⁵ = 1,56 m).</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan (D_ref/D_i)⁵ hanya aproksimasi jika rasio f_i/f_ref menyimpang jauh dari 1.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2C dan 9A. Digunakan untuk mereduksi cabang sebelum analisis jaringan Bab 11. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi panjang ekivalen memakai perbandingan (D_ref/D_i)² alih-alih pangkat lima.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi leher botol (bottleneck) hidraulik dalam jalur seri</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep seri untuk menemukan segmen yang paling menguras daya pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi rasio rugi head per meter (gradien hidraulik S_f) untuk prioritas penggantian pipa.</p>
  <h4>Poin bahasan</h4><p>Konsep kemiringan garis energi S_f = h_f/L; deteksi segmen pendek berdiameter sempit yang mendominasi rugi total.</p>
  <h4>Definisi &amp; notasi</h4><p>S_f = h_f/L gradien energi [m/m atau m/100 m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi persen rugi segmen i = (h_L,i / h_L,total) × 100%; periksa kecepatan apakah melampaui batas erosi/bising (&gt; 3 m/s untuk pipa air).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 15 m pipa penghubung 2 inci menyumbang 60% dari total rugi head pada instalasi sepanjang 200 m berdiameter 4 inci, mengganti segmen 15 m itu ke 4 inci menurunkan daya pompa secara drastis dengan biaya rendah. Latihan: bila total h_L = 18 m dan segmen leher botol menyumbang 12 m, hitung persentase penghematan head jika segmen itu diperbesar hingga ruginya turun ke 0,5 m (jawaban: 63,9%).</p>
  <h4>Batas Cakupan</h4><p>Jangan memperbesar segmen hanya dari S_f tanpa memeriksa batas kecepatan minimum anti-sedimentasi (biasanya ≥ 0,6 m/s untuk air keruh).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A–9D. Langsung mendukung studi kasus industri Bab 17. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh pipa utama panjang yang sudah besar sementara bypass katup sempit tetap menjadi sumber rugi utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Pipa Paralel dan Distribusi Debit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem percabangan pipa paralel di mana seluruh cabang berbagi beda head yang sama namun membagi laju alir sesuai hambatan masing-masing.</p>
  <details>
  <summary><h3>A. Hukum dasar pipa paralel: beda head sama, debit dijumlahkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan keseimbangan tekanan simpul percabangan dan penggabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian debit Q_i antar-cabang paralel dari hukum head loss yang setara.</p>
  <h4>Poin bahasan</h4><p>Q_total = ΣQ_i; h_L,1 = h_L,2 = ... = h_L,n; analogi pembagi arus paralel dengan hubungan kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>R_i hambatan segmen cabang i [s²/m⁵]; Q_i = √(h_L / R_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio debit antar dua cabang paralel: Q₁/Q₂ = √(R₂/R₁). Total hambatan ekivalen: 1/√R_eq = Σ(1/√R_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua cabang paralel menerima Q_tot = 0,06 m³/s dengan R₁ = 1.000 s²/m⁵ dan R₂ = 4.000 s²/m⁵. Maka Q₁/Q₂ = √(4.000/1.000) = 2, sehingga Q₁ = 0,04 m³/s dan Q₂ = 0,02 m³/s. Verifikasi: h_L1 = 1.000 × 0,04² = 1,60 m = h_L2 = 4.000 × 0,02². Latihan: hitung Q₁ dan Q₂ bila R₁ = 900 dan R₂ = 3.600 dengan Q_tot = 0,09 m³/s (jawaban: 0,06 dan 0,03 m³/s).</p>
  <h4>Batas Cakupan</h4><p>Berlaku apabila tidak ada pompa atau turbin berbeda di dalam salah satu cabang yang menggeser persamaan head.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A. Dasar loop tertutup Hardy Cross (Bab 11). Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan hambatan paralel secara linier seperti 1/R_eq = Σ(1/R_i) alih-alih memakai akar kuadrat 1/√R_eq.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan pembagian debit saat f bergantung pada Reynolds</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus pipa paralel penuh ketika kekasaran dan diameter tiap cabang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan iterasi konsisten untuk memastikan h_L sama pada seluruh cabang setelah pembaruan f_i.</p>
  <h4>Poin bahasan</h4><p>Prosedur tebakan f awal → hitung rasio Q_i → hitung Re_i dan perbarui f_i → hitung ulang R_i dan Q_i hingga konvergen.</p>
  <h4>Definisi &amp; notasi</h4><p>f_i faktor gesekan cabang i [-]; ε_h toleransi selisih head |h_L,1 − h_L,2|/h_L,1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tebak semua f_i; 2) Hitung R_i dan tentukan Q_i/Q_1; 3) Normalisasi agar ΣQ_i = Q_tot; 4) Perbarui f_i dari Re_i baru; 5) Ulangi sampai konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pipa identik panjang L = 100 m, D₁ = 0,20 m (ε = 0,045 mm) dan D₂ = 0,10 m (ε = 0,045 mm): pada aproksimasi f sama, Q₁/Q₂ = (0,20/0,10)^2,5 = 5,66. Setelah pembaruan f (D₁ memiliki f lebih kecil karena ε/D lebih rendah dan Re lebih tinggi), rasio aktual mendekati ~6,0. Latihan: cek rasio (D₁/D₂)^2,5 jika D₁ = 0,15 m dan D₂ = 0,10 m (jawaban: 2,76).</p>
  <h4>Batas Cakupan</h4><p>Jika fluida salah satu cabang berada di zona laminar dan cabang lain turbulen, persamaan gabungan menjadi polinomial kuadratik–linier.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5D dan 10A. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua pipa paralel dengan diameter berbeda dua kali lipat akan membagi debit 2:1 (padahal ~5,7:1).</p>
  </details>
  <details>
  <summary><h3>C. Efek penambahan pipa loop paralel (looping) untuk menurunkan rugi head</h3></summary>
  <p><strong>Catatan:</strong> Menghitung manfaat kapasitas penambahan pipa sejajar tanpa mengganti pipa lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi persentase penurunan h_L saat pipa baru dipasang paralel di samping pipa lama.</p>
  <h4>Poin bahasan</h4><p>Prinsip looping pada transmisi air kota; perbandingan mengganti pipa tunggal vs menambah pipa paralel berdiameter sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor reduksi head h_L,baru / h_L,lama untuk Q_total konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika pipa kedua identik dipasang paralel sepanjang seluruh L, R_eq turun menjadi R/4, sehingga h_L turun menjadi 25% dari semula (hemat 75% rugi head!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa transmisi tunggal berrugi 20 m pada Q = 0,10 m³/s. Jika dipasang pipa paralel identik sepanjang 100% panjang jalur, setiap pipa membawa 0,05 m³/s dan rugi head turun menjadi 20 × (0,5)² = 5,0 m (turun 75%). Latihan: jika pipa paralel identik hanya dipasang sepanjang 50% jalur (setengah panjang di-loop), hitung rasio rugi head total baru (jawaban: 0,5 + 0,5×0,25 = 0,625 atau turun 37,5%).</p>
  <h4>Batas Cakupan</h4><p>Analisis mengasumsikan f tetap; pada kenyataannya penurunan kecepatan menaikkan f sedikit sehingga penghematan aktual sedikit di bawah 75%.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10A. Relevan untuk rehabilitasi jaringan lama di Bab 17. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Mengira memasang pipa paralel identik hanya memotong rugi head menjadi separuh (50%), padahal memotong hingga seperempat (25%).</p>
  </details>
  <details>
  <summary><h3>D. Penyeimbangan debit (balancing valve) pada cabang paralel tak simetris</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ketimpangan aliran pada sistem pendingin atau chiller dengan cabang pendek dan cabang jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan K_L katup penyeimbang agar cabang dekat menerima debit yang sama dengan cabang jauh.</p>
  <h4>Poin bahasan</h4><p>Masalah overflow pada cabang terdekat dari pompa dan starvation pada cabang terjauh; rumus tambahan hambatan ΔR = R_jauh − R_dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔK_bal koefisien rugi tambahan katup penyeimbang [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Δh_bal = h_L,jauh − h_L,dekat pada debit desain masing-masing cabang → ΔK_bal = 2g·Δh_bal / V_dekat².</p>
  <h4>Contoh &amp; latihan</h4><p>Cabang A (dekat) dan B (jauh) keduanya butuh Q = 0,01 m³/s dengan V = 1,27 m/s. Tanpa katup, rugi A = 2,0 m dan rugi B = 6,5 m. Katup penyeimbang di cabang A harus mencekik Δh = 4,5 m, setara K_bal = 2 × 9,81 × 4,5 / 1,27² = 54,7. Latihan: berapa daya hidraulik yang dibuang katup penyeimbang pada kondisi desain? (jawaban: 441 W).</p>
  <h4>Batas Cakupan</h4><p>Penyeimbangan manual dengan katup selalu membuang energi pompa; sistem modern sering memadukan katup PICV atau pompa variabel VFD.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8A dan 10A. Rujukan: White &amp; Xue (2021), Bab 6, §6.10; Crane Co. TP-410 (2022), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menutup katup isolasi tanpa kalibrasi ulang sehingga cabang lain mengalami lonjakan kecepatan dan kebisingan.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi seri–paralel dan teknik reduksi bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan topologi percabangan pohon sebelum melangkah ke jaringan loop kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereduksi sistem gabungan seri–paralel menjadi satu nilai R_eq sistem.</p>
  <h4>Poin bahasan</h4><p>Langkah reduksi dari cabang paling dalam ke luar; verifikasi balik distribusi debit dan head loss di tiap simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi campuran: blok seri di dalam cabang paralel atau blok paralel di antara dua pipa seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gabung segmen seri menjadi R_seri = ΣR_i; 2) Gabung cabang paralel menjadi R_par = [Σ(1/√R_j)]⁻²; 3) Ulangi hingga tinggal satu R_eq.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua cabang paralel identik (masing-masing R = 1.600) memiliki R_par = 1.600/4 = 400 s²/m⁵. Jika diserikan dengan pipa induk R = 600, maka R_eq = 1.000 s²/m⁵. Pada Q_tot = 0,05 m³/s, h_L,tot = 1.000 × 0,0025 = 2,50 m. Latihan: hitung pembagian rugi antara pipa induk dan blok paralel (jawaban: 1,50 m dan 1,00 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak semua jaringan (seperti konfigurasi jembatan atau loop bertautan) dapat direduksi murni seri–paralel; gunakan metode Hardy Cross (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A dan 10A. Jembatan langsung menuju Bab 11 (Jaringan Pipa). Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mereduksi pipa jembatan silang (cross-pipe) sebagai elemen seri atau paralel sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Jaringan Pipa Tertutup dan Metode Hardy Cross</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas prinsip seri–paralel ke jaringan loop tertutup seperti distribusi air kota dan sistem pemadam kebakaran menggunakan koreksi iteratif Hardy Cross.</p>
  <details>
  <summary><h3>A. Hukum Kirchhoff hidraulik: kontinuitas simpul dan konservasi loop</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan topologi jaringan graf ke dalam sistem persamaan aljabar nonlinier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis persamaan kontinuitas simpul dan jumlah rugi head bernilai nol di setiap loop tertutup.</p>
  <h4>Poin bahasan</h4><p>ΣQ_masuk − ΣQ_keluar = 0 di setiap simpul; Σh_L (bertanda sesuai arah loop) = 0 di setiap loop; konvensi tanda positif searah jarum jam.</p>
  <h4>Definisi &amp; notasi</h4><p>n jumlah simpul; m jumlah pipa; L_loop jumlah loop independen (L_loop = m − n + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan arah aliran awal yang memenuhi kontinuitas di semua simpul; hitung h_L,i = sgn(Q_i)·R_i·Q_i² pada setiap pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan 4 simpul dengan 5 pipa (1 loop luar + 1 pipa diagonal) memiliki L_loop = 5 − 4 + 1 = 2 loop independen. Latihan: jika sebuah jaringan memiliki 6 simpul dan 8 pipa, berapa loop independen yang harus diselesaikan? (jawaban: 3 loop).</p>
  <h4>Batas Cakupan</h4><p>Untuk simulasi skala kota ratusan simpul, penyelesaian tangan tidak efisien dan harus memakai solver matriks global (EPANET / Todini–Pilati).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A dan 10A. Dasar penurunan koreksi Hardy Cross pada 11B. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Membuat tebakan awal debit yang melanggar hukum kekekalan massa di salah satu simpul.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan koreksi debit iteratif Hardy Cross</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan formula pembaruan ΔQ menggunakan deret Taylor orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai koreksi ΔQ untuk satu loop tertutup dan menerapkannya secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Ekspansi R(Q + ΔQ)ⁿ ≈ RQⁿ + nRQⁿ⁻¹ΔQ; penurunan rumus umum ΔQ = −Σh_L / (n·Σ|h_L/Q|); faktor n = 2 untuk Darcy–Weisbach dan n = 1,85 untuk Hazen–Williams.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔQ koreksi laju alir loop [m³/s]; tanda negatif membalikkan ketimpangan head loss.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔQ = − [ Σ(R_i·Q_i·|Q_i|) ] / [ 2·Σ(R_i·|Q_i|) ]. Untuk pipa bersama dua loop, debit diperbarui dengan ΔQ_loop_sendiri − ΔQ_loop_tetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah loop sederhana memiliki pipa 1 (Q = +0,04, R = 1.000, h_L = +1,60, |h_L/Q| = 40) dan pipa 2 (Q = −0,02, R = 2.000, h_L = −0,80, |h_L/Q| = 40). Maka Σh_L = +0,80, Σ|h_L/Q| = 80, sehingga ΔQ = −0,80 / (2×80) = −0,005 m³/s. Debit baru: Q₁ = +0,035 dan Q₂ = −0,025. Latihan: cek Σh_L baru! (jawaban: 1.000(0,035)² − 2.000(0,025)² = 1,225 − 1,250 = −0,025 m, hampir seimbang!).</p>
  <h4>Batas Cakupan</h4><p>Laju konvergensi melambat jika ada dua loop dengan perbedaan hambatan ekstrem atau pipa tertutup/mati.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11A. Diterapkan pada contoh multi-loop di 11C. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan penyebut dengan faktor eksponen n = 2 (atau lupa nilai absolut pada suku pembilang dan penyebut).</p>
  </details>
  <details>
  <summary><h3>C. Pelaksanaan iterasi pada jaringan dua loop</h3></summary>
  <p><strong>Catatan:</strong> Mengelola pembaruan pipa bersama agar tidak merusak kontinuitas simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan 2–3 iterasi lengkap untuk jaringan dua loop bersebelahan.</p>
  <h4>Poin bahasan</h4><p>Penulisan tabel kerja iterasi sistematis (Pipa, R, Q, h_L, h_L/Q); penanganan koreksi berlawanan arah pada pipa pemisah; kriteria konvergensi |ΔQ| &lt; 10⁻⁴ m³/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Pipa bersama: elemen yang dimiliki sekaligus oleh Loop I dan Loop II.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap putaran: hitung ΔQ_I dan ΔQ_II; perbarui Q_pipa_bersama = Q + ΔQ_I − ΔQ_II (menurut orientasi Loop I).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam jaringan dua loop persegi, jika putaran 1 menghasilkan ΔQ_I = −0,008 m³/s dan ΔQ_II = +0,004 m³/s, pipa bersama yang searah Loop I dan berlawanan Loop II dikoreksi sebesar −0,008 − (+0,004) = −0,012 m³/s. Latihan: jika pipa bersama pada awalnya bernilai +0,010 m³/s, berapakah debit barunya beserta arah relatifnya? (jawaban: −0,002 m³/s, berbalik arah).</p>
  <h4>Batas Cakupan</h4><p>Perubahan arah aliran di pipa bersama adalah hal normal; jangan menghapus tanda minus karena tanda menunjukkan arah fisik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11B. Menjadi dasar validasi model perangkat lunak di Bab 17. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan ΔQ_I + ΔQ_II alih-alih menguranginya saat orientasi kedua loop sama-sama searah jarum jam.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Darcy–Weisbach vs persamaan empiris Hazen–Williams</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi fisika Darcy–Weisbach terhadap rumus praktis air kota Hazen–Williams.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih persamaan yang tepat dan memahami bahaya penggunaan Hazen–Williams di luar domain air bersih.</p>
  <h4>Poin bahasan</h4><p>Rumus SI Hazen–Williams h_f = 10,67·L·Q^1,852 / (C^1,852·D^4,87); keterbatasan hanya untuk air suhu sedang (5–25 °C) turbulen; keunggulan universal Darcy–Weisbach untuk segala fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>C koefisien kekasaran Hazen–Williams [-] (PVC ≈ 140–150, baja baru ≈ 120–130, besi tua ≈ 80–100).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Darcy–Weisbach untuk minyak, gas, air panas, atau perhitungan ilmiah presisi; gunakan Hazen–Williams hanya untuk studi cepat air minum suhu kamar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa air L = 500 m, D = 0,20 m, Q = 0,04 m³/s, Hazen–Williams dengan C = 120 memberi h_f = 10,67 × 500 × (0,04)^1,852 / (120^1,852 × 0,20^4,87) = 4,91 m. Latihan: hitung kenaikan h_f menurut Hazen–Williams bila pipa menua dari C = 130 menjadi C = 90 (jawaban: (130/90)^1,852 ≈ 1,98× lipat).</p>
  <h4>Batas Cakupan</h4><p>Hazen–Williams tidak memiliki konsistensi dimensional dan tidak mengandung viskositas ν; salah besar jika dipakai pada solar atau oli.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2C dan 11B. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Hazen–Williams untuk jaringan distribusi bahan bakar minyak atau sistem air panas 90 °C.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan minimum simpul dan verifikasi operasi hidran</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah distribusi tekanan jaringan masih memenuhi syarat keselamatan kebakaran dan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa tekanan statik/dinamik di simpul paling kritis berdasarkan elevasi dan rugi head.</p>
  <h4>Poin bahasan</h4><p>Pengurangan elevasi z_simpul dan rugi kumulatif dari head sumber; persyaratan tekanan sisa hidran/pelanggan; deteksi risiko tekanan negatif (vakum/kontaminasi balik).</p>
  <h4>Definisi &amp; notasi</h4><p>p_simpul/(ρg) = H_sumber − Σh_L − z_simpul [m]; batas minimum tipikal ≥ 14–20 m (1,4–2,0 bar) pada beban puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri jalur hidraulik terpendek dari tangki induk ke setiap simpul untuk menghitung HGL; konversikan (HGL − z) ke bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Reservoir pada elevasi 50 m menyuplai kota dengan rugi head jalur puncak 18 m ke simpul di elevasi 12 m; sisa head tekanan = 50 − 18 − 12 = 20 m (≈ 1,96 bar). Latihan: jika terjadi kebakaran di simpul elevasi 12 m yang menaikkan rugi menjadi 30 m, berapakah sisa tekanan? (jawaban: 8 m ≈ 0,78 bar, di bawah standar hidran).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kondisi puncak tanpa analisis kebocoran pipa atau lonjakan penutupan katup (water hammer).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11C dan 13A (HGL). Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek debit total di pintu keluar reservoir tanpa memastikan tekanan sisa di simpul terjauh atau tertinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Saluran Tertutup Non-Lingkaran dan Fluida Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani aliran penuh pada duktus persegi panjang, anulus, dan celah sempit serta memberikan pengantar batas penerapan untuk fluida non-Newtonian.</p>
  <details>
  <summary><h3>A. Aliran turbulen pada duktus persegi panjang (HVAC)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi gesek duktus udara dan saluran pendingin berpenampang segi empat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan diameter hidraulik D_h dan diameter ekivalen Huebscher pada sistem ventilasi.</p>
  <h4>Poin bahasan</h4><p>D_h = 4ab/[2(a+b)] = 2ab/(a+b); batas keabsahan rasio aspek a/b ≤ 4; perbandingan rugi duktus bundar vs persegi panjang berluas sama.</p>
  <h4>Definisi &amp; notasi</h4><p>a, b panjang sisi penampang dalam [m]; D_eq = 1,30·(ab)^0,625 / (a+b)^0,25 diameter ekivalen debit sama (Huebscher).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk duktus udara turbulen: hitung D_h = 2ab/(a+b), evaluasi Re = VD_h/ν dan ε/D_h, lalu hitung f dari Colebrook dan Δp = f(L/D_h)(ρV²/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Duktus baja galvanis 0,60 m × 0,30 m memiliki A = 0,18 m² dan D_h = 2(0,60)(0,30)/0,90 = 0,40 m. Bandingkan dengan pipa bulat berluas sama (D = 0,479 m): duktus persegi panjang memiliki keliling basah lebih besar sehingga rugi geseknya lebih tinggi. Latihan: hitung D_h untuk duktus bujur sangkar 0,50 m × 0,50 m (jawaban: 0,50 m).</p>
  <h4>Batas Cakupan</h4><p>Rasio aspek sangat pipih (a/b &gt; 8) menyebabkan korelasi D_h tunggal mulai menyimpang &gt; 10% pada sudut tajam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 4B. Rujukan: White &amp; Xue (2021), Bab 6, §6.6.</p>
  <h4>Kesalahan umum</h4><p>Mengira saluran persegi panjang dan saluran bundar dengan luas penampang sama memiliki kehilangan tekanan yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Aliran laminar pada penampang non-lingkaran: konstanta Poiseuille</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan koreksi wajib bagi konstanta f·Re di luar penampang bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai C = f·Re yang benar untuk persegi, persegi panjang, segitiga, dan pelat sejajar.</p>
  <h4>Poin bahasan</h4><p>Bujur sangkar (f·Re = 56,91); persegi panjang rasio 2:1 (62,19); rasio 4:1 (72,93); celah pelat sejajar (96,0); segitiga sama sisi (53,33).</p>
  <h4>Definisi &amp; notasi</h4><p>C_Po = f·Re_D_h konstanta geometri laminar [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>f = C_Po / Re_D_h. Jangan gunakan 64/Re_D_h secara membabi buta pada saluran laminar non-lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk oli mengalir laminar di antara dua pelat sejajar lebar dengan jarak celah h = 2 mm (D_h = 2h = 4 mm) pada Re_D_h = 500: f = 96 / 500 = 0,192 (50% lebih besar dari tebakan salah 64/500 = 0,128). Latihan: hitung f untuk duktus persegi (a/b = 1) laminar pada Re_D_h = 1.000 (jawaban: 0,0569).</p>
  <h4>Batas Cakupan</h4><p>Nilai C_Po hanya sah pada penampang konsentris dan aliran berkembang penuh tanpa gaya apung konveksi bebas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 3B. Rujukan: White &amp; Xue (2021), Bab 6, Tabel 6.4.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai konstanta 64 pada celah pelat sejajar atau penukar kalor pelat laminar.</p>
  </details>
  <details>
  <summary><h3>C. Aliran pada ruang anulus (konsentris dan eksentris)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan head pada jaket pendingin pipa-dalam-pipa dan sumur bor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi gesek anulus laminar dan turbulen beserta pengaruh eksentrisitas.</p>
  <h4>Poin bahasan</h4><p>D_h = D_o − D_i untuk celah anulus; koreksi laminar akibat efek kelengkungan dinding; peningkatan kapasitas aliran saat pipa dalam bergeser eksentris.</p>
  <h4>Definisi &amp; notasi</h4><p>D_o diameter dalam pipa luar [m]; D_i diameter luar pipa dalam [m]; r* = D_i/D_o rasio diameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk turbulen: D_h = D_o − D_i dengan Colebrook–White (galat tipikal &lt; 5%). Untuk laminar konsentris celah sempit (r* → 1): f·Re_D_h mendekati 96.</p>
  <h4>Contoh &amp; latihan</h4><p>Penukar kalor pipa ganda dengan D_o = 0,10 m dan D_i = 0,06 m memiliki A = π(0,10² − 0,06²)/4 = 5,027×10⁻³ m² dan D_h = 0,10 − 0,06 = 0,04 m. Latihan: hitung kecepatan V pada debit Q = 0,01 m³/s dan D_h bila D_o = 0,08 m, D_i = 0,05 m (jawaban: V = 3,26 m/s; D_h = 0,03 m).</p>
  <h4>Batas Cakupan</h4><p>Eksentrisitas penuh dapat meningkatkan debit hingga 2,5× pada beda tekanan yang sama di aliran laminar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 12B. Rujukan: White &amp; Xue (2021), Bab 6, §6.6.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung D_h anulus sebagai D_o + D_i atau menggunakan luas penuh pipa luar tanpa mengurangi pipa dalam.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar rugi gesek fluida non-Newtonian (Power-Law &amp; Bingham)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan batasan hukum Darcy–Weisbach saat viskositas tidak konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku pseudoplastik, dilatan, dan Bingham plastic dalam perpipaan industri.</p>
  <h4>Poin bahasan</h4><p>Persamaan hukum pangkat τ = K·γ̇ⁿ (n &lt; 1 pengenceran geser seperti cat/lumpur; n &gt; 1 penebalan geser); tegangan luluh τ_y pada fluida Bingham; konsep bilangan Reynolds Metzner–Reed.</p>
  <h4>Definisi &amp; notasi</h4><p>n indeks perilaku aliran [-]; K indeks konsistensi [Pa·sⁿ]; τ_y tegangan luluh [Pa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fluida power-law laminar: f = 64 / Re_MR, dengan Re_MR = ρV^(2−n)Dⁿ / [K·8^(n−1)·((3n+1)/(4n))ⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek konsistensi saat n = 1 dan K = μ: ((3+1)/4)^1 = 1 dan 8^0 = 1, sehingga Re_MR kembali persis menjadi ρVD/μ. Latihan: sebutkan contoh dua fluida pseudoplastik industri yang tidak bisa dihitung dengan μ tunggal (jawaban: lumpur pengeboran/drilling mud, cat emulsi, saus kental, atau bubur kertas).</p>
  <h4>Batas Cakupan</h4><p>Topik perpipaan fluida non-Newtonian mendalam (turbulen &amp; transisi polimer) memerlukan panduan reologi khusus di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B. Membatasi klaim bab agar tetap fokus pada fluida Newtonian. Rujukan: White &amp; Xue (2021), Bab 6, §1.7.</p>
  <h4>Kesalahan umum</h4><p>Memakai viskositas tunggal pada kecepatan geser acak untuk mendesain pompa lumpur kental.</p>
  </details>
  <details>
  <summary><h3>E. Aliran pipa berkerak lunak dan reduksi drag oleh polimer (efek Toms)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas dua fenomena berlawanan pada dinding pipa nyata di industri minyak dan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip pengurangan gesekan turbulen oleh aditif polimer rantai panjang.</p>
  <h4>Poin bahasan</h4><p>Efek Toms (drag reduction): penambahan ppm polimer rantai panjang meredam pusaran dekat dinding hingga menurunkan f turbulen sampai 30–70%; batasan degradasi mekanis di pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>DR% = (f_tanpa_DRA − f_dengan_DRA)/f_tanpa_DRA × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada perhitungan pipa dengan aditif DRA, gunakan faktor koreksi DR% dari uji lapangan atau pemasok bahan kimia; jangan mengubah ε fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa minyak mentah dengan kapasitas pompa terbatas, injeksi 20 ppm polimer DRA dapat memangkas rugi gesek hingga 40%, memungkinkan kenaikan debit sekitar ~29% pada Δp sama. Latihan: jika f awal 0,018 dan DR = 35%, hitung f efektif (jawaban: 0,0117).</p>
  <h4>Batas Cakupan</h4><p>Efek Toms hanya bekerja pada aliran turbulen; tidak menurunkan rugi gesek pada aliran laminar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A dan 12D. Menutup Bab 12 sebelum masuk ke visualisasi garis energi Bab 13. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira aditif polimer pengurang gesek juga efektif untuk aliran laminar yang sudah tidak berpusaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Garis Derajat Hidraulik (HGL) dan Garis Energi (EGL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan distribusi tekanan dan energi mekanik sepanjang jalur pipa untuk mendeteksi zona vakum, siphon, dan rugi lokal.</p>
  <details>
  <summary><h3>A. Definisi visual EGL dan HGL sepanjang pipa</h3></summary>
  <p><strong>Catatan:</strong> Memetakan penurunan bertahap energi total dan tekanan piezometrik dari hulu ke hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar profil EGL dan HGL yang akurat lengkap dengan lompatan pompa dan penurunan rugi minor.</p>
  <h4>Poin bahasan</h4><p>EGL = p/(ρg) + V²/(2g) + z; HGL = p/(ρg) + z; jarak vertikal EGL − HGL = V²/(2g); kemiringan EGL = −S_f.</p>
  <h4>Definisi &amp; notasi</h4><p>EGL garis energi (Energy Grade Line) [m]; HGL garis derajat hidraulik (Hydraulic Grade Line) [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari muka air reservoir (EGL = HGL = z_res); turunkan seketika pada fitting sebesar h_m; turunkan miring sepanjang pipa dengan kemiringan fV²/(2gD); naikkan vertikal pada pompa sebesar h_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah reservoir elevasi 20 m terhubung ke pipa horizontal pada elevasi 5 m. Jika kecepatan air V = 2,0 m/s (V²/2g = 0,204 m), K_in = 0,5 (h_m = 0,102 m), dan rugi gesek hingga titik X adalah 3,0 m, maka di titik X: EGL = 20 − 0,102 − 3,0 = 16,90 m, HGL = 16,90 − 0,204 = 16,69 m, dan tekanan terukur = 16,69 − 5,0 = 11,69 m kolom air (≈ 114,5 kPa). Latihan: berapa HGL di titik Y yang berjarak 50 m lebih jauh bila S_f = 0,04 m/m? (jawaban: 14,69 m).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan profil aliran seragam (α = 1,0); pada aliran laminar tinggi kecepatan digambar dengan αV²/(2g).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A dan 9A. Digunakan untuk analisis titik operasi Bab 14 dan kavitasi Bab 17. Rujukan: White &amp; Xue (2021), Bab 6, §3.7 dan §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menggambar HGL naik searah aliran tanpa adanya pompa atau kompresor.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi lonjakan dan penurunan HGL pada perubahan diameter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa HGL dapat naik secara alami di bagian hilir diffuser tanpa pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku EGL (selalu turun kecuali ada pompa) dan HGL (dapat naik saat kecepatan turun).</p>
  <h4>Poin bahasan</h4><p>Konversi energi kinetik menjadi tekanan statik pada ekspansi; penurunan mendadak HGL pada kontraksi (efek Bernoulli + rugi minor).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔHGL = (V₁² − V₂²)/(2g) − h_m [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>EGL selalu menurun sejauh h_m. HGL bergerak naik jika (V₁² − V₂²)/(2g) &gt; h_m pada ekspansi penampang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diffuser kerucut 8° dari D₁ = 0,05 m (V₁ = 4,0 m/s) ke D₂ = 0,10 m (V₂ = 1,0 m/s) dengan h_m = 0,069 m: perubahan EGL = −0,069 m, sedangkan perubahan HGL = (16 − 1)/19,62 − 0,069 = +0,696 m (tekanan statik naik!). Latihan: hitung perubahan HGL pada ekspansi tiba-tiba dengan data sama (h_m = 0,459 m) (jawaban: +0,306 m).</p>
  <h4>Batas Cakupan</h4><p>Perubahan diameter drastis tanpa diffuser hanya memulihkan sebagian kecil energi kinetik menjadi tekanan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7E, 8D, dan 13A. Rujukan: White &amp; Xue (2021), Bab 6, §3.7 dan §6.9.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan HGL pada diffuser melanggar hukum kedua termodinamika (padahal EGL tetap turun).</p>
  </details>
  <details>
  <summary><h3>C. Deteksi tekanan negatif (vakum) dan batas kavitasi pada puncak bukit</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi risiko air mendidih dingin dan pecahnya kolom cairan saat pipa melintasi bukit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah posisi fisik pipa melampaui HGL pada puncak lintasan atau siphon.</p>
  <h4>Poin bahasan</h4><p>Jika pipa berada di atas HGL (z &gt; HGL), tekanan pengukur menjadi negatif; risiko pelepasan udara terlarut dan kavitasi saat p_abs ≤ p_v.</p>
  <h4>Definisi &amp; notasi</h4><p>p_v tekanan uap jenuh fluida [Pa abs]; p_atm ≈ 101,3 kPa pada permukaan laut.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_abs = p_atm + ρg(HGL − z). Pastikan p_abs &gt; p_v dengan margin keselamatan minimal 2–3 m kolom air.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada puncak bukit z = 18 m, jika HGL lokal = 10 m, maka head tekanan pengukur = −8,0 m (vakum ≈ 78,3 kPa). Pada air 20 °C (p_v = 2,34 kPa), tekanan absolut tinggal 101,3 − 78,3 = 23,0 kPa (di atas p_v, tetapi udara terlarut mulai keluar). Jika z = 20 m, tekanan turun ke 3,4 kPa dan sangat rawan kavitasi. Latihan: tentukan batas elevasi puncak maksimum agar p_abs ≥ 25 kPa saat HGL = 10 m dan air 20 °C (jawaban: z ≤ 17,8 m).</p>
  <h4>Batas Cakupan</h4><p>Ketinggian lokasi di atas permukaan laut menurunkan p_atm sehingga batas aman tekanan negatif ikut turun.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13A. Terkait dengan analisis NPSH sisi hisap pada Bab 14. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa debit keluar tanpa menggambar elevasi puncak pipa terhadap HGL.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan siphon dan pelepasan gas di titik puncak</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan HGL pada pipa siphon yang mengalirkan air melewati tanggul tanpa pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung debit maksimum siphon sebelum terjadi kavitasi atau putusnya aliran.</p>
  <h4>Poin bahasan</h4><p>Mekanisme tekanan diferensial penggerak z₁ − z₂; syarat tekanan minimum di puncak siphon; kebutuhan katup buang udara (air release valve).</p>
  <h4>Definisi &amp; notasi</h4><p>z_crest elevasi puncak siphon [m]; L_up panjang pipa naik dari tangki hulu ke puncak [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Q dari beda elevasi z₁ − z₂ dan total hambatan; lalu cek head tekanan di puncak: p_crest/(ρg) = z₁ − h_L(hulu→puncak) − V²/(2g) − z_crest.</p>
  <h4>Contoh &amp; latihan</h4><p>Siphon melewati tanggul 4 m di atas tangki hulu dengan rugi hulu→puncak = 1,8 m dan V²/2g = 0,4 m menghasilkan head tekanan puncak −6,2 m (aman untuk air dingin pada permukaan laut bila pipa kedap udara). Latihan: apa yang terjadi bila ada kebocoran kecil udara pada sambungan di puncak siphon? (jawaban: udara tersedot masuk karena vakum, menghentikan siphon).</p>
  <h4>Batas Cakupan</h4><p>Siphon tidak bekerja stabil dalam jangka panjang bila air mengandung banyak gas terlarut tanpa sistem vakum berkala.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13C. Rujukan: White &amp; Xue (2021), Bab 6, §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketinggian maksimum siphon air mencapai 10,3 m tanpa mengurangi rugi gesek, tinggi kecepatan, dan tekanan uap.</p>
  </details>
  <details>
  <summary><h3>E. Representasi grafis pompa dan turbin pada diagram EGL/HGL</h3></summary>
  <p><strong>Catatan:</strong> Memetakan titik lonjakan energi mekanik akibat mesin fluida sepanjang jalur transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung head pompa dan daya yang dibutuhkan berdasarkan profil elevasi dan tekanan target.</p>
  <h4>Poin bahasan</h4><p>Lonjakan vertikal h_p di sisi tekan pompa; evaluasi tekanan hisap terendah tepat di mulut inlet pompa (suction flange); penurunan tajam h_t pada turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>h_p head pompa [m]; h_t head turbin [m]; NPSHA head hisap positif bersih tersedia [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>HGL_inlet = z_res,hulu − h_L,hisap − V_hisap²/(2g). HGL_outlet = HGL_inlet + h_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa menyedot air dari tangki pada elevasi 0 m ke tangki atas elevasi 35 m dengan rugi hisap 1,5 m dan rugi tekan 8,5 m: head pompa yang dibutuhkan h_p = 35 + 1,5 + 8,5 = 45,0 m. Tepat sebelum pompa, HGL = −1,5 m − V²/2g; tepat sesudahnya, HGL = 43,5 m − V²/2g. Latihan: bila elevasi tangki atas diubah menjadi 25 m dengan rugi sama, berapakah h_p baru? (jawaban: 35,0 m).</p>
  <h4>Batas Cakupan</h4><p>Kinerja pompa berubah mengikuti kurva H–Q saat debit berubah; diagram EGL hanya potret pada satu debit operasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A dan 13A. Penghubung langsung ke Bab 14 (Kurva Sistem). Rujukan: White &amp; Xue (2021), Bab 6, §6.10 dan §11.2.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan pompa terlalu jauh atau tinggi dari tangki sumber sehingga rugi hisap membuat HGL inlet jatuh terlalu negatif dan memicu kavitasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kurva Sistem Pipa dan Titik Operasi Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan persamaan kehilangan head pipa dengan kurva karakteristik pompa untuk menemukan debit kerja aktual, efisiensi, dan batas kavitasi.</p>
  <details>
  <summary><h3>A. Konstruksi kurva sistem H_sys(Q) = H_stat + K_sys·Q²</h3></summary>
  <p><strong>Catatan:</strong> Meringkas seluruh sifat elevasi, tekanan tangki, dan rugi pipa menjadi satu kurva parabolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun persamaan dan tabel kurva sistem dari data instalasi perpipaan nyata.</p>
  <h4>Poin bahasan</h4><p>Pemisahan head statik (elevasi + beda tekanan permukaan tangki) dan head dinamik/gesek (berbanding lurus Q²); perubahan bentuk kurva bila f berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>H_stat = (z₂ − z₁) + (p₂ − p₁)/(ρg) [m]; K_sys = ΣR_i koefisien hambatan total [s²/m⁵].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi H_sys pada 5–6 titik debit dari Q = 0 hingga 1,3×Q_desain untuk memplot kurva sistem yang akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem transfer air dengan H_stat = 15,0 m dan K_sys = 5.000 s²/m⁵ memberi kurva: Q = 0 → 15,0 m; Q = 0,02 → 17,0 m; Q = 0,04 → 23,0 m; Q = 0,06 → 33,0 m. Latihan: hitung H_sys pada Q = 0,05 m³/s (jawaban: 27,5 m).</p>
  <h4>Batas Cakupan</h4><p>Jika tangki hulu dan hilir keduanya terbuka ke atmosfer pada elevasi sama, H_stat = 0 dan kurva berangkat dari titik asal (0, 0).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A dan 13E. Digunakan untuk menentukan titik operasi di 14B. Rujukan: White &amp; Xue (2021), Bab 6, §11.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh head pompa akan menjadi nol saat debit dikecilkan ke nol (mengabaikan head statik).</p>
  </details>
  <details>
  <summary><h3>B. Perpotongan kurva pompa dan kurva sistem (titik operasi)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan debit aktual yang akan mengalir secara alami ketika pompa dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung titik potong aljabar maupun grafis antara kurva pompa H_p(Q) dan kurva sistem H_sys(Q).</p>
  <h4>Poin bahasan</h4><p>Pendekatan kuadratik kurva pompa H_p(Q) = H₀ − a·Q²; penyelesaian keseimbangan H_p = H_sys; perbandingan terhadap titik efisiensi terbaik (BEP).</p>
  <h4>Definisi &amp; notasi</h4><p>H₀ shutoff head pompa [m]; a koefisien penurunan kurva pompa [s²/m⁵]; BEP (Best Efficiency Point).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan H₀ − a·Q² = H_stat + K_sys·Q² → Q_op = √[ (H₀ − H_stat) / (a + K_sys) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa dengan H_p = 40 − 8.000·Q² dihubungkan ke sistem H_sys = 15 + 5.000·Q². Titik operasi: Q_op = √[(40 − 15)/(8.000 + 5.000)] = √(25/13.000) = 0,0439 m³/s, dengan H_op = 15 + 5.000(0,0439)² = 24,6 m. Latihan: bila katup sebagian ditutup sehingga K_sys naik menjadi 12.000, hitung Q_op dan H_op baru (jawaban: 0,0354 m³/s; 30,0 m).</p>
  <h4>Batas Cakupan</h4><p>Untuk akurasi penuh di luar rentang kerja tengah, gunakan polinomial pabrikan orde 2 atau 3 serta perbarui f pada setiap debit.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A. Menjadi dasar analisis efisiensi energi di 14D dan Bab 15. Rujukan: White &amp; Xue (2021), Bab 6, §11.2.</p>
  <h4>Kesalahan umum</h4><p>Membeli pompa hanya dari satu angka 'head maksimum' dan 'debit maksimum' di brosur (keduanya tidak pernah terjadi bersamaan).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh rugi gesek terhadap NPSHA (Net Positive Suction Head Available)</h3></summary>
  <p><strong>Catatan:</strong> Menautkan perhitungan kehilangan head sisi hisap langsung dengan batas keselamatan kavitasi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung NPSHA dan membandingkannya dengan NPSHR pabrikan.</p>
  <h4>Poin bahasan</h4><p>Definisi NPSHA = p_atm/(ρg) + z_s − h_L,hisap − p_v/(ρg); dampak katup atau saringan (strainer) tersumbat di pipa hisap; margin minimum aman.</p>
  <h4>Definisi &amp; notasi</h4><p>z_s elevasi muka cairan terhadap garis tengah pompa (positif jika di atas, negatif jika di bawah) [m]; NPSHR syarat pabrikan [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung h_L,hisap secara ketat termasuk K_in, siku, strainer, dan katup hisap. Syarat aman: NPSHA ≥ NPSHR + 0,5 hingga 1,5 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa menyedot air 20 °C (p_v/ρg = 0,24 m; p_atm/ρg = 10,33 m) dengan muka air 2,0 m di bawah pompa (z_s = −2,0 m) dan rugi pipa hisap h_L,s = 1,8 m. Maka NPSHA = 10,33 − 2,0 − 1,8 − 0,24 = 6,29 m. Jika NPSHR pompa adalah 4,0 m, sistem aman (margin 2,29 m). Latihan: hitung NPSHA jika air bersuhu 60 °C (p_v/ρg = 2,03 m) (jawaban: 4,50 m, margin menipis!).</p>
  <h4>Batas Cakupan</h4><p>Jangan memasang katup throttling di sisi hisap pompa untuk mengatur debit karena akan langsung menggerus NPSHA.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13C dan 14B. Rujukan: White &amp; Xue (2021), Bab 6, §11.2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi tekanan strainer kotor di pipa hisap saat memverifikasi NPSHA.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan debit: throttling katup vs variable frequency drive (VFD)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemborosan energi akibat mencekik kurva sistem melawan menggeser kurva pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan daya tahunan penggunaan VFD dibanding throttling katup.</p>
  <h4>Poin bahasan</h4><p>Throttling menambah K_sys sehingga head naik dan membuang daya; VFD menurunkan putaran N mengikuti hukum afinitas (Q ∝ N, H ∝ N², P ∝ N³).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_hemat daya listrik yang dihemat [kW].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem gesekan dominan (H_stat = 0), menurunkan debit ke 70% via VFD menurunkan daya ideal menjadi (0,7)³ = 34,3%! Pada sistem ber-head statik tinggi, penghematan lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem tanpa head statik butuh Q = 0,04 m³/s dengan H = 20 m (daya hidraulik 7,83 kW). Jika debit diturunkan ke 0,03 m³/s (75%) dengan VFD, head sistem turun ke 20 × 0,75² = 11,25 m dan daya hidraulik turun menjadi 3,30 kW (hemat 58%). Jika memakai throttling, kurva pompa justru naik di atas 20 m! Latihan: hitung perbandingan daya VFD saat debit turun ke 80% pada sistem gesekan murni (jawaban: 51,2% dari daya semula).</p>
  <h4>Batas Cakupan</h4><p>VFD memiliki rugi internal inverter ~3–5% dan efisiensi motor turun sedikit pada kecepatan sangat rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14B dan 2D. Berhubungan langsung dengan evaluasi biaya siklus hidup Bab 15. Rujukan: White &amp; Xue (2021), Bab 6, §11.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi penghematan kubik N³ pada sistem yang didominasi head statik elevasi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pompa seri dan pompa paralel pada sistem perpipaan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi interaksi dua pompa identik terhadap satu kurva sistem ber-head gesek tinggi vs rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi pompa seri atau paralel sesuai kemiringan kurva sistem.</p>
  <h4>Poin bahasan</h4><p>Pompa seri menjumlahkan H pada Q sama (cocok untuk kurva sistem curam/gesekan tinggi); pompa paralel menjumlahkan Q pada H sama (cocok untuk kurva sistem datar/statik dominan).</p>
  <h4>Definisi &amp; notasi</h4><p>H_seri(Q) = 2·H_p(Q); Q_par(H) = 2·Q_p(H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva gabungan 2 pompa, potongkan dengan kurva sistem H_sys, dan perhatikan bahwa 2 pompa paralel tidak pernah tepat menggandakan debit jika ada rugi gesek pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila dua pompa paralel identik dipasang pada sistem gesekan murni yang curam, debit total hanya naik sekitar 20–40% (bukan 100%), karena rugi gesek naik kuadratik menahan laju alir. Latihan: mengapa pompa seri lebih tepat untuk pipa transmisi gunung yang sangat panjang? (jawaban: karena sistem membutuhkan head tinggi pada debit moderat).</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa titik operasi saat hanya satu pompa yang menyala (risiko run-out/kavitasi akibat debit melonjak melampaui BEP).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A–14B. Rujukan: White &amp; Xue (2021), Bab 6, §11.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua pompa paralel identik akan otomatis menghasilkan debit 2× lipat pada jaringan pipa eksisting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemilihan Diameter Optimal dan Analisis Biaya Siklus Hidup</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan hukum D⁻⁵ dari Darcy–Weisbach dengan biaya investasi pipa dan biaya listrik pompa selama umur layanan instalasi.</p>
  <details>
  <summary><h3>A. Trade-off fundamental biaya modal (CAPEX) versus biaya energi (OPEX)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva U biaya total tahunan terhadap diameter pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi biaya total siklus hidup (LCC) sistem perpipaan sebagai fungsi diameter D.</p>
  <h4>Poin bahasan</h4><p>CAPEX naik mendekati ~D¹'² hingga D¹'⁵ (harga material, galian, fitting); OPEX listrik pompa turun tajam ~D⁻⁵; adanya diameter ekonomis optimum D_opt.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total(D) = C_cap,tahunan(D) + C_energi,tahunan(D) [mata uang/tahun].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi C_total pada seluruh deretan diameter pipa komersial standar (DN50, DN80, DN100, DN150, ...) untuk memilih nilai minimum diskret.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air 0,05 m³/s beroperasi 24 jam/hari (8.760 jam/tahun), menaikkan ukuran pipa dari DN100 (V = 6,37 m/s, terlalu tinggi!) ke DN150 (V = 2,83 m/s) dan DN200 (V = 1,59 m/s) memangkas biaya listrik hingga lebih dari 80% per tahun dan cepat melunasi selisih harga pipa. Latihan: mengapa kecepatan 6,37 m/s pada air juga ditolak secara mekanis? (jawaban: memicu erosi dinding, kebisingan tinggi, dan lonjakan water hammer).</p>
  <h4>Batas Cakupan</h4><p>Analisis harus menyertakan nilai waktu uang (faktor anuitas/CRF) agar perbandingan CAPEX dan OPEX sebanding.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2C dan 2D. Memakai konsep daya pompa dari Bab 14. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter pipa terkecil hanya demi menekan anggaran pembelian awal proyek tanpa menghitung tagihan listrik tahunan.</p>
  </details>
  <details>
  <summary><h3>B. Batas kecepatan ekonomis dan batas teknis lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat ukuran pipa sebelum melakukan optimasi biaya penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi hasil diameter optimal terhadap batas erosi, kebisingan, dan sedimentasi.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal air bersih: pipa hisap pompa 0,6–1,5 m/s; pipa tekan 1,5–3,0 m/s; pipa induk gravitasi 0,8–2,0 m/s; batas minimum pengendapan lumpur ≥ 0,6 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>V_min batas anti-endapan [m/s]; V_max batas anti-erosi/bising [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung D_min = √(4Q / (π·V_max)) dan D_max = √(4Q / (π·V_min)); pilih ukuran pipa nominal standar di dalam jendela ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk debit air tekan Q = 0,04 m³/s dengan target 1,5 ≤ V ≤ 2,5 m/s: D berada di rentang 0,143 m hingga 0,184 m → pipa standar DN150 (ID ≈ 0,154 m, V = 2,15 m/s) menjadi kandidat ideal. Latihan: tentukan rentang D untuk pipa hisap Q = 0,04 m³/s dengan 0,8 ≤ V ≤ 1,4 m/s (jawaban: 0,191 m hingga 0,252 m).</p>
  <h4>Batas Cakupan</h4><p>Batas kecepatan tidak menggantikan perhitungan NPSHA dan optimasi ekonomi penuh pada proyek skala besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15A. Rujukan: White &amp; Xue (2021), Bab 6, §6.5; Crane Co. TP-410 (2022), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pipa hisap dan pipa tekan dengan kecepatan identik 3,0 m/s yang rawan menyebabkan kavitasi di pompa.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan analitik diameter ekonomis (metode Lagrange/turunan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus estimasi awal diameter optimum dengan meminimalkan C_total terhadap D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung D_opt analitik untuk biaya pipa linier-pangkat dan biaya energi listrik.</p>
  <h4>Poin bahasan</h4><p>Model C_pipe = c₁·L·D^m dan C_pump = c₂·f·L·Q³ / D⁵; turunan dC_total/dD = 0 menghasilkan D_opt ∝ Q^(3/(m+5)).</p>
  <h4>Definisi &amp; notasi</h4><p>m eksponen biaya pipa (tipikal 1,0–1,5); CRF faktor pemulihan modal tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari dC_tot/dD = 0: D_opt = [ 5·c₂·f·Q³ / (m·c₁) ]^(1/(m+5)). Untuk m = 1, D_opt ∝ Q^0,5 (aturan kecepatan konstan kasar!).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika m = 1,0 dan biaya energi per kWh meningkat dua kali lipat (c₂ naik 2×), maka D_opt naik sebesar 2^(1/6) = 1,122× (+12,2%). Ini menjelaskan mengapa tarif listrik mahal menggeser desain ke pipa yang lebih besar. Latihan: jika Q naik 2× pada m = 1, berapa kenaikan proporsional D_opt? (jawaban: √2 ≈ 1,414×).</p>
  <h4>Batas Cakupan</h4><p>Rumus analitik menghasilkan diameter pecahan kontinu; selalu bulatkan ke dua ukuran pipa standar terdekat lalu bandingkan LCC-nya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15A. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembulatan ke ukuran jadwal pipa (Schedule 40/80 atau PN) yang benar-benar tersedia di pasar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh jam operasi (duty cycle) dan tarif listrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ukuran pipa optimal untuk sistem pemadam kebakaran (jarang menyala) versus chiller 24 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan pemilihan D berdasarkan jam kerja tahunan dan proyeksi kenaikan tarif energi.</p>
  <h4>Poin bahasan</h4><p>Sistem pompa cadangan/kebakaran (duty cycle rendah → CAPEX dominan, D lebih kecil boleh); sistem air pendingin kontinu (duty cycle 8.760 jam/tahun → OPEX dominan, D lebih besar lebih hemat).</p>
  <h4>Definisi &amp; notasi</h4><p>t_op jam operasi per tahun [jam/tahun]; tarif listrik c_e [mata uang/kWh].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai energi tahunan: E_thn = [ρgQ(h_f+h_m) / (η_p·η_m)] × t_op / 1000 × c_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah jalur pompa berjalan 100 jam/tahun (sistem darurat) membayar energi hanya 1,1% dari jalur identik yang beroperasi 8.760 jam/tahun (industri proses). Latihan: jika tarif listrik Rp1.500/kWh dan daya pompa untuk rugi gesek = 10 kW, hitung selisih biaya tahunan antara t_op = 200 jam vs 6.000 jam (jawaban: Rp3 juta vs Rp90 juta per tahun).</p>
  <h4>Batas Cakupan</h4><p>Skenario proyeksi tarif listrik dan suku bunga diskonto harus diuji dalam analisis sensitivitas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15A dan 14D. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kriteria kecepatan ekonomis pipa fire-fighting dengan pipa air pendingin pabrik 24/7.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan matriks keputusan pemilihan diameter pipa</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist praktis untuk menyelesaikan persoalan pemilihan D di proyek nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan aspek hidraulik, mekanis, ekonomi, dan ekspansi masa depan dalam satu tabel keputusan.</p>
  <h4>Poin bahasan</h4><p>Langkah: (1) cek debit puncak &amp; masa depan; (2) saring lewat V_min/V_max; (3) hitung h_L, NPSHA, daya; (4) evaluasi LCC 10–20 tahun; (5) cek ketersediaan stok &amp; fitting.</p>
  <h4>Definisi &amp; notasi</h4><p>NPV/LCC nilai sekarang total biaya siklus hidup selama n tahun umur proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perhitungan tabel komparatif minimal 3 kandidat ukuran DN berurutan (misal DN100, DN150, DN200).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada evaluasi tiga ukuran pipa DN100/DN150/DN200, DN150 sering kali menjadi pemenang saat mempertimbangkan kombinasi harga, ruang rak pipa, dan biaya listrik 15 tahun. Latihan: sebutkan dua alasan non-energi untuk menaikkan pipa satu tingkat di atas D_opt murni (jawaban: antisipasi ekspansi debit masa depan dan penurunan margin kerak/penuaan pipa).</p>
  <h4>Batas Cakupan</h4><p>Optimasi tidak mencakup analisis tegangan termal, penyangga pipa, atau biaya lahan penggalian khusus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15A–15D. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan diameter terlalu ketat tanpa mempertimbangkan kemungkinan penambahan cabang di masa mendatang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ketidakpastian, Propagasi Galat, dan Pengukuran Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali insinyur kemampuan menilai seberapa besar selisih yang wajar antara perhitungan teoretis Darcy–Weisbach dan pembacaan manometer lapangan.</p>
  <details>
  <summary><h3>A. Sumber utama ketidakpastian dalam prediksi kehilangan head</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan sumber galat dari sifat fluida, geometri dalam, kekasaran, dan korelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketidakpastian acak instrumen dan bias sistematis asumsi model.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian ε (±25–50% pada pipa tua); toleransi manufaktur ID pipa (±1–3% → efek ±5–15% pada h_f); galat korelasi Colebrook (±5–10%); galat baca suhu/viskositas.</p>
  <h4>Definisi &amp; notasi</h4><p>u_x ketidakpastian relatif variabel x [-]; u_c ketidakpastian gabungan RSS (Root-Sum-Square).</p>
  <h4>Rumus &amp; prosedur</h4><p>u_c(h_f)/h_f = √[ (u_f/f)² + (u_L/L)² + (2·u_Q/Q)² + (5·u_D/D)² ].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika u_f/f = 7%, u_Q/Q = 2%, u_L/L = 1%, dan u_D/D = 1,5%, maka u_c(h_f)/h_f = √(0,07² + 0,04² + 0,01² + 0,075²) = √0,0122 = 11,1%. Suku diameter 5·u_D/D ternyata menjadi kontributor terbesar! Latihan: hitung u_c(h_f)/h_f jika u_D/D ditekan menjadi 0,5% (jawaban: ≈ 8,5%).</p>
  <h4>Batas Cakupan</h4><p>Rumus RSS mengasumsikan sumber ketidakpastian tidak saling berkorelasi (independen).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2C dan 5E. Dasar evaluasi margin keselamatan Bab 17. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan alat ukur tekanan padahal selisih 10% berasal dari ketidakpastian diameter dalam aktual pipa berjadwal.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan diameter nominal (NPS/DN) vs diameter dalam aktual (ID)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan besarnya bias sistematis akibat salah memakai angka ukuran pipa dari gambar denah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat kehilangan head bila diameter nominal dipakai menggantikan ID aktual Schedule 40/80.</p>
  <h4>Poin bahasan</h4><p>Perbedaan signifikan pada pipa kecil (misal baja NPS 2 inci Sch 40 memiliki ID 52,5 mm, bukan 50,8 mm; Sch 80 ID 49,3 mm); efek pangkat lima D⁻⁵.</p>
  <h4>Definisi &amp; notasi</h4><p>ID diameter dalam aktual [mm]; OD diameter luar standar [mm]; t tebal dinding [mm]; ID = OD − 2t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa tabel dimensi pipa (ASME B36.10M untuk baja, SDR untuk HDPE/PVC) sebelum menghitung luas A, kecepatan V, dan h_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa baja NPS 2 inci Sch 80 (ID = 49,3 mm) dibanding angka keliru 50,8 mm, rasio rugi gesek adalah (50,8/49,3)⁵ = 1,162 (salah hitung 16,2% lebih rendah!). Latihan: hitung rasio perubahan h_f jika ID pipa HDPE SDR11 lebih kecil 4% dari DN-nya (jawaban: (1/0,96)⁵ = 1,226× atau +22,6%).</p>
  <h4>Batas Cakupan</h4><p>Untuk pipa baja ≥ NPS 14 inci, angka NPS mendekati OD, bukan ID.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 16A dan 1C. Rujukan: Crane Co. TP-410 (2022), Lampiran B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 4 inci (101,6 mm) langsung ke rumus untuk semua jadwal pipa tanpa memeriksa tebal dinding.</p>
  </details>
  <details>
  <summary><h3>C. Metode pengukuran Δp dan laju alir untuk kalibrasi pipa eksisting</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menurunkan nilai kekasaran efektif ε_eff langsung dari data uji lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur pengujian tekanan diferensial dan debit untuk memverifikasi kondisi pipa tua.</p>
  <h4>Poin bahasan</h4><p>Pemasangan manometer diferensial pada dua titik tekan lurus; pencatatan suhu fluida dan debit simultan; pemecahan balik f_exp dan ε_eff dari persamaan Darcy–Weisbach.</p>
  <h4>Definisi &amp; notasi</h4><p>f_exp = 2gDh_f,ukur / (LV²) faktor gesekan eksperimen lapangan [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur Q, Δp, z₁−z₂, dan T; 2) Hitung h_f = Δp/(ρg) + (z₁−z₂); 3) Hitung f_exp; 4) Substitusi ke Colebrook untuk menemukan ε/D aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji pipa air D = 0,20 m, L = 100 m, V = 2,0 m/s, terbaca h_f = 2,55 m → f_exp = 2 × 9,81 × 0,20 × 2,55 / (100 × 4) = 0,0250. Nilai ini jauh di atas pipa baja baru (f ≈ 0,015), menandakan adanya kerak/penyumbatan signifikan. Latihan: bila h_f terukur 1,60 m pada kondisi sama, hitung f_exp (jawaban: 0,0157).</p>
  <h4>Batas Cakupan</h4><p>Pastikan tidak ada kantong udara di selang manometer dan katup isolasi terbuka penuh selama pengujian.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B dan 16A. Digunakan untuk studi rehabilitasi pipa di Bab 17. Rujukan: White &amp; Xue (2021), Bab 6, §6.5.</p>
  <h4>Kesalahan umum</h4><p>Menguji satu segmen yang berisi belokan dan katup sebagian terbuka lalu seluruh rugi diklaim sebagai kekasaran dinding ε.</p>
  </details>
  <details>
  <summary><h3>D. Menetapkan margin desain (design factor) yang rasional</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan keselamatan terpenuhinya debit puncak tanpa membuat pompa kebesaran (oversized).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin keamanan pada rugi head dan mencegah akumulasi faktor pengaman berlapis.</p>
  <h4>Poin bahasan</h4><p>Bahaya stacking safety factor (menambah +20% pada Q, +20% pada h_L, +20% pada H_p); dampak pompa oversized yang selalu bekerja di luar BEP dengan katup tercekik.</p>
  <h4>Definisi &amp; notasi</h4><p>SF faktor keamanan desain (tipikal 1,05–1,15 pada h_f, bukan 1,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip evaluasi skenario: hitung Kasus Nominal (pipa baru, Q desain) dan Kasus Terburuk (pipa tua, Q puncak) untuk memverifikasi motor tidak overload pada kedua kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika engineer menaikkan estimasi f +20%, rugi minor +20%, dan head pompa +20%, head desain membengkak jauh melampaui sistem nyata sehingga pompa lari ke kanan kurva (run-out) dan membebani arus motor. Latihan: mengapa pompa harus dicek pada kondisi pipa baru (rugi rendah) selain pipa tua? (jawaban: karena saat rugi rendah debit melonjak, berisiko kavitasi dan motor overload).</p>
  <h4>Batas Cakupan</h4><p>Aturan margin khusus untuk sistem pemadam kebakaran atau nuklir wajib mengikuti kode resmi (NFPA, ASME).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 16A dan 14B. Rujukan: Crane Co. TP-410 (2022), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk faktor pengaman di setiap langkah perhitungan sehingga total kapasitas terbuang lebih dari 40%.</p>
  </details>
  <details>
  <summary><h3>E. Validasi silang hasil perhitungan perangkat lunak terhadap hitungan tangan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sindrom 'garbage in, garbage out' saat menggunakan EPANET, AFT Fathom, atau Pipe-Flo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemeriksaan kewajaran (sanity check) output simulasi perpipaan.</p>
  <h4>Poin bahasan</h4><p>Verifikasi cepat: cek rentang kecepatan (0,5–3 m/s), rentang f (0,012–0,040 untuk turbulen), keseimbangan massa ΣQ_in = ΣQ_out, dan satu segmen hitung manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi sanity check f turbulen pipa komersial: tipikal 0,010–0,050.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil segmen dengan rugi head terbesar dari output simulasi, hitung ulang V, Re, f, dan h_f dengan kalkulator tangan; galat harus &lt; 2%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika simulasi melaporkan f = 0,0002 atau h_f = 500 m untuk pipa air 100 m berkecepatan 1 m/s, dapat dipastikan ada salah input satuan mm vs m pada kekasaran ε atau diameter D. Latihan: cek kewajaran V = 12 m/s pada pipa air gedung DN100 (jawaban: tidak wajar/terlalu tinggi; cek ulang satuan debit L/s vs m³/jam).</p>
  <h4>Batas Cakupan</h4><p>Simulasi komputer tidak dapat mendeteksi kesalahan konseptual topologi (seperti katup tertukar tertutup atau elevasi terbalik tanda).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1E dan 11C. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil tabel simulasi perangkat lunak langsung ke laporan pembelian pompa tanpa satu pun uji kewajaran manual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu Instalasi Perpipaan Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesis seluruh konsep Buku 08 dalam tiga kasus rekayasa nyata: transfer air baku, manifold pendingin paralel, dan audit jaringan eksisting.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Sistem pompa transfer air baku antar-reservoir</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan siklus perhitungan penuh dari data elevasi, pipa, fitting, hingga verifikasi NPSHA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perhitungan lengkap Tipe I untuk satu jalur pompa industri dari tangki bawah ke tangki atas.</p>
  <h4>Poin bahasan</h4><p>Input: Q = 0,04 m³/s, L = 180 m, D_ID = 0,154 m (DN150 Sch 40), ε = 0,045 mm, H_stat = 22 m, ΣK_L = 5,5 (masuk, 4 siku, check valve, gate valve, keluar).</p>
  <h4>Definisi &amp; notasi</h4><p>Air 20 °C: ρ = 998 kg/m³, ν = 1,004×10⁻⁶ m²/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) V = 4Q/(πD²); 2) Re_D dan ε/D; 3) f via Colebrook–White; 4) h_f, h_m, dan H_p = H_stat + h_f + h_m; 5) Daya poros P = ρgQh_p/η_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil verifikasi: V = 2,15 m/s; Re_D = 329.400; ε/D = 0,000292; f = 0,0168; h_f = 0,0168×(180/0,154)×(2,147²/19,62) = 4,61 m; h_m = 5,5×0,235 = 1,29 m; H_p = 22 + 4,61 + 1,29 = 27,90 m. Daya poros pada η_p = 0,75 adalah 14,57 kW. Latihan: hitung ulang H_p jika pipa menua sehingga ε naik menjadi 0,45 mm (f = 0,0264) (jawaban: h_f ≈ 7,25 m; H_p ≈ 30,55 m).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan lonjakan tekanan transien saat pompa trip (water hammer).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1–5, 7–8, dan 14. Rujukan: White &amp; Xue (2021), Bab 6, §6.10; Crane Co. TP-410 (2022), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung pipa lurus dan melupakan rugi katup cek (swing check valve) yang bisa mencapai K_L = 2,0.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Distribusi paralel penukar kalor (chiller manifold)</h3></summary>
  <p><strong>Catatan:</strong> Menangani tiga cabang paralel dengan beban kalor berbeda dan kebutuhan katup penyeimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung distribusi debit alami dan setting katup balancing agar target aliran tiap chiller tercapai.</p>
  <h4>Poin bahasan</h4><p>Cabang 1 pendek (h_L rendah), Cabang 2 sedang, Cabang 3 terjauh (h_L tertinggi); desain indeks sirkuit (index circuit) sebagai acuan head pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Sirkuit indeks: jalur hidraulik dengan kehilangan head paling tinggi pada debit desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan head pompa dari sirkuit indeks (Cabang 3); hitung Δh_bal = h_L,3 − h_L,1 dan h_L,3 − h_L,2 untuk mengatur katup balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada debit desain, rugi pipa utama = 5,0 m dan masing-masing cabang chiller (beserta coil) adalah 3,0 m (dekat), 4,5 m (tengah), dan 6,2 m (jauh): head pompa minimum = 5,0 + 6,2 = 11,2 m. Katup balancing mencekik 3,2 m di Cabang 1 dan 1,7 m di Cabang 2. Latihan: apa yang terjadi pada sistem jika seluruh katup balancing diganti ke desain reverse-return? (jawaban: panjang jalur tiap cabang menjadi hampir setara sehingga lebih seimbang secara alami).</p>
  <h4>Batas Cakupan</h4><p>Model tunak tidak menangkap dinamika buka-tutup katup dua arah otomatis selama perubahan beban harian.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8A dan 10D. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan rugi seluruh cabang paralel (3,0 + 4,5 + 6,2) untuk menentukan head pompa (seharusnya hanya sirkuit indeks 6,2 m).</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Audit kehilangan tekanan pipa tua berkerak</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah lapangan saat debit pompa aktual turun 25% dari spesifikasi commissioning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyebab penurunan debit antara kerak pipa, katup tertutup sebagian, atau impeler aus.</p>
  <h4>Poin bahasan</h4><p>Langkah forensik: uji tekanan tutup (shutoff head) untuk cek impeler pompa; uji Δp segmen pipa lurus untuk hitung f_exp; cek posisi fisik seluruh katup isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio degradasi f_exp / f_baru [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva pompa aktual terhadap kurva pabrik; lalu hitung ε_eff dari segmen pipa lurus bebas fitting.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah jalur pipa air tua D = 0,20 m mengalami kenaikan rugi gesek dari 1,6 m/100 m (baru) menjadi 3,4 m/100 m pada debit sama. Pengujian shutoff head pompa normal, sehingga akar masalah terkonfirmasi pada kerak/endapan internal pipa, bukan kerusakan pompa. Latihan: bandingkan biaya pembersihan pipa (pigging) vs penambahan pompa booster baru (jawaban: pigging jauh lebih hemat energi dalam jangka panjang karena menurunkan rugi kembali).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ketebalan dinding ultrasonik tetap wajib sebelum melakukan pigging mekanis pada pipa tua berkarat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4E, 9E, dan 16C. Rujukan: Colebrook (1939), hlm. 133–156, hlm. 153–154.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti pompa dengan daya lebih besar sebelum menyelidiki apakah ada saringan tersumbat atau kerak di pipa.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan singkat pemulihan tekanan dan rugi sistem tertutup (closed loop)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sirkuit tertutup air pendingin (tanpa H_stat) dari sirkuit terbuka antar-reservoir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung head pompa sirkulasi murni untuk melawan rugi gesek pipa tanpa suku elevasi.</p>
  <h4>Poin bahasan</h4><p>Pada loop tertutup penuh, perubahan elevasi +z saat naik saling menghapuskan dengan −z saat turun sehingga H_stat = 0; peran tangki ekspansi (expansion tank) sebagai referensi tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva sistem loop tertutup: H_sys(Q) = K_sys·Q².</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan perbedaan elevasi gedung dalam persamaan head pompa sirkulasi; namun tetap hitung tekanan statik hidrostatik ρgH_gedung untuk menentukan rating tekanan PN pipa dan casing pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Gedung setinggi 80 m memakai loop tertutup air chiller dengan total rugi pipa 16 m. Pompa sirkulasi cukup dipilih untuk head 16 m (bukan 96 m!), tetapi casing pompa dan flensa pipa di lantai dasar harus tahan tekanan hidrostatik statik ~8 bar + 1,6 bar = 9,6 bar (minimal PN16). Latihan: mengapa head pompa bukan 96 m? (jawaban: karena kolom air turun menyeimbangkan kolom air naik).</p>
  <h4>Batas Cakupan</h4><p>Saat pengisian awal atau jika ada gelembung udara besar di puncak gedung, air harus dipompa hingga penuh sebelum efek keseimbangan loop bekerja.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A dan 13A. Rujukan: White &amp; Xue (2021), Bab 6, §6.10.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan tinggi gedung 80 m ke dalam kebutuhan head pompa sirkulasi loop tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Protokol verifikasi akhir dokumen perhitungan perpipaan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa standar rekayasa sebelum dokumen disetujui untuk konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh perhitungan bebas dari kesalahan satuan, asumsi tersembunyi, dan kelalaian fitting.</p>
  <h4>Poin bahasan</h4><p>Checklist 6 butir: konsistensi ID aktual, sifat fluida pada T ekstrem, sumber K_L/ε tertulis, konvergensi Colebrook, cek NPSHA, dan cek kedua ekstrem pipa baru–tua.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis Desain (Design Basis Document): dokumen resmi pengunci asumsi Q, T, ε, dan standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang seluruh angka terhadap kalkulator independen dan pastikan setiap perubahan tata letak pipa memicu pembaruan tabel rugi minor.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu katup check atau strainer yang terlewat pada pipa hisap dapat membalikkan margin NPSHA dari +1,0 m menjadi −0,5 m sehingga memicu kavitasi pada hari pertama operasi. Latihan: sebutkan dua ekstrem suhu fluida yang harus dicek pada sistem air pendingin/oli (jawaban: suhu paling dingin untuk viskositas tinggi/start-up dan suhu paling panas untuk tekanan uap/risiko kavitasi).</p>
  <h4>Batas Cakupan</h4><p>Checklist ini berfokus pada hidraulika tunak; verifikasi tegangan pipa (ASME B31.3) dan keselamatan listrik tetap dilakukan terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 17 sebelum sintesis Bab 18. Rujukan: Crane Co. TP-410 (2022), Bab 5 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui dokumen perhitungan perpipaan tanpa mencantumkan revisi gambar isometrik acuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Konsep dan Jembatan ke Topik Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur metodologi kehilangan head pipa dari prinsip pertama hingga optimasi, serta menautkannya ke cabang mekanika fluida berikutnya.</p>
  <details>
  <summary><h3>A. Rangkuman alur keputusan perhitungan aliran internal</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh Bab 1–17 dalam satu bagan logika sistematis dari input ke keputusan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih secara cepat persamaan, korelasi, dan metode yang tepat untuk setiap kasus pipa bertekanan.</p>
  <h4>Poin bahasan</h4><p>Pemilihan: lingkaran penuh vs non-lingkaran (D_h); laminar (Hagen–Poiseuille/C_Po) vs transisi (rentang konservatif) vs turbulen (Colebrook/Haaland); rugi minor (K_L vs L_e/D vs 2-K); jaringan (seri–paralel vs Hardy Cross).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga jenis solusi pipa: Tipe I (h_f), Tipe II (Q), Tipe III (D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan 5 langkah: (1) verifikasi fluida Newtonian &amp; tak termampatkan; (2) ambil ID &amp; sifat pada suhu kerja; (3) cek Re_D; (4) hitung rugi mayor + minor; (5) verifikasi kurva sistem, NPSHA, dan LCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk studi awal pipa air industri 300 m, alur 5 langkah ini memungkinkan estimasi cepat h_L, ukuran D, dan daya pompa dalam kurang dari 15 menit menggunakan spreadsheet. Latihan: susun ulang langkah 1–5 jika ternyata fluida adalah udara berkecepatan tinggi dengan Ma = 0,45 (jawaban: asumsi tak termampatkan gugur; alihkan ke model aliran kompresibel Fanno di Buku 11).</p>
  <h4>Batas Cakupan</h4><p>Bagan keputusan ini hanya berlaku untuk aliran fasa tunggal tunak.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17. Rujukan: White &amp; Xue (2021), Bab 6, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke rumus Haaland atau Hazen–Williams sebelum memverifikasi rezim Re dan kompresibilitas fluida.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan cepat seluruh rumus faktor gesekan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan acuan satu halaman antara akurasi, bentuk matematis, dan domain validitas setiap rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rumus gesekan yang paling cocok untuk hitungan tangan, spreadsheet, atau referensi cepat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan Hagen–Poiseuille (eksak laminar), Blasius (pipa halus ≤ 10⁵), Prandtl (halus umum), von Kármán (kasar penuh), Colebrook–White (standar implisit), Haaland &amp; Swamee–Jain (eksplisit), dan Hazen–Williams (empiris air).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain validitas dinyatakan oleh rentang Re_D dan ε/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi syarat input: bila fluida bukan air → hindari Hazen–Williams; bila Re &lt; 2.300 → wajib Hagen–Poiseuille; bila butuh akurasi tertinggi turbulen → iterasi Colebrook–White.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tugas perancangan cepat di lapangan tanpa komputer, Blasius berguna untuk pipa PVC baru Re ≤ 10⁵, sementara von Kármán berguna untuk pipa baja tua kasar penuh; pada desain resmi, gunakan Colebrook–White. Latihan: rumus mana yang tetap akurat untuk minyak pada Re = 800? (jawaban: Hagen–Poiseuille f = 64/Re).</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu rumus tunggal yang valid akurat pada semua rezim dari laminar, transisi, hingga kasar penuh sekaligus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3–6 dan 11D. Rujukan: White &amp; Xue (2021), Bab 6, §6.5; Moody (1944), hlm. 671–684, hlm. 671–684.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan satu rumus Swamee–Jain di spreadsheet tanpa blok logika IF untuk aliran laminar.</p>
  </details>
  <details>
  <summary><h3>C. Batas model tunak tak termampatkan dan pengantar aliran transien (water hammer)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahaya lonjakan tekanan ketika katup ditutup cepat atau pompa mati mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi yang mewajibkan analisis transien di luar persamaan Darcy–Weisbach tunak.</p>
  <h4>Poin bahasan</h4><p>Persamaan gelombang tekanan Joukowsky Δp = ρ·a·ΔV; kecepatan rambat gelombang a dalam pipa elastis (~1.000–1.200 m/s pada pipa baja air); peran waktu tutup katup kritis t_c = 2L/a.</p>
  <h4>Definisi &amp; notasi</h4><p>a cepat rambat gelombang tekanan [m/s]; t_c waktu tempuh bolak-balik gelombang [s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika waktu penutupan katup t_close ≤ 2L/a, lonjakan tekanan mendekati nilai penuh Joukowsky Δp_max = ρ·a·V₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutupan katup mendadak pada pipa baja air L = 500 m, V₀ = 2,0 m/s, a = 1.000 m/s (t_c = 1,0 s) menghasilkan lonjakan tekanan Joukowsky Δp = 998 × 1.000 × 2,0 ≈ 2,0 MPa (20 bar!), jauh melampaui tekanan operasi tunak. Latihan: hitung t_c untuk pipa sepanjang 1.500 m dengan a = 1.000 m/s (jawaban: 3,0 s).</p>
  <h4>Batas Cakupan</h4><p>Buku ini hanya mengenalkan kriteria kewaspadaan t_c; desain peredam surge tank/air chamber memerlukan pemodelan metode karakteristik (MOC).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas cakupan Buku 08 ke dinamika transien pipa. Rujukan: White &amp; Xue (2021), Bab 6, Bab 6 dan §9.1.</p>
  <h4>Kesalahan umum</h4><p>Mendesain rating tekanan pipa transmisi panjang hanya dari tekanan operasi tunak tanpa mengecek skenario water hammer.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar perancangan berbantuan CFD untuk fitting kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan simulasi 3D Navier–Stokes (CFD) layak menggantikan tabel K_L klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keuntungan dan risiko validasi penggunaan CFD untuk menghitung rugi tekanan lokal.</p>
  <h4>Poin bahasan</h4><p>Kasus yang tepat untuk CFD: manifold asimetris, siklon, katup kustom, dan rangkaian fitting rapat; kebutuhan uji independensi grid dan validasi model turbulensi (k-ε, k-ω SST).</p>
  <h4>Definisi &amp; notasi</h4><p>y⁺ jarak tak berdimensi sel pertama dari dinding [-]; grid independence uji konvergensi mesh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selalu hasil simulasi CFD satu siku standar terhadap nilai K_L Crane TP-410 sebagai validasi awal sebelum mensimulasikan geometri kustom.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika geometri katup custom tidak tercantum di Crane TP-410, simulasi CFD RANS memberikan perkiraan K_L dengan ketidakpastian tipikal ±10–20% bila mesh lapisan batas sudah baik. Latihan: mengapa hasil CFD dengan satu lapisan sel kasar di dinding gagal menangkap separasi diffuser? (jawaban: karena tidak mampu menyelesaikan gradien kecepatan dan tegangan geser lapisan batas).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan CFD penuh tidak dibahas dalam buku ini; pelajari prasyarat lapisan batas di Buku 09 terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Buku 09 (Lapisan Batas dan Drag) serta cabang simulasi CFD. Rujukan: White &amp; Xue (2021), Bab 6, Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan CFD tanpa memeriksa nilai y⁺ dan kekasaran dinding lalu menerima angka Δp mentah-mentah.</p>
  </details>
  <details>
  <summary><h3>E. Peta kelanjutan belajar menuju Buku 09, 10, dan 11</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca menavigasi seri Mekanika Fluida setelah menuntaskan aliran internal tertekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan prasyarat antara kehilangan head pipa dan topik fluida berikutnya.</p>
  <h4>Poin bahasan</h4><p>Buku 09 (Lapisan Batas dan Tahanan: Pelat Datar, Badan Tumpul, dan Drag); Buku 10 (Aliran Saluran Terbuka: Manning dan Energi Spesifik); Buku 11 (Aliran Kompresibel &amp; Nosel).</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran internal penuh (Buku 08) vs aliran eksternal (Buku 09) vs permukaan bebas (Buku 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konsep tegangan geser dinding τ_w, bilangan Reynolds, dan pemisahan aliran dari Buku 08 sebagai pijakan utama memahami lapisan batas eksternal pada Buku 09.</p>
  <h4>Contoh &amp; latihan</h4><p>Konsep sublapisan viskos yang dipelajari pada kekasaran pipa Bab 4A langsung muncul kembali saat menganalisis koefisien drag gesek pelat datar C_f pada Buku 09. Latihan: identifikasi satu besaran tak berdimensi baru yang menjadi kunci di Buku 10 (aliran saluran terbuka) menggantikan dominasi Re (jawaban: bilangan Froude Fr).</p>
  <h4>Batas Cakupan</h4><p>Masing-masing buku lanjutan memiliki himpunan asumsi dan hukum empiris tersendiri yang tidak boleh dicampuradukkan.</p>
  <h4>Keterkaitan</h4><p>Penutup Buku 08 dan penghubung resmi ke Buku 09–11 dalam rumpun Mekanika Fluida. Rujukan: White &amp; Xue (2021), Bab 6, Bab 6, 7, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Membawa rumus Darcy–Weisbach dengan D konstan ke saluran terbuka yang luas penampangnya berubah terhadap kedalaman air.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>White, F. M., &amp; Xue, H. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw Hill LLC. ISBN 978-1-260-25831-8. https://www.mheducation.com/highered/product/fluid-mechanics-white.html</li>
  <li>Colebrook, C. F. (1939). Turbulent Flow in Pipes, with Particular Reference to the Transition Region between the Smooth and Rough Pipe Laws. <em>Journal of the Institution of Civil Engineers</em>, 11(4), 133–156. https://doi.org/10.1680/ijoti.1939.13150</li>
  <li>Moody, L. F. (1944). Friction Factors for Pipe Flow. <em>Transactions of the ASME</em>, 66(8), 671–684.</li>
  <li>Crane Co. (2022). <em>Flow of Fluids Through Valves, Pipes, Pumps and Fittings</em> (Technical Paper No. 410 / TP-410). https://tp410.com/</li>
</ol>
