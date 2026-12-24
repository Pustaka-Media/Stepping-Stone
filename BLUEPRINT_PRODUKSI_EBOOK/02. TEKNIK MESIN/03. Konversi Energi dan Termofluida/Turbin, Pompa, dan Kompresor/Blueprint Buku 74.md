<h1>Turbin Uap Bertingkat: Dari Superheat hingga Kondensasi</h1>

<h2>Daftar Bab Buku 74</h2>

<p><strong>Batas Cakupan:</strong> Turbin uap sebagai mesin: konfigurasi (single-cylinder, multi-cylinder — HP/IP/LP); jenis stage (Curtis, Rateau, Parsons, kombinasi); blade row dan diaphragm; steam extraction untuk feedwater heating; pengaturan governor (throttle/nozzle); kondensasi di exhaust dan back-pressure turbin; lubrication dan gland sealing; blade vibration (avoid resonances); operasi dan proteksi overspeed. TIDAK membahas siklus Rankine dan efisiensi pembangkit (milik Buku 67 (Konversi Energi dan Termofluida)), tidak membahas PLTU operasi (milik Buku 25 (Konversi Energi dan Termofluida)), dan tidak membahas desain sudu dan fluida dinamika penuh (di luar cakupan seri ini).</p>

<p><strong>Pustaka Acuan Utama:</strong> [S1] Bloch, H. P., &amp; Singh, M. P. (2009). <em>Steam Turbines: Design, Applications, and Re-Rating</em> (2nd ed.). McGraw-Hill. ISBN 978-0-07-150821-6; [S2] Zhao, D., Dixon, S. L., &amp; Hall, C. (2025). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (8th ed.). Butterworth-Heinemann. ISBN 978-0-443-29831-8; [S3] American Petroleum Institute (2020). <em>API Standard 612: Petroleum, Petrochemical, and Natural Gas Industries — Steam Turbines — Special-Purpose Applications</em> (8th ed.). API; [S4] International Electrotechnical Commission (2020). <em>IEC 60045-1:2020 — Steam Turbines — Part 1: Specifications</em> (2nd ed.). IEC. ISBN 978-2-8322-8313-4; [S5] ASME (2004, reaffirmed 2014). <em>ASME PTC 6-2004: Steam Turbines — Performance Test Codes</em>. ASME; [S6] El-Wakil, M. M. (1984). <em>Powerplant Technology</em>. McGraw-Hill. ISBN 0-07-019288-X; [S7] Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed., SI Units). McGraw-Hill Education. ISBN 978-981-3157-87-3.</p>

<details>
<summary><h2>Bab 1: Arsitektur Dasar dan Klasifikasi Turbin Uap sebagai Mesin Ekspansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kedudukan turbin uap sebagai mesin penggerak mula berputar berbasis ekspansi uap, mencakup pemetaan komponen utama, konversi energi di lintasan uap, klasifikasi menurut tekanan serta arah aliran, dan batas integrasi terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Kedudukan Turbin Uap sebagai Mesin Penggerak Mula Berputar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi mekanis turbin uap dalam mengubah entalpi uap bertekanan tinggi menjadi kerja poros tanpa membahas optimalisasi siklus termal pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan alur konversi energi dari nosel masuk hingga kopling poros keluar serta membedakan lingkup analisis mesin turbin terhadap analisis siklus Rankine.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur dasar turbin uap mencakup komponen diam (casing, nosel, diafragma, bantalan) dan komponen berputar (poros rotor, cakram atau drum, barisan sudu jalan). Konversi energi berlangsung dalam dua tahap berurutan: penurunan entalpi menaikkan kecepatan uap di saluran diam, lalu perubahan momentum sudut uap memutar rotor. Buku ini menempatkan turbin sebagai unit mesin tersendiri sesuai standar spesifikasi IEC 60045-1:2020 [S4] dan API 612:2020 [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi spesifik uap h (kJ/kg); entalpi stagnasi h_0 = h + c^2 / (2000) (kJ/kg) dengan kecepatan absolut c (m/s); laju aliran massa m_dot (kg/s); daya poros mekanis P_shaft (kW); kecepatan putar N (rpm); kecepatan sudut ω = 2πN / 60 (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya mekanis ideal lintasan uap dihitung dari P_ideal = m_dot × (h_01 - h_02s), sedangkan daya poros aktual memperhitungkan efisiensi internal η_i dan efisiensi mekanis bantalan η_m sehingga P_shaft = η_m × m_dot × (h_01 - h_02). Langkah identifikasi awal dimulai dengan menetapkan kondisi uap masuk (p_1, T_1), tekanan buang (p_2), laju massa nominal, dan putaran sinkron atau beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin penggerak mekanis menerima uap 12 kg/s dengan penurunan entalpi aktual Δh = 620 kJ/kg dan efisiensi mekanis bantalan 0,985. Daya poros aktualnya adalah P_shaft = 0,985 × 12 × 620 = 7.328,4 kW ≈ 7,33 MW. Latihan: hitung laju aliran massa yang diperlukan bila daya poros target 9,5 MW pada Δh = 650 kJ/kg dan η_m = 0,98 (jawaban acuan: ≈ 14,91 kg/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efisiensi termal total siklus Rankine maupun tata letak boiler dan menara pendingin (milik Buku 67, Konversi Energi dan Termofluida). Pembahasan dibatasi pada batas flensa uap masuk, flensa buang, sambungan ekstraksi, dan kopling poros keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk konfigurasi silinder (Bab 2), klasifikasi tingkat (Bab 4–7), dan standar uji penerimaan mesin (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan efisiensi mekanis bantalan (biasanya 0,97–0,99) dengan efisiensi isentropik internal lintasan uap (0,75–0,92).</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Turbin Berdasarkan Tekanan Masuk, Tekanan Buang, dan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kategori turbin uap industri dan pembangkit berdasarkan rentang tekanan uap serta mode tekanan keluarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kategori turbin uap (condensing, back-pressure, extraction, atau reheat) berdasarkan parameter tekanan dan kebutuhan proses hilir.</p>
  <h4>Poin bahasan</h4>
  <p>Menurut kondisi exhaust, turbin terbagi menjadi turbin kondensasi (p_2 di bawah atmosfer, lazim 5–15 kPa abs) dan turbin tekanan balik atau back-pressure (p_2 di atas atmosfer untuk uap proses). Menurut fitur aliran antara, dikenal turbin non-ekstraksi, ekstraksi tunggal/ganda, dan reheat. Dalam praktik industri proses, API 612:2020 [S3] membedakan turbin special-purpose untuk keandalan tinggi dari unit general-purpose.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan absolut p (MPa abs atau kPa abs); rasio ekspansi Π = p_1 / p_2; tekanan jenuh uap p_sat(T); derajat superheat ΔT_sh = T_1 - T_sat(p_1) (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio ekspansi dihitung dari Π = p_1 / p_2. Untuk uap superheat bertekanan 10 MPa abs dan exhaust kondensor 7 kPa abs, Π mencapai lebih dari 1.400 sehingga volume spesifik uap mengembang sangat drastis. Klasifikasi ditentukan melalui matriks empat parameter: daya poros, tekanan uap masuk, kondisi exhaust, dan kontinuitas beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin back-pressure pabrik petrokimia beroperasi pada p_1 = 4,2 MPa abs dan p_2 = 0,42 MPa abs sehingga Π = 10, sedangkan unit kondensasi dengan p_1 = 12,0 MPa abs dan p_2 = 0,008 MPa abs memiliki Π = 1.500. Latihan: tentukan rasio ekspansi unit ekstraksi yang menerima uap 6,0 MPa abs dengan tekanan buang 0,012 MPa abs dan nilai Π untuk port ekstraksi 0,8 MPa abs (Π_total = 500; Π_ekstraksi = 7,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang jaringan pipa uap pabrik atau sistem desuperheater eksternal. Detail perilaku termodinamika kondensasi di baris sudu akhir diulas khusus pada Bab 13 dan 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data masukan spesifikasi proyek dari Subbab 1.A menuju pemilihan susunan casing HP/IP/LP pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan turbin back-pressure dengan turbin kondensasi dalam kapasitas volume exhaust; turbin kondensasi memerlukan luas aliran akhir jauh lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Arah Aliran Uap: Turbin Aksial, Radial Masuk, dan Radial Keluar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan geometri lintasan aliran utama uap di dalam turbin dan alasan dominasi desain aksial pada kapasitas menengah hingga besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa turbin uap multi-tingkat daya tinggi umumnya bertipe aksial dan mengidentifikasi ceruk aplikasi turbin radial.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin aksial, uap bergerak sejajar sumbu rotor sehingga mudah menumpuk banyak tingkat ekspansi pada satu poros dan menampung peningkatan volume spesifik yang besar dari hulu ke hilir. Turbin radial (misalnya konfigurasi aliran keluar Ljungström atau radial-inflow kecil) kompak untuk laju aliran kecil hingga menengah. Pemilihan arah aliran mengikuti rujukan Zhao, Dixon, dan Hall (2025) [S2] serta Bloch dan Singh (2009) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen kecepatan aksial c_x (m/s), tangensial c_θ (m/s), dan radial c_r (m/s); diameter rata-rata sudu D_m (m); tinggi sudu L_b (m); luas anulus aliran A_ann = π D_m L_b (m^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kontinuitas satu dimensi pada tiap baris sudu aksial menyatakan m_dot = ρ × A_ann × c_x = ρ × π D_m L_b × c_x. Karena densitas ρ turun tajam sepanjang ekspansi, tinggi sudu L_b dan/atau diameter rata-rata D_m wajib membesar agar c_x tetap dalam rentang desain (lazim 60–220 m/s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laju aliran uap 40 kg/s mengalir pada ρ = 1,2 kg/m^3, D_m = 1,6 m, dan c_x = 120 m/s, maka tinggi sudu yang diperlukan adalah L_b = 40 / (1,2 × π × 1,6 × 120) ≈ 0,055 m (55 mm). Latihan: hitung L_b jika ρ turun menjadi 0,06 kg/m^3 di tingkat akhir pada c_x = 200 m/s dan D_m = 2,4 m (jawaban: ≈ 0,442 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan numerik aliran tiga dimensi atau CFD sudu. Analisis difokuskan pada geometri anulus dan pemilihan arsitektur mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan ukuran saluran uap pada Bab 2 dan diagram kecepatan satu dimensi pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan volume spesifik uap di ujung tekanan rendah sehingga menganggap tinggi sudu sepanjang poros konstan.</p>
  </details>
  <details>
  <summary><h3>D. Komponen Stasioner, Rotor, dan Jalur Beban Mekanis Utama</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan inventaris struktural inti turbin uap beserta jalur penyaluran gaya dorong aksial, torsi, dan beban statis ke fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri jalur beban mekanis dari gaya uap pada sudu menuju bantalan jurnal, bantalan aksial, dan baut casing.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen utama turbin mencakup stop/trip valve, control valve, steam chest, casing bertekanan, diafragma dan nozzle ring, poros rotor (monoblok atau cakram terpasang), bantalan jurnal hidrodinamik, thrust bearing tipe Kingsbury/tilting-pad, kopling, serta sistem turning gear. Torsi disalurkan dari sudu → akar sudu → cakram/drum → poros → kopling. Gaya dorong aksial akibat beda tekanan melintasi sudu ditahan balance piston dan thrust bearing [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi poros T = P_shaft / ω (N·m); gaya aksial netto F_ax (N); tekanan bantalan rata-rata p_brg (MPa); tegangan geser nominal poros τ (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Torsi transmisi pada putaran sinkron 3.000 rpm (50 Hz) atau 3.600 rpm (60 Hz) dihitung melalui T = P_shaft / (2πN/60). Setiap sambungan casing menahan gaya pemisahan dalam akibat tekanan uap dikali luas proyeksi belahan horizontal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin 150 MW berputar pada 3.000 rpm (ω = 314,16 rad/s) menyalurkan torsi poros T = 150 × 10^6 / 314,16 ≈ 477,46 kN·m. Latihan: hitung torsi poros jika daya tetap 150 MW tetapi putaran 3.600 rpm pada jaringan 60 Hz (jawaban: ≈ 397,89 kN·m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan detail fondasi beton bertulang atau desain sistem kelistrikan generator. Detail konstruksi casing diuraikan pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pemodelan diafragma (Bab 8), sistem pelumasan bantalan (Bab 15), dan balance piston (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh beban aksial otomatis saling meniadakan tanpa memperhitungkan variasi tekanan saat perubahan beban atau gangguan ekstraksi.</p>
  </details>
  <details>
  <summary><h3>E. Kondisi Uap Superheat, Jenuh, dan Ekspansi Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan turbin uap dipecah menjadi banyak tingkat ekspansi alih-alih satu nosel dan satu roda sudu tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara kasar jumlah tingkat turbin yang dibutuhkan berdasarkan penurunan entalpi total dan batas kecepatan keliling sudu.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi penuh dari kondisi superheat ke kondensor menghasilkan penurunan entalpi 900–1.400 kJ/kg. Jika ditangani dalam satu tingkat, kecepatan pancaran uap c_1 melampaui 1.300 m/s sehingga kecepatan keliling optimum u akan melampaui batas kekuatan tegangan sentrifugal material sudu baja (umumnya u ≤ 400–550 m/s untuk baris akhir dan lebih rendah di tingkat dalam). Pemecahan menjadi banyak tingkat (compounding) menjaga u dan c_1 dalam batas aman dan efisien [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan isentropik ideal per tingkat c_0 = √(2.000 × Δh_stage) (m/s); kecepatan keliling sudu u = π D_m N / 60 (m/s); rasio kecepatan u/c_0; penurunan entalpi total Δh_tot (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tiap tingkat hanya menyerap Δh_stage dengan batas kecepatan optimum u/c_0 ≈ 0,45–0,50 (impuls) atau 0,65–0,75 (reaksi 50%), maka estimasi jumlah tingkat minimum adalah z ≈ Δh_tot / Δh_stage (dengan memperhitungkan reheat factor 1,03–1,06 pada unit multi-tingkat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Δh_tot = 1.050 kJ/kg dan target kecepatan keliling u = 180 m/s pada tingkat impuls (u/c_0 = 0,48 → c_0 = 375 m/s), kapasitas entalpi per tingkat adalah Δh_stage = c_0^2 / 2.000 = 375^2 / 2.000 ≈ 70,3 kJ/kg. Jumlah tingkat kasar z ≈ 1.050 / 70,3 ≈ 15 tingkat. Latihan: ulangi perhitungan untuk u = 220 m/s dan u/c_0 = 0,50 (jawaban: c_0 = 440 m/s, Δh_stage = 96,8 kJ/kg, z ≈ 11 tingkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus siklus Rankine atau sifat tabel uap lengkap; properti h dan s diasumsikan diperoleh dari standar IAPWS-IF97 atau tabel uap acuan [S7].</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani konsep ekspansi bertingkat menuju tingkat Curtis (Bab 5), Rateau (Bab 6), dan Parsons (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas tegangan sentrifugal pada akar sudu saat menaikkan diameter rotor demi mengurangi jumlah tingkat.</p>
  </details>
  <details>
  <summary><h3>F. Standar Industri Acuan dan Batas Cakupan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar teknis yang mengatur spesifikasi, keselamatan, pengujian, dan dokumentasi turbin uap agar konsisten sepanjang buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan standar IEC 60045-1, API 612, dan ASME PTC 6 ke tahapan rekayasa mesin turbin yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi turbin generator darat umumnya merujuk pada IEC 60045-1:2020 [S4] yang mencakup persyaratan desain, otomasi governor elektronik, dan keselamatan produk. Turbin penggerak mekanis kritis pada migas dan petrokimia mengikuti API 612:2020 [S3] termasuk syarat rotor dynamics dan uji mekanis tanpa beban. Pengujian penerimaan kinerja termal merujuk ASME PTC 6-2004 (reaffirmed 2014) [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah normatif: Rated Output (kW/MW), Maximum Continuous Speed (N_mcs, rpm), Trip Speed (N_trip, rpm), Specific Steam Consumption (SSC, kg/kWh), Heat Rate (kJ/kWh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan standar: (1) identifikasi jenis beban (generator listrik vs kompresor/pompa industri), (2) tentukan yurisdiksi dan standar kontrak pengadaan, (3) petakan uji pabrik (mechanical run test, overspeed test) dan uji lapangan (performance acceptance test).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin API 612 untuk penggerak kompresor sentrifugal, kecepatan maksimum kontinu N_mcs lazim ditetapkan 105% dari kecepatan nominal, sedangkan titik trip overspeed disetel pada sekitar 110% dari N_mcs (atau sesuai kurva pabrikan pada Lampiran D API 612). Latihan: tentukan rentang N_mcs dan trip speed nominal untuk turbin dengan kecepatan operasi normal 5.000 rpm (N_mcs = 5.250 rpm; trip ≈ 5.775 rpm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi operasi PLTU nasional atau prosedur sinkronisasi jaringan transmisi listrik (milik Buku 25 dan disiplin Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kerangka acuan normatif untuk seluruh bab mekanis serta menjadi titik verifikasi pada pengujian kinerja di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan klausul turbin general-purpose API 611 untuk layanan kritis yang mensyaratkan API 612 tanpa persetujuan pemilik fasilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konfigurasi Silinder Tunggal dan Multi-Silinder (HP, IP, LP) serta Tata Letak Poros</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan susunan fisik casing tunggal versus multi-silinder bertekanan tinggi, menengah, dan rendah, termasuk pengaturan aliran ganda dan konfigurasi tandem-compound maupun cross-compound.</p>
  <details>
  <summary><h3>A. Turbin Silinder Tunggal: Batasan Daya dan Rentang Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan kesederhanaan, ukuran kompak, dan batas teknis turbin satu silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kelayakan konfigurasi single-cylinder berdasarkan tekanan uap masuk, kapasitas daya, dan panjang bentang rotor.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin silinder tunggal menempatkan seluruh tingkat ekspansi dalam satu casing dan satu bentang rotor di antara dua bantalan jurnal. Konfigurasi ini hemat ruang, berbiaya investasi rendah, dan lazim digunakan pada unit industri 1–100 MW (baik back-pressure maupun kondensasi non-reheat). Kendala utamanya timbul ketika perbedaan suhu antara zona uap masuk panas dan zona kondensor dingin memicu distorsi termal casing dan lendutan poros berlebih [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang bentang bantalan L_span (m); selisih suhu aksial casing ΔT_ax (°C); kecepatan kritis poros pertama N_cr1 (rpm); kapasitas daya P_max (MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kelayakan dilakukan dengan memeriksa: (1) apakah rasio bentang poros terhadap diameter masih menjaga margin dari kecepatan kritis, (2) apakah ekspansi termal aksial dapat diserap ruang bebas aksial sudu, dan (3) apakah kapasitas exhaust muat dalam satu baris sudu akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit industri 25 MW dengan uap 6,5 MPa abs / 480 °C ke kondensor 10 kPa abs umumnya cukup memakai satu silinder aliran tunggal dengan 14–18 tingkat. Latihan: identifikasi dua risiko termomekanis utama jika unit tersebut dipaksa menangani uap 16 MPa abs / 540 °C dalam satu casing (gradien suhu ekstrem dan selisih tebal dinding flensa masuk vs exhaust).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi elemen hingga untuk analisis lendutan poros atau pemuaian fondasi beton.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung sebelum masuk ke susunan multi-silinder HP/IP/LP pada Subbab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih casing tunggal hanya demi menekan biaya awal tanpa menghitung selisih muai termal antara sisi superheat dan sisi basah.</p>
  </details>
  <details>
  <summary><h3>B. Susunan Multi-Silinder HP, IP, dan LP pada Turbin Daya Besar</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemisahan fungsi termomekanis ke dalam silinder tekanan tinggi (HP), menengah (IP), dan rendah (LP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tuntutan material, ketebalan dinding, dan ukuran anulus pada masing-masing silinder HP, IP, dan LP.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan menjadi silinder HP, IP, dan LP memungkinkan setiap casing dioptimalkan terhadap tekanan, suhu, dan volume uap lokal. Casing HP berdiameter kecil tetapi berdinding tebal dari baja paduan tahan rangkak (creep-resistant, misalnya Cr-Mo-V) untuk tekanan tinggi. Casing IP menerima uap reheat bertemperatur tinggi dengan tekanan sedang. Casing LP berdiameter sangat besar tetapi berdinding baja karbon fabrikasi tipis dengan penguat rusuk untuk menampung volume uap kondensor [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang tekanan tipikal HP (10–25+ MPa), IP (2–5 MPa), LP (0,2–0,6 MPa hingga vakum 5–10 kPa abs); parameter tegangan rangkak σ_creep (MPa); volume spesifik v (m^3/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan casing: tentukan kondisi uap di batas HP/IP (pipa cold reheat dan hot reheat) serta IP/LP (crossover pipe). Bandingkan ketebalan dinding perkiraan silinder tipis t ≈ p D_i / (2 σ_allow) sebagai indikator awal perbandingan dimensi HP terhadap LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk diameter dalam D_i = 1,2 m pada HP (p = 16 MPa, σ_allow = 110 MPa), estimasi t ≈ 16 × 1.200 / 220 ≈ 87 mm. Sebaliknya di zona LP (p = 0,4 MPa, D_i = 3,2 m, σ_allow = 120 MPa), t ≈ 0,4 × 3.200 / 240 ≈ 5,3 mm (praktis ditambah pengaku struktural dan batas ketebalan fabrikasi). Latihan: hitung rasio tebal dinding teoretis HP terhadap zona LP pada data tersebut (≈ 16,4 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi tekanan reheat siklus pembangkit (cakupan Buku 67). Pembahasan terfokus pada pemisahan konstruksi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pipa crossover, pengaturan aliran ganda (Subbab 2.C), dan konstruksi double-shell casing (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap casing LP hanya perlu menahan tekanan atmosfer dari dalam; pada kondisi vakum, casing LP justru menerima beban tekan eksternal atmosfer.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Aliran Tunggal, Aliran Ganda (Double-Flow), dan Penyeimbangan Gaya Aksial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pembelahan aliran uap menjadi dua arah simetris guna menggandakan kapasitas exhaust sekaligus meniadakan gaya dorong aksial netto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan gaya aksial dan pengurangan panjang sudu akhir saat beralih dari LP aliran tunggal ke aliran ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kapasitas besar, satu baris sudu akhir tidak sanggup melewatkan volume uap kondensor tanpa melampaui batas tinggi sudu dan kecepatan aksial. Dengan membelah uap masuk di tengah silinder ke kiri dan kanan (double-flow), tiap sisi hanya menanggung 50% laju aliran massa dan gaya dorong aksial kedua sisi saling meniadakan secara simetris. Konsep serupa juga lazim dipakai pada casing IP besar [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah aliran exhaust n_flow (1, 2, 4, atau 6); luas exhaust per aliran A_ex (m^2); laju aliran massa per exhaust m_dot_ex = m_dot_LP / n_flow (kg/s); rugi kecepatan keluar (leaving loss) Δh_L = c_ex^2 / 2.000 (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan membagi aliran menjadi n_flow exhaust identik, luas total exhaust menjadi n_flow × A_ex. Jika kecepatan keluar c_ex dipertahankan, maka volume yang dapat ditampung meningkat n_flow kali lipat; sebaliknya jika m_dot tetap, c_ex turun sebesar 1/n_flow dan leaving loss turun drastis sebesar 1/n_flow^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu aliran LP memiliki leaving loss 36 kJ/kg pada satu aliran exhaust. Jika aliran dibagi sama rata ke dua exhaust identik (double-flow) dengan luas masing-masing sama seperti semula, kecepatan keluar menjadi separuhnya sehingga leaving loss per kg turun menjadi 36 / 2^2 = 9 kJ/kg. Latihan: hitung penghematan rugi leaving loss jika empat aliran exhaust digunakan dibanding dua aliran pada laju total tetap (faktor 1/4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang kondensor permukaan di bawah casing LP atau tata letak pipa sirkulasi air pendingin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar untuk penataan gabungan beberapa silinder LP pada poros tandem-compound (Subbab 2.D) dan beban thrust bearing (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa ketidaksimetrisan kecil pada celah seal atau ekstraksi sebelah sisi tetap memunculkan gaya aksial sisa yang wajib ditahan thrust bearing.</p>
  </details>
  <details>
  <summary><h3>D. Tata Letak Poros: Tandem-Compound dan Cross-Compound</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan susunan segaris satu poros (tandem-compound) terhadap susunan dua poros sejajar (cross-compound) untuk turbin berkapasitas sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara tandem-compound dan cross-compound berdasarkan ketersediaan ruang, kapasitas daya, dan kecepatan putar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tandem-compound, semua silinder (HP, IP, satu hingga tiga silinder LP double-flow) dikopel segaris pada satu poros yang menggerakkan satu generator sinkron. Pada cross-compound, HP/IP menggerakkan satu generator (misalnya 3.600 rpm) sedangkan unit LP besar menggerakkan generator kedua pada putaran lebih rendah (1.800 rpm) untuk menurunkan tegangan sentrifugal sudu akhir panjang. Cross-compound lebih fleksibel untuk unit raksasa namun membutuhkan ruang turbin hall dan sistem kontrol sinkronisasi lebih rumit [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan putar tinggi N_1 (rpm) dan rendah N_2 (rpm); panjang total rangkaian poros L_train (m); jumlah kopling n_c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tata letak membandingkan: panjang train aksial, kompleksitas bantalan dan alignment termal, kebutuhan dua generator vs satu generator, serta batas panjang sudu akhir (last-stage blade, LSB) terhadap tegangan sentrifugal σ_cf ∝ ρ_mat × u^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada frekuensi 60 Hz, satu set poros LP 1.800 rpm memiliki kecepatan sudut separuh dari 3.600 rpm sehingga tegangan sentrifugal pada geometri sudu yang sama turun menjadi (1/2)^2 = 25%. Latihan: jelaskan konsekuensi jumlah kutub generator untuk 1.500 rpm pada sistem 50 Hz (4 kutub dibanding 2 kutub pada 3.000 rpm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema eksitasi dan proteksi elektrik generator ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan manajemen ekspansi aksial diferensial antara rotor dan casing (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun terlalu banyak silinder pada satu poros tandem tanpa memperhitungkan akumulasi pemuaian termal poros terhadap titik jangkar (anchor point).</p>
  </details>
  <details>
  <summary><h3>E. Penentuan Titik Jangkar (Anchor Point) dan Arah Ekspansi Termal Poros</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana turbin multi-silinder mengatur arah pemuaian casing dan rotor agar celah aksial sudu tetap aman selama start-up maupun beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan lokasi titik tetap (fixed point) serta arah pemuaian casing dan rotor dari HP menuju LP.</p>
  <h4>Poin bahasan</h4>
  <p>Saat dipanaskan dari suhu ruang ke 540 °C, casing dan rotor sepanjang 15–20 m memuai belasan hingga puluhan milimeter. Untuk mencegah gesekan sudu (axial rub), satu titik pada pondasi ditetapkan sebagai fixed anchor point (umumnya di sisi LP tengah atau di antara IP–LP) sehingga casing meluncur di atas sliding key/feet ke arah depan. Sementara itu rotor dijangkarkan secara aksial oleh thrust bearing agar ekspansi diferensial ΔL_diff = L_rotor - L_casing tetap dalam batas celah aman [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien muai termal linier α (1/°C, baja paduan ≈ 11,5–13,0 × 10^-6 /°C); perubahan suhu ΔT (°C); pemuaian linier ΔL = α L_0 ΔT (mm); ekspansi diferensial ΔL_diff (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pemuaian bebas masing-masing segmen dengan ΔL = α × L_0 × ΔT. Letakkan thrust bearing sedekat mungkin dengan bagian paling kritis (silinder HP/IP dengan celah aksial sempit) agar ekspansi diferensial terakumulasi ke arah sisi LP yang memiliki celah aksial lebih longgar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotor baja paduan (α = 12 × 10^-6 /°C) sepanjang 8,0 m mengalami kenaikan suhu rata-rata ΔT = 260 °C dari kondisi dingin ke operasi. Pemuaian totalnya ΔL = 12 × 10^-6 × 8.000 × 260 ≈ 24,96 mm. Latihan: hitung pemuaian casing jika suhu rata-ratanya 210 °C pada panjang sama, dan hitung selisih ekspansi diferensial (ΔL_casing ≈ 20,16 mm; ΔL_diff ≈ 4,80 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis tegangan termal transien lokal akibat ketidakseragaman suhu dinding atas-bawah (dibahas pada Bab 3 dan 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri multi-silinder dengan instrumen pengawasan ekspansi diferensial saat pemanasan turbin di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kunci pengikat kaki casing secara kaku di kedua ujung sehingga mencegah pemuaian bebas dan menimbulkan tekukan casing (hogging/sagging).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Geometri Casing, Pemisahan Horisontal, dan Ketahanan Termomekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi casing bertekanan, sambungan belahan horizontal, arsitektur dinding ganda (double-shell) untuk uap bertekanan tinggi, penyangga pipa uap, dan distorsi termal casing.</p>
  <details>
  <summary><h3>A. Casing Belahan Horisontal, Flensa Baut, dan Kerapatan Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan turbin aksial hampir selalu memakai belahan horizontal (horizontal split) untuk kemudahan inspeksi dan tantangan merapatkan flensanya pada tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya pemisah casing pada sambungan horizontal dan menjelaskan fungsi pemanas baut (bolt heating).</p>
  <h4>Poin bahasan</h4>
  <p>Casing atas dan bawah disatukan dengan flensa tebal serta deretan baut bertegangan tinggi agar rotor dapat diangkat vertikal saat overhaul. Pada tekanan tinggi, gaya pemisah uap menuntut flensa sangat tebal yang lambat memanas sehingga menimbulkan perbedaan suhu terhadap dinding casing yang lebih tipis. Pengencangan baut berdiameter besar lazim menggunakan pemanas batang listrik atau hydraulic tensioner untuk menghasilkan prategang terukur [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan dalam p_in (MPa); lebar proyeksi dalam D_in (m); gaya pemisah per satuan panjang f_sep = p_in × D_in (kN/m); prategang baut σ_bolt (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya pemisah sepanjang belahan dihitung dari F_sep = ∫ p(x) D(x) dx. Luas penampang baut total minimum ditentukan agar gaya klem prategang melebihi F_sep dengan faktor keamanan penyegelan 1,3–1,6 guna menjaga kontak logam-ke-logam (metal-to-metal joint) tanpa kebocoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu zona casing HP sepanjang 1,2 m memiliki tekanan rata-rata 8 MPa dan diameter dalam rata-rata 0,9 m. Gaya pemisah total pada setengah bagian casing adalah F_sep = 8.000 × 0,9 × 1,2 = 8.640 kN. Latihan: jika tersedia 16 baut di kedua sisi (total 32 baut) dengan gaya klem masing-masing 400 kN, periksa faktor penyegelan (total klem = 12.800 kN; rasio = 1,48).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang ulir khusus atau prosedur metalurgi pembuatan baja tempa baut ASTM A193 secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan untuk perbandingan terhadap casing berdinding ganda pada Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan relaksasi rangkak (creep relaxation) baut setelah ribuan jam operasi pada suhu di atas 450 °C.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Casing Dinding Ganda (Double-Shell) dan Barrel Casing</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana casing dalam dan luar membagi beda tekanan dan beda suhu untuk mengurangi ketebalan flensa di zona HP/IP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan distribusi beda tekanan pada single-shell vs double-shell casing serta mengidentifikasi kapan barrel casing diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tekanan uap masuk tinggi (≥ 10–14 MPa), casing tunggal memerlukan flensa ekstrem yang rentan retak termal saat start-up cepat. Casing dinding ganda menempatkan uap buang HP (atau uap ekstraksi antara) di rongga antara inner casing dan outer casing sehingga masing-masing dinding hanya menanggung sebagian beda tekanan dan gradien suhu. Untuk tekanan superkritis ekstrem, barrel casing (tanpa belahan horizontal) dipakai pada inner atau outer shell guna meniadakan flensa tebal [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan uap masuk p_1 (MPa); tekanan rongga antara p_mid (MPa); tekanan atmosfer p_atm (MPa); beda tekanan dinding dalam Δp_in = p_1 - p_mid; dinding luar Δp_out = p_mid - p_atm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ketebalan relatif dinding: bandingkan Δp_in dan Δp_out terhadap p_1 - p_atm. Semakin seimbang pembagian tekanan, semakin tipis masing-masing dinding dan semakin cepat respons pemanasan casing saat ramp-up beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika p_1 = 16,5 MPa dan tekanan ruang antara p_mid = 4,5 MPa, maka dinding dalam menanggung Δp_in = 12,0 MPa (dengan suhu luar rongga lebih panas sehingga gradien termal turun), dan dinding luar hanya menanggung Δp_out ≈ 4,4 MPa. Latihan: tentukan pembagian tekanan jika p_1 = 18 MPa dan p_mid = 6 MPa (Δp_in = 12 MPa; Δp_out ≈ 5,9 MPa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis kelelahan termal siklik berbasis FEM pada sudut lubang nosel.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman tentang keterbatasan start-up termal dan batas laju pemanasan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan suhu luar inner casing dengan suhu ruang; rongga antara justru diisi uap bertekanan dan bersuhu menengah yang aktif mengkondisikan dinding.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Material Casing dan Fenomena Rangkak (Creep)</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemilihan logam paduan casing berdasarkan peta suhu operasi dari HP yang membara hingga LP yang lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan kelas material casing (baja karbon, Cr-Mo, Cr-Mo-V, atau baja paduan krom tinggi) dengan zona suhu operasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Casing LP dan zona di bawah ± 350 °C cukup menggunakan baja karbon cor atau pelat fabrikasi. Di rentang 400–540 °C, baja paduan rendah Cr-Mo atau Cr-Mo-V dipakai karena tahan terhadap rangkak (deformasi permanen lambat di bawah tegangan tetap dan suhu tinggi). Di atas 565–600 °C pada unit ultra-supercritical, paduan martensitik 9–12% Cr menjadi pilihan utama [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu operasi T_op (°C); umur desain creep t_design (lazim 100.000–200.000 jam); tegangan izin creep σ_allow (MPa); parameter Larson-Miller LMP = T_K × (C + log_10 t_r) × 10^-3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan material mengikuti: (1) identifikasi suhu logam maksimum di steam chest dan ring masuk, (2) verifikasi batas kekuatan creep pada umur desain, (3) pemeriksaan ketahanan terhadap oksidasi uap dan erosi aliran basah di sisi LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah paduan Cr-Mo-V dengan konstanta Larson-Miller C = 20 diuji pada suhu 813 K (540 °C) untuk target umur 100.000 jam (log_10 t_r = 5): LMP = 813 × (20 + 5) × 10^-3 = 20,325. Latihan: hitung LMP pada suhu 838 K (565 °C) untuk umur sama (jawaban: 20,950 — menunjukkan kenaikan tuntutan material akibat tambahan 25 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan perbaikan cacat coran casing atau prosedur PWHT secara detail bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan batas tegangan termal pada saat start-up dingin/panas di Bab 18 dan erosi sudu basah di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan baja karbon biasa untuk uap 480 °C tanpa memperhitungkan penurunan drastis kekuatan luluh dan percepatan rangkak serta grafitisasi.</p>
  </details>
  <details>
  <summary><h3>D. Beban Pipa Uap (Nozzle Loads), Steam Chest, dan Penyangga Termis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gaya dan momen dari pipa uap utama dan pipa reheat dibatasi agar tidak memelintir casing turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas beban nosel yang diizinkan pada casing dan fungsi loop ekspansi atau spring hanger pipa.</p>
  <h4>Poin bahasan</h4>
  <p>Pipa uap masuk berdiameter besar memuai saat panas dan menyalurkan gaya serta momen lentur/torsi ke nosel turbin. Beban berlebih menggeser keselarasan (alignment) casing terhadap rotor dan memicu rub pada labirin. Standar seperti API 612:2020 [S3] dan NEMA SM 23 menetapkan rumus batas gabungan gaya dan momen yang diizinkan pada nosel masuk dan keluar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya resultan F_res (N); momen resultan M_res (N·m); diameter ekivalen nosel D_e (mm atau inci).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi awal mengikuti kriteria bahwa gaya dan momen resultan aktual dari analisis fleksibilitas pipa harus berada di bawah ambang kontrak pabrikan/NEMA. Sambungan pipa fleksibel (expansion joint) umumnya digunakan pada sisi exhaust LP bertekanan rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu nosel masuk memiliki tiga komponen gaya (F_x = 12 kN, F_y = 9 kN, F_z = 8 kN), gaya resultannya adalah F_res = √(12^2 + 9^2 + 8^2) = √289 = 17,0 kN. Latihan: hitung gaya resultan bila F_x = 15 kN, F_y = 12 kN, dan F_z = 16 kN (jawaban: 25,0 kN).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan stress analysis jaringan pipa uap secara menyeluruh (CAESAR II).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan integritas casing dengan keselarasan bantalan poros (Bab 15) dan kinerja labirin seal (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pipa uap kaku langsung ke nosel turbin menggunakan cold-pull paksa saat pemasangan tanpa verifikasi misalignment flensa.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Termal Casing: Hogging, Cat-Backing, dan Insulasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Membahas fenomena pelengkungan casing akibat perbedaan suhu bagian atas dan bawah setelah turbin berhenti atau selama pemanasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme terjadinya hogging/cat-backing serta peran isolasi termal dan drainase kondensat untuk mencegahnya.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah turbin dimatikan, udara panas dan uap sisa cenderung naik ke bagian atas casing sedangkan kondensat terkumpul di dasar. Jika bagian atas lebih panas 30–50 °C dari bagian bawah, casing melengkung ke atas (hogging / cat-backing), mempersempit celah radial bawah dan berisiko membuat rotor menggesek casing saat start-up ulang. Pencegahannya meliputi insulasi termal merata (blanket atau semprot), drainase bawah efektif, dan pemutaran poros perlahan memakai turning gear [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih suhu atas–bawah casing ΔT_tb = T_top - T_bot (°C); kelengkungan termal κ = α ΔT_tb / H_c (1/m) dengan tinggi casing H_c (m); defleksi tengah δ_mid ≈ κ L_c^2 / 8 (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) pantau termokopel metal atas dan bawah secara terus-menerus, (2) tahan putaran naik cepat jika ΔT_tb melebihi batas pabrikan (lazim 30–40 °C), (3) buka drainase casing dan pastikan isolasi bawah tidak basah atau robek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Casing sepanjang L_c = 4,0 m dan tinggi H_c = 1,4 m dengan α = 12 × 10^-6 /°C mengalami ΔT_tb = 45 °C. Kelengkungan κ = 12 × 10^-6 × 45 / 1,4 ≈ 3,86 × 10^-4 /m, menghasilkan defleksi tengah δ_mid ≈ (3,86 × 10^-4 × 16 / 8) × 10^3 ≈ 0,77 mm — cukup untuk menutup celah labirin radial! Latihan: hitung defleksi jika ΔT_tb ditekan menjadi 15 °C (≈ 0,26 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain kimiawi material insulasi atau sistem pemanas selimut elektrik eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan prosedur start-up dingin/hangat/panas dan turning gear pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan turning gear terlalu dini saat casing masih panas sehingga poros turut melengkung permanen atau sementara (thermal bow).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Segitiga Kecepatan dan Prinsip Kerja Tingkat Impuls vs Reaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alat analisis kinematika satu dimensi (segitiga kecepatan) serta persamaan Euler turbomesin untuk membedakan secara tegas prinsip impuls dan reaksi.</p>
  <details>
  <summary><h3>A. Persamaan Momentum Sudut Euler untuk Tingkat Turbin Aksial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan kerja spesifik tingkat dari perubahan komponen kecepatan tangensial uap melintasi barisan sudu jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan persamaan turbin Euler untuk menghitung kerja spesifik dan daya tingkat dari data segitiga kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada jari-jari rata-rata D_m/2, gaya tangensial yang diberikan uap pada sudu jalan sebanding dengan laju perubahan momentum sudutnya. Karena kecepatan keliling u tetap konstan pada tingkat aksial (u_1 ≈ u_2 = u), kerja spesifik tingkat menjadi w_stage = u × (c_θ1 - c_θ2) dalam satuan J/kg (dibagi 1.000 menjadi kJ/kg). Persamaan ini berlaku umum baik bagi tingkat impuls maupun reaksi [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan absolut masuk c_1 dan keluar c_2 (m/s); komponen tangensial absolut c_θ1 dan c_θ2 (positif searah u, negatif berlawanan); kecepatan relatif w_1, w_2 (m/s); kerja spesifik w_s (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan konvensi tanda positif searah putaran u. Hitung c_θ1 = c_1 cos α_1 dan c_θ2 = -c_2 cos α_2 (bila uap keluar berlawanan arah putaran). Kerja spesifik: w_s = u × (c_θ1 - c_θ2) / 1.000 (kJ/kg).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tingkat turbin bekerja pada u = 180 m/s dengan c_θ1 = 360 m/s dan c_θ2 = -40 m/s (berlawanan arah putaran). Kerja spesifiknya w_s = 180 × (360 - (-40)) / 1.000 = 72,0 kJ/kg. Untuk laju massa 25 kg/s, daya tingkatnya 1.800 kW. Latihan: hitung w_s jika c_θ2 = 0 (aliran keluar aksial murni; jawaban: 64,8 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis terbatas pada garis rata-rata (mean-line 1D); efek variasi jari-jari dari akar ke ujung sudu tidak dibahas (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi kuantitatif wajib untuk seluruh analisis tingkat di Bab 5, 6, dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda negatif c_θ2 ketika komponen kecepatan keluar mengarah berlawanan dengan putaran rotor sehingga kerja spesifik terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Segitiga Kecepatan Masuk dan Keluar Sudu Jalan</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menyusun hubungan vektor c = w + u beserta sudut aliran absolut (α) dan relatif (β).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut sudu relatif β_1 dan β_2 serta komponen kecepatan aksial dan tangensial dari geometri nosel.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap baris sudu memiliki dua segitiga kecepatan: sisi masuk (1) dan sisi keluar (2), yang terhubung oleh identitas vektor c_1 = w_1 + u dan c_2 = w_2 + u. Sudut α diukur terhadap arah tangensial u untuk kecepatan absolut c, sedangkan sudut β diukur terhadap arah tangensial untuk kecepatan relatif w. Idealnya sudut masuk sudu β_b1 cocok dengan sudut aliran relatif β_1 agar rugi tumbukan (incidence loss) minimal [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut aliran absolut α_1, α_2 (°); sudut aliran relatif β_1, β_2 (°); kecepatan aksial c_x1 = c_1 sin α_1; komponen tangensial relatif w_θ1 = c_θ1 - u.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi: (1) hitung c_θ1 = c_1 cos α_1 dan c_x1 = c_1 sin α_1, (2) peroleh w_θ1 = c_θ1 - u, (3) hitung β_1 = atan(c_x1 / w_θ1) dan w_1 = √(w_θ1^2 + c_x1^2). Ulangi di sisi keluar dengan mempertahankan hubungan kontinuitas c_x2 dan rasio kecepatan relatif φ_b = w_2 / w_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan c_1 = 400 m/s, α_1 = 20°, dan u = 175 m/s. Maka c_θ1 = 400 cos 20° ≈ 375,88 m/s; c_x1 = 400 sin 20° ≈ 136,81 m/s; w_θ1 = 375,88 - 175 = 200,88 m/s; β_1 = atan(136,81 / 200,88) ≈ 34,26°; w_1 ≈ 243,05 m/s. Latihan: tentukan β_1 jika α_1 = 18° dan u = 200 m/s pada c_1 = 420 m/s (c_θ1 ≈ 399,44; w_θ1 ≈ 199,44; c_x1 ≈ 129,79; β_1 ≈ 33,05°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan konvensi sudut dari garis aksial tanpa catatan; seluruh buku ini memakai konvensi sudut terhadap garis tangensial.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membandingkan bentuk sudu simetris (impuls) dan asimetris (reaksi) pada Subbab 4.C dan 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi sudut dari sumbu aksial dengan konvensi sudut dari arah tangensial dalam rumus sinus dan kosinus.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Derajat Reaksi (R) dan Spektrum Impuls ke Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter derajat reaksi sebagai fraksi penurunan entalpi yang terjadi di dalam barisan sudu jalan dibanding total tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung derajat reaksi R dari perubahan entalpi maupun dari kecepatan relatif di tingkat turbin.</p>
  <h4>Poin bahasan</h4>
  <p>Derajat reaksi didefinisikan sebagai R = Δh_rotor / (Δh_nozzle + Δh_rotor). Pada tingkat impuls murni (R = 0), seluruh penurunan tekanan dan entalpi berlangsung di nosel diam sehingga tekanan di depan dan belakang sudu jalan sama (mengabaikan gesekan). Pada tingkat reaksi 50% (R = 0,5), penurunan entalpi dibagi rata antara baris diam (stator) dan baris jalan (rotor). Rentang praktis tingkat industri bervariasi antara R = 0 hingga R = 0,5 (kadang impuls sedikit bereaksi R = 0,05–0,15 di akar hingga ujung) [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat reaksi R (tak berdimensi, 0 ≤ R ≤ 1); penurunan entalpi nosel Δh_nozzle (kJ/kg); penurunan entalpi rotor Δh_rotor (kJ/kg); faktor koefisien kecepatan sudu k_b = w_2 / w_1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus umum: R = Δh_rotor / Δh_stage. Untuk kondisi c_x konstan tanpa rugi, derajat reaksi juga dapat ditulis R = 1 - (c_θ1 + c_θ2) / (2u). Jika β_1 = β_2 dan k_b = 1, maka w_2 = w_1 sehingga Δh_rotor = 0 dan R = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu tingkat memiliki Δh_nozzle = 42 kJ/kg dan Δh_rotor = 18 kJ/kg. Maka Δh_stage = 60 kJ/kg dan derajat reaksi R = 18 / 60 = 0,30 (30% reaksi). Latihan: hitung pembagian Δh_nozzle dan Δh_rotor bila Δh_stage = 80 kJ/kg dengan R = 0,50 (masing-masing 40 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan perubahan derajat reaksi dari hub ke tip (radial equilibrium) yang termasuk desain aerodinamika 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria klasifikasi kuantitatif untuk tingkat Curtis (Bab 5), Rateau (Bab 6), dan Parsons (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tingkat impuls di turbin modern selalu memiliki R tepat 0,00 di seluruh tinggi sudu; kenyataannya sering diberi sedikit reaksi positif untuk mencegah pemisahan aliran.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Fisik Sudu Impuls versus Sudu Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bentuk penampang kanal sudu, distribusi tekanan, dan kebutuhan perapatan poros antara tingkat impuls dan reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan konsekuensi mekanis (gaya aksial, kebocoran ujung, dan jumlah tingkat) dari pilihan tingkat impuls vs reaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu impuls berpenampang tebal berbentuk sabit simetris dengan luas kanal relatif konstan karena uap tidak diekspansi di dalam sudu jalan; karena beda tekanan melintasi rotor kecil, gaya dorong aksial rendah dan celah ujung sudu kurang sensitif. Sebaliknya sudu reaksi berbentuk airfoil menyempit (konvergen) untuk mempercepat kecepatan relatif w_2 &gt; w_1; beda tekanan di tiap baris menghasilkan gaya dorong aksial besar sehingga menuntut balance piston dan perapatan ujung sudu yang sangat ketat [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas tenggorokan kanal sudu A_throat; selisih tekanan melintasi sudu jalan Δp_rotor (kPa); efisiensi diagram η_diag = w_s / (c_1^2 / 2.000) untuk impuls.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi komparatif mempertimbangkan empat kriteria mesin: (1) gaya aksial per tingkat, (2) sensitivitas terhadap kebocoran tip clearance, (3) kapasitas entalpi per tingkat (impuls menyerap sekitar 2× lebih besar dari reaksi pada kecepatan keliling u sama), dan (4) efisiensi aerodinamika puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kecepatan keliling u = 180 m/s, tingkat impuls tunggal optimum (u/c_1 ≈ 0,47) menerima c_1 ≈ 383 m/s (Δh_stage ≈ 73,3 kJ/kg), sedangkan tingkat reaksi 50% (u/c_1 ≈ 0,68) menerima Δh_stage ≈ 35–42 kJ/kg. Latihan: perkirakan perbandingan jumlah tingkat yang dibutuhkan untuk Δh_tot = 700 kJ/kg (impuls ≈ 10 tingkat vs reaksi ≈ 18 tingkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan kerugian lapisan batas di dalam kanal airfoil secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan kombinasi impuls–reaksi pada Bab 7 dan desain perapatan tip pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan impuls selalu lebih rendah efisiensinya dalam segala kondisi; pada volume aliran kecil di tahap HP awal, tingkat impuls justru sering unggul karena kebocoran tip lebih rendah.</p>
  </details>
  <details>
  <summary><h3>E. Rasio Kecepatan Optimum dan Efisiensi Diagram Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kurva hubungan antara rasio kecepatan (u/c_1) dan efisiensi diagram untuk tingkat impuls ideal maupun dengan gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kecepatan optimum serta efisiensi diagram maksimum tingkat impuls dari sudut nosel α_1.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tingkat impuls tunggal dengan sudut keluar sudu simetris (β_2 = β_1) dan faktor gesekan sudu k_b = w_2 / w_1, efisiensi diagram dinyatakan oleh η_diag = 2 × (u/c_1) × (cos α_1 - u/c_1) × (1 + k_b). Turunan terhadap (u/c_1) memberikan nilai optimum (u/c_1)_opt = (cos α_1) / 2, dan efisiensi maksimum η_max = (1 + k_b) × (cos^2 α_1) / 2 [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kecepatan x = u/c_1; sudut nosel α_1 (°); koefisien kecepatan sudu k_b (tipikal 0,85–0,95); efisiensi diagram η_diag (tanpa rugi nosel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan (u/c_1)_opt = (cos α_1) / 2 sebagai titik awal desain. Pada sudut nosel α_1 = 20° (cos 20° ≈ 0,9397), titik optimum berada pada u/c_1 ≈ 0,47. Bila kecepatan keluar c_2 harus tetap memiliki komponen aksial cukup untuk lewat ke tingkat berikutnya, nilai desain sedikit di bawah atau tepat di sekitar titik optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tingkat impuls dengan α_1 = 20° dan k_b = 0,90: (u/c_1)_opt = 0,9397 / 2 ≈ 0,470, dan η_max = (1 + 0,90) × (0,9397)^2 / 2 ≈ 0,839 (83,9%). Latihan: hitung η_max bila koefisien gesekan memburuk menjadi k_b = 0,82 (jawaban: ≈ 80,4%).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan rugi nosel (φ_n), rugi disk friction, dan rugi ventilasi/kebocoran; kerugian lengkap diulas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Rumus perbandingan optimum akan diperluas untuk roda dua baris Curtis di Bab 5 dan tingkat Rateau di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sudut nosel α_1 mendekati 0° selalu terbaik; sudut terlalu kecil mempersempit luas aliran dan menaikkan tinggi sudu atau gesekan dinding secara ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Tingkat Curtis (Velocity-Compounded) dan Pemanfaatannya sebagai Tingkat Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi dan kinerja tingkat impuls majemuk kecepatan (Curtis), meliputi dua baris sudu jalan dengan satu stator pembalik, karakteristik efisiensi, dan fungsinya sebagai control stage.</p>
  <details>
  <summary><h3>A. Prinsip Velocity Compounding dan Konfigurasi Dua Baris Sudu Jalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana uap berkecepatan sangat tinggi dari satu set nosel diserap secara bertahap oleh dua baris sudu jalan melalui sudu pengarah diam di antaranya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan urutan ekspansi tekanan dan penurunan kecepatan uap sepanjang nosel → sudu jalan 1 → stator pembalik → sudu jalan 2.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam tingkat Curtis dua baris (two-row wheel), seluruh penurunan tekanan dan entalpi tingkat terjadi di satu baris nosel awal, menghasilkan kecepatan c_1 sangat tinggi. Uap pertama kali menyerahkan sebagian energi kinetiknya pada baris sudu jalan pertama (R1), kemudian diarahkan balik tanpa penurunan tekanan oleh stator pembalik diam (guide vane), lalu menyerahkan sisa energi kinetiknya pada baris sudu jalan kedua (R2) [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan absolut keluar nosel c_1 (m/s); keluar R1 c_2 (m/s); keluar stator c_3 (m/s); keluar R2 c_4 (m/s); koefisien kecepatan R1, stator, R2 (k_b1, k_s, k_b2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagram alir kecepatan dilakukan berantai: Δh_stage = c_1^2 / (2.000 φ_n^2). Kerja total roda merupakan penjumlahan kerja baris pertama dan baris kedua: w_curtis = u × [(c_θ1 - c_θ2) + (c_θ3 - c_θ4)] / 1.000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam kondisi ideal tanpa gesekan, rasio kecepatan optimum dua baris adalah (u/c_1)_opt = (cos α_1) / 4 ≈ 0,235 (pada α_1 = 20°), tepat separuh dari impuls tunggal. Dengan u = 180 m/s, tingkat Curtis dapat menerima c_1 ≈ 766 m/s (Δh_stage ≈ 293 kJ/kg) — kira-kira empat kali lipat daya serap entalpi satu tingkat Rateau. Latihan: hitung Δh_stage ideal jika u = 160 m/s dan (u/c_1)_opt = 0,235 (c_1 ≈ 681 m/s; Δh ≈ 232 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tingkat Curtis tiga baris sangat jarang dipakai di turbin modern karena efisiensi terlalu rendah; bab ini dibatasi pada konfigurasi dua baris.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip impuls Bab 4 menuju aplikasi tingkat kendali pada Subbab 5.C dan pembanding Rateau di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira stator pembalik pada tingkat Curtis berfungsi mempercepat uap seperti nosel; fungsinya murni membelokkan arah kecepatan pada tekanan tetap.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Segitiga Kecepatan, Pembagian Kerja, dan Efisiensi Rendah Curtis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembagian kerja tidak merata (sekitar 75% pada R1 dan 25% pada R2) serta konsekuensi kerugian gesekan yang tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio pembagian kerja antara baris pertama dan kedua serta menjelaskan kurva efisiensi Curtis terhadap u/c_1.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tingkat Curtis ideal dua baris, baris pertama menghasilkan kira-kira tiga kali lipat kerja baris kedua (rasio 3:1). Karena kecepatan relatif di R1 dan stator sangat tinggi dan rugi gesekan sebanding dengan kuadrat kecepatan, efisiensi diagram puncak Curtis hanya berkisar 62–72% (dibanding 82–88% pada tingkat Rateau). Meski puncaknya lebih rendah, kurva efisiensi Curtis terhadap u/c_1 jauh lebih datar sehingga toleran terhadap perubahan beban dan tekanan [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja baris pertama w_1 (kJ/kg); kerja baris kedua w_2 (kJ/kg); rasio kerja w_1 / w_2; efisiensi diagram η_curtis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung w_1 = u(c_θ1 - c_θ2)/1.000 dan w_2 = u(c_θ3 - c_θ4)/1.000. Efisiensi diagram dihitung dari η_curtis = (w_1 + w_2) / (c_1^2 / 2.000).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika w_1 = 168 kJ/kg dan w_2 = 56 kJ/kg (rasio 3:1) untuk energi kinetik masuk c_1^2 / 2.000 = 320 kJ/kg, maka total kerja 224 kJ/kg dan efisiensi diagram η_curtis = 224 / 320 = 0,70 (70%). Latihan: bila gesekan memotong w_2 menjadi 42 kJ/kg sementara w_1 tetap 168 kJ/kg, berapa efisiensi diagram baru (210 / 320 = 65,6%)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus empiris kerugian gesekan untuk setiap sudut bilah spesifik pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa tingkat Curtis tidak dipakai di seluruh panjang turbin multi-tingkat, tetapi dipilih khusus sebagai tingkat pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan efisiensi tingkat Curtis setara dengan beberapa tingkat Rateau hanya karena total penurunan entalpinya sama.</p>
  </details>
  <details>
  <summary><h3>C. Pemanfaatan Curtis sebagai Tingkat Kendali (Control Stage) Masuk</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran strategis roda Curtis di bagian paling depan turbin HP untuk menurunkan suhu dan tekanan uap sebelum masuk ke bodi casing utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua keuntungan termomekanis roda Curtis di sisi masuk: pengendalian beban parsial dan penurunan suhu casing dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan menyerap penurunan tekanan dan entalpi yang besar di tingkat pertama, roda Curtis memangkas suhu uap masuk dari misalnya 540 °C ke sekitar 450–470 °C sebelum menyentuh sisa casing HP dan dinding rotor utama. Selain itu, roda Curtis cocok menerima aliran parsial (partial admission) dari katup nozzle-group governing sehingga efisien pada operasi beban parsial [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu uap masuk T_1 (°C); suhu setelah roda Curtis T_wheel (°C); busur admisi parsial e = A_active / A_full (0 &lt; e ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi parameter masuk → gunakan kapasitas penurunan entalpi besar Δh_curtis ≈ 150–250 kJ/kg → peroleh kondisi uap di wheel chamber (p_wheel, T_wheel) → tentukan spesifikasi material casing setelah roda pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin menerima uap 12 MPa abs / 535 °C. Jika tingkat kendali Curtis menurunkan entalpi sebesar 180 kJ/kg (kira-kira setara penurunan suhu 65–75 °C pada uap superheat bertekanan tinggi), tekanan ruang roda turun sekitar 30–35% sehingga meringankan beban segel poros depan (front gland) dan dinding casing. Latihan: sebutkan dampak suhu lebih rendah tersebut pada pemilihan baja casing HP.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan bukaan katup nozzle-group dibahas lengkap pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain tingkat pertama dengan tata letak steam chest (Bab 3) dan katup governor (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa roda Curtis tetap mengalami rugi ventilasi (windage) yang naik saat busur admisi parsial diperkecil pada beban sangat rendah.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Admisi Parsial (Partial Admission) dan Getaran Kejut Sudu</h3></summary>
  <p><strong>Catatan:</strong> Membahas konsekuensi fluida dan mekanis saat hanya sebagian busur nosel yang membuka mengalirkan uap ke roda Curtis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi mekanisme rugi sektor, rugi pengisian ulang kanal, dan eksitasi siklik pada sudu Curtis.</p>
  <h4>Poin bahasan</h4>
  <p>Saat sudu R1 keluar dari busur nosel aktif menuju busur tertutup, uap di dalam kanal melambat dan tergantikan oleh uap diam. Ketika sudu kembali memasuki busur aktif, terjadi kejut momentum untuk mendorong ulang uap tersebut (pumping &amp; filling loss). Selain itu, gaya dorong uap berubah tajam dari nol ke maksimum sekali setiap putaran (1×N) atau beberapa kali sesuai jumlah busur aktif, menimbulkan eksitasi vibrasi berkala beramplitudo besar pada sudu R1 [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi admisi aktif e; jumlah busur nosel n_arc; frekuensi eksitasi dasar f_exc = n_arc × (N / 60) (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi eksitasi admisi parsial: hitung frekuensi lintasan busur f_exc = n_arc × N/60 serta harmoniknya dan periksa apakah bertabrakan dengan frekuensi pribadi sudu R1 pada Bab 17.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah roda Curtis berputar pada 3.000 rpm (50 Hz) dengan 4 segmen busur nosel. Jika hanya 2 segmen simetris terbuka penuh, sudu mengalami pulsa beban dua kali tiap putaran dengan frekuensi eksitasi dasar 100 Hz (beserta harmonik tinggi). Latihan: hitung frekuensi lintasan sudu jika kecepatan putar 3.600 rpm dan 3 busur aktif tidak merata (fundamental 60 Hz dan harmonik 180 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus koreksi rugi windage empiris pabrikan yang bersifat proprietari.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data beban eksitasi penting dalam analisis resonansi diagram Campbell di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap beban rata-rata uap mewakili beban dinamis sudu Curtis saat beroperasi pada beban parsial dengan admisi satu busur sempit.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Industri Turbin Curtis Tunggal vs Curtis-Rateau Kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan turbin mekanis kecil satu roda Curtis dengan turbin industri menengah yang memadukan satu roda Curtis diikuti serangkaian tingkat Rateau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi roda Curtis + jumlah tingkat Rateau untuk kebutuhan daya penggerak pompa/kompresor industri.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin general-purpose kecil (di bawah 1–2 MW), satu roda Curtis tunggal sudah memadai karena prioritasnya adalah kekompakan dan biaya awal murah. Pada turbin menengah hingga besar (5–100+ MW), roda Curtis hanya dipakai sebagai tingkat pertama untuk menyerap penurunan besar dan menangani beban parsial, lalu dilanjutkan oleh 6–15 tingkat Rateau (atau reaksi) yang jauh lebih efisien [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya keluar total P_tot (MW); rasio penurunan entalpi control stage Δh_curtis / Δh_tot; efisiensi internal rata-rata η_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kaidah alokasi: alokasikan 15–25% dari Δh_tot ke roda Curtis pertama, lalu bagi sisanya ke n tingkat Rateau dengan Δh_rateau yang sesuai kecepatan keliling u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin penggerak kompresor memerlukan Δh_tot = 760 kJ/kg. Roda Curtis depan menyerap 160 kJ/kg (21%), menyisakan 600 kJ/kg untuk tingkat Rateau. Jika tiap tingkat Rateau menyerap 60 kJ/kg, dibutuhkan 10 tingkat Rateau tambahan. Latihan: hitung jumlah tingkat Rateau jika tiap tingkat hanya menyerap 50 kJ/kg (12 tingkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan gearbox reduksi putaran antara turbin mekanis dan kompresor/pompa.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan langsung ke uraian rinci tingkat Rateau di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan roda Curtis murni tanpa tingkat Rateau untuk turbin pembangkit daya besar yang beroperasi kontinu pada beban dasar penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tingkat Rateau (Pressure-Compounded) dan Distribusi Penurunan Entalpi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tingkat impuls majemuk tekanan (Rateau), konstruksi serinya di dalam casing, keseimbangan penurunan entalpi antar-tingkat, dan faktor pemulihan panas (reheat factor).</p>
  <details>
  <summary><h3>A. Prinsip Pressure Compounding pada Rangkaian Tingkat Rateau</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep pembagian penurunan tekanan total ke sejumlah tingkat impuls tunggal yang dipasang seri pada satu poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan profil tekanan dan kecepatan uap pada tingkat Rateau dibandingkan tingkat Curtis.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin Rateau, setiap tingkat terdiri atas satu diafragma nosel diam diikuti satu baris sudu jalan impuls. Tidak seperti Curtis yang menurunkan seluruh tekanan di satu nosel awal, Rateau membagi penurunan tekanan secara bertahap antar-tingkat. Akibatnya, kecepatan uap c_1 di tiap tingkat tetap moderat sehingga efisiensi tiap tingkat dapat mencapai 82–88% [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tingkat Rateau z; penurunan entalpi per tingkat Δh_j (kJ/kg); tekanan antar-tingkat p_j (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi kinetik masuk tiap sudu jalan dijaga dekat nilai optimum (u/c_1 ≈ 0,46–0,49). Jika diameter rata-rata rotor membesar ke arah exhaust, kecepatan keliling u meningkat sehingga tingkat hilir mampu menyerap Δh_j lebih besar daripada tingkat hulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika turbin Rateau 8 tingkat memiliki u = 165 m/s pada tingkat 1–4 dan u = 210 m/s pada tingkat 5–8 dengan (u/c_1) = 0,47, maka c_1 hulu ≈ 351 m/s (Δh ≈ 61,6 kJ/kg) dan c_1 hilir ≈ 447 m/s (Δh ≈ 99,9 kJ/kg). Total serapan ≈ 4×61,6 + 4×99,9 ≈ 646 kJ/kg. Latihan: hitung total Δh bila semua tingkat berdiameter sama pada u = 165 m/s (≈ 492,8 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan tabel uap untuk penentuan koordinat tepat di diagram Mollier; konsep dibatasi pada mekanika pembagian tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip impuls Bab 4 dan keterbatasan Curtis Bab 5 menuju desain seri efisiensi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tekanan turun di dalam saluran sudu jalan Rateau; penurunan tekanan idealnya terjadi sepenuhnya di diafragma nosel.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Penurunan Entalpi dan Faktor Pemanasan Ulang (Reheat Factor)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena divergensi garis tekanan konstan di diagram Mollier sehingga jumlah penurunan entalpi tiap tingkat lebih besar dari penurunan isentropik total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi total internal turbin dari efisiensi tingkat dan reheat factor (RF).</p>
  <h4>Poin bahasan</h4>
  <p>Energi yang terbuang akibat gesekan di tingkat ke-j tidak hilang keluar mesin, melainkan menjadi panas yang menaikkan entalpi uap masuk ke tingkat ke-(j+1). Karena garis isobar di diagram h–s saling menjauh (divergen) ke arah entropi tinggi, jumlah penurunan entalpi isentropik tiap tingkat ΣΔh_sj melebihi penurunan isentropik total Δh_stot. Rasio RF = ΣΔh_sj / Δh_stot lazim bernilai 1,03–1,06 [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor reheat RF (tak berdimensi, ≥ 1,00); efisiensi tingkat rata-rata η_stage; efisiensi total internal η_i = RF × η_stage.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi: tetapkan η_stage berdasarkan kondisi aliran dan ukuran sudu, ambil nilai RF tipikal (1,03 untuk turbin kecil, 1,05–1,06 untuk multi-tingkat panjang di daerah superheat), lalu kalikan untuk memperoleh η_i. Pada daerah uap basah, efek divergen berkurang sehingga RF lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu turbin Rateau 10 tingkat mempunyai Δh_stot = 820 kJ/kg, jumlah penurunan entalpi tiap tingkat ΣΔh_sj = 852,8 kJ/kg, sehingga RF = 852,8 / 820 = 1,040. Jika efisiensi rata-rata tiap tingkat 0,82, maka efisiensi internal total η_i = 1,040 × 0,82 ≈ 0,853 (85,3%). Latihan: hitung η_i bila RF = 1,05 dan η_stage = 0,84 (jawaban: 0,882).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mencampuradukkan istilah reheat factor (fenomena internal gesekan) dengan siklus boiler reheater (pemanasan ulang eksternal).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung kondisi titik akhir ekspansi pada Subbab 9.D dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi total turbin multi-tingkat selalu lebih rendah dari efisiensi masing-masing tingkatnya akibat akumulasi kerugian.</p>
  </details>
  <details>
  <summary><h3>C. Progresi Tinggi Sudu, Sudut Flare, dan Geometri Anulus</h3></summary>
  <p><strong>Catatan:</strong> Membahas bagaimana kenaikan volume spesifik uap diatasi melalui pertambahan tinggi sudu dan kemiringan dinding casing (flare angle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan tinggi sudu dari tingkat awal ke tingkat akhir serta menjaga rasio hub-to-tip dalam batas desain.</p>
  <h4>Poin bahasan</h4>
  <p>Dari sisi masuk ke sisi exhaust, volume spesifik uap dapat meningkat lebih dari 200 hingga 1.000 kali lipat. Untuk menjaga kecepatan aksial c_x stabil, tinggi sudu L_b ditambah secara bertahap dan dinding luar casing melebar (flare angle umumnya dibatasi ≤ 10–15° agar aliran tidak terlepas dari dinding). Bila tinggi sudu terlalu besar dibanding diameter hub, rasio hub-to-tip D_h / D_t turun (biasanya dijaga ≥ 0,45–0,50 di tingkat LP) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter akar/hub D_h (m); diameter ujung/tip D_t = D_h + 2L_b (m); rasio hub-to-tip ζ = D_h / D_t; sudut flare θ_flare (°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa luas anulus A_j = π D_m,j L_b,j = m_dot × v_j / c_x,j. Setelah L_b ditentukan untuk setiap tingkat, hitung sudut flare dari tan θ_flare = (r_tip,j+1 - r_tip,j) / Δx_stage.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu tingkat LP dengan D_h = 1,30 m dan L_b = 0,65 m, maka D_t = 1,30 + 2(0,65) = 2,60 m dan rasio hub-to-tip ζ = 1,30 / 2,60 = 0,50. Latihan: bila panjang sudu ditambah menjadi 0,90 m dengan D_h tetap 1,30 m, hitung D_t dan rasio ζ (D_t = 3,10 m; ζ ≈ 0,419 — membutuhkan sudu terpilin kuat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi puntiran (twist) aerodinamika sudu panjang dari hub ke tip secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman struktur diafragma pada Bab 8 dan erosi ujung sudu LP pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat sudut flare dinding casing melebihi 20° demi memperpendek panjang rotor sehingga aliran terlepas (stall) dan efisiensi anjlok.</p>
  </details>
  <details>
  <summary><h3>D. Efek Tinggi Sudu Kecil di Tingkat Awal HP dan Solusi Partial Admission</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi masalah volume uap sangat kecil pada tahap tekanan tinggi agar tinggi sudu tidak terlalu pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas praktis minimum tinggi sudu dan menghitung kompensasi menggunakan admisi parsial atau diameter kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tingkat HP awal dengan tekanan tinggi dan laju aliran kecil, luas anulus yang dibutuhkan sangat sempit sehingga tinggi sudu ideal bisa turun di bawah 10–15 mm. Sudu yang terlalu pendek didominasi rugi ujung (tip clearance) dan lapisan batas dinding sehingga efisiensi merosot tajam. Solusinya ialah memperkecil diameter rotor HP, memakai kecepatan aksial lebih rendah, atau menerapkan partial admission pada tingkat pertama [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi sudu minimum L_b,min (mm); rasio celah ujung terhadap tinggi sudu δ_tip / L_b; fraksi busur admisi e.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tinggi sudu penuh (e = 1). Jika L_b &lt; 15 mm, periksa opsi menaikkan tinggi sudu dengan L_b,baru = L_b / e menggunakan fraksi admisi parsial e (misalnya 0,5–0,75) sambil memeriksa penurunan rugi tip terhadap tambahan rugi windage.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tingkat HP memerlukan luas aliran 0,012 m^2 pada D_m = 0,8 m. Pada admisi penuh (e = 1), tinggi sudu hanya L_b = 0,012 / (π × 0,8) ≈ 4,8 mm — tidak praktis. Jika memakai busur admisi parsial e = 0,30, tinggi sudu naik menjadi 4,8 / 0,30 = 16,0 mm. Latihan: hitung tinggi sudu jika diameter rata-rata diperkecil menjadi 0,55 m dengan e = 0,40 (≈ 17,4 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis kerugian sekunder endwall melalui simulasi CFD.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kontrol nozzle-group di Bab 11 dan kebocoran ujung sudu di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan rasio celah ujung terhadap tinggi sudu melebihi 5–8% tanpa penyesuaian diameter atau pemasangan perapat shroud.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Gaya Aksial Diafragma dan Celah Seal Poros Antar-Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber beda tekanan melintasi diafragma diam serta peran penting seal poros di lubang tengahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lokasi kebocoran utama pada turbin Rateau dibanding turbin reaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Karena seluruh penurunan tekanan tingkat Rateau terjadi di diafragma, beda tekanan terbesar berada di antara sisi masuk dan sisi keluar diafragma (menekan ke poros). Oleh sebab itu, turbin Rateau mengandalkan labirin poros berdiameter kecil di lubang dalam diafragma (diaphragm packing/shaft seal) untuk menekan kebocoran uap antar-tingkat. Diameter seal yang kecil inilah yang membuat luas celah kebocoran Rateau lebih kecil dibandingkan kebocoran ujung sudu berdiameter besar pada reaksi [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter seal diafragma D_s (m); celah radial seal δ_s (mm); luas celah bocor A_leak = π D_s δ_s (m^2); beda tekanan melintasi diafragma Δp_diag (kPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan luas bocor antar-tingkat: karena D_s &lt;&lt; D_t, luas kebocoran diafragma jauh lebih kecil pada celah radial yang sama. Periksa gaya tekan aksial diafragma dengan mengalikan Δp_diag terhadap luas proyeksi anulus diafragma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk D_s = 0,32 m dan celah radial δ_s = 0,35 mm, luas bocor diafragma adalah A_leak = π × 0,32 × 0,00035 ≈ 3,52 × 10^-4 m^2. Bandingkan jika celah serupa berada pada ujung sudu berdiameter D_t = 1,10 m: luasnya menjadi 1,21 × 10^-3 m^2 (3,4 kali lebih besar). Latihan: hitung kenaikan luas bocor jika celah diafragma aus menjadi 0,70 mm (2 kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail desain gigi dan geometri labirin poros dibahas lengkap pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan komparatif menuju kebocoran ujung sudu pada tingkat Parsons (Bab 7) dan perancangan diafragma (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi aus seal diafragma saat mendiagnosis kenaikan tekanan ruang roda dan penurunan daya turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tingkat Parsons (Reaksi 50%), Kombinasi Impuls–Reaksi, dan Drum Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi dan kinerja tingkat reaksi 50% (Parsons), konstruksi drum rotor, kebutuhan balance piston, serta arsitektur hibrida impuls–reaksi modern.</p>
  <details>
  <summary><h3>A. Kinematika dan Efisiensi Tingkat Reaksi 50% (Parsons)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan simetri segitiga kecepatan pada tingkat reaksi 50% dan alasan efisiensi aerodinamikanya sedikit melampaui impuls.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kecepatan optimum dan penurunan entalpi simetris tingkat Parsons.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tingkat reaksi 50% (Parsons), profil sudu diam dan sudu jalan identik tetapi berorientasi cermin sehingga segitiga kecepatan masuk dan keluar simetris (α_1 = β_2, α_2 = β_1, c_1 = w_2, w_1 = c_2). Ekspansi dibagi rata antara stator dan rotor sehingga kecepatan uap lokal lebih rendah dibanding impuls, menekan rugi gesekan. Nilai rasio kecepatan optimum teoretisnya (u/c_1)_opt = cos α_1 (≈ 0,94 untuk α_1 = 20°), meski praktik desain lazim berada di rentang 0,65–0,78 [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat reaksi R = 0,50; kecepatan absolut keluar stator c_1 (m/s); komponen tangensial c_θ1 = c_1 cos α_1; kerja spesifik w_s = u (2c_1 cos α_1 - u) / 1.000 (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi c_1 = w_2 dan α_1 = β_2: hitung kerja spesifik w_s = u (2c_1 cos α_1 - u) / 1.000. Turunan terhadap u/c_1 menghasilkan efisiensi diagram puncak saat u = c_1 cos α_1, dengan η_diag,max = (2 cos^2 α_1) / (1 + cos^2 α_1) untuk kondisi ideal tanpa gesekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tingkat Parsons beroperasi dengan α_1 = 20° (cos α_1 ≈ 0,9397), c_1 = 260 m/s, dan u = 185 m/s (u/c_1 ≈ 0,71). Maka w_s = 185 × (2 × 260 × 0,9397 - 185) / 1.000 ≈ 56,17 kJ/kg. Latihan: hitung kerja spesifik pada titik puncak u = c_1 cos α_1 ≈ 244,3 m/s (jawaban: ≈ 59,69 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup koreksi kehilangan tiga dimensi aliran sekunder di sekitar hub dan casing.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembanding impuls Bab 6 dan menjadi dasar arsitektur rotor drum pada Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetarakan rasio kecepatan optimum Parsons (cos α_1) dengan Rateau (0,5 cos α_1) saat menghitung perkiraan jumlah tingkat.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Drum Rotor versus Disk Rotor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rotor tipe drum pejal/berongga khas turbin reaksi terhadap rotor tipe cakram-dan-poros khas turbin impuls.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan turbin reaksi memakai drum rotor serta konsekuensi inersia termal dan bobotnya.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin reaksi tidak memakai diafragma tipis di antara roda; sebaliknya barisan sudu diam dipasang langsung pada casing dalam dan sudu jalan ditancapkan pada permukaan rotor berbentuk drum silindris berdiameter seragam atau bertingkat. Drum rotor kaku secara torsi dan lentur serta mudah menahan banyak baris sudu berdekatan, tetapi memiliki massa besar dan memerlukan waktu pemanasan lebih panjang saat start-up agar suhu inti dan kulit drum merata [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter drum D_drum (m); tegangan tangensial akibat sentrifugal σ_θ ≈ ρ_mat u^2; waktu pemanasan termal t_heat ∝ R_drum^2 / α_th.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pilihan rotor: periksa jumlah tingkat (reaksi menuntut ~1,8–2× tingkat impuls sehingga drum lebih kompak secara aksial), massa total rotor, dan batas kecepatan kritis lentur pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah rotor reaksi memiliki jari-jari drum R = 0,45 m dan dibandingkan dengan poros cakram R = 0,22 m, waktu difusi panas radial ke inti drum meningkat mendekati rasio kuadrat (0,45 / 0,22)^2 ≈ 4,2 kali lebih lama. Latihan: jelaskan mengapa beberapa drum rotor modern dibentuk berongga atau ditempa monoblok berpinggang dengan lubang inspeksi tengah (bore).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian ultrasonik internal cacat tempa poros rotor (NDT manufaktur).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemodelan gaya dorong balance piston (Subbab 7.C) dan prosedur pemanasan start-up (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercepat ramp-up beban turbin drum rotor reaksi secepat turbin cakram kecil sehingga memicu tegangan termal inti berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Dorong Aksial pada Turbin Reaksi dan Fungsi Balance Piston</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan besarnya gaya aksial kumulatif akibat beda tekanan di tiap baris sudu reaksi serta mekanisme kompensasinya melalui balance/dummy piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya dorong aksial kasar pada bagian reaksi dan menentukan diameter balance piston yang dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <p>Karena tekanan turun di setiap baris sudu jalan reaksi, timbul gaya dorong aksial besar dari sisi masuk menuju sisi exhaust. Pada turbin aliran tunggal, gaya ini terlalu besar untuk ditahan oleh thrust bearing biasa. Oleh karena itu, dipasang sebuah balance piston (dummy piston) di ujung hulu rotor yang sisi depannya terhubung ke tekanan tinggi dan sisi belakangnya dihubungkan melalui pipa penyeimbang (equalizing pipe) ke tekanan rendah sehingga menghasilkan gaya balik yang hampir meniadakan gaya sudu [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas proyeksi anulus sudu A_ann (m^2); beda tekanan masuk–keluar silinder Δp_cyl (MPa); diameter balance piston D_bp (m); luas efektif piston A_bp = π (D_bp^2 - D_s^2) / 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya aksial kasar dari uap pada aliran tunggal: F_ax,steam ≈ Δp_cyl × A_ann,rata (diperhalus per kelompok tingkat). Tetapkan A_bp × (p_1 - p_eq) ≈ (0,85–0,95) × F_ax,steam agar sisa gaya aksial positif kecil tetap terjaga stabil pada satu sisi bantalan thrust.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu bagian reaksi memiliki beda tekanan 5,0 MPa pada luas anulus efektif rata-rata 0,32 m^2 sehingga gaya aksial uap sekitar 1.600 kN. Jika balance piston dihubungkan ke pipa penyeimbang bertekanan sehingga Δp_bp = 4,8 MPa, luas efektif piston yang dibutuhkan untuk mengimbangi 90% gaya adalah A_bp = (0,90 × 1.600) / 4.800 = 0,30 m^2. Latihan: hitung sisa gaya aksial yang ditahan thrust bearing (160 kN).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang pelumasan pad Kingsbury secara detail (dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem balance piston dengan kebocoran labirin depan (Bab 16) dan pemantauan temperatur bantalan thrust (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipa penyeimbang (equalizing pipe) tersumbat atau menyempit sehingga gaya dorong balance piston hilang dan merusak thrust bearing.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Hibrida Impuls–Reaksi pada Turbin Modern</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penggabungan satu tingkat impuls/Curtis di hulu dengan jajaran tingkat reaksi 50% di hilir untuk mengambil keunggulan kedua sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembagian fungsi antara kontrol stage impuls dan tingkat reaksi efisiensi tinggi pada satu silinder.</p>
  <h4>Poin bahasan</h4>
  <p>Hampir semua turbin uap daya besar modern berkonsep hibrida: satu tingkat kendali impuls (single-row atau Curtis) di bagian paling depan HP berfungsi menyerap tekanan/suhu awal dan mengendalikan beban secara fleksibel, diikuti serangkaian tingkat reaksi 50% di zona HP sisa, IP, dan LP tempat volume aliran sudah cukup besar sehingga kebocoran ujung sudu rendah dan efisiensi reaksi unggul maksimal [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tingkat impuls awal z_imp (1 atau Curtis); jumlah tingkat reaksi z_rx; proporsi serapan entalpi Δh_imp / Δh_tot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan profil tekanan–suhu: gunakan impuls untuk zona tekanan tertinggi dengan volume spesifik rendah (di mana reaksi akan mengalami rugi kebocoran tip berlebihan), lalu beralih ke reaksi saat tinggi sudu ≥ 25–35 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Silinder HP turbin 300 MW menggunakan 1 tingkat kendali impuls (Δh = 110 kJ/kg) yang diikuti 11 tingkat reaksi 50% (masing-masing ≈ 32 kJ/kg), total Δh_HP = 462 kJ/kg. Latihan: tentukan fraksi energi yang diserap tingkat kendali impuls (110 / 462 ≈ 23,8%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi detail perancangan pabrik spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh konsep Bab 5, 6, dan 7 menjadi konfigurasi industri yang dominan saat ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kombinasi impuls–reaksi semata-mata alasan sejarah; kenyataannya pemilihan ini mengatasi kompromi kebocoran tip di hulu dan efisiensi di hilir.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Kebocoran Ujung Sudu (Tip Leakage) pada Tingkat Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak pembesaran celah radial ujung sudu terhadap kehilangan efisiensi di turbin reaksi versus turbin impuls.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan persentase penurunan efisiensi reaksi akibat keausan strip perapat ujung sudu.</p>
  <h4>Poin bahasan</h4>
  <p>Karena terdapat beda tekanan signifikan melintasi setiap baris sudu jalan dan stator reaksi, uap memiliki dorongan kuat untuk menerobos lewat celah radial antara ujung sudu dan casing (atau stator ke permukaan drum). Oleh sebab itu, turbin reaksi modern selalu menggunakan shrouded blade dengan strip perapat tipis (tip sealing strips) bertingkat agar tahan gesekan sesaat (abradable/knife-edge) tanpa membuka celah permanen [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah radial ujung sudu δ_tip (mm); tinggi sudu L_b (mm); rasio celah c_r = δ_tip / L_b; fraksi kebocoran relatif m_leak / m_dot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pendekatan praktis: setiap kenaikan rasio celah radial δ_tip / L_b sebesar 1% dapat memangkas efisiensi tingkat reaksi sekitar 1,5–2,5%. Perawatan rutin harus memverifikasi kesesuaian celah terhadap tabel pabrikan saat overhaul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sudu reaksi tinggi L_b = 60 mm mengalami keausan celah dari δ_tip = 0,6 mm (1,0%) menjadi 1,5 mm (2,5%), kenaikan rasio celah sebesar 1,5% berpotensi menurunkan efisiensi tingkat sekitar 2,2–3,7 poin persen. Latihan: bandingkan dampak celah 1,5 mm pada sudu LP tinggi 600 mm (rasio hanya 0,25%, dampak jauh lebih kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Model perhitungan kebocoran penuh dengan rumus Stodola/Martin dibahas terarah di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tingkat reaksi dengan desain shroud (Bab 8) dan rugi kebocoran (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi keausan strip tip seal saat menghitung penurunan output daya turbin reaksi pasca-operasi jangka panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Barisan Sudu (Blade Row), Diafragma, Shroud, dan Pengikatan Sudu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan detail rekayasa komponen penangkap energi uap secara fisik: geometri akar sudu, konstruksi diafragma dan nosel, pita pengikat (shroud), kawat pengikat (lacing wire), dan pencegahan kegagalan mekanis.</p>
  <details>
  <summary><h3>A. Anatomi Sudu Jalan: Airfoil, Platform, dan Berbagai Jenis Akar Sudu (Root)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan bagian-bagian sudu jalan serta perbandingan jenis pengunci akar sudu terhadap gaya sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis akar sudu (T-root, inverted-T, fir-tree, atau straddle) sesuai tingkat beban sentrifugal dan ukuran sudu.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu turbin terdiri dari bagian aktif airfoil, platform pembentuk dinding aliran, dan akar sudu (root) yang mengunci ke alur rotor. Pada sudu pendek dan ringan digunakan T-root atau dovetail. Pada sudu menengah hingga berat (terutama baris akhir LP yang mengalami gaya sentrifugal ratusan kilonewton per sudu), digunakan fir-tree root bertingkat banyak atau straddle/pinned root guna menyebarkan tegangan tumpu dan geser ke beberapa gigi kontak [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa efektif airfoil dan shroud m_b (kg); jari-jari pusat massa r_cg (m); gaya sentrifugal F_cf = m_b × ω^2 × r_cg (kN); tegangan tarik akar σ_root = F_cf / A_root (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung gaya sentrifugal tiap sudu dari F_cf = m_b ω^2 r_cg. Periksa tegangan tarik leher akar dan tegangan geser/tumpu gigi akar terhadap batas aman material baja tahan karat martensitik 12% Cr (lazim AISI 403/410) atau paduan titanium untuk baris akhir ultra-panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu sudu akhir LP bermassa efektif m_b = 14 kg memiliki pusat massa di r_cg = 1,15 m pada putaran 3.000 rpm (ω = 314,16 rad/s). Gaya sentrifugalnya F_cf = 14 × (314,16)^2 × 1,15 ≈ 1.588,9 kN (setara ~162 ton-gaya pada satu sudu tunggal!). Latihan: hitung F_cf jika putaran naik ke kondisi trip overspeed 3.300 rpm (110%) — gaya naik menjadi faktor 1,10^2 = 1,21 → ≈ 1.922,6 kN.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang profil akar secara mikro melalui metode elemen hingga kontak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data beban dasar untuk batas proteksi overspeed di Bab 18 dan frekuensi alami akar di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan kuadratik gaya sentrifugal (1,21× pada 110% rpm) ketika menilai keamanan operasi overspeed.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Diafragma, Nozzle Ring, dan Saluran Konvergen–Divergen</h3></summary>
  <p><strong>Catatan:</strong> Membahas pembuatan dan fungsi diafragma pembawa sudu diam serta perbedaan nosel konvergen terhadap konvergen–divergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu baris nosel memerlukan saluran konvergen saja atau konvergen–divergen berdasarkan rasio tekanan kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Diafragma adalah pelat baja terbelah dua secara horizontal yang dipasang di alur casing untuk menopang barisan sudu nosel antar-tingkat impuls. Pada uap superheat, rasio tekanan kritis aliran tercekik (choked) adalah p_*/p_0 ≈ 0,546 (eksponen isentropik k ≈ 1,30). Jika tekanan keluar lebih besar dari p_*, cukup nosel konvergen; bila lebih rendah (aliran supersonik), saluran konvergen–divergen (De Laval) dibutuhkan agar ekspansi terkendali tanpa gelombang kejut berlebih [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tekanan kritis p_*/p_0 = [2 / (k + 1)]^(k / (k - 1)); kecepatan sonik uap a = √(k R T) atau dari tabel uap; eksponen isentropik k (superheat ≈ 1,30, basah ≈ 1,135).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio p_2 / p_1 melintasi nosel. Untuk uap superheat: jika p_2 / p_1 ≥ 0,546 gunakan nosel konvergen; jika p_2 / p_1 &lt; 0,546 pertimbangkan profil konvergen–divergen atau tambah jumlah tingkat agar tiap rasio subkritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah nosel uap superheat (k = 1,30) menerima tekanan masuk p_1 = 4,0 MPa abs. Tekanan kritisnya p_* = 4,0 × [2 / 2,30]^(1,30 / 0,30) ≈ 4,0 × 0,5457 = 2,18 MPa abs. Jika tekanan ruang roda 2,5 MPa (&gt; 2,18 MPa), aliran subsonik dan nosel konvergen mencukupi. Latihan: cek untuk p_2 = 1,5 MPa (supersonik; perlu nosel C-D atau pemecahan tingkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan/pengecoran billet baja paduan diafragma secara metalurgis.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan konstruksi labirin poros diafragma (Bab 16) dan efisiensi nosel (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan uap selalu tetap naik saat tekanan keluar diturunkan jauh di bawah p_* pada nosel konvergen murni.</p>
  </details>
  <details>
  <summary><h3>C. Pita Penutup Ujung (Shroud), Tenon, dan Integral Shroud</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran mekanis dan aerodinamis pita shroud dalam merangkai kelompok sudu serta menekan kebocoran ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan riveted shroud (dengan tenon) terhadap integral interlock shroud yang teredam gesekan.</p>
  <h4>Poin bahasan</h4>
  <p>Shroud menyatukan ujung beberapa sudu (packet/group) atau membentuk cincin kontinu penuh 360° guna mengurangi getaran lentur, mengendalikan kebocoran ujung, dan mengikat strip perapat radial. Desain lama memakai pelat shroud terpisah yang dikeling lewat pasak ujung (tenon) — titik yang rawan retak lelah dan erosi. Desain modern banyak beralih ke integral shrouded blades (ISB) yang saling mengunci (Z-lock/snubber) saat rotor berputar, memberi peredaman gesek mekanis alami [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sudu per paket n_pkt; sudut interlock kontak; tekanan kontak akibat untwist sudu; celah radial δ_tip (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keunggulan: bandingkan kestabilan getaran paket diskrit (mode resonansi kelompok) dengan cincin penuh terikat (coupled nodal diameters) serta keandalan bebas konsentrasi tegangan keling tenon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan 90 sudu yang dikelompokkan menjadi 15 paket masing-masing 6 sudu mengubah modus getar bebas tunggal menjadi modus getar paket yang menggeser frekuensi alaminya menjauhi harmonik rendah. Latihan: identifikasi alasan mengapa sudu pendek HP sangat terbantu dengan integral shroud + multi-fin radial seal (menekan kebocoran tip sekaligus redaman gesekan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kontak elastis non-linier antar-permukaan snubber.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pembahasan diagram Campbell dan redaman vibrasi di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perbaikan keling tenon patah di lapangan tanpa menyeimbangkan ulang bobot paket sudu pada rotor.</p>
  </details>
  <details>
  <summary><h3>D. Kawat Pengikat (Lacing Wire), Snubber, dan Sudu Panjang LP</h3></summary>
  <p><strong>Catatan:</strong> Membahas metode pengekangan vibrasi tangensial dan aksial pada sudu panjang tekanan rendah yang rentan resonansi lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi lacing wire, tie-boss, dan snubber tengah dalam menaikkan kekakuan serta redaman sudu panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu LP baris akhir dapat mencapai panjang 0,7–1,3 m (baja) hingga lebih panjang (titanium). Tanpa penopang tengah, frekuensi alaminya sangat rendah sehingga mudah terpicu resonansi harmonik putaran. Kawat pengikat (lacing wire) yang dibrazing atau bebas menggesek (loose wire), maupun integral snubber pada 60–75% tinggi sudu, menaikkan kekakuan paket dan meredam amplitudo getaran. Kekurangannya adalah tambahan rugi gesekan aerodinamika tipis di sekitar titik ikat [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi posisi pengikatan relatif z/L_b (lazim 0,60–0,75); kehilangan efisiensi aerodinamika akibat lacing wire (~0,3–1,0% lokal); frekuensi alami sebelum dan sesudah pengikatan f_n (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: bandingkan frekuensi alami sudu bebas (cantilever) terhadap frekuensi setelah pengikatan lacing wire/snubber untuk memastikan perpindahan menjauhi harmonik 2×N, 3×N, dan 4×N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sudu LP panjang 900 mm berputar pada 3.000 rpm (50 Hz) memiliki batas eksitasi harmonik rendah di 100 Hz (2×N), 150 Hz (3×N), dan 200 Hz (4×N). Jika pemasangan mid-span snubber menaikkan frekuensi mode dasar dari 118 Hz ke 172 Hz, sudu tetap bebas dari 3×N (150 Hz) dan 4×N (200 Hz). Latihan: hitung margin frekuensi relatif terhadap 3×N dan 4×N (margin +14,7% dan -14,0%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur brazing perak untuk pemasangan lacing wire di bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian kunci dari rekayasa pencegahan resonansi sudu di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membrazing kaku seluruh cincin lacing wire tanpa celah pemuaian diferensial sehingga menimbulkan tegangan sisa dan retak lelah termal.</p>
  </details>
  <details>
  <summary><h3>E. Material Sudu dan Mekanisme Degradasi Utama di Lintasan Uap</h3></summary>
  <p><strong>Catatan:</strong> Memetakan paduan logam sudu beserta mekanisme kerusakan khas: korosi-lelah, retak korosi tegangan (SCC), creep, dan erosi tetes air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan zona lokasi sudu (HP, transisi Wilson, LP akhir) dengan risiko degradasi material paling dominan.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu HP depan menghadapi suhu tinggi sehingga rentan rangkak dan oksidasi uap (dipakai baja 12% Cr diperkuat Mo/W/V atau paduan nikel pada ultra-supercritical). Sudu transisi di sekitar garis Wilson (awal kondensasi) sangat rentan retak korosi tegangan (SCC) dan korosi-lelah akibat konsentrasi garam/klorida pada tetes air pertama. Sudu LP akhir menghadapi kecepatan ujung 450–600 m/s sehingga rawan erosi tetes air (water droplet erosion) dan dilindungi pelapis Stellite atau pengerasan laser [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu operasi logam T_b (°C); kadar kelembapan uap y = 1 - x (%); kekerasan pelindung ujung Stellite (HRC/HV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemetaan risiko zona: (1) HP → creep dan erosi partikel padat (SPE), (2) zona transisi basah/kering → SCC dan pitting korosi, (3) LP akhir → erosi tetes air dan fatik siklus tinggi (HCF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sudu akhir berputar dengan kecepatan ujung u_tip = 520 m/s menumbuk tetes air lambat berkecepatan aksial rendah, tegangan kejut lokal water hammer dapat merusak baja biasa dalam beberapa tahun; oleh karena itu tepi depan ujung sudu dilapis Stellite atau dikeraskan hingga &gt; 50 HRC. Latihan: sebutkan dua parameter kimia air uap yang wajib dikontrol untuk menekan SCC di zona transisi Wilson (klorida/sulfat dan oksigen terlarut/pH).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kimia pengolahan air boiler secara lengkap (di luar cakupan buku mesin turbin).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan untuk pembahasan erosi uap basah dan drainase di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap erosi sudu akhir hanya berasal dari kotoran mekanis; sumber utama erosi di LP adalah tumbukan tetes air kondensasi murni berkecepatan relatif tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan Ketidakseimbangan dan Penyusunan Sudu di Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep penimbangan momen statis sudu dan distribusi posisi pemasangan di sekeliling cakram agar keseimbangan awal rotor terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip distribusi sudu berdasarkan momen massa untuk meminimalkan unbalance saat penggantian sudu.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi kecil berat maupun posisi pusat massa antar-sudu manufaktur dapat memicu gaya sentrifugal tak seimbang besar pada 3.000–3.600 rpm. Sebelum dipasang, setiap sudu ditimbang untuk mendapatkan momen massa (m × r_cg), lalu disusun berpasangan saling berhadapan (180°) atau diurutkan dengan algoritma optimasi agar vektor resultan ketidakseimbangan mendekati nol sebelum rotor menjalani dynamic balancing [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa sudu m_i (g atau kg); jari-jari pusat massa r_i (m); momen massa M_i = m_i r_i (g·m); ketidakseimbangan residu U = Σ M_i e^(iθ_i) (g·mm); kelas keseimbangan ISO 21940 (misalnya G2.5 atau G1.0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemasangan: (1) ukur momen massa tiap sudu, (2) urutkan dari terberat ke teringan, (3) pasangkan sudu terberat berlawanan 180° dengan sudu terberat berikutnya untuk membatalkan vektor gaya, (4) lakukan uji dynamic balance sesuai ISO 21940 / API 612 Lampiran C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua sudu berlawanan 180° pada r = 0,80 m berbeda massa sebesar Δm = 25 g (0,025 kg), ketidakseimbangan vektor yang timbul adalah U = 0,025 × 0,80 = 0,020 kg·m (20.000 g·mm). Pada 3.000 rpm (ω = 314,16 rad/s), gaya tak seimbangnya mencapai F_unb = U × ω^2 ≈ 0,020 × 98.696 ≈ 1.974 N. Latihan: hitung F_unb jika selisih massa ditekan menjadi 2 g (≈ 158 N).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mesin penyeimbang dua bidang atau metode koefisien pengaruh lapangan secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan uji mekanis tanpa beban dan pengawasan vibrasi poros di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti satu sudu rusak dengan sudu cadangan tanpa mencocokkan momen massanya terhadap sudu di posisi 180° seberangnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kerugian Internal Aliran, Kebocoran Ujung Sudu, dan Efisiensi Isentropik Tingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan seluruh sumber kerugian energi di dalam lintasan uap turbin bertingkat sehingga pembaca dapat menghitung neraca kerugian dan efisiensi total secara akurat.</p>
  <details>
  <summary><h3>A. Rugi Profil Nosel dan Sudu Jalan (Koefisien Kecepatan φ dan ψ)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kehilangan energi akibat gesekan permukaan dan turbulensi pada kanal nosel serta sudu jalan menggunakan koefisien kecepatan empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi energi kinetik nosel dan sudu jalan dari nilai koefisien φ dan ψ yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Akibat gesekan lapisan batas dan turbulensi di dinding kanal, kecepatan aktual keluar nosel c_1 lebih kecil dari nilai isentropik ideal c_1s dengan rasio φ = c_1 / c_1s (lazim 0,94–0,98). Hal serupa berlaku pada sudu jalan melalui faktor ψ = w_2 / w_2s (atau k_b = w_2 / w_1 pada impuls, lazim 0,86–0,94). Energi yang hilang menjadi panas gesek sebesar (1 - φ^2) dari energi kinetik ideal [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kecepatan nosel φ = c_1 / c_1s; rugi nosel Δh_L,n = (1 - φ^2) × c_1s^2 / 2.000 (kJ/kg); koefisien kecepatan sudu ψ = w_2 / w_2s; efisiensi nosel η_n = φ^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung c_1s = √(2.000 × Δh_sn), lalu c_1 = φ × c_1s. Hitung rugi entalpi nosel Δh_L,n = Δh_sn × (1 - φ^2). Energi tersebut menaikkan entalpi keluar nosel menjadi h_1 = h_0 - Δh_sn + Δh_L,n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu nosel menerima penurunan entalpi isentropik Δh_sn = 80 kJ/kg dengan φ = 0,96. Maka η_n = 0,96^2 = 0,9216 (92,16%), rugi gesekan nosel Δh_L,n = 80 × (1 - 0,9216) = 6,27 kJ/kg, dan kecepatan aktual c_1 = 0,96 × √160.000 = 384 m/s. Latihan: hitung Δh_L,n bila φ turun menjadi 0,92 akibat kekasaran endapan kerak (jawaban: 12,29 kJ/kg — hampir dua kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi lapisan batas kompresibel berbasis bilangan Reynolds lokal dan roughness tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas analisis diagram ideal Bab 4 dengan parameter kehilangan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi energi kinetik sebanding dengan (1 - φ) alih-alih (1 - φ^2).</p>
  </details>
  <details>
  <summary><h3>B. Rugi Gesekan Cakram (Disk Friction), Ventilasi, dan Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Membahas kerugian parasit mekanis-fluida yang terjadi di luar saluran aktif sudu di dalam casing turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rugi disk friction, windage akibat admisi parsial, serta rugi kebocoran melalui seal.</p>
  <h4>Poin bahasan</h4>
  <p>Di dalam ruang bertekanan tinggi, cakram rotor yang berputar cepat menyeret uap rapat di sekitarnya dan membuang daya sebagai panas (disk friction, P_df ∝ ρ D^5 ω^3). Jika roda hanya terisi uap pada sebagian busur (partial admission), sudu di busur mati bertindak seperti kipas yang memompa uap diam (rugi ventilasi/windage). Sementara itu uap yang lolos lewat labirin diafragma atau ujung sudu mengurangi aliran massa aktif (rugi kebocoran) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas uap lokal ρ (kg/m^3); diameter cakram D (m); kecepatan sudut ω (rad/s); daya rugi disk friction P_df (kW); fraksi kebocoran Δm_leak / m_dot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga rugi parasit: (1) disk friction naik tajam pada tahap HP rapat berdiameter besar, (2) windage naik saat fraksi busur admisi e turun pada beban parsial, dan (3) kebocoran tip/diafragma dihitung dari luas celah kali kecepatan bocor lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah cakram HP berputar di uap berdensitas ρ = 25 kg/m^3. Jika diameter cakram diperbesar 10% (faktor 1,10) pada putaran tetap, daya rugi gesekan cakram melonjak mendekati 1,10^5 ≈ 1,61 kali (+61%). Latihan: sebutkan dua cara desain untuk menekan P_df di zona HP (memperkecil diameter cakram dan menjaga celah dinding-cakram rapat serta halus).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta empiris tepat rumus Stodola untuk rugi windage bervariasi antar-pabrikan dan tidak dicantumkan sebagai rumus universal tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi neraca kerugian untuk perhitungan efisiensi internal pada Subbab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa peningkatan densitas uap HP pada unit tekanan tinggi menaikkan rugi gesekan cakram secara proporsional.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Kecepatan Keluar (Leaving Loss) dan Diffuser Exhaust</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan energi kinetik sisa uap yang terbuang keluar dari baris sudu akhir ke kondensor dan cara menekan ruginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi kecepatan keluar (leaving loss) serta menilai efektivitas diffuser exhaust hood.</p>
  <h4>Poin bahasan</h4>
  <p>Uap yang meninggalkan baris sudu terakhir masih memiliki kecepatan absolut c_ex yang tinggi (lazim 180–300 m/s pada turbin kondensasi). Jika tidak dipulihkan, energi kinetik Δh_L = c_ex^2 / 2.000 terbuang menjadi panas di kondensor. Pada beban penuh, leaving loss umumnya menyumbang 1,5–4% dari kerja total. Exhaust hood berbentuk diffuser membantu memulihkan sebagian tekanan statis untuk menurunkan tekanan tepat di belakang sudu akhir [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan absolut keluar baris akhir c_ex (m/s); leaving loss Δh_L = c_ex^2 / 2.000 (kJ/kg); koefisien pemulihan tekanan diffuser C_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung c_ex ≈ √(c_x,ex^2 + c_θ,ex^2) — rancang baris akhir agar aliran mendekati aksial murni (c_θ,ex ≈ 0) guna meminimalkan c_ex. Hitung leaving loss dalam kJ/kg dan bandingkan sebagai persentase terhadap Δh_tot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan keluar baris akhir turbin kondensasi adalah c_ex = 240 m/s, maka leaving loss Δh_L = 240^2 / 2.000 = 28,8 kJ/kg. Bila total penurunan entalpi turbin 1.200 kJ/kg, leaving loss setara 2,4% dari energi total. Latihan: hitung Δh_L jika c_ex naik menjadi 300 m/s akibat tekanan kondensor terlalu rendah (choked exhaust; jawaban: 45,0 kJ/kg atau 3,75%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang bentuk geometri 3D exhaust hood secara CFD.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan ukuran exhaust double-flow pada Bab 2 dan kondisi operasi kondensor di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan tekanan kondensor tanpa batas selalu menaikkan daya; ketika kecepatan baris akhir mencapai sonik (choked), daya berhenti naik akibat lonjakan leaving loss.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Isentropik Total-ke-Total dan Total-ke-Statis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kedua definisi efisiensi termodinamika yang paling sering digunakan dalam lembar data turbin uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi total-ke-total (η_tt) dan total-ke-statis (η_ts) serta memilih definisi yang tepat untuk turbin tunggal vs tingkat antara.</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi total-ke-statis η_ts = (h_01 - h_02) / (h_01 - h_2s) menganggap energi kinetik keluar c_2^2/2 terbuang (tepat untuk tingkat akhir sebelum kondensor atau exhaust ke pipa). Efisiensi total-ke-total η_tt = (h_01 - h_02) / (h_01 - h_02s) menganggap energi kinetik keluar masih dapat dipakai oleh tingkat berikutnya (tepat untuk tingkat dalam HP/IP) [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi stagnasi masuk h_01, keluar aktual h_02; entalpi statis keluar isentropik h_2s; entalpi stagnasi keluar isentropik h_02s = h_2s + c_2s^2 / 2.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa kontrak dan standar uji (ASME PTC 6 [S5]) untuk memastikan apakah efisiensi yang dikutip adalah total-ke-statis (termasuk rugi exhaust) atau total-ke-total (tanpa leaving loss). Nilai η_tt selalu ≥ η_ts.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin memiliki h_01 - h_02 = 680 kJ/kg, h_01 - h_2s = 800 kJ/kg, dan leaving loss c_2^2/2.000 = 25 kJ/kg. Maka η_ts = 680 / 800 = 0,850 (85,0%), sedangkan η_tt = 680 / (800 - 25) = 680 / 775 ≈ 0,877 (87,7%). Latihan: tentukan η_ts dan η_tt jika leaving loss hanya 12 kJ/kg (η_ts tetap 85,0%; η_tt ≈ 86,3%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup koreksi kurva efisiensi kontrak karena penyimpangan kondisi uap uji (dibahas pada Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengukuran kinerja dan uji penerimaan ASME PTC 6 di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi η_tt turbin merek A dengan η_ts turbin merek B secara langsung seolah-olah keduanya setara.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Kebasahan Uap (Baumann Rule) di Zona Transisi dan LP</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan efisiensi akibat adanya fraksi tetes air cair yang memperlambat gerak uap dan membebani sudu jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan efisiensi tingkat di daerah uap basah menggunakan aturan empiris Baumann.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika ekspansi melewati kurva jenuh dan membentuk tetes air, tetes tersebut bergerak jauh lebih lambat dari uap sehingga menumbuk punggung sudu jalan (braking effect) dan menyerap energi untuk akselerasi ulang. Aturan empiris klasik Baumann menyatakan bahwa setiap 1% rata-rata kadar air (moisture content) di suatu tingkat menurunkan efisiensi tingkat keringnya sekitar 1% (faktor α_B ≈ 0,8–1,0) [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas uap masuk x_1 dan keluar x_2; rata-rata kebasahan y_avg = 1 - (x_1 + x_2)/2; efisiensi tingkat kering η_dry; efisiensi basah η_wet = η_dry × (1 - α_B × y_avg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan η_dry terlebih dahulu seperti daerah superheat. Hitung rata-rata fraksi kebasahan y_avg (dalam desimal) di dalam tingkat. Terapkan faktor koreksi Baumann dengan α_B ≈ 1,0 untuk taksiran konservatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu tingkat LP memiliki efisiensi kering η_dry = 0,88, kualitas masuk x_1 = 0,94, dan kualitas keluar x_2 = 0,88, maka y_avg = 1 - (0,94 + 0,88)/2 = 0,09 (9% air). Dengan α_B = 1,0, efisiensi tingkat basah η_wet = 0,88 × (1 - 0,09) ≈ 0,801 (80,1%). Latihan: hitung η_wet jika kualitas uap ditingkatkan menjadi x_1 = 0,97 dan x_2 = 0,93 (y_avg = 0,05; η_wet = 0,836).</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme kondensasi tak setimbang (Wilson line) dan drainase mekanis antar-tingkat diuraikan lebih dalam pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan kuantitatif langsung ke fenomena kondensasi exhaust di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan efisiensi tingkat kering superheat untuk memprediksi daya baris akhir turbin kondensasi tanpa koreksi kebasahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ekstraksi Uap untuk Pemanas Air Umpan (Aspek Mekanis &amp; Katup Non-Balik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fitur mekanis turbin uap yang menyadap sebagian aliran uap antar-tingkat untuk pemanas air umpan (feedwater heating), mencakup sabuk ekstraksi, katup non-balik, dan proteksi masuk balik air (water induction).</p>
  <details>
  <summary><h3>A. Konstruksi Sabuk Ekstraksi (Extraction Belt) dan Nosel Bleed</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana uap ditarik merata dari sekeliling casing tanpa merusak keseimbangan aliran di barisan sudu berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lokasi port ekstraksi di casing turbin serta menjelaskan fungsi saluran melingkar (extraction belt).</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin regeneratif atau proses, uap disadap di antara dua tingkat ekspansi melalui alur melingkar (extraction belt/scroll) yang mengelilingi casing agar penurunan tekanan merata secara melingkar. Bila hanya ditarik dari satu lubang lokal, aliran asimetris memicu eksitasi vibrasi sudu dan perbedaan suhu casing. Nosel ekstraksi umumnya ditempatkan di bagian bawah casing untuk membantu pembuangan kondensat alami [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan ekstraksi p_ext (MPa abs); laju massa ekstraksi m_ext (kg/s); kecepatan uap pada pipa bleed v_ext (m/s, lazim 30–60 m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik tingkat yang memiliki tekanan nominal sedikit di atas tekanan pemanas air umpan yang dibutuhkan (dengan mempertimbangkan jatuh tekan pipa 5–10%). Periksa luas nosel dari A_nozzle = m_ext × v_spec / v_ext.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah port ekstraksi mengalirkan 18 kg/s uap dengan volume spesifik 0,42 m^3/kg pada batas kecepatan pipa 45 m/s. Luas penampang dalam pipa bleed yang diperlukan A = 18 × 0,42 / 45 = 0,168 m^2 (diameter dalam D ≈ 0,462 m). Latihan: hitung diameter pipa jika kecepatan dibatasi 35 m/s (A = 0,216 m^2; D ≈ 0,524 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengoptimalkan jumlah tingkat pemanas air umpan atau efisiensi siklus Rankine (cakupan Buku 67).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman konstruksi casing di Bab 3 dan menjadi prasyarat sistem proteksi katup non-balik pada Subbab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik uap ekstraksi melalui satu lubang sempit di sisi atas casing sehingga menyebabkan genangan kondensat jatuh kembali ke sudu saat beban turun.</p>
  </details>
  <details>
  <summary><h3>B. Katup Non-Balik (Non-Return Valve) dan Pencegahan Overspeed Balik</h3></summary>
  <p><strong>Catatan:</strong> Membahas peran kritis extraction non-return valve (NRV / check valve) saat terjadi trip turbin tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya aliran balik uap dari pemanas air umpan ke turbin saat beban lepas dan cara kerja NRV berbantu aktuator.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika generator terlepas dari jaringan dan katup uap utama menutup (trip), energi panas air di dalam deaerator dan pemanas air umpan dapat menguap cepat (flashing) lalu mengalir balik melewati pipa ekstraksi masuk ke turbin dan memicu overspeed katastropik meskipun stop valve utama tertutup rapat. Karena itu, setiap jalur ekstraksi bertekanan wajib dilengkapi katup NRV gerak cepat yang ditutup oleh gaya pegas/aktuator pneumatik atau hidrolik yang saling mengunci (interlocked) dengan sinyal trip turbin [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tutup katup NRV t_close (detik, umumnya ≤ 0,5–1,0 detik); energi potensial uap balik; tekanan jatuh buka Δp_nrv (kPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi proteksi: (1) pastikan NRV terpasang sedekat mungkin dengan flensa casing turbin, (2) hubungkan solenoid dump udara/hidrolik aktuator NRV ke trip bus turbin, (3) jadwalkan uji langkah penutupan parsial (exercising test) secara berkala saat beban stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pipa ekstraksi tekanan menengah bertekanan 0,9 MPa, volume uap di antara casing dan NRV harus sesedikit mungkin karena energi uap terperangkap itu sendiri dapat menambah percepatan rotor saat trip. Latihan: sebutkan dua konsekuensi bila cakram NRV macet terbuka ketika terjadi load rejection penuh (risiko overspeed balik dan risiko water induction).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang desain perpipaan dalam pemanas air umpan shell-and-tube.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan proteksi overspeed total turbin pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan swing check valve gravitasi pasif tanpa aktuator paksa tutup pada jalur ekstraksi turbin pembangkit besar.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Masuk Balik Air (Water Induction) ke Casing Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme bahaya water induction dari jalur ekstraksi maupun drainase dan standar pencegahannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber utama water induction serta langkah perlindungan instrumentasi dan tata letak pipa.</p>
  <h4>Poin bahasan</h4>
  <p>Masuknya air cair dingin ke dalam casing turbin yang bersuhu 400–540 °C menyebabkan kejutan termal ekstrem yang melengkungkan casing/rotor, memicu kontak sudu (rub), bahkan patahnya poros atau baut casing. Standar pencegahan (seperti ASME TDP-1) mewajibkan kemiringan pipa ekstraksi menjauh dari turbin (slope downward toward heater), pemasangan drain pot dengan sensor level tinggi, dan sakelar trip darurat berbasis selisih suhu logam casing [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan pipa minimum slope (lazim ≥ 1–2%); waktu respons deteksi level air tinggi; selisih suhu deteksi pendinginan cepat casing ΔT_drop (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit jalur ekstraksi: (1) verifikasi tidak ada kantong rendah (low-point pocket) tanpa drainase sebelum NRV, (2) periksa alarm level tinggi dan sangat tinggi (high-high) pada feedwater heater, (3) pastikan katup drain otomatis terbuka penuh saat trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pipa ekstraksi sepanjang 12 m dari turbin ke heater dirancang miring ke bawah 1,5%, beda elevasi ujung heater terhadap flensa turbin minimal 12 × 0,015 = 0,18 m (180 mm). Latihan: sebutkan tindakan otomatis ketika level air heater melampaui batas high-high (menutup NRV ekstraksi dan membuka jalur dump/drain darurat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail instrumen pengukuran level magnetik atau radar di tangki heater.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan distorsi casing hogging di Bab 3 dan keselamatan start-up di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap water induction hanya mungkin terjadi saat start-up; kebocoran tabung heater saat operasi beban normal juga dapat mengisi balik pipa ekstraksi.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Aliran dan Gaya pada Tingkat Setelah Port Ekstraksi</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengaruh mekanis dan termodinamika penyadapan massa terhadap dimensi sudu di sisi hilir ekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan tinggi sudu dan gaya aksial ketika fraksi massa uap ditarik keluar di tengah turbin.</p>
  <h4>Poin bahasan</h4>
  <p>Karena sebagian massa uap ditarik keluar (biasanya 4–10% per titik ekstraksi), laju aliran massa yang masuk ke tingkat berikutnya berkurang menjadi m_dot_hilir = m_dot_hulu - m_ext. Akibatnya tinggi sudu atau luas anulus tingkat hilir disesuaikan lebih kecil dibanding kasus tanpa ekstraksi, sementara jumlah aliran ke kondensor berkurang drastis sehingga meringankan beban ruang exhaust LP [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi ekstraksi f_ext = m_ext / m_dot_total; laju aliran massa sisa m_dot_rem = m_dot_total × (1 - Σf_ext).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan neraca massa pada setiap percabangan ekstraksi sebelum menghitung dimensi anulus A_ann = m_dot_rem × v / c_x. Periksa pula kondisi ekstraksi dinonaktifkan (heater out of service) karena beban massa LP akan naik mendadak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin menerima uap masuk 120 kg/s dan menyadap total 24 kg/s (20%) untuk beberapa ekstraksi pemanas air umpan. Aliran yang mencapai exhaust LP hanya 96 kg/s. Jika satu heater berkapasitas ekstraksi 9 kg/s dikeluarkan dari layanan, aliran ke LP melonjak dari 96 menjadi 105 kg/s (+9,4%). Latihan: hitung kenaikan relatif leaving loss jika kecepatan keluar naik 9,4% (1,094^2 ≈ 1,197 → +19,7%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun neraca kalor penuh boiler–heater–kondensor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran exhaust double-flow Bab 2 dengan proteksi beban lebih LP saat heater bypass.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan turbin pada daya maksimum penuh ketika semua heater ekstraksi bypass tanpa memeriksa batas arus uap dan gaya dorong tingkat akhir LP.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Terkontrol (Controlled Extraction) vs Tidak Terkontrol (Uncontrolled Bleed)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan port ekstraksi yang tekanan uapnya dijaga tetap oleh katup internal terhadap port yang tekanannya berubah mengikuti beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan arsitektur uncontrolled bleed (pemanas air umpan) dan controlled extraction (proses industri).</p>
  <h4>Poin bahasan</h4>
  <p>Ekstraksi untuk pemanas air umpan umumnya bertipe uncontrolled bleed: tekanannya bervariasi hampir proporsional dengan laju aliran uap total (aturan Stodola). Sebaliknya, pada turbin industri yang memasok uap proses pada tekanan ketat (misalnya 0,5 MPa abs konstan), dipasang katup pengatur internal atau extraction grid valve di dalam casing setelah port ekstraksi untuk mencekik aliran ke seksi belakang sehingga tekanan ekstraksi tetap stabil [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan ekstraksi aktual p_ext (MPa); tekanan ekstraksi target p_set (MPa); konstanta aliran Stodola C_s = m_dot / √(p_in^2 - p_out^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada uncontrolled bleed, perkirakan tekanan di beban parsial secara proporsional: p_ext / p_ext,rated ≈ m_dot / m_dot_rated. Pada controlled extraction, koordinasikan bukaan katup masuk (HP) dan katup ekstraksi (LP) melalui kurva decoupling governor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah port uncontrolled bleed memiliki tekanan 0,80 MPa abs pada beban 100% (100 kg/s). Saat beban turbin turun menjadi 60% (60 kg/s), tekanan bleed turun mendekati 0,80 × 0,60 = 0,48 MPa abs. Latihan: sebutkan dampak penurunan tekanan ini terhadap suhu maksimum air umpan yang dapat dipanaskan (suhu jenuh uap turun dari ~170 °C ke ~150 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail algoritma kontrol terpadu dua katup dibahas pada Bab 12 dan konfigurasi ekstraksi–kondensasi pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan fitur mesin dari Subbab 10.A ke operasi turbin industri di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut port uncontrolled bleed menjaga tekanan proses konstan tanpa memasang katup kontrol eksternal/internal tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengaturan Governor: Throttle Governing vs Nozzle-Group Governing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik pengendalian aliran massa uap masuk ke turbin untuk mengatur daya dan kecepatan putar, membandingkan throttle governing, nozzle-group governing, dan bypass governing.</p>
  <details>
  <summary><h3>A. Throttle Governing: Mekanisme Pencekikan dan Garis Willans</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan aliran uap secara serentak ke seluruh busur nosel dengan menurunkan tekanan melalui satu katup utama (throttle valve).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian entropi pencekikan (throttling) dan menerapkan hubungan linier garis Willans untuk estimasi konsumsi uap beban parsial.</p>
  <h4>Poin bahasan</h4>
  <p>Pada throttle governing, seluruh uap melewati satu atau dua katup throttle sebelum masuk ke steam chest bersama. Untuk menurunkan daya, katup dicekik sehingga tekanan turun pada entalpi konstan (isentalpik, h_1' = h_1). Meskipun mekanismenya sederhana dan murah serta memberikan suhu casing yang seragam, penurunan tekanan tersebut menghilangkan kerja potensial (energi isentropik) sehingga efisiensi beban parsial lebih rendah. Hubungan laju aliran massa m_dot terhadap daya beban P mengikuti garis lurus Willans: m_dot = m_0 + k_w × P [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran uap tanpa beban m_0 (kg/s atau t/jam); kemiringan garis Willans k_w (kg/kWh); penurunan tekanan throttle Δp_thr = p_0 - p_1' (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dua titik operasi (tanpa beban dan beban penuh) untuk menyusun persamaan garis Willans m_dot = m_0 + k_w P. Pada beban parsial, konsumsi uap spesifik SSC = m_dot / P = m_0/P + k_w akan selalu meningkat saat P turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin memiliki aliran tanpa beban m_0 = 2,5 kg/s dan laju beban penuh 22,5 kg/s pada daya P = 20 MW. Kemiringan Willans k_w = (22,5 - 2,5) / 20 = 1,0 kg/(s·MW). Pada beban 50% (10 MW), aliran uapnya m_dot = 2,5 + 1,0 × 10 = 12,5 kg/s, sehingga SSC naik dari 1,125 menjadi 1,25 kg/(s·MW). Latihan: hitung aliran uap dan SSC pada beban 15 MW (17,5 kg/s; 1,167 kg/(s·MW)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang mekanisme servomotor hidrolik katup atau rangkaian elektronik PID (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur efisiensi beban parsial untuk dibandingkan dengan nozzle-group governing pada Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penurunan daya 50% selalu menurunkan konsumsi uap tepat 50% tanpa memperhitungkan suku konstan m_0 (rugi mekanis dan tanpa beban).</p>
  </details>
  <details>
  <summary><h3>B. Nozzle-Group Governing (Nozzle Control): Pembukaan Bertahap Katup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan daya melalui beberapa katup kontrol yang masing-masing memasok segmen busur nosel terpisah di depan tingkat kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan efisiensi beban parsial nozzle-group governing dibanding throttle governing serta fenomena loop kehilangan di antara titik buka katup.</p>
  <h4>Poin bahasan</h4>
  <p>Pada nozzle-group governing, busur masuk dibagi menjadi 3 hingga 6 kelompok nosel terpisah, masing-masing dikontrol oleh satu katup. Saat beban naik dari nol, katup 1 membuka penuh lebih dulu (meniadakan pencekikan pada busur 1), baru diikuti katup 2, 3, dan seterusnya secara berurutan (valve-point loading). Akibatnya sebagian besar uap masuk pada tekanan penuh tanpa rugi throttle sehingga konsumsi panas beban parsial jauh lebih irit. Pada titik antara pembukaan penuh dua katup, masih terdapat pencekikan parsial pada katup terakhir yang sedang membuka [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah kelompok katup n_v; kapasitas aliran per kelompok; titik bukaan penuh katup (valve point).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pengoperasian paling ekonomis pada beban dasar stabil, operasikan turbin sedekat mungkin dengan titik buka penuh katup (valve best point). Evaluasi trade-off berupa biaya casing/steam chest lebih rumit dan risiko gradien suhu tak merata di sekitar roda pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin 4 katup kontrol yang membuka masing-masing pada beban 35%, 60%, 82%, dan 100% menunjukkan empat lembah efisiensi lokal tepat pada titik tersebut. Jika dioperasikan terus-menerus pada beban 70%, katup ke-3 berada dalam posisi setengah terbuka (partial throttling). Latihan: bandingkan jumlah segmen nosel aktif pada beban 60% dibanding throttle governing (2 penuh aktif pada tekanan penuh vs seluruh nosel pada tekanan tercekik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman kurva karakterisasi linearisasi katup di sistem kontrol DCS.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan rugi admisi parsial roda Curtis pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kenaikan beban siklik getaran sudu tingkat pertama ketika hanya satu katup busur nosel terbuka penuh pada beban rendah.</p>
  </details>
  <details>
  <summary><h3>C. Bypass Governing untuk Kapasitas Puncak (Overload)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode penambahan kapasitas sementara di atas beban ekonomis maksimum (economical continuous rating) dengan memintas tingkat awal HP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme kerja katup bypass overload serta alasan turunnya efisiensi saat katup ini dibuka.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin dirancang mencapai efisiensi puncak pada beban ekonomis kontinu (misalnya 80–90% beban maksimum). Bila sesekali diperlukan daya puncak 100–110%, katup bypass tambahan dibuka untuk mengalirkan uap segar bertekanan penuh langsung ke ruang setelah tingkat pertama atau kedua (memintas roda kendali). Daya naik karena laju aliran massa melonjak, namun efisiensi termal sedikit turun karena tekanan dan entalpi uap segar bercampur tak reversibel dengan uap yang telah berekspansi [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban ekonomis kontinu ECR (MW); kapasitas maksimum kontinu MCR (MW); aliran bypass m_bp (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas tekanan ruang roda (wheel chamber) dan tegangan akar sudu tingkat hilir ketika aliran bypass dibuka; bypass tidak boleh dipakai melampaui batas tekanan desain casing menengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin dengan ECR = 85 MW dan MCR = 100 MW menggunakan katup bypass untuk menambah aliran 18% ke ruang setelah tingkat pertama. Meskipun daya bertambah 15 MW, konsumsi uap spesifik naik sekitar 2–4% dibanding titik ECR. Latihan: sebutkan mengapa unit modern yang sering beroperasi di 100% lebih menyukai ukuran katup penuh dibanding bypass eksternal (menghindari rugi pencampuran).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup turbin bypass eksternal ke kondensor (HP/LP turbine bypass station).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi triad metode governing klasik bersama throttle dan nozzle-group.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka katup bypass secara rutin sebagai mode operasi utama padahal hanya dirancang untuk kondisi puncak sesaat.</p>
  </details>
  <details>
  <summary><h3>D. Katup Stop Utama (Main Stop Valve / ESV) dan Fungsi Tripping</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi katup isolasi cepat (stop/emergency stop valve) dari katup pengatur aliran (control/governor valve).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa turbin wajib memiliki dua set katup terpisah seri pada saluran uap masuk.</p>
  <h4>Poin bahasan</h4>
  <p>Katup control/governor berfungsi memodulasi aliran uap secara halus selama operasi normal, tetapi tidak selalu menjamin penutupan kedap total (tight shut-off) akibat erosi dudukan katup. Karena itu dipasang Main Stop Valve (MSV) atau Emergency Stop Valve (ESV) terpisah secara seri di hulu katup kontrol. Saat terjadi sinyal trip darurat, pegas berat menutup MSV dalam waktu ≤ 0,15–0,3 detik untuk mengisolasi uap penuh [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tutup darurat t_shut (detik); kebocoran maksimum kelas katup; tekanan uji hidrostatik badan katup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi protokol redundansi: kedua katup (MSV dan governor valve) harus menerima perintah tutup independen saat trip. Selama start-up, MSV dilengkapi internal pilot valve (bypass kecil) untuk menyamakan tekanan di belakang katup sebelum katup utama dibuka penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin 300 MW beroperasi pada uap 16 MPa; saat terjadi load rejection total, percepatan awal rotor bisa mencapai 10–15% per detik jika uap tidak terputus segera. Penutupan MSV dalam 0,20 detik membatasi lonjakan kecepatan agar tetap di bawah ambang trip mekanis/bahaya. Latihan: jelaskan fungsi strainer kasa halus (steam strainer) yang dipasang tepat sebelum MSV (mencegah kerak boiler mengganjal dudukan katup atau merusak sudu pertama).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang dimensi pegas penutup katup atau segel packing batang katup secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem aliran masuk dengan logika proteksi overspeed di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap katup kontrol yang sudah menutup 0% aman untuk isolasi pekerjaan pemeliharaan tanpa menutup MSV dan memasang isolasi ganda/blind.</p>
  </details>
  <details>
  <summary><h3>E. Sliding Pressure Operation pada Turbin Beban Berubah</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan mode operasi modern di mana tekanan uap boiler diturunkan saat beban rendah agar katup kontrol turbin tetap terbuka lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keuntungan sliding pressure operation terhadap operasi tekanan tetap (constant pressure) dengan throttle governing.</p>
  <h4>Poin bahasan</h4>
  <p>Pada unit yang sering mengikuti perubahan beban (load following), alih-alih mencekik katup kontrol pada tekanan uap penuh (constant pressure), tekanan uap dari boiler diturunkan secara proporsional mengikuti beban sambil menjaga katup kontrol turbin hampir terbuka penuh (sliding pressure atau hybrid sliding pressure). Keuntungannya adalah rugi pencekikan hilang dan suhu ruang roda HP tetap tinggi stabil sehingga tegangan termal siklik casing HP sangat kecil [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan uap masuk variabel p_1(load) (MPa); posisi bukaan katup θ_v (%, lazim 85–95% pada sliding murni).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah pembangkit memakai boiler yang mendukung operasi tekanan luncur (sliding). Gunakan aturan komparasi: (1) jika katup tetap terbuka penuh, ΔT across control stage sangat kecil; (2) respons perubahan daya mendadak lebih lambat daripada constant pressure karena inersia tekanan boiler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada beban 50%, operasi tekanan konstan 16 MPa yang dicekik ke ~8 MPa menurunkan suhu uap di ruang roda HP secara signifikan (efek Joule-Thomson). Sebaliknya operasi sliding pressure 8 MPa pada suhu superheat tetap 540 °C mempertahankan suhu logam HP mendekati kondisi beban penuh. Latihan: jelaskan satu kekurangan sliding pressure saat terjadi tuntutan kenaikan beban frekuensi grid mendadak (cadangan energi tekan boiler lebih rendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kontrol boiler maupun algoritma pembakaran tekanan luncur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan metode regulasi beban di Subbab 11.A dan 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa unit drum boiler tua beroperasi dalam mode sliding pressure tanpa persetujuan pabrikan mengenai stabilitas sirkulasi air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kontrol Kecepatan, Droop, Bypass Governing, dan Governor Elektronik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teori dan praktik regulasi putaran serta pembagian beban turbin uap, mencakup karakteristik droop, operasi isokronous, dan arsitektur governor elektronik digital (EHG/DEH).</p>
  <details>
  <summary><h3>A. Karakteristik Speed Droop (R_d) untuk Operasi Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep penurunan kecepatan proporsional terhadap kenaikan beban agar beberapa turbin dapat berbagi beban secara stabil di jaringan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan beban (MW) akibat perubahan frekuensi grid menggunakan nilai speed droop (biasanya 4–5%).</p>
  <h4>Poin bahasan</h4>
  <p>Jika dua turbin menggerakkan generator secara paralel dengan kendali kecepatan tetap nol droop (isochronous), perbedaan kecil pengukuran frekuensi akan membuat satu unit berebut seluruh beban sementara unit lain turun ke nol (hunting). Dengan menetapkan speed droop R_d (lazim 4–5%), kecepatan referensi turun linier dari tanpa beban (N_0) ke beban penuh (N_rated) sehingga perubahan frekuensi jaringan otomatis dibagi secara proporsional oleh semua turbin sesuai kapasitasnya [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Speed droop R_d = [(N_0 - N_full) / N_rated] × 100%; perubahan frekuensi Δf (Hz); perubahan daya ΔP (MW); daya nominal P_rated (MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus respons frekuensi: ΔP / P_rated = -(Δf / f_rated) / (R_d / 100). Untuk dua atau lebih unit paralel, jumlahkan ΔP masing-masing unit hingga seimbang dengan perubahan beban jaringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin 200 MW pada jaringan 50 Hz disetel dengan speed droop R_d = 4% (0,04). Jika frekuensi grid turun dari 50,00 Hz menjadi 49,90 Hz (Δf = -0,10 Hz), maka ΔP = -200 × (-0,10 / 50) / 0,04 = +10,0 MW (turbin otomatis menambah daya 10 MW). Latihan: hitung respons daya jika turbin 150 MW memiliki droop 5% pada penurunan frekuensi yang sama (+6,0 MW).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendali eksitasi tegangan AVR generator atau kendali AGC tingkat pusat pengatur beban.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis untuk operasi governor elektronik (Subbab 12.C) dan kontrol frekuensi grid.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel dua unit paralel dalam mode isochronous secara bersamaan tanpa droop sehingga memicu ketidakstabilan pembagian beban (hunting).</p>
  </details>
  <details>
  <summary><h3>B. Mode Isochronous vs Mode Droop pada Sistem Pulau (Islanded Grid)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengaturan kecepatan konstan penuh (zero droop) untuk turbin tunggal atau grid terisolasi dari mode droop paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan mode isochronous wajib digunakan dan bagaimana peralihan aman dari grid paralel ke operasi pulau.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam sistem kelistrikan terisolasi (islanded) dengan hanya satu pembangkit utama, governor diatur pada mode isochronous (R_d = 0%) agar frekuensi jaringan dijaga tepat 50,00 atau 60,00 Hz pada segala variasi beban. Jika terdapat beberapa unit di sistem pulau, biasanya satu unit terbesar menjadi pemimpin frekuensi (isochronous) sementara unit lainnya bekerja pada mode droop/base-load [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deadband frekuensi (Hz, lazim 0,01–0,03 Hz); waktu pemulihan putaran t_settle (detik); batas ramp-rate beban (MW/menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa status pemutus jaringan utama (tie-line breaker). Bila tie-line terbuka (transition to island), sistem kontrol wajib beralih mulus ke mode isochronous atau droop terkendali untuk mencegah lonjakan frekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik terisolasi dengan turbin 30 MW mode isochronous dan beban motor melonjak 6 MW tiba-tiba, frekuensi turun sesaat namun aksi integral governor mengembalikannya tepat ke 50,00 Hz dalam 2–4 detik. Latihan: sebutkan dampak jika deadband terlalu lebar (misalnya 0,20 Hz) pada unit isochronous (frekuensi operasi bergoyang tidak presisi di sekitar 49,8–50,2 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pelepasan beban (load shedding) elektrik pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman karakteristik regulasi putaran di Subbab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode isochronous ketika masih tersinkronisasi dengan jaringan listrik nasional yang berkapasitas ribuan kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Governor Hidromekanis vs Electro-Hydraulic Governor (EHG / DEH)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan klasik governor mekanis (flyball &amp; servo) dengan kecerdasan governor elektronik digital modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan komponen inti governor EHG/DEH serta keunggulan akurasi, fleksibilitas, dan diagnostiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Governor mekanis klasik mengandalkan bandul sentrifugal (flyball), tuas mekanis, dan katup pilot minyak tekanan rendah; tangguh namun memiliki deadband besar, lambat, dan sulit diubah parameternya saat operasi. Governor EHG/DEH modern (diakomodasi pada Klausul 11 IEC 60045-1:2020 [S4]) membaca sensor kecepatan magnetik/induktif rangkap tiga (2-out-of-3 voting), mengolah algoritma PID di kontroler digital, dan menggerakkan katup melalui servo valve elektro-hidrolik bertekanan tinggi (misalnya 11–16 MPa fire-resistant fluid) [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi pengukuran putaran (rpm); voting sensor 2oo3 (two-out-of-three); tekanan fluida kontrol EH (MPa); waktu tanggap aktuator (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan arsitektur EHG: sensor kecepatan pickup (3×) → modul voting/seleksi sinyal → kontroler PID (mode Speed, Load, Pressure) → penguat arus (mA) → servo valve → silinder hidrolik katup uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 3 sensor pickup pada roda bergigi 60 gigi di poros 3.000 rpm, frekuensi pulsa nominal adalah 60 × (3.000 / 60) = 3.000 Hz. Jika satu sensor putus dan membaca 0 rpm, logika 2oo3 mengabaikan sinyal rusak tersebut sehingga turbin tidak trip palsu. Latihan: hitung frekuensi pulsa jika roda bergigi 60 gigi berputar pada kondisi trip 3.300 rpm (3.300 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penulisan kode PLC/DCS atau arsitektur keamanan siber jaringan kontrol.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan sistem fluida hidrolik kontrol (Bab 15) dan logika trip elektronik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji kalibrasi periodik umpan balik posisi katup (LVDT) sehingga terjadi osilasi pembukaan katup kontrol.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian Tekanan Masuk (Initial Pressure Control) dan Ekstraksi Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Membahas mode kendali governor yang tidak lagi hanya mengejar putaran, melainkan juga menjaga tekanan header uap proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mode speed control, load control, back-pressure control, dan coordinated extraction control.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin penggerak back-pressure atau ekstraksi–kondensasi industri, governor dapat mengunci bukaan katup agar tekanan uap masuk (initial pressure) atau tekanan exhaust/ekstraksi (back-pressure) tetap konstan, sementara jaringan listrik menyerap fluktuasi daya yang dihasilkan. Pada turbin ekstraksi–kondensasi, matriks decoupling pada DEH memastikan perubahan kebutuhan uap proses tidak mengganggu daya poros generator secara liar dan sebaliknya [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setpoint tekanan p_sp (MPa); deviasi tekanan e_p = p_sp - p_act (kPa); batas minimum aliran pendinginan LP (minimum cooling steam flow).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan prioritas kendali pabrik (uap proses vs daya listrik). Pastikan batas minimum aliran pendinginan ke seksi belakang LP tetap dijaga (biasanya melalui stopper minimum katup LP) guna mencegah windage heating.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu turbin ekstraksi–kondensasi menyuplai uap proses 0,6 MPa konstan. Ketika pabrik menuntut tambahan uap proses 10 kg/s, kontroler DEH secara simultan membuka katup HP lebih lebar dan sedikit menutup katup LP agar daya listrik generator tetap stabil tanpa lonjakan frekuensi. Latihan: sebutkan risiko jika katup LP ditutup 100% penuh sementara rotor terus berputar pada 3.000 rpm (panas gesekan windage di baris sudu akhir LP).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi ekonomis tarif listrik ekspor–impor pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fitur ekstraksi Bab 10 dengan operasional turbin industri Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan batas minimum aliran uap pendingin LP sehingga suhu casing exhaust LP melonjak di atas batas izin.</p>
  </details>
  <details>
  <summary><h3>E. Load Rejection (Pelepasan Beban Mendadak) dan Pembatas Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis transien kritis ketika pemutus tenaga listrik terbuka mendadak pada beban 100% dan peran kontroler dalam menahan overspeed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju percepatan awal rotor saat pelepasan beban penuh dari momen inersia polar dan daya poros.</p>
  <h4>Poin bahasan</h4>
  <p>Saat pemutus generator terbuka pada beban penuh, torsi beban turun ke nol seketika sedangkan torsi uap masih mendorong poros (termasuk uap yang terjebak di dalam pipa dan ruang roda). Laju percepatan sudut α = T_shaft / J = P_shaft / (J × ω). Oleh karena itu, governor modern dilengkapi logika acceleration limiter dan power-load unbalance (PLU) yang memerintahkan penutupan cepat (fast valving) pada katup kontrol dan katup intercept (IP) sebelum putaran melampaui trip overspeed [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen inersia polar gabungan turbin+generator J (kg·m^2); konstanta inersia H = 0,5 J ω^2 / S_rated (detik); laju percepatan dN/dt (rpm/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung percepatan sudut awal: dω/dt = P_rated / (J × ω_0), lalu ubah ke dN/dt = (60 / 2π) × dω/dt. Cek waktu yang tersedia sebelum mencapai batas trip (misalnya 110% N_rated) untuk memastikan spesifikasi waktu tutup katup memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit turbin–generator 100 MW berputar pada 3.000 rpm (ω_0 = 314,16 rad/s) dengan momen inersia gabungan J = 12.000 kg·m^2. Saat pelepasan beban penuh mendadak, percepatan sudut awal dω/dt = 100×10^6 / (12.000 × 314,16) ≈ 26,53 rad/s^2, setara dN/dt ≈ 253,3 rpm/s (8,44%/detik). Waktu hingga mencapai 110% (3.300 rpm) bila katup gagal menutup hanyalah 300 / 253,3 ≈ 1,18 detik! Latihan: hitung waktu tersebut jika daya 150 MW pada inersia J sama (≈ 0,79 detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan dinamika non-linier volume uap terperangkap di pipa reheat secara simulasi waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi kuantitatif langsung bagi sistem proteksi overspeed mekanis dan elektronik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penutupan katup utama sudah cukup pada turbin reheat tanpa menutup katup intercept (IV) yang menahan energi uap dari pemanas ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kondensasi di Sisi Exhaust, Garis Wilson, dan Ketahanan Erosi Uap Basah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fisika pembentukan uap basah di tingkat tekanan rendah, fenomena kondensasi tak setimbang (garis Wilson), drainase mekanis, dan strategi perlindungan erosi tetes air pada sudu akhir.</p>
  <details>
  <summary><h3>A. Kondensasi Tak Setimbang, Supersaturasi, dan Garis Wilson</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tetes air pertama tidak terbentuk tepat saat uap memotong kurva jenuh (x = 1,0), melainkan tertunda hingga kondisi supersaturasi terlampaui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan ekspansi setimbang vs supersaturasi serta posisi garis Wilson di diagram h–s.</p>
  <h4>Poin bahasan</h4>
  <p>Uap melintasi baris sudu LP sangat cepat (skala milidetik) sehingga tidak memiliki cukup waktu untuk mengalami nukleasi setimbang tepat di garis uap jenuh (x = 1,0). Uap mengalami pendinginan lewat jenuh (supercooling/supersaturation) hingga mencapai kira-kira 3–5% kelembapan teoretis (setara ΔT_sub ≈ 25–40 °C), baru kemudian mengalami nukleasi cepat membentuk kabut tetes air sangat halus (submikron) di zona yang disebut garis Wilson (Wilson line). Titik ini penting karena memicu lonjakan rugi termodinamika dan awal risiko korosi-lelah [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat pendinginan lewat jenuh ΔT_sub = T_sat(p) - T_vapor (°C); rasio tekanan supersaturasi S = p / p_sat(T_vapor); kualitas uap setimbang x_eq.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi lokasi tingkat tempat garis ekspansi menembus x = 0,96–0,95; tandai tingkat tersebut sebagai transition zone / phase-transition zone (PTZ) untuk perhatian khusus pemilihan material dan pemantauan kimia uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tekanan lokal 0,15 MPa (T_sat ≈ 111,4 °C), uap yang mengalami supercooling 30 °C memiliki suhu aktual uap 81,4 °C sesaat sebelum meledak membentuk jutaan tetes halus sepanjang beberapa milimeter jalur aliran. Latihan: sebutkan dua kerugian langsung akibat nukleasi mendadak di garis Wilson (rugi termodinamika pemanasan ulang laten dan pergeseran sifat korosif tetes pertama).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan fisika laju nukleasi homogen klasik secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi aturan Baumann pada Bab 9 menuju mitigasi erosi di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kondensasi selalu dimulai dalam keseimbangan murni tepat pada x = 1,00 dan mengabaikan zona transisi PTZ.</p>
  </details>
  <details>
  <summary><h3>B. Dinamika Tetes Air Sekunder dan Batas Kelembapan Exhaust</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kabut tetes primer halus dari tetes sekunder berukuran besar yang menyebabkan kerusakan erosi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas umum kualitas uap keluar kondensor (x ≥ 0,88–0,90) dan mekanisme tumbukan tetes sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Tetes air primer hasil nukleasi sangat kecil (di bawah 1 μm) sehingga masih mengikuti arus uap dengan baik. Namun sebagian tetes menempel pada permukaan stator diam, berkumpul menjadi film air tipis, lalu tersobek oleh uap berkecepatan tinggi di tepi belakang stator membentuk tetes sekunder besar (20–500 μm). Tetes lambat ini ditabrak oleh tepi depan sudu jalan berkecepatan tinggi sehingga menimbulkan erosi parah. Secara praktis, pabrikan membatasi kadar kelembapan exhaust maksimum pada 10–12% (kualitas x ≥ 0,88–0,90) [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter tetes sekunder d_drop (μm); kadar air y = 1 - x (%, batas lazim ≤ 10–12%); kecepatan relatif tumbukan v_imp (m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kualitas uap di titik akhir ekspansi pada diagram h–s. Jika y melebihi 12%, evaluasi penambahan pemanasan ulang (reheat), penurunan tekanan masuk tanpa reheat, atau pemasangan pemisah kelembapan (moisture separator).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika titik exhaust turbin kondensasi non-reheat berada pada kualitas x = 0,85 (y = 15% air), nilainya melampaui ambang aman 12% sehingga sangat berisiko mengalami erosi cepat dan kehilangan daya besar (Baumann loss ≈ 15%). Latihan: tentukan batas bawah kualitas uap yang aman untuk operasi kontinu (x ≥ 0,88).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan lintasan balistik tetes air tiga dimensi di celah stator–rotor.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan perlindungan tepi depan sudu LP pada Bab 8 dan pemilihan turbin reheat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kadar air 10% memiliki ukuran tetes seragam dan sama berbahayanya; hanya tetes sekunder besar dari trailing edge stator yang dominan mengikis sudu.</p>
  </details>
  <details>
  <summary><h3>C. Metode Drainase Internal (Moisture Removal) dan Hollow Stator Blades</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fitur mekanis pada casing dan sudu diam LP untuk membuang film air sebelum sempat mengikis baris sudu jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan alur drainase dinding casing, suction slot pada stator berongga, dan pemanasan tepi belakang.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk menekan pembentukan tetes sekunder, turbin LP modern menerapkan tiga teknik mekanis: (1) alur penangkap air melingkar di dinding luar casing yang membuang tetes terlempar akibat gaya sentrifugal menuju kondensor melalui orifice drainase, (2) sudu diam berongga (hollow diaphragm/stator blades) dengan celah hisap (suction slots) yang terhubung ke tekanan kondensor rendah untuk menyedot film air langsung dari permukaan sudu, dan (3) saluran uap panas dalam stator untuk menguapkan kembali film air [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas pemisahan kelembapan η_sep (%); jumlah air yang dibuang m_drain (kg/s); beda tekanan penghisapan Δp_slot (kPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan jalur drainase dari sisi bertekanan lebih tinggi (baris pra-akhir) ke kondensor. Pastikan ukuran orifice cukup membatasi kehilangan uap hidup ikut terbuang (steam bypass loss).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah tingkat LP membawa 8 kg/s air cair dan sistem alur casing + hollow stator berhasil membuang 25% di antaranya, maka 2,0 kg/s air keluar ke drainase sehingga kadar kelembapan masuk ke baris terakhir berkurang signifikan. Latihan: sebutkan mengapa gaya sentrifugal membantu pemisahan air lebih efektif di dekat ujung sudu (massa jenis air ratusan hingga ribuan kali lebih rapat daripada uap LP).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang separator kelembapan siklon eksternal raksasa (MSR) khas PLTN.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang umur pakai perlindungan ujung sudu di Subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan saluran drainase casing tersumbat oleh kerak oksida besi sehingga air terkumpul kembali dan langsung terhisap masuk ke baris akhir.</p>
  </details>
  <details>
  <summary><h3>D. Pelapisan Tepi Depan Sudu Akhir (Stellite Shields &amp; Hardening)</h3></summary>
  <p><strong>Catatan:</strong> Membahas strategi metalurgi untuk menahan tumbukan tetes air berkecepatan ratusan meter per detik pada sudu LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keunggulan dan batas metode perisai Stellite brazing, laser cladding, dan pengerasan induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Karena kecepatan ujung sudu akhir LP mencapai 450–600 m/s, perlindungan lokal wajib dipasang pada 25–40% bagian terluar tepi depan (leading edge) airfoil. Metode tradisional mematri pelat tipis paduan kobalt-krom (Stellite 6B). Teknologi modern menggunakan laser cladding atau pengerasan induksi/flame hardening langsung pada baja 12% Cr untuk menghindari retak batas brazing dan pelepasan perisai [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan ujung sudu u_tip (m/s); panjang segmen perlindungan (% tinggi sudu dari tip); kekerasan permukaan (HV/HRC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi visual dan NDT (dye penetrant) tepi depan dilakukan setiap overhaul besar untuk mendeteksi pengikisan (pitting), retak batas las/brazing, atau terlepasnya perisai yang dapat mengganggu keseimbangan rotor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sudu LP panjang 950 mm pada D_hub = 1,40 m (D_tip = 3,30 m) berputar 3.000 rpm memiliki kecepatan ujung u_tip = π × 3,30 × 3.000 / 60 ≈ 518,4 m/s (melampaui kecepatan suara di udara!). Latihan: hitung u_tip jika panjang sudu diperpanjang menjadi 1.050 mm (D_tip = 3,50 m; u_tip ≈ 549,8 m/s — menuntut perisai premium atau bahan titanium).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rincian parameter daya laser atau komposisi kimia serbuk cladding.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain material sudu Bab 8 dengan jadwal pemeliharaan turbin LP.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan retak mikro pada sambungan brazing Stellite yang saat berputar dapat melepas kepingan logam dan memicu kerusakan berantai.</p>
  </details>
  <details>
  <summary><h3>E. Erosi Balik (Reverse-Flow Erosion) saat Operasi Beban Rendah / Aliran Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena pusaran resirkulasi di baris akhir LP ketika aliran massa uap turun sangat rendah dan cara meredamnya dengan water spray exhaust.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penyebab erosi tepi belakang (trailing edge) serta fungsi penyemprot air kondensor (attemperator spray).</p>
  <h4>Poin bahasan</h4>
  <p>Pada beban sangat rendah (aliran volumetrik rendah), sudu akhir LP yang panjang berhenti menghasilkan kerja dan justru bertindak seperti kipas yang memutar uap di dalam exhaust hood (windage &amp; recirculation). Pusaran panas ini menaikkan suhu tepi belakang sudu dan memicu erosi pada trailing edge bila uap basah terseret balik. Turbin kondensasi dilengkapi sistem exhaust hood water spray otomatis yang menyemprotkan air demin saat suhu exhaust melampaui setpoint (lazim 70–85 °C) [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu exhaust batas alarm/spray T_ex,max (°C); aliran volumetrik minimum relatif Q_min / Q_rated.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa katup solenoid spray otomatis aktif berdasarkan sensor suhu ruang exhaust (bukan hanya alarm manual). Pastikan kualitas air spray adalah air kondensat demineralisasi bebas padatan terlarut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat turbin beroperasi tanpa beban (full speed no load) terlalu lama sebelum sinkronisasi, suhu exhaust hood dapat melompat dari 45 °C menjadi di atas 100 °C dalam beberapa menit jika spray air mati dan tekanan vakum memburuk. Latihan: sebutkan dua bahaya jika air spray tidak terkabutkan baik (erosi tetes air pada trailing edge dan distorsi casing akibat pendinginan tidak merata).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pengendalian vakum ejector/pompa vakum eksternal secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perhatian operasional penting pada prosedur start-up di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap erosi pada sudu LP hanya dapat terjadi di sisi tepi depan akibat beban penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Turbin Kondensasi, Back-Pressure, dan Ekstraksi–Kondensasi Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara operasional ketiga arsitektur aplikasi utama mesin turbin uap berdasarkan kebutuhan beban listrik dan uap proses industri.</p>
  <details>
  <summary><h3>A. Turbin Kondensasi Murni: Operasi Vakum dan Sensitivitas Exhaust</h3></summary>
  <p><strong>Catatan:</strong> Membahas keunggulan efisiensi mekanis turbin kondensasi akibat rasio ekspansi tinggi beserta ketergantungannya pada vakum kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan perubahan daya poros ketika tekanan vakum kondensor memburuk.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin kondensasi membuang uap pada tekanan vakum (lazim 5–15 kPa abs) sehingga memanfaatkan penurunan entalpi maksimum per kilogram uap untuk menghasilkan daya poros murni. Karena densitas uap keluar sangat kecil, ukuran silinder LP dan kondensor besar. Kenaikan tekanan exhaust sebesar beberapa kilopascal (misalnya karena air pendingin hangat atau fouling tabung kondensor) langsung memangkas penurunan entalpi tersedia dan menurunkan daya output [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kondensor p_c (kPa abs); perubahan entalpi tersedia Δh_avail (kJ/kg); suhu jenuh exhaust T_sat(p_c) (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sensitivitas vakum: bandingkan kurva koreksi tekanan balik pabrikan (exhaust pressure correction curve) terhadap kondisi desain nominal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin kondensasi 100 MW didesain pada p_c = 8 kPa abs (T_sat ≈ 41,5 °C). Jika fouling menaikkan p_c ke 14 kPa abs (T_sat ≈ 52,6 °C), entalpi isentropik berkurang sekitar 35–45 kJ/kg, memangkas daya sekitar 3–4 MW pada laju uap sama. Latihan: sebutkan dampak sebaliknya jika p_c turun terlalu rendah hingga melewati batas choked exhaust (daya berhenti naik dan leaving loss melonjak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang kondensor permukaan atau menara pendingin (cakupan terpisah di sistem utilitas pembangkit).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan leaving loss (Bab 9) dan batas kebasahan (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tekanan kondensor selalu identik dengan tekanan atmosfer lokal tanpa membedakan pembacaan vakum gauge terhadap tekanan absolut.</p>
  </details>
  <details>
  <summary><h3>B. Turbin Back-Pressure: Karakteristik Daya Terikat Beban Uap Proses</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengoperasian turbin tanpa kondensor yang seluruh uap keluarnya langsung dikirim ke jaringan pemanas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya poros turbin back-pressure dari kebutuhan uap proses dan kondisi tekanan masuk–keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin back-pressure, tidak ada energi panas laten yang dibuang ke air pendingin; seluruh uap exhaust dimanfaatkan sebagai panas proses (kogenerasi). Mesinnya jauh lebih kompak dan murah karena tanpa silinder LP raksasa maupun kondensor. Kelemahannya adalah daya listrik yang dihasilkan terikat kaku (rigid) pada kebutuhan aliran uap proses pabrik [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran uap proses m_proc (kg/s); penurunan entalpi Δh_bp (kJ/kg); efisiensi internal η_i; daya mekanis P = m_proc × η_m × η_i × Δh_s (kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kebutuhan uap proses terlebih dahulu (m_proc), lalu peroleh daya poros yang tersedia dari P = m_proc × Δh_act × η_m. Jika pabrik butuh daya lebih besar dari keluaran turbin back-pressure, kekurangannya harus dibeli dari jaringan luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik kertas membutuhkan 25 kg/s uap proses jenuh sedikit superheat pada 0,45 MPa abs. Turbin back-pressure menerima uap 4,5 MPa abs / 440 °C dengan Δh_s = 460 kJ/kg, η_i = 0,80, dan η_m = 0,98. Daya poros yang dibangkitkan P = 25 × 0,98 × 0,80 × 460 = 9.016 kW ≈ 9,02 MW. Latihan: hitung daya bila pabrik memangkas uap proses menjadi 15 kg/s (≈ 5,41 MW).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kelayakan finansial atau tarif kogenerasi pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap turbin ekstraksi–kondensasi pada Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa turbin back-pressure membangkitkan daya listrik tetap saat pabrik tidak memakai uap proses tanpa menyediakan pipa bypass/dump uap.</p>
  </details>
  <details>
  <summary><h3>C. Turbin Ekstraksi–Kondensasi dan Diagram Operasi Beban</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan fleksibilitas ekstraksi uap proses dengan ujung kondensasi sehingga daya listrik dan uap proses dapat diatur secara independen dalam jendela operasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca batas diagram operasi (power vs extraction steam) turbin ekstraksi–kondensasi.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin ekstraksi–kondensasi memiliki katup kontrol ganda: katup HP di masuk utama dan katup LP setelah port ekstraksi. Dengan mengatur kedua katup tersebut secara terkoordinasi, turbin mampu mempertahankan daya listrik konstan meskipun permintaan uap proses berubah tajam, atau sebaliknya. Batas operasinya digambarkan dalam bidang poligon (power vs extraction flow) yang dibatasi oleh aliran HP maksimum, daya generator maksimum, dan aliran pendingin minimum LP [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran HP m_HP (kg/s); aliran ekstraksi m_ext (kg/s); aliran LP minimum m_LP,min (kg/s); keseimbangan massa m_HP = m_ext + m_LP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar/periksa 4 garis batas poligon operasi: (1) m_HP = m_HP,max, (2) P = P_gen,max, (3) m_ext = 0 (mode kondensasi penuh), dan (4) m_LP = m_LP,min (menjaga pendinginan sudu akhir LP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah unit ekstraksi–kondensasi memiliki batas m_HP,max = 60 kg/s dan m_LP,min = 6 kg/s. Oleh karena itu laju ekstraksi uap proses maksimum yang boleh diambil secara kontinu tidak boleh melampaui 60 - 6 = 54 kg/s. Latihan: jika ekstraksi saat ini 30 kg/s dan aliran HP 50 kg/s, berapa aliran yang melewati seksi LP ke kondensor (20 kg/s)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi pemrograman matriks decoupling elektronik secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan bahasan ekstraksi Bab 10 dan kontrol tekanan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ekstraksi–kondensasi mampu menyalurkan 100% uap masuk ke port ekstraksi dengan aliran LP tepat nol tanpa merusak seksi belakang.</p>
  </details>
  <details>
  <summary><h3>D. Topologi Pipa, Katup Relief Exhaust, dan Proteksi Tekanan Berlebih Casing LP</h3></summary>
  <p><strong>Catatan:</strong> Membahas perangkat pengaman tekanan lebih (rupture disc / atmospheric relief valve) yang melindungi casing LP dan kondensor berdinding tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi rupture disc pada casing exhaust LP serta syarat penyaluran pipa buang daruratnya.</p>
  <h4>Poin bahasan</h4>
  <p>Casing LP turbin kondensasi tidak didesain menahan tekanan uap tinggi seperti HP; umumnya tekanan desain positifnya hanya sekitar 30–100 kPa gauge (0,3–1,0 barg). Jika air pendingin kondensor mati total atau pipa vakum gagal saat uap masih masuk, tekanan exhaust dapat melonjak dan meledakkan casing. Karena itu dipasang rupture disc (pelat pecah) atau atmospheric relief valve di leher exhaust LP yang disetel pecah di sekitar 20–50 kPa gauge [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan desain positif casing LP p_des,pos (kPa gauge); tekanan pecah rupture disc p_burst (kPa gauge); luas ventilasi relief A_rel (m^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa jalur keluar dari rupture disc atau relief valve mengarah aman menjauhi area lalu lintas personel dan tidak dapat terisolasi oleh katup blok manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan desain casing LP adalah 50 kPa gauge dan tekanan operasi normal -92 kPa gauge (8 kPa abs), rupture disc umumnya dipasang pada tekanan pecah 25–35 kPa gauge agar memberi margin di atas kondisi alarm trip tekanan tinggi (misalnya -70 kPa gauge). Latihan: sebutkan mengapa sakelar trip vakum rendah (low vacuum trip) wajib tetap dipasang sebagai lapis proteksi sebelum rupture disc pecah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang kekuatan struktur baut penahan rupture disc.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas mekanis casing LP (Bab 3) dengan lapis keselamatan operasi (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang katup penutup manual di bawah rupture disc atau membiarkan permukaan disc terlapisi kerak keras yang menaikkan titik pecahnya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Komprehensif dan Panduan Pemilihan Konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kriteria rekayasa untuk memilih antara kondensasi murni, back-pressure, atau ekstraksi–kondensasi pada proyek industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pilihan konfigurasi turbin berdasarkan profil beban listrik dan uap proses tahunan.</p>
  <h4>Poin bahasan</h4>
  <p>Kondensasi murni cocok untuk pembangkit listrik murni tanpa kebutuhan uap panas eksternal. Back-pressure optimal untuk pabrik yang selalu membutuhkan aliran uap proses stabil sepanjang tahun dengan biaya investasi rendah. Ekstraksi–kondensasi paling fleksibel bagi fasilitas yang beban uap prosesnya berubah-ubah musiman atau harian namun menuntut pasokan daya independen [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio daya terhadap panas (power-to-heat ratio); faktor pemanfaatan bahan bakar (fuel utilization factor); rasio beban uap min/maks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks keputusan empat faktor: (1) variabilitas aliran uap proses, (2) keharusan pembangkitan daya independen, (3) ketersediaan air pendingin kondensor, dan (4) batas investasi serta ruang instalasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kilang minyak yang membutuhkan uap proses fluktuatif antara 15 hingga 45 kg/s tetapi harus menjaga pembangkit listrik internal 25 MW stabil memilih unit ekstraksi–kondensasi daripada back-pressure. Latihan: sebutkan satu keunggulan turbin back-pressure jika pabrik tidak memiliki pasokan air pendingin besar (tidak memerlukan kondensor dan menara pendingin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan evaluasi NPV finansial atau harga energi pasar lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan bahasan jenis turbin sebelum memasuki sistem pendukung mekanis utama di Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih turbin kondensasi murni untuk pabrik pemanas proses lalu tetap membakar bahan bakar tambahan untuk membuat uap tekanan rendah secara terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sistem Pelumasan Bantalan, Jacking Oil, dan Fluida Kontrol Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sistem oli turbin yang menjaga keselamatan mekanis rotor berputar ribuan rpm: bantalan jurnal hidrodinamik, thrust bearing, jacking oil, pendingin dan filtrasi, serta fluida kontrol tahan api.</p>
  <details>
  <summary><h3>A. Bantalan Jurnal Hidrodinamik (Tilting-Pad vs Elliptical) dan Lapisan Oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan film oli hidrodinamik pemisah poros dari logam bantalan dan pencegahan instabilitas oil whirl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan bantalan tilting-pad dibanding bantalan silinder biasa pada turbin putaran tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Selama operasi normal, putaran poros membentuk baji tekanan hidrodinamik yang mengangkat poros beberapa puluh mikrometer di atas permukaan babbitt bantalan. Pada turbin berputar tinggi dengan beban ringan, bantalan silinder biasa rentan terhadap instabilitas oil whirl/oil whip (osilasi diri mendekati 0,42–0,48×N). Karena itu turbin modern memakai bantalan lemon-bore/elliptical atau tilting-pad (sepatu goyang) yang memutus gaya silang (cross-coupled stiffness) penumbuh instabilitas [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah diametral bantalan c_d (mm, tipikal 0,0015–0,0020 × D_journal); ketebalan film minimum h_min (μm); suhu logam babbitt T_babbitt (°C, alarm ~95–105 °C, trip ~110–115 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan verifikasi desain: (1) pastikan tekanan beban statis sesuai kapasitas bantalan, (2) pantau suhu tiap pad terloaded (bukan hanya suhu oli keluar), dan (3) periksa rasio celah terhadap diameter jurnal saat overhaul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah poros turbin berdiameter jurnal D = 250 mm menggunakan rasio celah diametral desain 0,0018. Celah diametral nominalnya adalah c_d = 0,0018 × 250 = 0,45 mm (celah radial ≈ 0,225 mm). Latihan: hitung rentang celah diametral nominal untuk D = 300 mm pada rasio 0,0015–0,0020 (0,45–0,60 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan pelumasan Reynolds dua dimensi secara analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kestabilan dinamika rotor dan pengawasan vibrasi di Bab 17 dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau suhu drainase oli keluar sambil mengabaikan lonjakan suhu lokal pada termokopel logam pad babbitt yang menandakan kerusakan film oli.</p>
  </details>
  <details>
  <summary><h3>B. Bantalan Aksial (Thrust Bearing) dan Penyerapan Gaya Sisa</h3></summary>
  <p><strong>Catatan:</strong> Membahas konstruksi bantalan sepatu miring (Kingsbury / tilting-pad thrust) ganda untuk menahan gaya aksial aktif dan gaya balik transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan active side dan inactive side pada thrust bearing serta alasan pemantauan perpindahan aksial poros.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin selalu dilengkapi thrust bearing dua sisi: active side menahan gaya dorong uap normal ke arah exhaust, sedangkan inactive side menahan dorong balik sementara saat start-up atau load rejection. Pada sistem tilting-pad, sepatu-sepatu baja berlapis babbitt ditumpu tuas perata (leveling plates) agar beban terbagi merata walaupun poros sedikit melentur. Pengawasan posisi aksial poros (axial displacement) dengan probe eddy-current mencegah gesekan fatal sudu-ke-casing [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kontak desain pad p_th (MPa, tipikal 1,5–2,5 MPa kontinu); batas perpindahan aksial alarm/trip (±0,5 hingga ±1,0 mm); laju aliran oli bantalan Q_th (L/min).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesesuaian float (total end-play aksial, lazim 0,30–0,50 mm) saat pemasangan. Pastikan batas alarm dan trip axial displacement lebih ketat daripada jarak celah aksial minimum di dalam casing (HP/IP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu thrust bearing dengan luas total aktif 0,040 m^2 menahan gaya sisa 72 kN. Tekanan pad rata-rata adalah p_th = 72 / 40 = 1,80 MPa — masih aman dalam rentang kontinu. Latihan: hitung tekanan pad bila pipa penyeimbang tersumbat dan gaya melonjak menjadi 140 kN (3,50 MPa — berisiko melelehkan babbitt!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi hidrodinamik tebal film baji pada sudut kemiringan pad.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan balance piston Bab 7 dan titik jangkar rotor Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan suhu bantalan aktif dan tidak aktif tanpa menaruh sensor suhu langsung di pad aktif berbeban tertinggi.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Jacking Oil untuk Start-Up dan Turning Gear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran pompa oli bertekanan sangat tinggi yang mengangkat poros berat secara hidrostatik pada putaran nol hingga rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan jacking oil wajib menyala dan tekanan operasi tipikalnya dibanding pelumasan normal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada putaran nol atau saat poros hanya berputar lambat memakai turning gear (1–5 rpm), baji hidrodinamik belum terbentuk sehingga kontak logam-ke-logam terjadi dan merusak babbitt. Sistem jacking oil menyuntikkan oli pelumas bertekanan tinggi (lazim 8–16 MPa) melalui alur di dasar bantalan jurnal berat untuk mengangkat poros secara hidrostatik beberapa puluh mikrometer. Pompa otomatis mati ketika putaran melampaui ambang pembentukan film hidrodinamik (biasanya 300–600 rpm) [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan jacking oil p_jack (MPa); tinggi angkat poros (lift, μm); ambang putaran mati otomatis N_cutout (rpm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan interlocking aktif: turning gear dilarang berputar sebelum tekanan jacking oil terverifikasi tercapai. Pada saat shut-down/coast-down, jacking oil wajib otomatis menyala kembali begitu putaran turun melewati ambang N_cutin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengangkat rotor LP bermassa 40 ton (gaya berat ≈ 392 kN) pada dua bantalan (196 kN per bantalan) dengan luas proyeksi kantong oli efektif 0,020 m^2 per bantalan, tekanan statis minimum teoritis adalah p = 196 / 20 = 9,8 MPa (ditambah rugi saluran menjadi ~11–12 MPa). Latihan: sebutkan gejala bila satu jalur jacking oil tersumbat (torsi start turning gear melonjak dan babbitt cepat tergores).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail dimensi katup cek tekanan tinggi per bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan prosedur turning gear pada Bab 3 dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan jacking oil saat turbin masih dalam kondisi coast-down lambat sebelum berhenti total.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Tangki Oli, Pompa Redundan, Pendinginan, dan Filtrasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sirkulasi tertutup sistem pelumasan utama termasuk keharusan pompa darurat DC saat listrik padam total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga lapis redundansi pompa oli (main, auxiliary AC, emergency DC) dan batas kebersihan oli.</p>
  <h4>Poin bahasan</h4>
  <p>Menurut API 612:2020 [S3] dan IEC 60045-1:2020 [S4], suplai oli tidak boleh terputus sedetik pun selama poros masih berputar. Konfigurasi standar mencakup pompa utama (digerakkan poros atau AC), pompa bantu (AC auxiliary) yang otomatis menyala bila tekanan header turun, dan pompa darurat (DC emergency) bertenaga baterai yang melindungi rotor saat blackout listrik total selama coast-down. Sistem juga memakai duplex cooler, duplex filter (10–25 μm), dan vapor extractor pada tangki oli [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tahan tangki oli (residence time, lazim ≥ 5–8 menit kapasitas aliran penuh); peringkat filtrasi β_x (mikron); kode kebersihan ISO 4406 (misalnya 16/14/11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa skenario kegagalan tunggal: uji auto-start pompa bantu AC dan DC secara rutin sebelum start-up turbin. Jaga suhu oli masuk bantalan stabil pada 40–45 °C melalui kontrol air pendingin cooler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pelumasan berkapasitas aliran total 1.200 L/min memerlukan volume tangki oli kerja minimum (retention time 6 menit) sebesar V = 1.200 × 6 = 7.200 L (7,2 m^3) untuk memastikan pelepasan gelembung udara (deaeration) dan pengendapan air. Latihan: hitung waktu tahan bila volume tangki hanya 4.800 L (4 menit — berisiko foaming dan udara terbawa ke bantalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian laboratorium viskositas dan oksidasi oli (RPVOT) secara kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan keselamatan operasional darurat pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu cooler/filter tunggal tanpa jalur paralel duplex sehingga tidak dapat dibersihkan saat turbin sedang beroperasi kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Fluida Kontrol Elektro-Hidrolik Tahan Api (FRF / Phosphate Ester)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan pemisahan sistem fluida kontrol aktuator bertekanan tinggi dari oli pelumas mineral biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan bahaya kebakaran oli mineral terhadap keunggulan fluida fosfat ester tahan api pada aktuator katup uap panas.</p>
  <h4>Poin bahasan</h4>
  <p>Katup uap utama dan katup kontrol bekerja tepat di sebelah pipa uap bersuhu 500–540 °C. Kebocoran semprotan oli mineral biasa pada tekanan 10–16 MPa akan langsung terbakar hebat (suhu nyala otomatis ~330–360 °C). Oleh sebab itu, turbin besar memisahkan sistem fluida kontrol elektro-hidrolik (EH fluid) dengan memakai fluida sintetis tahan api (fire-resistant fluid, fosfat ester) bertekanan tinggi (lazim 11–16 MPa) lengkap dengan sistem penjaga asam/kelembapan khusus (Fuller's earth / ion exchange resin) [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kerja sistem EH (MPa); suhu nyala otomatis (auto-ignition temperature &gt; 550 °C untuk fosfat ester); ambang keasaman TAN (mg KOH/g).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga kebersihan sangat ketat pada sistem EH (ISO 4406 lebih ketat dari pelumasan, lazim 14/12/9 atau lebih baik) karena celah spool servo valve hanya beberapa mikrometer. Gunakan material seal khusus kompatibel (Viton/PTFE), bukan karet nitril biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seseorang secara keliru mencampurkan karet nitril (NBR) sebagai O-ring pada sistem fosfat ester, seal akan mengembang cepat dan bocor. Begitu pula kebocoran kecil 15 MPa di dekat pipa 540 °C dapat tetap aman dari penyalaan cepat bila memakai fosfat ester dibandingkan oli mineral. Latihan: sebutkan mengapa resin penukar ion dipasang terus-menerus pada bypass sistem EH (menjaga tingkat keasaman dan mencegah hidrolisis akibat air).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengolahan limbah fluida fosfat ester bekas.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keandalan servo valve governor EHG di Bab 12 dan sistem trip hidrolik di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap oli pelumas mineral dan fluida tahan api EH dapat dicampur atau memakai komponen seal yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sistem Perapat Poros (Gland Sealing), Labirin, dan Manajemen Uap Bocor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mencegah uap bertekanan tinggi bocor keluar di sisi depan (HP) sekaligus mencegah udara luar terhisap masuk ke dalam ruang vakum di sisi belakang (LP).</p>
  <details>
  <summary><h3>A. Prinsip Labirin Seal dan Persamaan Kebocoran (Martin / Stodola)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rangkaian gigi tipis yang saling berdekatan mencekik uap berulang kali untuk menekan laju kebocoran secara non-kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran laju kebocoran uap melewati seal labirin dengan persamaan aliran disederhanakan.</p>
  <h4>Poin bahasan</h4>
  <p>Seal labirin (labyrinth packing) menciptakan serangkaian ruang sempit diikuti ruang ekspansi. Energi kinetik yang terbentuk di tiap celah gigi berubah menjadi panas turbulen di ruang ekspansi berikutnya sehingga aliran bocor turun sebanding dengan 1/√z (jumlah gigi). Desain step-labyrinth atau hi-lo teeth lebih efektif dibanding gigi lurus (straight-through) karena mematahkan pancaran carry-over jet [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah gigi labirin z; luas celah aliran A_c = π D_s δ_r (m^2); tekanan hulu p_1 dan hilir p_2 (MPa); volume spesifik hulu v_1 (m^3/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan persamaan Martin untuk taksiran awal: m_leak ≈ A_c × √[(p_1^2 - p_2^2) / (p_1 v_1 × (z + ln(p_1/p_2)))]. Verifikasi bahwa p_1 dan p_2 dalam satuan konsisten (Pa) agar satuan kg/s tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah seal labirin memiliki D_s = 0,28 m, celah radial δ_r = 0,40 mm (A_c ≈ 3,52 × 10^-4 m^2), z = 16 gigi, p_1 = 0,6 MPa (6×10^5 Pa), p_2 = 0,1 MPa (1×10^5 Pa), dan v_1 = 0,40 m^3/kg. Maka suku dalam akar = (36 - 1)×10^10 / (2,4×10^5 × (16 + 1,79)) ≈ 8,20×10^4, akar ≈ 286,4, sehingga m_leak ≈ 0,101 kg/s. Latihan: hitung perubahan kebocoran jika jumlah gigi ditingkatkan dari 16 ke 32 (turun sekitar 28–30%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan faktor koreksi carry-over spesifik untuk profil gigi miring pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan seal diafragma (Bab 6) dan gland system lengkap (Subbab 16.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menambah jumlah gigi dari 10 ke 20 akan memotong kebocoran tepat separuh; penurunannya mengikuti akar kuadrat (≈ 29%).</p>
  </details>
  <details>
  <summary><h3>B. Self-Sealing Gland System: Perapat Sisi HP vs Sisi Vakum LP</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana uap bocor dari sisi HP dialihkan melalui header uap perapat (gland steam header) untuk menyegel sisi LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri arah aliran uap di dalam kotak gland HP dan gland LP pada kondisi start-up vs beban penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Saat turbin beroperasi penuh, tekanan di sisi dalam gland HP sangat tinggi sehingga uap bocor keluar melalui bertahap kamar labirin. Uap bocor dari kamar antara dialirkan ke gland steam header (lazim dijaga 103–120 kPa abs atau ~3–20 kPa gauge) lalu disuplai ke sisi gland LP untuk mencegah udara luar masuk ke vakum kondensor (self-sealing). Sebaliknya saat start-up awal atau beban sangat rendah, header disuplai uap bantu (auxiliary pegging steam) lewat katup pengatur tekanan otomatis [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan header gland steam p_gsh (kPa gauge, tipikal +10–30 kPa g); suhu uap gland LP T_gsh (°C, tidak terlalu panas agar poros LP tidak melengkung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri fungsi tiap kamar: kamar terdalam HP membuang ke ekstraksi/header; kamar paling luar (HP dan LP) berada sedikit di bawah atmosfer (-1 hingga -3 kPa gauge) dan dihisap ke gland steam condenser (GSC) sehingga nol uap lolos ke ruang mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin kondensasi, kebocoran udara melalui gland LP seberat beberapa kg/jam saja sudah membebani pompa vakum dan merusak vakum kondensor. Dengan menjaga p_gsh = +15 kPa gauge di kamar tengah LP, uap selalu sedikit merembes baik ke dalam (kondensor) maupun ke luar (ke hisapan GSC), menutup rapat jalan masuk udara. Latihan: sebutkan dampak bila tekanan header terlalu tinggi (+60 kPa gauge; uap keluar ke ruang bantalan dan mengontaminasi oli dengan air).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi desain penukar kalor GSC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga vakum kondensor pada Bab 14 dan kemurnian oli bantalan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan suplai uap gland sebelum vakum kondensor dimatikan saat shut-down sehingga udara dingin masuk cepat menghantam poros LP panas.</p>
  </details>
  <details>
  <summary><h3>C. Gland Steam Condenser (GSC) dan Pencegah Uap Masuk ke Ruang Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi kondensor uap perapat dalam menangkap uap bocor terluar, menjaga tekanan negatif ringan, dan mencegah kontaminasi air pada oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jalur uap bocor dari kamar terluar gland menuju GSC dan ventilasi udara non-kondensabel.</p>
  <h4>Poin bahasan</h4>
  <p>Uap bercampur sedikit udara yang dihisap dari kamar paling luar setiap kotak gland ditarik oleh blower/ejector GSC. Di dalam GSC, uap dikondensasikan menggunakan aliran air kondensat utama (sekaligus memulihkan panasnya kembali ke siklus), sedangkan udara dilepas ke atmosfer. Pengaturan tekanan negatif ringan di kamar luar mencegah uap menyembur keluar menuju rumah bantalan jurnal dan berubah menjadi air di dalam oli pelumas [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan negatif kamar luar p_leakoff (-1 hingga -4 kPa gauge); suhu keluaran udara GSC (°C); kapasitas blower GSC (m^3/h).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pipa penghubung gland ke GSC tidak melengkung naik tanpa drainase (mencegah sumbatan air/water lock) dan periksa katup pengatur tekanan negatif secara berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika air tergenang menyumbat pipa hisap dari gland HP ke GSC, uap bocor tidak dapat terhisap dan langsung menyembur ke samping melewati oil deflector bantalan depan, menaikkan kadar air oli pelumas dari &lt; 100 ppm ke ribuan ppm dalam hitungan jam. Latihan: sebutkan indikator lapangan pertama dari kegagalan GSC (terlihat kepulan uap keluar dari ujung rumah bantalan dan kenaikan air di tangki oli).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang koil pipa kondensor di dalam GSC.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan keandalan oli pelumas pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan vakum GSC terlalu kuat sehingga menarik uap berlebih dan bahkan menarik masuk partikel udara/uap dari sekitar bantalan.</p>
  </details>
  <details>
  <summary><h3>D. Pegas Penyangga (Spring-Backed Segments) dan Celah Retractable</h3></summary>
  <p><strong>Catatan:</strong> Membahas desain segmen labirin modern yang dapat mundur saat tersentuh poros guna mencegah rub keras dan bengkokan poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan segmen labirin kaku, spring-backed, dan retractable packing untuk meningkatkan efisiensi.</p>
  <h4>Poin bahasan</h4>
  <p>Segmen labirin dipasang dalam cincin terpecah (biasanya 4–6 busur) dengan pegas datar di belakangnya (spring-backed). Bila terjadi getaran transien saat melewati kecepatan kritis sehingga poros menyentuh gigi seal, segmen dapat terdorong mundur sedikit untuk meminimalkan panas gesekan lokal. Desain retractable packing bahkan sengaja menahan celah besar saat start-up/kecepatan rendah lalu merapat secara otomatis oleh tekanan uap saat beban naik [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekakuan pegas segmen; celah saat kondisi start-up vs operasi normal; kenaikan efisiensi akibat celah rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat overhaul, verifikasi bahwa setiap segmen labirin dapat ditekan masuk dengan mulus melawan pegasnya tanpa terjepit oleh kerak oksida uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika endapan oksida membeku di belakang segmen spring-backed, segmen berubah menjadi kaku. Saat poros melengkung sedikit di kecepatan kritis, gesekan logam keras pada gigi kaku memanaskan satu sisi poros secara lokal (Morton effect / thermal bow), memperparah vibrasi hingga trip. Latihan: sebutkan keuntungan operasional retractable packing dibanding labirin konvensional (mengurangi aus saat melewati kecepatan kritis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi dinamis gesekan rub non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan dinamika start-up dan kecepatan kritis poros pada Bab 17 dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang segmen spring-backed dengan celah termal antar-ujung terlalu sempit sehingga segmen mengunci menjadi cincin kaku saat panas.</p>
  </details>
  <details>
  <summary><h3>E. Dry-Gas / Brush Seals untuk Aplikasi Penggerak Khusus</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknologi seal hibrida sikat kawat halus (brush seal) yang mampu memangkas kebocoran 50–80% dibandingkan labirin murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi potensi penghematan kebocoran dan batasan keausan pemasangan brush seal sebagai retrofit.</p>
  <h4>Poin bahasan</h4>
  <p>Brush seal terdiri dari ribuan bulu kawat paduan tahan panas (misalnya Haynes 25) yang dijepit miring pada sudut 45° searah putaran poros. Karena sifatnya lentur, bulu sikat dapat berjalan hampir menempel pada poros tanpa menyebabkan kerusakan berat saat terjadi eksentrisitas sementara. Retrofit satu atau dua cincin brush seal menggantikan deretan gigi labirin di HP/IP terbukti menurunkan kebocoran poros secara drastis [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kemiringan bulu sikat (≈ 40–50°); beda tekanan maksimum per cincin brush seal (MPa); laju pengurangan kebocoran (50–80%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kompatibilitas arah putar rotor (brush seal searah tidak boleh diputar mundur pada kecepatan tinggi tanpa perlindungan), suhu logam maksimum, serta kekerasan permukaan poros agar tidak cepat tergerus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sekat diafragma HP yang sebelumnya membocorkan 0,50 kg/s melalui labirin aus, penggantian dua segmen dengan brush seal memangkas kebocoran menjadi ~0,15 kg/s (hemat 0,35 kg/s uap hidup). Latihan: sebutkan mengapa brush seal jarang dipasang di lingkungan uap basah kotor penuh partikel keras (partikel dapat menyangkut di antara bulu sikat dan mengeras).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang metalurgi kawat paduan kobalt atau proses las elektron penjepit bristle.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok bahasan sistem perapat mekanis sebelum analisis vibrasi sudu pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang brush seal tanpa memeriksa arah putaran turbin sehingga bulu sikat mencuat melawan arah gerak dan merusak poros.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Vibrasi Sudu, Diagram Campbell, Diagram SAFE, dan Penghindaran Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan ancaman kelelahan siklus tinggi (HCF) pada sudu turbin akibat resonansi dinamik serta alat grafis utama insinyur turbin: diagram Campbell, diagram Goodman, dan diagram SAFE.</p>
  <details>
  <summary><h3>A. Sumber Gaya Eksitasi Periodik pada Barisan Sudu Turbin</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gaya-gaya berdenyut yang memicu getaran sudu: wake nosel, admisi parsial, ketidaksimetrisan casing, dan ekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi eksitasi harmonik rendah (EO) serta frekuensi lintasan nosel (NPF).</p>
  <h4>Poin bahasan</h4>
  <p>Meskipun uap dianggap mengalir tunak, setiap sudu yang berputar melintasi medan tekanan tidak seragam. Eksitasi harmonik rendah (engine order, 1×N, 2×N, 3×N, ...) berasal dari belahan casing, port ekstraksi, atau admisi parsial. Eksitasi frekuensi tinggi berasal dari celah bayangan aliran (wake) di belakang setiap nosel/stator pada frekuensi Nozzle Passing Frequency: NPF = z_nozzle × (N / 60) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan putar poros N (rpm); frekuensi putar f_rot = N / 60 (Hz); jumlah sudu nosel z_nozzle; frekuensi lintasan nosel NPF = z_nozzle × f_rot (Hz); orde eksitasi EO.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar sumber eksitasi di tiap tingkat: (1) harmonik rendah 1× hingga 6× f_rot (berbahaya bagi sudu panjang LP), (2) NPF dan 2×NPF (berbahaya bagi sudu pendek HP/control stage).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tingkat turbin berputar 3.000 rpm (f_rot = 50 Hz) memiliki diafragma dengan 52 bilah nosel. Frekuensi eksitasi lintasan noselnya adalah NPF = 52 × 50 = 2.600 Hz. Latihan: hitung NPF untuk unit 60 Hz (3.600 rpm) dengan 48 bilah nosel (jawaban: 48 × 60 = 2.880 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan gaya aeroelastisitas flutter (getaran terpicu mandiri) secara CFD non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan eksitasi admisi parsial Bab 5 dan akan dipetakan pada Diagram Campbell Subbab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa resonansi terhadap NPF sambil mengabaikan harmonik rendah (2×N hingga 5×N) yang mematikan bagi sudu panjang LP.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Alami Sudu dan Efek Pengakuan Sentrifugal (Centrifugal Stiffening)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana frekuensi alami sudu yang diukur saat diam (statis) naik ketika rotor berputar akibat tegangan tarik sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan frekuensi alami dinamis dari frekuensi statis menggunakan faktor pengakuan sentrifugal.</p>
  <h4>Poin bahasan</h4>
  <p>Saat rotor diam, frekuensi alami sudu f_0 ditentukan oleh kekakuan lentur dan massa. Ketika rotor berputar kencang, gaya sentrifugal menarik sudu keluar seperti senar gitar yang dikencangkan sehingga frekuensi alaminya naik sesuai rumus pendekatan Southwell: f_d = √(f_0^2 + B × f_rot^2), di mana B adalah faktor koefisien sentrifugal (tergantung mode getar dan geometri, umumnya 1,5–6,0 untuk mode lentur pertama) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi alami statis f_0 (Hz); frekuensi alami dinamis f_d (Hz); faktor sentrifugal B; frekuensi putar f_rot (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur f_0 melalui bump test (impact hammer) saat rotor diam di bengkel. Prediksi f_d pada rentang operasi dari N_min hingga N_max menggunakan nilai B terkalibrasi (atau model FEA) sebelum menggambar kurva Campbell.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu sudu LP memiliki frekuensi alami mode lentur pertama statis f_0 = 110 Hz dan faktor sentrifugal B = 4,0. Pada putaran operasi 3.000 rpm (f_rot = 50 Hz), frekuensi dinamisnya adalah f_d = √(110^2 + 4,0 × 50^2) = √(12.100 + 10.000) = √22.100 ≈ 148,7 Hz (hampir menabrak 3×N = 150 Hz!). Latihan: hitung f_d pada putaran 3.600 rpm (60 Hz) dengan data sama (√26.500 ≈ 162,8 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek pelunakan suhu tinggi terhadap modulus elastisitas E material pada perhitungan awal ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data kurva wajib dalam penyusunan diagram Campbell pada Subbab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai frekuensi statis hasil uji palu (bump test) untuk menilai margin resonansi operasi tanpa menambahkan pengakuan sentrifugal.</p>
  </details>
  <details>
  <summary><h3>C. Diagram Campbell: Identifikasi Titik Potong dan Margin Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca dan mengevaluasi Diagram Campbell (frekuensi terhadap kecepatan putar) agar operasi terhindar dari resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi perpotongan kritis antara garis frekuensi alami sudu dengan garis harmonik eksitasi serta menilai margin keamanannya.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram Campbell memplot kecepatan putar N (sumbu datar) terhadap frekuensi (sumbu tegak). Garis lurus miring dari titik asal mewakili orde eksitasi (1×N, 2×N, 3×N, ..., NPF), sedangkan kurva melengkung naik landai mewakili frekuensi alami tiap mode getar sudu. Persimpangan kedua garis di dalam rentang kecepatan operasi kontinu (N_min hingga N_max) menandakan risiko resonansi. API 612:2020 [S3] dan praktik industri lazim menuntut margin detuning minimum ±5% hingga ±10% dari rentang operasi [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kecepatan operasi kontinu N_min – N_max (rpm); margin frekuensi Δf_margin = |f_d - f_exc| / f_exc × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis vertikal pada batas N_min dan N_max membentuk kotak jendela operasi. Tandai seluruh perpotongan kurva mode dasar dengan EO rendah (dan NPF). Jika perpotongan jatuh di dalam jendela atau margin &lt; 5–10%, lakukan detuning (ubah ketebalan, shroud, atau lacing wire).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin kecepatan tetap 3.000 rpm (50 Hz), eksitasi 3×N adalah 150 Hz. Jika margin minimum ±5% disyaratkan, maka rentang terlarang bagi mode alami adalah 142,5–157,5 Hz. Sudu pada Subbab 17.B (f_d = 148,7 Hz) dinyatakan GAGAL karena hanya berjarak -0,87% dari 150 Hz. Latihan: tentukan rentang terlarang untuk ±8% di sekitar 4×N = 200 Hz (184–216 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggambar diagram vektor interaktif digital.</p>
  <h4>Keterkaitan</h4>
  <p>Mengevaluasi apakah modifikasi pengikatan sudu pada Bab 8.D berhasil menghindari resonansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap titik potong di luar rentang operasi (misalnya saat start-up) sama berbahayanya; titik potong di bawah N_min umumnya aman asalkan dilintasi cepat tanpa ditahan (dwell).</p>
  </details>
  <details>
  <summary><h3>D. Diagram SAFE (Singh's Advanced Frequency Evaluation) dan Nodal Diameter</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penyempurnaan Diagram Campbell untuk rakitan cakram–sudu berpasangan penuh (bladed disk) melalui konsep bentuk mode nodal diameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan syarat ganda resonansi pada cakram–sudu (kecocokan frekuensi DAN bentuk mode nodal diameter).</p>
  <h4>Poin bahasan</h4>
  <p>Diagram Campbell hanya memeriksa kesesuaian frekuensi. Padahal untuk kelompok sudu terikat penuh 360° (all-around shrouded), resonansi sejati hanya terjadi jika DUA syarat terpenuhi serentak: (1) frekuensi eksitasi sama dengan frekuensi alami mode, dan (2) orde harmonik eksitasi (H) cocok dengan jumlah nodal diameter (ND) bentuk mode getar cakram–sudu (atau alias |z_blade - H| = ND). Diagram SAFE memplot frekuensi terhadap ND sehingga menghilangkan false alarm yang sering muncul di diagram Campbell tradisional [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah nodal diameter ND (0, 1, 2, ... hingga z_blade/2); orde harmonik eksitasi H; jumlah sudu jalan z_blade.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pada diagram SAFE apakah titik perpotongan garis frekuensi-kecepatan (N-speed line) bertemu langsung dengan titik (ND, f_n) yang memiliki H = ND (atau alias harmoniknya). Bila H ≠ ND, transfer energi eksitasi neto adalah nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu roda memiliki 90 sudu jalan dengan 64 nosel (H = 64). Indeks aliasing nodal diameter yang dapat terpicu adalah ND = |90 - 64| = 26. Resonansi berbahaya hanya terjadi jika mode getar ND = 26 memiliki frekuensi tepat di NPF = 64 × f_rot. Latihan: hitung indeks aliasing ND jika z_blade = 80 dan z_nozzle = 56 (ND = 24).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan penurunan matematis eigenmode cakram siklik simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis Diagram Campbell di Subbab 17.C untuk unit berdaya besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut perubahan mahal pada geometri sudu akibat perpotongan semu di Campbell tanpa memeriksa kecocokan nodal diameter pada SAFE.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Goodman dan Batas Kelelahan Siklus Tinggi (HCF)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tegangan statis sentrifugal dan tegangan bolak-balik getaran untuk menjamin sudu tidak retak lelah selama umur operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai titik aman kelelahan sudu menggunakan garis batas Goodman yang dimodifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Akar sudu memikul beban gabungan: tegangan rata-rata statis (σ_m, dominan dari gaya sentrifugal dan lentur uap tunak) serta tegangan bolak-balik dinamis (σ_a, dari vibrasi). Diagram Goodman memplot σ_m di sumbu datar dan σ_a di sumbu tegak, ditarik garis lurus dari batas ketahanan lelah murni (S_e di sumbu tegak) ke kekuatan tarik ultimate (S_ut di sumbu datar). Seluruh titik kerja harus berada aman di bawah garis dengan faktor keamanan SF ≥ 2,0 [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan rata-rata σ_m (MPa); tegangan bolak-balik σ_a (MPa); batas lelah material S_e (MPa); kekuatan tarik ultimate S_ut (MPa); persamaan Goodman: σ_a / S_e + σ_m / S_ut = 1 / SF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan S_e terkoreksi (pengaruh permukaan, ukuran, suhu, dan lingkungan uap/korosi). Hitung rasio pemanfaatan (utilization) σ_a/S_e + σ_m/S_ut dan pastikan kebalikannya memenuhi SF target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Material baja sudu 12% Cr memiliki S_ut = 900 MPa dan S_e terkoreksi = 260 MPa. Di akar sudu dihitung σ_m = 360 MPa dan σ_a = 40 MPa. Pemanfaatan = 40/260 + 360/900 ≈ 0,154 + 0,400 = 0,554, menghasilkan faktor keamanan SF = 1 / 0,554 ≈ 1,81. Latihan: hitung tegangan dinamis maksimum σ_a agar memenuhi SF = 2,0 (σ_a/260 = 0,50 - 0,40 = 0,10 → σ_a = 26 MPa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori perambatan retak mekanika fraktur Paris law.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis ketahanan mekanis dinamis sudu sebelum memasuki operasi keseluruhan mesin di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai S_e hasil uji spesimen dipoles di udara kering untuk sudu yang bekerja di lingkungan uap basah berklorida di mana S_e dapat anjlok lebih dari 40%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Prosedur Operasi, Proteksi Overspeed, dan Pengujian Penerimaan Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum manajemen pengoperasian turbin dari kondisi diam hingga beban penuh, sistem proteksi overspeed berlapis, pengawasan vibrasi poros, serta pengujian penerimaan kinerja sesuai ASME PTC 6.</p>
  <details>
  <summary><h3>A. Kategori Start-Up (Cold, Warm, Hot) dan Manajemen Stres Termal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan profil pemanasan dan laju kenaikan putaran/beban berdasarkan suhu logam casing HP saat turbin akan dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih prosedur pemanasan dan ramp-rate yang sesuai untuk start-up dingin, hangat, dan panas.</p>
  <h4>Poin bahasan</h4>
  <p>Berdasarkan suhu logam casing HP bagian dalam, start-up dibagi menjadi cold start (T_casing &lt; 150 °C), warm start (150–300 °C), dan hot start (&gt; 300–350 °C). Jika uap superheat panas dimasukkan mendadak saat casing dingin, permukaan dalam memuai jauh lebih cepat daripada kulit luar sehingga memicu tegangan tekan tinggi dan retak termal. Selama start-up, poros diputar dengan turning gear, drainase dibuka penuh, uap gland dipasang, vakum ditarik, lalu putaran dinaikkan dengan jeda heat-soaking di dekat putaran rendah [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu logam casing HP T_m (°C); perbedaan suhu uap–logam ΔT_sm = T_steam - T_m (°C, dijaga dalam batas pabrikan); laju pemanasan (dT/dt, lazim 1,5–4 °C/menit); waktu soak (menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pra-start: (1) pastikan sistem oli dan jacking aktif, (2) jalankan turning gear minimum beberapa jam untuk meluruskan poros, (3) aktifkan gland steam lalu tarik vakum kondensor, (4) sesuaikan suhu uap masuk mendekati T_m sebelum membuka MSV/kontrol, (5) lewati rentang kecepatan kritis secara cepat tanpa menahan putaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat hot start dengan suhu casing dalam 360 °C, uap yang dimasukkan harus bersuhu sedikit lebih panas (misalnya 380–420 °C, bukan 250 °C) agar tidak mendinginkan rotor secara mendadak (thermal quenching). Latihan: sebutkan mengapa turbin tidak boleh ditahan lama (dwell) pada kecepatan kritis pertama saat sedang menaikkan putaran (amplitudo vibrasi tumbuh cepat dan dapat merusak labirin serta bantalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur penyalaan boiler PLTU atau sinkronisasi generator ke jaringan (cakupan Buku 25 dan Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh sistem pendukung: turning gear (Bab 3), gland steam (Bab 16), oli/jacking (Bab 15), dan kecepatan kritis (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka penuh katup uap dingin ke casing HP panas demi mengejar sinkronisasi cepat sehingga memicu retak lelah termal (thermal fatigue).</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Overspeed: Trip Mekanis, Elektronik (2oo3), dan Uji Periodik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur proteksi independen berlapis yang wajib memutus uap seketika sebelum rotor mencapai kecepatan pecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi kinetik rotasi berlebih pada overspeed dan membandingkan skema trip mekanis vs elektronik.</p>
  <h4>Poin bahasan</h4>
  <p>Karena tegangan sentrifugal berbanding lurus dengan kuadrat kecepatan putar (N^2), overspeed tak terkendali dapat memecahkan cakram rotor. Standar API 612:2020 [S3] dan IEC 60045-1:2020 [S4] mewajibkan sistem proteksi overspeed yang terpisah total (independen) dari governor pengatur normal. Turbin klasik memakai mechanical bolt trip (pasak eksentrik pegas di poros yang terlempar pada ~110–111% rpm untuk membuang tekanan trip oil). Turbin modern memakai elektronik overspeed trip rangkap tiga (2oo3 voting) yang mampu diuji tanpa harus benar-benar memutar rotor melebihi batas bahaya [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan nominal N_rated (rpm); titik trip mekanis/elektronik N_trip (lazim 110–111% N_mcs/N_rated); energi kinetik rotasi E_k = 0,5 × J × ω^2 (MJ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi proteksi: (1) pastikan sensor dan jalur dump trip oil independen dari suplai kontrol DEH, (2) lakukan pengujian tripping berkala (simulated electronic test dan physical valve freedom test), (3) hitung kenaikan kecepatan maksimum transien saat trip sesuai API 612 Lampiran D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rotor gabungan dengan J = 12.000 kg·m^2, energi kinetik pada 3.000 rpm (ω = 314,16 rad/s) adalah E_k = 0,5 × 12.000 × (314,16)^2 ≈ 592,2 MJ. Jika kecepatan melonjak 20% ke 3.600 rpm, energi kinetik melonjak 1,20^2 = 1,44 kali menjadi ≈ 852,7 MJ (+260,5 MJ energi destruktif ekstra!). Latihan: hitung rasio kenaikan tegangan sentrifugal pada kondisi 110% (trip) dibanding 100% (1,21 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sirkuit elektronik pengaman SIL-3 secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan pelepasan beban mendadak di Bab 12 dan perlindungan NRV ekstraksi di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sensor kecepatan governor pengatur dengan sensor overspeed trip pada satu kartu input yang sama sehingga melanggar prinsip independensi proteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pengawasan Vibrasi Poros, Ekspansi Diferensial, dan Batas Trip</h3></summary>
  <p><strong>Catatan:</strong> Merangkum instrumen proteksi mekanis inti yang terus memantau kesehatan turbin saat beroperasi (API 670 framework).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter vibrasi relatif poros (eddy-current probe) terhadap vibrasi casing absolut serta membaca batas alarm/trip.</p>
  <h4>Poin bahasan</h4>
  <p>Pengawasan kondisi turbin mengandalkan sensor tetap: (1) probe jarak (proximity/eddy-current) berpasangan X–Y di tiap bantalan jurnal untuk mengukur vibrasi relatif poros (μm peak-to-peak), (2) probe axial displacement di thrust bearing, (3) sensor differential expansion (rotor vs casing) dan casing expansion, (4) sensor eccentricity poros saat putaran lambat turning gear, dan (5) sensor suhu logam bantalan dan exhaust [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo vibrasi relatif poros s_pp (μm peak-to-peak); kecepatan vibrasi casing v_rms (mm/s); batas alarm dan trip tipikal ISO 20816-2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk turbin berputar 3.000 rpm, bandingkan nilai terukur terhadap pita evaluasi ISO 20816-2 (sebelumnya ISO 7919-2/10816-2): alarm umumnya berada di kisaran 120–160 μm pp dan trip di sekitar 200–250 μm pp (tergantung spesifikasi pabrikan dan kecepatan mesin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor proximity di bantalan HP mencatat vibrasi 1×N meningkat perlahan dari 45 μm pp menjadi 135 μm pp disertai kenaikan suhu pad bawah dan penurunan fase stabil, hal tersebut mengindikasikan thermal bow atau unbalance. Latihan: sebutkan mengapa uji eccentricity wajib diukur pada putaran turning gear sebelum start-up (memastikan kelengkungan poros &lt; 0,02–0,05 mm sebelum dipacu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis spektrum FFT tingkat lanjut untuk diagnostik bearing rolling.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pengawasan ekspansi termal Bab 2 dan kesehatan bantalan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal phase lag saat menafsirkan lonjakan vibrasi 1×N apakah disebabkan unbalance atau rub pada seal.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Penerimaan Kinerja (ASME PTC 6 &amp; IEC 60953)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip uji penerimaan kinerja termal di lapangan untuk membuktikan daya dan konsumsi panas (heat rate) sesuai garansi kontrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep koreksi kondisi uji terhadap kondisi desain referensi agar hasil evaluasi adil dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian penerimaan kinerja mengikuti ASME PTC 6-2004 (reaffirmed 2014) [S5] (atau IEC 60953). Karena kondisi lingkungan dan uap aktual saat uji hampir tidak pernah tepat sama dengan spesifikasi kontrak (misalnya suhu air pendingin berbeda), data mentah wajib diolah dengan kurva koreksi pabrikan (correction curves) untuk tekanan masuk, suhu masuk, tekanan reheat, tekanan kondensor, dan perubahan aliran ekstraksi [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya terkoreksi P_corr = P_test × Π(CF_i); konsumsi panas spesifik Heat Rate HR = Q_in / P_gen (kJ/kWh); ketidakpastian pengukuran U_95 (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan uji standar: (1) pastikan turbin dalam kondisi bersih dan stabil penuh (steady-state ≥ 1 jam), (2) isolasi semua drainase dan jalur bocor tak terukur (isolation audit), (3) pasang instrumen kelas uji presisi terkalibrasi (terutama flow nozzle throat-tap), (4) catat data rata-rata periode uji (lazim 2 jam), lalu (5) terapkan faktor koreksi grup 1 dan grup 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turbin diuji dan menghasilkan P_test = 98,5 MW. Kondisi air pendingin sedikit lebih hangat sehingga faktor koreksi tekanan kondensor CF_vac = 1,020, sedangkan uap masuk sedikit lebih panas dengan CF_T = 0,992. Daya terkoreksinya P_corr = 98,5 × 1,020 × 0,992 ≈ 99,67 MW (bandingkan terhadap garansi 100 MW). Latihan: sebutkan dampak jika katup drainase HP dibiarkan rembes terbuka selama uji (aliran uap tidak menghasilkan kerja sehingga heat rate tampak memburuk).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus penurunan statistik ketidakpastian tipe A dan tipe B lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus verifikasi spesifikasi mesin yang dimulai sejak Standar Acuan di Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim turbin gagal memenuhi garansi daya hanya berdasarkan bacaan layar DCS mentah tanpa isolasi kebocoran dan koreksi kondisi lingkungan sesuai PTC 6.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Coast-Down, Pemeliharaan Turn-Down, dan Ringkasan Pengoperasian Aman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penghentian turbin secara teratur, pengamatan waktu coast-down untuk deteksi gesekan, dan manajemen inspeksi berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi perubahan waktu berhenti bebas (coast-down time) sebagai indikator kondisi mekanis internal turbin.</p>
  <h4>Poin bahasan</h4>
  <p>Saat turbin dimatikan normal, beban diturunkan bertahap, pemutus dibuka, katup uap ditutup, dan pemutus vakum dibuka terkendali (sesuai prosedur pabrikan) agar rotor melambat hingga berhenti. Pencatatan waktu coast-down (misalnya dari 3.000 rpm ke 0 rpm) menjadi diagnostik emas: pemendekan waktu coast-down yang drastis menandakan adanya gesekan mekanis (rub) pada labirin/bantalan. Setelah berhenti, turning gear wajib langsung disambung hingga suhu casing turun di bawah ~100–120 °C [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu coast-down t_cd (menit); suhu minimum lepas turning gear T_tg,off (°C); interval inspeksi minor dan major overhaul (jam operasi setara, EOH).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan langkah shutdown berurutan: turunkan beban → trip/buka breaker → catat waktu lintasan kecepatan kritis turun dan total t_cd → nyalakan jacking oil otomatis saat N rendah → hubungkan turning gear segera setelah poros berhenti (0 rpm) → biarkan oli dan gland terkendali hingga dingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin normal membutuhkan waktu coast-down rata-rata 42 menit dari 3.000 rpm ke 0 rpm. Bila suatu ketika waktu tersebut turun tajam menjadi 26 menit dengan suara gesekan dari casing HP, inspeksi rub pada segmen labirin wajib dilakukan sebelum restart berikutnya. Latihan: sebutkan mengapa katup drainase casing bawah dibuka begitu uap utama diputus (mencegah akumulasi kondensat dingin menyebabkan hogging pada casing).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang jadwal overhaul bisnis atau manajemen inventaris suku cadang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian siklus hidup teknis mesin turbin uap dari Bab 1 hingga operasi akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan poros diam (turning gear tidak aktif) ketika suhu logam casing HP masih di atas 200 °C sehingga memicu kelengkungan poros permanen/sementara.</p>
  </details>
</details>
