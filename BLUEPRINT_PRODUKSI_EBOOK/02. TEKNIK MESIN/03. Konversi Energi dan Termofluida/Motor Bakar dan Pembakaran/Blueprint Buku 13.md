<h1>Mesin Bernapas: Siklus Otto, Diesel, dan Atkinson</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN — Cabang 03. Konversi Energi dan Termofluida — Rumpun Motor Bakar dan Pembakaran — Blueprint Buku 13 (Slot #174).</p>
<p><strong>Tingkat Pembaca &amp; Cakupan:</strong> Sarjana/vokasi teknik mesin, insinyur pengujian mesin, praktisi otomotif, dan pembelajar mandiri termofluida terapan. Berkas ini memuat cetak biru 18 bab (91 subbab) mencakup peta konsep motor pembakaran dalam, metrik kinerja (torsi, daya, IMEP, BMEP, BSFC), siklus udara standar (Otto, Diesel, Dual, Atkinson–Miller), pertukaran gas dan kerugian siklus aktual, termokimia pembakaran, induksi paksa, kinematika dan inersia engkol–peluncur, gesekan mekanis, perpindahan panas dan pendinginan, emisi dan pascaperawatan, pengujian dinamometer dan indikator tekanan, serta sintesis desain siklus dan hibrida.</p>

<h2>Daftar Bab Buku 13</h2>
<ol>
  <li>Bab 1: Peta Konsep Motor Pembakaran Dalam dan Klasifikasi Mesin (6 subbab)</li>
  <li>Bab 2: Metrik Kinerja Mesin: Torsi, Daya, IMEP, BMEP, dan BSFC (5 subbab)</li>
  <li>Bab 3: Siklus Udara Standar dan Asumsi Analisis Termodinamika (5 subbab)</li>
  <li>Bab 4: Siklus Ideal Otto (Mesin Bensin / SI) (5 subbab)</li>
  <li>Bab 5: Siklus Ideal Diesel (Mesin Penyalaan Kompresi / CI) (5 subbab)</li>
  <li>Bab 6: Siklus Dual (Sabathe / Tekanan Terbatas) (5 subbab)</li>
  <li>Bab 7: Siklus Atkinson dan Miller (Ekspansi Berlebih) (5 subbab)</li>
  <li>Bab 8: Pertukaran Gas, Katup, dan Siklus Terbuka Aktual (5 subbab)</li>
  <li>Bab 9: Siklus Aktual versus Ideal: Lima Sumber Kerugian Utama (5 subbab)</li>
  <li>Bab 10: Termokimia Dasar Pembakaran dan Nilai Kalor Bahan Bakar (5 subbab)</li>
  <li>Bab 11: Pembakaran Premixed (SI) dan Difusi (CI) Sekilas (5 subbab)</li>
  <li>Bab 12: Induksi Paksa: Turbocharging dan Supercharging Sekilas (5 subbab)</li>
  <li>Bab 13: Dinamika Piston–Engkol, Geometri Kinematik, dan Inersia (5 subbab)</li>
  <li>Bab 14: Gesekan Mekanis, Pelumasan, dan Rugi Parasitik Mesin (5 subbab)</li>
  <li>Bab 15: Perpindahan Panas dalam Silinder dan Sistem Pendinginan (5 subbab)</li>
  <li>Bab 16: Emisi Gas Buang, Pembentukan Polutan, dan Pascaperawatan (5 subbab)</li>
  <li>Bab 17: Pengujian Mesin, Instrumentasi Dinamometer, dan Indikator Tekanan (5 subbab)</li>
  <li>Bab 18: Sintesis Desain Siklus, Elektrifikasi Hibrida, dan Studi Kasus Terpadu (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Konsep Motor Pembakaran Dalam dan Klasifikasi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan klasifikasi mesin pembakaran dalam (SI dan CI, dua dan empat langkah), geometri dasar silinder–piston, serta cakupan Buku 13.</p>
  <details>
  <summary><h3>A. Perbedaan mesin penyalaan busi (SI) dan penyalaan kompresi (CI)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme inisiasi pembakaran, rasio kompresi, dan jenis bahan bakar utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik operasional dan batas rasio kompresi mesin bensin (SI) versus diesel (CI).</p>
  <h4>Poin bahasan</h4><p>SI (Spark Ignition): campuran udara–bahan bakar pra-campur, dibatasi knocking (r ≈ 8–12). CI (Compression Ignition): udara murni dikompresi panas, bahan bakar disemprotkan dekat TMA (r ≈ 14–22).</p>
  <h4>Definisi &amp; notasi</h4><p>SI (bensin/gas); CI (diesel/biodiesel); r = V_max/V_min rasio kompresi volumetrik [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko autoignition: pada SI, r dibatasi oleh nilai oktan (RON); pada CI, r harus cukup tinggi agar T_akhir kompresi melampaui suhu nyala sendiri bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara (k = 1,4, T₁ = 300 K): pada mesin bensin r = 10 memberi T₂ = 300×10^0,4 = 753,6 K (480,4 °C). Pada mesin diesel r = 18 memberi T₂ = 300×18^0,4 = 953,3 K (680,1 °C, melampaui suhu nyala diesel ~210–300 °C). Latihan: hitung T₂ jika r = 12 dan k = 1,4, T₁ = 300 K (jawaban: 810,6 K).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan T₂ adiabatik ideal mengabaikan perpindahan kalor dinding silinder dan perubahan k terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: termodinamika dasar (entalpi, entropi, hukum I &amp; II). Lanjut ke 1B (siklus dua vs empat langkah). Rujukan: Heywood (2018), Bab 1, §1.6–1.9.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin diesel menggunakan busi untuk menyalakan bahan bakar pada operasi normal.</p>
  </details>
  <details>
  <summary><h3>B. Siklus kerja empat langkah (4-stroke) vs dua langkah (2-stroke)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan frekuensi langkah kerja per putaran poros engkol dan mekanisme pertukaran gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah siklus kerja per detik dan memahami keunggulan/kelemahan tiap arsitektur.</p>
  <h4>Poin bahasan</h4><p>4-stroke: isap, kompresi, ekspansi/usaha, buang (1 usaha per 2 putaran engkol, n_R = 2). 2-stroke: bilas–isap, kompresi, usaha, buang (1 usaha per 1 putaran engkol, n_R = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>n_R jumlah putaran poros engkol per siklus kerja (2 untuk 4-stroke; 1 untuk 2-stroke); N putaran mesin [rps atau rpm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju siklus per silinder = N / n_R. Daya poros total = n_silinder × (W_siklus) × (N / n_R).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah 4-silinder berputar pada 3.000 rpm (50 rps) menghasilkan 50/2 = 25 siklus/detik per silinder (100 ledakan/detik total). Mesin 2-langkah sekelas menghasilkan 200 ledakan/detik. Latihan: hitung laju siklus total mesin 4-langkah 6-silinder pada 2.400 rpm (jawaban: 120 siklus/s).</p>
  <h4>Batas Cakupan</h4><p>Meskipun 2-stroke memberi 2× frekuensi usaha, daya aktual biasanya ~1,4–1,6× karena sebagian langkah dipakai pembilasan (scavenging) dan risiko emisi hidrokarbon tak terbakar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A. Dipakai pada rumus daya dan BMEP Bab 2. Rujukan: Heywood (2018), §1.10; Pulkrabek (2004), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor n_R = 2 saat menghitung daya mesin 4-langkah dari kerja per siklus.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi mesin berdasarkan tata letak silinder dan aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan konfigurasi inline, V, boxer/flat, radial, dan kebutuhan torsi–daya berbagai aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pilihan konfigurasi mesin dengan keseimbangan getaran, ukuran ruang, dan aplikasi.</p>
  <h4>Poin bahasan</h4><p>Kendaraan penumpang (I4, V6), truk/kapal berat (I6/V12 diesel), sepeda motor/gergaji (1–2 silinder), pembangkit listrik stasioner (medium/low-speed diesel).</p>
  <h4>Definisi &amp; notasi</h4><p>Bore (B) diameter silinder [m]; Stroke (S) langkah piston [m]; V_d volume langkah per silinder [m³].</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi geometri berdasarkan rasio S/B: under-square (S/B &gt; 1, torsi rendah), square (S/B ≈ 1), over-square (S/B &lt; 1, cocok rpm tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin balap ber-bore B = 0,086 m dan stroke S = 0,070 m memiliki S/B = 0,814 (over-square) sehingga kecepatan piston rata-rata tetap rendah pada putaran tinggi. Latihan: hitung rasio S/B untuk mesin diesel kapal B = 0,50 m, S = 2,00 m (jawaban: 4,0, sangat under-square).</p>
  <h4>Batas Cakupan</h4><p>Tata letak silinder turut menentukan urutan pengapian (firing order) dan keseimbangan gaya inersia orde 1–2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A–1B. Rujukan: Heywood (2018), §1.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin berkapasitas besar selalu memiliki kecepatan putar (rpm) tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Geometri dasar mekanisme engkol–peluncur (slider–crank)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan volume ruang bakar sesaat V(θ) sebagai fungsi sudut engkol θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung volume langkah V_d, volume ruang sisa V_c, rasio kompresi r, dan posisi piston s(θ).</p>
  <h4>Poin bahasan</h4><p>Hubungan r = (V_d + V_c)/V_c = 1 + V_d/V_c; panjang batang torak l vs jari-jari engkol a = S/2; rasio R = l/a.</p>
  <h4>Definisi &amp; notasi</h4><p>θ sudut engkol (0° di TMA) [rad]; V_c volume clearance di TMA [m³]; V_d = (π/4)B²S [m³]; a = S/2 [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>V_d = (π/4)·B²·S; V_c = V_d / (r − 1); s(θ) = a·cosθ + √(l² − a²·sin²θ).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu silinder dengan B = 0,085 m dan S = 0,090 m memiliki V_d = (π/4)(0,085)²(0,090) = 5,107×10⁻⁴ m³ = 510,7 cm³. Bila r = 10,5, maka V_c = 510,7 / 9,5 = 53,8 cm³. Untuk 4 silinder, kapasitas total = 2.043 cm³ (2,0 L). Latihan: hitung V_c jika r dinaikkan menjadi 11,5 (jawaban: 48,6 cm³).</p>
  <h4>Batas Cakupan</h4><p>Posisi s(θ) di atas mengasumsikan sumbu silinder tepat berpotongan dengan pusat poros engkol (tanpa offset wrist-pin).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1C. Menjadi dasar analisis diagram P–V dan sudut engkol Bab 3–14. Rujukan: Heywood (2018), §2.2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung volume ruang sisa sebagai V_d/r alih-alih V_d/(r − 1).</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan rata-rata piston (S̄_p) sebagai batas mekanis dan gesekan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran stroke dan putaran mesin ke batas kekuatan inersia batang torak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan rata-rata piston dan menilai apakah putaran mesin berada pada batas aman.</p>
  <h4>Poin bahasan</h4><p>Rumus S̄_p = 2·S·N; batas tipikal mesin penumpang (~10–15 m/s), diesel kapal lambat (~7–9 m/s), mesin balap Formula (~20–25 m/s).</p>
  <h4>Definisi &amp; notasi</h4><p>S̄_p kecepatan rata-rata piston [m/s]; S langkah [m]; N putaran [rps = rpm/60].</p>
  <h4>Rumus &amp; prosedur</h4><p>S̄_p = 2·S·(rpm / 60). Jangan menyamakan S̄_p dengan kecepatan maksimum sesaat (~1,6×S̄_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin mobil dengan S = 0,086 m berputar pada 6.000 rpm (100 rps) memiliki S̄_p = 2 × 0,086 × 100 = 17,2 m/s. Mesin kapal S = 2,0 m pada 100 rpm (1,67 rps) hanya memiliki S̄_p = 6,67 m/s. Latihan: hitung rpm maksimum mesin S = 0,090 m agar S̄_p ≤ 15 m/s (jawaban: 5.000 rpm).</p>
  <h4>Batas Cakupan</h4><p>Batas aktual juga dipengaruhi massa piston, kualitas pelumasan dinding silinder, dan desain pegas katup.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1D. Rujukan: Heywood (2018), §2.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai satuan rpm mentah (bukan rps) pada rumus 2·S·N sehingga menghasilkan angka kecepatan tidak masuk akal.</p>
  </details>
  <details>
  <summary><h3>F. Peta batas cakupan Buku 13 dalam rumpun Motor Bakar dan Pembakaran</h3></summary>
  <p><strong>Catatan:</strong> Mengunci fokus buku pada analisis termodinamika siklus udara standar hingga perbandingan siklus aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan materi siklus Buku 13 dari kinetika kimia api, injeksi semprotan, dan kontrol emisi.</p>
  <h4>Poin bahasan</h4><p>Cakupan inti: metrik kinerja (IMEP, BMEP, BSFC, torsi, daya), siklus udara standar Otto, Diesel, Dual, Atkinson, Miller, serta perbandingan terhadap siklus aktual. Di luar cakupan: kinetika pembakaran rinci (Turns 2012), desain injektor, turbocharger lanjut, dan catalytic converter.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi udara standar dingin (c_p, c_v, k konstan) vs udara standar hangat (k fungsi T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan asumsi siklus udara standar untuk memahami tren efisiensi terhadap r, r_c, dan k secara jernih sebelum memasukkan kerugian nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Memprediksi efisiensi teoretis mesin bensin 10:1 memakai siklus Otto udara standar masuk cakupan Buku 13; menghitung laju pembentukan NOx melalui mekanisme Zeldovich masuk ke buku kinetika pembakaran lanjutan. Latihan: buku referensi mana yang menjadi acuan utama struktur mesin dan siklus ideal di sini? (jawaban: Heywood 2018 dan Pulkrabek 2004).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika getaran poros engkol (torsional vibration) atau desain kelistrikan ECU.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke Bab 2 (Metrik Kinerja Mesin). Rujukan: Heywood (2018), Bab 1 dan 5.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan efisiensi aktual di jalan sama persis dengan efisiensi siklus udara standar ideal (60%) tanpa memperhitungkan rugi kalor dan gesekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metrik Kinerja Mesin: Torsi, Daya, IMEP, BMEP, dan BSFC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan kuantitatif seluruh parameter unjuk kerja mesin yang diukur di atas dinamometer maupun dihitung dari diagram P–V.</p>
  <details>
  <summary><h3>A. Torsi (τ), daya poros (brake power Ẇ_b), dan hubungan putaran</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gaya tangensial roda gila dengan daya mekanik kontinu yang dihasilkan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara tepat antara torsi [N·m], putaran [rpm], daya [kW], dan tenaga kuda [hp].</p>
  <h4>Poin bahasan</h4><p>Hubungan Ẇ_b = 2π·N·τ = ω·τ; kurva torsi datar vs puncak daya pada rpm lebih tinggi; prinsip pengukuran dinamometer.</p>
  <h4>Definisi &amp; notasi</h4><p>τ torsi poros [N·m]; Ẇ_b daya poros/brake power [W atau kW]; ω = 2π·rpm/60 [rad/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ẇ_b (kW) = τ (N·m) × rpm / 9.549,3. Konversi: 1 hp mekanis ≈ 0,7457 kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin menghasilkan torsi τ = 200 N·m pada 4.500 rpm: Ẇ_b = 200 × 4.500 / 9.549,3 = 94,25 kW (≈ 126,4 hp). Bila torsi turun ke 160 N·m pada 6.000 rpm, daya justru naik menjadi 100,5 kW. Latihan: hitung torsi jika mesin menghasilkan 110 kW pada 5.500 rpm (jawaban: 191,0 N·m).</p>
  <h4>Batas Cakupan</h4><p>Daya terukur dinamometer harus dikoreksi terhadap suhu dan tekanan udara standar (SAE J1349 / ISO 1585).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B. Dasar perhitungan BMEP pada 2B. Rujukan: Heywood (2018), §2.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira daya maksimum selalu terjadi tepat pada putaran torsi maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan efektif rata-rata: IMEP, BMEP, dan FMEP</h3></summary>
  <p><strong>Catatan:</strong> Menormalisasi kerja per siklus terhadap volume langkah agar mesin kecil dan besar dapat dibandingkan secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung IMEP, BMEP, dan FMEP serta menafsirkannya sebagai indikator kesehatan desain mesin.</p>
  <h4>Poin bahasan</h4><p>BMEP = Ẇ_b·n_R / (V_d,tot·N); IMEP dari integral luas bersih diagram P–V; FMEP = IMEP − BMEP (kerugian gesekan dan aksesori).</p>
  <h4>Definisi &amp; notasi</h4><p>IMEP (Indicated), BMEP (Brake), FMEP (Friction) Mean Effective Pressure [kPa atau bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>BMEP = (4π·τ) / V_d,tot untuk mesin 4-langkah (n_R = 2); BMEP = (2π·τ) / V_d,tot untuk 2-langkah (n_R = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah 2,0 L (V_d,tot = 0,002 m³) menghasilkan torsi 200 N·m: BMEP = 4π × 200 / 0,002 = 1.256.637 Pa ≈ 12,57 bar (nilai tipikal mesin naturally aspirated yang sangat efisien atau turbo ringan!). Latihan: jika FMEP = 1,8 bar, hitung IMEP dan efisiensi mekanis (jawaban: 14,37 bar; η_m = 87,5%).</p>
  <h4>Batas Cakupan</h4><p>BMEP adalah besaran tekanan teoretis rata-rata, bukan tekanan puncak aktual di dalam silinder (tekanan puncak bisa 60–150 bar).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1D dan 2A. Rujukan: Heywood (2018), §2.5–2.7.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua mesin berbeda kapasitas hanya dari angka torsi mentah tanpa menormalisasi lewat BMEP.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi mekanis (η_m) dan peta rugi gesekan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur fraksi daya terindikasi dari ruang bakar yang berhasil mencapai poros keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi mekanis dari rasio daya atau rasio BMEP/IMEP.</p>
  <h4>Poin bahasan</h4><p>η_m = Ẇ_b / Ẇ_i = BMEP / IMEP; komponen rugi (gesekan ring piston–dinding, bantalan, mekanisme katup, pompa oli/air, dan rugi pemompaan).</p>
  <h4>Definisi &amp; notasi</h4><p>Ẇ_i daya terindikasi [kW]; Ẇ_f daya gesekan [kW]; η_m = 1 − Ẇ_f/Ẇ_i [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ẇ_i = Ẇ_b + Ẇ_f; η_m = Ẇ_b / (Ẇ_b + Ẇ_f). Catatan: saat idle, Ẇ_b = 0 sehingga η_m = 0%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin menghasilkan daya terindikasi 100 kW dan rugi gesekan total 15 kW, maka daya poros Ẇ_b = 85 kW dan η_m = 85%. Pada beban ringan (Ẇ_i = 20 kW, Ẇ_f tetap ~10 kW), η_m turun menjadi hanya 50%. Latihan: hitung Ẇ_f jika BMEP = 8,0 bar dan η_m = 80% dengan Ẇ_b = 40 kW (jawaban: 10 kW).</p>
  <h4>Batas Cakupan</h4><p>Pada pengujian Morse test (mematikan satu busi berturut-turut), akurasi estimasi Ẇ_f terganggu oleh perubahan gesekan silinder mati.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2B. Rujukan: Heywood (2018), §2.6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap η_m tetap konstan 85% pada seluruh rentang beban dari idle hingga throttle penuh.</p>
  </details>
  <details>
  <summary><h3>D. Konsumsi bahan bakar spesifik (BSFC) dan efisiensi termal</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi konversi energi kimia bahan bakar menjadi daya poros yang dapat dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung BSFC dan mengonversinya langsung ke efisiensi konversi bahan bakar η_f.</p>
  <h4>Poin bahasan</h4><p>BSFC = ṁ_f / Ẇ_b [g/(kW·jam)]; nilai tipikal bensin (~230–280 g/kW·j) dan diesel modern (~190–220 g/kW·j); hubungan η_f = 1 / (BSFC × Q_LHV).</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_f laju aliran massa bahan bakar [g/s atau kg/s]; Q_LHV nilai kalor bawah bahan bakar [MJ/kg] (bensin ≈ 44 MJ/kg, diesel ≈ 42,5 MJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>η_f = Ẇ_b / (ṁ_f·Q_LHV) = 3.600 / [ BSFC (g/kW·j) × Q_LHV (MJ/kg) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel modern dengan BSFC = 200 g/(kW·jam) dan Q_LHV = 42,5 MJ/kg memiliki efisiensi termal bersih η_f = 3.600 / (200 × 42,5) = 0,4235 (42,4%). Mesin bensin BSFC = 260 g/(kW·jam) (Q_LHV = 44 MJ/kg) memberi η_f = 31,5%. Latihan: hitung konsumsi bahan bakar per jam untuk mesin 50 kW pada BSFC = 220 g/(kW·jam) (jawaban: 11,0 kg/jam).</p>
  <h4>Batas Cakupan</h4><p>BSFC minimum (pulau efisiensi terbaik) hanya dicapai di zona beban menengah–tinggi pada putaran menengah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A dan 2C. Rujukan: Heywood (2018), §2.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin selalu bekerja pada efisiensi puncak katalognya saat melaju pelan di jalan kota.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi volumetrik (η_v) dan rasio udara–bahan bakar (AFR / λ)</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa efektif mesin &#x27;bernapas&#x27; mengisi silinder dengan udara segar setiap siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi volumetrik η_v dan menghubungkannya dengan daya maksimum mesin.</p>
  <h4>Poin bahasan</h4><p>η_v = ṁ_a·n_R / (ρ_a,i·V_d,tot·N); hubungan torsi ∝ η_v; rasio AFR stoikiometri (bensin ≈ 14,7:1; diesel ≈ 14,5:1); faktor udara berlebih λ = AFR/AFR_st.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_a,i massa jenis udara masuk [kg/m³]; φ = 1/λ rasio ekuivalensi [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>η_v = 2·ṁ_a / (ρ_a,i·V_d,tot·N) untuk 4-langkah. Bila memakai turbocharger, gunakan ρ_a,i atmosfer untuk membandingkan &gt; 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah 2,0 L pada 3.000 rpm (50 rps) menghisap udara ṁ_a = 0,050 kg/s pada ρ_a,i = 1,18 kg/m³: η_v = 2 × 0,050 / (1,18 × 0,002 × 50) = 0,847 (84,7%). Latihan: jika mesin turbo ber-intercooler mampu menghisap 0,075 kg/s pada kondisi sama, berapa η_v terhadap udara atmosfer? (jawaban: 127,1%).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi volumetrik turun drastis pada putaran sangat tinggi karena hambatan aliran melewati katup isap.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B dan 2A. Rujukan: Heywood (2018), §2.9–2.10.</p>
  <h4>Kesalahan umum</h4><p>Mengira η_v tidak pernah dapat melebihi 100% pada mesin naturally aspirated (efek resonansi/ram tuning bisa sedikit melampaui 100%).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Siklus Udara Standar dan Asumsi Analisis Termodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan seperangkat asumsi penyederhanaan yang memungkinkan analisis analitik murni terhadap siklus Otto, Diesel, dan Atkinson.</p>
  <details>
  <summary><h3>A. Lima asumsi siklus udara standar (air-standard assumptions)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembakaran kimia kompleks digantikan oleh model penambahan kalor eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan lima asumsi pokok dan mengevaluasi mana yang paling jauh dari kondisi nyata.</p>
  <h4>Poin bahasan</h4><p>Fluida kerja selalu udara (gas ideal); siklus tertutup (tanpa buang/isap terbuka); pembakaran diganti penambahan kalor Q_in; pembuangan diganti pelepasan kalor Q_out; seluruh proses internal reversibel.</p>
  <h4>Definisi &amp; notasi</h4><p>c_p = 1,005 kJ/(kg·K), c_v = 0,718 kJ/(kg·K), k = c_p/c_v = 1,40 pada udara 300 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi termal umum siklus tertutup: η_th = W_net / Q_in = 1 − Q_out / Q_in.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model udara standar dingin, k tetap 1,40 sepanjang siklus. Bila memakai nilai rata-rata udara suhu tinggi (cold vs hot air standard), k efektif turun menuju ~1,30–1,35 sehingga efisiensi prediksi menjadi jauh lebih realistis. Latihan: sebutkan proses nyata yang diabaikan oleh asumsi siklus tertutup (jawaban: rugi pemompaan langkah buang–isap dan perubahan komposisi gas).</p>
  <h4>Batas Cakupan</h4><p>Siklus udara standar tidak mampu memprediksi emisi NOx, CO, maupun gejala knocking secara langsung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1–2. Fondasi Bab 4–8. Rujukan: Heywood (2018), §5.2–5.4; Pulkrabek (2004), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai k = 1,40 untuk memprediksi efisiensi absolut mesin aktual tanpa menyadari bias optimistisnya.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan proses isentropik gas ideal (P–V dan T–S)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan dasar kompresi dan ekspansi adiabatik reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan, suhu, dan kerja batas pada proses isentropik.</p>
  <h4>Poin bahasan</h4><p>P·V^k = konstan; T₂/T₁ = (V₁/V₂)^(k−1) = (P₂/P₁)^((k−1)/k); kerja kompresi w = c_v(T₂ − T₁).</p>
  <h4>Definisi &amp; notasi</h4><p>k = c_p/c_v rasio kalor jenis [-]; R_u/M = R_udara = 0,287 kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proses 1→2 isentropik: T₂ = T₁·r^(k−1); P₂ = P₁·r^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara 100 kPa, 300 K dikompresi isentropik dengan r = 9 (k = 1,4): T₂ = 300 × 9^0,4 = 722,5 K dan P₂ = 100 × 9^1,4 = 2.167 kPa ≈ 21,7 bar. Kerja kompresi spesifik = 0,718 × (722,5 − 300) = 303,3 kJ/kg. Latihan: hitung P₂ jika k = 1,35 dengan r = 9 (jawaban: ≈ 1.942 kPa).</p>
  <h4>Batas Cakupan</h4><p>Rumus eksponensial P·V^k = konstan hanya berlaku bila c_p dan c_v dianggap konstan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A. Digunakan di seluruh Bab 4–9. Rujukan: Heywood (2018), §5.3.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio suhu dengan eksponen k alih-alih (k − 1).</p>
  </details>
  <details>
  <summary><h3>C. Udara standar dingin vs hangat (efek disosiasi dan k(T))</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan utama mengapa siklus ideal memprediksi efisiensi lebih tinggi ~15–20% dari aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbedaan efisiensi Otto ketika k turun dari 1,40 menjadi 1,30.</p>
  <h4>Poin bahasan</h4><p>Kenaikan c_v dan c_p udara pada suhu tinggi (vibrasi molekul N₂/O₂); disosiasi CO₂ dan H₂O di atas 2.000 K; penurunan rasio kalor jenis k efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>k = 1,40 (dingin, 300 K); k ≈ 1,30–1,35 (rata-rata siklus pembakaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan η_Otto = 1 − r^(1−k) pada k = 1,40 terhadap k = 1,30 untuk melihat besar sensitivitas sifat termodinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 10: jika k = 1,40 maka η_Otto = 1 − 10^(−0,40) = 60,2%. Jika k = 1,30 maka η_Otto = 1 − 10^(−0,30) = 49,9% (turun lebih dari 10 poin persen!). Latihan: hitung η_Otto untuk r = 10 dan k = 1,35 (jawaban: 55,3%).</p>
  <h4>Batas Cakupan</h4><p>Analisis tepat perubahan sifat gas terhadap suhu memerlukan tabel udara atau korelasi polinomial NASA.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B. Rujukan: Heywood (2018), §5.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh selisih 60% vs 35% semata-mata disebabkan oleh gesekan piston.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan diagram P–V dan T–S dengan kerja bersih</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan luas tertutup di kedua diagram termodinamika sebagai besaran energi mekanik yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan membaca urutan empat proses siklus ideal pada bidang P–V dan T–S.</p>
  <h4>Poin bahasan</h4><p>Pada P–V: luas = ∮ P dV = W_net. Pada T–S: luas = ∮ T dS = Q_net = W_net. Pengaruh suhu rata-rata penambahan kalor T̄_in terhadap efisiensi Carnot.</p>
  <h4>Definisi &amp; notasi</h4><p>T̄_in = Q_in / ΔS rata-rata entropik suhu masuk [K]; T̄_out = Q_out / ΔS.</p>
  <h4>Rumus &amp; prosedur</h4><p>η_th = 1 − T̄_out / T̄_in. Semakin tinggi suhu rata-rata pembakaran atau semakin rendah suhu buang, semakin tinggi efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus tertutup mana pun, penambahan kalor pada volume konstan menghasilkan kenaikan tekanan dan suhu puncak lebih tinggi daripada pada tekanan konstan untuk jumlah kalor sama, yang menjelaskan mengapa η_Otto &gt; η_Diesel pada r sama. Latihan: apa arti fisis dari area tertutup di bawah kurva kompresi P–V? (jawaban: kerja yang harus dimasukkan ke dalam silinder untuk memampatkan udara).</p>
  <h4>Batas Cakupan</h4><p>Diagram T–S siklus ideal tidak memperlihatkan ireversibilitas pembakaran kimia.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A–3B. Rujukan: Heywood (2018), §5.4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan luas di bawah kurva isokorik P–V dengan kalor masuk (pada proses volume konstan dV = 0 sehingga kerja = 0).</p>
  </details>
  <details>
  <summary><h3>E. Batas Carnot sebagai plafon mutlak termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan efisiensi Otto dan Diesel di bawah batas ideal mesin Carnot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi Carnot dari suhu puncak dan terendah siklus untuk menilai ruang perbaikan.</p>
  <h4>Poin bahasan</h4><p>η_Carnot = 1 − T_min/T_max; alasan praktis mesin pembakaran dalam tidak bisa menjalankan siklus Carnot penuh (tekanan sangat tinggi, area kerja tipis/IMEP rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>T_max suhu puncak siklus [K]; T_min suhu lingkungan masuk [K].</p>
  <h4>Rumus &amp; prosedur</h4><p>η_Carnot = 1 − T₁/T_peak. Selalu verifikasi η_siklus &lt; η_Carnot sebagai sanity check mutlak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu masuk T₁ = 300 K dan suhu puncak gas T₃ = 2.400 K, batas mutlak Carnot = 1 − 300/2.400 = 87,5%. Mesin Otto pada r = 10 hanya meraih ~60% (ideal) karena kalor tidak seluruhnya ditambahkan pada 2.400 K. Latihan: berapa η_Carnot jika T_max = 1.800 K dan T_min = 300 K? (jawaban: 83,3%).</p>
  <h4>Batas Cakupan</h4><p>Pada suhu aktual &gt; 2.500 K, batasan material logam dan disosiasi gas mencegah peningkatan T_max lebih jauh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3D. Rujukan: Heywood (2018), §5.4; Pulkrabek (2004), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil hitungan efisiensi siklus di atas efisiensi Carnot akibat kesalahan konversi suhu °C vs K.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Siklus Ideal Otto (Mesin Bensin / SI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara lengkap keempat proses siklus Otto udara standar, penurunan efisiensi terhadap rasio kompresi, dan batas knocking.</p>
  <details>
  <summary><h3>A. Urutan empat proses siklus Otto dan penurunan efisiensi termal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik η_Otto = 1 − 1/r^(k−1) dari hukum pertama termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kondisi P, V, T pada keempat titik sudut (1–2–3–4) dan efisiensi siklus Otto.</p>
  <h4>Poin bahasan</h4><p>1→2 kompresi isentropik; 2→3 penambahan kalor volume konstan (pembakaran cepat); 3→4 ekspansi isentropik; 4→1 pelepasan kalor volume konstan (blowdown ideal).</p>
  <h4>Definisi &amp; notasi</h4><p>r = V₁/V₂ = V₄/V₃ rasio kompresi [-]; q_in = c_v(T₃ − T₂) [kJ/kg].</p>
  <h4>Rumus &amp; prosedur</h4><p>T₂ = T₁·r^(k−1); T₃ = T₂ + q_in/c_v; T₄ = T₃·r^(1−k); η_Otto = 1 − 1/r^(k−1).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin Otto ideal (r = 9, k = 1,4, T₁ = 300 K, P₁ = 100 kPa, q_in = 1.200 kJ/kg): T₂ = 722,5 K, P₂ = 2.167 kPa; T₃ = 722,5 + 1.200/0,718 = 2.393,8 K, P₃ = P₂(T₃/T₂) = 7.181 kPa; T₄ = 993,9 K. Efisiensi η_Otto = 1 − 9^(−0,4) = 58,5%, kerja bersih w_net = 701,7 kJ/kg. Latihan: hitung q_out = c_v(T₄ − T₁) dan verifikasi w_net = q_in − q_out (jawaban: q_out = 498,2 kJ/kg; w_net = 701,8 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Dalam perhitungan ideal di atas, q_in tidak memengaruhi efisiensi η_Otto (selama k konstan), hanya menaikkan T₃, P₃, dan MEP.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A–3B. Dibandingkan dengan Diesel pada Bab 5. Rujukan: Heywood (2018), §5.4.1; Pulkrabek (2004), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan c_p alih-alih c_v pada proses penambahan kalor volume konstan 2→3.</p>
  </details>
  <details>
  <summary><h3>B. Kurva sensitivitas efisiensi Otto terhadap rasio kompresi r</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hukum hasil berkurang (diminishing returns) saat rasio kompresi terus dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan efisiensi marginal dari menaikkan r di rentang r = 6 hingga r = 16.</p>
  <h4>Poin bahasan</h4><p>Lonjakan tajam efisiensi dari r = 4 ke r = 8; pelandaian kurva di atas r = 12; keseimbangan dengan beban gesekan dan knocking.</p>
  <h4>Definisi &amp; notasi</h4><p>dη/dr = (k − 1)·r^(−k) kemiringan kurva efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Δη saat r dinaikkan +2 satuan dari r = 6→8 vs dari r = 12→14 pada k = 1,4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada k = 1,4: r = 6 → 51,2%, r = 8 → 56,5% (naik +5,3 poin); r = 12 → 63,0%, r = 14 → 65,2% (naik hanya +2,2 poin!). Latihan: berapa kenaikan poin efisiensi saat r naik dari 8 ke 10? (jawaban: +3,7 poin, dari 56,5% ke 60,2%).</p>
  <h4>Batas Cakupan</h4><p>Pada mesin nyata, menaikkan r terlalu tinggi di atas 12–14 justru meningkatkan rasio permukaan–volume di TMA sehingga rugi panas dinding meningkat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A. Rujukan: Heywood (2018), §5.4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan rasio kompresi akan menggandakan efisiensi termal mesin.</p>
  </details>
  <details>
  <summary><h3>C. Penghitungan MEP (Mean Effective Pressure) siklus Otto</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kerja bersih spesifik w_net dengan tekanan efektif rata-rata teoritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MEP Otto dari volume langkah spesifik v₁ − v₂.</p>
  <h4>Poin bahasan</h4><p>v₁ = R·T₁/P₁; v₂ = v₁/r; MEP = w_net / (v₁ − v₂) = w_net / [v₁·(1 − 1/r)].</p>
  <h4>Definisi &amp; notasi</h4><p>v₁ volume spesifik di TMB [m³/kg]; MEP [kPa atau bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>MEP = (q_in·η_Otto) / [ (R·T₁/P₁)·(1 − 1/r) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh 4A (w_net = 701,7 kJ/kg, T₁ = 300 K, P₁ = 100 kPa, r = 9): v₁ = 0,287×300/100 = 0,861 m³/kg, v₁ − v₂ = 0,765 m³/kg, sehingga MEP = 701,7 / 0,765 = 916,9 kPa ≈ 9,17 bar. Latihan: jika P₁ dinaikkan menjadi 150 kPa (turbocharging) dengan q_in tetap, berapa MEP barunya? (jawaban: 13,75 bar, naik tepat 1,5×!).</p>
  <h4>Batas Cakupan</h4><p>Nilai MEP siklus udara ideal tidak memasukkan rugi pemompaan dan gesekan sehingga selalu lebih tinggi daripada BMEP aktual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2B dan 4A. Rujukan: Heywood (2018), §5.4.1.</p>
  <h4>Kesalahan umum</h4><p>Membagi w_net dengan v₁ saja tanpa mengurangi volume ruang sisa v₂.</p>
  </details>
  <details>
  <summary><h3>D. Batas rasio kompresi mesin bensin: knocking dan angka oktan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena autoignition campuran ujung (end-gas) yang membatasi r mesin SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan suhu akhir kompresi T₂, nilai oktan (RON), dan gejala knocking.</p>
  <h4>Poin bahasan</h4><p>Penyalaan tak terkendali di depan muka api busi; gelombang kejut tekanan tinggi; kerusakan piston; peran aditif/ethanol dan direct injection (pendinginan penguapan) dalam memungkinkan r = 12–13.</p>
  <h4>Definisi &amp; notasi</h4><p>RON (Research Octane Number); MON (Motor Octane Number); AKI = (RON+MON)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghindari knocking pada bensin reguler (RON 90–92), r geometris dijaga ~9–10,5; bensin oktan tinggi (RON 98) atau E85 memungkinkan r lebih tinggi atau waktu pengapian lebih maju.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendinginan evaporatif bahan bakar pada sistem Gasoline Direct Injection (GDI) menurunkan suhu muatan kompresi T₂ sekitar 20–40 K sehingga menaikkan batas r aman sekitar 1,0–1,5 poin tanpa knocking. Latihan: mengapa turbocharging biasanya menuntut rasio kompresi geometris yang lebih rendah? (jawaban: karena tekanan &amp; suhu masuk yang tinggi memperbesar risiko knocking di TMA).</p>
  <h4>Batas Cakupan</h4><p>Kontrol knocking aktual dilakukan dinamis oleh ECU melalui sensor getaran (knock sensor) yang memundurkan waktu pengapian.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A dan 4A. Rujukan: Heywood (2018), Bab 9; Pulkrabek (2004), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur pemahaman bahwa oktan tinggi mengandung energi kalor (kJ/kg) lebih besar (padahal hanya lebih tahan autoignition!).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh beban parsial dan rugi pemompaan (throttling) pada mesin Otto</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa efisiensi mesin bensin anjlok tajam pada kondisi macet atau beban rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan loop pemompaan negatif pada diagram P–V saat katup gas (throttle) dicekik.</p>
  <h4>Poin bahasan</h4><p>Pengecilan bukaan throttle menurunkan tekanan isap P₁ menjadi vakum (misal 30–50 kPa); timbulnya loop bawah (negative pumping work) antara buang atmosfer dan isap vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>PMEP (Pumping Mean Effective Pressure) ≈ P_buang − P_isap [bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>IMEP_net = IMEP_gross − PMEP. Pengurangan beban via throttling secara langsung meningkatkan porsi rugi PMEP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban ringan dengan tekanan intake manifold 40 kPa dan tekanan buang 105 kPa, PMEP mencapai ~0,65 bar — proporsi besar jika IMEP gross hanya 3,0 bar (&gt; 20% daya hilang hanya untuk memompa udara!). Latihan: bagaimana mesin modern menekan rugi PMEP pada beban parsial? (jawaban: Variable Valve Timing/Lift, penonaktifan silinder, atau siklus Atkinson/Miller).</p>
  <h4>Batas Cakupan</h4><p>Mesin diesel tidak memiliki throttle isap sehingga rugi PMEP pada beban parsial jauh lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4C. Menghubungkan langsung ke Bab 7 (Atkinson &amp; Miller). Rujukan: Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin bensin bekerja paling irit saat pedal gas ditekan paling tipis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Siklus Ideal Diesel (Mesin Penyalaan Kompresi / CI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah siklus Diesel berpenambahan kalor tekanan konstan, menurunkan perannya terhadap cutoff ratio r_c, serta membandingkannya dengan siklus Otto.</p>
  <details>
  <summary><h3>A. Empat proses siklus Diesel dan definisi cutoff ratio (r_c)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus efisiensi Diesel udara standar sebagai fungsi r dan r_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keadaan termodinamika titik 1–2–3–4 dan efisiensi termal siklus Diesel.</p>
  <h4>Poin bahasan</h4><p>1→2 kompresi isentropik; 2→3 penambahan kalor tekanan konstan (injeksi bahan bakar bertahap); 3→4 ekspansi isentropik; 4→1 pelepasan kalor volume konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>r = V₁/V₂ rasio kompresi [-]; r_c = V₃/V₂ = T₃/T₂ rasio pancung (cutoff ratio) [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>q_in = c_p(T₃ − T₂). Efisiensi: η_Diesel = 1 − (1/r^(k−1)) · [ (r_c^k − 1) / (k(r_c − 1)) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin Diesel ideal (r = 18, r_c = 2,0, k = 1,4, T₁ = 300 K, P₁ = 100 kPa): T₂ = 300×18^0,4 = 953,3 K; T₃ = 2×953,3 = 1.906,6 K; q_in = 1,005×953,3 = 958,1 kJ/kg. Faktor cutoff = (2^1,4 − 1)/(1,4×1) = 1,1707; 18^(−0,4) = 0,3147; sehingga η_Diesel = 1 − 0,3147×1,1707 = 63,2%. Latihan: hitung efisiensi bila r_c diperbesar menjadi 2,5 pada r = 18 (jawaban: 60,9%, turun!).</p>
  <h4>Batas Cakupan</h4><p>Tidak seperti Otto, efisiensi Diesel bergantung pada jumlah beban (melalui r_c): beban ringan (r_c kecil) lebih efisien!</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A–3B dan 4A. Rujukan: Heywood (2018), §5.4.2; Pulkrabek (2004), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai c_v (bukan c_p) saat menghitung q_in pada proses tekanan konstan 2→3 siklus Diesel.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan η_Otto vs η_Diesel pada rasio kompresi r yang sama</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa Otto selalu lebih efisien dari Diesel jika r sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan paradoks mengapa mesin diesel nyata justru lebih irit dari mesin bensin nyata.</p>
  <h4>Poin bahasan</h4><p>Faktor (r_c^k − 1)/[k(r_c − 1)] selalu &gt; 1 untuk setiap r_c &gt; 1; alasan mesin diesel menang di lapangan: diizinkan memakai r jauh lebih tinggi (16–22 vs 9–11) karena tidak ada knocking end-gas!</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan basis ganda: r sama vs P_max sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada r sama: η_Otto &gt; η_Diesel. Pada P_max (batas kekuatan blok silinder) sama: η_Diesel &gt; η_Otto!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 10 sama, Otto ideal memberi η = 60,2% sedangkan Diesel (r_c = 2) hanya 53,4%. Namun pada rasio realistis masing-masing, Otto (r = 10) memberi 60,2% sementara Diesel (r = 18, r_c = 2) memberi 63,2% — diesel lebih unggul! Latihan: berapa nilai limit faktor cutoff ketika r_c → 1 (beban nol)? (jawaban: 1,0, kembali ke rumus Otto).</p>
  <h4>Batas Cakupan</h4><p>Keunggulan efisiensi diesel aktual juga diperkuat oleh ketiadaan throttling beban parsial dan nilai kalor per liter solar yang lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A dan 5A. Rujukan: Heywood (2018), §5.4.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan &#x27;Otto selalu lebih irit dari Diesel&#x27; tanpa membandingkan rasio kompresi kerja dan batas P_max.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan efisiensi pada tekanan puncak maksimum (P_max) yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan perbandingan termodinamika terhadap batas mekanis aktual struktur mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan melalui diagram T–S mengapa Diesel unggul pada batas P_max konstan.</p>
  <h4>Poin bahasan</h4><p>Batasan metalurgi baut kepala silinder dan bantalan poros engkol terhadap P_max; pada P_max sama, mesin Diesel dapat memakai r jauh lebih tinggi sehingga suhu rata-rata masuk T̄_in lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>P_max = P₃ tekanan puncak ruang bakar [bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan luas diagram T–S untuk dua siklus yang dibatasi isoterm P_max dan garis v₁ sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan batas P_max = 70 bar, mesin bensin harus membatasi r lebih rendah agar lonjakan tekanan volume konstan 2→3 tidak melampaui 70 bar, sedangkan mesin diesel dapat memampatkan udara hingga hampir 70 bar lalu membakar pada tekanan konstan 70 bar. Latihan: sifat mekanis komponen apa yang paling terbebani oleh P_max tinggi? (jawaban: kepala silinder, paking/gasket, piston, batang torak, dan bantalan utama).</p>
  <h4>Batas Cakupan</h4><p>Mesin diesel modern ber-turbo sering beroperasi pada tekanan puncak 150–200 bar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5B. Rujukan: Heywood (2018), §5.4.2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor massa mesin diesel yang lebih berat dan mahal akibat keharusan menahan P_max tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Efek beban terhadap efisiensi Diesel (penurunan r_c saat beban ringan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan luar biasa efisiensi beban parsial pada mesin diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bagaimana pengurangan jumlah injeksi solar menaikkan efisiensi termal ideal.</p>
  <h4>Poin bahasan</h4><p>Pengaturan daya diesel via jumlah bahan bakar (quality governing), bukan throttle udara (quantity governing); pengurangan q_in mengecilkan r_c mendekati 1 sehingga η_Diesel mendekati η_Otto pada r tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>λ = AFR/AFR_st bervariasi dari ~1,2 (beban penuh) hingga &gt; 5,0 (idle).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada beban ringan, r_c turun menuju 1,0 → suku koreksi cutoff turun mendekati 1,0 → efisiensi termal meningkat!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin diesel r = 18, menurunkan beban dari r_c = 2,5 ke r_c = 1,5 menaikkan efisiensi udara standar ideal dari 60,9% menjadi 65,6%! Bandingkan dengan bensin yang justru tercekik throttle. Latihan: mengapa mesin diesel tidak dapat bekerja pada campuran terlalu kaya (λ &lt; 1,15)? (jawaban: memicu pembakaran tidak sempurna dan jelaga/asap hitam tebal).</p>
  <h4>Batas Cakupan</h4><p>Pada beban sangat rendah/idle, efisiensi bersih (brake) tetap turun karena porsi gesekan FMEP relatif membesar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4E dan 5A. Rujukan: Heywood (2018), Bab 1 dan 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin diesel mengatur daya menggunakan katup kupu-kupu di intake manifold seperti mesin bensin klasik.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan akhir kompresi, tunda pengapian, dan suara khas diesel</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan proses kompresi adiabatik dengan karakteristik pembakaran diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran angka setana (Cetane Number) dalam menekan tunda pengapian.</p>
  <h4>Poin bahasan</h4><p>Tunda pengapian (ignition delay): selisih waktu antara awal injeksi dan mulainya penyalaan spontan; angka setana tinggi (CN ≥ 51) memperpendek tunda pengapian; bunyi &#x27;ketukan diesel&#x27; akibat pembakaran premixed terlalu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>CN (Cetane Number) indeks kemudahan penyalaan spontan bahan bakar diesel [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga CN tinggi dan r memadai agar T₂ tinggi pada start-up dingin sehingga bahan bakar langsung menyala halus tanpa penumpukan berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat start-up dingin di pagi hari, dinding silinder menyerap panas sehingga T₂ turun dan tunda pengapian memanjang — menimbulkan suara kasar dan asap putih sementara. Penggunaan glow plug membantu memanaskan ruang bakar awal. Latihan: apa perbedaan makna antara angka oktan (RON) dan angka setana (CN)? (jawaban: RON mengukur ketahanan terhadap autoignition, sedangkan CN mengukur kecepatan/kemudahan autoignition).</p>
  <h4>Batas Cakupan</h4><p>Rincian injeksi common-rail multi-tahap (pilot, main, post) dibahas pada buku sistem bahan bakar diesel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A dan 5A. Rujukan: Heywood (2018), Bab 10; Turns (2012), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahan bakar ber-RON tinggi lebih baik untuk mesin diesel (justru kebalikannya!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Siklus Dual (Sabathe / Tekanan Terbatas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan kompromi termodinamika yang paling mendekati diagram P–V aktual mesin diesel berkecepatan tinggi maupun mesin modern.</p>
  <details>
  <summary><h3>A. Motivasi fisik siklus Dual di antara Otto dan Diesel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pembakaran nyata selalu menggabungkan kenaikan tekanan cepat dan pembakaran bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar siklus Dual 5-titik (1–2–3–4–5) pada diagram P–V dan T–S.</p>
  <h4>Poin bahasan</h4><p>2→3 penambahan kalor volume konstan (q_in,v — fase premixed cepat); 3→4 penambahan kalor tekanan konstan (q_in,p — fase difusi terkendali); penggabungan sifat Otto dan Diesel.</p>
  <h4>Definisi &amp; notasi</h4><p>r_p = P₃/P₂ rasio kenaikan tekanan [-]; r_c = V₄/V₃ rasio pancung [-]; q_in = q_in,v + q_in,p.</p>
  <h4>Rumus &amp; prosedur</h4><p>T₂ = T₁·r^(k−1); T₃ = T₂·r_p; T₄ = T₃·r_c; T₅ = T₄·(r_c/r)^(k−1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin diesel putaran tinggi (otomotif modern), sebagian bahan bakar terbakar sangat cepat selama tunda pengapian (menyerupai 2→3 Otto), diikuti pembakaran terkendali difusi (menyerupai 3→4 Diesel). Latihan: sebutkan nilai khusus r_p dan r_c yang mereduksi siklus Dual menjadi Otto murni (jawaban: r_c = 1,0) dan Diesel murni (jawaban: r_p = 1,0).</p>
  <h4>Batas Cakupan</h4><p>Penentuan pembagian fraksi kalor antara volume konstan dan tekanan konstan memerlukan data eksperimen diagram indikator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A dan 5A. Rujukan: Heywood (2018), §5.4.3; Pulkrabek (2004), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hanya salah satu rumus c_v atau c_p untuk seluruh kalor masuk pada siklus Dual.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan efisiensi termal siklus Dual</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus tertutup η_Dual yang memayungi Otto dan Diesel sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi termal siklus Dual untuk berbagai kombinasi r, r_p, dan r_c.</p>
  <h4>Poin bahasan</h4><p>q_in = c_v(T₃ − T₂) + c_p(T₄ − T₃); q_out = c_v(T₅ − T₁); bentuk η_Dual = 1 − (1/r^(k−1))·[(r_p·r_c^k − 1)/(r_p − 1 + k·r_p·(r_c − 1))].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembagi bentuk gabungan Otto–Diesel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi r, r_p, r_c, dan k; selalu cek hasil berada di antara η_Diesel dan η_Otto pada r sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 16, k = 1,4, r_p = 1,5, r_c = 1,6: r_p·r_c^k − 1 = 1,5(1,931) − 1 = 1,897; penyebut = 0,5 + 1,4(1,5)(0,6) = 1,760; faktor = 1,078; 16^(−0,4) = 0,3299; sehingga η_Dual = 1 − 0,3299×1,078 = 64,4%. Bandingkan dengan Otto r = 16 (67,0%). Latihan: verifikasi rumus ini saat r_p = 1,0 (jawaban: tereduksi tepat menjadi rumus η_Diesel).</p>
  <h4>Batas Cakupan</h4><p>Sama seperti Diesel, asumsi k konstan membuat nilai absolut lebih tinggi daripada siklus nyata.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6A. Rujukan: Heywood (2018), §5.4.3.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi parameter r_p dan r_c di dalam suku pangkat r_c^k.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh pembagian fraksi kalor q_in,v versus q_in,p</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan efisiensi ketika lebih banyak bahan bakar terbakar mendekati TMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran η_Dual dan P_max saat rasio kalor volume konstan ditingkatkan.</p>
  <h4>Poin bahasan</h4><p>Meningkatkan q_in,v menaikkan η_Dual tetapi juga mendorong P_max lebih tinggi (dan risiko suara kasar/NOx meningkat).</p>
  <h4>Definisi &amp; notasi</h4><p>x_v = q_in,v / q_in fraksi pembakaran volume konstan [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada total q_in tetap, memajukan waktu injeksi menambah x_v (meningkatkan η_Dual) tetapi harus dijaga agar P_max ≤ P_batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan pembakaran ke dekat TMA (misal menaikkan r_p dari 1,2 ke 1,8 pada q_in sama) menaikkan efisiensi termal sekaligus memperbesar beban mekanis dan suhu puncak (memicu NOx lebih tinggi). Latihan: mengapa pabrikan diesel sering memundurkan sedikit timing injeksi meski efisiensi turun 1%? (jawaban: untuk menekan suhu puncak ruang bakar dan emisi NOx).</p>
  <h4>Batas Cakupan</h4><p>Analisis ini tidak menghitung perubahan laju perpindahan kalor ke dinding silinder.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6B. Rujukan: Heywood (2018), §5.4.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira memajukan waktu pengapian/injeksi selamanya meningkatkan efisiensi tanpa batas.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh rasio kompresi dan rasio ekspansi terhadap P_max</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kurva desain mesin modern berbatas kekuatan struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan siklus Dual untuk mengoptimalkan efisiensi di bawah kendala P_max ≤ 160 bar.</p>
  <h4>Poin bahasan</h4><p>Hubungan P₃ = P₁·r^k·r_p; trade-off antara r tinggi (kompresi baik) dan r_p terbatas (tahan tekanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas struktural blok mesin P_max [bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas P_max tetap, saat r dinaikkan maka r_p maksimum yang diizinkan otomatis turun sesuai r_p = P_max / (P₁·r^k).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P₁ = 1,5 bar (turbo) dan P_max dibatasi 150 bar dengan k = 1,4: pada r = 14, P₂ = 60,4 bar sehingga r_p maksimal 2,48. Pada r = 18, P₂ = 85,8 bar sehingga r_p maksimal turun menjadi 1,75. Latihan: hitung P₂ untuk r = 16, P₁ = 1,5 bar, k = 1,4 (jawaban: 72,8 bar).</p>
  <h4>Batas Cakupan</h4><p>Pada mesin turbo modern, peningkatan tekanan boost P₁ langsung menaikkan P₂ dan P_max.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6B–6C. Rujukan: Heywood (2018), §5.4.3.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan boost turbo tanpa menyesuaikan rasio kompresi atau batas P_max kepala silinder.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi Otto, Dual, dan Diesel pada peta T–S</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan ketiga siklus klasik dalam satu kerangka visual terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan efisiensi ketiga siklus pada basis r sama dan basis P_max sama.</p>
  <h4>Poin bahasan</h4><p>Basis r sama &amp; q_in sama: η_Otto &gt; η_Dual &gt; η_Diesel. Basis P_max sama &amp; q_in sama: η_Diesel &gt; η_Dual &gt; η_Otto.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga basis pembanding baku: r sama, P_max sama, atau P_max &amp; T_max sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu nyatakan basis perbandingan (r sama atau P_max sama) sebelum mengurutkan keunggulan efisiensi antar-siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan &#x27;Diesel lebih efisien daripada Otto&#x27; bernilai benar pada kondisi mesin nyata (P_max terbatas dan r_Diesel &gt; r_Otto), tetapi bernilai salah bila keduanya dipaksa ber-rasio kompresi r yang identik. Latihan: siklus mana yang paling tepat menjadi referensi pemodelan awal mesin diesel penumpang modern? (jawaban: siklus Dual).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mengasumsikan seluruh siklus memiliki rasio ekspansi sama dengan rasio kompresi (sebelum masuk ke Atkinson/Miller Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok siklus simetris Bab 4–6 dan mengantar ke siklus ekspansi berlebih Bab 7. Rujukan: Heywood (2018), §5.4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi Otto dan Diesel tanpa menyebutkan basis perbandingan yang digunakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Siklus Atkinson dan Miller (Ekspansi Berlebih)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas siklus dengan rasio ekspansi lebih besar daripada rasio kompresi untuk memanen sisa energi gas buang.</p>
  <details>
  <summary><h3>A. Prinsip dasar ekspansi berlebih (over-expanded cycle)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan energi yang terbuang pada blowdown 4→1 siklus Otto dan cara memanfaatkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan termodinamika ketika rasio ekspansi r_e &gt; rasio kompresi r_c.</p>
  <h4>Poin bahasan</h4><p>Pada Otto, gas buang masih bertekanan tinggi (~4–6 bar) di TMB; siklus Atkinson membiarkan gas berekspansi hingga menyamai tekanan atmosfer P₁ (P₄ = P₁); penurunan suhu buang T₄.</p>
  <h4>Definisi &amp; notasi</h4><p>r_c = V₁/V₂ rasio kompresi efektif [-]; r_e = V₄/V₃ rasio ekspansi [-]; σ_e = r_e/r_c rasio over-expansion [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi efisiensi dari T₁, T₂, T₃, T₄ dengan T₂ = T₁·r_c^(k−1), T₄ = T₃/r_e^(k−1), q_in = c_v(T₃−T₂), dan q_out = c_p(T₄−T₁) saat ekspansi penuh ke P₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ekspansi lebih panjang (misal r_c = 10, r_e = 14) gas diekstrak lebih lama sehingga suhu gas buang turun dan efisiensi termal naik 3–5 poin persen dibandingkan Otto r = 10. Latihan: mengapa siklus Atkinson murni menghasilkan BMEP lebih rendah dibanding Otto? (jawaban: karena langkah isap efektif lebih pendek sehingga udara masuk lebih sedikit).</p>
  <h4>Batas Cakupan</h4><p>Ekspansi penuh hingga P₄ = P₁ pada beban penuh memerlukan silinder sangat besar sehingga kurang praktis secara mekanis tanpa sistem hibrida.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A dan 6E. Rujukan: Heywood (2018), §5.4.4; Pulkrabek (2004), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira siklus Atkinson menaikkan tenaga puncak sekaligus menaikkan efisiensi (justru kerapatan daya turun pada mesin NA).</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme asli James Atkinson vs simulasi katup modern</h3></summary>
  <p><strong>Catatan:</strong> Membedakan linkage mekanis rumit 1882 dari implementasi katup masuk tutup lambat (LIVC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mobil modern memakai profil poros bubungan (camshaft) untuk meniru Atkinson.</p>
  <h4>Poin bahasan</h4><p>Linkage multi-batang Atkinson asli (gerakan asimetris piston); pendekatan modern: membiarkan katup isap tetap terbuka selama awal langkah kompresi sehingga sebagian udara didorong kembali ke manifold (LIVC).</p>
  <h4>Definisi &amp; notasi</h4><p>LIVC (Late Intake Valve Closing); EIVC (Early Intake Valve Closing).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kompresi geometris tetap r_geom = r_e (misal 13:1), sedangkan r_c efektif dikendalikan oleh sudut penutupan katup isap θ_IVC.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin hibrida modern memiliki rasio geometris ekspansi 13,5:1, tetapi dengan menunda penutupan katup isap (LIVC) hingga ~60° setelah TMB, rasio kompresi efektif turun ke ~10:1 — menghindari knocking sambil tetap memanen ekspansi 13,5:1! Latihan: sebutkan satu keunggulan mekanis pendekatan LIVC dibanding linkage Atkinson asli (jawaban: konstruksi blok mesin jauh lebih sederhana, ringan, dan andal di putaran tinggi).</p>
  <h4>Batas Cakupan</h4><p>Dengan LIVC, bagian udara yang kembali ke intake manifold harus dikelola agar tidak mengganggu pengukuran sensor MAF.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A. Rujukan: Heywood (2018), §1.7.2 dan §5.4.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin mobil hibrida berlabel &#x27;Atkinson&#x27; memakai engkol bertautan rumit seperti mesin abad ke-19.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Miller: menggabungkan Atkinson dengan supercharger/turbo</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi penurunan daya/torsi siklus Atkinson menggunakan induksi paksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sinergi antara LIVC/EIVC dan tekanan boost pada mesin bensin maupun diesel modern.</p>
  <h4>Poin bahasan</h4><p>Tekanan boost menaikkan densitas udara masuk untuk memulihkan kerapatan daya (BMEP), sementara pendinginan intercooler + kompresi efektif rendah mencegah knocking.</p>
  <h4>Definisi &amp; notasi</h4><p>P_boost tekanan udara setelah kompresor dan intercooler [bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan boost dan r_e &gt; r_c, massa udara per siklus kembali setara atau melampaui Otto NA, sementara suhu akhir kompresi T₂ tetap terkendali rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak mesin turbo bensin efisiensi tinggi modern (seperti siklus Miller) memakai r_e ≈ 12:1–12,5:1 dipadukan boost turbo ringan untuk meraih efisiensi puncak ~38–40%. Latihan: apa fungsi utama intercooler pada siklus Miller? (jawaban: membuang panas akibat kompresi turbo agar T₁ tetap rendah dan knocking tidak muncul).</p>
  <h4>Batas Cakupan</h4><p>Respons turbo (turbo lag) menjadi tantangan tersendiri pada putaran rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7B. Rujukan: Heywood (2018), §1.7.3 dan §5.4.4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan siklus Miller dengan mesin turbocharged biasa tanpa pengaturan penutupan katup isap awal/lambat.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip termodinamika Atkinson/Miller pada zona beban optimal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa Atkinson sangat ideal ketika dipasangkan dengan motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bagaimana motor listrik menutupi kelemahan torsi rendah mesin Atkinson.</p>
  <h4>Poin bahasan</h4><p>Kelemahan torsi rpm rendah Atkinson ditutup oleh torsi instan motor listrik; mesin bakar dapat sering dimatikan atau dioperasikan hanya di zona BSFC minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>HEV (Hybrid Electric Vehicle); BSFC island (pulau efisiensi terbaik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam transmisi e-CVT/power-split hibrida, putaran mesin dilepas dari kecepatan roda sehingga selalu bekerja dekat titik efisiensi puncak (~40–41%).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mobil hibrida modern, efisiensi termal puncak mesin Atkinson menembus 40–41%, jauh di atas mesin bensin konvensional non-hibrida (~32–35%). Latihan: sebutkan dua alasan mengapa efisiensi total sistem hibrida lebih tinggi di jalan kota macet (jawaban: mesin dapat mati saat diam/melaju pelan, pengereman regeneratif, dan menghindari beban parsial rendah).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi bahasan pada prinsip termodinamika ekspansi berlebih dan penghindaran beban rendah; studi kasus kuantitatif penghematan bahan bakar arsitektur hibrida power-split dibahas pada Subbab 18B.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2D dan 7B. Rujukan: Heywood (2018), §1.7.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh efisiensi 40% pada mobil hibrida berasal dari baterai tanpa peran termodinamika ekspansi berlebih.</p>
  </details>
  <details>
  <summary><h3>E. Analisis batas: perbandingan rugi pemompaan Otto vs Atkinson</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keuntungan kedua siklus Atkinson selain ekspansi berlebih: berkurangnya throttling!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penundaan katup isap menggantikan peran katup throttle pada beban parsial.</p>
  <h4>Poin bahasan</h4><p>Untuk mendapatkan massa udara kecil, alih-alih mencekik intake (menciptakan vakum PMEP tinggi), katup isap dibuka lebar lalu ditutup lambat sehingga udara berlebih dikembalikan pada tekanan mendekati atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>PMEP rugi pemompaan [bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan luas loop pemompaan negatif pada diagram P–V beban rendah antara kontrol throttle murni vs kontrol LIVC.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengendalikan beban menggunakan LIVC memangkas rugi pemompaan beban parsial secara signifikan karena tekanan manifold dapat dijaga mendekati 1 bar (minim vakum!). Latihan: bagaimana peralihan mode dilakukan pada mesin modern yang dilengkapi VVT cerdas? (jawaban: masuk mode Atkinson/Miller pada beban ringan–menengah, kembali mendekati Otto pada akselerasi beban penuh).</p>
  <h4>Batas Cakupan</h4><p>Profil cam tetap tunggal tanpa VVT tidak dapat memberikan kompromi terbaik di seluruh rentang rpm.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4E dan 7B. Rujukan: Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap siklus Atkinson hanya bekerja melalui langkah ekspansi tanpa menyadari peran penurunan PMEP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pertukaran Gas, Katup, dan Siklus Terbuka Aktual</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninggalkan asumsi siklus tertutup menuju proses aktual menghisap udara segar dan membuang gas pembakaran melewati katup.</p>
  <details>
  <summary><h3>A. Diagram timing katup (valve timing): lead, lag, dan overlap</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sudut bukaan IVO, IVC, EVO, dan EVC di sekitar TMA dan TMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi bukaan katup dan durasi overlap dalam derajat sudut engkol.</p>
  <h4>Poin bahasan</h4><p>IVO sebelum TMA; IVC sesudah TMB (memanfaatkan inersia udara masuk); EVO sebelum TMB (blowdown); EVC sesudah TMA; valve overlap untuk membantu pembilasan sisa gas.</p>
  <h4>Definisi &amp; notasi</h4><p>IVO/IVC (Intake Valve Open/Close); EVO/EVC (Exhaust Valve Open/Close).</p>
  <h4>Rumus &amp; prosedur</h4><p>Durasi overlap = sudut IVO (sebelum TMA) + sudut EVC (sesudah TMA). Durasi isap = 180° + IVO + IVC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika IVO = 15° BTDC, IVC = 45° ABDC, EVO = 50° BBDC, dan EVC = 10° ATDC, maka durasi overlap = 15° + 10° = 25° engkol, sedangkan total durasi bukaan katup isap = 180° + 15° + 45° = 240°. Latihan: hitung total durasi bukaan katup buang (jawaban: 180° + 50° + 10° = 240°).</p>
  <h4>Batas Cakupan</h4><p>Overlap terlalu besar pada putaran rendah memicu kembalinya gas buang ke intake sehingga idle tidak stabil.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1D dan 4E. Rujukan: Heywood (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup isap terbuka tepat di TMA dan tertutup tepat di TMB.</p>
  </details>
  <details>
  <summary><h3>B. Aliran melewati katup dan parameter Mach index</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana luas tirai katup membatasi kemampuan mesin bernapas di rpm tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas tirai katup dan kecepatan aliran gas melewati celah katup.</p>
  <h4>Poin bahasan</h4><p>Area tirai katup A_curtain = π·D_v·L_v; hambatan aliran pada kecepatan tinggi memicu choking; batas Mach index Z ≈ 0,55–0,60.</p>
  <h4>Definisi &amp; notasi</h4><p>D_v diameter kepala katup [m]; L_v angkat katup maksimum [m]; c kecepatan suara udara masuk [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas katup ganda (4-katup/silinder) memberi area aliran efektif ~20–30% lebih besar dibanding 2-katup/silinder pada bore yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bore B = 0,085 m, tata letak 4 katup per silinder memungkinkan kepala katup yang lebih ringan sehingga pegas mampu menutup tanpa valve float pada rpm jauh lebih tinggi. Latihan: mengapa efisiensi volumetrik η_v selalu mulai turun setelah melewati putaran torsi puncak? (jawaban: karena rugi gesek dan pencekikan aliran di celah katup naik tajam secara kuadratik terhadap kecepatan).</p>
  <h4>Batas Cakupan</h4><p>Aliran melewati katup bersifat berdenyut dan tak tunak, sehingga koefisien debit C_d diukur lewat uji flow-bench.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 8A. Rujukan: Heywood (2018), §6.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar diameter katup terus-menerus tanpa memperhitungkan jarak dinding silinder (valve shrouding) selalu menaikkan debit.</p>
  </details>
  <details>
  <summary><h3>C. Efek resonansi akustik dan ram tuning pada intake manifold</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara gelombang tekanan digunakan untuk mendorong η_v melampaui 100% tanpa turbo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip panjang saluran masuk (runner length) untuk mengoptimalkan torsi rpm tertentu.</p>
  <h4>Poin bahasan</h4><p>Panjang runner panjang menguatkan torsi putaran rendah; runner pendek menguatkan daya putaran tinggi; sistem intake geometri variabel (VIS/DISA).</p>
  <h4>Definisi &amp; notasi</h4><p>L_r panjang runner intake [m]; f_Helmholtz frekuensi resonansi ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gelombang tekanan negatif dari awal isap memantul di plenum menjadi gelombang positif yang tiba tepat sebelum IVC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin aspirasi alami modern, intake manifold panjang ter-tune sering mampu menghasilkan efisiensi volumetrik η_v mencapai 103–108% di sekitar putaran torsi puncak. Latihan: mengapa mesin balap F1/MotoGP memakai intake corong super pendek? (jawaban: karena dirancang untuk puncak resonansi di rpm sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Manfaat ram tuning hanya bekerja efektif dalam pita putaran yang sempit kecuali memakai katup plenum variabel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 8B. Rujukan: Heywood (2018), §6.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang dan bentuk intake manifold tidak berpengaruh terhadap kurva torsi mesin.</p>
  </details>
  <details>
  <summary><h3>D. Gas sisa (residual gas fraction) dan efek EGR internal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi gas bekas pembakaran yang tertinggal di ruang sisa saat akhir langkah buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rasio kompresi, tekanan manifold, dan overlap dengan fraksi gas sisa f_r.</p>
  <h4>Poin bahasan</h4><p>Pengenceran campuran segar oleh gas sisa menurunkan suhu pembakaran dan kecepatan nyala api, sekaligus menekan risiko knocking dan NOx pada beban parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>f_r = m_residual / m_total fraksi massa gas sisa [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_r tipikal berkisar 3–6% pada beban penuh dan dapat melonjak hingga 15–25% pada beban sangat rendah/idle.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban penuh (throttle terbuka), tekanan udara masuk tinggi mendorong hampir seluruh gas buang keluar sehingga f_r rendah. Pada idle bervakum dalam, gas buang justru terisap balik ke intake selama overlap, meningkatkan f_r dan kadang membuat putaran idle pincang. Latihan: bagaimana rasio kompresi tinggi memengaruhi f_r? (jawaban: mengecilkan volume ruang sisa V_c sehingga f_r cenderung turun).</p>
  <h4>Batas Cakupan</h4><p>Resirkulasi gas buang sengaja (EGR eksternal) dikendalikan oleh katup khusus dan pendingin EGR.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8A. Rujukan: Heywood (2018), §6.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang silinder 100% kosong dari gas bekas sebelum udara segar mulai masuk.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kerugian siklus terbuka: loop atas vs loop bawah</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan analisis langkah kerja (gross) dan langkah pertukaran gas (pumping).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung IMEP bersih dari diagram P–V lengkap 4-langkah.</p>
  <h4>Poin bahasan</h4><p>Loop searah jarum jam (positif, gross work); loop berlawanan arah jarum jarum (negatif, pumping work); perubahan loop bawah saat turbocharging positif (P_intake &gt; P_exhaust).</p>
  <h4>Definisi &amp; notasi</h4><p>IMEP_net = IMEP_gross + IMEP_pump (di mana IMEP_pump negatif saat P_isap &lt; P_buang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan ∫P dV dari 0° sampai 720° engkol untuk memperoleh kerja bersih satu siklus penuh 4-langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila IMEP_gross = 9,5 bar, PMEP = −0,5 bar, dan FMEP = 1,2 bar, maka IMEP_net = 9,0 bar dan BMEP = 7,8 bar. Latihan: dapatkah loop pemompaan menjadi positif pada mesin turbo? (jawaban: ya, bila tekanan boost intake lebih tinggi daripada tekanan balik turbin buang).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan loop bawah akurat memerlukan sensor tekanan cepat resolusi sudut engkol (0,5°–1° CA).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2B, 4E, dan 8A–8D. Rujukan: Heywood (2018), §2.5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan absolut luas loop atas dan loop bawah pada diagram P–V.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Siklus Aktual versus Ideal: Lima Sumber Kerugian Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis kesenjangan efisiensi antara prediksi udara standar ideal (~60%) dan efisiensi mesin nyata (~30–42%).</p>
  <details>
  <summary><h3>A. Kerugian waktu (time loss): durasi pembakaran hingga sudut engkol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pembakaran yang tidak berlangsung seketika pada volume konstan di TMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sudut engkol 10–90% pembakaran (CA10–90) dan pemilihan MBT timing.</p>
  <h4>Poin bahasan</h4><p>Pembakaran nyata butuh 30°–50° engkol sehingga sudut P–V membulat di puncak; definisi MBT (Maximum Brake Torque) timing; kompromi pengapian terlalu maju vs terlalu mundur.</p>
  <h4>Definisi &amp; notasi</h4><p>CA50 lokasi sudut engkol saat 50% bahan bakar telah terbakar (optimal umumnya 8°–10° ATDC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan waktu pengapian agar CA50 berada sekitar 8°–10° sesudah TMA untuk memaksimalkan kerja ekspansi tanpa memicu tekanan puncak berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pembakaran bensin dipicu terlambat (retard) 15°, puncak tekanan jatuh di volume yang sudah membesar sehingga efisiensi turun ~4–6 poin persen dan suhu gas buang melonjak. Latihan: mengapa busi harus dinyalakan sebelum TMA (misal 15°–25° BTDC)? (jawaban: agar waktu tunda inisiasi dan perambatan muka api mencapai puncaknya tepat setelah TMA).</p>
  <h4>Batas Cakupan</h4><p>Pada beban tinggi rawan knocking, ECU terpaksa memundurkan pengapian dari titik MBT.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A dan 6C. Rujukan: Heywood (2018), Bab 5 dan 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira busi dinyalakan tepat saat piston berada di TMA (0° engkol).</p>
  </details>
  <details>
  <summary><h3>B. Kerugian perpindahan kalor dinding (heat loss)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi besar energi kimia yang hilang ke air pendingin radiator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran rasio luas permukaan terhadap volume (S/V) dan korelasi Woschni.</p>
  <h4>Poin bahasan</h4><p>Sekitar 20–30% energi bahan bakar hilang sebagai panas ke dinding silinder, kepala silinder, dan piston; pentingnya pendinginan mencegah leleh logam vs kerugian termal.</p>
  <h4>Definisi &amp; notasi</h4><p>S/V rasio luas permukaan ruang bakar terhadap volumenya [m⁻¹]; h_c koefisien konveksi gas–dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kerugian panas turun bila ukuran silinder makin besar (S/V ∝ 1/B mengecil) — alasan mesin diesel kapal raksasa meraih efisiensi &gt; 50%!</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel kapal laut ber-bore 0,90 m memiliki S/V 10× lebih kecil dibandingkan mesin mobil bore 0,09 m sehingga fraksi kalor terbuang ke dinding jauh lebih sedikit, mendorong efisiensi termal melampaui 50%. Latihan: mengapa mesin dengan bore sangat kecil (misal mesin potong rumput) sangat tidak efisien? (jawaban: rasio S/V sangat besar sehingga mayoritas kalor cepat hilang ke dinding).</p>
  <h4>Batas Cakupan</h4><p>Korelasi Woschni memerlukan kalibrasi konstanta gas terhadap jenis ruang bakar spesifik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3C. Rujukan: Heywood (2018), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh panas yang terbuang ke radiator bisa langsung diubah menjadi daya poros dengan melepas sistem pendingin (justru membuat logam meleleh dan memicu knocking).</p>
  </details>
  <details>
  <summary><h3>C. Kerugian blowdown dan pembukaan katup buang dini (exhaust loss)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengorbanan sedikit langkah ekspansi demi membuang gas bertekanan tinggi sebelum TMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bentuk sudut kanan bawah diagram P–V aktual akibat EVO sebelum TMB.</p>
  <h4>Poin bahasan</h4><p>Katup buang dibuka 40°–60° BBDC agar tekanan dalam silinder turun mendekati atmosfer saat piston mulai naik; kompromi rugi ekspansi vs penurunan kerja langkah buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Blowdown: pelepasan gas cepat sonic/subsonic saat awal bukaan katup buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penurunan sudut bawah P–V ideal (tegak lurus di TMB) dengan kurva membulat aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuka katup buang terlalu lambat (tepat di TMB) memang menambah sedikit kerja ekspansi, tetapi memaksa piston mendorong gas bertekanan 4 bar ke atas selama langkah buang sehingga rugi bersih meningkat. Latihan: komponen tambahan apa yang dapat memanen energi gas blowdown ini? (jawaban: turbocharger atau turbin pemulih energi buang).</p>
  <h4>Batas Cakupan</h4><p>Sisa entalpi gas buang masih membawa ~30–40% dari total energi bahan bakar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8A dan 8E. Rujukan: Heywood (2018), Bab 5 dan 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi panas knalpot dapat dengan mudah dikonversi 100% menjadi listrik.</p>
  </details>
  <details>
  <summary><h3>D. Kerugian kebocoran (blowby), celah mati (crevice), dan pembakaran tak sempurna</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bahan bakar yang gagal terbakar optimal dan lolos melewati ring piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kontribusi crevice volume terhadap emisi hidrokarbon dan rugi efisiensi.</p>
  <h4>Poin bahasan</h4><p>Gas tak terbakar terperangkap di celah antara piston dan dinding di atas ring teratas (crevice volume) tempat api padam; kebocoran blowby ke crankcase (~0,5–1,5% massa).</p>
  <h4>Definisi &amp; notasi</h4><p>η_c efisiensi pembakaran (tipikal 95–98% pada bensin stoikiometri, 98–99% pada diesel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerugian bersih = (1 − η_c)·Q_in. Pada campuran kaya (λ &lt; 0,9), η_c jatuh tajam akibat kekurangan oksigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pengemudi menginjak pedal penuh pada mobil bensin lama yang memperkaya campuran ke λ = 0,85 demi pendinginan dan daya, sekitar 10–15% bensin tidak terbakar sempurna (keluar sebagai CO dan HC). Latihan: bagaimana desain piston modern menekan rugi crevice? (jawaban: menaikkan posisi top ring lebih dekat ke mahkota piston untuk memperkecil celah mati).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan persis antara crevice dan quenching dinding memerlukan diagnostik optik laser.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E. Rujukan: Heywood (2018), Bab 9 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi pembakaran selalu 100% pada campuran kaya.</p>
  </details>
  <details>
  <summary><h3>E. Neraca energi Sankey lengkap mesin pembakaran dalam</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ke mana perginya 100% energi kimia bahan bakar dalam satu diagram alir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun neraca energi lengkap (daya poros, pendingin, gas buang, gesekan, radiasi).</p>
  <h4>Poin bahasan</h4><p>Bensin modern (~32–38% daya poros; ~25–30% pendingin; ~30–35% gas buang; ~5–8% gesekan/radiasi). Diesel modern (~40–45% daya poros; ~20–25% pendingin; ~25–32% gas buang; ~5–8% gesekan).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ Energi masuk = Ẇ_b + Q̇_coolant + Q̇_exhaust + Q̇_misc.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi neraca energi: pastikan jumlah seluruh pos keluaran dalam % tepat sama dengan 100% (atau kW bahan bakar ṁ_f·Q_LHV).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin mobil berdaya poros 60 kW dengan efisiensi 35% mengonsumsi energi bahan bakar sebesar 60/0,35 = 171,4 kW. Sekitar ~55 kW dibuang lewat knalpot, ~46 kW lewat radiator, dan ~10 kW lewat radiasi/oli/lain-lain. Latihan: hitung total kalor yang harus dibuang radiator jika daya poros 100 kW, η_f = 40%, dan porsi pendingin 24% dari bahan bakar (jawaban: 60 kW).</p>
  <h4>Batas Cakupan</h4><p>Sebagian daya gesekan (FMEP) juga akhirnya berubah menjadi panas yang dibuang melalui sistem pendingin dan oli.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 9. Rujukan: Heywood (2018), Bab 12 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kembali daya gesekan FMEP ke atas rugi pendingin tanpa menyadari sebagian sudah termasuk di dalamnya (double counting).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Termokimia Dasar Pembakaran dan Nilai Kalor Bahan Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perhitungan stoikiometri reaksi pembakaran hidrokarbon, rasio udara–bahan bakar, dan penentuan energi kalor Q_in.</p>
  <details>
  <summary><h3>A. Persamaan reaksi stoikiometri hidrokarbon C_aH_bO_c</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kebutuhan oksigen dan udara untuk pembakaran sempurna bahan bakar cair maupun gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien stoikiometri a_s dan rasio udara–bahan bakar massa AFR_st.</p>
  <h4>Poin bahasan</h4><p>Komposisi udara kering pendekatan teknik: 21% O₂ dan 79% N₂ (3,76 mol N₂ per 1 mol O₂); persamaan C_aH_b + (a + b/4)(O₂ + 3,76 N₂) → a CO₂ + (b/2) H₂O + 3,76(a + b/4) N₂.</p>
  <h4>Definisi &amp; notasi</h4><p>AFR_st = m_udara / m_bahan_bakar [-]; M_udara ≈ 28,97 kg/kmol; M_C = 12, M_H = 1, M_O = 16, M_N = 14.</p>
  <h4>Rumus &amp; prosedur</h4><p>a_s = a + b/4 − c/2. AFR_st = [ 4,76 · a_s · 28,97 ] / (12a + b + 16c).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk isooktana C₈H₁₈ (model bensin): a_s = 8 + 18/4 = 12,5 mol O₂/mol bahan bakar. Massa udara = 4,76 × 12,5 × 28,97 = 1.723,7 g; massa C₈H₁₈ = 96 + 18 = 114 g; sehingga AFR_st = 1.723,7 / 114 = 15,12:1 (bensin komersial dengan aromatik/etanol ≈ 14,7:1). Latihan: hitung AFR_st untuk metana CH₄ (jawaban: 17,24:1; bila memakai massa molar gas murni M_O₂=32 dan M_N₂=28 diperoleh 17,16:1).</p>
  <h4>Batas Cakupan</h4><p>Persamaan di atas mengasumsikan pembakaran sempurna tanpa disosiasi maupun pembentukan CO/NOx.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E. Rujukan: Turns (2012), Bab 2; Heywood (2018), §3.4.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 3,76 mol N₂ sehingga hanya menghitung massa oksigen murni alih-alih udara.</p>
  </details>
  <details>
  <summary><h3>B. Campuran kaya, miskin, rasio ekuivalensi (φ), dan λ</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua notasi standar industri yang sering saling tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara tepat antara AFR, rasio ekuivalensi φ, dan faktor kelebihan udara λ.</p>
  <h4>Poin bahasan</h4><p>Definisi λ = AFR / AFR_st dan φ = 1/λ = AFR_st / AFR; campuran kaya (φ &gt; 1, λ &lt; 1); stoikiometri (φ = λ = 1); campuran miskin (φ &lt; 1, λ &gt; 1).</p>
  <h4>Definisi &amp; notasi</h4><p>φ rasio ekuivalensi [-]; λ excess air factor [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu konvensi: λ &gt; 1 berarti LEAN (kelebihan udara), sedangkan φ &gt; 1 berarti RICH (kelebihan bahan bakar).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin bensin membakar pada AFR = 13,2 dengan AFR_st = 14,7, maka λ = 13,2 / 14,7 = 0,898 (10,2% kaya) dan φ = 1 / 0,898 = 1,114. Latihan: hitung AFR aktual bila mesin diesel bekerja miskin pada λ = 1,8 dengan AFR_st = 14,5 (jawaban: 26,1:1).</p>
  <h4>Batas Cakupan</h4><p>Pada knalpot mesin modern, sensor O₂ wideband membaca nilai λ secara langsung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10A. Rujukan: Heywood (2018), §2.9.</p>
  <h4>Kesalahan umum</h4><p>Menukar arti λ dan φ sehingga menyetel campuran kaya padahal yang dibutuhkan adalah campuran miskin.</p>
  </details>
  <details>
  <summary><h3>C. Nilai kalor bawah (LHV) vs nilai kalor atas (HHV)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan status fasa air hasil pembakaran saat menghitung energi kalor masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih LHV untuk mesin pembakaran dalam dan menghubungkannya dengan efisiensi termal.</p>
  <h4>Poin bahasan</h4><p>HHV mengasumsikan uap air hasil pembakaran mengembun menjadi cair; LHV mengasumsikan air keluar tetap berupa uap panas (kondisi nyata knalpot mesin); selisih ≈ 2.442 kJ/kg air.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_LHV (Lower Heating Value) [MJ/kg]; Q_HHV (Higher Heating Value) [MJ/kg].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam seluruh perhitungan efisiensi mesin bakar (Otto, Diesel, turbin gas), selalu gunakan Q_LHV karena uap air tidak dikondensasikan di knalpot.</p>
  <h4>Contoh &amp; latihan</h4><p>Bensin memiliki Q_LHV ≈ 44,0 MJ/kg dan Q_HHV ≈ 47,3 MJ/kg; solar Q_LHV ≈ 42,5 MJ/kg; etanol Q_LHV ≈ 26,9 MJ/kg (jauh lebih rendah sehingga butuh injeksi volume lebih besar untuk daya sama). Latihan: hitung massa etanol murni yang dibutuhkan untuk menyamai energi 1 kg bensin (jawaban: 44,0/26,9 ≈ 1,64 kg).</p>
  <h4>Batas Cakupan</h4><p>Di Amerika Serikat, sebagian publikasi lama masih mencantumkan HHV sehingga efisiensi mesin tampak lebih rendah dibanding standar ISO Eropa (LHV).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2D dan 10A. Rujukan: Turns (2012), Bab 2; Heywood (2018), §3.5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi dua mesin di mana satu dihitung berbasis LHV dan satu lagi berbasis HHV.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan energi campuran udara–bahan bakar dengan q_in siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan termokimia bahan bakar dengan besaran q_in [kJ/kg udara] pada Bab 4–6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai kalor spesifik q_in masuk ke silinder dari LHV dan AFR.</p>
  <h4>Poin bahasan</h4><p>Pada campuran stoikiometri bensin (AFR = 14,7, LHV = 44 MJ/kg), 1 kg udara dicampur 1/14,7 = 0,068 kg bensin → energi kimia per kg campuran ≈ 2.800 kJ/kg (dikoreksi η_c dan sisa gas menjadi ~1.200–2.000 kJ/kg).</p>
  <h4>Definisi &amp; notasi</h4><p>q_in = (η_c · Q_LHV) / (1 + AFR) [kJ/kg campuran segar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi q_in realistis (dengan memasukkan fraksi gas sisa f_r) ke analisis Otto/Diesel untuk memprediksi T₃ dan P₃ yang masuk akal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bensin (Q_LHV = 44.000 kJ/kg, AFR = 14,7, η_c = 0,95, f_r = 0,10): q_in = 0,95 × 44.000 × (1 − 0,10) / 15,7 = 2.396 kJ/kg campuran. Latihan: hitung q_in untuk mesin diesel pada λ = 1,6 (AFR = 23,2, Q_LHV = 42.500 kJ/kg, η_c = 0,98, f_r = 0,05) (jawaban: 1.635 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Suhu puncak adiabatik aktual tetap lebih rendah dari hasil c_v konstan akibat kenaikan c_v(T) dan disosiasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4A dan 10C. Rujukan: Heywood (2018), §5.3–5.5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan Q_LHV = 44.000 kJ/kg langsung sebagai q_in per kg udara tanpa membaginya dengan (1 + AFR).</p>
  </details>
  <details>
  <summary><h3>E. Stoikiometri dan densitas energi volumetrik bahan bakar alternatif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik stoikiometri dan nilai kalor bahan bakar rendah karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penggantian bahan bakar terhadap AFR, q_in, dan efisiensi volumetrik.</p>
  <h4>Poin bahasan</h4><p>Etanol (mengandung oksigen sehingga AFR_st ≈ 9,0); biodiesel (AFR_st ≈ 12,5, LHV ≈ 37 MJ/kg); hidrogen H₂ (AFR_st ≈ 34,3, LHV ≈ 120 MJ/kg, tetapi densitas gas sangat rendah sehingga mengurangi η_v jika port-injected).</p>
  <h4>Definisi &amp; notasi</h4><p>Kandungan oksigen dalam rumus C_aH_bO_c menurunkan kebutuhan udara stoikiometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus AFR_st umum 10A untuk menghitung kebutuhan udara setiap bahan bakar terbarukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun hidrogen memiliki LHV per massa hampir 3× bensin (120 vs 44 MJ/kg), pada mesin port-injected H₂ menempati ~30% volume silinder sehingga kerapatan daya turun dibanding bensin kecuali memakai direct injection. Latihan: mengapa biodiesel menghasilkan sedikit penurunan tenaga dibanding solar murni pada volume injeksi sama? (jawaban: LHV biodiesel lebih rendah, ~37 vs 42,5 MJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas stoikiometri AFR_st, oksigen terikat, dan pengaruh terhadap efisiensi volumetrik; evaluasi LHV campuran (E85/E20), penyesuaian lebar pulsa injektor, dan e-fuel dibahas pada Subbab 18D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10A–10C. Rujukan: Turns (2012), Bab 17; Heywood (2018), §1.11.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin bensin dapat langsung menenggak 100% etanol tanpa memodifikasi lebar pulsa injektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pembakaran Premixed (SI) dan Difusi (CI) Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan gambaran fisik kualitatif tentang perbedaan fundamental cara nyala api merambat pada mesin bensin versus diesel.</p>
  <details>
  <summary><h3>A. Struktur muka api premixed laminar dan turbulen pada mesin SI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran turbulensi (tumble dan swirl) dalam mempercepat pembakaran bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kecepatan api turbulen S_T dengan kemampuan mesin berputar di rpm tinggi.</p>
  <h4>Poin bahasan</h4><p>Kecepatan api laminar bensin hanya ~0,4 m/s (terlalu lambat untuk 6.000 rpm!); turbulensi aliran masuk melipat muka api hingga S_T mencapai 5–20 m/s dan naik hampir sebanding dengan rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>S_L kecepatan api laminar [m/s]; S_T kecepatan api turbulen [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>S_T ≈ S_L + u&#x27; (u&#x27; intensitas fluktuasi turbulensi, ∝ S̄_p). Ini menjelaskan mengapa durasi sudut engkol pembakaran hampir konstan saat rpm berubah!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika api hanya merambat pada kecepatan laminar 0,4 m/s melintasi silinder radius 0,04 m, butuh waktu 0,10 detik — padahal pada 6.000 rpm satu langkah usaha hanya berlangsung 0,005 detik (5 milidetik)! Latihan: apa yang terjadi pada S_L saat campuran dibuat sangat miskin (λ &gt; 1,3)? (jawaban: S_L turun tajam dan api mudah padam/misfire).</p>
  <h4>Batas Cakupan</h4><p>Desain ruang bakar pent-roof modern sengaja menciptakan pusaran tumble kuat selama langkah kompresi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A. Rujukan: Heywood (2018), Bab 9; Turns (2012), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan putaran mesin 2× membutuhkan waktu pembakaran 2× lebih panjang dalam derajat engkol.</p>
  </details>
  <details>
  <summary><h3>B. Tahapan pembakaran mesin diesel (tunda, premixed, difusi, afterburning)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan empat fase laju pelepasan panas (heat release rate) dari awal injeksi hingga akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lonjakan tekanan awal (premixed spike) dan pembakaran difusi terkendali.</p>
  <h4>Poin bahasan</h4><p>Fase 1: Ignition delay (penguapan &amp; pencampuran); Fase 2: Premixed combustion (laju pelepasan panas cepat, pemicu bunyi diesel &amp; NOx); Fase 3: Mixing-controlled diffusion; Fase 4: Late combustion.</p>
  <h4>Definisi &amp; notasi</h4><p>HRR (Heat Release Rate) dQ/dθ [J/°CA] laju pelepasan panas per derajat engkol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk ideal HRR diesel menekan lonjakan premixed melalui pilot injection agar suara halus dan emisi NOx rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem injeksi common-rail modern, suntikan kecil awal (pilot injection) menyalakan sedikit bahan bakar sebelum injeksi utama (main injection), memangkas tunda pengapian dan menghilangkan bunyi &#x27;nglitik&#x27; kasar mesin diesel lama. Latihan: pada fase mana jelaga (soot) paling banyak terbentuk di ruang bakar diesel? (jawaban: di inti semprotan kaya bahan bakar saat pembakaran difusi).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci evaporasi tetesan membutuhkan CFD DPM (dijelaskan di Buku 12 Bab 15D).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5E. Rujukan: Heywood (2018), Bab 10; Turns (2012), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh bahan bakar diesel terbakar seragam dalam satu muka api tipis seperti bensin.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Wiebe untuk memodelkan fraksi massa terbakar x_b(θ)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan fungsi empiris berbentuk S untuk menyimulasikan pembakaran nyata di dalam siklus termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi massa terbakar x_b(θ) menggunakan parameter efisiensi a dan bentuk m.</p>
  <h4>Poin bahasan</h4><p>x_b(θ) = 1 − exp[−a·((θ − θ₀)/Δθ)^(m+1)]; nilai tipikal a = 5 dan m = 2; kurva S halus dari θ₀ hingga θ₀ + Δθ.</p>
  <h4>Definisi &amp; notasi</h4><p>θ₀ sudut mulai pembakaran [°]; Δθ durasi pembakaran [°]; a, m konstanta bentuk Wiebe.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada a = 5, tepat di akhir durasi (θ = θ₀ + Δθ), x_b = 1 − e^(−5) = 0,993 (99,3% telah terbakar).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk simulasi mesin bensin dengan θ₀ = −15° (BTDC), Δθ = 50°, a = 5, m = 2: tepat di titik tengah (θ = +10°, (θ−θ₀)/Δθ = 0,5), x_b = 1 − exp[−5×(0,5)³] = 1 − e^(−0,625) = 0,465 (46,5% sudah terbakar, mendekati CA50 optimal!). Latihan: cek nilai x_b pada awal durasi (θ = θ₀) (jawaban: 0,0).</p>
  <h4>Batas Cakupan</h4><p>Untuk pembakaran diesel yang memiliki puncak ganda (premixed + difusi), dipakai model Double-Wiebe.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A dan 11A–11B. Rujukan: Heywood (2018), §9.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira parameter durasi Δθ pada kurva Wiebe tetap bernilai 100% terbakar (tepatnya 99,3% untuk a = 5).</p>
  </details>
  <details>
  <summary><h3>D. Asal emisi utama: NOx, CO, HC, dan partikulat (soot)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan trade-off suhu puncak dan rasio λ dengan empat polutan gas buang utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dilema NOx–Soot pada mesin diesel dan peran jendela sempit λ = 1 pada catalytic converter.</p>
  <h4>Poin bahasan</h4><p>Kaitan kualitatif zona api premixed/difusi terhadap suhu lokal dan rasio λ: suhu tinggi dan oksigen berlebih memicu oksidasi nitrogen; kekurangan O₂ atau quenching memicu CO/HC; kantong kaya difusi memicu jelaga.</p>
  <h4>Definisi &amp; notasi</h4><p>TWC (Three-Way Catalyst) untuk bensin; DPF &amp; SCR untuk diesel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mesin bensin wajib mempertahankan λ = 1,00 ± 0,01 agar TWC mampu mengoksidasi CO/HC sekaligus mereduksi NOx secara serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Meningkatkan suhu pembakaran diesel memang mempermudah oksidasi jelaga (soot) dan menaikkan efisiensi, tetapi secara bersamaan mempercepat laju pembentukan NOx — inilah trade-off klasik NOx–PM dalam desain diesel. Latihan: mengapa TWC biasa tidak bisa dipakai langsung untuk mereduksi NOx pada mesin diesel? (jawaban: karena gas buang diesel selalu kaya oksigen/miskin, λ &gt; 1, sehingga menghalangi reaksi reduksi NOx).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kimia rinci Zeldovich, kurva Pareto NOx–PM, serta arsitektur perangkat pascaperawatan TWC, EGR, DPF, dan SCR dibahas khusus pada Bab 16 (Subbab 16A–16D).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10B. Rujukan: Heywood (2018), Bab 11; Turns (2012), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembakaran paling irit di atas suhu sangat tinggi juga menghasilkan gas buang paling bersih.</p>
  </details>
  <details>
  <summary><h3>E. Konsep pembakaran temperatur rendah (HCCI / RCCI) sebagai jembatan masa depan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan upaya menyatukan efisiensi tinggi Diesel dengan emisi rendah tanpa jelaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip penyalaan kompresi homogen (HCCI) dan tantangan kontrol waktunya.</p>
  <h4>Poin bahasan</h4><p>Campuran sangat miskin homogen dinyalakan serentak oleh kompresi di seluruh silinder; suhu puncak rendah menekan NOx dan soot secara bersamaan; tantangan utama kontrol timing saat beban berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>HCCI (Homogeneous Charge Compression Ignition).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsep menggabungkan pengisian pra-campur tanpa throttle (seperti diesel) dengan pembakaran cepat dekat TMA (seperti Otto).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin Mazda Skyactiv-X (SPCCI) memakai pendekatan praktis menggunakan busi sebagai pemicu kompresi terkendali untuk menjembatani celah antara bensin biasa dan HCCI penuh. Latihan: dua polutan apa yang sama-sama anjlok drastis pada mode HCCI? (jawaban: NOx dan partikulat/jelaga).</p>
  <h4>Batas Cakupan</h4><p>Kendala rentang beban sempit membatasi HCCI murni pada mesin produksi massal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11A–11D. Rujukan: Heywood (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira HCCI beroperasi tanpa busi di seluruh putaran dari idle hingga daya penuh secara mudah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Induksi Paksa: Turbocharging dan Supercharging Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan dampak menaikkan densitas udara masuk P₁ terhadap kurva MEP, batas termodinamika siklus, dan efisiensi sistem.</p>
  <details>
  <summary><h3>A. Perbedaan turbocharger vs supercharger mekanis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sumber penggerak kompresor: energi gas buang versus daya poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keuntungan efisiensi dan respons transien masing-masing metode induksi paksa.</p>
  <h4>Poin bahasan</h4><p>Turbocharger digerakkan turbin gas buang (memanen energi buang yang terbuang, ada turbo lag); supercharger mekanis digerakkan sabuk poros (respons instan, tapi menyerap sebagian daya poros).</p>
  <h4>Definisi &amp; notasi</h4><p>PR = P₂/P₁ rasio tekanan kompresor [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada induksi paksa, BMEP dapat melampaui 20–25 bar dibanding 10–13 bar pada mesin naturally aspirated.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan turbocharger memungkinkan mesin 1,5 L (downsizing) menyamai daya dan torsi mesin 2,4 L NA sambil memangkas rugi gesekan FMEP dan massa blok mesin. Latihan: mengapa turbocharger umumnya lebih hemat bahan bakar daripada supercharger mekanis? (jawaban: karena memanfaatkan sisa entalpi gas buang alih-alih menyedot daya langsung dari poros engkol).</p>
  <h4>Batas Cakupan</h4><p>Desain aerodinamika kompresor sentrifugal dan turbin dibahas pada cabang Turbomachinery.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 9C. Rujukan: Heywood (2018), §6.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira turbocharger menghasilkan boost penuh secara gratis tanpa sedikit pun menaikkan tekanan balik (backpressure) gas buang.</p>
  </details>
  <details>
  <summary><h3>B. Kenaikan suhu kompresi dan peran intercooler</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu udara keluar kompresor dan mengapa pendinginan charge air krusial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu setelah kompresor T_c dan peningkatan kerapatan udara akibat intercooler.</p>
  <h4>Poin bahasan</h4><p>Kompresi udara di kompresor menaikkan suhu secara adiabatik T_2c = T₁[1 + (PR^((k−1)/k) − 1)/η_c]; udara panas berdensitas rendah dan memicu knocking; efektivitas intercooler ε_IC.</p>
  <h4>Definisi &amp; notasi</h4><p>η_c efisiensi isentropik kompresor (tipikal 0,70–0,78); ε_IC efektivitas intercooler (tipikal 0,70–0,85).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_2c = T₁ · [ 1 + (PR^0,286 − 1) / η_c ]. T_after_IC = T_2c − ε_IC·(T_2c − T_amb).</p>
  <h4>Contoh &amp; latihan</h4><p>Udara 300 K dikompresi ke PR = 2,0 dengan η_c = 0,75: T_2c = 300 × [1 + (2^0,286 − 1)/0,75] = 300 × 1,292 = 387,6 K (114,5 °C!). Dengan intercooler ε_IC = 0,75 (T_amb = 300 K), udara turun ke 321,9 K (48,8 °C), menaikkan densitas +20,4%! Latihan: hitung T_2c jika PR = 1,5 dan η_c = 0,72 (jawaban: ≈ 351,2 K).</p>
  <h4>Batas Cakupan</h4><p>Intercooler juga menimbulkan sedikit penurunan tekanan (pressure drop ~5–15 kPa) pada saluran udara.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B dan 12A. Rujukan: Heywood (2018), §6.8.</p>
  <h4>Kesalahan umum</h4><p>Memasang turbo boost tinggi tanpa intercooler pada mesin bensin sehingga knocking langsung terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Kompromi rasio kompresi pada mesin turbo bensin vs diesel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mesin bensin turbo menurunkan r sedangkan diesel turbo dapat menahannya lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai hubungan antara tekanan boost, T₂ di akhir kompresi, dan batas knocking.</p>
  <h4>Poin bahasan</h4><p>Pada bensin turbo, r sering diturunkan dari ~10,5 menjadi ~9,0–9,5 (atau memakai Miller + GDI); pada diesel turbo, r diturunkan tipis (misal 18 → 15,5–16,5) demi membatasi P_max blok silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>P₂ = P_boost · r^k tekanan akhir kompresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan P_max = P_boost·r^k·r_p tidak melampaui batas struktural kepala silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menggandakan tekanan masuk P_boost dari 1 bar menjadi 2 bar pada r tetap, tekanan puncak ruang bakar P₃ nyaris berlipat ganda jika tidak disertai penyesuaian r atau pengurangan timing. Latihan: mengapa mesin diesel turbo menurunkan r dari 18 ke 16 meskipun tidak takut knocking bensin? (jawaban: untuk menjaga P_max dan beban mekanis blok mesin tetap dalam batas aman).</p>
  <h4>Batas Cakupan</h4><p>Penurunan r terlalu jauh pada diesel membuat mesin sulit menyala saat start-up dingin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4D, 6D, dan 12B. Rujukan: Heywood (2018), §6.8.</p>
  <h4>Kesalahan umum</h4><p>Memasang kit turbo boost tinggi langsung pada mesin NA ber-rasio kompresi 11:1 dengan bensin oktan rendah.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip downsizing dan pergeseran titik operasi pada peta BSFC</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mekanisme penghematan BBM di beban parsial melalui pengecilan kapasitas mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mesin kecil ber-turbo lebih hemat saat melaju santai di jalan raya.</p>
  <h4>Poin bahasan</h4><p>Pada kebutuhan daya jelajah tetap (misal 20 kW), mesin 1,5 L harus bekerja pada BMEP lebih tinggi (throttle lebih terbuka, PMEP lebih kecil, FMEP lebih kecil) dibanding mesin 2,5 L NA.</p>
  <h4>Definisi &amp; notasi</h4><p>Downsizing: pengecilan volume langkah disertai penambahan induksi paksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai BSFC pada peta mesin untuk titik daya jalan raya (misal 20 kW) antara mesin NA besar dan turbo kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan daya jelajah 20 kW, mesin 2,5 L NA bekerja di sudut beban sangat ringan dengan BSFC ~340 g/kW·j, sementara mesin 1,4 L turbo bekerja lebih dekat pulau efisiensi terbaiknya (~260 g/kW·j). Latihan: kapan keuntungan efisiensi mesin turbo downsizing justru menghilang? (jawaban: pada akselerasi beban penuh berkepanjangan saat ECU memperkaya campuran demi mencegah panas berlebih turbin).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada pembacaan peta BSFC dan penurunan PMEP pada daya jelajah tetap; integrasi downsizing ekstrem, mekanisme VCR, dan mitigasi LSPI dibahas pada Subbab 18C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2D dan 4E. Rujukan: Heywood (2018), §1.7.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin 1,5 L turbo selalu lebih irit di segala gaya berkendara dibanding mesin 2,0 L NA.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian boost: wastegate dan variable geometry turbo (VGT)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan boost berlebih (overboost) yang dapat menghancurkan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi katup wastegate pada bensin dan sudu variabel VGT pada diesel.</p>
  <h4>Poin bahasan</h4><p>Wastegate memotong sebagian gas buang melewati turbin saat target boost tercapai; VGT mengatur sudut sudu stator untuk respons cepat di rpm rendah dan aliran lega di rpm tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Wastegate (internal/eksternal); VGT (Variable Geometry Turbocharger).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih VGT pada diesel (suhu gas buang ~650–800 °C lebih ramah material) dan wastegate elektrik pada bensin (suhu buang ~900–1.050 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rpm rendah, VGT menyempitkan saluran gas buang sehingga kecepatan gas meningkat dan turbin cepat berputar menghasilkan torsi kuat tanpa menunggu putaran mesin tinggi. Latihan: mengapa teknologi VGT jauh lebih jarang pada mesin bensin dibanding diesel? (jawaban: karena suhu gas buang bensin jauh lebih tinggi sehingga membuat mekanisme sudu gerak rentan macet dan mahal).</p>
  <h4>Batas Cakupan</h4><p>VGT bensin khusus hanya dipakai pada mobil performa tinggi menggunakan paduan tahan panas eksotik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12A. Rujukan: Heywood (2018), §6.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira wastegate berada di saluran udara bersih masuk (sebenarnya katup pelepas udara bersih adalah blow-off valve).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Dinamika Piston–Engkol, Geometri Kinematik, dan Inersia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kinematika mekanisme engkol–peluncur, perhitungan volume sesaat silinder, gaya inersia bolak-balik, gaya samping piston, serta pengimbangan mesin multi-silinder.</p>
  <details>
  <summary><h3>A. Posisi, Kecepatan, dan Percepatan Piston</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kinematika eksak dan hampiran orde dua mekanisme engkol–peluncur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung posisi, kecepatan sesaat, dan percepatan piston sebagai fungsi sudut engkol.</p>
  <h4>Poin bahasan</h4><p>Definisi sudut engkol θ dari TMA; penurunan jarak pin piston s(θ); hampiran harmonik pertama dan kedua; rasio l/a; perbandingan kecepatan piston rata-rata dan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>a = jari-jari engkol (m); l = panjang batang hubung (m); R = l/a = rasio batang hubung terhadap jari-jari engkol; θ = sudut engkol (rad atau °); ω = kecepatan sudut engkol (rad/s); S̄_p = kecepatan piston rata-rata (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung ω = 2πN/60 dan R = l/a. 2. Posisi dari pusat poros engkol: s = a cos θ + √(l² − a² sin²θ). 3. Kecepatan hampiran: v_p ≈ ω a [sin θ + (1/(2R)) sin 2θ]. 4. Percepatan hampiran: a_p ≈ ω² a [cos θ + (1/R) cos 2θ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin B = L = 86 mm (a = 0,043 m), l = 0,1462 m (R = 3,40), N = 3.000 rpm (ω = 314,16 rad/s). Didapat S̄_p = 8,60 m/s, a_TMA ≈ 5.492,1 m/s², dan a_TMB ≈ -2.995,7 m/s². Latihan: Hitung a_TMA jika N dinaikkan ke 6.000 rpm (Jawaban: 21.968,6 m/s²).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sumbu silinder berpotongan tepat dengan pusat poros engkol (tanpa piston pin offset).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B dan 2A. Rujukan: Heywood (2018), §2.2; Pulkrabek (2004), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap percepatan maksimum terjadi pada θ = 90° (sebenarnya terjadi di TMA karena suku harmonik kedua positif).</p>
  </details>
  <details>
  <summary><h3>B. Volume Silinder Sesaat V(θ) dan Laju Perubahan dV/dθ</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri engkol–peluncur ke volume ruang bakar sebagai dasar pemodelan termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun profil volume silinder V(θ) dan turunannya dV/dθ di setiap derajat sudut engkol.</p>
  <h4>Poin bahasan</h4><p>Volume langkah V_d dan volume sisa V_c; rumus V(θ) sebagai fungsi cos θ dan sin θ; turunan analitik dV/dθ untuk simulasi siklus nol-dimensi; evaluasi simetri terhadap TMA.</p>
  <h4>Definisi &amp; notasi</h4><p>V_c = volume sisa (m³); V_d = volume langkah satu silinder (m³); B = diameter silinder (m); r_c = rasio kompresi; dV/dθ = laju perubahan volume per radian (m³/rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung V_d = (π/4)B²L dan V_c = V_d/(r_c − 1). 2. Jarak piston dari TMA: y(θ) = l + a − s(θ). 3. Volume sesaat: V(θ) = V_c + (π/4)B² y(θ). 4. Turunan dV/dθ = (π/4)B² a [sin θ + (a sin θ cos θ)/√(l² − a² sin²θ)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk B = L = 86 mm, r_c = 10,5, R = 3,40, didapat V_d = 499,56 cm³ dan V_c = 52,58 cm³. Pada θ = 90°, volume sesaat V(90°) = 339,93 cm³ (lebih besar dari V_c + 0,5 V_d akibat kemiringan batang hubung). Latihan: Hitung V(180°) (Jawaban: 552,14 cm³).</p>
  <h4>Batas Cakupan</h4><p>Volume ceruk katup dan celah piston (crevice volume) sudah termasuk dalam V_c nominal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13A. Menjadi masukan langsung untuk 17D. Rujukan: Heywood (2018), §2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira V(90°) tepat sama dengan setengah volume langkah ditambah volume sisa.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Gas, Gaya Inersia Bolak-Balik, dan Torsi Sesaat Engkol</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban total pada pin piston serta profil torsi keluaran sesaat selama 720° engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan gaya tekanan gas dan gaya inersia bolak-balik untuk menentukan torsi sesaat poros engkol.</p>
  <h4>Poin bahasan</h4><p>Massa bolak-balik ekivalen m_rec; gaya inersia F_i = −m_rec a_p; gaya gas F_g = (p − p_atm)A_p; superposisi gaya total; proyeksi tangensial ke lengan engkol menjadi torsi T(θ).</p>
  <h4>Definisi &amp; notasi</h4><p>m_rec = massa piston + pin + cincin + porsi ujung kecil batang hubung (kg); F_g = gaya gas (N); F_i = gaya inersia (N); T(θ) = torsi sesaat (N·m); β = sudut miring batang hubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung F_g = (p(θ) − p_atm)(π/4)B². 2. Hitung F_i = −m_rec a_p(θ). 3. Gaya aksial total: F_total = F_g + F_i. 4. Gaya batang hubung F_r = F_total / cos β. 5. Torsi sesaat: T(θ) = F_total · a · sin(θ + β)/cos β.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan m_rec = 0,45 kg pada kondisi 13A (N = 3.000 rpm, a_TMA = 5.492,1 m/s²), besar gaya inersia tarik di TMA mencapai F_i = 2.471,5 N (2,47 kN). Latihan: Jika tekanan gas langkah buang mendekati p_atm di TMA pada 6.000 rpm, hitung gaya tarik inersia pada baut batang hubung (Jawaban: 9,89 kN).</p>
  <h4>Batas Cakupan</h4><p>Analisis mengabaikan elastisitas batang hubung dan getaran torsional poros engkol.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13A. Rujukan: Pulkrabek (2004), Bab 2; Heywood (2018), §2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif gaya inersia saat memeriksa beban tarik puncak di TMA langkah buang.</p>
  </details>
  <details>
  <summary><h3>D. Rasio l/a Batang Hubung terhadap Gaya Samping dan Gesekan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kompromi desain antara tinggi blok mesin, sudut kemiringan batang hubung, dan gaya dorong dinding silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gaya samping (side thrust) pada rok piston dan pengaruh perubahan rasio R = l/a.</p>
  <h4>Poin bahasan</h4><p>Hubungan sin β = (1/R) sin θ; gaya normal dinding silinder F_side = F_total tan β; dampak terhadap keausan dinding dan gesekan; pertimbangan tinggi dek blok mesin serta waktu tinggal TMA (dwell time).</p>
  <h4>Definisi &amp; notasi</h4><p>β = sudut batang hubung terhadap sumbu silinder; F_side = gaya samping normal (N); R = l/a umumnya berkisar 3,0–3,8 pada mesin otomotif modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan sin β = (sin θ)/R. 2. Hitung tan β = sin β / √(1 − sin²β). 3. Gaya samping: F_side = F_total · tan β. 4. Bandingkan dua nilai R pada beban gas puncak yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada θ = 90° dan gaya total F_total = 25.000 N dengan R = 3,40, didapat F_side = 7.693,2 N. Latihan: Jika R diperbesar menjadi 4,0 dengan gaya sama, hitung F_side baru (Jawaban: 6.455,0 N, turun signifikan).</p>
  <h4>Batas Cakupan</h4><p>Analisis menggunakan sumbu pin piston terpusat; offset pin sedikit meredam perubahan sisi dorong (piston slap).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13C. Berhubungan dengan 14B. Rujukan: Heywood (2018), §2.2 dan §13.3.</p>
  <h4>Kesalahan umum</h4><p>Memilih rasio l/a sangat kecil demi blok pendek tanpa memperhitungkan lonjakan gaya samping dan gesekan.</p>
  </details>
  <details>
  <summary><h3>E. Pengimbangan Mesin Multi-Silinder dan Urutan Pengapian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penghapusan gaya dan kopel inersia orde pertama/kedua melalui tata letak engkol dan firing order.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi keseimbangan primer/sekunder konfigurasi I4, I6, dan V8 serta interval pengapiannya.</p>
  <h4>Poin bahasan</h4><p>Superposisi vektor harmonik primer (ω) dan sekunder (2ω); interval pengapian 720°/z untuk 4-tak; urutan pengapian standar (1-3-4-2, 1-5-3-6-2-4); kebutuhan poros penyeimbang (balance shaft) pada I4.</p>
  <h4>Definisi &amp; notasi</h4><p>z = jumlah silinder; Δθ_fire = interval sudut pengapian (°); gaya primer = harmonik cos θ; gaya sekunder = harmonik cos 2θ; kopel ayun (rocking couple).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung interval pengapian Δθ_fire = 720°/z (4-tak). 2. Jumlahkan vektor cos(θ + φ_i) untuk gaya primer. 3. Jumlahkan vektor cos(2θ + 2φ_i) untuk gaya sekunder. 4. Periksa momen terhadap titik tengah poros engkol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin 4-tak I4 memiliki interval pengapian 180.0°, I6 memiliki 120.0°, dan V8 memiliki 90.0°. Pada I4 engkol datar (0°-180°-180°-0°), gaya primer saling meniadakan tetapi gaya sekunder saling menjumlah sehingga memerlukan balance shaft ganda berputar 2× kecepatan engkol. Latihan: Tentukan interval pengapian mesin 3-silinder 4-tak (Jawaban: 240°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kekakuan bantalan blok mesin maupun isolasi dudukan mesin (engine mount).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13C. Rujukan: Heywood (2018), §1.2; Pulkrabek (2004), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin 4-silinder segaris otomatis seimbang sempurna pada semua orde harmonik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Gesekan Mekanis, Pelumasan, dan Rugi Parasitik Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen FMEP, rezim pelumasan Stribeck, gesekan cincin piston dan bantalan, beban aksesori, serta korelasi empiris prediksi rugi mekanis.</p>
  <details>
  <summary><h3>A. Pemetaan Komponen FMEP dan Kurva Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Memetakan proporsi kehilangan mekanis dan rezim pelumasan di dalam mesin pembakaran dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan total FMEP ke dalam rugi mekanis, pemompaan, dan aksesori serta membaca kurva Stribeck.</p>
  <h4>Poin bahasan</h4><p>Definisi FMEP = IMEP_net − BMEP; kontribusi relatif grup piston (40–50%), valvetrain (15–25%), bantalan poros engkol (15–20%), dan aksesori (10–20%); tiga rezim Stribeck (batas, campuran, hidrodinamik).</p>
  <h4>Definisi &amp; notasi</h4><p>FMEP = tekanan efektif rata-rata gesekan (bar atau kPa); η_m = efisiensi mekanis; μ_oil = viskositas dinamik oli (Pa·s); U = kecepatan geser (m/s); P_load = tekanan beban bantalan (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur atau hitung IMEP dan BMEP. 2. Hitung FMEP = IMEP − BMEP. 3. Hitung efisiensi mekanis η_m = BMEP / IMEP. 4. Evaluasi bilangan Hersey μ_oil·N/P_load untuk menentukan rezim pelumasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika BMEP = 10,0 bar dan FMEP = 1,2 bar, maka IMEP = 11,2 bar dan efisiensi mekanis η_m = 89,3%. Latihan: Pada beban parsial (BMEP = 2,5 bar) dengan FMEP = 0,9 bar, hitung η_m (Jawaban: 73,5%).</p>
  <h4>Batas Cakupan</h4><p>FMEP total di sini tidak memasukkan rugi gas buang termal (itu masuk neraca energi termodinamika).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2C dan 9C. Rujukan: Heywood (2018), §13.1–§13.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira FMEP bernilai nol pada saat idle; kenyataannya pada idle seluruh daya indikator dihabiskan oleh FMEP.</p>
  </details>
  <details>
  <summary><h3>B. Gesekan Cincin Piston–Dinding Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber gesekan tunggal terbesar pada mesin piston dan pengaruh tegangan cincin serta viskositas oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya hilang akibat paket cincin piston menggunakan pendekatan gaya normal dan koefisien gesek efektif.</p>
  <h4>Poin bahasan</h4><p>Paket tiga cincin (kompresi atas, pengikis oli kedua, cincin oli); pergeseran dari pelumasan batas di TMA/TMB menuju hidrodinamik di tengah langkah; lapisan permukaan DLC/MoS₂; pengurangan tegangan tangensial cincin.</p>
  <h4>Definisi &amp; notasi</h4><p>F_n = gaya normal radial cincin terhadap dinding (N); f_ring = koefisien gesek efektif; F_f = gaya gesek total (N); P_ring = daya gesek cincin (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya normal total dari elastisitas cincin dan tekanan gas di belakang cincin. 2. Kalikan dengan koefisien gesek efektif f_ring. 3. Kalikan gaya gesek dengan kecepatan piston rata-rata S̄_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu silinder dengan 3 cincin rata-rata F_n = 120 N/cincin dan f_ring = 0,08 menghasilkan F_f = 28,8 N. Pada S̄_p = 10 m/s, rugi daya gesek cincin adalah P_ring = 288,0 W/silinder (1,15 kW untuk 4 silinder). Latihan: Jika oli lebih encer menurunkan f_ring efektif menjadi 0,06, hitung penghematan daya 4 silinder (Jawaban: 0,29 kW).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan rata-rata siklus; variasi lokal di TMA akibat tekanan pembakaran dibahas pada tingkat lanjutan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13D dan 14A. Rujukan: Heywood (2018), §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tegangan cincin terlalu ekstrem tanpa memperhitungkan lonjakan konsumsi oli pelumas dan blow-by.</p>
  </details>
  <details>
  <summary><h3>C. Gesekan Bantalan Jurnal dan Sistem Valvetrain</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan geser hidrodinamik bantalan poros engkol dan rugi kontak cam–follower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan persamaan Petroff untuk estimasi daya geser bantalan jurnal konsentris.</p>
  <h4>Poin bahasan</h4><p>Geometri bantalan jurnal (d_j, L_j, c_r); persamaan Petroff untuk rugi viskos; mekanisme rocker arm beroda (roller finger follower) untuk menekan rugi valvetrain hingga 30–50% pada putaran rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>d_j = diameter jurnal (m); L_j = lebar bantalan (m); c_r = kelonggaran radial (m); τ = tegangan geser oli (Pa); P_j = daya gesek bantalan (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan tangensial U_j = π d_j N_rps. 2. Hitung tegangan geser τ = μ_oil U_j / c_r. 3. Hitung luas selubung A_j = π d_j L_j. 4. Hitung daya rugi P_j = τ A_j U_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan d_j = 0,052 m, L_j = 0,025 m, c_r = 30 µm, μ_oil = 0,012 Pa·s pada 4.000 rpm memiliki U_j = 10,89 m/s, τ = 4.356 Pa, dan daya rugi P_j = 193,8 W per jurnal. Latihan: Jika viskositas oli turun ke 0,008 Pa·s, hitung P_j baru (Jawaban: 129,2 W).</p>
  <h4>Batas Cakupan</h4><p>Persamaan Petroff berlaku untuk beban ringan/konsentris; eksentrisitas beban puncak pembakaran sedikit menaikkan rugi aktual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A. Rujukan: Heywood (2018), §13.4–§13.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kelonggaran diametral (2c_r) ke dalam rumus yang seharusnya memakai kelonggaran radial c_r.</p>
  </details>
  <details>
  <summary><h3>D. Beban Aksesori: Pompa Oli, Pompa Air, dan Alternator</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konsumsi daya mekanis oleh komponen pendukung mesin yang menggerus efisiensi rem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya poros yang dibutuhkan pompa oli, pompa air, dan alternator pada berbagai beban listrik.</p>
  <h4>Poin bahasan</h4><p>Pompa oli kapasitas tetap vs variabel (variable displacement); pompa air mekanis vs elektrik; efisiensi alternator 55–68%; dampak kopling kompresor AC terhadap konsumsi bahan bakar idle.</p>
  <h4>Definisi &amp; notasi</h4><p>V_alt = tegangan alternator (V); I_alt = arus keluaran (A); η_alt = efisiensi konversi mekanis ke listrik; P_acc = daya aksesori (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung daya listrik keluaran P_elec = V_alt · I_alt. 2. Bagi dengan efisiensi alternator: P_mech = P_elec / η_alt. 3. Jumlahkan dengan daya hidrolik pompa oli (Δp·Q/η_p) dan pompa air.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alternator 14,2 V mengalirkan 65 A dengan η_alt = 0,62 menghasilkan daya listrik 923,0 W dan membebani poros engkol sebesar 1.488,7 W (1,49 kW). Latihan: Jika efisiensi alternator meningkat ke 0,72 pada arus sama, hitung daya poros baru (Jawaban: 1,28 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan rugi kipas pendingin mekanis berbasis viscous clutch.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A. Rujukan: Heywood (2018), §13.6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efisiensi alternator dan langsung mengasumsikan daya listrik sama dengan beban mekanis mesin.</p>
  </details>
  <details>
  <summary><h3>E. Korelasi Chen–Flynn dan Strategi Pengurangan FMEP</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model empiris standar industri untuk memprediksi FMEP di seluruh peta putaran dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung FMEP prediksi menggunakan korelasi Chen–Flynn dan merumuskan strategi penghematan mekanis.</p>
  <h4>Poin bahasan</h4><p>Bentuk empat suku Chen–Flynn (gesekan tetap, ketergantungan tekanan puncak silinder, suku linier S̄_p, suku kuadratik S̄_p²); penggunaan oli rendah viskositas (0W-16/0W-20); pelapisan silinder dan pemanasan cepat oli.</p>
  <h4>Definisi &amp; notasi</h4><p>A, B, C, D = koefisien empiris Chen–Flynn; p_max = tekanan puncak silinder (bar); S̄_p = kecepatan piston rata-rata (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi koefisien A (konstan), B (tekanan), C (kecepatan), dan D (kecepatan kuadrat). 2. Evaluasi FMEP = A + B·p_max + C·S̄_p + D·S̄_p². 3. Bandingkan perubahan FMEP saat tekanan puncak atau putaran berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan A = 0,40 bar, B = 0,005, C = 0,09 bar/(m/s), D = 0,0009 bar/(m/s)² pada p_max = 85 bar dan S̄_p = 12 m/s, diperoleh FMEP = 2,03 bar. Latihan: Hitung FMEP saat p_max naik ke 110 bar pada S̄_p sama (Jawaban: 2,16 bar).</p>
  <h4>Batas Cakupan</h4><p>Koefisien Chen–Flynn bersifat spesifik terhadap arsitektur mesin dan harus dikalibrasi ulang dari uji motoring/indikator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A–14D. Rujukan: Heywood (2018), §13.2 dan §13.7.</p>
  <h4>Kesalahan umum</h4><p>Menukar satuan p_max (MPa vs bar) tanpa menyesuaikan satuan koefisien B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perpindahan Panas dalam Silinder dan Sistem Pendinginan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas neraca panas mesin, korelasi konveksi Woschni, radiasi jelaga, beban termal komponen logam, pendinginan cairan, serta manajemen termal fase pemanasan.</p>
  <details>
  <summary><h3>A. Neraca Energi Panas Mesin dan Korelasi Woschni</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aliran energi bahan bakar ke kerja poros, pendinginan, dan gas buang serta menghitung koefisien konveksi sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung koefisien perpindahan panas konveksi dalam silinder menggunakan korelasi Woschni.</p>
  <h4>Poin bahasan</h4><p>Proporsi kasar neraca panas (30–42% daya rem, 22–30% pendingin, 25–35% gas buang, 5–8% radiasi); basis korelasi Woschni (p, T, B, w); perbedaan konstanta C₁ pada langkah kompresi vs pembakaran.</p>
  <h4>Definisi &amp; notasi</h4><p>h_c = koefisien konveksi sesaat (W/m²·K); B = diameter silinder (m); p = tekanan gas (kPa); T = temperatur gas rata-rata (K); w = kecepatan gas karakteristik (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi p ke kPa, T ke K, dan B ke m. 2. Evaluasi korelasi Woschni: h_c = 3,26 · B^(−0,2) · p^(0,8) · T^(−0,55) · w^(0,8). 3. Kalikan dengan beda temperatur (T_g − T_w) untuk fluks panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk B = 0,086 m, p = 5.000 kPa, T = 1.800 K, w = 12 m/s, diperoleh h_c = 573,4 W/(m²·K). Latihan: Jika tekanan silinder naik menjadi 7.500 kPa pada T dan w tetap, hitung h_c baru (Jawaban: 793,1 W/m²·K).</p>
  <h4>Batas Cakupan</h4><p>Korelasi Woschni memberikan nilai rata-rata spasial; fluks panas lokal di katup buang atau kepala piston bisa jauh lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A dan 10A. Rujukan: Heywood (2018), §12.1 dan §12.4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tekanan dalam satuan bar atau Pa langsung ke rumus Woschni yang membutuhkan kPa.</p>
  </details>
  <details>
  <summary><h3>B. Konveksi Transien Gas–Dinding dan Radiasi Nyala Jelaga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kontribusi konveksi dan radiasi termal pada mesin bensin (SI) versus diesel (CI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fluks panas gabungan konveksi dan radiasi pada ruang bakar bertemperatur tinggi.</p>
  <h4>Poin bahasan</h4><p>Konveksi dominan pada mesin SI (radiasi &lt;10% total); radiasi partikel jelaga menyumbang 20–40% fluks panas pada mesin Diesel; emisivitas gas efektif ε_g.</p>
  <h4>Definisi &amp; notasi</h4><p>q″_conv = fluks konveksi (MW/m²); q″_rad = fluks radiasi (MW/m²); ε_g = emisivitas gas/jelaga; σ = 5,67×10⁻⁸ W/(m²·K⁴).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung q″_conv = h_c(T_g − T_w). 2. Hitung q″_rad = ε_g σ (T_g⁴ − T_w⁴). 3. Jumlahkan q″_total = q″_conv + q″_rad untuk mendapatkan beban panas sesaat dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan h_c = 573,4 W/(m²·K), T_g = 1.800 K, T_w = 480 K, ε_g = 0,35, diperoleh q″_conv = 0,76 MW/m² dan q″_rad = 0,21 MW/m². Latihan: Hitung persentase kontribusi radiasi terhadap total fluks panas (Jawaban: 21,5%).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan mengasumsikan dinding silinder abu-abu difus tanpa lapisan deposit karbon tebal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15A. Rujukan: Heywood (2018), §12.3–§12.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu dalam derajat Celsius (°C) pada hukum Stefan–Boltzmann T⁴.</p>
  </details>
  <details>
  <summary><h3>C. Beban Termal Piston, Kepala Silinder, dan Katup Buang</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi gradien temperatur konduksi pada komponen padat ruang bakar untuk mencegah kegagalan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fluks panas konduksi satu dimensi melintasi mahkota piston dan mengidentifikasi titik panas kritis.</p>
  <h4>Poin bahasan</h4><p>Material aluminium paduan (k ≈ 130–160 W/m·K) vs baja tempa untuk piston; saluran pendingin oli piston (cooling gallery); jembatan katup buang (valve bridge); katup buang berisi natrium (sodium-filled valve).</p>
  <h4>Definisi &amp; notasi</h4><p>k = konduktivitas termal (W/m·K); t = tebal mahkota piston (m); ΔT = beda suhu permukaan atas–bawah (K); q″ = fluks panas (MW/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi konduktivitas k dan tebal efektif t. 2. Gunakan hukum Fourier q″ = k·ΔT/t. 3. Periksa suhu permukaan mahkota agar berada di bawah batas aman paduan (~300–350 °C untuk Al).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mahkota piston aluminium (k = 150 W/m·K) setebal t = 8 mm dengan ΔT = 120 K menghantarkan q″ = 2,25 MW/m². Latihan: Jika ketebalan dinaikkan ke 10 mm dengan fluks panas sama, hitung ΔT baru (Jawaban: 150,0 K).</p>
  <h4>Batas Cakupan</h4><p>Analisis 1D hanya pendekatan awal; pemodelan 3D FEA diperlukan untuk mengevaluasi konsentrasi tegangan termal di sekitar bibir mangkuk piston.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15B. Rujukan: Heywood (2018), §12.6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan kekuatan luluh paduan aluminium secara drastis di atas suhu 250 °C.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pendingin Cairan, Radiator, dan Termostat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju aliran cairan pendingin untuk membuang panas mesin secara stabil pada rentang suhu kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan laju perpindahan panas cairan pendingin dan memahami fungsi termostat serta intercooler.</p>
  <h4>Poin bahasan</h4><p>Campuran air–etilen glikol 50/50 (c_p ≈ 3.800 J/kg·K); sirkulasi pintas (bypass) saat mesin dingin; katup termostat 82–95 °C; peran radiator dan intercooler udara–udara/air pada mesin turbo.</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_cool = laju aliran massa pendingin (kg/s); c_p = kalor jenis cairan (J/kg·K); ΔT_cool = kenaikan suhu pendingin melintasi blok mesin (K); Q_cool = beban panas (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan beban panas target Q_cool. 2. Tetapkan ΔT_cool desain (umumnya 6–10 °C). 3. Hitung ṁ_cool = Q_cool / (c_p · ΔT_cool).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aliran ṁ_cool = 1,8 kg/s cairan pendingin (c_p = 3.800 J/kg·K) dengan ΔT_cool = 9,0 °C membuang panas sebesar Q_cool = 61,6 kW. Latihan: Jika daya buang naik menjadi 80 kW dengan ΔT_cool tetap 9,0 °C, hitung laju massa baru (Jawaban: 2,34 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan aerodinamika kipas atau dimensi sirip (fin) radiator secara rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 15C. Rujukan: Heywood (2018), §12.7; Pulkrabek (2004), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kalor jenis air murni (4.184 J/kg·K) untuk campuran pendingin 50% glikol.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Termal Fase Pemanasan (Warm-Up) dan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh suhu oli dan blok mesin terhadap viskositas pelumas dan rugi gesekan selama siklus berkendara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan teknik percepatan pemanasan mesin (split cooling, penutup kisi aktif) dan dampaknya terhadap BSFC.</p>
  <h4>Poin bahasan</h4><p>Suhu dingin memicu viskositas oli tinggi sehingga FMEP melonjak; katup kontrol termal elektronik (E-thermostat); pemisahan jalur pendingin blok (panas) dan kepala silinder (dingin untuk mencegah knocking); penukar panas gas buang–cairan pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>μ_cold = viskositas oli saat dingin (Pa·s); μ_hot = viskositas oli pada 90–100 °C (Pa·s); split cooling = kontrol independen aliran blok dan kepala silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan rasio viskositas oli μ_cold/μ_hot. 2. Identifikasi komponen gesekan dominan yang sensitif terhadap viskositas (cincin piston dan bantalan). 3. Evaluasi penurunan konsumsi bahan bakar uji start dingin (WLTC/FTP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Oli 5W-30 dapat memiliki viskositas ~0,045 Pa·s pada 40 °C dibanding ~0,011 Pa·s pada 90 °C (rasio 4,09×). Pemangkasan waktu pemanasan 3 menit pertama secara langsung memangkas gesekan hidrodinamik bantalan dan cincin piston. Latihan: Sebutkan dua keuntungan menjaga suhu dinding blok sedikit lebih tinggi sementara kepala silinder lebih dingin pada mesin SI. (Jawaban: (1) viskositas oli di dinding silinder turun sehingga gesekan cincin piston berkurang, dan (2) kepala silinder yang lebih dingin menekan suhu campuran akhir kompresi sehingga mengurangi risiko knocking.)</p>
  <h4>Batas Cakupan</h4><p>Temperatur oli tidak boleh melampaui batas oksidasi/degradasi aditif (~130–140 °C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14C dan 15D. Rujukan: Heywood (2018), §12.7 dan §13.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira suhu pendingin 90 °C berarti suhu oli di karter juga sudah mencapai 90 °C (oli biasanya memanas jauh lebih lambat).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Emisi Gas Buang, Pembentukan Polutan, dan Pascaperawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kimia pembentukan polutan regulasi (NOx, CO, HC, jelaga), pengaruh rasio ekuivalensi, teknologi pascaperawatan TWC/EGR/DPF/SCR, serta prinsip siklus uji emisi.</p>
  <details>
  <summary><h3>A. Pembentukan NOx Termal (Mekanisme Zeldovich)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sensitivitas eksponensial pembentukan nitrogen oksida terhadap suhu puncak ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan tiga reaksi Zeldovich yang diperluas dan menghitung sensitivitas laju pembentukan NO terhadap suhu gas.</p>
  <h4>Poin bahasan</h4><p>Reaksi N₂ + O ⇌ NO + N, N + O₂ ⇌ NO + O, dan N + OH ⇌ NO + H; ketergantungan Arrhenius kuat (E_a/R ≈ 38.000 K); pengaruh waktu tinggal dan ketersediaan oksigen bebas di zona gas terbakar.</p>
  <h4>Definisi &amp; notasi</h4><p>NO_x = campuran NO dan NO₂; E_a = energi aktivasi (J/mol); T = temperatur adiabatik zona gas terbakar (K); R = konstanta gas universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan laju relatif reaksi pembatas k(T) ∝ exp(−38.000/T). 2. Hitung rasio laju pembentukan NO pada dua suhu puncak berbeda. 3. Evaluasi pengaruh penundaan pengapian atau EGR terhadap penurunan suhu puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan temperatur zona api dari 2.200 K ke 2.500 K meningkatkan faktor Arrhenius Zeldovich sebesar 7,9× lipat. Latihan: Hitung faktor perubahan jika suhu puncak turun dari 2.400 K menjadi 2.150 K akibat penambahan EGR (Jawaban: turun menjadi 15,9% dari laju semula).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme prompt NOx dan fuel-bound NOx diabaikan karena NOx termal dominan pada mesin otomotif suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10C dan 11A. Rujukan: Heywood (2018), §11.2; Turns (2012), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira NOx hanya terbentuk pada mesin diesel; mesin bensin yang beroperasi pada suhu puncak tinggi juga menghasilkan NOx besar sebelum TWC.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan CO, Hidrokarbon (HC) Tak Terbakar, dan Jelaga</h3></summary>
  <p><strong>Catatan:</strong> Memetakan asal mula pembakaran tidak sempurna dan partikulat pada mesin SI serta CI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan mekanisme pembentukan CO, HC (celah piston, quenching dinding, lapisan oli), dan partikulat jelaga.</p>
  <h4>Poin bahasan</h4><p>CO akibat campuran kaya (φ &gt; 1) atau disosiasi; HC dari volume celah (crevice), lapisan oli dinding, dan padamnya nyala (flame quenching); nukleasi dan aglomerasi jelaga pada kantong bahan bakar kaya (φ &gt; 2) di mesin Diesel dan GDI.</p>
  <h4>Definisi &amp; notasi</h4><p>φ = rasio ekuivalensi bahan bakar–udara; AFR_stoich = rasio udara–bahan bakar stoikiometrik; PM = Particulate Matter; GDI = Gasoline Direct Injection.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kondisi stoikiometri φ = AFR_stoich / AFR_aktual. 2. Identifikasi dominasi CO/HC saat φ &gt; 1. 3. Identifikasi kantong difusi kaya untuk jelaga dan oksidasi pasca-nyala di langkah ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin bensin dengan AFR_stoich = 14,7 beroperasi kaya pada φ = 1,15 memiliki AFR_aktual = 12,78, yang memicu lonjakan CO tajam akibat kekurangan oksigen. Latihan: Hitung φ jika mesin bensin berjalan kurus pada AFR = 17,2 (Jawaban: 0,85).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan jelaga bersifat fenomenologis; kinetika PAH detail tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10B dan 11B. Rujukan: Heywood (2018), §11.3–§11.5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua HC yang terdeteksi di gas buang berasal dari gagal pengapian (misfire); sumber terbesar justru celah cincin piston (crevice).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Rasio Ekuivalensi φ dan Trade-Off NOx–PM</h3></summary>
  <p><strong>Catatan:</strong> Memahami kurva emisi terhadap φ pada mesin bensin serta konflik desain klasik pada mesin diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca tren emisi CO, HC, dan NOx terhadap φ serta menjelaskan mengapa penurunan NOx pada diesel cenderung menaikkan PM.</p>
  <h4>Poin bahasan</h4><p>Puncak NOx mesin bensin tepat di sisi sedikit kurus (φ ≈ 0,90–0,95); kompromi jendela sempit TWC pada φ = 1,00 ± 0,005; trade-off NOx–PM pada mesin diesel saat memundurkan waktu injeksi atau menaikkan EGR.</p>
  <h4>Definisi &amp; notasi</h4><p>λ = 1/φ = rasio udara berlebih; jendela stoikiometrik λ ≈ 1,0; kurva Pareto NOx–PM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot tren relatif CO, HC, dan NOx terhadap sumbu φ (0,8–1,2). 2. Identifikasi titik operasi minimum ketiga polutan secara simultan. 3. Jelaskan efek EGR dan tekanan injeksi tinggi terhadap pergeseran kurva NOx–PM ke arah titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan EGR 18% massa menurunkan suhu nyala adiabatik dari 2.400 K ke ~2.150 K sehingga faktor Zeldovich anjlok menjadi 15,9% dari kondisi tanpa EGR, namun berisiko menaikkan jelaga jika laju pencampuran oksigen tidak cukup. Latihan: Jelaskan mengapa tekanan injeksi common-rail yang lebih tinggi membantu meredam kenaikan PM saat EGR aktif. (Jawaban: tekanan injeksi lebih tinggi memperhalus atomisasi tetesan solar dan mempercepat pencampuran udara–bahan bakar sehingga mengurangi kantong kaya bahan bakar pembentuk jelaga.)</p>
  <h4>Batas Cakupan</h4><p>Trade-off NOx–PM spesifik untuk mesin diesel pembakaran difusi konvensional (tidak membahas pembakaran suhu rendah HCCI/PCCI).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 16A–16B. Rujukan: Heywood (2018), §11.1–§11.2 dan §11.5.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pengoperasian sedikit kurus (λ = 1,05) pada mesin bensin dengan TWC biasa akan menurunkan NOx (justru NOx lolos karena katalis kehilangan gas pereduksi).</p>
  </details>
  <details>
  <summary><h3>D. Pascaperawatan Gas Buang: TWC, EGR, DPF, dan SCR</h3></summary>
  <p><strong>Catatan:</strong> Membedah arsitektur dan reaksi kimia dasar perangkat pengendali emisi modern untuk mesin SI dan CI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kombinasi perangkat pascaperawatan yang tepat dan menghitung konsentrasi polutan setelah katalis.</p>
  <h4>Poin bahasan</h4><p>Katalis Tiga Arah (TWC: Pt/Pd/Rh) untuk SI stoikiometrik; EGR didinginkan; Filter Partikulat Diesel (DPF) dan regenerasi aktif/pasif; Reduksi Katalitik Selektif (SCR) berbasis larutan urea (AdBlue/DEF) untuk NOx diesel.</p>
  <h4>Definisi &amp; notasi</h4><p>η_conv = efisiensi konversi katalis; T_light-off = suhu nyala aktif katalis (~250–300 °C); DEF/AdBlue = 32,5% urea dalam air deionisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis mesin (SI stoikiometrik vs CI/lean-burn). 2. Petakan sistem pascaperawatan (TWC untuk SI; DOC + DPF + SCR untuk CI). 3. Hitung emisi keluar: C_out = C_in · (1 − η_conv).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katalis dengan efisiensi konversi η_conv = 98,5% pada aliran masuk NOx = 1.200 ppm menghasilkan emisi pipa buang sebesar 18,0 ppm. Latihan: Berapa efisiensi konversi minimum agar keluaran turun di bawah 10 ppm dari input 1.200 ppm? (Jawaban: 99,17%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keracunan sulfur/fosfor jangka panjang pada permukaan katalis secara kimia permukaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 16C. Rujukan: Heywood (2018), §11.6; Pulkrabek (2004), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan TWC standar untuk mereduksi NOx pada gas buang diesel yang selalu mengandung oksigen berlebih (lean).</p>
  </details>
  <details>
  <summary><h3>E. Regulasi Emisi, Siklus Uji Berkendara, dan Diagnostik OBD</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas emisi spesifik daya dan jarak tempuh dengan protokol pengujian standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi laju massa polutan menjadi satuan emisi spesifik rem (BSNOx) dan memahami siklus uji WLTC/RDE.</p>
  <h4>Poin bahasan</h4><p>Perbedaan satuan g/km (kendaraan penumpang) dan g/kWh (mesin tugas berat); siklus uji WLTC dan RDE (Real Driving Emissions); fungsi sensor oksigen lambda ganda untuk pemantauan OBD-II efisiensi katalis.</p>
  <h4>Definisi &amp; notasi</h4><p>BSNOx = emisi NOx spesifik daya rem (g/kWh); ṁ_NOx = laju massa NOx (g/h); P_b = daya rem (kW); OBD = On-Board Diagnostics.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur konsentrasi polutan dan laju aliran massa gas buang. 2. Hitung laju massa polutan ṁ_pol (g/h). 3. Bagi dengan daya rem: BS_pol = ṁ_pol / P_b (g/kWh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin menghasilkan 0,85 g/h NOx saat beroperasi pada beban 2,5 kW memiliki BSNOx = 0,34 g/kWh. Latihan: Hitung laju massa NOx maksimum yang diizinkan (g/h) agar mesin berdaya 120 kW memenuhi batas 0,40 g/kWh (Jawaban: 48,0 g/h).</p>
  <h4>Batas Cakupan</h4><p>Ambang batas angka regulasi bervariasi menurut yurisdiksi (Euro 6/7, EPA Tier 3/4) dan tahun produksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 16D. Berhubungan dengan 17C. Rujukan: Heywood (2018), §11.1 dan §11.6.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung satuan ppm (konsentrasi volume) antar mesin tanpa mengoreksi laju aliran massa gas buang atau daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengujian Mesin, Instrumentasi Dinamometer, dan Indikator Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu praktik pengujian laboratorium: kalibrasi dinamometer, sensor tekanan silinder piezoelektrik, pengukuran aliran udara/bahan bakar, analisis pelepasan panas, dan koreksi standar atmosfer.</p>
  <details>
  <summary><h3>A. Jenis Dinamometer dan Kalibrasi Torsi serta Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan prinsip kerja dinamometer penyerap daya dan regeneratif untuk pemetaan torsi–daya mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis dinamometer sesuai kebutuhan uji dan menghitung daya rem dari pembacaan sel beban.</p>
  <h4>Poin bahasan</h4><p>Dinamometer arus eddy (eddy current), hidrolik (water brake), dan listrik AC motoring; kalibrasi lengan tuas (torque arm) dengan beban statis; respons transien pada uji dinamik.</p>
  <h4>Definisi &amp; notasi</h4><p>T = torsi terukur (N·m); N = putaran poros (rpm); F_arm = gaya pada sel beban (N); r_arm = panjang lengan tuas (m); P_b = daya rem (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung torsi T = F_arm · r_arm. 2. Ukur putaran poros N dengan encoder optik/magnetik. 3. Hitung daya rem: P_b = 2πNT / 60.000 (kW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan torsi T = 185 N·m pada N = 4.200 rpm menghasilkan daya rem P_b = 81,37 kW (109,1 hp). Latihan: Jika lengan tuas sepanjang 0,45 m, hitung gaya yang terbaca pada sel beban untuk torsi tersebut (Jawaban: 411,1 N).</p>
  <h4>Batas Cakupan</h4><p>Dinamometer arus eddy dan hidrolik tidak dapat memutar mesin (motoring) untuk uji FMEP langsung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Rujukan: Heywood (2018), §2.3–§2.4; Pulkrabek (2004), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor pengali daya imperial (5.252) pada nilai torsi yang masih berunit N·m.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Tekanan dalam Silinder Piezoelektrik dan Pegging</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan instalasi, konversi muatan, serta referensi tekanan absolut (pegging) untuk akurasi diagram p–V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung muatan listrik keluaran sensor piezoelektrik dan menjelaskan prosedur pegging tekanan.</p>
  <h4>Poin bahasan</h4><p>Sensor flush-mounted vs terintegrasi busi; penguat muatan (charge amplifier); efek thermal shock akibat radiasi nyala; kebutuhan encoder sudut engkol resolusi tinggi (0,1°–1,0° CA); metode pegging pada TMB langkah isap.</p>
  <h4>Definisi &amp; notasi</h4><p>S_q = sensitivitas muatan sensor (pC/bar); q = muatan keluaran (pC); pegging = penjangkaran offset tekanan relatif ke tekanan absolut saluran masuk (MAP).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan tekanan dengan sensitivitas q = S_q · p. 2. Hubungkan ke charge amplifier untuk menghasilkan tegangan. 3. Sinkronkan dengan sinyal TDC encoder. 4. Terapkan pegging dengan menyamakan tekanan silinder saat TMB isap ke sensor MAP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor piezoelektrik bersensitivitas S_q = 19 pC/bar pada tekanan puncak p = 75 bar menghasilkan muatan listrik q = 1.425 pC. Latihan: Jika charge amplifier diatur pada skala 100 pC/V, berapa volt keluaran saat p = 75 bar? (Jawaban: 14,25 V).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan penentuan TDC sebesar 1° CA saja dapat memicu galat perhitungan IMEP sebesar 3–5%.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8D dan 17A. Rujukan: Heywood (2018), §2.10 dan §9.2.</p>
  <h4>Kesalahan umum</h4><p>Membaca sinyal sensor piezoelektrik tanpa prosedur pegging absolut untuk menghitung IMEP pemompaan.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Aliran Udara, Bahan Bakar, dan AFR/Lambda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju aliran massa udara masuk dan bahan bakar untuk menentukan efisiensi volumetrik serta BSFC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung aliran massa udara dari efisiensi volumetrik dan memverifikasi laju bahan bakar via sensor lambda.</p>
  <h4>Poin bahasan</h4><p>Sensor aliran massa udara kawat panas (MAF) dan laminar flow element (LFE); neraca Coriolis/gravimetrik bahan bakar; sensor oksigen pita lebar (UEGO/wideband lambda) untuk verifikasi AFR aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>η_v = efisiensi volumetrik; ρ_a = densitas udara masuk (kg/m³); V_d = kapasitas mesin total (m³); ṁ_a = aliran massa udara (kg/s); ṁ_f = aliran massa bahan bakar (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung ṁ_a = η_v · ρ_a · V_d · N/(2·60) untuk mesin 4-tak. 2. Ukur atau hitung ṁ_f = ṁ_a / AFR. 3. Bandingkan BSFC = ṁ_f · 3.600.000 / P_b (g/kWh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin 4-tak V_d = 2,0 L (0,002 m³) pada N = 3.600 rpm, ρ_a = 1,18 kg/m³, η_v = 0,88 mengalirkan udara ṁ_a = 0,0623 kg/s (224,3 kg/h). Pada AFR = 14,7, aliran bahan bakar adalah 15,26 kg/h. Latihan: Hitung BSFC jika daya rem mesin saat itu 62 kW (Jawaban: 246,1 g/kWh).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan udara masuk kering tanpa memperhitungkan koreksi kelembaban udara ruang uji.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10B dan 17A. Rujukan: Heywood (2018), §2.10 dan §6.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi N/60 untuk mesin 4-tak (seharusnya N/120 karena satu siklus isap terjadi setiap 2 putaran engkol).</p>
  </details>
  <details>
  <summary><h3>D. Pemrosesan Diagram p–V dan Laju Pelepasan Panas (Heat Release)</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak parameter pembakaran (MFB 10/50/90) dari kurva tekanan silinder hasil pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung laju pelepasan panas tampak (dQ_net/dθ) pada sudut engkol tertentu menggunakan hukum pertama termodinamika.</p>
  <h4>Poin bahasan</h4><p>Penyaringan (filtering) sinyal tekanan dan perataan multi-siklus (ensemble averaging); turunan numerik dp/dθ; persamaan laju pelepasan panas neto (apparent heat release rate); identifikasi CA10, CA50, dan CA90.</p>
  <h4>Definisi &amp; notasi</h4><p>γ = rasio kalor jenis efektif (~1,30–1,37); dQ_net/dθ = laju pelepasan panas tampak (J/°); V = volume sesaat (m³); dp/dθ = gradien tekanan (Pa/°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan pasangan data p, V, dV/dθ, dan dp/dθ pada sudut θ. 2. Gunakan rumus dQ_net/dθ = [γ/(γ−1)]·p·(dV/dθ) + [1/(γ−1)]·V·(dp/dθ). 3. Integralkan kurva untuk memperoleh fraksi massa terbakar (MFB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu sudut pembakaran dengan γ = 1,35, p = 3,5 MPa, V = 1,2×10⁻⁴ m³, dV/dθ = 1,8×10⁻⁵ m³/°, dan dp/dθ = 1,2×10⁵ Pa/°, didapat dQ_net/dθ = 284,1 J/°. Latihan: Jelaskan mengapa CA50 optimal untuk MBT mesin bensin umumnya berada di sekitar 8–10° ATDC. (Jawaban: posisi tersebut menyeimbangkan pengurangan kerja kompresi negatif sebelum TMA dengan pemanfaatan kerja ekspansi optimal setelah TMA sehingga torsi poros maksimum.)</p>
  <h4>Batas Cakupan</h4><p>Model satu zona (single-zone) ini tidak memisahkan panas hilang ke dinding; penambahan model Woschni menghasilkan pelepasan panas bruto.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13B, 15A, dan 17B. Rujukan: Heywood (2018), §9.2.2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung dp/dθ dari satu siklus mentah penuh derau (noise) tanpa smoothing atau rata-rata 50–100 siklus.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakpastian Pengukuran, Koreksi SAE J1349, dan Peta Brake Map</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan data daya mesin ke kondisi atmosfer acuan dan membangun peta efisiensi kontur BSFC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan faktor koreksi atmosfer SAE J1349 pada daya terukur dan menafsirkan pulau efisiensi BSFC.</p>
  <h4>Poin bahasan</h4><p>Kondisi referensi SAE J1349 (p_d = 99 kPa, T = 298 K); perambatan ketidakpastian pengukuran torsi/aliran; interpolasi kontur peta rem (brake map: sumbu x = rpm, sumbu y = BMEP, kontur = BSFC).</p>
  <h4>Definisi &amp; notasi</h4><p>cf = faktor koreksi daya atmosfer; p_d = tekanan udara kering aktual (kPa); T = suhu udara masuk (K); P_corr = daya terkoreksi (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kurangi tekanan barometer dengan tekanan uap air untuk memperoleh p_d. 2. Hitung cf = 1,18·[(99/p_d)·√(T/298)] − 0,18. 3. Hitung P_corr = cf · P_terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika daya terukur 81,37 kW diuji pada p_d = 95,5 kPa dan T = 305 K (32 °C), maka faktor koreksi cf = 1,0575 dan daya terkoreksi SAE adalah P_corr = 86,05 kW. Latihan: Mengapa daya mesin naturally aspirated turun lebih drastis dibanding mesin turbo saat diuji di dataran tinggi? (Jawaban: mesin NA bergantung langsung pada tekanan udara atmosfer yang menipis, sedangkan turbocharger dapat menaikkan putaran turbin untuk mengompensasi sebagian penurunan densitas udara masuk.)</p>
  <h4>Batas Cakupan</h4><p>Rumus koreksi di atas berlaku khusus untuk mesin bensin NA (aspirasi alami) sesuai SAE J1349; mesin turbo memiliki faktor eksponen berbeda.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 17A–17D. Rujukan: Heywood (2018), §2.10; Pulkrabek (2004), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tekanan barometer total (basah) langsung sebagai p_d tanpa mengurangkan tekanan parsial uap air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Desain Siklus, Elektrifikasi Hibrida, dan Studi Kasus Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mengintegrasikan pilihan arsitektur siklus (Otto, Diesel, Atkinson), sinergi sistem hibrida, strategi downsizing/VCR, bahan bakar alternatif, serta audit neraca energi terpadu.</p>
  <details>
  <summary><h3>A. Pemilihan Arsitektur Siklus: Otto, Diesel, atau Atkinson–Miller</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off termodinamika, densitas daya, biaya sistem, dan emisi ketiga keluarga siklus utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merekomendasikan arsitektur siklus optimal berdasarkan profil beban dan batas aplikasi nyata.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi termal ideal vs aktual; keunggulan Diesel pada beban berat/torsi rendah; keunggulan Atkinson–Miller pada efisiensi beban parsial; batasan knocking pada Otto.</p>
  <h4>Definisi &amp; notasi</h4><p>η_th,Otto = 1 − r_c^(1−γ); η_th,Diesel = 1 − r_c^(1−γ)[(r_co^γ − 1)/(γ(r_co − 1))]; r_co = rasio pancung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung efisiensi ideal masing-masing siklus pada γ = 1,35. 2. Evaluasi kebutuhan densitas daya (kW/L) dan biaya pascaperawatan. 3. Pilih siklus paling sesuai dengan duty cycle.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada γ = 1,35, siklus Otto r_c = 10,5 memiliki η_th = 56,1%, sedangkan Diesel r_c = 18 dengan r_co = 2,0 mencapai η_th = 58,3%. Latihan: Jelaskan mengapa mesin bensin Atkinson jarang digunakan tanpa bantuan turbocharging atau motor listrik pada kendaraan tunggal. (Jawaban: penutupan katup masuk terlambat menurunkan rasio kompresi efektif dan massa udara terperangkap sehingga densitas torsi putaran rendah serta akselerasi awal berkurang jika tidak dibantu turbocharger atau motor listrik.)</p>
  <h4>Batas Cakupan</h4><p>Efisiensi udara standar digunakan sebagai perbandingan teoretis awal; efisiensi rem riil juga dipengaruhi FMEP dan rugi panas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4–7. Rujukan: Heywood (2018), Bab 5 dan §15.1.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi Otto dan Diesel pada rasio kompresi yang sama tanpa memperhitungkan batas ketukan fisik mesin bensin.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus Kuantitatif Arsitektur Hibrida Seri–Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana elektrifikasi menutupi kelemahan torsi rendah mesin ekspansi berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung potensi penghematan bahan bakar saat menggeser titik operasi mesin ke pulau efisiensi BSFC terbaik.</p>
  <h4>Poin bahasan</h4><p>Arsitektur power-split (planetary gearset); pengisian daya baterai saat beban mesin rendah untuk menghindari efisiensi buruk; mematikan mesin saat idle/kecepatan merayap; efisiensi rem termal puncak mesin hibrida modern (40–42%).</p>
  <h4>Definisi &amp; notasi</h4><p>BTE = Brake Thermal Efficiency (%); η_elec = efisiensi jalur listrik (inverter + motor + baterai); penghematan bahan bakar relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi BTE mesin konvensional pada beban parsial khas. 2. Bandingkan dengan BTE puncak mesin hibrida Atkinson. 3. Hitung penghematan bahan bakar relatif ΔFC = (1 − BTE_lama/BTE_baru)·100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pergeseran efisiensi efektif mesin dari 32% menjadi 41% berkat operasi terkendali hibrida memangkas konsumsi bahan bakar dasar sebesar 22,0% (belum termasuk regenerasi pengereman). Latihan: Sebutkan dua alasan mengapa mesin hibrida dapat memakai rasio ekspansi tinggi 13:1–14:1 secara aman. (Jawaban: (1) penutupan katup masuk terlambat menjaga rasio kompresi efektif tetap rendah sehingga mencegah knocking, dan (2) motor listrik membantu akselerasi sehingga mesin tidak perlu dipaksa bekerja pada beban penuh putaran rendah yang rawan ketukan.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan sederhana mengabaikan rugi konversi bolak-balik baterai (round-trip efficiency ~80–85%).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7D dan 18A. Rujukan: Heywood (2018), §15.3–§15.4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor listrik meningkatkan efisiensi termodinamika intrinsik siklus (sebenarnya ia menggeser titik operasi ke zona efisiensi tinggi).</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Downsizing, VCR, dan Mitigasi LSPI</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis strategi modern untuk menekan rugi pemompaan dan gesekan sekaligus mempertahankan daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan BMEP yang dibutuhkan saat kapasitas mesin diperkecil (downsizing) dengan daya puncak tetap.</p>
  <h4>Poin bahasan</h4><p>Rasio downsizing = V_d,lama / V_d,baru; perpindahan titik beban rata-rata ke BMEP lebih tinggi; risiko Low-Speed Pre-Ignition (LSPI) pada mesin turbo GDI kecil; mekanisme multi-link VCR untuk rasio kompresi 8:1 (beban penuh) hingga 14:1 (beban ringan).</p>
  <h4>Definisi &amp; notasi</h4><p>V_d = kapasitas mesin (L); BMEP_baru = BMEP_lama · (V_d,lama/V_d,baru); VCR = Variable Compression Ratio.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan target torsi/daya yang sama. 2. Hitung rasio pengecilan kapasitas mesin. 3. Evaluasi BMEP baru dan periksa apakah batas knocking atau tekanan puncak silinder masih aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengecilan kapasitas mesin 2,0 L NA (BMEP = 10,0 bar) menjadi 1,33 L turbo dengan torsi maksimum sama menuntut BMEP = 15,0 bar. Latihan: Jika mesin diperkecil menjadi 1,0 L, berapa BMEP yang diperlukan? (Jawaban: 20,0 bar).</p>
  <h4>Batas Cakupan</h4><p>Di zona beban sangat tinggi, pengayaan bahan bakar (enrichment) untuk melindungi suhu turbin dapat membalikkan keuntungan konsumsi bahan bakar (downsizing limit).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12D dan 14E. Rujukan: Heywood (2018), §6.8 dan §15.2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beban mekanis puncak (bearing load) dan manajemen termal piston saat menaikkan BMEP di atas 20 bar.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Campuran Bahan Bakar Alternatif dan Implementasi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi sifat pembakaran, nilai kalor, dan penyesuaian siklus untuk bahan bakar rendah karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai kalor bawah (LHV) campuran bahan bakar alternatif dan menilai implikasinya terhadap sistem bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Angka oktan tinggi etanol (E85) yang mendukung r_c tinggi tetapi LHV lebih rendah; biodiesel (FAME/HVO) dengan angka setana tinggi; hidrogen (H₂) dengan energi penyalaan sangat rendah (risiko backfire) dan emisi nol karbon; e-fuel drop-in.</p>
  <h4>Definisi &amp; notasi</h4><p>LHV = Lower Heating Value (MJ/kg); w_i = fraksi massa komponen bahan bakar; AFR_stoich campuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi LHV masing-masing komponen murni. 2. Hitung LHV campuran berdasarkan fraksi massa: LHV_mix = Σ w_i · LHV_i. 3. Bandingkan kebutuhan laju aliran volume injektor dibanding bensin murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Campuran etanol E85 (85% massa etanol LHV = 26,8 MJ/kg dan 15% bensin LHV = 44,0 MJ/kg) memiliki LHV_mix = 29,38 MJ/kg. Karena lebih rendah dari bensin murni (~44 MJ/kg), laju massa bahan bakar yang diinjeksikan harus lebih besar sekitar 49,8% untuk energi panas yang sama. Latihan: Hitung LHV campuran E20 berbasis massa (Jawaban: 40,56 MJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan E85 di atas menggunakan fraksi massa; di stasiun pengisian umum E85 sering dinyatakan dalam fraksi volume (perlu konversi densitas).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10D. Rujukan: Heywood (2018), §3.8; Turns (2012), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menukar fraksi volume langsung dengan fraksi massa saat menghitung LHV campuran bahan bakar.</p>
  </details>
  <details>
  <summary><h3>E. Audit Siklus Lengkap: Neraca Energi dan Verifikasi Desain</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh pemodelan termodinamika, kinematika, gesekan, perpindahan panas, dan emisi dalam satu audit desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun dan memverifikasi neraca energi 100% mesin serta menghasilkan laporan kelayakan desain.</p>
  <h4>Poin bahasan</h4><p>Rekonsiliasi input energi bahan bakar (ṁ_f · LHV) terhadap daya rem, rugi pendingin, entalpi gas buang, serta radiasi/tak terukur; pemeriksaan konsistensi IMEP–FMEP–BMEP; checklist kepatuhan emisi dan ketahanan mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_fuel = ṁ_f · LHV (kW); P_b = daya rem (kW); Q̇_cool = panas pendingin (kW); Q̇_exh = panas gas buang (kW); Q̇_misc = rugi radiasi/lain-lain (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung daya energi bahan bakar masuk Q̇_fuel. 2. Ukur atau hitung tiap kanal keluaran (P_b, Q̇_cool, Q̇_exh, Q̇_misc). 3. Verifikasi selisih penutupan neraca energi mendekati nol (±3–5%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit satu titik operasi beban tinggi mencatat daya rem 36%, pendingin 26%, gas buang 31%, dan rugi radiasi/tak terukur 7% (jumlah total = 100%). Latihan: Jika Q̇_fuel = 150 kW dengan pembagian yang sama, hitung daya rem dan panas pendingin dalam kW (Jawaban: P_b = 54,0 kW dan Q̇_cool = 39,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Laporan verifikasi mencakup analisis tunak; transien start dingin dan durabilitas jangka panjang memerlukan pengujian endurance khusus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Seluruh Bab 1–18. Rujukan: Heywood (2018), §12.1 dan §15.5; Pulkrabek (2004), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan neraca energi mesin yang berjumlah 85% atau 115% tanpa menginvestigasi galat kalibrasi sensor aliran atau kehilangan panas.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Heywood, J. B. (2018).</strong> <em>Internal Combustion Engine Fundamentals</em> (2nd ed.). New York: McGraw Hill. ISBN <code>978-1-260-11610-6</code>. <a href="https://www.mheducation.com/highered/mhp/product/internal-combustion-engine-fundamentals-2e.html">https://www.mheducation.com/highered/mhp/product/internal-combustion-engine-fundamentals-2e.html</a></li>
  <li><strong>Pulkrabek, W. W. (2004).</strong> <em>Engineering Fundamentals of the Internal Combustion Engine</em> (2nd ed.). Upper Saddle River, NJ: Prentice Hall. ISBN <code>978-0-13-140570-7</code>.</li>
  <li><strong>Turns, S. R. (2012).</strong> <em>An Introduction to Combustion: Concepts and Applications</em> (3rd ed.). New York: McGraw-Hill. ISBN <code>978-0-07-338019-3</code>.</li>
</ol>
