<h1>Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, crank/cam position, knock, IAT), aktuator (injektor, throttle ETC, boost), strategi kontrol (fuel injection, ignition timing, idle speed, closed-loop lambda, OBD-II — on-board diagnostics, freeze frame); diagnosis OBD-II (DTC code); etika remapping/ECU tuning; safety implications; CAN-bus engine diagnostics tingkat pengantar. TIDAK membahas pemrograman ECU mendalam (di luar cakupan seri ini), tidak membahas arsitektur ECU hardware (milik rumpun Sistem Tertanam dan Mikrokontroler di Kontrol Mekatronika dan Robotika), dan tidak membahas keselamatan siber kendaraan (di luar cakupan seri ini).</p>

<p><strong>Rujukan Utama Terverifikasi:</strong> (1) Guzzella, L., &amp; Onder, C. H. (2010), <em>Introduction to Modeling and Control of Internal Combustion Engine Systems</em> (edisi ke-2), Springer-Verlag Berlin Heidelberg, ISBN 978-3-642-10774-0, DOI: 10.1007/978-3-642-10775-7; (2) Kiencke, U., &amp; Nielsen, L. (2005), <em>Automotive Control Systems: For Engine, Driveline and Vehicle</em> (edisi ke-2), Springer, ISBN 978-3-642-06211-7; (3) Robert Bosch GmbH (2022), <em>Bosch Automotive Handbook</em> (edisi ke-11), Wiley, ISBN 978-1-119-91190-6; (4) SAE International (2012), <em>SAE J1979 / ISO 15031-5: E/E Diagnostic Test Modes</em> (beserta rujukan pendamping SAE J1930, SAE J2012, dan ISO 15765-2); (5) Heywood, J. B. (2018), <em>Internal Combustion Engine Fundamentals</em> (edisi ke-2), McGraw-Hill Education, ISBN 978-1260116106.</p>

<details>
<summary><h2>Bab 1: Evolusi dan Arsitektur Fungsional Engine Management System (EMS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pergeseran sistem kendali mesin dari mekanis ke elektronik, alur sinyal input-proses-output tingkat fungsional pada EMS/ECU, domain waktu berbasis sudut engkol, serta antarmuka dengan standar diagnostik emisi tanpa masuk ke rancangan perangkat keras mikrokontroler.</p>
  <details>
  <summary><h3>A. Peralihan Kendali Mesin Mekanis ke Sistem Manajemen Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan arsitektur karburator-distributor terhadap EMS elektronik dari sisi akurasi campuran dan kepatuhan emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan rekayasa di balik adopsi Engine Management System (EMS) untuk memenuhi target daya, efisiensi bahan bakar, dan regulasi emisi secara bersamaan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Keterbatasan penyaluran bahan bakar mekanis terhadap variasi temperatur, tekanan atmosfer, dan beban transien.</li>
    <li>Tuntutan regulasi emisi gas buang yang mendorong kontrol rasio udara-bahan bakar presisi untuk katalis tiga arah.</li>
    <li>Peran umpan balik sensor dan peta kalibrasi dalam menjaga jendela operasi stoikiometris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>EMS (Engine Management System), ECU (Engine Control Unit), rasio udara-bahan bakar (AFR, tak berdimensi), faktor kelebihan udara lambda (λ = AFR_aktual / AFR_stoik; untuk bensin standar AFR_stoik ≈ 14,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung deviasi stoikiometris relatif Δλ = (AFR_aktual − AFR_stoik) / AFR_stoik. Evaluasi apakah campuran berada pada jendela katalis tiga arah (tipikal |Δλ| ≤ 0,01–0,02 pada operasi tunak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AFR aktual 15,2 dengan bahan bakar bensin (AFR_stoik = 14,7), λ = 15,2 / 14,7 = 1,034 (miskin 3,4%), di luar jendela sempit reduksi NOx katalis tiga arah. Latihan: hitung λ dan klasifikasikan kaya/miskin untuk AFR 13,8 dan 14,55.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan paradigma kontrol tingkat sistem; tidak membahas rancangan rangkaian PCB, tata letak pin ECU, atau mikrokontroler yang termasuk rumpun Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: dasar siklus motor bakar dan konsep stoikiometri (Buku 01–03). Menghubungkan ke Subbab 1B (alur fungsional EMS). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap EMS elektronik otomatis meningkatkan tenaga puncak tanpa mempertimbangkan batas emisi dan ketahanan mekanikal.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Blok Fungsional: Sensor, Unit Kontrol, dan Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan aliran informasi dari besaran fisis mesin menuju sinyal masukan, pemrosesan fungsional, dan perintah aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan input-proses-output tingkat fungsional pada EMS untuk mesin bensin modern.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kelompok sinyal masukan: aliran/tekanan udara, temperatur, posisi sudut engkol/nok, konsentrasi oksigen, dan getaran ketukan.</li>
    <li>Blok pemrosesan fungsional: pengkondisian sinyal, estimasi beban udara, perhitungan massa bahan bakar, dan penentuan sudut pengapian.</li>
    <li>Kelompok aktuator: injektor bahan bakar, koil pengapian, katup gas elektronik (ETC), dan aktuator kontrol boost.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sinyal analog (0–5 V), sinyal frekuensi/pulsa (Hz), sinyal PWM (duty cycle d dalam %), siklus kerja kontrol (control loop).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks keterlacakan input-ke-output: identifikasi minimal dua sensor utama yang menentukan lebar pulsa injeksi dan sudut pengapian dasar pada satu titik putaran-beban (n, L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: sensor MAF + IAT + ECT + O2 memberi masukan ke blok perhitungan massa bahan bakar yang menggerakkan aktuator injektor melalui pulsa berdurasi t_inj (ms). Latihan: petakan sensor dan aktuator untuk fungsi kontrol putaran stasioner.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arsitektur fungsional tingkat blok; tidak membahas pemrograman firmware, bahasa C tertanam, atau topologi sirkuit penggerak daya di dalam ECU.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A. Menghubungkan ke Subbab 1C (domain waktu vs sudut engkol) dan Bab 2–7. Sumber: Guzzella &amp; Onder (2010); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan skema fungsional sinyal dengan diagram kelistrikan kabel fisik kendaraan tanpa memverifikasi manual servis model tertentu.</p>
  </details>
  <details>
  <summary><h3>C. Penjadwalan Berbasis Waktu dan Berbasis Sudut Engkol</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan fungsi kontrol yang dijadwalkan setiap milidetik (time-synchronous) dan yang disinkronkan terhadap putaran engkol (crank-angle-synchronous).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tugas kontrol periodik waktu dan sinkron sudut engkol serta menghitung interval waktu antar-pembakaran.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tugas sinkron waktu: pembacaan sensor lambat (ECT, IAT), kontrol idle lambat, dan pemantauan kesiapan OBD-II.</li>
    <li>Tugas sinkron sudut engkol: penentuan titik pengapian, awal injeksi, dan jendela deteksi ketukan.</li>
    <li>Konversi antara periode sudut (derajat engkol, °CA) dan waktu nyata (ms) sebagai fungsi putaran mesin n (rpm).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n = putaran mesin (rpm), N_sil = jumlah silinder, Δθ_ign = selang sudut antar-pengapian (°CA) = 720° / N_sil untuk mesin 4-langkah, Δt_ign = selang waktu antar-pengapian (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Δt_ign (ms) = (720 / N_sil) × (60.000 / (360 × n)) = 120.000 / (N_sil × n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin 4-silinder 4-langkah pada 3.000 rpm: Δθ_ign = 180 °CA dan Δt_ign = 120.000 / (4 × 3.000) = 10,0 ms. Pada 6.000 rpm, Δt_ign menyusut menjadi 5,0 ms. Latihan: hitung Δt_ign untuk mesin 6-silinder pada 1.500 dan 5.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Asumsi putaran mesin seragam dalam satu siklus pembakaran; dinamika fluktuasi torsi instan per langkah dibahas terpisah pada literatur dinamika engkol.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B. Menghubungkan ke Bab 3 (sensor CKP/CMP) dan Bab 8–9 (penjadwalan injeksi dan pengapian). Sumber: Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan periode sampling tetap (misal 10 ms) untuk mengestimasi waktu antar-pembakaran pada rentang putaran tinggi tanpa memperhitungkan percepatan sudut.</p>
  </details>
  <details>
  <summary><h3>D. Mode Operasi Mesin: Start Dingin, Pemanasan, Stasioner, Beban Sebagian, dan Beban Penuh</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi mode operasi EMS beserta perubahan prioritas kontrol bahan bakar, pengapian, dan emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mode operasi utama mesin dan menjelaskan perubahan strategi open-loop vs closed-loop pada tiap mode.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Fase start dingin (cranking) dan pengayaan pasca-start untuk mengompensasi kondensasi dinding saluran.</li>
    <li>Fase pemanasan (warm-up) dengan prioritas mempercepat light-off katalis tiga arah.</li>
    <li>Fase beban sebagian (closed-loop lambda) dibanding beban penuh/WOT (open-loop dengan pengayaan termal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ECT = temperatur cairan pendingin (°C), TPS = posisi bukaan katup gas (%), mode OL (open-loop) dan CL (closed-loop), WOT (Wide Open Throttle).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan mode berdasarkan ambang (n, ECT, TPS, status sensor O2): pastikan transisi ke CL hanya aktif setelah ECT melewati ambang kerja dan sensor lambda mencapai temperatur operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat ECT = 20 °C dan n = 900 rpm segera setelah start, EMS menahan mode OL dengan pengayaan untuk stabilitas pembakaran dan pemanasan katalis. Ketika ECT mencapai 75 °C dan beban tunak, EMS beralih ke CL. Latihan: klasifikasikan mode operasi dari empat log parameter (n, ECT, TPS, λ).</p>
  <h4>Batas Cakupan</h4><p>Ambang numerik spesifik (seperti suhu transisi ECT) bervariasi antar-pabrikan; contoh di sini bersifat ilustratif berbasis prinsip EMS umum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A–1C. Menghubungkan ke Bab 8 (injeksi) dan Bab 11 (closed-loop lambda). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan kontrol closed-loop sebelum sensor O2 cukup panas sehingga menyebabkan osilasi campuran ekstrem dan kegagalan start dingin.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Sistem Manajemen Mesin dengan Standar Emisi dan OBD-II</h3></summary>
  <p><strong>Catatan:</strong> Hubungan antara fungsi kontrol pembakaran normal dan fungsi swa-diagnosis yang diwajibkan regulasi OBD-II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana modul diagnostik berjalan berdampingan dengan algoritma kendali mesin untuk menjaga kepatuhan emisi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemisahan fungsi kendali inti (target torsi/emisi) dari fungsi diagnostik pemantau plausibilitas dan kegagalan komponen.</li>
    <li>Mekanisme mode pengaman (limp-home / fail-safe) saat sensor kritis keluar dari rentang plausibel.</li>
    <li>Keterkaitan antara regulasi emisi, aktivasi lampu MIL (Malfunction Indicator Lamp), dan pencatatan kode DTC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MIL (Malfunction Indicator Lamp), DTC (Diagnostic Trouble Code), mode fail-safe/limp-home, plausibilitas sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan aksi fail-safe bertingkat: (1) deteksi sinyal di luar rentang listrik, (2) validasi silang dengan sensor redundan/model, (3) substitusi nilai default aman, (4) pembatasan torsi/kecepatan bila berisiko merusak katalis atau mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor MAF putus sirkuit, EMS dapat memakai model speed-density berbasis MAP, IAT, dan n sebagai nilai pengganti sembari membatasi boost dan menyalakan MIL. Latihan: susun skenario substitusi dan batasan keselamatan saat sensor ECT gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail format byte protokol CAN atau kode DTC spesifik per pabrikan; pembahasan standar SAE/ISO dikhususkan pada Bab 13–15.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B dan 1D. Menghubungkan ke Bab 13 (fondasi OBD-II). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menghapus kode gangguan (reset MIL) tanpa menelusuri penyebab mekanis atau elektrikal yang memicu mode fail-safe.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sensor Aliran dan Tekanan Udara: MAF, MAP, dan Estimasi Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prinsip pengukuran massa udara masuk langsung (MAF) dan tidak langsung berbasis tekanan-temperatur (MAP/speed-density), perhitungan efisiensi volumetrik, koreksi densitas udara, serta verifikasi plausibilitas kedua metode.</p>
  <details>
  <summary><h3>A. Sensor Mass Air Flow (MAF) Kawat Panas dan Film Panas</h3></summary>
  <p><strong>Catatan:</strong> Prinsip transfer panas konvektif pada sensor MAF hot-wire dan hot-film beserta karakteristik kurva keluaran terhadap aliran massa udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja sensor MAF dan menginterpretasikan sinyal keluaran aliran massa udara (g/s).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Prinsip jembatan Wheatstone yang menjaga selisih temperatur konstan antara elemen pemanas dan udara masuk.</li>
    <li>Keunggulan hot-film modern terhadap kontaminasi dan ketahanan getaran dibanding kawat panas tipis.</li>
    <li>Sensitivitas sensor MAF terhadap aliran balik (pulsasi) dan arah pemasangan pada saluran masuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ṁ_a = laju aliran massa udara (g/s atau kg/jam), ΔT = selisih temperatur elemen terhadap udara (K), h = koefisien perpindahan panas konvektif (W/(m²·K)), U_MAF = tegangan keluaran sensor (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan konseptual King: daya listrik pemanas I²R_s = (A + B·√(ρv))·(T_s − T_a). Dalam praktik kalibrasi, ECU memakai tabel karakteristik nonlinear ṁ_a = f(U_MAF) atau f(f_MAF).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 2,0 L pada idle 750 rpm umumnya mencatat ṁ_a sekitar 2,0–3,0 g/s; jika terbaca 0,8 g/s sementara putaran stabil, perlu dicurigai kebocoran udara setelah sensor (unmetered air). Latihan: konversikan laju aliran 35 kg/jam ke satuan g/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sirkuit jembatan analog internal sensor maupun pemodelan lapisan batas fluida CFD di dalam pipa sensor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Menghubungkan ke Subbab 2B (MAP) dan Bab 8 (perhitungan injeksi). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Memasang filter udara berminyak berlebihan yang melapisi elemen film panas sehingga menggeser kurva kalibrasi ke arah bacaan terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Manifold Absolute Pressure (MAP) dan Metode Speed-Density</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran tekanan absolut intake manifold dan formulasi persamaan gas ideal untuk mengestimasi massa udara masuk per siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi aliran massa udara menggunakan pendekatan speed-density berbasis MAP, IAT, dan efisiensi volumetrik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Prinsip elemen piezoresistif pada sensor MAP absolut (ruang vakum referensi).</li>
    <li>Perbedaan tekanan absolut (kPa abs) terhadap tekanan gauge/relatif (kPa g).</li>
    <li>Pengaruh temperatur udara masuk (IAT) dan efisiensi volumetrik (η_v) pada estimasi massa udara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_m = tekanan absolut manifold (kPa), V_d = volume langkah total (m³), n = putaran mesin (rpm), T_m = temperatur udara manifold (K), R = konstanta gas spesifik udara (0,287 kJ/(kg·K)), η_v = efisiensi volumetrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>ṁ_a (kg/s) = (p_m · V_d · η_v · n) / (120 · R · T_m) untuk mesin 4-langkah (dengan p_m dalam kPa dan R = 0,287 kJ/(kg·K)).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 2,0 L (V_d = 0,002 m³), 4-langkah, n = 3.000 rpm, p_m = 60 kPa, T_m = 310 K, η_v = 0,85: ṁ_a = (60 × 0,002 × 0,85 × 3.000) / (120 × 0,287 × 310) = 306 / 10.676,4 = 0,02866 kg/s (28,66 g/s). Latihan: hitung ulang jika T_m naik menjadi 340 K.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan gas ideal kering; pada kondisi kelembaban tinggi atau EGR aktif, faktor koreksi fraksi gas sisa harus ditambahkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A dan termodinamika gas ideal. Menghubungkan ke Subbab 2C (efisiensi volumetrik). Sumber: Heywood (2018); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan temperatur dalam °C langsung ke rumus speed-density tanpa konversi ke Kelvin, atau mencampur kPa gauge dengan kPa absolut.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Efisiensi Volumetrik dan Peta Beban Udara</h3></summary>
  <p><strong>Catatan:</strong> Konsep peta efisiensi volumetrik dua dimensi sebagai fungsi putaran mesin dan rasio tekanan manifold terhadap tekanan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketergantungan efisiensi volumetrik η_v terhadap n dan p_m serta dampaknya terhadap estimasi torsi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengaruh resonansi saluran masuk, timing katup (VVT), dan hambatan filter terhadap puncak η_v.</li>
    <li>Struktur peta lookup 2D η_v(n, p_m) di dalam model kontrol EMS.</li>
    <li>Perbedaan η_v atmosferik (tipikal 0,75–0,95 pada WOT) terhadap mesin turbocharger (dapat melampaui 1,0 pada basis udara lingkungan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>η_v = m_a_aktual / (ρ_a_ref · V_d), ρ_a_ref = densitas udara referensi (kg/m³), V_d = volume langkah total (m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa udara per silinder per siklus: m_cyl = (ṁ_a · 120) / (n · N_sil), lalu evaluasi η_v terhadap densitas referensi ρ_a_ref = p_ref / (R · T_ref).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ṁ_a = 28,66 g/s pada mesin 4-silinder 3.000 rpm: m_cyl = (0,02866 × 120) / (3.000 × 4) = 0,0002866 kg (286,6 mg/siklus). Latihan: hitung m_cyl jika ṁ_a = 80 g/s pada 5.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi desain geometri intake manifold atau simulasi aliran gelombang 1D secara penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B. Menghubungkan ke Bab 12 (kontrol boost) dan Bab 17 (kalibrasi peta). Sumber: Heywood (2018); Stone (2012).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai η_v konstan tunggal di seluruh rentang putaran sehingga campuran meleset di putaran rendah dan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Tekanan Barometrik dan Ketinggian Operasi</h3></summary>
  <p><strong>Catatan:</strong> Peran sensor BAP/barometrik dalam mengoreksi estimasi aliran udara, target boost, dan proteksi overspeed turbocharger di dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan densitas udara akibat ketinggian dan menjelaskan respons adaptasi EMS.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan ketinggian elevasi terhadap penurunan tekanan atmosfer standar (ISA).</li>
    <li>Pengukuran tekanan barometrik langsung (sensor BAP terpisah) dibanding pembaruan saat kunci kontak ON/WOT.</li>
    <li>Dampak tekanan rendah terhadap koreksi injeksi open-loop dan batas rasio tekanan kompresor turbocharger.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_atm = tekanan atmosfer (kPa), h_elev = elevasi (m), T_0 = 288,15 K, p_0 = 101,325 kPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan atmosfer standar troposfer: p_atm = p_0 · (1 − 2,25577×10⁻⁵ · h_elev)^5,25588.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada elevasi 2.000 m, p_atm ≈ 101,325 × (1 − 0,045115)^5,25588 ≈ 79,5 kPa (~21,5% lebih rendah daripada permukaan laut). Jika EMS tidak mengoreksi pada mode speed-density open-loop, bahan bakar menjadi terlalu kaya. Latihan: hitung p_atm pada elevasi 1.000 m.</p>
  <h4>Batas Cakupan</h4><p>Rumus ISA mengasumsikan profil temperatur standar dan tidak menggantikan pengukuran sensor tekanan lokal saat terjadi anomali cuaca ekstrem.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B–2C. Menghubungkan ke Bab 12 (batas rasio tekanan turbocharger) dan Bab 16 (diagnostik). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan parameter koreksi barometrik terkunci pada 101,3 kPa saat mendiagnosis kehilangan daya mesin di daerah pegunungan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang MAF–MAP dan Deteksi Kebocoran Udara</h3></summary>
  <p><strong>Catatan:</strong> Strategi plausibilitas EMS yang membandingkan bacaan langsung MAF terhadap estimasi speed-density MAP untuk menangkap kerusakan sensor atau kebocoran vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur pemeriksaan silang MAF dan MAP guna membedakan kegagalan sensor dari kebocoran udara fisik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Definisi selisih residu antara ṁ_a_MAF dan ṁ_a_MAP pada kondisi tunak.</li>
    <li>Tanda khas kebocoran udara pasca-MAF: MAF rendah pada idle tetapi mendekati normal pada beban tinggi.</li>
    <li>Tanda khas kontaminasi MAF: penyimpangan proporsional pada seluruh rentang aliran atau koreksi bahan bakar positif konsisten.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>r_air = (ṁ_a_MAF − ṁ_a_MAP) / ṁ_a_MAP (×100%), ambang toleransi diagnostik tipikal |r_air| (bervariasi per pabrikan, misal 10–15%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r_air pada tiga titik uji (idle, 2.000 rpm tanpa beban, 3.000 rpm beban sedang). Bandingkan pola residu bersama nilai STFT/LTFT (Bab 16) sebelum mengganti komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada idle ṁ_a_MAF = 1,9 g/s dan ṁ_a_MAP = 2,6 g/s (r_air = −26,9%) namun pada 3.000 rpm beban sedang r_air hanya −3,1%, pola ini sangat mengindikasikan kebocoran vakum kecil di hilir MAF. Latihan: interpretasikan kasus r_air = −18% di ketiga titik uji.</p>
  <h4>Batas Cakupan</h4><p>Nilai ambang numerik diagnostik bersifat ilustratif; verifikasi batas DTC resmi pabrikan (seperti P0101/P0106) pada manual servis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A–2D. Menghubungkan ke Bab 14 (DTC) dan Bab 16 (fuel trim). Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sensor MAF ketika muncul kode plausibilitas tanpa melakukan uji asap (smoke test) untuk kebocoran intake.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sensor Temperatur dan Posisi Sudut: IAT, ECT, CKP, dan CMP</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sensor termistor NTC untuk udara masuk dan cairan pendingin, serta sensor posisi dan kecepatan poros engkol/nok (induktif VR dan Hall-effect) untuk sinkronisasi siklus 720 derajat pada mesin 4-langkah.</p>
  <details>
  <summary><h3>A. Sensor Temperatur Cairan Pendingin (ECT) dan Udara Masuk (IAT)</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik termistor koefisien temperatur negatif (NTC), rangkaian pembagi tegangan, dan implikasi terhadap kompensasi bahan bakar serta pengapian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan resistansi-temperatur termistor NTC secara konseptual dan memetakan peran ECT/IAT pada kontrol mesin.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sifat fisik termistor NTC: resistansi turun secara eksponensial saat temperatur meningkat.</li>
    <li>Perbedaan konstanta waktu respons termal antara sensor IAT (di jalur udara) dan ECT (tercelup pendingin).</li>
    <li>Pengaruh langsung ECT terhadap pengayaan start dingin, target putaran idle, dan aktivasi kipas radiator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R(T) = resistansi termistor (Ω), R_0 = resistansi referensi pada T_0 (K), β = parameter material termistor (K), U_sig = tegangan keluaran pembagi tegangan (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model Beta NTC: R(T) = R_0 · exp[β · (1/T − 1/T_0)]. Tegangan pembagi: U_sig = U_ref · R(T) / (R_pullup + R(T)).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R_0 = 2.500 Ω pada T_0 = 298,15 K (25 °C) dan β = 3.500 K, maka pada 85 °C (358,15 K): R = 2.500 × exp[3.500 × (1/358,15 − 1/298,15)] ≈ 350 Ω. Dengan U_ref = 5 V dan R_pullup = 2.000 Ω, U_sig turun dari 2,78 V ke 0,74 V. Latihan: hitung R dan U_sig pada 0 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan rangkaian ADC internal ECU maupun proteksi ESD pada level silikon.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan 2B. Menghubungkan ke Bab 8 (pengayaan dingin) dan Bab 14 (diagnostik sirkuit sensor). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Salah membaca hubungan tegangan-temperatur: mengira sensor ECT putus (resistansi tak hingga, U_sig ≈ 5 V) selalu terbaca &#x27;panas&#x27; oleh ECU.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Posisi Poros Engkol (CKP): Induktif (VR) vs Hall-Effect</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan prinsip pembangkitan pulsa magnetik variabel (VR) dan sensor Hall-effect digital pada roda gigi target (reluctor wheel) seperti 60−2 atau 36−1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik gelombang keluaran sensor VR dan Hall serta menjelaskan fungsi gigi yang hilang (missing tooth).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sensor induktif (VR): tegangan AC sebanding dengan laju perubahan fluks magnetik sehingga amplitudo membesar seiring rpm.</li>
    <li>Sensor Hall-effect: keluaran gelombang kotak digital dengan amplitudo konstan bahkan mendekati 0 rpm.</li>
    <li>Identifikasi titik referensi TDC (Top Dead Center) dari pola missing tooth pada roda pemicu (misal 60−2 = 58 gigi fisik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>z_nom = jumlah posisi gigi nominal per putaran (misal 60), Δθ_gigi = resolusi sudut dasar (°CA) = 360° / z_nom, f_CKP = frekuensi pulsa (Hz) = n · z_nom / 60.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada roda 60−2: setiap gigi mewakili 6°CA (celah 2 gigi hilang = 18°CA antar-tepi jatuh). Frekuensi pulsa rata-rata f_CKP ≈ n · 60 / 60 = n (Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3.000 rpm, roda 60−2 menghasilkan frekuensi pulsa nominal 3.000 Hz (0,333 ms/gigi), sedangkan celah missing tooth berdurasi ~1,0 ms yang terdeteksi sebagai penanda indeks engkol. Latihan: hitung Δθ_gigi dan f_CKP untuk roda 36−1 pada 2.400 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ASIC pengkondisi sinyal atau penyaringan EMC internal ECU.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1C. Menghubungkan ke Subbab 3C (CMP) dan Bab 9 (pengapian). Sumber: Bosch (2022); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah udara (air gap) sensor VR yang terlalu lebar sehingga sinyal lemah saat cranking dingin menyebabkan mesin gagal start.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Posisi Poros Nok (CMP) dan Sinkronisasi Siklus 720 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Peran sensor CMP dalam membedakan langkah kompresi dan langkah buang untuk injeksi sekuensial penuh dan pengapian individual (COP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sensor CKP saja tidak cukup untuk mengidentifikasi fasa 720° pada mesin 4-langkah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Siklus 4-langkah berlangsung 720° engkol (2 putaran engkol = 1 putaran nok).</li>
    <li>Kombinasi pola pulsa CKP (resolusi tinggi) dan status level CMP (identitas paruh siklus) untuk sinkronisasi silinder 1.</li>
    <li>Pemantauan korelasi sudut CKP–CMP sebagai indikator awal peregangan rantai/sabuk timing atau gangguan aktuator VVT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θ_engkol ∈ [0°, 720°), θ_nok = θ_engkol / 2, Δθ_kor = deviasi fasa korelasi CKP–CMP (°CA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola sinkronisasi: saat penanda indeks CKP terdeteksi, baca level logika CMP (tinggi/rendah) untuk menetapkan apakah silinder referensi berada pada langkah kompresi atau buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rantai timing meregang sehingga fasa CMP bergeser 6°CA terlambat relatif terhadap CKP melewati ambang (misal ±4°CA), ECU mencatat DTC korelasi cam/crank (contoh generik P0016). Latihan: jelaskan konsekuensi jika sensor CMP gagal total saat mesin sedang hidup vs saat akan distarter.</p>
  <h4>Batas Cakupan</h4><p>Strategi limp-home tanpa CMP (misal beralih ke injeksi semi-sekuensial) bergantung pada rancangan kalibrasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B. Menghubungkan ke Bab 8 (injeksi sekuensial) dan Bab 14 (DTC korelasi). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Mengganti sensor CKP/CMP akibat kode korelasi tanpa memeriksa ketegangan rantai timing, katup OCV, atau kebersihan oli mesin.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Kecepatan Sudut dan Deteksi Misfire Berbasis Variasi Periode Gigi</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan fluktuasi kecepatan sudut sesaat poros engkol untuk mendeteksi misfire (kegagalan pembakaran) per silinder sesuai kebutuhan OBD-II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip deteksi perlambatan sudut sesaat ketika satu silinder gagal menghasilkan torsi pembakaran.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Setiap pembakaran sukses mempercepat poros engkol secara periodik; kegagalan pembakaran menimbulkan pelambatan relatif.</li>
    <li>Jendela pengukuran sudut (segment time) untuk tiap silinder pada mesin multi-silinder.</li>
    <li>Faktor pengganggu deteksi misfire: jalan bergelombang, getaran drivetrain, dan inersia roda gila.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_seg,k = durasi segmen pembakaran silinder ke-k (ms), ω_k = Δθ_seg / t_seg,k (rad/s), indikator kekasaran putaran (roughness) R_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi deviasi waktu segmen relatif terhadap rata-rata siklus: δt_k = t_seg,k − t_seg,rata. Lonjakan positif δt_k berulang pada indeks silinder tertentu menandakan misfire silinder tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin 4-silinder 2.000 rpm (t_seg rata-rata 15,0 ms), jika silinder #3 misfire sehingga t_seg,3 melonjak ke 15,8 ms sementara silinder lain ~14,7 ms, ECU menaikkan penghitung misfire silinder #3. Latihan: jelaskan mengapa jalan berbatu dapat memicu false positive dan bagaimana sensor percepatan/filter mengatasinya.</p>
  <h4>Batas Cakupan</h4><p>Algoritma adaptasi toleransi produksi roda gigi (flywheel adaptation) dibahas secara konseptual tanpa masuk ke kode numerik pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B–3C. Menghubungkan ke Bab 14 (monitor misfire OBD-II). Sumber: Kiencke &amp; Nielsen (2005); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengira misfire silinder tunggal pasti disebabkan busi/koil tanpa memeriksa kompresi mekanis, injektor, atau kebocoran udara lokal.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pemeriksaan dan Osilogram Dasar CKP, CMP, dan Sensor Temperatur</h3></summary>
  <p><strong>Catatan:</strong> Langkah diagnostik terstruktur menggunakan multimeter digital dan osiloskop otomotif untuk memverifikasi sinyal sensor posisi dan temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang langkah uji bangku/kendaraan yang aman untuk memastikan integritas sensor CKP, CMP, ECT, dan IAT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemeriksaan tegangan referensi 5 V, massa sensor, dan kontinuitas kabel dengan multimeter sebelum mengganti sensor.</li>
    <li>Interpretasi osilogram dasar: amplitudo, simetri pulsa, derau (noise), dan anomali drop-out pada gigi target.</li>
    <li>Uji plausibilitas dingin (cold-soak test): membandingkan pembacaan ECT dan IAT dengan temperatur ruang setelah mesin mati semalaman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U_ref = 5,0 V (±0,1 V), drop-out pulsa (hilangnya gigi akibat retak/serpihan logam), selisih cold-soak |ECT − IAT| tipikal ≤ 3 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan diagnostik: (1) uji cold-soak pada data OBD-II, (2) inspeksi konektor dan air gap, (3) ukur tegangan/resistansi statis, (4) rekam osilogram saat cranking dan putaran sedang.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah parkir 10 jam pada suhu garasi 28 °C, jika scan tool membaca IAT = 29 °C namun ECT = 62 °C, sensor ECT mengalami drift dan harus diuji resistansinya. Latihan: sebutkan ciri visual osilogram saat roda pemicu CKP mengalami kebengkokan (run-out).</p>
  <h4>Batas Cakupan</h4><p>Batas nilai resistansi referensi harus selalu dicocokkan dengan lembar spesifikasi pabrikan kendaraan yang sedang diuji.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A–3D. Menghubungkan ke Bab 16 (analisis live data). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menguji sensor Hall-effect menggunakan ohmmeter seperti sensor VR sehingga berisiko merusak elemen semikonduktor internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sensor Oksigen (Lambda) Sempit dan Lebar (Wideband)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fisika sel elektrokimia zirkonia pada sensor oksigen narrowband (switching) dan sel ganda pada sensor wideband (UEGO/AFR), kebutuhan pemanas listrik internal, serta metode pembacaan sinyal untuk kontrol campuran dan pemantauan katalis.</p>
  <details>
  <summary><h3>A. Sensor Oksigen Zirkonia Narrowband (Switching Sensor)</h3></summary>
  <p><strong>Catatan:</strong> Prinsip pembangkitan tegangan Nernst pada elektrolit padat ZrO2 dan perilaku loncatan tegangan tajam tepat di sekitar λ = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva tegangan-terhadap-lambda sensor O2 narrowband dan keterbatasannya di luar titik stoikiometris.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Struktur sel elektrokimia zirkonia dioksida (ZrO2) berlapis platina yang membandingkan gas buang terhadap udara referensi.</li>
    <li>Loncatan tegangan tajam dari ~0,1 V (miskin, λ &gt; 1) menuju ~0,9 V (kaya, λ &lt; 1) di dekat λ = 1.</li>
    <li>Alasan narrowband sangat efektif sebagai detektor titik stoikiometris namun tidak akurat untuk mengukur λ = 0,80 atau λ = 1,20.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U_Nernst = (R_g · T / (4F)) · ln(p_O2,ref / p_O2,gas), dengan R_g = 8,314 J/(mol·K), F = 96.485 C/mol, T = temperatur elemen (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi operasional sel ~650 °C (923 K), perbedaan orde besaran p_O2 antara campuran kaya dan miskin menghasilkan tegangan keluaran tipikal 0,1 V (miskin) hingga 0,9 V (kaya), melintasi ~0,45 V di sekitar λ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tegangan sensor upstream berosilasi teratur antara 0,15 V dan 0,85 V sekitar 1–2 Hz pada beban tunak, EMS sedang berhasil mempertahankan campuran di sekitar stoikiometris. Latihan: jelaskan mengapa sensor narrowband tidak cocok untuk mengatur campuran kaya WOT sebesar AFR 12,5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika difusi pori platina atau degradasi kimia elektrolit secara mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A. Menghubungkan ke Subbab 4B (wideband) dan Bab 11 (kontrol lambda). Sumber: Guzzella &amp; Onder (2010); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan pembacaan 0,9 V pada sensor narrowband sebagai ukuran pasti AFR 12,0; tegangan tersebut hanya memberi informasi bahwa campuran lebih kaya dari stoikiometris.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Oksigen Wideband (UEGO / Air-Fuel Ratio Sensor)</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi sel ganda (sel Nernst + sel pompa oksigen) yang memungkinkan pengukuran linier rasio udara-bahan bakar pada rentang lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip arus pompa (I_p) pada sensor wideband dan mengonversi sinyal arus/lambda ke AFR.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ruang difusi pengukuran yang dipertahankan tepat pada λ = 1 oleh arus pompa oksigen I_p.</li>
    <li>Arah dan besar arus I_p: nol pada λ = 1, positif saat campuran miskin (memompa O2 keluar), negatif saat kaya (memompa O2 masuk).</li>
    <li>Keunggulan wideband untuk kontrol start cepat, transien beban, beban penuh (WOT), serta mesin lean-burn/diesel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_p = arus pompa oksigen (mA), λ = 1 + k_p · I_p (pendekatan konseptual linier terhadap fraksi oksigen/kelebihan bahan bakar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan kendali: gunakan wideband apabila target λ menyimpang jauh dari 1,0 (misal 0,82–0,88 pada beban tinggi turbo atau 1,05–1,4 pada mode irit/diesel).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bensin turbocharger saat WOT, target λ = 0,84 (AFR ≈ 12,35) dapat dipantau dan dikendalikan secara tertutup menggunakan sensor wideband, sesuatu yang tidak dimungkinkan oleh sensor narrowband. Latihan: hitung AFR ekuivalen untuk λ = 0,86 dan λ = 1,10 (bensin AFR_stoik = 14,7).</p>
  <h4>Batas Cakupan</h4><p>Persamaan kalibrasi resistor trim (R_cal) internal spesifik tiap pabrikan sensor tidak dirinci di sini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Menghubungkan ke Bab 11 (kontrol lambda linier) dan Bab 17 (kalibrasi). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus konversi tegangan narrowband (0,1–0,9 V) ketika membaca data sensor wideband yang direpresentasikan dalam mA, λ, atau tegangan ekuivalen 0–5 V.</p>
  </details>
  <details>
  <summary><h3>C. Pemanas Internal (Heated O2 Sensor) dan Waktu Light-Off</h3></summary>
  <p><strong>Catatan:</strong> Peran elemen pemanas keramik PWM dalam membawa sel zirkonia ke temperatur operasi &gt;300 °C lebih cepat dan menjaganya saat idle dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan kontrol pemanas O2 sensor dan risiko termal akibat kondensasi air pada awal start.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Elektrolit ZrO2 baru menghantar ion oksigen secara efektif pada temperatur kerja tinggi (~300–350 °C minimum, optimal ~650–780 °C).</li>
    <li>Kontrol duty cycle pemanas berbasis estimasi temperatur gas buang untuk menghindari thermal shock dari uap air yang mengembun.</li>
    <li>Kontribusi pemanasan cepat sensor terhadap penurunan emisi cold-start siklus uji homologasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d_heat = duty cycle pemanas PWM (%), R_heat = resistansi elemen pemanas (Ω), P_heat = U_bat² · d_heat / R_heat (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tegangan baterai U_bat = 13,5 V dan R_heat = 6,0 Ω pada duty cycle 50%, maka daya pemanas rata-rata P_heat = (13,5² × 0,5) / 6,0 = 15,2 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada start dingin, ECU menunda daya pemanas maksimum selama beberapa detik pertama (dew-point delay) agar tetesan air kondensasi tidak meretakkan elemen keramik. Latihan: hitung daya pemanas saat d_heat = 80% dan U_bat = 14,0 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol PID pemanas tingkat firmware di dalam IC pengemudi sensor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A–4B. Menghubungkan ke Bab 11 (transisi ke closed-loop) dan Bab 14 (DTC sirkuit pemanas). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sensor O2 rusak hanya karena lampu MIL menyala pada kode sirkuit pemanas tanpa memeriksa sekering, relai, dan resistansi heater.</p>
  </details>
  <details>
  <summary><h3>D. Peran Sensor Upstream (B1S1) dan Downstream (B1S2)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan fungsi sensor sebelum katalis untuk kontrol campuran aktif dan sensor sesudah katalis untuk pemantauan efisiensi penyimpanan oksigen (OSC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pola gelombang normal sensor upstream dibanding downstream pada katalis tiga arah yang sehat dan yang terdegradasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sensor upstream (Bank 1 Sensor 1): merespons cepat perubahan injeksi dan menjadi umpan balik utama kontrol lambda.</li>
    <li>Sensor downstream (Bank 1 Sensor 2): sinyal relatif stabil (~0,6–0,7 V pada narrowband) ketika kapasitas oksigen katalis sehat.</li>
    <li>Indikasi penurunan efisiensi katalis: gelombang downstream mulai meniru frekuensi dan amplitudo sensor upstream.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>OSC = Oxygen Storage Capacity katalis, rasio switching r_sw = f_downstream / f_upstream (nilai kecil menunjukkan katalis efektif meredam fluktuasi O2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva tegangan upstream dan downstream pada kondisi tunak (misal 2.000–2.500 rpm tanpa beban berlebih): nilai rasio switching dan amplitudo untuk menilai kondisi katalis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika B1S1 berosilasi 0,15–0,85 V pada 1,2 Hz dan B1S2 stabil di 0,68 V (r_sw ≈ 0), kapasitas oksigen katalis masih baik. Jika B1S2 ikut berosilasi 0,2–0,8 V pada 1,0 Hz (r_sw ≈ 0,83), efisiensi katalis turun drastis (pemicu DTC seperti P0420). Latihan: sebutkan dua kebocoran mekanis yang dapat memicu pembacaan P0420 palsu.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kimia reaksi katalitik tiga arah dan penuaan termal washcoat dijelaskan lebih dalam pada buku emisi/katalis terpisah (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Menghubungkan ke Bab 11 (trim lambda sekunder) dan Bab 14 (monitor katalis). Sumber: Guzzella &amp; Onder (2010); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengganti katalis konverter yang mahal saat muncul DTC efisiensi rendah tanpa memastikan tidak ada kebocoran pipa knalpot sebelum sensor downstream.</p>
  </details>
  <details>
  <summary><h3>E. Kontaminasi, Respons Lambat (Sluggish Sensor), dan Pemalsuan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme penurunan performa sensor O2 akibat keracunan silikon, timbal, atau fosfat serta dampak kebocoran knalpot terhadap pembacaan palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala degradasi respons sensor lambda dari waktu transisi lean-to-rich dan rich-to-lean.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Racun sensor umum: uap silikon dari sealant RTV non-sensor-safe, timbal pada bahan bakar tercemar, serta abu/fosfat dari konsumsi oli berlebih.</li>
    <li>Degradasi waktu respons (transition time) membuat frekuensi osilasi turun dan emisi NOx/HC meningkat.</li>
    <li>Efek kebocoran knalpot di dekat sensor: udara luar tersedot masuk sehingga sensor membaca miskin palsu dan ECU memperkaya campuran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_LR = waktu transisi dari miskin (misal 0,2 V) ke kaya (0,8 V) dalam ms; t_RL = waktu transisi kaya ke miskin (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa respon cepat dengan menaikkan putaran atau memberi gangguan campuran singkat (propana/penutupan vakum aman) dan ukur t_LR serta t_RL pada osiloskop/scan tool berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor narrowband sehat umumnya memiliki t_LR dan t_RL di bawah ~100–150 ms; bila melambat menjadi &gt;300 ms, kontrol lambda menjadi lamban. Latihan: uraikan dampak kebocoran gasket exhaust manifold di hulu B1S1 terhadap nilai LTFT dan bau gas buang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pengujian bangku bahan bakar kimia untuk mengukur konsentrasi racun secara laboratorium.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A–4D. Menghubungkan ke Bab 16 (diagnostik fuel trim). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Memakai lem silikon RTV rumah tangga di sekitar intake/exhaust yang melepaskan silika saat panas dan melapisi permukaan sensor O2 secara permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sensor Ketukan (Knock), Posisi Pedal, dan Diagnostik Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sensor getaran piezoelektrik untuk deteksi ketukan pembakaran, potensiometer/Hall ganda untuk posisi pedal gas dan katup gas (redundansi keselamatan), serta prinsip umum validasi rentang sinyal sensor pada EMS.</p>
  <details>
  <summary><h3>A. Sensor Ketukan (Knock Sensor) Piezoelektrik dan Jendela Deteksi</h3></summary>
  <p><strong>Catatan:</strong> Prinsip pembangkitan muatan listrik piezoelektrik oleh getaran blok silinder pada frekuensi resonansi ketukan pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja sensor knock dan mengapa EMS hanya menganalisis sinyalnya pada jendela sudut engkol tertentu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Resonansi tekanan pembakaran tidak normal (detonasi) di dalam ruang bakar yang merambat ke blok mesin (umumnya ~5–15 kHz bergantung bore silinder).</li>
    <li>Jendela pengukuran sudut (knock window, misalnya 10° hingga 60° setelah TDC) untuk mengabaikan derau mekanis penutupan katup.</li>
    <li>Penyaringan bandpass digital guna mengisolasi frekuensi karakteristik ketukan silinder.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>f_knock ≈ c_s / (π · B) (estimasi mode melingkar orde dasar), c_s = kecepatan suara gas terbakar (m/s), B = diameter silinder (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gas terbakar panas (c_s ≈ 950–1.050 m/s) dan diameter silinder B = 0,086 m: mode dasar f_knock ≈ 1.000 / (π × 0,086) ≈ 3,7 kHz (dengan harmonik/mode radial yang sering terukur di 6–12 kHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah mesin berdiameter 86 mm menunjukkan puncak getaran tajam tepat di 25° setelah TDC pada frekuensi resonansi ketukan, ECU mengenali itu sebagai knock dan memundurkan pengapian silinder tersebut. Latihan: hitung perkiraan mode dasar f_knock untuk mesin berdiameter 75 mm dengan c_s = 1.000 m/s.</p>
  <h4>Batas Cakupan</h4><p>Persamaan frekuensi merupakan pendekatan akustik silinder ideal; lokasi pemasangan baut sensor pada blok tetap menentukan fungsi transfer mekanis aktual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3B–3C. Menghubungkan ke Bab 9 (kontrol pengapian dan retardasi knock). Sumber: Heywood (2018); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut sensor knock dengan torsi berlebihan atau terlalu longgar sehingga mengubah sensitivitas frekuensi dan memicu deteksi ketukan palsu.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Posisi Pedal Gas (APP) Redundan Ganda</h3></summary>
  <p><strong>Catatan:</strong> Alasan keselamatan fungsional di balik penggunaan dua sinyal independen (APP1 dan APP2) pada sistem drive-by-wire.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme redundansi dan pemeriksaan plausibilitas antara dua kanal sensor posisi pedal gas.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Transisi dari kabel gas mekanis ke penginderaan elektronik yang menuntut deteksi gangguan instan.</li>
    <li>Pola keluaran ganda umum: satu kanal bernilai separuh kanal lain (APP2 = 0,5 × APP1) atau dua kurva berlawanan arah (rising-falling).</li>
    <li>Respons keselamatan jika kedua kanal tidak lagi cocok (pembatasan bukaan katup gas / mode limp-home).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U_APP1(α) dan U_APP2(α) sebagai fungsi sudut pedal α ∈ [0°, 100%], selisih plausibilitas δ_APP = |U_APP1 − 2·U_APP2| (untuk konfigurasi rasio 2:1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan toleransi selisih plausibilitas (misal |δ_APP| ≤ 0,25 V). Jika terlampaui melebihi waktu debounce, catat DTC dan batasi target torsi pengemudi.</p>
  <h4>Contoh &amp; latihan</h4><p>Konfigurasi rasio 2:1: pada pedal 0%, APP1 = 0,70 V dan APP2 = 0,35 V; pada 100%, APP1 = 4,00 V dan APP2 = 2,00 V. Jika kabel APP2 korslet ke 5 V sementara APP1 tetap 0,70 V, δ_APP melonjak dan memicu mode aman. Latihan: cek plausibilitas bila APP1 = 2,40 V dan APP2 = 1,18 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar keselamatan fungsional ISO 26262 secara menyeluruh atau desain IC sensor Hall internal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan 1E. Menghubungkan ke Subbab 5C (TPS) dan Bab 7 (ETC). Sumber: Bosch (2022); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu sumber daya 5 V bersama tanpa memeriksa apakah rancangan kendaraan memisahkan pin daya/massa untuk kedua kanal redundan.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Posisi Katup Gas (TPS) pada Electronic Throttle Control</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran posisi sudut aktual pelat katup gas (blade) oleh pasangan TPS1/TPS2 untuk kontrol umpan balik tertutup aktuator ETC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran APP (permintaan pengemudi) dari TPS (realisasi sudut katup gas) pada koordinasi torsi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dua lintasan sinyal berlawanan arah (misal TPS1 naik 0,6→4,4 V, TPS2 turun 4,4→0,6 V) sehingga jumlah tegangannya konstan.</li>
    <li>Penggunaan TPS untuk mengunci adaptasi posisi tertutup penuh (zero-stop learning) dan limp-home spring position.</li>
    <li>Perbedaan peran: pengemudi meminta torsi lewat APP, sedangkan ECU memposisikan pelat gas lewat perbandingan target TPS vs TPS aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U_sum = U_TPS1 + U_TPS2 ≈ U_ref (konstan ≈ 5,0 V untuk pasangan berlawanan simetris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap sampel kontrol, periksa apakah |U_TPS1 + U_TPS2 − U_ref| berada di dalam jendela toleransi (misal ±0,3 V) dan pastikan kedua nilai tidak keluar dari batas klip listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika TPS1 = 1,80 V dan TPS2 = 3,22 V, maka U_sum = 5,02 V (plausibel). Jika TPS1 = 1,80 V dan TPS2 = 4,10 V, U_sum = 5,90 V (tidak plausibel, memicu gangguan korelasi TPS). Latihan: hitung U_TPS2 yang diharapkan jika U_TPS1 = 3,15 V dan U_ref = 5,0 V.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penggerak motor DC dan kendali PID pelat katup gas ditempatkan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5B. Menghubungkan ke Bab 7 (ETC) dan Bab 10 (kontrol idle). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Membersihkan kerak karbon pada throttle body secara paksa tanpa menjalankan prosedur adaptasi ulang (throttle relearn) setelah perakitan.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Rentang Listrik: Short-to-Ground, Short-to-Power, dan Open Circuit</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme deteksi gangguan listrik tingkat dasar yang dipakai EMS untuk memisahkan batas tegangan operasi normal dari kondisi korslet atau putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ambang deteksi low-voltage dan high-voltage pada sensor analog 0–5 V untuk menginterpretasikan kode DTC sirkuit.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Zona penyangga diagnostik: rentang operasi normal sensor tipikal 0,25–4,75 V atau 0,5–4,5 V.</li>
    <li>Batas bawah (&lt;0,1–0,2 V) mengindikasikan korslet ke massa (circuit low); batas atas (&gt;4,8–4,9 V) mengindikasikan korslet ke 5 V atau putus (tergantung pull-up/pull-down).</li>
    <li>Peran resistor pull-up/pull-down dalam menetapkan perilaku fail-safe saat konektor tercabut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang normal [U_min, U_max] ⊂ (0 V, 5 V). Sinyal valid bila U_min ≤ U_sig ≤ U_max selama durasi pemantauan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel keputusan tiga kondisi (circuit low, valid, circuit high) menggunakan nilai tegangan aktual dan tipe rangkaian pull-up (untuk termistor NTC) atau pull-down (untuk sensor tegangan aktif).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor MAP dengan rentang kerja 0,4–4,6 V mengalami kabel sinyal terputus dengan pull-down internal: ECU membaca 0,02 V sehingga memicu DTC &#x27;Circuit Low Input&#x27; (misal P0107). Latihan: bedakan gejala tegangan sensor ECT (pull-up 5 V) saat konektor dicabut vs saat kabel sinyal korslet ke massa.</p>
  <h4>Batas Cakupan</h4><p>Skema pull-up/pull-down dapat berbeda pada sensor berbasis arus atau frekuensi seperti SENT/PSI5.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A dan 5B–5C. Menghubungkan ke Bab 14 (klasifikasi DTC). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan kerusakan internal sensor pada kode &#x27;Circuit Low/High&#x27; tanpa mengecek pin konektor yang longgar, korosi, atau kabel tergesek.</p>
  </details>
  <details>
  <summary><h3>E. Debouncing, Plausibilitas, dan Nilai Substitusi Aman (Default Values)</h3></summary>
  <p><strong>Catatan:</strong> Logika penyaringan waktu (debounce counter) untuk menghindari alarm palsu akibat lonjakan sesaat dan penetapan nilai pengganti saat gangguan terkonfirmasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja counter debounce naik-turun dan mengevaluasi keamanan nilai substitusi sensor.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konsep waktu konfirmasi (qualification time) agar derau elektromagnetik sesaat tidak langsung menyalakan MIL.</li>
    <li>Perbedaan status pending DTC (terdeteksi satu siklus) dan confirmed DTC (terkonfirmasi sesuai kriteria).</li>
    <li>Strategi nilai default aman (misal ECT substitusi 80 °C pasca-start agar tidak memicu pengayaan berlebih saat mesin panas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C_deb = pencacah debounce, ambang konfirmasi C_max, langkah naik Δ+ dan langkah turun Δ−.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan debounce berbasis waktu/kejadian: saat kondisi salah aktif, C_deb ← min(C_deb + Δ+, C_max); saat valid, C_deb ← max(C_deb − Δ−, 0). Gangguan dikonfirmasi saat C_deb = C_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu sampel 20 ms, Δ+ = 1, dan C_max = 25, gangguan harus bertahan kontinu 500 ms sebelum terkonfirmasi. Nilai substitusi ECT dipilih konservatif (~80–90 °C pada mesin hangat) untuk menjaga kipas pendingin tetap aktif. Latihan: hitung waktu konfirmasi jika Δ+ = 2 dan C_max = 40 pada periode sampel 10 ms.</p>
  <h4>Batas Cakupan</h4><p>Aturan jumlah siklus mengemudi (driving cycle) untuk penghapusan MIL bervariasi sesuai regulasi OBD-II/EOBD (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5D. Menghubungkan ke Bab 14 (DTC &amp; freeze frame). Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengira lampu MIL langsung padam begitu kabel sensor yang putus disambung kembali tanpa melewati siklus penyembuhan (healing cycle) atau penghapusan kode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aktuator Injeksi Bahan Bakar: Solenoid, Piezo, dan Kalibrasi Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip kerja aktuator injektor solenoid dan piezoelektrik, perbedaan port fuel injection (PFI) dan injeksi langsung (GDI), karakteristik waktu mati (dead time), serta pengaruh tekanan bahan bakar terhadap laju aliran aktual.</p>
  <details>
  <summary><h3>A. Injektor Solenoid Elektromagnetik dan Tegangan Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Struktur internal injektor solenoid, dinamika arus penarik (pull-in) dan penahan (hold), serta konversi lebar pulsa listrik ke bukaan jarum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tahapan bukaan-tutup injektor solenoid dan membedakan driver saturated (high-impedance) dari peak-and-hold (low-impedance).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gaya elektromagnetik kumparan melawan pegas penutup dan tekanan bahan bakar diferensial.</li>
    <li>Kurva arus khas: lonjakan pembukaan awal diikuti penahanan arus lebih rendah untuk mengurangi panas kumparan.</li>
    <li>Peran induktansi kumparan dan tegangan flyback saat penggerak memutus arus (mempercepat penutupan jarum).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R_inj = resistansi kumparan (Ω), t_p = lebar pulsa listrik total (ms), t_dead = waktu mati/offset (ms), t_eff = t_p − t_dead (lebar pulsa efektif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju aliran siklus tunggal mengikuti hubungan linier di atas wilayah nonlinear rendah: m_f ≈ q_inj · (t_p − t_dead), dengan q_inj = laju aliran massa statis injektor (mg/ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Injektor dengan q_inj = 3,2 mg/ms dan t_dead = 0,8 ms yang diperintah t_p = 4,8 ms menyemprotkan m_f = 3,2 × (4,8 − 0,8) = 12,8 mg/siklus. Latihan: hitung lebar pulsa t_p yang diperlukan untuk menyemprotkan 16,0 mg/siklus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan MOSFET penggerak atau sirkuit boost tegangan tinggi pada level perangkat keras ECU.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Menghubungkan ke Subbab 6C (dead time) dan Bab 8 (strategi injeksi). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan laju aliran injektor saat baterai melemah atau ketika nilai dead time tidak dikoreksi terhadap tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Injektor Piezoelektrik pada Sistem Injeksi Langsung (GDI)</h3></summary>
  <p><strong>Catatan:</strong> Prinsip tumpukan keramik piezoelektrik berkecepatan tinggi yang memungkinkan multi-injeksi presisi per siklus pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan waktu respons, kemampuan split-injection, dan kebutuhan tegangan injektor piezo terhadap solenoid.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Efek piezoelektrik terbalik: pemuaian kristal cepat dalam hitungan puluhan mikrodetik di bawah tegangan penggerak tinggi.</li>
    <li>Kemampuan melakukan beberapa pulsa injeksi (pilot, main, post) dalam satu siklus untuk mengontrol kebisingan dan emisi partikulat.</li>
    <li>Persyaratan keselamatan penanganan: tegangan operasi tinggi (ratusan volt) melarang pembongkaran konektor saat mesin menyala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_resp = waktu respons buka/tutup (µs), n_pulse = jumlah pulsa per siklus pembakaran (misal 2–5 pulsa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan spesifikasi solenoid vs piezo berdasarkan kriteria: tekanan rel maksimum, waktu buka minimum, kestabilan kuantitas kecil (&lt;2 mg), dan kompleksitas diagnostik keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem GDI bertekanan 20–35 MPa, split-injection memungkinkan penyemprotan kecil saat langkah kompresi untuk pendinginan lokal sekaligus menjaga stabilitas pembakaran beban dingin. Latihan: jelaskan dua risiko keselamatan bila teknisi menusuk kabel injektor piezo saat mesin beroperasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur tumpukan keramik atau strategi injeksi diesel common-rail secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Menghubungkan ke Bab 8 (strategi injeksi multi-pulsa). Sumber: Bosch (2022); Stone (2012).</p>
  <h4>Kesalahan umum</h4><p>Menguji injektor piezo dengan memberikan catu daya 12 V langsung seperti injektor solenoid, yang tidak cukup menggerakkan tumpukan atau dapat merusak komponen.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Mati (Dead Time / Latency) dan Koreksi Tegangan Baterai</h3></summary>
  <p><strong>Catatan:</strong> Analisis faktor listrik dan hidraulis yang menyebabkan keterlambatan bukaan jarum injektor serta pemetaan tabel koreksi terhadap tegangan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran kuantitas bahan bakar akibat perubahan tegangan baterai jika tabel latency tidak tepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Komponen dead time: waktu tunda magnetisasi kumparan + inersia jarum saat membuka dikurangi waktu tunda pegas saat menutup.</li>
    <li>Sensitivitas tinggi pada beban rendah/idle ketika t_dead merupakan porsi besar dari total t_p.</li>
    <li>Dampak ketidakcocokan data dead time saat mengganti injektor aftermarket dengan spesifikasi berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_dead(U_bat) = latency injektor (ms) sebagai fungsi tegangan baterai U_bat (V), galat massa bahan bakar δm_f = q_inj · Δt_dead.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel 1D t_dead(U_bat) pada titik tegangan (misal 8 V, 10 V, 12 V, 14 V, 16 V). Evaluasi fraksi kesalahan relatif saat idle: δm_f / m_f = Δt_dead / t_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada idle dengan t_eff = 1,8 ms, kesalahan t_dead sebesar +0,36 ms menghasilkan kelebihan bahan bakar 0,36 / 1,8 = +20%, memaksa LTFT turun tajam. Pada beban tinggi (t_eff = 12 ms), galat yang sama hanya berdampak 3%. Latihan: hitung galat relatif pada t_eff = 2,4 ms bila Δt_dead = −0,24 ms.</p>
  <h4>Batas Cakupan</h4><p>Kurva dead time aktual harus diperoleh dari uji bangku aliran dinamis (flow bench) atau lembar data pabrikan injektor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Menghubungkan ke Bab 11 (fuel trim) dan Bab 17 (kalibrasi injektor). Sumber: Guzzella &amp; Onder (2010); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan koreksi dead time pada tegangan 14 V dengan 12 V sehingga campuran mengurus drastis saat beban kelistrikan besar (AC/lampu) menurunkan tegangan aki.</p>
  </details>
  <details>
  <summary><h3>D. Tekanan Bahan Bakar Diferensial dan Koreksi Aliran Injektor</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh hukum Bernoulli/orifis pada laju aliran injektor ketika tekanan rel dan tekanan manifold berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan kapasitas aliran injektor terhadap perubahan tekanan bahan bakar diferensial.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perbedaan sistem rel return (berpatokan tekanan manifold, Δp konstan) dan sistem returnless (tekanan rel tetap terhadap atmosfer).</li>
    <li>Hubungan akar kuadrat antara laju aliran massa dan beda tekanan melintasi lubang injektor (Δp = p_rail − p_m).</li>
    <li>Penggunaan sensor tekanan rel (FRP) pada sistem GDI untuk mengompensasi fluktuasi pompa tekanan tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Δp = p_rail − p_m (kPa atau bar), q_2 = q_1 · √(Δp_2 / Δp_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor koreksi aliran √(Δp_2 / Δp_1). Pada sistem returnless, saat tekanan manifold turun ke vakum idle, Δp naik sehingga EMS memperpendek lebar pulsa secara otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Injektor berperingkat q_1 = 250 cm³/menit pada Δp_1 = 300 kPa. Bila dioperasikan pada Δp_2 = 400 kPa, aliran baru menjadi q_2 = 250 × √(400 / 300) = 288,7 cm³/menit (+15,5%). Latihan: hitung laju aliran baru jika Δp turun ke 240 kPa.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan koefisien debit orifis konstan dan mengabaikan fenomena kavitasi pada temperatur bahan bakar ekstrem.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A dan 2B. Menghubungkan ke Bab 8 (injeksi) dan Bab 18 (risiko modifikasi tekanan bahan bakar). Sumber: Heywood (2018); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tekanan rel tanpa memperbarui skala aliran injektor di kalibrasi ECU sehingga merusak kontrol loop terbuka dan kapasitas pompa.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Aliran Silinder, Duty Cycle Maksimum, dan Degradasi Injektor</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi batas kerja aman duty cycle injektor (IDC) dan pengaruh ketidakseimbangan aliran atau penyumbatan endapan karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Injector Duty Cycle (IDC) dan menilai kecukupan kapasitas injektor pada putaran dan beban puncak.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Definisi IDC sebagai rasio lebar pulsa total terhadap waktu yang tersedia per siklus 720°.</li>
    <li>Batas praktis rekayasa IDC maksimum (~80–85%) agar katup memiliki waktu menutup dan pendinginan memadai.</li>
    <li>Gejala injektor tersumbat atau bocor (leaking): koreksi fuel trim tidak merata, misfire silinder tertentu, atau start panas sulit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_siklus (ms) = 120.000 / n (untuk mesin 4-langkah), IDC (%) = (t_p / t_siklus) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi IDC pada putaran maksimum (redline): IDC = (t_p · n) / 1.200 (%). Pastikan IDC ≤ 85% dengan cadangan tekanan rel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 6.000 rpm, waktu satu siklus penuh t_siklus = 120.000 / 6.000 = 20,0 ms. Bila lebar pulsa t_p = 15,6 ms, maka IDC = (15,6 / 20,0) × 100% = 78% (masih aman). Jika t_p mencapai 19,2 ms, IDC = 96% (injektor mendekati statis/overload). Latihan: hitung IDC pada 5.500 rpm untuk t_p = 14,0 ms.</p>
  <h4>Batas Cakupan</h4><p>Untuk mesin GDI bertekanan tinggi, batas jendela sudut injeksi sebenarnya lebih sempit daripada 720° penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A–6D. Menghubungkan ke Bab 16 (diagnostik misfire) dan Bab 18 (batas aman tuning). Sumber: Heywood (2018); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan injektor bekerja terus-menerus di IDC &gt;95% pada mesin berinduksi paksa yang memicu kondisi miskin berisiko kerusakan piston.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aktuator Electronic Throttle Control (ETC) dan Katup Kontrol Boost</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kendali elektronik pelat katup gas (ETC/drive-by-wire) beserta fitur keselamatannya, serta aktuator kontrol tekanan boost (wastegate solenoid dan VGT) pada mesin berinduksi paksa.</p>
  <details>
  <summary><h3>A. Konstruksi dan Kendali Posisi Electronic Throttle Control (ETC)</h3></summary>
  <p><strong>Catatan:</strong> Prinsip aktuator motor DC jembatan-H (H-bridge) yang menggerakkan pelat katup gas melawan pegas pengembali mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur umpan balik tertutup ETC dan peran pegas pengembali default pada kondisi tanpa daya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penggerak motor DC dua arah (PWM) untuk membuka dan menutup katup secara cepat.</li>
    <li>Posisi limp-home pegas mekanis (bukaan kecil ~5–10%) saat daya listrik putus agar mesin masih dapat berjalan pelan ke tepi jalan.</li>
    <li>Koordinasi torsi terintegrasi: ETC dapat menutup sedikit meskipun pedal diinjak saat kontrol traksi atau batas putaran aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>e_TPS = TPS_target − TPS_aktual (%), u_ETC = keluaran pengontrol PID menuju sinyal PWM jembatan-H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema umpan balik: hitung galat posisi e_TPS, kompensasi gesekan statis dan gaya pegas (feedforward), lalu batasi arus motor untuk mencegah panas berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pengemudi menginjak pedal stabil 40% namun sistem kontrol stabilitas mendeteksi selip ban, ECU menurunkan TPS_target menjadi 22% sementara sinyal APP tetap 40%. Latihan: jelaskan fungsi pegas pengembali saat terjadi kegagalan daya motor ETC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sirkuit jembatan-H diskrit di level elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5B–5C. Menghubungkan ke Bab 10 (kontrol idle tanpa katup IAC terpisah). Sumber: Bosch (2022); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan posisi pelat katup gas selalu sama persis secara linier dengan persentase injakan pedal gas pengemudi.</p>
  </details>
  <details>
  <summary><h3>B. Adaptasi Batas Nol dan Diagnosa Keterlambatan Aktuator ETC</h3></summary>
  <p><strong>Catatan:</strong> Prosedur kalibrasi otomatis sudut tertutup penuh (lower mechanical stop) dan pemantauan galat pelacakan akibat kerak karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab galat pelacakan (tracking error) pada throttle body dan alasan wajibnya prosedur throttle relearn.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengukuran ulang tegangan TPS1/TPS2 pada posisi tutup penuh melawan gaya pegas.</li>
    <li>Dampak penumpukan kerak karbon pada tepi pelat terhadap aliran udara idle dan beban kontrol integral.</li>
    <li>Keterkaitan gejala idle berayun atau kode P2101/P2111 terhadap macetnya aktuator atau kegagalan adaptasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Δθ_stop = pergeseran sudut nol setelah pembersihan, t_settle = waktu penetapan posisi ke pita ±1% (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap diagnostik: (1) periksa kebersihan bore secara visual, (2) bandingkan TPS_target dan TPS_aktual saat uji sapuan lambat (sweep), (3) jalankan adaptasi ulang sesuai prosedur pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah throttle body dibersihkan dari kerak yang sebelumnya memaksa sudut idle 4,8%, ECU yang belum di-reset tetap membuka di 4,8% sehingga putaran idle melonjak ke 1.400 rpm. Latihan: uraikan perbedaan gejala kegagalan sensor TPS dibanding kemacetan mekanis motor ETC.</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah membuka pelat gas ETC secara paksa menggunakan tangan saat kunci kontak ON karena dapat merusak roda gigi plastik/internal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A. Menghubungkan ke Bab 10 (idle speed control) dan Bab 14 (DTC). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan prosedur adaptasi ulang setelah membersihkan kerak karbon lalu menyimpulkan ECU rusak akibat idle tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Aktuator Wastegate Pneumatik dan Solenoid Kontrol Boost (BCS)</h3></summary>
  <p><strong>Catatan:</strong> Cara kerja solenoid PWM 3-port/2-port yang memodulasi tekanan acuan ke diafragma wastegate untuk mengatur tekanan boost di atas tekanan pegas dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja wastegate duty cycle (WGDC) dan kondisi fail-safe jika solenoid boost mati.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tekanan pegas wastegate (base spring pressure) sebagai batas minimum boost mekanis saat solenoid tidak aktif.</li>
    <li>Fungsi solenoid PWM membuang sebagian tekanan referensi dari jalur aktuator agar katup wastegate menutup lebih lama.</li>
    <li>Konfigurasi koneksi selang yang aman sehingga kegagalan listrik (0% duty cycle) selalu kembali ke tekanan pegas terendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_spring = tekanan buka dasar pegas wastegate (kPa g), WGDC = duty cycle solenoid (%), p_boost = tekanan pengisian (kPa g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat p_boost_target &gt; p_spring, pengontrol umpan balik menaikkan WGDC secara bertahap sambil membatasi laju naik (slew rate) guna mencegah overshoot tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pegas wastegate disetel pada 50 kPa g (0,5 bar) dan target boost adalah 110 kPa g (1,1 bar), ECU menaikkan WGDC (misal ke 55%) untuk menahan katup lebih tertutup. Saat kabel solenoid putus (WGDC = 0%), boost kembali aman ke 50 kPa g. Latihan: jelaskan risiko jika selang referensi tekanan ke wastegate robek atau terlepas.</p>
  <h4>Batas Cakupan</h4><p>Analisis aerodinamika turbin dan peta kompresor turbocharger dibahas pada Buku 19 (Turbocharger dan Supercharger).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B. Menghubungkan ke Bab 12 (kontrol boost) dan Bab 18 (risiko overboost). Sumber: Guzzella &amp; Onder (2010); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menukar selang port solenoid 3-port tanpa memverifikasi skema aliran sehingga gagal ke posisi boost maksimum alih-alih tekanan pegas aman.</p>
  </details>
  <details>
  <summary><h3>D. Aktuator VGT (Variable Geometry Turbine) dan Katup Bypass/BOV</h3></summary>
  <p><strong>Catatan:</strong> Pengantar aktuator pengubah geometri sudu turbin (pneumatik atau elektrik) serta katup pelepas tekanan (recirculation/BOV) saat katup gas menutup cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi pengendalian tekanan lewat sudu VGT dibanding wastegate serta peran katup recirculation pada sensor MAF.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengaturan sudut vane VGT untuk menjaga tekanan gas buang dan kecepatan turbin optimal pada putaran rendah maupun tinggi.</li>
    <li>Risiko lonjakan tekanan mundur (compressor surge) saat katup gas ETC menutup tiba-tiba pada beban tinggi.</li>
    <li>Alasan katup recirculation (diverter valve) wajib mengembalikan udara ke hulu kompresor setelah sensor MAF.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>u_VGT = posisi perintah sudu (%), p_diff = beda tekanan hulu-hilir pelat gas saat deselerasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih topologi katup bypass: gunakan recirculation valve ke hilir MAF pada sistem berbasis MAF agar udara yang sudah terukur tidak terbuang ke atmosfer.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kendaraan berbasis MAF memakai blow-off valve atmosferik murni, setiap kali melepas gas udara terukur terbuang keluar sehingga ECU tetap menyuntikkan bahan bakar berlebih dan campuran menjadi kaya sesaat. Latihan: jelaskan dampak mekanis bila aktuator VGT macet pada posisi sudu tertutup di putaran tinggi.</p>
  <h4>Batas Cakupan</h4><p>Detail aerodinamika garis surge dan choking kompresor berada pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7C dan 2A. Menghubungkan ke Bab 12 (koordinasi torsi turbo). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengganti diverter valve pabrik dengan BOV atmosferik pada mesin berbasis MAF tanpa penyesuaian kalibrasi dan mengabaikan gejala kaya saat perpindahan gigi.</p>
  </details>
  <details>
  <summary><h3>E. Aktuator Pendukung Terkait Emisi: Purge EVAP dan EGR</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan ringkas aktuator pendukung sistem manajemen mesin—katup purge kanister karbon dan katup EGR—sebagai gangguan terukur terhadap campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pembukaan katup purge EVAP dan katup EGR memengaruhi koreksi udara-bahan bakar EMS.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Katup purge EVAP: mengalirkan uap bahan bakar dari tangki ke intake manifold yang langsung menggeser lambda ke arah kaya jika tidak dikompensasi.</li>
    <li>Katup EGR: menggantikan sebagian udara segar dengan gas buang lembam untuk menurunkan temperatur pembakaran puncak dan emisi NOx.</li>
    <li>Dampak kegagalan mekanis (stuck open) kedua katup terhadap stabilitas idle dan nilai fuel trim.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d_purge = duty cycle purge (%), x_EGR = fraksi massa gas buang yang diresirkulasi (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada diagnosis fuel trim ekstrem (negatif besar saat idle), lakukan isolasi dengan menutup sementara jalur EVAP atau memerintahkan d_purge = 0% melalui scan tool untuk memverifikasi sumber uap bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika katup purge macet terbuka penuh saat idle, uap bensin masuk terus-menerus sehingga STFT turun ke −20% dan mesin sulit distarter sesaat setelah mengisi bahan bakar penuh. Latihan: jelaskan mengapa katup EGR yang macet terbuka menyebabkan mesin tersendat pada putaran stasioner.</p>
  <h4>Batas Cakupan</h4><p>Kinetika pembentukan NOx dan perancangan pendingin EGR tidak dibahas mendalam di sini (cakupan Buku 20).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B dan 4A. Menghubungkan ke Bab 11 (kompensasi lambda) dan Bab 16 (diagnostik fuel trim). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan katup EVAP yang macet terbuka tanpa pemeriksaan lalu mengganti injektor bahan bakar karena melihat koreksi LTFT negatif besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Strategi Kontrol Injeksi Bahan Bakar dan Kompensasi Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan estimasi massa udara (Bab 2) dan model injektor (Bab 6) menjadi perhitungan massa bahan bakar dasar, penentuan waktu injeksi terhadap sudut katup masuk, serta kompensasi dinamika lapisan film bahan bakar pada kondisi dingin dan transien.</p>
  <details>
  <summary><h3>A. Perhitungan Massa Bahan Bakar Dasar dan Lebar Pulsa Injeksi</h3></summary>
  <p><strong>Catatan:</strong> Sintesis formula perhitungan massa bahan bakar per silinder dari aliran massa udara dan target lambda menuju lebar pulsa injektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa bahan bakar dan lebar pulsa injektor dasar dari bacaan aliran udara, target lambda, dan karakteristik injektor.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Alur perhitungan feedforward: ṁ_a → massa udara per silinder m_a_cyl → massa bahan bakar m_f_cyl → lebar pulsa t_p.</li>
    <li>Pengaruh faktor koreksi bahan bakar total (c_total) yang mengalikan pengayaan dingin, lambda trim, dan perlindungan termal.</li>
    <li>Transformasi m_f_cyl ke t_p dengan menyertakan dead time injektor t_dead(U_bat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m_a_cyl = (ṁ_a · 120) / (n · N_sil), m_f_cyl = m_a_cyl / (λ_target · AFR_stoik), t_p = (m_f_cyl / q_inj) + t_dead(U_bat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) pastikan semua satuan massa konsisten (mg atau g), (2) hitung m_f_cyl untuk target λ, (3) bagi dengan q_inj (mg/ms) dan tambahkan t_dead (ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder, ṁ_a = 20 g/s pada 2.500 rpm, bensin (AFR_stoik = 14,7), λ_target = 1,0: m_a_cyl = (20 × 120) / (2.500 × 4) = 0,24 g (240 mg). Maka m_f_cyl = 240 / 14,7 = 16,33 mg. Bila q_inj = 3,5 mg/ms dan t_dead = 0,75 ms, t_p = (16,33 / 3,5) + 0,75 = 5,42 ms. Latihan: hitung t_p bila λ_target = 0,88.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi tunak tanpa efek film dinding sementara; koreksi transien ditambahkan di Subbab 8C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A–2B dan 6A–6C. Menghubungkan ke Subbab 8B–8C. Sumber: Guzzella &amp; Onder (2010); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Melakukan penjumlahan faktor koreksi (misal 10% + 15%) secara tidak konsisten alih-alih perkalian rasio berantai pada pemodelan massa bahan bakar.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Sudut Waktu Injeksi (End-of-Injection Timing)</h3></summary>
  <p><strong>Catatan:</strong> Pilihan injeksi sekuensial penuh terhadap katup tertutup atau terbuka, serta perbandingan pengaruhnya terhadap penguapan dan emisi HC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip penetapan sudut akhir injeksi (EOI) pada mesin port fuel injection (PFI) dibanding injeksi langsung (GDI).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada PFI: injeksi menuju katup tertutup pada beban rendah memanfaatkan panas katup untuk mempercepat penguapan bahan bakar.</li>
    <li>Pada beban tinggi PFI: injeksi dapat dimulai lebih awal agar seluruh bahan bakar sempat masuk pada langkah hisap.</li>
    <li>Pada GDI: penyemprotan langsung ke ruang bakar dengan pilihan sudut awal/akhir berbeda untuk homogenisasi atau pendinginan muatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>EOI = End of Injection (°CA sebelum TDC langkah hisap), SOI = Start of Injection = EOI − θ_dur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung durasi sudut injeksi θ_dur (°CA) = (t_p / 1.000) × (360 × n / 60) = 6 × n × t_p / 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk t_p = 5,42 ms pada 2.500 rpm: θ_dur = 6 × 2.500 × 5,42 / 1.000 = 81,3 °CA. Jika EOI ditetapkan pada 360 °CA sebelum TDC pembakaran (saat katup masuk baru mulai membuka), SOI terjadi 81,3 °CA lebih awal. Latihan: hitung θ_dur pada 6.000 rpm bila t_p = 12,0 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas profil cam katup spesifik atau optimasi CFD penyebaran semprotan GDI.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C dan 8A. Menghubungkan ke Bab 6B (GDI). Sumber: Heywood (2018); Stone (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut injeksi bebas digeser tanpa batas; jika terlalu lambat pada PFI beban tinggi, bahan bakar gagal masuk tepat pada siklusnya.</p>
  </details>
  <details>
  <summary><h3>C. Dinamika Film Bahan Bakar (Wall-Wetting) dan Pengayaan Akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Model Tau-X untuk fenomena pengendapan dan penguapan kembali lapisan tipis bahan bakar di dinding saluran masuk saat beban berubah cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mesin membutuhkan pengayaan akselerasi (acceleration enrichment) dan pengurangan saat deselerasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sebagian kecil bahan bakar semprotan PFI (fraksi X) menempel membentuk film cair di dinding port dan baru menguap dengan konstanta waktu τ.</li>
    <li>Saat katup gas dibuka mendadak, tekanan manifold melonjak sehingga bahan bakar tambahan menempel sementara; tanpa kompensasi, campuran langsung mengurus (lean spike).</li>
    <li>Sebaliknya, saat deselerasi cepat lapisan film menguap mendadak sehingga injeksi perlu dipotong sementara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>X = fraksi bahan bakar yang menempel pada film dinding (0 &lt; X &lt; 1), τ = konstanta waktu penguapan film (s), m_wall = massa film di dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model Aquinas/Tau-X diskrit sederhana: m_f_masuk = (1 − X)·m_f_inj + m_wall / τ. Kompensasi akselerasi menyuntikkan pulsa ekstra berbanding lurus dengan laju naik beban (dm_a/dt atau dTPS/dt).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mesin dingin (ECT = 20 °C), fraksi X tinggi dan τ lambat, sehingga injakan pedal cepat memerlukan pengayaan akselerasi jauh lebih besar dibanding saat mesin panas (ECT = 90 °C). Latihan: jelaskan gejala berkendara jika faktor pengayaan akselerasi terlalu kecil vs terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Efek wall-wetting pada sistem GDI berbeda secara fisik karena bahan bakar langsung masuk ke dinding silinder/mahkota piston.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A. Menghubungkan ke Subbab 8D (start dingin). Sumber: Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kompensasi akselerasi permanen ke tabel bahan bakar dasar untuk menutupi keterlambatan respons sensor atau rendahnya pengayaan transien.</p>
  </details>
  <details>
  <summary><h3>D. Pengayaan Start Dingin dan Pemanasan (Warm-Up Enrichment)</h3></summary>
  <p><strong>Catatan:</strong> Strategi pengayaan bahan bakar berjenjang selama cranking, pasca-start, dan pemanasan menuju temperatur kerja nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan teknis antara cranking fuel, after-start enrichment (ASE), dan warm-up enrichment (WUE).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cranking fuel: kompensasi rendahnya kecepatan udara dan minimnya penguapan pada putaran starter.</li>
    <li>After-start enrichment (ASE): tambahan bahan bakar singkat (beberapa detik) segera setelah mesin menyala untuk menjaga stabilitas.</li>
    <li>Warm-up enrichment (WUE): kurva penurunan halus terhadap ECT hingga mencapai faktor 1,00 pada suhu kerja (~80–90 °C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F_WUE(ECT) ≥ 1,00, F_ASE(ECT, t) meluruh dari nilai awal menuju 1,00.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan ketiga faktor selama fase masing-masing: m_f_final = m_f_dasar × F_WUE × F_ASE (saat pasca-start). Pastikan kurva selalu menurun monoton saat ECT naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ECT = 10 °C, contoh kurva ilustratif memberi F_WUE = 1,28 (pengayaan +28%); pada 40 °C turun ke 1,10; dan pada 85 °C mencapai 1,00. Latihan: sebutkan gejala khas jika F_WUE pada 20 °C terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Kualitas volatilitas bahan bakar lokal (musim dingin/panas atau kadar etanol) turut memengaruhi kebutuhan pengayaan start.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A dan 8C. Menghubungkan ke Bab 11 (aktivasi closed-loop). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Menyisakan faktor pengayaan F_WUE &gt; 1,00 pada temperatur kerja normal sehingga sistem closed-loop dipaksa melakukan pemotongan trim negatif konstan.</p>
  </details>
  <details>
  <summary><h3>E. Pemutusan Bahan Bakar Saat Deselerasi (Deceleration Fuel Cut-Off / DFCO)</h3></summary>
  <p><strong>Catatan:</strong> Strategi mematikan injeksi sementara saat kendaraan melambat dengan katup gas tertutup guna menghemat bahan bakar dan menurunkan emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan syarat masuk (entry) dan keluar (exit) DFCO agar efisiensi optimal tanpa membuat mesin mati.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Syarat masuk: TPS tertutup penuh, putaran mesin di atas ambang masuk (misal &gt;1.500 rpm), dan ECT sudah mencapai suhu hangat.</li>
    <li>Syarat keluar: putaran turun mendekati ambang pemulihan (misal 1.100–1.200 rpm) atau pengemudi kembali menginjak pedal gas.</li>
    <li>Histeresis antara ambang masuk dan keluar untuk mencegah efek tersendat (hunting) saat melambat perlahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_in = ambang masuk DFCO (rpm), n_out = ambang keluar/pemulihan DFCO (rpm), Δn_hyst = n_in − n_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi logika: aktifkan DFCO jika (TPS = 0) ∧ (n &gt; n_in) ∧ (ECT &gt; ECT_min); nonaktifkan segera jika (TPS &gt; 0) ∨ (n &lt; n_out).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n_in = 1.600 rpm dan n_out = 1.200 rpm (histeresis 400 rpm), saat melaju turun di 2.200 rpm dengan pedal dilepas, konsumsi bahan bakar jatuh ke 0 g/s dan bacaan lambda menuju miskin penuh hingga putaran turun melewati 1.200 rpm. Latihan: mengapa ambang n_out tidak boleh ditetapkan sama persis dengan putaran idle 750 rpm?</p>
  <h4>Batas Cakupan</h4><p>Pada beberapa mesin modern, proteksi katalis membatasi durasi DFCO agar temperatur katalis tidak turun terlalu rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1D dan 8A. Menghubungkan ke Bab 11 (penghentian sementara integrator lambda). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Mengira pembacaan sensor O2 yang jatuh ke 0,05 V (λ &gt; 1) saat deselerasi sebagai kerusakan pompa bahan bakar atau injektor.</p>
  </details>
  <details>
  <summary><h3>F. Pengayaan Perlindungan Termal Katalis dan Komponen (Component Protection)</h3></summary>
  <p><strong>Catatan:</strong> Strategi pengayaan campuran pada beban tinggi berkepanjangan untuk menurunkan temperatur gas buang guna melindungi katalis tiga arah dan turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pendinginan termal oleh bahan bakar berlebih dan trade-off emisi CO/HC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penguapan dan peningkatan kapasitas panas gas buang pada campuran kaya (λ ≈ 0,80–0,88) menurunkan temperatur gas buang puncak.</li>
    <li>Batas temperatur kritis katalis (tipikal ~900–950 °C) dan roda turbin turbocharger.</li>
    <li>Keterkaitan antara penghapusan proteksi termal yang tidak bertanggung jawab dengan kerusakan permanen katalis/piston.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>EGT = Exhaust Gas Temperature (°C), λ_prot = target pengayaan proteksi (tipikal 0,82–0,88).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan model EGT terestimasi terhadap batas komponen: saat EGT &gt; EGT_ambang, turunkan target λ secara halus menuju λ_prot dan batasi sudut pengapian/boost bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perjalanan menanjak panjang dengan beban penuh, ECU menurunkan target λ dari 1,00 ke 0,84 sehingga gas buang turun puluhan derajat Celsius meski emisi CO sesaat naik. Latihan: uraikan bahaya menonaktifkan perlindungan temperatur katalis saat melakukan tuning jalan raya.</p>
  <h4>Batas Cakupan</h4><p>Nilai batas temperatur aktual bergantung pada material substrat katalis dan paduan roda turbin pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A dan Bab 4. Menghubungkan ke Bab 18 (keselamatan remapping). Sumber: Heywood (2018); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan λ = 1,0 pada beban penuh turbocharger berkepanjangan demi mengejar angka konsumsi semata, yang memicu melelehnya katalis atau piston.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kontrol Sudut Pengapian (Ignition Timing) dan Mitigasi Ketukan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep MBT (Maximum Brake Torque), peta pengapian dasar berdasarkan putaran dan beban, koreksi temperatur, pengapian berbasis model torsi, serta strategi umpan balik retardasi saat sensor ketukan mendeteksi detonasi.</p>
  <details>
  <summary><h3>A. Konsep Maximum Brake Torque (MBT) dan Peta Pengapian Dasar</h3></summary>
  <p><strong>Catatan:</strong> Hubungan antara sudut penyalaan busi sebelum TDC, letak puncak tekanan silinder (LPP), dan pencapaian torsi optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva torsi terhadap sudut pengapian serta mengapa MBT berbeda pada tiap titik putaran dan beban.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sudut pengapian terlalu maju memicu kenaikan tekanan sebelum TDC (rugi kerja negatif); terlalu mundur membuang energi ke gas buang.</li>
    <li>Target fisik klasik: menempatkan pusat pembakaran (CA50) sekitar 8–10° setelah TDC untuk efisiensi termal maksimum.</li>
    <li>Pengaruh putaran tinggi (lebih maju karena waktu rambat api tetap) dan beban tinggi (lebih mundur karena densitas muatan meningkatkan kecepatan api).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θ_ign = sudut pengapian (°BTDC), CA50 = sudut engkol saat 50% bahan bakar terbakar (°ATDC), η_torsi = rasio torsi aktual terhadap torsi MBT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta 2D θ_base(n, L) sebagai titik awal dan verifikasi apakah θ_base dibatasi oleh MBT atau oleh batas ketukan (knock limit).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bensin tipikal di beban ringan 3.000 rpm, θ_base dapat mencapai 32–38° BTDC; pada beban penuh (WOT) putaran yang sama, sudut turun ke ~14–22° BTDC untuk menghindari detonasi dan menjaga posisi puncak tekanan. Latihan: jelaskan mengapa peningkatan putaran dari 1.500 ke 4.500 rpm pada beban sama memerlukan pengapian lebih maju.</p>
  <h4>Batas Cakupan</h4><p>Analisis kurva pelepasan kalor (heat release) Wiebe berada pada cakupan buku dasar pembakaran (Buku 03–04).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3B–3C. Menghubungkan ke Subbab 9B (koreksi) dan 9C (ketukan). Sumber: Heywood (2018); Stone (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin maju sudut pengapian selalu menghasilkan tenaga lebih besar di luar titik MBT atau saat mesin sudah memasuki wilayah knock.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Pengapian terhadap Temperatur, Komposisi Campuran, dan Start</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian sudut pengapian terhadap IAT tinggi, ECT dingin, kelembaban, dan kebutuhan pemanasan cepat katalis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah koreksi pengapian (advance vs retard) untuk menjaga stabilitas pembakaran dan margin ketukan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Temperatur udara masuk (IAT) tinggi meningkatkan risiko detonasi sehingga ECU memundurkan pengapian (IAT retard).</li>
    <li>Pada start dingin pemanasan katalis (cat heating), pengapian sengaja dimundurkan jauh untuk memindahkan panas ke gas buang agar katalis cepat aktif.</li>
    <li>Koreksi dinamis saat bahan bakar beroktan rendah atau campuran sedang diperkaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θ_final = θ_base + Δθ_ECT + Δθ_IAT + Δθ_knock + Δθ_torque (°BTDC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan setiap kontribusi koreksi secara aljabar (positif = lebih maju, negatif = lebih mundur), lalu jepit (clamp) θ_final antara batas minimum stabilitas pembakaran dan batas maksimum keamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika θ_base = 18° BTDC, Δθ_IAT = −3° (udara 60 °C), dan Δθ_knock = −2°, maka θ_final = 13° BTDC. Latihan: tentukan arah dan alasan koreksi pengapian selama 30 detik pertama pemanasan katalis dingin.</p>
  <h4>Batas Cakupan</h4><p>Nilai numerik tabel koreksi sangat bergantung pada geometri ruang bakar dan rasio kompresi mesin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9A dan 3A. Menghubungkan ke Subbab 9C (retardasi knock). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi peta pengapian dasar tanpa memperhatikan tabel kompensasi IAT sehingga mesin aman di pagi dingin tetapi mengalami ketukan di siang panas.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Ketukan Lup Tertutup dan Adaptasi Memori Oktana</h3></summary>
  <p><strong>Catatan:</strong> Strategi reaksi cepat retardasi pengapian per silinder saat knock terdeteksi, pemulihan bertahap, serta adaptasi jangka panjang (knock learning).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pola &#x27;retard cepat, pulih lambat&#x27; pada kontrol ketukan dan membedakan koreksi singkat vs adaptasi jangka panjang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Saat sensor knock mendeteksi detonasi pada silinder tertentu, ECU langsung memundurkan pengapian silinder tersebut beberapa derajat.</li>
    <li>Setelah beberapa siklus bebas ketukan, sudut dipulihkan perlahan kembali ke target agar efisiensi terjaga.</li>
    <li>Jika retardasi berulang secara konsisten (misal karena bensin beroktan lebih rendah), ECU menyimpan nilai offset jangka panjang (octane/knock learned value).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Δθ_step = langkah retardasi cepat (misal −3° per kejadian), Δθ_rec = laju pemulihan lambat (misal +0,2°/siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan algoritma asimetris per silinder: jika knock_flag_k = 1 → θ_corr,k ← max(θ_corr,k − Δθ_step, θ_min); jika bersih selama M siklus → θ_corr,k ← min(θ_corr,k + Δθ_rec, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Δθ_step = −3° dan Δθ_rec = +0,2°/siklus setiap 10 siklus bersih, satu kejadian knock memangkas 3° dan butuh 150 siklus tanpa knock untuk pulih penuh. Latihan: jelaskan keuntungan koreksi per silinder dibanding memundurkan semua silinder sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan filter adaptif DSP pada prosesor sinyal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A dan Subbab 9A–9B. Menghubungkan ke Bab 18 (risiko menonaktifkan sensitivitas knock). Sumber: Guzzella &amp; Onder (2010); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan sensitivitas sensor knock atau mematikan kontrol knock saat remapping untuk &#x27;menghilangkan angka retard&#x27; tanpa mengatasi penyebab detonasi sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Dwell Koil Pengapian dan Kontrol Energi Percikan</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan durasi pengisian arus primer koil (dwell time) terhadap tegangan baterai untuk menjamin energi percikan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan trade-off dwell terlalu pendek (misfire) dibanding terlalu panjang (panas berlebih/kerusakan koil).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan induktif L·dI/dt = U_bat: arus primer membutuhkan waktu lebih lama untuk mencapai target saat tegangan baterai rendah.</li>
    <li>Energi magnetik tersimpan E = ½·L·I_max² menentukan kekuatan loncatan bunga api di bawah tekanan kompresi tinggi.</li>
    <li>Keterbatasan jendela waktu antar-pengapian pada putaran sangat tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_dwell = durasi pengisian koil (ms), L = induktansi primer (mH), I_max = arus primer puncak (A), E = ½·L·I_max² (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan linier awal: t_dwell ≈ (L · I_max) / U_bat (abaikan resistansi kecil). Gunakan tabel kompensasi t_dwell(U_bat) dan pastikan t_dwell &lt; Δt_ign pada redline.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk koil dengan L = 3,5 mH dan target I_max = 8 A: pada U_bat = 14 V diperlukan t_dwell ≈ 2,0 ms; bila aki turun ke 10 V, dibutuhkan ≈ 2,8 ms. Latihan: periksa apakah dwell 3,5 ms masih menyisakan jeda pemulihan aman pada mesin 4-silinder 6.500 rpm (Δt_ign = 4,62 ms).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek saturasi inti magnetik dan resistansi kumparan pada pendekatan rumus cepat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1C dan 3B. Menghubungkan ke Bab 14 (deteksi misfire). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang dwell secara berlebihan pada koil pintar (smart coil) hingga menyebabkan pemutusan termal internal atau kebocoran isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Intervensi Pengapian untuk Koordinasi Torsi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan modulasi sudut pengapian sebagai jalur pengurang torsi super cepat dibanding aktuator udara (ETC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konstanta waktu respons jalur udara (lambat) dan jalur pengapian (cepat) saat perpindahan gigi atau kontrol traksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jalur udara (ETC) terbatas oleh dinamika pengisian volume intake manifold (~100–300 ms).</li>
    <li>Jalur pengapian dapat mengurangi torsi pada siklus pembakaran berikutnya (~10–20 ms).</li>
    <li>Penerapan praktis: peredaman sentakan perpindahan gigi otomatis (torque cut), kontrol putaran idle cepat, dan pencegahan selip ban.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>τ_air = konstanta waktu jalur udara (ms), τ_ign = tunda satu siklus jalur pengapian (ms), ΔT_ret = penurunan torsi akibat retardasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan permintaan pengurangan torsi cepat (&lt;50 ms) ke retardasi pengapian dan perubahan torsi jangka panjang ke bukaan katup gas ETC agar katalis tidak kepanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat transmisi otomatis berpindah naik pada beban tinggi, ECU memundurkan pengapian sementara selama ~120 ms untuk menghaluskan perpindahan tanpa harus menutup penuh throttle body. Latihan: sebutkan dua risiko jika retardasi torsi digunakan terus-menerus dalam waktu lama.</p>
  <h4>Batas Cakupan</h4><p>Koordinasi torsi kendaraan hibrida dan kontrol stabilitas ESP berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A dan 9A. Menghubungkan ke Bab 10 (idle speed control) dan Bab 12 (koordinasi boost). Sumber: Kiencke &amp; Nielsen (2005); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua penurunan tenaga mendadak saat ban selip adalah gangguan mesin padahal berasal dari intervensi torsi normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kontrol Putaran Stasioner (Idle Speed Control) dan Beban Bantu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan arsitektur pengendalian udara idle (katup IAC dibanding ETC), penentuan target putaran berdasarkan temperatur, pengontrol PID dan feedforward beban bantu, serta teknik diagnosis gangguan idle tidak stabil.</p>
  <details>
  <summary><h3>A. Arsitektur Jalur Udara Idle: Katup IAC vs Electronic Throttle Control</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan katup bypass udara stasioner (IAC/ISCV) pada mesin throttle kabel terhadap integrasi penuh lewat motor ETC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme pengaturan udara stasioner pada kedua generasi EMS.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Katup IAC (stepper motor atau solenoid PWM): membuka saluran bypass kecil di sekitar pelat gas tertutup.</li>
    <li>Integrasi ETC modern: tidak lagi memakai katup IAC terpisah; ECU menggeser pelat gas sedikit (misal 2–6%) untuk mengatur udara idle.</li>
    <li>Kelebihan dan titik kerawanan masing-masing (macetnya plunger IAC vs penumpukan kerak pada tepi bore ETC).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ṁ_idle = aliran udara stasioner (g/s), θ_ETC_idle = bukaan sudut idle pada ETC (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis arsitektur pada kendaraan uji sebelum melakukan penyetelan atau pembersihan; jangan menyemprot pelarut ke motor stepper tanpa pengeringan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin throttle kabel lawas, jika putaran idle jatuh saat AC aktif, periksa bukaan duty cycle IAC. Pada mesin ETC modern, amati kenaikan posisi TPS_aktual sebesar 1–2% saat AC aktif. Latihan: sebutkan gejala kegagalan katup IAC yang macet tertutup dibanding macet terbuka.</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya aspek fungsional aktuator idle; detail pengendali posisi ETC dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A–7B. Menghubungkan ke Subbab 10B–10C. Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mencari sekrup penyetel idle mekanis pada mesin modern berbasis ETC dan memutar penyangga stop-screw pabrik yang dapat mengacaukan kalibrasi TPS.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Target Putaran Idle terhadap Temperatur dan Status Beban</h3></summary>
  <p><strong>Catatan:</strong> Peta target putaran idle (n_target) sebagai fungsi ECT, status AC, posisi transmisi (N/P vs D), dan tegangan baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa target putaran idle bervariasi secara dinamis dan tidak selalu tetap pada satu angka tunggal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Idle cepat (fast idle) saat mesin dingin (ECT &lt; 40 °C) guna menjaga stabilitas pembakaran dan mempercepat pemanasan oli/katalis.</li>
    <li>Penaikan target putaran ringan saat kompresor AC menyala atau ketika tegangan baterai turun (beban alternator tinggi).</li>
    <li>Penurunan target ke putaran nominal (misal 650–800 rpm) saat mesin hangat dan transmisi netral.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_target = f(ECT, AC_flag, gear_flag, U_bat) dalam rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel verifikasi 4 kondisi (dingin, hangat netral, hangat AC ON, hangat transmisi D) dan bandingkan terhadap putaran aktual scan tool (±30–50 rpm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh profil tipikal: ECT = 20 °C → 1.250 rpm; ECT = 85 °C netral AC OFF → 720 rpm; AC ON → 820 rpm; transmisi D rem terinjak → 680 rpm. Latihan: mengapa putaran idle tinggi terus pada suhu 85 °C bisa mengindikasikan sensor ECT terbaca dingin?</p>
  <h4>Batas Cakupan</h4><p>Angka spesifik bervariasi per desain mesin dan jumlah silinder.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A dan 10A. Menghubungkan ke Subbab 10C (pengendali PID). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target idle terlalu rendah saat remapping pada mesin ber-camshaft tinggi sehingga mesin sering mati saat memutar kemudi atau menyalakan AC.</p>
  </details>
  <details>
  <summary><h3>C. Kontrol Umpan Balik PID dan Feedforward Beban Bantu</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi aksi feedforward (antisipasi beban sebelum putaran jatuh) dengan pengontrol umpan balik proporsional-integral-derivatif (PID) pada udara dan pengapian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran masing-masing komponen P, I, D dan feedforward dalam menstabilkan putaran idle.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Feedforward beban: ECU langsung menambah bukaan udara sesaat sebelum atau tepat saat kompresor AC/kipas/power steering aktif.</li>
    <li>Komponen Proporsional (P) &amp; Derivatif (D): meredam osilasi cepat; sering dibantu oleh modulasi sudut pengapian cepat.</li>
    <li>Komponen Integral (I): menghapus selisih tunak (steady-state error) akibat perubahan gesekan atau keausan throttle.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>e_n = n_target − n_aktual (rpm), u_PID = K_p·e_n + K_i·∫e_n dt + K_d·(de_n/dt) + u_FF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pembatasan integrator (anti-windup) agar nilai I tidak menumpuk berlebihan saat pengemudi menaikkan gas atau ketika udara bocor melebihi batas aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kopling kompresor AC menerima perintah ON, feedforward menambah target udara sebesar +1,2 g/s sekaligus memajukan pengapian +2° sehingga putaran hanya bergeser &lt;30 rpm alih-alih jatuh 180 rpm. Latihan: jelaskan gejala berkendara jika gain K_p terlalu besar pada kontrol idle.</p>
  <h4>Batas Cakupan</h4><p>Penurunan teori stabilitas Nyquist/Bode berada pada buku Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9E dan 10B. Menghubungkan ke Subbab 10D (adaptasi). Sumber: Guzzella &amp; Onder (2010); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan penguatan integral besar tanpa memperbaiki kebocoran vakum mekanis, yang menyebabkan idle terus berayun (hunting).</p>
  </details>
  <details>
  <summary><h3>D. Adaptasi Aliran Udara Idle dan Kompensasi Penuaan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Pembelajaran jangka panjang (idle air learned value) oleh EMS untuk menjaga bukaan nominal meski terjadi pengotoran throttle atau perubahan gesekan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan interaksi antara koreksi udara idle cepat (short-term) dan nilai adaptasi tersimpan (long-term).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nilai pembelajaran disimpan dalam memori non-volatil (KAM/EEPROM) agar tidak perlu belajar ulang setiap kali start.</li>
    <li>Indikator masalah mekanis: jika nilai adaptasi idle terus mendekati batas atas/bawah maksimum.</li>
    <li>Efek pelepasan aki (battery disconnect) yang menghapus adaptasi sementara hingga siklus belajar ulang selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>u_total = u_base + u_PID + u_learn (dalam % bukaan atau g/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati nilai adaptasi setelah pembersihan throttle body: lakukan idle relearn hingga mesin hangat agar u_learn kembali dekat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Throttle body yang berkerak memaksa u_learn naik dari +0,1 g/s ke +1,4 g/s agar idle tidak mati. Begitu kerak dibersihkan tanpa reset, idle langsung naik hingga u_learn perlahan turun kembali. Latihan: sebutkan perbedaan nilai u_learn tinggi positif (aliran terhambat) vs negatif (ada kebocoran udara).</p>
  <h4>Batas Cakupan</h4><p>Prosedur khusus pedal/kunci untuk memicu idle relearn bervariasi antar-merek kendaraan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10C dan 7B. Menghubungkan ke Bab 16 (analisis live data). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kebocoran vakum ketika mesin bergetar sesaat setelah aki diganti padahal ECU hanya sedang membangun ulang nilai adaptasi idle.</p>
  </details>
  <details>
  <summary><h3>E. Alur Diagnostik Terstruktur: Idle Tinggi, Rendah, dan Berayun (Hunting)</h3></summary>
  <p><strong>Catatan:</strong> Metodologi pemecahan masalah sistematis untuk membedakan akar penyebab gangguan idle mekanis, sensor, maupun aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan pemeriksaan logis untuk mengisolasi sumber gangguan idle tidak stabil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Idle terlalu tinggi konstan: periksa kebocoran vakum pasca-throttle, katup PCV/EVAP macet terbuka, atau ECT terbaca dingin.</li>
    <li>Idle terlalu rendah/mati saat beban aktif: periksa throttle kotor, drop tegangan aki/alternator, atau kegagalan sinyal permintaan AC.</li>
    <li>Idle berayun (hunting): periksa kebocoran udara besar yang memicu pemotongan DFCO berulang atau osilasi kontrol lambda/idle.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar parameter pantau wajib: n, n_target, TPS/IAC %, ECT, MAF/MAP, STFT/LTFT, dan status sakelar beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) pastikan tidak ada kode DTC aktif, (2) bandingkan n terhadap n_target, (3) periksa apakah fuel trim positif besar (tanda kebocoran udara), (4) uji isolasi selang vakum/EVAP.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila n berayun antara 700–1.100 rpm dengan STFT +22% dan MAF terlalu rendah pada idle, curigai kebocoran vakum besar di selang booster rem atau gasket intake sebelum menyentuh kalibrasi. Latihan: susun daftar tiga pemeriksaan pertama untuk gejala idle turun ke 450 rpm hanya ketika AC dinyalakan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pembersihan komponen dan uji asap mengikuti standar keselamatan bengkel umum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A–10D dan Bab 2–5. Menghubungkan ke Bab 16 (diagnosis live data). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengganti sensor posisi gas, IAC, dan MAF sekaligus tanpa mencatat bukti data langsung sehingga penyebab asli tidak pernah teridentifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kontrol Rasio Udara-Bahan Bakar Lup Tertutup (Closed-Loop Lambda)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pengendalian umpan balik stoikiometris menggunakan sensor O2 narrowband (pengendali PI switching) dan wideband (pengendali linier), waktu tunda transportasi gas buang, trim bahan bakar jangka pendek/panjang (STFT/LTFT), serta koreksi lambda sekunder pasca-katalis.</p>
  <details>
  <summary><h3>A. Pengendali PI Berbasis Sensor Narrowband (Limit-Cycle Control)</h3></summary>
  <p><strong>Catatan:</strong> Prinsip osilasi terkendali (dithering) di sekitar λ = 1 oleh pengontrol proporsional-integral dengan umpan balik biner kaya/miskin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sinyal sensor O2 narrowband yang sehat selalu berosilasi teratur saat closed-loop aktif.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengontrol hanya mengetahui apakah campuran lebih kaya atau lebih miskin dari λ = 1, bukan besar selisihnya.</li>
    <li>Langkah lompat proporsional (P-jump) membalik arah koreksi segera saat sinyal melewati ambang ~0,45 V.</li>
    <li>Kemiringan integral (I-ramp) menggeser bahan bakar perlahan hingga titik balik berikutnya tercapai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>c_λ = faktor pengali koreksi lambda, P_jump = langkah lompat proporsional (misal ±0,02), K_i = laju ramp integral (%/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat sinyal O2 turun di bawah 0,45 V (miskin): tambahkan +P_jump lalu naikkan c_λ dengan laju +K_i; saat naik di atas 0,45 V (kaya): kurangi −P_jump lalu turunkan c_λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban jelajah 2.500 rpm, P_jump = ±1,5% dan K_i = 4%/s menjaga osilasi lambda dalam pita sempit ±2% di sekitar stoikiometris agar katalis tiga arah bekerja di atas 95% efisiensi konversi. Latihan: jelaskan efek bila P_jump terlalu besar terhadap stabilitas dan emisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain pengendali optimal H∞/MPC untuk rasio udara-bahan bakar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A dan 8A. Menghubungkan ke Subbab 11B (wideband). Sumber: Guzzella &amp; Onder (2010); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal sensor narrowband yang datar di 0,45 V saat mesin panas adalah tanda campuran sempurna, padahal bisa jadi sensor putus atau belum aktif.</p>
  </details>
  <details>
  <summary><h3>B. Pengendali Lambda Linier Berbasis Sensor Wideband (UEGO)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan galat kontinu e_λ = λ_target − λ_aktual pada pengendali umpan balik untuk mengatur target stoikiometris maupun campuran kaya/miskin terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan kendali lambda wideband dibanding narrowband pada transien dan beban penuh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sensor wideband memberi magnitudo dan tanda galat secara kontinu sehingga aksi koreksi proporsional terhadap deviasi.</li>
    <li>Kemampuan melacak target dinamis λ_target(n, L) termasuk λ = 0,84 pada beban tinggi turbocharger.</li>
    <li>Reduksi overshoot campuran dan peningkatan kecepatan pemulihan pasca-DFCO.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>e_λ = λ_target − λ_aktual, u_λ = K_p·e_λ + K_i·∫e_λ dt (koreksi fraksional bahan bakar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor koreksi langsung dari e_λ: saat λ_aktual = 1,08 sementara λ_target = 1,00, e_λ = −0,08 menuntut penambahan bahan bakar ~8% pada keluaran feedforward.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada akselerasi beban penuh di mana λ_target = 0,85, jika sensor wideband membaca λ_aktual = 0,92, pengendali langsung menambah bahan bakar (+8,2% secara rasio) untuk mencegah panas berlebih. Latihan: hitung rasio perubahan bahan bakar bila λ_aktual = 0,80 dan λ_target = 0,85.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kalibrasi internal penguat sel pompa UEGO berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4B dan Subbab 11A. Menghubungkan ke Bab 17 (kalibrasi). Sumber: Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas P_jump tetap untuk sensor wideband tanpa memanfaatkan nilai galat kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Tunda Transportasi Gas Buang (Transport Delay) dan Batas Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh waktu tempuh gas hasil pembakaran dari katup buang menuju ujung sensor O2 terhadap keterlambatan fasa dan batas penguatan loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi waktu tunda gas buang sebagai fungsi putaran/aliran dan dampaknya pada stabilitas closed-loop.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Komponen tunda total: jeda langkah pembakaran-ke-buang + waktu tempuh fluida melalui exhaust manifold + konstanta waktu sensor.</li>
    <li>Pada putaran/aliran rendah (idle), waktu tunda panjang sehingga gain K_i wajib diperlambat agar tidak berosilasi hebat.</li>
    <li>Pada beban sedang-tinggi, waktu tunda pendek sehingga loop lambda dapat bereaksi lebih cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>τ_tr ≈ τ_siklus + (L_pipa / v_gas), v_gas = ṁ_gas / (ρ_gas · A_pipa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan frekuensi osilasi alami limit-cycle yang sebanding terbalik dengan waktu tunda total (f_lc ≈ 1 / (4·τ_total)).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika τ_total = 0,25 s pada idle, frekuensi osilasi alami sekitar 1,0 Hz; jika τ_total turun ke 0,08 s pada beban tinggi, frekuensi naik ke ~3,1 Hz. Latihan: mengapa memindahkan sensor O2 ke header aftermarket yang jauh ke belakang memperlambat respons closed-loop?</p>
  <h4>Batas Cakupan</h4><p>Asumsi aliran pipa seragam satu dimensi; pulsasi tekanan antar-silinder diabaikan dalam estimasi orde pertama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A–11B. Menghubungkan ke Bab 16 (analisis osilasi fuel trim). Sumber: Guzzella &amp; Onder (2010); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor O2 terlalu jauh di hilir tanpa penyesuaian gain waktu tunda, menyebabkan osilasi campuran besar saat idle.</p>
  </details>
  <details>
  <summary><h3>D. Short-Term Fuel Trim (STFT) dan Long-Term Fuel Trim (LTFT)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan koreksi cepat sesaat (STFT) dan nilai adaptasi jangka panjang (LTFT) yang disimpan ECU per rentang beban dan putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan matematis STFT dan LTFT sebagai faktor pengali koreksi bahan bakar total serta ambang batas peringatan OBD-II.</p>
  <h4>Poin bahasan</h4><ul>
    <li>STFT bereaksi cepat (orde detik) mengikuti umpan balik sensor O2 upstream dan kembali menuju 0% saat LTFT mengambil alih.</li>
    <li>LTFT disimpan dalam matriks zona beban/putaran untuk mengompensasi penuaan komponen, variasi bahan bakar, atau kebocoran kecil.</li>
    <li>Ambang batas umum DTC sistem kaya/miskin (P0171/P0172): penjumlahan |STFT + LTFT| sering melampaui ±20–25%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>STFT (%) dan LTFT (%), Total Trim ≈ STFT + LTFT (pendekatan linier untuk deviasi kecil), faktor pengali tepat M_total = (1 + STFT/100)·(1 + LTFT/100).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat LTFT menetap jauh dari 0% (misal +18%) dalam jangka waktu lama, STFT akan kembali berosilasi di sekitar 0% karena deviasi sudah dipindahkan ke LTFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika STFT = +4% dan LTFT = +19%, total koreksi eksak M_total = 1,04 × 1,19 = 1,2376 (+23,8% penambahan bahan bakar) — mendekati batas DTC campuran miskin (P0171). Latihan: hitung M_total jika STFT = −6% dan LTFT = −16%.</p>
  <h4>Batas Cakupan</h4><p>Konvensi tanda (persentase deviasi dari 0% vs faktor lambda 1,0) berbeda antar-merek scan tool; selalu periksa satuan tampilan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A–11B. Menghubungkan ke Bab 16 (diagnostik live data fuel trim). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menghapus memori LTFT tanpa memperbaiki kebocoran udara atau tekanan bahan bakar, sehingga masalah akan kembali begitu kendaraan dikemudikan beberapa kilometer.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Lambda Sekunder Menggunakan Sensor O2 Downstream</h3></summary>
  <p><strong>Catatan:</strong> Peran loop luar yang lambat dari sensor B1S2 untuk menyetel titik tengah target lambda upstream secara sangat halus demi efisiensi maksimum katalis tiga arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep dual-loop lambda control untuk menjaga jendela kapasitas oksigen katalis tetap optimal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sensor upstream dapat mengalami bias kecil (drift) seiring usia sehingga λ = 1 aktual bergeser sedikit.</li>
    <li>Sensor downstream berada setelah katalis dan jauh lebih lambat terpapar racun, menjadikannya referensi bias yang stabil.</li>
    <li>Koreksi loop luar berlangsung lambat (konstanta waktu puluhan detik) agar tidak mengganggu stabilitas loop upstream.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Δλ_bias = koreksi bias lambat dari sensor downstream (tipikal ±0,005–0,015).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan λ_target_upstream = 1,000 + Δλ_bias sehingga tegangan rata-rata B1S2 bertahan di sekitar titik optimal katalis (~0,60–0,70 V pada narrowband).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika B1S2 cenderung turun di bawah 0,45 V secara terus-menerus pada beban tunak (katalis terlalu jenuh oksigen), loop sekunder menggeser Δλ_bias sedikit negatif (sedikit lebih kaya) untuk memulihkan kapasitas reduksi NOx. Latihan: sebutkan syarat kondisi mesin agar loop sekunder diizinkan aktif.</p>
  <h4>Batas Cakupan</h4><p>Kinetika reaksi penyimpanan oksigen CeO2 dibahas terpisah pada Buku 20.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D dan Subbab 11A. Menghubungkan ke Bab 14 (monitor efisiensi katalis). Sumber: Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sensor downstream yang rusak atau bocor gas buang di tengah pipa sebagai acuan diagnosis kerusakan injektor.</p>
  </details>
  <details>
  <summary><h3>F. Transisi Open-Loop dan Closed-Loop serta Gangguan Purge EVAP</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme penguncian sementara integrator lambda saat terjadi kondisi transien tajam, DFCO, WOT, atau pembukaan katup purge EVAP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi yang menonaktifkan adaptasi LTFT untuk mencegah pembelajaran nilai yang salah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pembekuan (freeze) LTFT saat mesin dingin, WOT, DFCO, atau saat sensor O2 belum siap.</li>
    <li>Pemisahan adaptasi bahan bakar dasar dari estimasi konsentrasi uap bensin kanister EVAP.</li>
    <li>Pencegahan salah tafsir saat membaca grafik scan tool selama perpindahan mode OL↔CL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Status Sistem Bahan Bakar OBD-II (Mode $01 PID $03): OL (belum siap), CL (aktif normal), OL-Drive (beban tinggi/deselerasi), OL-Fault (kegagalan sensor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pastikan status PID $03 berada pada &#x27;CL&#x27; sebelum menilai kewajaran nilai STFT/LTFT dalam prosedur diagnostik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pengemudi menginjak pedal penuh (WOT), PID $03 berpindah ke &#x27;OL-Drive&#x27; dan STFT terkunci di 0% agar target kaya proteksi termal tidak dilawan oleh kontrol stoikiometris. Latihan: jelaskan mengapa katup purge EVAP ditutup sesaat selama evaluasi gangguan P0171.</p>
  <h4>Batas Cakupan</h4><p>Struktur bit respons PID $03 dirinci lebih lanjut pada Bab 13 dan 15.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1D, 7E, dan 11D. Menghubungkan ke Bab 13 (OBD-II) dan Bab 16 (fuel trim). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mencatat nilai STFT = 0% saat kondisi open-loop WOT dan menyimpulkan bahwa kalibrasi bahan bakar beban penuh sudah sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kontrol Boost dan Koordinasi Torsi pada Mesin Berinduksi Paksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi pengendalian tekanan pengisian (boost) menggunakan kombinasi feedforward dan umpan balik PID pada wastegate/VGT, pencegahan lonjakan tekanan (boost spike/overboost), koreksi temperatur/ketinggian, serta koordinasi torsi terhadap batas transmisi.</p>
  <details>
  <summary><h3>A. Arsitektur Kontrol Boost Feedforward dan Umpan Balik PID</h3></summary>
  <p><strong>Catatan:</strong> Struktur kendali tekanan boost yang menggabungkan tabel WGDC dasar (feedforward) terhadap putaran/target tekanan dengan koreksi PID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran tabel feedforward dan komponen PID dalam mencapai target tekanan boost tanpa overshoot.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tabel feedforward WGDC_base(n, p_boost_target) menyediakan posisi awal wastegate mendekati target.</li>
    <li>Pengontrol PID mengompensasi variasi kondisi atmosfer, panas turbo, dan gesekan aktuator.</li>
    <li>Zona aktif PID (deadband &amp; activation threshold) agar integrator tidak menumpuk selama turbo masih membangun spool-up.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_err = p_target − p_aktual (kPa), WGDC_total = WGDC_FF(n, p_target) + u_PID(p_err).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pembatasan laju naik dan batas integral (anti-windup) selama fase spool-up ketika p_aktual masih jauh di bawah p_target.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pengemudi menginjak gas di 2.200 rpm dengan target 120 kPa g dan p_aktual baru 40 kPa g, integrator dibekukan hingga p_err &lt; 25 kPa agar tidak menyebabkan lonjakan boost spike begitu turbin berakselerasi penuh. Latihan: uraikan gejala jika gain K_p boost terlalu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan geometri kompresor/turbin yang merupakan cakupan Buku 19.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C–7D dan 2B. Menghubungkan ke Subbab 12B (overboost). Sumber: Guzzella &amp; Onder (2010); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pengontrol PID murni dengan tabel feedforward kosong sehingga terjadi jeda spool-up panjang diikuti overshoot berbahaya.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Overboost, Underboost, dan Batas Tekanan Pengaman</h3></summary>
  <p><strong>Catatan:</strong> Logika proteksi ECU untuk membatasi tekanan berlebih (fuel/throttle cut) dan mendeteksi kebocoran pipa pengisian (underboost).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme respons terhadap kondisi overboost (ancaman mekanikal) dibanding underboost (kebocoran/kehilangan daya).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ambang pemutusan pengaman (overboost cut): misalnya p_aktual melampaui p_target + Δp_max selama waktu tertentu.</li>
    <li>Aksi bertingkat overboost: turunkan WGDC ke 0%, tutup sebagian katup ETC, atau lakukan fuel cut sementara.</li>
    <li>Deteksi underboost (contoh DTC P0299): p_aktual tertinggal jauh dari target akibat kebocoran selang intercooler, diverter valve bocor, atau wastegate macet terbuka.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Δp_over = p_aktual − p_target &gt; Δp_limit_atas; Δp_under = p_target − p_aktual &gt; Δp_limit_bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kebocoran pipa charge air (boost leak test bertekanan rendah aman) sebelum menyalahkan turbocharger atau solenoid pada kasus underboost.</p>
  <h4>Contoh &amp; latihan</h4><p>Target boost 100 kPa g namun bacaan MAP hanya mencapai 60 kPa g sementara WGDC sudah terkunci di 90% menandakan kebocoran udara bertekanan atau wastegate macet terbuka (DTC P0299). Latihan: sebutkan perbedaan respons keselamatan ECU saat terjadi overboost mendadak dibanding underboost.</p>
  <h4>Batas Cakupan</h4><p>Jangan menekan sistem intake dengan tekanan berlebih saat boost leak test; patuhi batas aman (umumnya ≤100–120 kPa g dengan regulator).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A dan 7C. Menghubungkan ke Bab 14 (DTC) dan Bab 18 (risiko keselamatan remapping). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti turbocharger pada kode P0299 tanpa memeriksa selang intercooler yang retak atau membran diverter valve yang sobek.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Target Boost terhadap IAT, Ketinggian, dan Aktivitas Ketukan</h3></summary>
  <p><strong>Catatan:</strong> Strategi penurunan target tekanan pengisian saat temperatur udara panas, ketinggian tinggi, atau saat terjadi retardasi ketukan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan rekayasa pemotongan target boost untuk melindungi rasio tekanan kompresor dan mencegah detonasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Di dataran tinggi (p_atm rendah), rasio tekanan kompresor PR = p_2_abs / p_1_abs meningkat tajam meski tekanan gauge sama.</li>
    <li>IAT tinggi menurunkan densitas oksigen dan meningkatkan suhu kompresi akhir sehingga memperbesar risiko knock.</li>
    <li>Jika koreksi knock mencapai batas tertentu, ECU menurunkan target boost untuk menurunkan tekanan silinder puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PR = (p_atm + p_boost) / p_atm (rasio tekanan kompresor absolut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung PR pada permukaan laut dan di dataran tinggi untuk target p_boost yang sama; pastikan PR tidak melampaui batas overspeed peta kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p_boost = 100 kPa g: di permukaan laut (p_atm = 101,3 kPa), PR = 201,3 / 101,3 = 1,99. Di elevasi 2.000 m (p_atm = 79,5 kPa), PR naik menjadi 179,5 / 79,5 = 2,26 (+13,6% beban kompresor). Latihan: hitung PR di elevasi 1.000 m (p_atm ≈ 89,9 kPa) untuk p_boost = 120 kPa g.</p>
  <h4>Batas Cakupan</h4><p>Batas garis choke dan surge fisik kompresor dibahas lengkap pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2D dan 9C. Menghubungkan ke Bab 18 (margin termal remapping). Sumber: Heywood (2018); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan tabel penurunan boost terhadap IAT dan tekanan barometrik sehingga turbocharger mengalami overspeed saat digunakan di jalur pegunungan.</p>
  </details>
  <details>
  <summary><h3>D. Model Torsi Terintegrasi (Torque-Based Control) pada Mesin Turbo</h3></summary>
  <p><strong>Catatan:</strong> Paradigma EMS modern di mana pedal gas meminta torsi roda gigi target, lalu ECU menerjemahkannya ke target massa udara, boost, katup ETC, dan sudut pengapian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur koordinasi berbasis torsi dan bagaimana hal tersebut membatasi torsi berlebih pada transmisi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perhitungan torsi terindikasi, rugi gesek/pompa, dan torsi rem akhir (brake torque).</li>
    <li>Koordinasi dua lapis: kontrol boost menyiapkan tekanan hulu sedikit di atas kebutuhan agar katup ETC punya cadangan torsi cepat.</li>
    <li>Permintaan batas torsi eksternal dari modul transmisi (TCU), kontrol traksi, atau pembatas gigi rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_target = min(T_driver, T_TCU_limit, T_traction_limit, T_engine_max) dalam N·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak batas aktif (torque limiter) melalui data langsung ketika tenaga terasa &#x27;tertahan&#x27; meski pedal 100%, untuk membedakan gangguan mekanis dari pembatas proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gigi 1, TCU membatasi T_TCU_limit = 280 N·m untuk melindungi kopling meski mesin mampu menghasilkan 350 N·m pada gigi 3–6. ECU otomatis menurunkan target boost atau menutup sedikit ETC pada gigi 1. Latihan: uraikan dampak menaikkan target boost tanpa menyelaraskan batas model torsi pada mesin transmisi otomatis.</p>
  <h4>Batas Cakupan</h4><p>Struktur perangkat lunak autosar/layered torque architecture pada level kode tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A dan 9E. Menghubungkan ke Bab 17 (konsep remapping modern). Sumber: Kiencke &amp; Nielsen (2005); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Memalsukan nilai sensor MAP atau sinyal beban untuk menipu batas torsi, yang mengacaukan perhitungan tekanan oli dan perpindahan transmisi otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Boost Dinamis, Overboost Sesaat, dan Kontrol VGT</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan fitur overboost transien berjangka waktu serta pemantauan respons posisi sudu VGT pada putaran rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan kontrol boost tunak dibanding overboost sementara dan kriteria keselamatannya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Overboost sementara (misal 10–15 detik saat akselerasi menyalip) yang dibatasi oleh model temperatur komponen.</li>
    <li>Pemantauan selisih target dan aktual posisi aktuator VGT elektrik.</li>
    <li>Pencegahan efek osilasi bolak-balik saat perpindahan gigi cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_OB_max = durasi maksimum overboost sementara (s), T_cool = waktu pendinginan wajib sebelum overboost dapat aktif kembali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan kondisi sebelum mengizinkan mode overboost: ECT dalam rentang normal, tidak ada knock aktif, IAT di bawah batas aman, dan gigi transmisi memenuhi syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Beberapa mesin turbo menyediakan tambahan torsi +20 N·m selama maksimum 12 detik pada gigi 3 ke atas saat pedal penuh, lalu turun kembali ke tekanan nominal guna menjaga suhu turbin. Latihan: sebutkan gejala bila mekanisme vane VGT macet akibat jelaga karbon.</p>
  <h4>Batas Cakupan</h4><p>Strategi anti-lag reli ekstrem berada di luar cakupan manajemen mesin kendaraan jalan raya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A–12D. Menghubungkan ke Bab 18 (ketahanan mekanikal). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengubah batas durasi overboost sementara menjadi permanen tanpa memperbarui kapasitas pendinginan intercooler dan sistem pelumasan turbo.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fondasi On-Board Diagnostics (OBD-II) dan Standar SAE/ISO</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan sejarah regulasi OBD-II/EOBD, antarmuka konektor DLC 16-pin (SAE J1962), struktur layanan/mode diagnostik berdasarkan SAE J1979 / ISO 15031-5, serta pemetaan Parameter ID (PID) standar.</p>
  <details>
  <summary><h3>A. Tujuan Regulasi OBD-II/EOBD dan Komponen yang Dipantau</h3></summary>
  <p><strong>Catatan:</strong> Latar belakang diwajibkannya sistem diagnostik standar lintas pabrikan untuk menjaga kinerja emisi sepanjang umur kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan cakupan diagnosis standar OBD-II (emisi) dibanding diagnosis pabrikan (enhanced/OEM-specific).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tonggak regulasi: kewajiban OBD-II di Amerika Serikat (1996) dan EOBD bensin di Eropa (2001) serta adopsi global bertahap.</li>
    <li>Prinsip utama: mendeteksi malfungsi komponen atau degradasi emisi (misal 1,5× batas emisi) dan memperingatkan pengemudi lewat lampu MIL.</li>
    <li>Cakupan wajib: misfire, efisiensi katalis, sensor O2, sistem bahan bakar, EVAP, EGR, dan sensor emisi terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MIL (Malfunction Indicator Lamp), OBD-II (AS/global), EOBD (Eropa), ISO 15031 (setara seri SAE J1930/J1979/J2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mode OBD-II generik sebagai titik awal diagnostik lintas merek; beralih ke mode pabrikan hanya untuk akses aktuator dua arah (bi-directional test) atau data subsistem non-emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Masalah modul bodi atau airbag tidak tercatat pada mode OBD-II generik karena bukan bagian dari sistem pemantauan emisi; teknisi memerlukan pemindai pabrikan untuk subsistem tersebut. Latihan: sebutkan empat monitor emisi utama yang wajib ada pada kendaraan bensin OBD-II.</p>
  <h4>Batas Cakupan</h4><p>Regulasi spesifik emisi tiap negara (seperti Euro 4/5/6 atau ambang batas lokal) bervariasi menurut tahun produksi dan yurisdiksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1E. Menghubungkan ke Subbab 13B–13D. Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menganggap scan tool OBD-II generik berbiaya rendah mampu membaca seluruh modul elektronik kendaraan seperti rem ABS, transmisi, dan SRS.</p>
  </details>
  <details>
  <summary><h3>B. Konektor Diagnostik 16-Pin (SAE J1962 / ISO 15031-3) dan Lapisan Fisik</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan pin standar Data Link Connector (DLC) termasuk daya baterai, massa, jalur CAN High/Low, dan jalur protokol generasi terdahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi pin kunci pada DLC 16-pin dan melakukan pemeriksaan daya/massa dasar sebelum menghubungkan scan tool.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pin wajib modern: Pin 4 (massa sasis), Pin 5 (massa sinyal), Pin 16 (+12 V baterai konstan), Pin 6 (CAN High), Pin 14 (CAN Low).</li>
    <li>Jalur protokol lama yang masih dijumpai pada kendaraan lawas: Pin 7 (ISO 9141-2 / K-Line) dan Pin 2/10 (SAE J1850).</li>
    <li>Prosedur aman: periksa sekering DLC dan tegangan Pin 16 terhadap Pin 4/5 bila scan tool gagal menyala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>DLC 16-pin (trapesium), U_DLC = tegangan Pin 16 terhadap Pin 4/5 (nominal 12–14,5 V), R_CAN = resistansi terminasi bus CAN (nominal ~60 Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan awal saat alat gagal terhubung: (1) ukur tegangan Pin 16–4 (harus ≈ tegangan aki), (2) dengan kunci kontak OFF dan aki dilepas, ukur resistansi Pin 6–14 (sekitar 60 Ω pada jaringan CAN dua resistor terminasi 120 Ω paralel).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengukuran antara Pin 6 dan Pin 14 terbaca 120 Ω bukan ~60 Ω, satu dari dua resistor terminasi bus CAN terputus atau kabel tulang punggung mengalami gangguan terbuka. Latihan: sebutkan fungsi utama Pin 4, 5, 6, 14, dan 16.</p>
  <h4>Batas Cakupan</h4><p>Pin khusus pabrikan (seperti 1, 3, 8, 9, 11, 12, 13) berbeda fungsi antar-merek; jangan melakukan jumper sembarangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A. Menghubungkan ke Bab 15 (CAN-bus). Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan ECU rusak ketika scan tool tidak menyala tanpa memeriksa sekering pemantik rokok/DLC yang memasok Pin 16.</p>
  </details>
  <details>
  <summary><h3>C. Sepuluh Layanan (Mode) Diagnostik SAE J1979 / ISO 15031-5</h3></summary>
  <p><strong>Catatan:</strong> Fungsi ringkas sepuluh mode/service standar OBD-II ($01 hingga $0A) dari data waktu nyata hingga kode gangguan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih layanan OBD-II yang tepat sesuai tujuan pengujian diagnostik kendaraan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mode $01 (data saat ini/live data), Mode $02 (data freeze frame), Mode $03 (confirmed DTC), Mode $04 (hapus DTC dan reset monitor).</li>
    <li>Mode $05/$06 (hasil uji sensor O2 dan monitor tidak kontinu seperti misfire/katalis), Mode $07 (pending DTC), Mode $08 (kontrol uji sistem terbatas).</li>
    <li>Mode $09 (informasi kendaraan seperti VIN dan CalID), Mode $0A (permanent DTC yang tidak bisa dihapus oleh Mode $04 saja).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi heksadesimal layanan ($01–$0A atau 0x01–0x0A); respons ECU menambahkan +0x40 (misal permintaan $01 dijawab $41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Padankan kebutuhan kerja dengan mode: gunakan Mode $02 untuk memeriksa kondisi operasi saat DTC terjadi, dan Mode $06 untuk mendeteksi komponen yang hampir gagal meski lampu MIL belum menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah penghapusan DTC lewat Mode $04, daftar Mode $03 menjadi kosong tetapi Mode $0A tetap menyimpan kode permanen sampai monitor yang bersangkutan lulus pada siklus berkendara normal. Latihan: jelaskan perbedaan praktis antara Mode $03, Mode $07, dan Mode $0A.</p>
  <h4>Batas Cakupan</h4><p>Dukungan layanan tertentu (seperti Mode $05 pada CAN atau Mode $08) bervariasi sesuai tahun produksi dan desain ECU.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A–13B. Menghubungkan ke Bab 14 (DTC &amp; freeze frame) dan Bab 15 (pesan CAN). Sumber: SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Mode $04 semata untuk menyembunyikan lampu MIL menjelang uji emisi tanpa menyadari bahwa status kesiapan monitor ikut di-reset ke &#x27;Incomplete&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Parameter Identifiers (PID) Mode $01 dan Decoding Nilai</h3></summary>
  <p><strong>Catatan:</strong> Konsep bitmask PID yang didukung (PID $00, $20, $40, ...) dan rumus konversi byte data heksadesimal menjadi nilai teknik fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan byte respons standar SAE J1979 untuk PID umum seperti RPM, ECT, kecepatan, dan beban mesin.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Setiap kendaraan hanya mendukung subset PID; permintaan PID $00 mengembalikan bitmask 32-bit yang menyatakan dukungan PID $01–$20.</li>
    <li>Rumus penskalaan standar: byte tunggal (A) atau pasangan byte (A, B) diubah menjadi satuan teknik (rpm, °C, km/jam, kPa, g/s).</li>
    <li>Contoh PID penting: $04 (beban terhitung), $05 (ECT), $0C (RPM), $0D (kecepatan), $10 (MAF), $0B (MAP), $06–$09 (STFT/LTFT).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Byte data A, B ∈ [0, 255]; RPM = (256·A + B)/4; ECT (°C) = A − 40; MAP (kPa) = A; MAF (g/s) = (256·A + B)/100.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah heksadesimal ke desimal terlebih dahulu, lalu terapkan rumus scaling resmi SAE J1979-DA untuk PID terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh respons Mode $01 PID $0C (RPM) dengan byte A = 0x1F (31) dan B = 0x40 (64): RPM = (256 × 31 + 64) / 4 = 8.000 / 4 = 2.000 rpm. Contoh PID $05 (ECT) dengan A = 0x7E (126): ECT = 126 − 40 = 86 °C. Latihan: hitung nilai fisik untuk PID $10 (MAF) jika A = 0x0B, B = 0xB8.</p>
  <h4>Batas Cakupan</h4><p>Tidak semua PID pabrikan mengikuti daftar standar; PID khusus diakses melalui layanan Enhanced/UDS di luar cakupan SAE J1979 dasar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C. Menghubungkan ke Bab 15 (framing CAN OBD-II). Sumber: SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan offset −40 °C pada pembacaan ECT/IAT atau faktor bagi 4 pada RPM saat mengolah log mentah.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan Identitas Kalibrasi (Mode $09: VIN, CalID, dan CVN)</h3></summary>
  <p><strong>Catatan:</strong> Peran nomor identifikasi kalibrasi (CalID) dan angka verifikasi kalibrasi (CVN) dalam memastikan keaslian perangkat lunak ECU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana Mode $09 digunakan untuk memverifikasi integritas versi perangkat lunak saat inspeksi emisi atau pembelian kendaraan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>VIN (PID $02): Nomor Rangka 17 karakter tersimpan di ECU.</li>
    <li>CalID (PID $04): penanda versi file kalibrasi pabrikan.</li>
    <li>CVN (PID $06): checksum kriptografis/CRC perangkat lunak ECU yang berubah bila dilakukan remapping tidak resmi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>VIN (17 karakter ASCII), CalID (string identifikasi versi), CVN (nilai checksum heksadesimal 4-byte).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan CalID dan CVN hasil pembacaan Mode $09 dengan basis data resmi pabrikan/lembaga inspeksi untuk mendeteksi pembaruan TSB atau modifikasi aftermarket.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memeriksa kendaraan bekas berperforma tinggi, CVN yang tidak cocok dengan daftar CVN resmi pabrikan menjadi indikasi kuat bahwa perangkat lunak ECU pernah diubah. Latihan: jelaskan perbedaan tujuan teknis antara CalID dan CVN.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teknik hashing kriptografis dan keamanan siber ECU berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C. Menghubungkan ke Bab 19 (etika dan legalitas remapping). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyangka reset aki menghapus atau mengubah nilai VIN, CalID, maupun CVN.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kode Gangguan Diagnostik (DTC), Freeze Frame, dan Monitor Kesiapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur alfanumerik DTC lima karakter menurut SAE J2012, interpretasi data snapshot freeze frame (Mode $02), perbedaan status pending/confirmed/permanent DTC, serta siklus berkendara untuk menyelesaikan monitor kesiapan (readiness monitors).</p>
  <details>
  <summary><h3>A. Struktur Kode DTC Lima Karakter (SAE J2012 / ISO 15031-6)</h3></summary>
  <p><strong>Catatan:</strong> Penguraian kode alfanumerik (contoh P0171) menjadi subsistem, jenis generik vs pabrikan, kelompok fungsi, dan indeks gangguan spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendekode setiap posisi karakter pada DTC standar SAE J2012 tanpa mengandalkan tebakan semata.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Karakter 1 (Subsistem): P (Powertrain), C (Chassis), B (Body), U (Network/Communication).</li>
    <li>Karakter 2 (Otoritas): 0 (generik SAE/ISO), 1 (spesifik pabrikan).</li>
    <li>Karakter 3 (Kelompok fungsi Powertrain): 1–2 (bahan bakar/udara), 3 (pengapian/misfire), 4 (emisi bantu), 5 (kecepatan/idle), 6 (komputer/output), 7–9 (transmisi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Format: [P|C|B|U][0|1|2|3][Kelompok][Subkode 2 digit heksadesimal]. Contoh: P0302 = Powertrain, generik, pengapian/misfire, silinder 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penguraian karakter 1–3 untuk segera mempersempit area pemeriksaan, kemudian rujuk definisi persis model kendaraan pada dokumentasi servis resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kode P0118: P = Powertrain, 0 = generik SAE, 1 = sistem udara/bahan bakar, 18 = sinyal rangkaian ECT terlalu tinggi. Bandingkan dengan U0100: kehilangan komunikasi jaringan CAN dengan ECM. Latihan: uraikan kelompok fungsi untuk kode P0420 dan P0300.</p>
  <h4>Batas Cakupan</h4><p>Definisi karakter 2 = &#x27;2&#x27; atau &#x27;3&#x27; memiliki ketentuan tambahan spesifik SAE J2012 untuk perluasan kode emisi dan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13A–13C. Menghubungkan ke Subbab 14B (siklus DTC). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan terjemahan deskripsi generik dari aplikasi ponsel tanpa memeriksa konteks model/tahun kendaraan untuk kode berkepala P1xxx.</p>
  </details>
  <details>
  <summary><h3>B. Siklus Hidup DTC: Pending, Confirmed, Permanent, dan Healing</h3></summary>
  <p><strong>Catatan:</strong> Perjalanan status kode gangguan dari deteksi awal (one-trip), konfirmasi (two-trip) yang menyalakan MIL, hingga penghapusan alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan logika pencatatan DTC satu perjalanan vs dua perjalanan dan alasan adanya kode permanen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>DTC Type A (kritis, misal misfire perusak katalis): dapat menyalakan atau mengedipkan MIL pada satu siklus berkendara.</li>
    <li>DTC Type B (umum): dicatat sebagai Pending (Mode $07) pada kegagalan pertama dan naik menjadi Confirmed (Mode $03) bila terulang pada siklus berikutnya.</li>
    <li>Healing cycle: kode dan MIL dapat padam secara otomatis jika monitor terkait lulus berturut-turut (tipikal 3–40 siklus sesuai jenis kode).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pending (Mode $07) → Confirmed + MIL ON (Mode $03) → Permanent (Mode $0A) → Cleared (setelah perbaikan &amp; lulus uji).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah perbaikan fisik, lakukan penghapusan kode dan jalankan satu siklus berkendara penuh yang memicu monitor terkait untuk memastikan kode tidak kembali ke status Pending.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu MIL yang berkedip saat mengemudi menandakan misfire aktif parah yang berpotensi melelehkan katalis konverter dalam hitungan menit; pengemudi wajib segera mengurangi beban atau berhenti aman. Latihan: jelaskan mengapa DTC yang dihapus menggunakan alat scan dapat muncul kembali setelah 2 hari berkendara.</p>
  <h4>Batas Cakupan</h4><p>Rincian jumlah warm-up cycle penghapusan sejarah kode mengikuti regulasi OBD-II/EOBD masing-masing wilayah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5E dan 13C. Menghubungkan ke Subbab 14C (freeze frame). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Terus mengemudi dengan beban berat ketika lampu MIL berkedip, berisiko merusak substrat keramik katalis secara permanen.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Data Freeze Frame (Mode $02)</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan rekaman kondisi operasi mesin (snapshot) yang diambil ECU tepat pada saat DTC pemicu pertama kali tercatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak petunjuk kondisi operasi kunci dari data freeze frame untuk mereproduksi dan mendiagnosis gangguan intermiten.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Parameter penting freeze frame: RPM, kecepatan kendaraan, beban terhitung, ECT, status CL/OL, MAP/MAF, STFT, dan LTFT.</li>
    <li>Perbedaan kondisi terjadinya masalah: saat dingin vs panas, idle vs jalan tol, atau deselerasi vs beban penuh.</li>
    <li>Keterbatasan standar OBD-II: umumnya hanya menyimpan satu frame dari DTC berprioritas tertinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PID Mode $02 mencerminkan struktur PID Mode $01 pada saat kejadian (t = t_fault).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menganalisis keluhan intermiten, bandingkan setiap baris Freeze Frame terhadap kondisi operasi normal dan simulasikan kembali kondisi (kecepatan, beban, ECT) saat uji jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Freeze frame untuk P0171 mencatat: RPM = 740, kecepatan = 0 km/jam, ECT = 88 °C, STFT = +14%, LTFT = +18%. Ini menandakan gangguan miskin paling parah saat idle hangat—sangat mengarah pada kebocoran vakum. Latihan: interpretasikan freeze frame P0171 jika terjadi pada 105 km/jam dengan beban 65%.</p>
  <h4>Batas Cakupan</h4><p>Pada beberapa ECU modern pabrikan, data snapshot tambahan (extended data) dapat menyimpan lebih dari satu catatan kejadian.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13D dan 14B. Menghubungkan ke Bab 16 (diagnostik fuel trim). Sumber: SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Menghapus kode DTC terlebih dahulu sebelum menyimpan/mencatat isi Freeze Frame sehingga bukti kondisi operasi hilang selamanya.</p>
  </details>
  <details>
  <summary><h3>D. Monitor Kesiapan (Readiness Monitors): Kontinu vs Tidak Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Status kesiapan uji mandiri ECU (Complete vs Incomplete) yang menandakan apakah setiap subsistem emisi telah selesai diuji sejak reset terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga monitor kontinu dari monitor tidak kontinu serta implikasinya terhadap uji kelulusan emisi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tiga monitor kontinu (selalu berjalan): Misfire, Fuel System, dan Comprehensive Component Monitor (CCM).</li>
    <li>Monitor tidak kontinu (butuh kondisi khusus): Catalyst, Evaporative (EVAP), Oxygen Sensor, Oxygen Sensor Heater, dan EGR/VVT.</li>
    <li>Keadaan &#x27;Incomplete&#x27; pasca-reset aki/Mode $04 tidak selalu berarti ada kerusakan, melainkan uji belum sempat selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Status per monitor: Supported/Unsupported dan Ready (Complete) / Not Ready (Incomplete) pada Mode $01 PID $01.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa PID $01 setelah selesai memperbaiki kendaraan dan lakukan siklus berkendara (drive cycle) sesuai syarat sampai seluruh monitor yang didukung berubah menjadi Complete.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inspeksi emisi negara bagian, kendaraan sering kali ditolak jika terdapat lebih dari satu monitor tidak kontinu yang masih berstatus &#x27;Incomplete&#x27; meski MIL padam. Latihan: sebutkan mengapa monitor EVAP paling lama diselesaikan dibanding monitor O2 heater.</p>
  <h4>Batas Cakupan</h4><p>Syarat kelulusan jumlah monitor Incomplete berbeda antar-yurisdiksi pengujian emisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C dan 14B. Menghubungkan ke Subbab 14E (drive cycle). Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan kendaraan &#x27;lolos dan siap uji emisi&#x27; hanya karena lampu MIL padam tepat setelah menghapus kode dengan scanner.</p>
  </details>
  <details>
  <summary><h3>E. Monitor Uji Tidak Kontinu (Mode $06) untuk Deteksi Dini</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan nilai batas atas/bawah dan nilai aktual uji internal (TID/MID) untuk menemukan komponen yang melemah sebelum melampaui ambang MIL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data Mode $06 untuk mendiagnosis misfire ringan atau penurunan kapasitas katalis yang belum menyalakan DTC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Struktur nilai uji Mode $06: Test Value (aktual), Minimum Limit, dan Maximum Limit.</li>
    <li>Identifikasi jumlah hitungan misfire per silinder (EWMA dan siklus saat ini) yang belum mencapai ambang lampu MIL.</li>
    <li>Pengamatan margin efisiensi oksigen katalis (mendekati batas gagal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>OBDMID (OBD Monitor ID), TID (Test ID), margin uji = Limit − Value (atau Value − Limit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai monitor yang lulus tetapi memiliki nilai aktual sangat dekat dengan batas (misal &gt;80% rentang batas) sebagai kandidat pemeriksaan lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pengemudi mengeluh mesin sedikit bergetar saat menanjak tanpa lampu MIL menyala. Mode $06 mengungkap penghitung misfire silinder #2 mencatat 18 kejadian (batas DTC = 30), sedangkan silinder lain 0. Ini langsung mengarahkan pemeriksaan busi/koil #2. Latihan: mengapa Mode $06 sangat berguna pasca-perbaikan?</p>
  <h4>Batas Cakupan</h4><p>Sebagian parameter Mode $06 menggunakan penamaan dan skala spesifik pabrikan yang memerlukan definisi SAE J1979-DA atau manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C dan 14D. Menghubungkan ke Bab 20 (studi kasus diagnostik). Sumber: SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keluhan getaran ringan pelanggan hanya karena Mode $03 tidak menampilkan kode DTC.</p>
  </details>
  <details>
  <summary><h3>F. Siklus Berkendara Standar (OBD-II Drive Cycle) untuk Validasi Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Urutan operasi mengemudi terkendali (start dingin, idle, jelajah stabil, akselerasi, deselerasi) untuk memenuhi syarat pemicuan seluruh monitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana uji jalan aman pasca-perbaikan untuk memvalidasi tidak kembalinya kode gangguan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Prasyarat awal yang lazim: level bahan bakar antara 15–85% (untuk monitor EVAP) dan mesin dingin saat memulai (cold soak).</li>
    <li>Tahap tipikal: start dingin dan pemanasan → berkendara kecepatan konstan 80–95 km/jam → deselerasi coast-down tanpa rem → idle stabil.</li>
    <li>Protokol keselamatan uji jalan: patuhi batas kecepatan legal dan gunakan asisten untuk membaca data langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Profil kecepatan-waktu v(t), rentang level tangki (15%–85%), jendela temperatur awal ECT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat status PID $01 sebelum dan sesudah drive cycle; verifikasi seluruh monitor relevan berubah ke Complete dan Mode $07 (pending) tetap kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perbaikan dilakukan pada sensor O2 atau katalis, tahap kecepatan konstan 5–10 menit diperlukan agar monitor katalis mengumpulkan data cukup banyak tanpa gangguan akselerasi agresif. Latihan: sebutkan alasan mengapa tangki bahan bakar penuh 100% dapat menghambat pelaksanaan monitor EVAP.</p>
  <h4>Batas Cakupan</h4><p>Rincian drive cycle resmi berbeda antar-pabrikan kendaraan (misal Ford vs Toyota vs GM).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14D–14E. Menghubungkan ke Bab 20 (verifikasi pasca-perbaikan). Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembacaan layar laptop/scan tool secara langsung oleh pengemudi saat kendaraan melaju di jalan raya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Protokol Diagnostik CAN-Bus Tingkat Pengantar untuk Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan dasar komunikasi jaringan Controller Area Network (CAN) sebagai tulang punggung diagnostik mesin modern: sinyal diferensial dua kabel, struktur frame pesan standar, alamat request/response OBD-II (ISO 15765-4), serta teknik pemeriksaan kesalahan bus tingkat dasar.</p>
  <details>
  <summary><h3>A. Topologi Jaringan CAN-Bus dan Sinyal Diferensial Dua Kabel</h3></summary>
  <p><strong>Catatan:</strong> Alasan rekayasa adopsi CAN berkecepatan tinggi (500 kbps) pada powertrain: pengurangan massa kabel dan kekebalan tinggi terhadap derau elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep tegangan diferensial CAN-H dan CAN-L untuk status logika dominan dan resesif.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dua kabel terpilin (twisted pair): CAN-High (Pin 6 DLC) dan CAN-Low (Pin 14 DLC) yang diakhiri dua resistor terminasi 120 Ω.</li>
    <li>Status resesif (logika 1): kedua kabel berada di ~2,5 V sehingga beda tegangan V_diff = 0 V.</li>
    <li>Status dominan (logika 0): CAN-H naik ke ~3,5 V dan CAN-L turun ke ~1,5 V sehingga V_diff ≈ 2,0 V.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>V_diff = V_CANH − V_CANL (V); resistansi paralel terminasi R_tot = (120 × 120) / (120 + 120) = 60 Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi lapisan fisik: (1) ukur resistansi Pin 6–14 saat daya mati (~60 Ω), (2) ukur tegangan rata-rata DC ke massa saat kunci ON (CAN-H sedikit &gt;2,5 V, CAN-L sedikit &lt;2,5 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengukuran resistansi bus menunjukkan 120 Ω, salah satu resistor terminasi tidak terhubung; bila &lt;5 Ω, kemungkinan kabel CAN-H dan CAN-L korslet satu sama lain. Latihan: jelaskan mengapa lilitan kabel twisted-pair meredam gangguan elektromagnetik koil pengapian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol CAN-FD tingkat lanjut, LIN, FlexRay, atau keamanan siber pesan CAN.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13B. Menghubungkan ke Subbab 15B–15C. Sumber: Bosch (2022); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki kabel CAN yang putus dengan sambungan lurus panjang tidak terpilin sehingga menyebabkan pantulan sinyal dan kesalahan komunikasi.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Frame Pesan CAN Standar dan Sistem Arbitrase ID</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan bidang utama dalam satu frame data CAN (11-bit ID, DLC, hingga 8 byte data, CRC) serta mekanisme arbitrase non-destruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pesan berprioritas lebih tinggi memenangkan akses bus tanpa merusak data.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bidang kunci frame CAN 2.0A: Start of Frame, Identifier 11-bit (prioritas), Data Length Code (DLC, 0–8 byte), Data Field, dan CRC.</li>
    <li>Aturan arbitrase: bit dominan (0) selalu mengalahkan bit resesif (1), sehingga nilai ID heksadesimal lebih kecil memiliki prioritas lebih tinggi.</li>
    <li>Deteksi kesalahan otomatis (CRC, ACK) yang membuat modul pengirim mengulang pesan bila terjadi gangguan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ID 11-bit (0x000–0x7FF), panjang data maksimum 8 byte per frame tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua pesan yang mulai dikirim bersamaan bit demi bit dari kiri; pesan yang pertama kali memiliki bit 0 sementara lawannya 1 memenangkan jalur komunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara ID 0x100 (rpm/torsi kritis mesin) dan ID 0x500 (informasi temperatur dasbor), ID 0x100 selalu memiliki prioritas lebih tinggi karena bit lebih awalnya bernilai dominan (0). Latihan: sebutkan batas maksimum byte payload dalam satu frame CAN klasik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan matematis polinomial CRC-15 secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A. Menghubungkan ke Subbab 15C (alamat OBD-II). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua modul di bus CAN memiliki satu alamat pengirim pusat (master-slave); CAN bersifat multi-master berbasis konten pesan.</p>
  </details>
  <details>
  <summary><h3>C. Alamat Request/Response OBD-II pada CAN (ISO 15765-4)</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan standar ID CAN 11-bit yang digunakan alat pemindai OBD-II untuk meminta data emisi dan menerima jawaban dari ECU mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan pasangan ID pesan permintaan fungsional (0x7DF) dan respons ECU (0x7E8–0x7EF).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Permintaan fungsional broadcast dikirim oleh scan tool menggunakan ID 0x7DF.</li>
    <li>Permintaan fisik langsung ke ECU mesin memakai ID 0x7E0, sedangkan respons ECU mesin memakai ID 0x7E8 (modul powertrain lain 0x7E9–0x7EF).</li>
    <li>Byte pertama data (PCI) menyatakan jumlah byte pesan valid dalam frame tunggal (Single Frame).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>0x7DF (request fungsional), 0x7E0 → 0x7E8 (pasangan fisik ECU mesin), format Single Frame: [PCI, Service/Mode, PID, data...].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun permintaan pembacaan RPM (Mode $01 PID $0C): ID = 0x7DF, data = [0x02, 0x01, 0x0C, 0x00, 0x00, 0x00, 0x00, 0x00]. Respons ECU di ID 0x7E8 diawali [0x04, 0x41, 0x0C, A, B, ...].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika alat scan menerima 0x7E8 dengan payload [0x04, 0x41, 0x0C, 0x0F, 0xA0, 0x00, 0x00, 0x00], maka mode balasan 0x41 = 0x01 + 0x40, dan RPM = (256 × 15 + 160) / 4 = 1.000 rpm. Latihan: tuliskan payload frame permintaan untuk membaca temperatur pendingin (PID $05).</p>
  <h4>Batas Cakupan</h4><p>Pesan panjang lebih dari 7 byte (seperti pembacaan VIN 17 karakter) menggunakan transport protocol multi-frame ISO 15765-2 (First Frame / Consecutive Frame).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13D dan 15B. Menghubungkan ke Subbab 15D. Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengira ketiadaan jawaban pada 0x7E8 selalu berarti ECU mati tanpa memeriksa apakah kendaraan memakai CAN 29-bit (0x18DB33F1) atau protokol lawas.</p>
  </details>
  <details>
  <summary><h3>D. Berbagi Data Antar-Modul (ECM, TCU, ABS/ESP) via CAN</h3></summary>
  <p><strong>Catatan:</strong> Peran lalu lintas pesan waktu nyata antar-modul untuk mendukung koordinasi torsi, kecepatan roda, dan pemutusan beban bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak hilangnya pesan kecepatan kendaraan atau torsi dari modul lain terhadap perilaku mesin dan munculnya kode U.</p>
  <h4>Poin bahasan</h4><ul>
    <li>ECM (mesin) menyiarkan RPM, beban, posisi pedal, dan temperatur cairan pendingin ke seluruh jaringan.</li>
    <li>ABS/ESP menyiarkan kecepatan keempat roda (menggantikan sensor VSS mekanis lama) dan permintaan pengurangan torsi saat ban selip.</li>
    <li>TCU (transmisi) bertukar status gigi dan permintaan pengurangan torsi saat perpindahan gigi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode jaringan U0xxx (Lost Communication), contoh generik: U0100 (kehilangan ECM), U0121 (kehilangan ABS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika muncul kode U bersamaan dengan gejala mesin/transmisi, periksa terlebih dahulu catu daya, massa, dan integritas kabel modul pengirim sebelum mengganti modul penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat modul ABS kehilangan catu daya sehingga berhenti mengirim kecepatan roda, ECM kehilangan masukan VSS, memicu kode U0121, dan dapat membatasi fungsi cruise control. Latihan: berikan dua contoh data dari ECM yang dibutuhkan modul panel instrumen.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemetaan berkas DBC proprietary pabrikan atau penginjeksian pesan CAN (keamanan siber).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A–15C. Menghubungkan ke Bab 14 (kode U). Sumber: Bosch (2022); Kiencke &amp; Nielsen (2005).</p>
  <h4>Kesalahan umum</h4><p>Langsung memvonis ECU mesin rusak karena terdapat kode kehilangan komunikasi tanpa memeriksa modul lain pada cabang CAN yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Dasar Gangguan CAN-Bus dengan Multimeter dan Osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Prosedur diagnostik aman untuk mengenali gangguan umum bus CAN seperti kabel putus, korslet ke massa/daya, atau satu modul yang mengunci jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan hasil pengukuran resistansi, tegangan rata-rata, dan bentuk gelombang cermin pada CAN-H/CAN-L.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Korslet CAN-H dan CAN-L bersama: V_diff ≈ 0 V terus-menerus dan resistansi mendekati 0 Ω.</li>
    <li>Korslet salah satu kabel ke massa atau +12 V: tegangan kehilangan simetri di sekitar 2,5 V dan komunikasi seluruh modul lumpuh.</li>
    <li>Metode isolasi cabang: melepas konektor modul satu per satu secara terencana sambil memantau pulihnya tegangan dan sinyal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gelombang normal: cermin simetris di sekitar 2,5 V (CAN-H 2,5→3,5 V, CAN-L 2,5→1,5 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pemeriksaan berurutan: (1) uji tegangan Pin 6 &amp; 14 ke massa dengan kunci ON, (2) uji resistansi bus tanpa daya, (3) amati simetri gelombang pada osiloskop dua kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tegangan CAN-H diam di 0,0 V dan CAN-L tetap di 2,5 V, kabel CAN-H kemungkinan korslet ke massa. Seluruh node tidak dapat berkomunikasi (status bus-off). Latihan: gambarkan atau uraikan perbedaan hasil ukur saat satu kabel CAN-H putus dibanding korslet ke +12 V.</p>
  <h4>Batas Cakupan</h4><p>Patuhi prosedur pelepasan terminal aki negatif sebelum menguji resistansi agar tidak merusak transceiver CAN atau memicu airbag.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A–15D. Menghubungkan ke Bab 20 (studi kasus diagnostik). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi jaringan CAN ketika kunci kontak masih ON sehingga arus bias modul menghasilkan pembacaan ohmmeter palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metodologi Diagnosis Berbasis Data Langsung (Live Data &amp; Fuel Trim)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pendekatan kuantitatif membaca aliran data langsung (Mode $01), membedakan penyebab campuran miskin dan kaya menggunakan matriks uji idle vs beban tinggi, memantau koreksi bahan bakar, serta menggabungkan grafik multi-parameter.</p>
  <details>
  <summary><h3>A. Matriks Fuel Trim: Membedakan Kebocoran Vakum vs Kekurangan Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Teknik diagnostik klasik membandingkan total fuel trim (STFT + LTFT) pada kondisi idle terhadap putaran tinggi (2.500–3.000 rpm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan matriks uji beban untuk memisahkan kebocoran udara pasca-MAF dari gangguan suplai bahan bakar/sensor MAF.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kebocoran vakum: jumlah udara bocor relatif konstan sehingga porsi kesalahan sangat besar saat idle (aliran total kecil) dan mengecil saat rpm tinggi.</li>
    <li>Tekanan pompa bahan bakar lemah / filter tersumbat / injektor kotor: kebutuhan aliran meningkat saat beban tinggi sehingga trim positif membesar seiring rpm.</li>
    <li>Nilai acuan sehat: umumnya |STFT + LTFT| berada di dalam pita ±8–10% pada kendaraan terawat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Trim_total (%) ≈ STFT + LTFT; perbandingan ΔTrim = Trim_idle vs Trim_2500rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji dua titik pada mesin hangat (CL aktif): catat Trim_total saat idle (netral, AC OFF), lalu tahan 2.500–3.000 rpm selama 30 detik dan bandingkan arah perubahannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus A: idle +22%, 2.500 rpm +4% → kebocoran vakum klasik (uji asap intake). Kasus B: idle +6%, 2.500 rpm +21% → suplai bahan bakar kurang atau MAF baca terlalu rendah (ukur tekanan rel bensin). Latihan: diagnosis bila idle +19% dan 2.500 rpm tetap +18%.</p>
  <h4>Batas Cakupan</h4><p>Pola ini dapat berubah jika kebocoran terjadi di selang boost bertekanan pada mesin turbo (bocor keluar saat boost, masuk saat vakum).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2E dan 11D. Menghubungkan ke Subbab 16B–16C. Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji 2.500 rpm dan langsung mengganti pompa bahan bakar atau sensor O2 setiap kali muncul kode P0171.</p>
  </details>
  <details>
  <summary><h3>B. Diagnostik Campuran Terlalu Kaya (LTFT Negatif Besar)</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi sumber bahan bakar berlebih atau udara terhitung palsu ketika total fuel trim turun melewati −15% hingga −25% (contoh P0172).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan penyebab utama campuran kaya dan langkah isolasi berurutan paling cepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penyebab umum: injektor bocor (menetes), regulator tekanan macet tinggi, katup purge EVAP macet terbuka, atau bacaan MAF terlalu tinggi.</li>
    <li>Dampak kondisi eksternal: bensin terkontaminasi oli (khususnya pada GDI jarak pendek) atau filter udara tersumbat berat.</li>
    <li>Metode isolasi cepat: jepit/tutup sementara jalur purge EVAP dan pantau reaksi instan STFT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang indikasi kaya tipikal: STFT + LTFT ≤ −15% (peringatan dini) hingga −25% (pemicu DTC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan periksa: (1) pastikan filter udara bersih dan sensor ECT plausibel, (2) tutup sementara EVAP purge, (3) periksa kebocoran tekanan bahan bakar (leak-down test), (4) bandingkan MAF terhadap estimasi beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika STFT = −18% di idle tetapi langsung melompat menuju 0% dalam 5 detik setelah selang purge EVAP dijepit, sumber masalahnya adalah katup purge bocor (bukan injektor). Latihan: jelaskan mengapa bensin yang merembes ke dalam oli karter (masuk lewat PCV) dapat memicu LTFT negatif.</p>
  <h4>Batas Cakupan</h4><p>Pastikan tidak menjepit selang bahan bakar bertekanan atau plastik keras yang mudah patah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7E dan 16A. Menghubungkan ke Subbab 16C (multi-bank). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menghiraukan kode campuran kaya P0172 hingga bahan bakar yang tidak terbakar merusak lapisan oli dan melelehkan katalis.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Perbedaan Bank 1 vs Bank 2 pada Mesin Tipe V/Boxer</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan simetri data STFT/LTFT dan sensor O2 antar-bank untuk langsung menyempitkan pencarian ke komponen bersama atau komponen spesifik satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu gangguan berasal dari komponen terpusat (common component) atau khusus satu sisi kepala silinder.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kedua bank menyimpang serupa (misal B1 +20%, B2 +19%): curigai komponen bersama (MAF, pompa bensin, kebocoran intake hulu plenum, regulator tekanan).</li>
    <li>Hanya satu bank menyimpang (misal B1 +22%, B2 +1%): curigai komponen khusus Bank 1 (gasket exhaust manifold B1, kebocoran injektor/seal B1, atau sensor O2 B1S1).</li>
    <li>Keterkaitan posisi silinder 1 dalam penentuan identitas Bank 1 (umumnya sisi yang memuat silinder #1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ΔB = |Trim_B1 − Trim_B2|; gangguan global bila Trim kedua bank tinggi dan ΔB kecil, gangguan lokal bila ΔB besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat secara berdampingan grafik STFT_B1, LTFT_B1, STFT_B2, LTFT_B2 pada mesin hangat sebelum membuka bagian mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin V6 dengan P0171 dan P0174 bersamaan (B1 +21%, B2 +20%), masalah hampir pasti di jalur bersama seperti selang vakum utama atau pompa bensin. Jika hanya P0171 (B1 +21%, B2 −1%), fokuskan pemeriksaan pada sisi Bank 1 saja. Latihan: interpretasikan jika B1 = −16% dan B2 = +1%.</p>
  <h4>Batas Cakupan</h4><p>Beberapa rancangan mesin dengan saluran intake terpisah penuh memiliki dua sensor MAF independen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A–16B. Menghubungkan ke Bab 20 (studi kasus). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengganti sensor O2 pada kedua bank sekaligus ketika hanya satu sisi yang mengalami kebocoran gasket exhaust.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kelayakan Sensor Aliran Udara dari Nilai Beban Terhitung dan Volumetrik</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan cepat nilai aliran MAF pada WOT (perkiraan aturan praktis) untuk mengenali sensor yang mengalami degradasi sensitivitas atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perbandingan ṁ_a_MAF terukur terhadap estimasi teoritis speed-density pada putaran tinggi sebagai uji sanity check.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengukuran WOT idealnya dijalankan di gigi 2 atau 3 dengan perekaman data log (data logging) agar aman.</li>
    <li>Estimasi kasar aliran puncak mesin atmosferik sehat ≈ kapasitas mesin (L) × RPM / 1000 × faktor ~1,2–1,5 × koreksi (tergantung efisiensi volumetrik).</li>
    <li>Lebih akurat: bandingkan langsung nilai terukur dengan rumus speed-density (Bab 2B) menggunakan nilai p_m, IAT, dan n terlog.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Galat MAF atas (%) = (ṁ_a_terlog − ṁ_a_estimasi) / ṁ_a_estimasi × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu titik data WOT mendekati puncak daya (misal 5.500–6.000 rpm), hitung massa udara teoritis dengan persamaan Bab 2B (η_v ≈ 0,85–0,92 atmosferik), lalu bandingkan terhadap PID $10 (MAF).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 2,0 L atmosferik pada 6.000 rpm (p_m = 98 kPa, T_m = 315 K, η_v = 0,88) seharusnya menghisap ṁ_a = (98 × 0,002 × 0,88 × 6.000) / (120 × 0,287 × 315) = 0,0953 kg/s (95,3 g/s). Jika MAF hanya membaca 64 g/s (−33%), sensor MAF kemungkinan besar terkontaminasi atau pipa intake bocor. Latihan: hitung aliran teoritis pada 5.000 rpm untuk mesin 1,5 L.</p>
  <h4>Batas Cakupan</h4><p>Estimasi tidak berlaku langsung tanpa penyesuaian tekanan absolut untuk mesin turbocharger (masukkan nilai p_m absolut aktual).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A–2C dan Subbab 16A. Menghubungkan ke Subbab 16E (data logging). Sumber: Heywood (2018); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengujian WOT berulang di jalan umum ramai alih-alih menggunakan dinamometer atau jalur tertutup yang aman.</p>
  </details>
  <details>
  <summary><h3>E. Perekaman Grafik Multi-Parameter (Data Logging) dan Deteksi Misfire/Knock</h3></summary>
  <p><strong>Catatan:</strong> Teknik menyandingkan 4–6 sinyal kunci pada satu sumbu waktu yang sama untuk menangkap gangguan sesaat yang tidak tertangkap tampilan angka tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang konfigurasi channel logging yang ramping agar laju sampling OBD-II tetap cukup tinggi untuk menangkap transien.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Keterbatasan bandwidth OBD-II: memilih 30 PID sekaligus menurunkan laju sampling hingga &lt;1 Hz sehingga lonjakan sesaat terlewat.</li>
    <li>Grup channel yang disarankan untuk gangguan tenaga: RPM, Beban/MAP, MAF, Sudut Pengapian, STFT/Lambda, dan TPS.</li>
    <li>Analisis korelasi kejadian: penurunan sudut pengapian mendadak tepat saat beban naik adalah tanda jelas aktivasi kontrol knock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>f_sample ≈ bandwidth_kanal / jumlah_PID (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih maksimal 5–8 PID paling relevan pada setiap sesi rekaman data agar resolusi waktu tetap memadai (tipikal 5–15 Hz pada CAN).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada log akselerasi gigi 3, tercatat RPM naik halus tetapi sudut pengapian anjlok dari 16° BTDC ke 8° BTDC tepat saat MAP melewati 140 kPa abs, disertai lambda turun ke 0,82. Pola ini mengarah pada detonasi/knock akibat oktan bahan bakar atau IAT tinggi. Latihan: pilih 6 PID wajib untuk mendiagnosis keluhan mobil tersendat saat menanjak.</p>
  <h4>Batas Cakupan</h4><p>Laju sampling protokol lawas (ISO 9141/K-Line) jauh lebih lambat dibanding CAN 500 kbps.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13D dan 15C. Menghubungkan ke Bab 17–18 (verifikasi kalibrasi). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Merekam seluruh daftar PID sekaligus lalu menyimpulkan tidak terjadi drop pengapian atau lean spike hanya karena titik anomali terlewat di antara sampel.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Mekanis Dasar Sebelum Menyalahkan Sistem Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Pengingat disiplin diagnostik bahwa EMS selalu bergantung pada kesehatan mekanis mesin (kompresi, timing, suplai bahan bakar, dan saluran buang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan penyelidikan data elektronik harus dilengkapi pengujian fisik mekanis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Masalah mekanis klasik yang memicu gejala &#x27;elektronik&#x27;: kompresi rendah, kebocoran katup, rantai timing melompat, dan katalis buntu.</li>
    <li>Korelasi data: tekanan vakum manifold idle terlalu tinggi (kPa abs mendekati 50–60 kPa) sering menandakan masalah timing atau kompresi rendah.</li>
    <li>Aturan emas: verifikasi mekanis, kelistrikan dasar (daya/massa), lalu sensor/aktuator sebelum mempertimbangkan penggantian ECU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Vakum idle normal mesin bensin atmosferik sehat ≈ 28–38 kPa abs (setara −63 hingga −73 kPa gauge).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji tekanan kompresi, uji kebocoran silinder (leak-down), atau uji tekanan balik knalpot bila data sensor sudah valid tetapi gejala tetap bertahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin dengan P0300 dan tenaga loyo mencatat MAP idle 52 kPa abs (seharusnya ~33 kPa abs) serta LTFT +4%. Pemeriksaan mekanis mengungkap sabuk timing meleset satu gigi. Latihan: sebutkan dampak katalis tersumbat terhadap bacaan tekanan manifold dan daya putaran tinggi.</p>
  <h4>Batas Cakupan</h4><p>Standar tekanan kompresi minimum harus merujuk buku panduan servis tipe mesin spesifik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A–16E. Menghubungkan ke Bab 20 (studi kasus diagnostik terpadu). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengganti ECU mesin mahal padahal akar kerusakan berupa katalis mampet, kompresi bocor, atau soket massa blok berkarat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Konsep Kalibrasi Mesin dan Peta Kontrol (Remapping/ECU Tuning)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep dasar kalibrasi pabrikan, struktur tabel 2D/3D yang lazim diubah pada remapping (target lambda, pengapian, boost, batas torsi), peran dinamometer dalam validasi, serta perbedaan pendekatan konservatif vs ekstrem tanpa mengajarkan pemrograman ECU mendalam.</p>
  <details>
  <summary><h3>A. Tujuan Kalibrasi Pabrikan vs Motivasi Remapping Aftermarket</h3></summary>
  <p><strong>Catatan:</strong> Pemahaman mengapa pabrikan menyisakan margin tertentu pada kalibrasi standar (kualitas bensin global, iklim ekstrem, emisi, dan umur komponen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan trade-off yang harus dikorbankan ketika memodifikasi kalibrasi standar pabrikan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kalibrasi OEM wajib aman beroperasi di bensin beroktan lebih rendah, ketinggian ekstrem, temperatur −30 °C hingga +50 °C, dan interval servis panjang.</li>
    <li>Remapping aftermarket umumnya mengklaim optimasi daya/torsi dengan mempersempit margin keamanan tersebut.</li>
    <li>Persyaratan wajib sebelum kalibrasi: kesehatan mekanis 100%, bahan bakar konsisten, dan kesadaran dampak emisi/garansi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Margin rekayasa: M_knock (margin sudut terhadap detonasi), M_EGT (margin suhu gas buang), M_mech (margin beban mekanis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks perbandingan kondisi operasi standar (OEM) vs modifikasi untuk empat dimensi: tenaga, konsumsi, margin termal, dan emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasik: sebuah mesin turbo diproduksi dalam dua varian daya berbeda (150 hp dan 180 hp) memakai komponen mekanis serupa namun batas torsi/boost berbeda; meski demikian, versi daya tinggi sering memakai sistem pendinginan atau pelapisan piston berbeda yang wajib diverifikasi. Latihan: sebutkan tiga alasan pabrikan tidak selalu menyetel mesin pada daya puncak absolut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cara meretas/dump biner firmware ECU, bypass proteksi immobilizer, atau modifikasi kode assembly ECU.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8–12. Menghubungkan ke Subbab 17B dan Bab 18–19. Sumber: Guzzella &amp; Onder (2010); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap remapping yang menjanjikan &#x27;daya naik +30% sekaligus jauh lebih irit tanpa efek samping&#x27; selalu bebas pengorbanan emisi atau durabilitas.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Tabel Kontrol Kunci: Lambda, Pengapian, Boost, dan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan tingkat konseptual pada peta 2D/3D utama yang saling berhubungan di dalam struktur kalibrasi EMS modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa perubahan pada satu peta (misal target boost) wajib diselaraskan dengan peta lain (bahan bakar, pengapian, dan batas torsi).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Peta target lambda (AFR): menjaga keseimbangan daya, pendinginan termal, dan efisiensi katalis.</li>
    <li>Peta sudut pengapian dasar: menentukan posisi puncak tekanan dan margin terhadap detonasi.</li>
    <li>Peta batas torsi dan target boost: mengoordinasikan beban udara maksimum terhadap kapasitas turbo, kopling, dan transmisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi 2D umum: λ_target(n, L), θ_base(n, L), p_boost_target(n, T_req).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit keterkaitan lintas tabel: bila menaikkan sumbu beban maksimum (misal dari 150 kPa menjadi 200 kPa), pastikan seluruh sumbu peta pengapian dan bahan bakar mencakup rentang beban baru tanpa ekstrapolasi buta.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target boost dinaikkan dari 0,8 bar ke 1,2 bar namun sumbu peta pengapian masih berhenti di 0,9 bar, ECU akan memakai angka pengapian baris 0,9 bar yang terlalu maju untuk tekanan 1,2 bar dan memicu ketukan parah. Latihan: jelaskan keterkaitan antara perubahan ukuran injektor dan stabilitas idle.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep fungsi peta; tata letak alamat memori heksadesimal (file A2L/XDF) tidak diajarkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8A, 9A, dan 12D. Menghubungkan ke Subbab 17C. Sumber: Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan file remap generik (&#x27;one-size-fits-all map&#x27;) hasil unduhan tanpa verifikasi log aktual kendaraan.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Kalibrasi Berbasis Dinamometer dan Instrumen Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Alasan pengujian pada dinamometer sasis (dyno) dengan sensor wideband eksternal dan pemantauan ketukan/EGT merupakan standar verifikasi profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan tuning &#x27;perasaan pengemudi&#x27; dibanding pengukuran terinstrumentasi di lingkungan terkendali.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dinamometer memungkinkan kondisi beban tunak (steady-state) dan sapuan terkendali (sweep) yang dapat diulang secara akurat.</li>
    <li>Faktor koreksi daya standar (SAE J1349 / DIN 70020) agar perbandingan sebelum-sesudah bebas bias perubahan suhu dan tekanan ruang.</li>
    <li>Pemantauan wajib selama pengujian: lambda wideband aktual, aktivitas retardasi knock, IAT, EGT, dan tekanan bahan bakar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P_koreksi = P_ukur · CF(p_atm, T_ruang, kelembaban); kurva daya P = T · ω = (T · n) / 9.549 (P dalam kW, T dalam N·m, n dalam rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kondisi awal (baseline run) dengan kendaraan standar yang sehat sebelum melakukan modifikasi apa pun, lalu bandingkan kurva torsi/daya serta data lambda pada suhu operasi serupa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 5.500 rpm dengan torsi terukur 240 N·m, daya mekanik poros P = (240 × 5.500) / 9.549 = 138,2 kW (≈185,4 hp). Latihan: hitung daya dalam kW bila torsi 290 N·m pada 4.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan metode koreksi dyno (inercial vs eddy-current) dapat menggeser angka daya puncak; fokuslah pada persentase kenaikan relatif sebelum-sesudah di alat yang sama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A–17B dan 16E. Menghubungkan ke Bab 18 (batas keselamatan). Sumber: Bosch (2022); Heywood (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengira pembacaan angka dyno tertinggi satu tarikan tanpa pemantauan lambda dan knock adalah bukti kalibrasi berkualitas.</p>
  </details>
  <details>
  <summary><h3>D. Tingkat Modifikasi: Stage 1, Stage 2, dan Modifikasi Perangkat Keras</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan terminologi industri informal (Stage 1/2/3) beserta implikasi teknis terhadap batas aliran udara, pendinginan, dan komponen penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kalibrasi ulang perangkat keras standar (Stage 1) dari modifikasi yang menuntut perubahan fisik pendukung.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Stage 1 (perangkat keras standar): memanfaatkan margin pabrik dengan ketergantungan kuat pada bahan bakar beroktan sesuai.</li>
    <li>Stage 2 (pendukung aliran/pendinginan): umumnya disertai peningkatan intercooler/jalur udara untuk menurunkan IAT dan tekanan balik.</li>
    <li>Perluasan ekstrem (turbo/injektor lebih besar): mewajibkan kalibrasi ulang total dan perhitungan ulang batas kekuatan internal mesin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan beban spesifik (BMEP) dan aliran massa udara puncak (g/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap peningkatan target daya didahului pemeriksaan kapasitas sistem pendukung: pompa bahan bakar, IDC injektor (&lt;85%), efisiensi intercooler, dan batas torsi kopling/transmisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan target boost di atas kapasitas intercooler standar sering menyebabkan lonjakan IAT &gt;70 °C setelah dua kali akselerasi (heat soak), memaksa ECU memundurkan pengapian sehingga tenaga nyata justru merosot. Latihan: sebutkan tiga komponen pendukung yang paling cepat menjadi bottleneck pada mesin turbo modern.</p>
  <h4>Batas Cakupan</h4><p>Istilah &#x27;Stage&#x27; tidak memiliki definisi standar resmi SAE/ISO dan sangat bervariasi antar-bengkel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A–17C dan Bab 6E. Menghubungkan ke Bab 18 (keselamatan &amp; integritas). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengejar label angka Stage tinggi dengan melepas perangkat kontrol emisi (decat/DPF delete), yang melanggar hukum di banyak yurisdiksi (Bab 19).</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Berbasis Torsi Modern vs Metode Lama (Piggyback Module)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan konseptual antara remapping langsung peta ECU dibanding penggunaan modul piggyback yang memanipulasi sinyal sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan dan risiko keselamatan modul piggyback yang menipu bacaan tekanan MAP/rel bahan bakar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Modul piggyback mencegat sinyal sensor (misal MAP atau FRP) agar terlihat lebih rendah sehingga ECU otomatis menaikkan boost/tekanan.</li>
    <li>Efek samping penipuan sinyal: merusak perhitungan beban di model torsi transmisi, pemantauan katalis, dan batas pengaman overboost.</li>
    <li>Keunggulan kalibrasi transparan: menjaga keterlacakan nilai fisis asli yang dilihat ECU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Galat estimasi beban = (Nilai_asli − Nilai_termodifikasi) / Nilai_asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah suatu metode modifikasi mempertahankan akurasi seluruh fitur keselamatan bawaan (knock control, batas EGT, batas torsi transmisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah modul piggyback yang mengurangi bacaan MAP sebesar 20% membuat ECU memerintahkan boost jauh lebih tinggi; akibatnya saat selang bocor atau terjadi overboost, fitur pengaman ECU pun tertipu sebesar 20%. Latihan: jelaskan mengapa manipulasi sensor tekanan rel bahan bakar dapat mengacaukan diagnosa misfire.</p>
  <h4>Batas Cakupan</h4><p>Tidak merekomendasikan merek atau produk modifikasi komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12D dan 17B. Menghubungkan ke Bab 18 (implikasi keselamatan). Sumber: Kiencke &amp; Nielsen (2005); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor atau modul penipu sensor temperatur (IAT resistor mod) dengan keyakinan bahwa hal itu aman untuk menambah tenaga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Implikasi Keselamatan, Emisi, dan Integritas Mekanikal pada Remapping</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan risiko teknis nyata akibat modifikasi parameter kontrol mesin tanpa disiplin rekayasa: detonasi/LSPI, temperatur gas buang ekstrem, kegagalan proteksi sensor, serta beban berlebih pada kopling, transmisi, dan turbocharger.</p>
  <details>
  <summary><h3>A. Bahaya Detonasi, Pre-Ignition, dan LSPI pada Beban Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan mekanisme ketukan konvensional (knock) dengan penyalaan dini kecepatan rendah (LSPI) yang dapat menghancurkan piston seketika pada mesin turbo GDI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mengejar torsi terlalu tinggi di putaran rendah (&lt;2.500 rpm) pada mesin turbo berisiko fatal bagi ring land piston.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Detonasi (knock): penyalaan spontan campuran akhir setelah percikan busi; dapat dideteksi dan dimitigasi oleh sensor knock.</li>
    <li>LSPI (Low-Speed Pre-Ignition): penyalaan dini sebelum busi menyala akibat tetesan oli atau titik panas pada putaran rendah dan beban tinggi.</li>
    <li>Tekanan puncak silinder melonjak sangat tajam melebihi batas rancangan mekanikal piston dan setang seher.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_max = tekanan puncak silinder (bar), BMEP = Brake Mean Effective Pressure (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunda kurva puncak boost pada putaran terlalu rendah dan patuhi spesifikasi pelumas tahan-LSPI (misal API SP / ILSAC GF-6) bila kendaraan mensyaratkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Memaksa boost maksimum pada gigi 5 di 1.800 rpm untuk mengejar &#x27;rasa jambakan torsi&#x27; memperbesar risiko LSPI secara drastis dibanding membangun puncak torsi lebih halus di 2.800–3.500 rpm. Latihan: mengapa sensor knock tidak selalu cukup cepat untuk menyelamatkan piston dari LSPI?</p>
  <h4>Batas Cakupan</h4><p>Analisis metalurgi kelelahan ring land piston berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9C dan 12A. Menghubungkan ke Subbab 18B. Sumber: Heywood (2018); Stone (2012).</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan target torsi puncak di putaran rendah pada mesin GDI turbo berkapasitas kecil sambil tetap memakai oli tidak sesuai spesifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Penghapusan Proteksi Termal, Sensor Knock, dan DTC (DTC-Off)</h3></summary>
  <p><strong>Catatan:</strong> Risiko besar praktik curang dalam remapping yang mematikan fungsi keselamatan ECU demi menyembunyikan gejala gangguan atau kode error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsekuensi langsung dari menonaktifkan tabel proteksi EGT, sensitivitas sensor knock, atau topeng kode DTC.</p>
  <h4>Poin bahasan</h4><ul>
    <li>DTC-Off (masking kode): menghilangkan lampu MIL tanpa menghilangkan penyebab gangguan (membutakan pengemudi dan mekanik).</li>
    <li>Mematikan proteksi temperatur komponen: katalis meleleh, sudu turbin retak termal, atau katup buang terbakar.</li>
    <li>Menurunkan sensitivitas sensor knock: membuat ECU diam saat detonasi parah sedang menghancurkan ruang bakar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fitur keselamatan kritis (Safety-Critical): knock feedback, overboost cut, EGT protection, over-rev fuel cut, dan validasi APP/TPS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa etika dan keselamatan sebelum menerima hasil remapping: pastikan tidak satu pun proteksi keselamatan utama maupun DTC relevan dimatikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bengkel yang tidak bertanggung jawab mematikan kode P0420 dan P0171 saat mobil diserahkan ke pelanggan; enam bulan kemudian mesin mengalami kerusakan piston akibat beroperasi miskin tanpa satu pun peringatan MIL. Latihan: sebutkan dampak jangka panjang bila batas putaran maksimum (rev limiter) dinaikkan melampaui batas dinamika pegas katup.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada analisis risiko rekayasa; bukan panduan untuk memodifikasi masker DTC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8F, 9C, dan 14B. Menghubungkan ke Bab 19 (etika dan legalitas). Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya lampu MIL pasca-remap otomatis menjamin mesin beroperasi sehat.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Campuran Miskin Berlebih (Lean Spike) dan Tekanan Bahan Bakar Drop</h3></summary>
  <p><strong>Catatan:</strong> Analisis konsekuensi termal dan mekanikal ketika kapasitas pompa bensin atau injektor tidak mencukupi target daya baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin keamanan sistem bahan bakar dan mengenali gejala awal bahan bakar habis (leaning out) pada log.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Saat tekanan rel bahan bakar turun di bawah target pada putaran tinggi, campuran seketika mengurus drastis.</li>
    <li>Suhu pembakaran melompat tinggi, meningkatkan risiko melelehnya elektroda busi dan lubang pada mahkota piston.</li>
    <li>Indikator bahaya pada log: IDC &gt;90%, FRP aktual turun &gt;10% dari target, dan lambda WOT merangkak naik (misal dari 0,84 ke 0,98).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Deviasi tekanan rel Δp_rail = (FRP_target − FRP_aktual) / FRP_target; batas aman IDC ≤ 85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan syarat penghentian uji (abort criteria) saat validasi beban penuh: hentikan uji segera bila lambda WOT melebihi target lebih dari +0,04 atau tekanan rel turun tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila target λ_WOT adalah 0,83 namun pada 5.800 rpm terbaca 0,95 disertai penurunan tekanan rel 25%, uji wajib dihentikan segera untuk memeriksa pompa tekanan tinggi/rendah. Latihan: jelaskan mengapa busi yang lebih dingin tidak dapat menggantikan kekurangan pasokan bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem pompa tangki kompetisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6E dan 16E. Menghubungkan ke Subbab 18D. Sumber: Heywood (2018); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengejar tambahan boost terus-menerus tanpa memeriksa kecukupan kapasitas pompa bahan bakar pada putaran puncak.</p>
  </details>
  <details>
  <summary><h3>D. Beban Termal dan Mekanikal pada Transmisi, Kopling, dan Turbocharger</h3></summary>
  <p><strong>Catatan:</strong> Pemahaman bahwa batas ketahanan drivetrain dan sistem pendinginan sering kali tercapai jauh sebelum blok mesin retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai titik lemah mekanikal di luar ruang bakar ketika torsi dan daya mesin dinaikkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kopling kering/basah dan transmisi otomatis memiliki peringkat torsi maksimum (torque rating) yang ketat.</li>
    <li>Turbocharger mengalami lonjakan temperatur bantalan/minyak dan risiko overspeed bila dipaksa bekerja di luar pulau efisiensi peta kompresor.</li>
    <li>Sistem pendingin cairan dan oli standar mungkin gagal membuang panas ekstra pada beban berkepanjangan (tanjakan panjang/sirkuit).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor beban daya spesifik ΔP/P_0 (%), rasio tekanan kompresor PR terhadap batas kecepatan poros turbo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan torsi puncak pasca-remap terhadap spesifikasi pabrik transmisi/kopling yang terpasang sebelum menyetujui angka target modifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah transmisi CVT berperingkat torsi 280 N·m yang menerima remap 340 N·m rentan mengalami selip sabuk baja dan panas berlebih oli transmisi dalam pemakaian harian normal. Latihan: sebutkan dua tanda fisik awal bahwa intercooler standar sudah mengalami kejenuhan termal.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelelahan roda gigi transmisi dan pelumasan tribologi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12C–12D dan 17D. Menghubungkan ke Bab 19 (garansi dan tanggung jawab). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas torsi mesin semata tanpa memperhatikan peringkat torsi transmisi dan kapasitas pembuangan panas radiator.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Modifikasi Kalibrasi terhadap Emisi Gas Buang dan Kesehatan Publik</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan bagaimana perubahan target lambda, pengapian, dan penghapusan komponen emisi mendongkrak polutan berbahaya (HC, CO, NOx, dan PM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan fisis antara strategi kontrol remapping terhadap lonjakan polutan udara.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengayaan berlebih (λ &lt; 0,85) menyebabkan lonjakan tajam CO dan hidrokarbon tak terbakar (HC) serta pembentukan jelaga/partikulat.</li>
    <li>Maju pengapian berlebih dan campuran miskin ringan meningkatkan temperatur puncak yang memicu lonjakan NOx.</li>
    <li>Melepas katalis konverter (catless) atau filter partikulat dapat melipatgandakan emisi polutan puluhan kali lipat di luar batas legal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Polutan terukur: HC (ppm atau g/km), CO (% atau g/km), NOx (ppm atau g/km), PM (mg/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap optimasi jalan raya tetap mempertahankan seluruh perangkat kontrol emisi aktif (katalis, O2 sensor, PCV, EVAP, EGR).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kendaraan yang telah di-remap tanpa katalis dan dengan target kaya berlebihan terjebak macet perkotaan, gas CO dan HC beracun langsung terhirup pengguna jalan di sekitarnya tanpa konversi katalitik. Latihan: jelaskan trade-off emisi NOx vs CO ketika target AFR digeser dari 14,7 ke 15,6.</p>
  <h4>Batas Cakupan</h4><p>Rincian kimia reaksi reduksi/oksidasi di dalam katalis tiga arah dibahas mendalam pada Buku 20.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D dan 11A. Menghubungkan ke Bab 19 (legalitas emisi). Sumber: Heywood (2018); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan penghapusan katalis membuat &#x27;emisi tetap sama&#x27; hanya karena mesin terasa lebih responsif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Etika, Legalitas Emisi, dan Garansi dalam Modifikasi Kontrol Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek etika profesi rekayasa dan bengkel, regulasi antipenggantian/anti-tampering perangkat emisi, risiko pembatalan garansi serta klaim asuransi, dan standar transparansi dokumentasi kepada pemilik kendaraan.</p>
  <details>
  <summary><h3>A. Prinsip Anti-Tampering dan Kepatuhan Regulasi Emisi Jalan Raya</h3></summary>
  <p><strong>Catatan:</strong> Landasan hukum dan etika mengapa modifikasi yang merusak kepatuhan emisi dilarang untuk kendaraan jalan raya di berbagai yurisdiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan modifikasi sah (street-legal / tersertifikasi emisi) dari pelanggaran hukum anti-tampering perangkat emisi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Larangan memodifikasi atau menonaktifkan komponen kendali emisi (katalis, EGR, EVAP, O2, monitor OBD-II) pada kendaraan umum.</li>
    <li>Konsep &#x27;off-road / closed-course competition use only&#x27; beserta batas penerapannya yang ketat.</li>
    <li>Tanggung jawab etis teknisi/tuner untuk menolak permintaan penonaktifan lampu MIL atau pemalsuan kesiapan emisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan emisi, anti-tampering, sertifikasi homologasi tipe kendaraan, inspeksi berkala emisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan batas kerja profesional bengkel: verifikasi status peruntukan kendaraan (jalan raya vs lintasan tertutup) dan tolak pekerjaan yang sengaja menonaktifkan monitor OBD-II.</p>
  <h4>Contoh &amp; latihan</h4><p>Di banyak negara, bengkel yang sengaja melepas katalis atau memasang software &#x27;DTC-off&#x27; dapat dikenakan sanksi denda administratif berat serta tanggung jawab hukum. Latihan: uraikan perbedaan etis antara mengoptimalkan efisiensi mesin secara sah dibanding memanipulasi hasil uji emisi.</p>
  <h4>Batas Cakupan</h4><p>Aturan hukum dan besaran denda spesifik berbeda di tiap negara/yurisdiksi (periksa regulasi nasional terkini).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13E dan 18E. Menghubungkan ke Subbab 19B. Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa selama pemilik kendaraan menyetujui, bengkel bebas dari tanggung jawab hukum/etika atas pematian perangkat emisi.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Modifikasi ECU oleh Pabrikan dan Implikasi Garansi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana dealer resmi mengidentifikasi riwayat pemrograman ulang (flash counter, CalID, CVN) saat menangani klaim garansi powertrain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan kausal antara modifikasi perangkat lunak ECU dengan penolakan klaim garansi dan potensi implikasi asuransi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Indikator deteksi pabrikan: ketidaksesuaian CVN (Mode $09), lonjakan jumlah flash counter, dan rekaman beban/torsi maksimum historis.</li>
    <li>Mengembalikan perangkat lunak ke file standar (&#x27;flash back to stock&#x27;) tetap sering meninggalkan jejak CVN/counter di memori ECU.</li>
    <li>Potensi risiko klaim asuransi apabila daya kendaraan meningkat jauh tanpa pelaporan perubahan spesifikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Flash counter (pencacah pemrograman ulang), CVN (Calibration Verification Number), jejak parameter puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri penjelasan tertulis kepada pelanggan mengenai potensi pembatalan garansi powertrain sebelum melakukan pemrograman ulang apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sebuah mesin mengalami kerusakan piston dan dibawa ke dealer, alat diagnostik pabrikan membandingkan CVN aktual terhadap basis data pusat; ketidaksesuaian langsung menandai kendaraan pernah dimodifikasi sehingga klaim garansi mesin ditolak. Latihan: jelaskan mengapa mengembalikan file standar tidak otomatis menyembunyikan riwayat flash.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum perlindungan konsumen mengenai garansi kendaraan bervariasi antar-negara.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13E dan 17A. Menghubungkan ke Subbab 19C. Sumber: SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan remapping &#x27;100% tidak terdeteksi oleh dealer&#x27; sebagai janji pemasaran kepada pemilik kendaraan.</p>
  </details>
  <details>
  <summary><h3>C. Dokumentasi Transparan, Persetujuan Tertulis, dan Pengarsipan File Asli</h3></summary>
  <p><strong>Catatan:</strong> Standar praktik bengkel profesional untuk mendokumentasikan baseline kendaraan, batasan penggunaan, serta menyimpan salinan file kalibrasi asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist dokumentasi wajib sebelum dan sesudah pekerjaan kalibrasi/diagnostik EMS.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penyimpanan arsip cadangan (backup) file asli pemilik secara aman untuk pemulihan bila terjadi masalah.</li>
    <li>Laporan sebelum-sesudah: kode DTC awal/akhir, data log utama (lambda, knock, boost), dan hasil dyno terstandar bila ada.</li>
    <li>Persetujuan tertulis (informed consent) yang mencantumkan rekomendasi oktan bensin, jadwal servis lebih rapat, dan batasan garansi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar arsip wajib: VIN, CalID/CVN awal, hasil uji kesehatan pra-tune, log validasi akhir, lembar persetujuan pemilik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lembar serah terima standar: pastikan pemilik mengetahui secara eksplisit perubahan persyaratan bahan bakar (misal wajib bensin beroktan tinggi) pasca-modifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pemilik membeli mobil bekas yang ternyata pernah di-remap namun tidak diberi tahu; ia mengisi bensin oktan rendah dan mengalami kerusakan detonasi. Arsip transparansi melindungi semua pihak dan mencegah kecelakaan serupa. Latihan: sebutkan empat informasi minimum dalam laporan serah terima pasca-kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan data pribadi pelanggan harus mematuhi kebijakan privasi lokal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A–19B dan 17C. Menghubungkan ke Subbab 19D. Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengubah kalibrasi kendaraan tanpa menyimpan salinan file standar asli dan tanpa catatan spesifikasi bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Etika Penjualan Kembali Kendaraan yang Telah Dimodifikasi</h3></summary>
  <p><strong>Catatan:</strong> Kewajiban keterbukaan informasi saat menjual kendaraan yang memiliki perubahan kalibrasi ECU atau komponen mesin non-standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko hukum dan keselamatan jika modifikasi mesin disembunyikan dari pembeli berikutnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pembeli baru yang tidak mengetahui adanya modifikasi dapat salah memilih oktan bahan bakar atau jadwal perawatan.</li>
    <li>Risiko kegagalan uji emisi tahunan akibat status CVN atau perangkat keras tidak standar.</li>
    <li>Praktik terbaik: menyertakan seluruh riwayat modifikasi dan dokumen pengembalian ke standar bila diminta.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip itikad baik (full disclosure) dan keterlacakan riwayat servis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memeriksa kendaraan bekas sebelum pembelian (pre-purchase inspection), jalankan Mode $01, Mode $03/$0A, dan Mode $09 (CVN/CalID) untuk memverifikasi kondisi asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi pra-pembelian pada sedan turbo bekas mengungkap monitor EVAP dan katalis berstatus Unsupported/Disabled disertai CVN asing—penemuan yang menyelamatkan pembeli dari biaya pemulihan besar. Latihan: sebutkan tiga hal terkait EMS yang wajib diverifikasi saat membeli mobil bekas modern.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan kontrak jual-beli mengikuti hukum perdata setempat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A–19C. Menghubungkan ke Subbab 19E. Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak masalah merahasiakan remapping ekstrem karena fisik eksterior ruang bakar terlihat standar.</p>
  </details>
  <details>
  <summary><h3>E. Tanggung Jawab Profesional Teknisi dan Batas Kompetensi</h3></summary>
  <p><strong>Catatan:</strong> Kerangka pengambilan keputusan profesional ketika menghadapi permintaan perbaikan atau modifikasi di luar batas alat, data, atau keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan batasan etis dan teknis bagi teknisi otomotif serta insinyur kalibrasi pemula.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengutamakan keselamatan pengemudi, penumpang, dan pengguna jalan di atas target angka daya puncak.</li>
    <li>Menolak menggunakan berkas kalibrasi tanpa verifikasi sumber atau alat bajakan yang tidak stabil.</li>
    <li>Merujuk kepada spesialis berlisensi atau dokumentasi pabrikan saat menghadapi subsistem keselamatan fungsional (ISO 26262) atau keamanan siber.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Integritas profesional, batas kompetensi, dokumentasi bukti teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji 3 pertanyaan sebelum menyetujui pekerjaan: (1) Apakah aman bagi manusia &amp; komponen? (2) Apakah legal secara emisi jalan raya? (3) Apakah hasilnya dapat saya verifikasi dengan instrumen terkalibrasi?</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang mekanik menolak permintaan menonaktifkan batas kecepatan elektronik pada kendaraan komersial berban beban standar karena mengancam keselamatan lalu lintas. Latihan: rumuskan tanggapan profesional ketika pelanggan meminta lampu check engine dipadamkan secara permanen lewat software.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada etika teknik umum di bidang otomotif/EMS.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A–19D. Menghubungkan ke Bab 20 (studi kasus terpadu). Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pekerjaan modifikasi di luar kemampuan alat diagnostik demi kepuasan pelanggan jangka pendek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Diagnostik Terpadu dan Verifikasi Pasca-Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh konsep buku—sensor, aktuator, kontrol pembakaran, OBD-II, CAN-bus, data langsung, serta pertimbangan keselamatan—dalam lima skenario diagnostik end-to-end hingga verifikasi akhir.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: P0171 (Campuran Miskin) pada Mesin Bensin Atmosferik</h3></summary>
  <p><strong>Catatan:</strong> Penerapan lengkap pembacaan Freeze Frame, matriks Fuel Trim idle vs 2.500 rpm, uji asap kebocoran vakum, dan verifikasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi alur diagnosis sistematis dari kemunculan lampu MIL hingga bukti pemulihan LTFT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gejala awal: lampu MIL menyala, idle sedikit kasar saat berhenti di lampu merah, kode P0171 (Bank 1 Too Lean).</li>
    <li>Data Freeze Frame &amp; Live Data: pada idle STFT +14%, LTFT +18%, MAF 1,9 g/s (seharusnya ~2,6 g/s); pada 2.500 rpm STFT +2%, LTFT +3%.</li>
    <li>Isolasi &amp; verifikasi: uji asap mengungkap retak pada selang PCV di hilir throttle; setelah diganti dan diuji jalan, LTFT turun stabil ke +1,5%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P0171, Freeze Frame, STFT/LTFT, uji asap tekanan rendah (smoke test).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil uji sebelum dan sesudah perbaikan pada titik putaran sama; pastikan Mode $07 kosong dan seluruh monitor terkait selesai Complete.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan terpadu: jika data menunjukkan pola sebaliknya (idle +3%, 2.500 rpm +22%) disertai penurunan tekanan rel dari 350 kPa ke 250 kPa, tuliskan hipotesis utama dan alat uji berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Skenario bersifat kasus ajar sintetis berbasis prinsip fisika EMS umum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2E, 14C, dan 16A. Menghubungkan ke Subbab 20B. Sumber: Bosch (2022); SAE J1979 (2012).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sensor O2 Bank 1 Sensor 1 hanya karena namanya muncul di sekitar pembahasan kode campuran miskin.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: P0299 (Underboost) dan Perlambatan Respons pada Mesin Turbo</h3></summary>
  <p><strong>Catatan:</strong> Penelusuran kombinasi data MAP target vs aktual, WGDC solenoid boost, inspeksi pipa intercooler, dan pengujian aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab kebocoran udara bertekanan dari kegagalan solenoid kontrol boost atau kerusakan mekanis wastegate.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gejala awal: akselerasi loyo di jalan menanjak, MIL menyala dengan kode P0299 (Turbocharger Underboost).</li>
    <li>Data log WOT gigi 3: MAP target 210 kPa abs, MAP aktual tertahan di 155 kPa abs sementara WGDC naik hingga 92% dan LTFT sedikit negatif saat boost.</li>
    <li>Temuan fisik: klem selang keluaran intercooler longgar sehingga udara terukur MAF bocor keluar; pasca-perbaikan boost kembali mencapai 208 kPa abs dengan WGDC ~58%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P0299, MAP target vs aktual, WGDC (%), boost leak test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan boost leak test bertekanan rendah aman untuk memeriksa seluruh jalur dari kompresor hingga throttle body sebelum membongkar unit turbo.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan terpadu: mengapa nilai LTFT/STFT pada mesin berbasis MAF cenderung bergeser ke arah kaya (negatif) ketika selang pasca-intercooler bocor pada kondisi boost?</p>
  <h4>Batas Cakupan</h4><p>Kasus ajar sintetis; ambang angka tekanan mengikuti mesin turbo penumpang tipikal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C dan 12B. Menghubungkan ke Subbab 20C. Sumber: Bosch (2022); Guzzella &amp; Onder (2010).</p>
  <h4>Kesalahan umum</h4><p>Mengganti unit turbocharger baru padahal hanya ada kebocoran kecil pada selang karet atau diafragma diverter valve.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Misfire Intermiten Silinder #3 Tanpa Kode Sensor (Mode $06)</h3></summary>
  <p><strong>Catatan:</strong> Diagnosis getaran ringan saat akselerasi dengan memanfaatkan penghitung misfire Mode $06, uji tukar silinder (swap test), dan verifikasi kelistrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan efisiensi penggunaan uji tukar komponen untuk memisahkan masalah pengapian, injektor, atau kompresi mekanis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gejala: mesin tersendat singkat saat menyalip beban berat; lampu MIL tidak menyala dan Mode $03 kosong.</li>
    <li>Pemeriksaan Mode $06 mengungkap misfire silinder #3 mencatat 14 hitungan (batas MIL = 25), silinder lain 0.</li>
    <li>Uji tukar: koil #3 dipindah ke #1 → misfire berpindah ke silinder #1, memastikan kerusakan isolasi koil #3 tanpa mengganti suku cadang secara acak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mode $06, MID/TID misfire counter, swap test koil/busi/injektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji tukar satu variabel per langkah (koil terlebih dahulu, lalu busi, lalu injektor bila perlu) agar sumber masalah terisolasi secara pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan terpadu: bila setelah menukar koil dan busi, misfire tetap bertahan di silinder #3, sebutkan dua pengujian lanjutan paling logis yang harus dilakukan.</p>
  <h4>Batas Cakupan</h4><p>Pastikan isolasi kabel aman dan jangan menahan tegangan tinggi koil saat tangan basah atau mesin berjalan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D, 9D, dan 14E. Menghubungkan ke Subbab 20D. Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengganti satu set lengkap koil dan injektor tanpa pernah membuktikan komponen mana yang sebenarnya gagal.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Kegagalan Komunikasi CAN-Bus (U0100) dan Mesin Gagal Start</h3></summary>
  <p><strong>Catatan:</strong> Penerapan langkah sistematis pemeriksaan DLC Pin 16/4/5, resistansi terminasi Pin 6–14, serta isolasi cabang jaringan CAN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi kegagalan komunikasi powertrain akibat gangguan kabel atau modul pengganggu tanpa mengganti ECU secara gegabah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gejala: starter berputar namun mesin tidak mau hidup, lampu peringatan dasbor menyala semua, scan tool menampilkan U0100 (Lost Comm with ECM).</li>
    <li>Pengukuran fisik pada DLC: Pin 16–4 = 12,4 V (normal); resistansi Pin 6–14 saat aki dilepas = 0,4 Ω (korslet keras antar kabel CAN-H dan CAN-L).</li>
    <li>Pelacakan: inspeksi visual menemukan kabel CAN-H dan CAN-L terjepit dan terkelupas di dekat dudukan mesin; pasca-perbaikan terpilin ulang, resistansi kembali 60,2 Ω dan mesin menyala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U0100, DLC Pin 6/14, resistansi terminasi 60 Ω, V_diff CAN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan pemeriksaan lapisan fisik (tegangan &amp; resistansi tanpa daya) sebelum menganggap modul elektronik utama mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan terpadu: jika resistansi Pin 6–14 normal (60 Ω) dan sinyal tegangan simetris di sekitar 2,5 V namun hanya ECM yang tidak merespons, komponen apa yang harus diperiksa langsung pada soket ECM?</p>
  <h4>Batas Cakupan</h4><p>Jangan menusuk isolasi kabel CAN secara merusak; gunakan probe jarum belakang (back-probe) yang disegel kembali bila terbuka.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13B dan 15A–15E. Menghubungkan ke Subbab 20E. Sumber: Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Membeli dan memasang ECU baru sebelum memperbaiki korsleting kabel bus yang langsung melumpuhkan modul baru tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Evaluasi Pra-Beli dan Audit Keselamatan Kendaraan Bekas Ter-Remap</h3></summary>
  <p><strong>Catatan:</strong> Integrasi pembacaan Mode $01, $03/$0A, $06, $09 (CalID/CVN), dan log jalan singkat untuk menilai apakah sebuah kendaraan layak dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit menyeluruh terhadap kondisi elektronik, integritas emisi, dan tanda modifikasi pada kendaraan bekas modern.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemeriksaan Mode $09 menunjukkan CVN tidak cocok dengan data resmi pabrikan dan terdapat riwayat reset DTC baru-baru ini (beberapa monitor PID $01 berstatus Incomplete).</li>
    <li>Inspeksi fisik dan log jalan mengungkap katalis telah dilepas disertai masker DTC sehingga P0420 tidak muncul walau sensor B1S2 berosilasi identik dengan B1S1.</li>
    <li>Keputusan teknis: dokumentasikan temuan secara objektif sebagai risiko kepatuhan emisi, pembatalan garansi, dan perlunya pemulihan perangkat keras/perangkat lunak standar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Audit pra-beli: Mode $01 (PID $01), Mode $03/$07/$0A, Mode $06, Mode $09 (VIN/CalID/CVN).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkum hasil audit menjadi tiga status: (1) Hijau — standar &amp; seluruh monitor lengkap, (2) Kuning — ada monitor belum siap/data pinggiran, (3) Merah — indikasi tampering emisi/DTC aktif/CVN tidak dikenal.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan terpadu: susun daftar periksa satu halaman berisi 8 langkah evaluasi EMS untuk inspeksi pra-pembelian mobil turbo modern.</p>
  <h4>Batas Cakupan</h4><p>Audit bersifat pemeriksaan teknis non-destruktif; keputusan transaksi tetap berada di tangan pembeli.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Seluruh Bab 13–19. Menutup rangkaian Blueprint Buku 22. Sumber: SAE J1979 (2012); Bosch (2022).</p>
  <h4>Kesalahan umum</h4><p>Tertipu oleh lampu MIL yang padam dan tarikan kencang sesaat saat test drive tanpa memeriksa status kesiapan monitor dan CVN.</p>
  </details>
</details>
