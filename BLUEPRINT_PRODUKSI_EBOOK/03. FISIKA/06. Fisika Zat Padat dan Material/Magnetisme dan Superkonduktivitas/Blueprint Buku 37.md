<h1>Magnetisme dan Entropi: Giant Magnetocaloric Effect</h1>

<p><em>Cetak Biru Struktur Buku (Blueprint Produksi Ebook) — Bidang 03. Fisika · Cabang Fisika Zat Padat dan Material · Rumpun Magnetisme dan Superkonduktivitas · Buku 37.</em></p>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Efek magnetokalorik (MCE) dan efek magnetokalorik raksasa (GMCE); hubungan termodinamika Maxwell dan Clausius–Clapeyron; transisi magnetostruktural orde pertama dan histeresis; tolok ukur gadolinium (Gd), arketipe Gd₅(Si₂Ge₂), keluarga La(Fe,Si)₁₃ terhidridasi, paduan Heusler Ni-Mn (inverse MCE), dan MnFe(P,Si); efek skala nano dan komposit; karakterisasi tidak langsung/langsung; stabilitas siklik dan korosi; siklus Active Magnetic Regenerator (AMR), susunan magnet Halbach, desain prototipe, dan prospek pendinginan magnetik ramah lingkungan. <strong>Tidak membahas</strong> refrigerasi kompresi uap konvensional (Bidang 02 Teknik Mesin), diamagnetisme/paramagnetisme dasar (Buku 31), domain magnetik umum/Stoner (Buku 32), AFM/ferrimagnetisme dasar (Buku 33), superkonduktivitas (Buku 34–35), maupun spintronics/GMR/TMR (Buku 36).</p>

<p><strong>Struktur:</strong> 18 bab, 91 subbab. Seluruh persamaan dan nilai parameter dinyatakan dalam satuan SI kecuali disebutkan secara eksplisit dari rujukan literatur [S1]–[S5].</p>

<details>
<summary><h2>Bab 1: Peta Efek Magnetokalorik dan Pendinginan Magnetik Ramah Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Memetakan sejarah efek magnetokalorik dari Warburg (1881) dan penemuan GMCE (1997) hingga posisi unik Buku 37 di antara buku magnetisme dan teknik mesin.</p>
  <details>
  <summary><h3>A. Sejarah Efek Magnetokalorik: Warburg hingga Demagnetisasi Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri evolusi konsep pemanasan dan pendinginan magnetik dari pengamatan besi murni hingga aplikasi suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tonggak sejarah MCE klasik (besi, garam paramagnetik) dari era efek magnetokalorik raksasa (GMCE).</p>
  <h4>Poin bahasan</h4><p>Pengamatan Warburg (1881) pada besi, usulan Debye (1926) dan Giauque (1927) tentang demagnetisasi adiabatik, demonstrasi pendinginan magnetik suhu ruang Brown (1976), dan lompatan Pecharsky–Gschneidner (1997).</p>
  <h4>Definisi &amp; notasi</h4><p>MCE = respon termal bahan magnetik terhadap perubahan medan magnet Δ(μ₀H); ΔS_M = perubahan entropi isotermal (J·kg⁻¹·K⁻¹); ΔT_ad = perubahan suhu adiabatik (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun garis waktu dari 1881 hingga era GMCE pasca-1997. 2) Identifikasi mekanisme utama tiap era (paramagnetik sub-kelvin vs feromagnetik transisi orde kedua vs magnetostruktural orde pertama). 3) Catat suhu kerja karakteristik tiap era.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: demagnetisasi adiabatik garam paramagnetik berhasil mencapai suhu sub-kelvin sejak 1933, sedangkan Gd₅(Si₂Ge₂) pada 1997 membuka jalan bagi pendinginan suhu ruang (~276 K) dengan ΔS_M melampaui dua kali lipat Gd murni. Latihan: sebutkan dua alasan mengapa besi murni (T_C ≈ 1043 K) tidak cocok untuk kulkas suhu ruang.</p>
  <h4>Batas Cakupan</h4><p>Detail desain kriostat paramagnetik sub-kelvin untuk eksperimen fisika suhu rendah tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka historis bagi seluruh pembahasan termodinamika Bab 2–4. (Sumber: [S1], [S2]).</p>
  <h4>Kesalahan umum</h4><p>Mengira efek magnetokalorik baru ditemukan pada tahun 1997; fenomena dasarnya sudah teramati sejak abad ke-19 oleh Warburg.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Inti Entropi Total Zat Padat Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Memecah entropi total S(T, H) menjadi komponen magnetik, kisi fonon, dan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara fisis pertukaran entropi antara subsistem spin dan subsistem kisi dalam proses adiabatik.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi S_tot(T, H) = S_M(T, H) + S_lat(T, H) + S_el(T, H), keseimbangan isotermal vs adiabatik, serta arah aliran panas saat magnetisasi dan demagnetisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam proses adiabatik reversibel: ΔS_tot = 0 ⇒ ΔS_lat + ΔS_el = −ΔS_M; konvensi MCE normal: ΔS_M < 0 saat ΔH > 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan medan magnet secara adiabatik sehingga spin menata diri (ΔS_M < 0). 2) Pertahankan S_tot tetap sehingga S_lat naik (suhu bahan meningkat, ΔT_ad > 0). 3) Lepas panas ke lingkungan lalu cabut medan secara adiabatik untuk mendinginkan bahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ion Gd³⁺ (konfigurasi 4f⁷, S = J = 7/2, g = 2), entropi magnetik molar maksimum adalah S_M^max = R ln(2J + 1) = 8,3145 × ln(8) ≈ 17,29 J·mol⁻¹·K⁻¹, setara dengan 109,95 J·kg⁻¹·K⁻¹ (massa molar Gd = 157,25 g/mol). Latihan: hitung entropi magnetik molar maksimum untuk ion dengan J = 3/2.</p>
  <h4>Batas Cakupan</h4><p>Spektrum fonon detail dan teori anharmonisitas kisi dibahas terpisah pada cabang Pita Energi dan Dinamika Kisi.</p>
  <h4>Keterkaitan</h4><p>Landasan fisis langsung untuk penurunan hubungan Maxwell pada Bab 2. (Sumber: [S1], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi termal tercipta dari ketiadaan saat magnetisasi; peningkatan suhu terjadi karena entropi berpindah dari subsistem spin ke kisi.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Efek Magnetokalorik Raksasa (GMCE) Muncul</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan transisi fase magnetik orde kedua (Gd) dengan transisi magnetostruktural orde pertama (Gd₅Si₂Ge₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran kopling spin–kisi (magnetostruktural) dalam melipatgandakan nilai |ΔS_M|.</p>
  <h4>Poin bahasan</h4><p>Transisi orde kedua (perubahan M kontinu, puncak ΔS_M lebar) vs transisi orde pertama (lompatan diskontinu M dan struktur kristal, puncak ΔS_M tajam dan sangat besar).</p>
  <h4>Definisi &amp; notasi</h4><p>GMCE = efek magnetokalorik yang diperkuat oleh kontribusi entropi struktural laten ΔS_lat secara serentak bersama ΔS_M.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi turunan |(∂M/∂T)_H| pada kurva M(T). 2) Bandingkan lebar puncak suhu ΔT_FWHM antara bahan orde kedua dan orde pertama. 3) Identifikasi risiko histeresis termal/magnetik yang menyertai transisi orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam Gd₅(Si₂Ge₂) terjadi transisi magnetostruktural orde pertama pada 276 K (perubahan struktur monoklinik ↔ ortorombik) dengan puncak |ΔS_M| mencapai lebih dari dua kali lipat puncak Gd murni pada perubahan medan yang sama. Latihan: mengapa puncak ΔS_M yang sangat tinggi namun sangat sempit belum tentu selalu unggul dalam siklus pendingin lebar 20 K?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan struktur pita elektronik ab initio (DFT) hanya disebut sebagai metode pendukung riset material.</p>
  <h4>Keterkaitan</h4><p>Menjembatani klasifikasi bahan Bab 4 dengan analisis mendalam Gd₅Si₂Ge₂ pada Bab 6. (Sumber: [S1], [S2], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai puncak |ΔS_M| maksimum sebagai satu-satunya ukuran kualitas refrigeran magnetik tanpa memperhitungkan lebar kurva dan histeresis.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Lingkungan dan Potensi Efisiensi vs Kompresi Uap</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak ekologis refrigeran padat bebas gas rumah kaca (CFC/HFC) dan perbandingan efisiensi teoritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung COP teoritis maksimum dan membandingkannya pada batas 60% (magnetik) terhadap 40% (kompresi uap).</p>
  <h4>Poin bahasan</h4><p>Ketiadaan ODP (Ozone Depletion Potential) dan GWP langsung dari refrigeran padat, efisiensi kerja Gd mendekati 60% batas Carnot dibanding ~40% kompresor uap terbaik, operasi senyap tanpa kompresor gas bertekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_Carnot = T_C / (T_H − T_C); COP_aktual = η_II × COP_Carnot (dengan T dalam kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan suhu dingin T_C dan suhu pembuangan panas T_H dalam kelvin. 2) Hitung COP_Carnot. 3) Kalikan dengan faktor efisiensi relatif (0,60 untuk pendingin magnetik Gd ideal vs 0,40 untuk kompresi uap konvensional).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk rentang pendinginan T_C = 278 K (5 °C) dan T_H = 298 K (25 °C), COP_Carnot = 278 / 20 = 13,90. Pada efisiensi 60% batas teoritis diperoleh COP ≈ 8,34, sedangkan pada 40% diperoleh COP ≈ 5,56. Latihan: hitung COP_Carnot jika selisih suhu diperlebar menjadi 40 K (258 K ke 298 K).</p>
  <h4>Batas Cakupan</h4><p>Perancangan siklus termodinamika kompresi uap, katup ekspansi, dan refrigeran fluida HFC/HFO sepenuhnya berada di luar lingkup (Bidang 02 Teknik Mesin).</p>
  <h4>Keterkaitan</h4><p>Motivasi keberlanjutan bagi rekayasa Active Magnetic Regenerator (AMR) pada Bab 13–14. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan pendingin magnetik pasti 100% bebas dampak lingkungan tanpa memperhitungkan jejak penambangan unsur tanah jarang dan energi magnet permanen.</p>
  </details>
  <details>
  <summary><h3>E. Metrik Utama Kinerja Refrigeran Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan lima tolok ukur kuantitatif untuk membandingkan kandidat material magnetokalorik secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Refrigerant Capacity (RC/RCP) dan memahami peran histeresis serta konduktivitas termal.</p>
  <h4>Poin bahasan</h4><p>Puncak |ΔS_M|, puncak ΔT_ad, lebar setengah maksimum ΔT_FWHM, Refrigerant Capacity (RCP), Relative Cooling Power, rugi histeresis, dan suhu Curie T_C.</p>
  <h4>Definisi &amp; notasi</h4><p>RCP = |ΔS_M^peak| × ΔT_FWHM; RCP_eff = RCP − rugi histeresis rata-rata; RC = ∫_{T_cold}^{T_hot} |ΔS_M(T)| dT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil nilai |ΔS_M^peak| (J·kg⁻¹·K⁻¹) dari kurva ΔS_M(T). 2) Tentukan lebar suhu ΔT_FWHM (K) saat nilai |ΔS_M| turun menjadi separuh puncak. 3) Kalikan keduanya lalu kurangkan rugi histeresis per siklus untuk memperoleh RCP_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paduan Gd₅Si₂Ge₂ yang dianil 1573 K/1 jam memiliki |ΔS_M^peak| = 13,32 J·kg⁻¹·K⁻¹ pada 1,5 T; jika diambil contoh ΔT_FWHM = 10 K, maka RCP = 133,2 J·kg⁻¹. Dengan ilustrasi rugi histeresis rata-rata 15 J·kg⁻¹, RCP_eff = 133,2 − 15,0 = 118,2 J·kg⁻¹. Latihan: bandingkan RCP bahan dengan puncak 5,0 J·kg⁻¹·K⁻¹ dan ΔT_FWHM = 30 K (tanpa histeresis).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi biaya komersial per kilogram dan rantai pasok global hanya diulas ringkas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter seleksi konsisten saat membandingkan Gd, Gd₅Si₂Ge₂, La(Fe,Si)₁₃, MnFeP, dan Heusler pada Bab 5–10. (Sumber: [S3], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan ΔS_M bahan A pada perubahan medan 5 T secara langsung dengan bahan B pada perubahan medan 1,5 T tanpa normalisasi medan.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan terhadap Buku Tetangga dan Disiplin Teknik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan fokus unik Buku 37 di dalam rumpun Magnetisme dan Superkonduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah topik magnetokalorik dari teori magnetisme dasar, superkonduktivitas, spintronics, dan mesin refrigerasi gas.</p>
  <h4>Poin bahasan</h4><p>Demarkasi terhadap Buku 31 (diamagnetisme/paramagnetisme), Buku 32 (feromagnetisme/domain Weiss–Stoner), Buku 33 (AFM/ferrimagnetisme), Buku 34–35 (superkonduktivitas), Buku 36 (GMR/TMR), serta Bidang 02 Teknik Mesin (kompresor uap).</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus inti: termodinamika MCE/GMCE, material orde pertama & kedua, histeresis, siklus AMR, dan pendinginan magnetik suhu ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi pertanyaan riset (entropi/transisi magnetostruktural vs refrigerasi kompresi gas vs transport spin). 2) Terapkan batas cakupan pada awal berkas. 3) Arahkan pembaca ke nomor buku yang sesuai bila topik melampaui MCE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan relasi Maxwell (∂S_M/∂H)_T = (∂M/∂T)_H dan optimasi paduan Gd₅(Si₂Ge₂) sepenuhnya berada di Buku 37, sedangkan hukum Curie–Weiss paramagnetik dasar dirujuk ke Buku 31 dan refrigerasi kompresi uap berada pada Bidang 02 Teknik Mesin. Latihan: klasifikasikan tiga topik (transisi monoklinik Gd₅Si₂Ge₂, dinding domain Bloch, dan kondensor R134a) ke rujukan yang benar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi hukum Langevin, model Stoner, maupun mekanisme BCS dari buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Kontrak navigasi bagi seluruh bab Buku 37. (Sumber: [S1], [S2]).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan perhitungan efisiensi kompresor piston dan fluida refrigeran uap ke dalam bab desain pendingin magnetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Termodinamika Efek Magnetokalorik dan Hubungan Maxwell</h2></summary>
<p><strong>Catatan:</strong> Menurunkan kerangka matematis eksak ΔS_M, ΔT_ad, dan persamaan Clausius–Clapeyron dari potensial bebas Gibbs magnetik.</p>
  <details>
  <summary><h3>A. Energi Bebas Gibbs Magnetik dan Diferensial Eksak</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan potensial termodinamika sistem magnetik dalam variabel bebas (T, p, H).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ekspresi diferensial total dG dan identitas turunan pertama untuk S, V, dan M.</p>
  <h4>Poin bahasan</h4><p>Konvensi kerja magnetik μ₀ H dM vs −μ₀ M dH, energi bebas Gibbs G(T, p, H) = U − TS + pV − μ₀ HM, dan asumsi kesetimbangan termodinamika.</p>
  <h4>Definisi &amp; notasi</h4><p>dG = −S dT + V dp − μ₀ M dH (satuan SI: H dalam A/m, B = μ₀H dalam T, M dalam A/m (magnetisasi volumetrik) atau A·m²/kg (magnetisasi spesifik per satuan massa)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari hukum pertama termodinamika dU = T dS − p dV + μ₀ H dM. 2) Lakukan transformasi Legendre G = U − TS + pV − μ₀ HM. 3) Identifikasi turunan parsial S = −(∂G/∂T)_{p,H} dan μ₀ M = −(∂G/∂H)_{T,p}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika perubahan medan magnetik ΔB = μ₀ ΔH = 2 T menghasilkan magnetisasi spesifik M = 100 A·m²·kg⁻¹, maka skala energi magnetik spesifik μ₀ H M adalah 200 J·kg⁻¹. Latihan: turunkan energi bebas Helmholtz magnetik F(T, V, M).</p>
  <h4>Batas Cakupan</h4><p>Sifat anisotropi tensor magnetisasi kristal tunggal disederhanakan menjadi kasus isotropik/sejajar medan pada tahap awal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar formal bagi penurunan hubungan Maxwell pada Subbab 2B. (Sumber: [S1], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan CGS (emu/g dan Oe) dengan satuan SI (A·m²/kg dan T) tanpa faktor konversi.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Hubungan Maxwell untuk ΔS_M(T, ΔH)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan turunan entropi terhadap medan magnet dengan turunan magnetisasi terhadap suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus integral Maxwell untuk mengekstrak ΔS_M dari sekumpulan isoterm M(H).</p>
  <h4>Poin bahasan</h4><p>Teorema Schwarz tentang kesamaan turunan silang ∂²G/(∂T∂H) = ∂²G/(∂H∂T), bentuk integral dari H_i ke H_f, serta interpretasi fisis tanda negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>(∂S_M / ∂H)_{T,p} = μ₀ (∂M / ∂T)_{p,H}; ΔS_M(T, H_i → H_f) = μ₀ ∫_{H_i}^{H_f} (∂M / ∂T)_{p,H} dH.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil turunan kedua silang G terhadap T dan H. 2) Integralkan sepanjang isoterm dari H_i = 0 hingga H_f. 3) Terapkan aturan trapesium numerik pada data diskrit M(T_k, H) untuk memperkirakan ΔS_M pada suhu tengah (T_k + T_{k+1})/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila pada medan rata-rata 0 → 2 T kemiringan rata-rata magnetisasi terhadap suhu sekitar (∂M/∂T)_H ≈ −3,0 A·m²·kg⁻¹·K⁻¹, maka ΔS_M ≈ 2 × (−3,0) = −6,0 J·kg⁻¹·K⁻¹. Latihan: mengapa bahan feromagnetik normal selalu memiliki (∂M/∂T)_H < 0 di dekat T_C?</p>
  <h4>Batas Cakupan</h4><p>Validitas persamaan Maxwell pada transisi orde pertama dengan histeresis dibahas secara kritis di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Alat hitung utama yang digunakan dalam seluruh studi kasus material Bab 5–10. (Sumber: [S1], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa tanda negatif pada ΔS_M berarti entropi berkurang saat medan magnet diberikan (pendinginan terjadi saat medan dilepas).</p>
  </details>
  <details>
  <summary><h3>C. Rumus Perubahan Suhu Adiabatik ΔT_ad</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi integral ΔT_ad yang mengaitkan kemiringan magnetisasi terhadap kapasitas kalor spesifik C_{p,H}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan nilai puncak ΔT_ad dari data ΔS_M dan kapasitas kalor C_{p,H}.</p>
  <h4>Poin bahasan</h4><p>Diferensial total S(T, p, H) pada kondisi dS = 0, definisi C_{p,H} = T (∂S/∂T)_{p,H}, dan pendekatan cepat ΔT_ad ≈ −(T / C_{p,H}) ΔS_M.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_ad(T, H_i → H_f) = −μ₀ ∫_{H_i}^{H_f} [T / C_{p,H}(T, H)] (∂M / ∂T)_{p,H} dH.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan dS = (∂S/∂T)_H dT + (∂S/∂H)_T dH = 0. 2) Substitusikan (∂S/∂T)_H = C_{p,H}/T dan (∂S/∂H)_T = μ₀ (∂M/∂T)_H. 3) Integralkan untuk memperoleh ΔT_ad.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk gadolinium murni di dekat T_C ≈ 294 K dengan kapasitas kalor rata-rata C_H ≈ 300 J·kg⁻¹·K⁻¹ dan ΔS_M ≈ −5,0 J·kg⁻¹·K⁻¹ pada ΔB = 2 T, pendekatan cepat memberi ΔT_ad ≈ (294 / 300) × 5,0 ≈ 4,90 K. Latihan: bagaimana perubahan ΔT_ad jika C_H naik dua kali lipat karena adanya matriks non-magnetik?</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ΔT_ad ≈ −(T/C_H)ΔS_M hanya akurat bila C_H dan T tidak berubah drastis selama proses magnetisasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data kalorimetri C_H (Bab 11) dengan desain rentang suhu regenerator AMR (Bab 13). (Sumber: [S1], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahan dengan |ΔS_M| sangat besar otomatis selalu menghasilkan ΔT_ad terbesar tanpa mengecek lonjakan C_{p,H} di titik transisi.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Clausius–Clapeyron Magnetik untuk Transisi Orde Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kemiringan garis transisi magnetik dT_c / d(μ₀H) pada diagram fase H–T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi pergeseran suhu transisi T_c terhadap medan magnet menggunakan lompatan ΔM dan ΔS.</p>
  <h4>Poin bahasan</h4><p>Kesetimbangan energi bebas dua fase G_1(T, H) = G_2(T, H), definisi lompatan diskontinu ΔS dan ΔM, serta keterkaitan langsung dengan efek magnetokalorik raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>d(μ₀ H_c) / dT = −ΔS / ΔM  atau  dT_c / d(μ₀ H) = −ΔM / ΔS (dengan ΔM, ΔS diambil pada fase akhir dikurangi fase awal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi perbedaan energi bebas kedua fase sepanjang kurva transisi dG_1 = dG_2. 2) Kelompokkan suku ΔS dT = μ₀ ΔM dH. 3) Hitung sensitivitas dT_c/dB (satuan K/T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suatu bahan GMCE (seperti keluarga Gd₅Si₂Ge₂) memiliki lompatan ΔS ≈ 18 J·kg⁻¹·K⁻¹ dan ΔM ≈ 120 A·m²·kg⁻¹, maka laju pergeseran suhu transisi adalah |dT_c / d(μ₀H)| = 120 / 18 ≈ 6,67 K/T (atau dB_c/dT ≈ 0,15 T/K). Latihan: hitung besarnya medan magnet yang dibutuhkan untuk menggeser T_c sejauh 10 K.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku eksak untuk transisi orde pertama sejati dalam kesetimbangan termodinamika tanpa supercooling/superheating.</p>
  <h4>Keterkaitan</h4><p>Alat diagnostik utama pada analisis kurva transisi Gd₅Si₂Ge₂ (Bab 6) dan La(Fe,Si)₁₃ (Bab 7). (Sumber: [S1]).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan Maxwell kontinu langsung melintasi diskontinuitas ideal orde pertama tanpa memeriksa persamaan Clausius–Clapeyron.</p>
  </details>
  <details>
  <summary><h3>E. Efek Magnetokalorik Normal vs Terbalik (Inverse MCE)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bahan yang memanas saat dimagnetisasi (normal) dari bahan yang justru mendingin saat dimagnetisasi (inverse).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tanda ΔS_M dan ΔT_ad dari tanda kemiringan (∂M/∂T)_H pada diagram fase.</p>
  <h4>Poin bahasan</h4><p>Definisi MCE normal (ΔS_M < 0, ΔT_ad > 0 saat ΔH > 0) vs inverse MCE (ΔS_M > 0, ΔT_ad < 0 saat ΔH > 0), contoh sistem antiferomagnetik–feromagnetik dan paduan Heusler Ni-Mn.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (∂M/∂T)_H > 0 (magnetisasi naik terhadap suhu pada transisi AFM→FM), maka ΔS_M > 0 dan ΔT_ad < 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati kurva M(T) di sekitar suhu transisi. 2) Jika M naik tajam saat dipanaskan (transisi metamagnetik AFM ke FM), maka bahan menunjukkan inverse MCE. 3) Rancang kombinasi bahan normal dan inverse untuk meningkatkan amplitudo pendinginan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak paduan Heusler Ni-Mn-In/Sn memperlihatkan transisi martensitik di mana fase suhu tinggi (austenit) lebih magnetik daripada fase suhu rendah (martensit), sehingga pemberian medan magnet justru mendinginkan sampel (inverse MCE). Latihan: bagaimana arah aliran panas dibalik pada siklus pendingin yang memakai bahan inverse MCE?</p>
  <h4>Batas Cakupan</h4><p>Struktur pita detail paduan Heusler dibahas terfokus pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori termodinamika umum Bab 2 dengan fenomena kunci bahan modern Bab 8. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap efek magnetokalorik yang 'bernilai positif' (ΔS_M > 0) berarti bahan gagal mendinginkan; keduanya dapat dimanfaatkan dalam siklus yang dirancang sesuai tanda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Transisi Fase Magnetostruktural Orde Pertama dan Histeresis</h2></summary>
<p><strong>Catatan:</strong> Membedah fisika kopling magnetoelastis, kriteria Banerjee, kehati-hatian penggunaan rumus Maxwell di dekat histeresis, serta efek medan demagnetisasi.</p>
  <details>
  <summary><h3>A. Kriteria Banerjee dan Plot Arrott (H/M vs M²)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan teknik grafik standar untuk membedakan transisi fase magnetik orde pertama dari orde kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kemiringan kurva Arrott untuk mengklasifikasikan sifat transisi suatu sampel magnetokalorik.</p>
  <h4>Poin bahasan</h4><p>Ekspansi energi bebas Landau F(M) = a(T−T_C)M² + b M⁴ + c M⁶, syarat orde kedua (b > 0) vs orde pertama (b < 0), serta plot H/M terhadap M².</p>
  <h4>Definisi &amp; notasi</h4><p>H / M = 2a(T − T_C) + 4b M² + 6c M⁴; kemiringan negatif pada plot Arrott menandakan orde pertama (Banerjee, 1964).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot data isoterm M(H) ke dalam sumbu y = H/M dan sumbu x = M². 2) Periksa tanda kemiringan d(H/M)/d(M²). 3) Jika seluruh kurva bergradien positif, transisi adalah orde kedua; jika terdapat kurva berbentuk S bergradien negatif, transisi adalah orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Gd₅Si₂.₇Ge₁.₃ plot Arrott menunjukkan kemiringan positif mulus (transisi orde kedua pada T_C = 304 K), sedangkan pada Gd₅Si₂Ge₂ muncul bagian bergradien negatif yang tegas sebagai tanda transisi magnetostruktural orde pertama. Latihan: bagaimana cara membaca T_C dari kurva Arrott orde kedua?</p>
  <h4>Batas Cakupan</h4><p>Modifikasi plot Arrott–Noakes (eksponen kritis β, γ ≠ 1/2, 1) disinggung untuk bahan dengan interaksi jarak pendek.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode verifikasi eksperimen pertama sebelum memilih persamaan Maxwell atau Clausius–Clapeyron. (Sumber: [S1], [S2]).</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat bentuk visual puncak ΔS_M tanpa memeriksa plot Arrott untuk membuktikan sifat orde pertama transisi.</p>
  </details>
  <details>
  <summary><h3>B. Model Bean–Rodbell untuk Transisi Orde Pertama</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana ketergantungan suhu Curie terhadap volume kisi memicu transisi magnetostruktural diskontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan parameter η pada model Bean–Rodbell untuk merancang kekuatan orde pertama transisi.</p>
  <h4>Poin bahasan</h4><p>Hubungan T_C(V) = T_0 [1 + β (V − V_0)/V_0], parameter kompresibilitas K, parameter kontrol η, serta transisi dari orde kedua (η < 1) ke orde pertama (η > 1).</p>
  <h4>Definisi &amp; notasi</h4><p>η = (5/2) [(4J² + 4J + 1)/(4J² + 4J + 2)] × N k_B K T_0 β² (atau parameter umum η ∝ K T_0 β²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi kekuatan kopling volume-magnetik β = d ln T_C / d ln V. 2) Evaluasi nilai parameter η. 3) Gunakan η = 1 sebagai titik trikritis batas antara transisi tanpa histeresis (η < 1) dan transisi GMCE berhisteresis (η > 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila suatu paduan memiliki η > 1 namun diupayakan mendekati titik trikritis η ≈ 1 melalui substitusi kimia (mis. doping Si/Ge atau Co), maka |ΔS_M| tetap tinggi sementara histeresis termal dapat ditekan mendekati nol. Latihan: jelaskan efek penurunan kompresibilitas kisi K (bahan lebih kaku) terhadap nilai η.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan medan rata-rata Bean–Rodbell tidak mencakup fluktuasi kritis lokal tepat di sekitar T_C.</p>
  <h4>Keterkaitan</h4><p>Memberikan panduan teoretis bagi rekayasa substitusi kimia pada Bab 6–9. (Sumber: [S1], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira transisi orde pertama yang semakin kuat (η ≫ 1) selalu lebih baik bagi kulkas magnetik; lonjakan histeresis justru merusak efisiensi siklik.</p>
  </details>
  <details>
  <summary><h3>C. Histeresis Termal dan Histeresis Magnetik pada GMCE</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis asal mikroskopis penghalang energi nukleasi dan rugi energi per siklus akibat histeresis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi rugi histeresis dari luas tertutup loop M(H) naik dan turun.</p>
  <h4>Poin bahasan</h4><p>Histeresis termal ΔT_hyst (selisih puncak pemanasan vs pendinginan), histeresis magnetik ΔH_hyst, kehilangan efisiensi siklik, serta kelelahan mekanik akibat perubahan volume.</p>
  <h4>Definisi &amp; notasi</h4><p>W_loss = μ₀ ∮ H dM (luas tertutup antara kurva magnetisasi naik dan turun, dalam J·m⁻³ atau J·kg⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur loop magnetisasi naik (0 → H_max) dan turun (H_max → 0) pada suhu tetap di sekitar T_t. 2) Integralkan selisih ∫(M_turun − M_naik) μ₀ dH. 3) Bandingkan W_loss terhadap nilai RCP untuk menilai kelayakan siklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahan yang memiliki lompatan M = 100 A·m²·kg⁻¹ dengan lebar histeresis magnetik Δ(μ₀H) = 0,2 T menghasilkan rugi histeresis sekitar W_loss ≈ 0,2 × 100 = 20 J·kg⁻¹ per siklus—yang langsung mengurangi efisiensi pendinginan bersih! Latihan: mengapa rugi histeresis jauh lebih merugikan pada siklus berfrekuensi tinggi (mis. 5 Hz)?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme penuaan patah mikro (microcracking) dibahas lebih fokus pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi kendala desain paling kritis yang menentukan apakah bahan GMCE layak masuk ke regenerator AMR (Bab 13). (Sumber: [S1], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengukur nilai |ΔS_M| hanya pada kurva naik satu kali tanpa mengevaluasi apakah efeknya reversibel pada siklus medan bolak-balik.</p>
  </details>
  <details>
  <summary><h3>D. Kontroversi 'Spike' Palsu pada Perhitungan Maxwell di Dekat Histeresis</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa penerapan naif rumus Maxwell pada bahan berhisteresis dapat menghasilkan puncak ΔS_M artifisial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan protokol pengukuran 'loop process' (reset suhu) untuk mendapatkan nilai ΔS_M sejati.</p>
  <h4>Poin bahasan</h4><p>Artefak perhitungan saat terdapat fase campuran metastabil, protokol 'loop process' (memanaskan/mendinginkan melewati batas transisi tiap isoterm), dan verifikasi silang terhadap kalorimetri DSC.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat terjadi ketika (∂M/∂T)_H mencampurkan perubahan reversibel dengan lompatan irreversibel fase metastabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hindari mengukur isoterm M(H) secara berurutan tanpa mereset kondisi fase awal. 2) Gunakan protokol loop process (dinginkan jauh di bawah T_t lalu panaskan ke suhu ukur T_i sebelum menyapu medan). 3) Verifikasi hasil puncak dengan pengukuran langsung ΔT_ad atau kalorimetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam literatur magnetokalorik klasik (seperti pada MnAs), penerapan rumus Maxwell langsung tanpa protokol reset sempat menghasilkan puncak raksasa palsu ratusan J·kg⁻¹·K⁻¹ yang tidak cocok dengan kapasitas panas nyata sampel. Latihan: sebutkan satu cara eksperimental independen untuk memverifikasi keabsahan nilai puncak ΔS_M.</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma koreksi fase fraksi campuran dari Caron dkk. tidak dijabarkan secara aljabar penuh.</p>
  <h4>Keterkaitan</h4><p>Melindungi validitas metodologi analisis data pada Bab 11. (Sumber: [S1], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai lonjakan tajam tunggal pada kurva ΔS_M(T) hasil olahan perangkat lunak VSM tanpa memeriksa konsistensi terhadap hukum kedua termodinamika.</p>
  </details>
  <details>
  <summary><h3>E. Efek Medan Demagnetisasi dan Bentuk Geometri Sampel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengurangan medan magnet efektif internal akibat geometri sampel (pelat, bola, partikel tak beraturan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan internal H_int = H_app − N M untuk memaksimalkan perubahan medan efektif.</p>
  <h4>Poin bahasan</h4><p>Faktor demagnetisasi N (pelat sejajar medan N ≈ 0, bola N = 1/3, pelat tegak lurus medan N ≈ 1), penurunan puncak ΔT_ad akibat demagnetisasi, dan orientasi optimal dalam AMR.</p>
  <h4>Definisi &amp; notasi</h4><p>H_int = H_app − N M; untuk bola N = 1/3.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan faktor demagnetisasi N sesuai rasio aspek geometri sampel. 2) Hitung medan demagnetisasi μ₀ N M. 3) Kurangkan dari medan luar terapan μ₀ H_app untuk mendapatkan perubahan medan efektif sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bola Gd murni (N = 1/3) dengan magnetisasi saturasi mendekati M_s ≈ 2,0 × 10⁶ A/m, medan demagnetisasi internalnya mencapai μ₀ N M_s ≈ (4π × 10⁻⁷)(1/3)(2,0 × 10⁶) ≈ 0,838 T! Artinya medan luar 1,5 T hanya terasa ~0,66 T secara internal. Latihan: jelaskan mengapa pelat tipis yang dipasang sejajar medan jauh lebih unggul daripada bola dalam hal medan demagnetisasi.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan medan demagnetisasi non-seragam untuk serbuk packed-bed berpori kompleks diselesaikan dengan simulasi elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Sangat menentukan geometri pelat/mikrokanal regenerator AMR pada Bab 13. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mencatat medan terapan koil magnet (mis. 1,5 T) sebagai medan internal sampel pada pelat yang dipasang tegak lurus medan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Klasifikasi Material Magnetokalorik dan Peta Suhu Kerja</h2></summary>
<p><strong>Catatan:</strong> Memetakan spektrum penuh bahan magnetokalorik dari skala kriogenik (<20 K) hingga suhu ruang (~270–320 K).</p>
  <details>
  <summary><h3>A. Rentang Kriogenik Rendah dan Pencairan Gas (He, H₂, N₂)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau peran senyawa tanah jarang bermomen besar untuk pencairan hidrogen (20 K) dan gas kriogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan energi transisi magnetik dan kapasitas kisi fonon yang sangat rendah pada suhu kriogenik.</p>
  <h4>Poin bahasan</h4><p>Contoh material ErAl₂, HoAl₂, DyAl₂, garnet Gd₃Ga₅O₁₂ (GGG), kecilnya kapasitas panas kisi C_lat ∝ T³ di bawah 20 K yang memperbesar ΔT_ad.</p>
  <h4>Definisi &amp; notasi</h4><p>C_lat(T) ∝ (T / θ_D)³ pada T ≪ θ_D; ΔT_ad relatif besar meski ΔH sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi suhu didih gas target (He: 4,2 K; H₂: 20,3 K; N₂: 77,4 K). 2) Pilih senyawa tanah jarang dengan T_C/T_N dekat suhu kerja tersebut. 3) Periksa apakah kapasitas panas magnetik cukup menampung panas laten kondensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 20 K (pencairan hidrogen), kapasitas panas kisi padatan jauh lebih kecil dibandingkan suhu ruang sehingga ΔS_M sedang mampu memicu ΔT_ad yang signifikan (sekitar 4–8 K pada 2–5 T). Latihan: mengapa Gd murni (T_C ≈ 294 K) tidak efektif untuk mencairkan hidrogen?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik produksi hidrogen elektrolisis atau sistem penyimpanan tangki kriogenik.</p>
  <h4>Keterkaitan</h4><p>Memperluas peta suhu sebelum memusatkan perhatian pada suhu ruang (Bab 5–9). (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua aplikasi magnetokalorik hanya terbatas pada lemari es dapur suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Kelas Transisi Orde Kedua (SOPT) Berbasis Suhu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Mengulas karakteristik Gd, paduan Gd–Tb/Dy, dan manganit perovskit La₁₋ₓSrₓMnO₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan reversibilitas tinggi (nol histeresis) SOPT terhadap kelemahan tinggi puncak ΔS_M-nya.</p>
  <h4>Poin bahasan</h4><p>Stabilitas siklik tinggi, puncak lebar (ΔT_FWHM ~ 25–40 K), biaya tanah jarang Gd vs manganit oksida murah namun magnetisasi lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Orde ΔS_M(Gd, 2 T) ≈ 4,5–5,5 J·kg⁻¹·K⁻¹; histeresis magnetik ≈ 0 T.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi karakteristik SOPT (puncak lebar, RCP besar, histeresis nyaris nol). 2) Bandingkan kerapatan daya pendinginan per volume. 3) Nilai kecocokannya sebagai material tolok ukur referensi di laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gadolinium murni menjadi bahan referensi nomor satu di dunia untuk kalibrasi mesin uji magnetokalorik karena bebas histeresis dan mudah diukur dengan presisi tinggi pada T_C ≈ 294 K. Latihan: sebutkan satu keunggulan manganit perovskit dibandingkan gadolinium logam.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme double-exchange oksida manganit dibahas ringkas tanpa penurunan Hamiltonian penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi kelas FOPT di Bab 4C dan Bab 5. (Sumber: [S1], [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Memilih Gd murni untuk produksi kulkas massal tanpa memperhitungkan harga pasar dan keterbatasan pasokan Gd.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Transisi Orde Pertama (FOPT) GMCE Utama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat keluarga besar GMCE suhu ruang: Gd₅(Si,Ge)₄, La(Fe,Si)₁₃H_y, MnFe(P,Si), dan Heusler Ni-Mn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks perbandingan kelebihan dan kelemahan keempat keluarga FOPT utama.</p>
  <h4>Poin bahasan</h4><p>Struktur kristal masing-masing keluarga, kelimpahan unsur bumi, toksisitas (penggantian As oleh Si/P pada MnFePAs → MnFePSi), dan fleksibilitas penyetelan T_C.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga: Gd₅(Si₂Ge₂), La(Fe₁₋ₓSiₓ)₁₃H_y (kubik NaZn₁₃), MnFe(P,Si) (heksagonal Fe₂P), Ni-Mn-(In/Sn/Ga) (Heusler).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan 5 kriteria: |ΔS_M|, ΔT_ad, histeresis, biaya bahan baku, dan ketahanan mekanik. 2) Identifikasi kecocokan tiap keluarga untuk aplikasi kulkas rumah tangga vs pendingin industri. 3) Petakan strategi mitigasi kelemahan tiap keluarga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: La(Fe,Si)₁₃ berlimpah unsur besi berbiaya rendah dan minim tanah jarang (hanya ~1 dari 14 atom adalah La), sehingga sering dipandang sebagai kandidat terkuat komersialisasi dibandingkan Gd₅(Si₂Ge₂) yang mengandung dominan Gd dan Ge mahal. Latihan: mengapa arsenik (As) harus diganti dalam pengembangan seri MnFeP?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail masing-masing keluarga dialokasikan khusus pada Bab 6, 7, 8, dan 9.</p>
  <h4>Keterkaitan</h4><p>Memberikan peta navigasi bahan sebelum masuk ke pembahasan mendalam satu per satu. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira Gd₅(Si₂Ge₂) merupakan satu-satunya bahan dengan efek magnetokalorik raksasa di suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Pelapisan Bertingkat (Layered/Graded Regenerators)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana beberapa bahan dengan T_C sedikit berbeda disusun seri untuk memperlebar rentang suhu pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang urutan lapisan T_C sepanjang regenerator dari sisi dingin T_C hingga sisi panas T_H.</p>
  <h4>Poin bahasan</h4><p>Mengatasi puncak sempit FOPT dengan gradien T_C (mis. 275 K → 280 K → 285 K → 290 K → 295 K), optimasi ketebalan lapisan, dan tantangan pengendalian suhu Curie presisi ±0,5 K.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_span,regenerator ≈ Σ ΔT_layer (dapat melampaui 20–30 K dengan gradien medan 1–1,5 T).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan total rentang suhu target T_H − T_C. 2) Bagi ke dalam N lapisan bahan FOPT yang lebar puncaknya saling tumpang tindih. 3) Urutkan dari lapisan T_C terendah di sisi dingin menuju T_C tertinggi di sisi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menjangkau selisih suhu 25 K (273 K ke 298 K) menggunakan bahan FOPT yang lebar puncaknya hanya ~6 K, dibutuhkan minimal 5–6 lapisan komposisi berbeda dengan langkah T_C sekitar 4–5 K. Latihan: apa yang terjadi jika urutan lapisan terbalik atau satu lapisan rusak?</p>
  <h4>Batas Cakupan</h4><p>Optimasi komputasional numerik CFD multi-lapisan diringkas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa sifat penyetelan T_C presisi sangat krusial pada keluarga La(Fe,Si)₁₃ dan MnFePSi. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu komposisi FOPT tunggal berlebar puncak 5 K untuk mencapai target selisih suhu kulkas 25 K.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Seleksi Bahan untuk Rekayasa Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist teknis dan lingkungan dalam memilih refrigeran padat untuk produksi skala besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kelayakan bahan berbasis kriteria pasokan, toksisitas, stabilitas korosi, dan daur ulang.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan unsur kritis (Gd, Ge, Dy), keamanan kimia (bebas As/Cd/Pb), ketahanan korosi terhadap fluida air-glikol, serta kemudahan proses manufaktur cepat (melt spinning/powder metallurgy).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks seleksi multi-kriteria: kinerja MCE + keandalan mekanik + ketersediaan unsur + biaya/kg + ramah lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Saring kandidat dari sisi toksisitas (wajib lolos batas aman). 2) Evaluasi ketersediaan unsur bumi dan stabilitas pasokan. 3) Uji ketahanan korosi dan laju produksi massal seperti melt spinning.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses melt spinning dapat memproduksi paduan La(Fe,Si)₁₃ berstruktur fasa tunggal dalam hitungan menit dibandingkan anil konvensional berhari-hari, sehingga menekan biaya energi manufaktur secara drastis. Latihan: urutkan Gd, Fe, Ge, dan Si berdasarkan kelimpahan kerak bumi dari terbesar ke terkecil.</p>
  <h4>Batas Cakupan</h4><p>Analisis siklus hidup (LCA) finansial detail dan regulasi perdagangan logam tanah jarang berada di luar buku fisika ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani klasifikasi fisika Bab 4 dengan tantangan manufaktur Bab 16. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai bahan berdasarkan rekor |ΔS_M| tertinggi di jurnal tanpa memperhitungkan toksisitas maupun proses anil mahal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gadolinium (Gd) sebagai Tolok Ukur Efek Magnetokalorik</h2></summary>
<p><strong>Catatan:</strong> Mengkaji fisika magnetik gadolinium murni sebagai standar pembanding utama di seluruh riset MCE suhu ruang.</p>
  <details>
  <summary><h3>A. Struktur Elektronik 4f⁷ dan Momen Magnetik Besar Gd</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ion Gd³⁺ memiliki momen spin murni raksasa tanpa kontribusi orbit (L = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung momen magnetik efektif teoretis Gd³⁺ berdasarkan aturan Hund.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi setengah penuh 4f⁷, S = 7/2, L = 0, J = 7/2, faktor Landé g = 2, serta ketiadaan kopling spin-orbit orde pertama yang menghasilkan anisotropi magnetokristalin sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>μ_eff = g √[J(J+1)] μ_B; untuk Gd³⁺ (J = 7/2, g = 2): μ_eff = 2 × √(63/4) ≈ 7,94 μ_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan aturan Hund pada subkulit 4f⁷ (7 elektron sejajar). 2) Verifikasi L = 0 dan S = J = 7/2. 3) Hitung μ_eff dan bandingkan dengan momen saturasi g J μ_B = 7,0 μ_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: momen saturasi teoritis Gd³⁺ pada T = 0 K adalah 7,0 μ_B per atom (ditambah sedikit polarisasi elektron konduksi 5d6s menjadi sekitar 7,55–7,63 μ_B pada logam Gd). Latihan: hitung μ_eff untuk ion Fe³⁺ (3d⁵, S = 5/2, L = 0).</p>
  <h4>Batas Cakupan</h4><p>Teori interaksi pertukaran tak langsung RKKY antar ion 4f hanya dijelaskan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa Gd memiliki |ΔS_M| tinggi meski tanpa transisi magnetostruktural orde pertama. (Sumber: [S1], [S2]).</p>
  <h4>Kesalahan umum</h4><p>Mengira Gd bersifat magnet keras berkoersivitas tinggi; sifat L = 0 justru menjadikannya feromagnet lunak yang mudah dimagnetisasi.</p>
  </details>
  <details>
  <summary><h3>B. Sifat Transisi Orde Kedua Gd di Sekitar 294 K</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil kapasitas panas C_p(T), kurva M(T), dan puncak ΔS_M(T) berbentuk huruf λ pada Gd murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil C_p kontinu berbentuk λ milik Gd dari puncak δ-like milik Gd₅(Si₂Ge₂).</p>
  <h4>Poin bahasan</h4><p>Suhu Curie Gd (~292–294 K), bentuk puncak M(T) yang melandai halus saat medan dinaikkan, dan lebar suhu kerja yang luas (~30–40 K).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ΔB = 2 T: |ΔS_M^peak| ≈ 5,0 J·kg⁻¹·K⁻¹, ΔT_ad^peak ≈ 4,5–5,5 K; pada ΔB = 5 T: ΔT_ad^peak ≈ 10–12 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan profil puncak ΔS_M(T) Gd pada 2 T dan 5 T. 2) Amati pergeseran puncak yang sangat kecil terhadap medan dibanding FOPT. 3) Hitung rasio efisiensi ΔT_ad / ΔB (~2,5 K/T di dekat T_C pada 2 T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan medan dari 0 ke 2 T pada Gd murni di sekitar 294 K menghasilkan ΔT_ad ≈ 4,9 K dan |ΔS_M| ≈ 5,0 J·kg⁻¹·K⁻¹ dengan hampir nol histeresis sehingga seluruh energi magnetisasi dapat dibalik secara efisien. Latihan: taksir RCP Gd jika ΔT_FWHM = 30 K dan |ΔS_M^peak| = 5,0 J·kg⁻¹·K⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Anomali reorientasi spin halus Gd di sekitar 225–230 K hanya disebut sebagai catatan tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan langsung terhadap kurva tajam Gd₅(Si₂Ge₂) pada Bab 6. (Sumber: [S1]).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan nilai ΔT_ad Gd meningkat secara linier terhadap medan tanpa batas (saturasi membuat laju kenaikan melambat mengikuti B^(2/3)).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Kemurnian Sampel terhadap Kinerja MCE Gd</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa gadolinium kemurnian tinggi (99,9 at.%) terhadap Gd komersial (99,8 at.%) beserta efek oksigen/karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pengotor interstisial dapat menggeser T_C dan menekan puncak ΔS_M.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas paduan tanah jarang terhadap oksigen (membentuk inklusi Gd₂O₃ non-magnetik), penurunan fraksi aktif magnetik, dan ketidaksamaan data antar laboratorium.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan fraksi fasa aktif sebesar f_imp menurunkan |ΔS_M| efektif minimal sebanding dengan (1 − f_imp).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi pengotor utama (O, C, N, H) melalui analisis kimia. 2) Periksa pergeseran T_C dan pelebaran puncak C_p. 3) Hitung nilai koreksi |ΔS_M| per kilogram logam aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan kemurnian kecil dari 99,9 at.% menjadi 99,8 at.% pada bahan berbasis Gd dapat mengubah mikrostruktur dan respon MCE secara terukur bila tidak diikuti perlakuan panas homogenisasi yang tepat. Latihan: jika 3% massa sampel teroksidasi menjadi Gd₂O₃ non-magnetik, berapa penurunan kasar puncak |ΔS_M|?</p>
  <h4>Batas Cakupan</h4><p>Teknik pemurnian elektrotransport padat ultra-tinggi berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan diskusi perlakuan anil dan kemurnian Gd pada Gd₅Si₂Ge₂ di Bab 6D. (Sumber: [S2]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap label '99,9% logam tanah jarang' otomatis menjamin sampel bebas dari oksigen dan hidrogen interstisial.</p>
  </details>
  <details>
  <summary><h3>D. Paduan Gd₁₋ₓRₓ untuk Penyetelan Suhu Curie</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cara mengganti sebagian atom Gd dengan Tb, Dy, Ho, atau Er untuk menggeser suhu kerja di bawah 294 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan faktor de Gennes untuk memprediksi arah pergeseran T_C pada paduan tanah jarang berat.</p>
  <h4>Poin bahasan</h4><p>Hukum penskalaan faktor de Gennes G = (g_J − 1)² J(J+1), penurunan linear T_C saat substitusi elemen yang memiliki G lebih kecil dari Gd (G_Gd = 15,75).</p>
  <h4>Definisi &amp; notasi</h4><p>T_C ∝ G_avg = Σ x_i (g_i − 1)² J_i(J_i + 1); Gd: 15,75, Tb: 10,5, Dy: 7,08, Ho: 4,5, Er: 2,55.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung faktor de Gennes rata-rata paduan biner Gd₁₋ₓRₓ. 2) Ambil rasio terhadap G_Gd = 15,75. 3) Estimasi suhu Curie baru T_C(x) ≈ T_C(Gd) × (G_avg / G_Gd)^(2/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk paduan Gd₀.₅Dy₀.₅, G_avg = 0,5(15,75) + 0,5(7,08) = 11,42. Dengan penskalaan (11,42/15,75)^(2/3) ≈ 0,807, diperoleh estimasi T_C ≈ 294 × 0,807 ≈ 237 K. Latihan: hitung estimasi T_C untuk Gd₀.₈Tb₀.₂ menggunakan rumus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Efek anisotropi kristal kuat dari ion non-S (L ≠ 0) seperti Tb dan Dy dapat menyebabkan deviasi dari aturan sederhana.</p>
  <h4>Keterkaitan</h4><p>Memberikan contoh penyetelan T_C bertingkat pada bahan SOPT sebelum membahas penyetelan Si/Ge di Bab 6. (Sumber: [S1], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan substitusi ion bermomen total lebih besar (seperti Dy³⁺, μ_eff = 10,6 μ_B) otomatis menaikkan T_C di atas Gd.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Praktis Gd dalam Pendingin Komersial</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi alasan teknis dan ekonomis mengapa Gd umumnya hanya dipakai pada prototipe dan riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merinci tiga hambatan utama Gd: oksidasi korosi, harga/pasokan terbatas, dan kebutuhan medan magnet ~1,5–2 T.</p>
  <h4>Poin bahasan</h4><p>Reaktivitas korosi Gd dalam air biasa (memerlukan inhibitor korosi atau pelapisan), keterbatasan produksi global, serta batas atas ΔT_ad ~ 4–5 K pada medan magnet permanen.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja khas prototipe AMR Gd: ΔT_span ~ 15–25 K pada medan ~1,4–1,5 T dengan daya puluhan hingga ratusan watt.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi rasio biaya magnet permanen NdFeB + massa Gd terhadap daya pendinginan (W/kg). 2) Identifikasi kebutuhan fluida anti-korosi dan penyaringan partikel. 3) Bandingkan terhadap target pengganti berbasis Fe (LaFeSi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam prototipe pendingin magnetik Gd, penggunaan fluida pembawa panas berbasis air murni tanpa inhibitor menyebabkan oksidasi permukaan yang menyumbat celah mikro regenerator dalam ratusan jam operasi. Latihan: sebutkan dua alternatif solusi proteksi permukaan untuk pelat Gd.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi harga komoditas pasar tanah jarang bersifat dinamis sehingga disajikan secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Membuka kebutuhan pencarian bahan GMCE unggulan di Bab 6–9. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira Gd siap menggantikan kompresor rumah tangga karena hampir semua prototipe demonstrasi awal memakainya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Giant Magnetocaloric Effect pada Gd₅(Si₂Ge₂)</h2></summary>
<p><strong>Catatan:</strong> Membedah penemuan bersejarah Pecharsky & Gschneidner (1997) sebagai arketipe transisi magnetostruktural orde pertama suhu ruang.</p>
  <details>
  <summary><h3>A. Struktur Kristal Berlapis dan Pemutusan Ikatan Si/Ge</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara struktur ortorombik Gd₅Si₄-type dan monoklinik Gd₅Si₂Ge₂-type melalui jembatan kovalen (Si,Ge)–(Si,Ge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan bagaimana pergeseran lempeng atom memutus atau menyambung ikatan kovalen antar-slab.</p>
  <h4>Poin bahasan</h4><p>Lempeng dua-dimensi terikat secara kovalen oleh pasangan dimer (Si,Ge)₂, fase suhu rendah ortorombik (FM, semua ikatan utuh) vs fase suhu tinggi monoklinik (PM/FM-I, separuh ikatan putus).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran geser antar-slab mengubah parameter kisi dan sudut monoklinik γ (~93° ↔ 90°), memicu lompatan volume dan entropi struktural.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati kondisi suhu tinggi (monoklinik, jarak dimer panjang, interaksi pertukaran lemah). 2) Dinginkan melewati 276 K atau beri medan magnet sehingga dimer kembali berikatan (ortorombik, FM kuat). 3) Identifikasi bahwa ikatan kovalen bertindak sebagai 'saklar' magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: substitusi penuh Si (Gd₅Si₄) menghasilkan feromagnet kuat dengan T_C = 335 K (ikatan selalu utuh), sedangkan substitusi penuh Ge (Gd₅Ge₄) menghasilkan antiferomagnet suhu rendah (ikatan selalu terputus); tepat di komposisi tengah Gd₅(Si₂Ge₂) kedua fase bersaing kuat di sekitar 276 K! Latihan: mengapa kopling antara struktur dan magnetisme di sistem ini disebut 'magnetostruktural'?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan energi ikatan kimia DFT untuk dimer Ge–Ge tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4><p>Kunci pemahaman mikroskopis atas data eksperimen Subbab 6B–C. (Sumber: [S1], [S2]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap transisi pada Gd₅(Si₂Ge₂) hanya berupa rotasi spin murni tanpa pergeseran posisi atom kristal.</p>
  </details>
  <details>
  <summary><h3>B. Temuan Pecharsky & Gschneidner (1997): Dua Transisi Fase</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kurva kapasitas panas medan nol dan suseptibilitas AC pada paper PRL 78, 4494 (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan anomali orde kedua (299 K) dan anomali raksasa orde pertama (276 K) pada Gd₅(Si₂Ge₂).</p>
  <h4>Poin bahasan</h4><p>Transisi orde kedua PM ↔ FM(I) pada ~299 K, transisi orde pertama FM(I) ↔ FM(II) pada ~276 K, serta lonjakan |ΔS_M| dan ΔT_ad.</p>
  <h4>Definisi &amp; notasi</h4><p>Gd₅(Si₂Ge₂): massa molar = 987,68 g/mol; entropi magnetik teoritis maksimum 5 R ln(8) / M ≈ 87,53 J·kg⁻¹·K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca dua puncak pada kurva C_p(T) medan nol (276 K tajam dan 299 K kecil). 2) Amati bagaimana medan magnet luar menggeser puncak 276 K ke suhu lebih tinggi (melebihi 299 K). 3) Bandingkan puncak ΔS_M dan ΔT_ad terhadap Gd murni pada 2 T dan 5 T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pecharsky dan Gschneidner melaporkan bahwa perubahan entropi magnetik reversibel Gd₅(Si₂Ge₂) pada transisi orde pertama 276 K melebihi semua bahan magnetik yang diketahui saat itu setidaknya faktor 2, sedangkan puncak ΔT_ad-nya sekitar 30% lebih besar daripada Gd murni. Latihan: hitung fraksi entropi teoritis maksimum 87,53 J·kg⁻¹·K⁻¹ yang terpakai jika ΔS_M = 18 J·kg⁻¹·K⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dengan sistem historis Fe₀.₄₉Rh₀.₅₁ hanya dicatat singkat sebagai pembanding orde besar (FeRh bersifat irreversibel/sangat mahal).</p>
  <h4>Keterkaitan</h4><p>Inti historis dan ilmiah seluruh Buku 37. (Sumber: [S1]).</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai ΔS_M pada transisi 276 K (orde pertama) dengan transisi sekunder 299 K tanpa memperhatikan sifat masing-masing.</p>
  </details>
  <details>
  <summary><h3>C. Penyetelan Suhu Transisi melalui Rasio x pada Gd₅(Si₁₋ₓGeₓ)₄</h3></summary>
  <p><strong>Catatan:</strong> Memetakan diagram fase suhu–komposisi Gd₅(SiₓGe₁₋ₓ)₄ dari suhu kriogenik hingga di atas suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rasio Si:Ge yang tepat untuk memposisikan puncak GMCE pada suhu kerja target.</p>
  <h4>Poin bahasan</h4><p>Daerah x ≤ 0,5 (struktur monoklinik pada suhu ruang dengan GMCE tajam), daerah x > 0,5 (struktur ortorombik SOPT dengan T_C naik hingga 335 K), serta pergeseran linier T_t.</p>
  <h4>Definisi &amp; notasi</h4><p>Gd₅Si₄: T_C = 335 K; Gd₅Si₂Ge₂ (x = 0,5): T_t ≈ 276 K; untuk T_t lebih rendah (20–276 K) turunkan fraksi Si.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan suhu kerja target (mis. 250 K untuk freezer atau 276 K untuk chiller). 2) Gunakan diagram fase untuk menentukan rasio Si/Ge. 3) Periksa apakah komposisi masih berada dalam jendela transisi orde pertama (GMCE).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan sedikit kandungan Ge dari Gd₅Si₂Ge₂ menuju Gd₅Si₂.₇Ge₁.₃ menaikkan suhu Curie menjadi 304 K, tetapi sekaligus mengubah sifat transisi dari orde pertama (GMCE) menjadi orde kedua (SOPT). Latihan: sebutkan trade-off antara menaikkan T_C melewati 300 K dengan mempertahankan efek GMCE pada sistem ini.</p>
  <h4>Batas Cakupan</h4><p>Efek substitusi unsur keempat (seperti Sn, Ga, Fe, atau Mn) pada diagram fase diulas singkat di Subbab 6E.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan komposisi untuk regenerator berlapis (Bab 4D). (Sumber: [S1], [S2]).</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan suhu Curie dengan menambah Si akan selalu mempertahankan lonjakan GMCE orde pertama.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Kemurnian Gd dan Perlakuan Panas Anil</h3></summary>
  <p><strong>Catatan:</strong> Mengulas sensitivitas luar biasa Gd₅Si₂Ge₂ terhadap prosedur peleburan busur (arc-melting) dan anil suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sampel as-cast sering memperlihatkan puncak GMCE lebih rendah daripada sampel teranil.</p>
  <h4>Poin bahasan</h4><p>Ketidakhomogenan mikrostruktur as-cast (munculnya fasa sekunder ortorombik pada ~303 K), peningkatan tajam |ΔS_M| setelah anil 1473–1573 K, serta alternatif Gd komersial 99,8 at.%.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Zeng dkk. (ΔB = 1,5 T): |ΔS_M| as-cast = 4,38 J·kg⁻¹·K⁻¹ (268 K) → anil 1473 K/1 jam = 6,34 → anil 1573 K/1 jam = 13,32 J·kg⁻¹·K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan puncak kurva ΔS_M(T) dan ΔT_ad(T) sebelum dan sesudah anil. 2) Amati hilangnya puncak pengotor sekunder di 303 K setelah homogenisasi. 3) Pastikan atmosfer vakum atau gas argon murni selama anil untuk mencegah oksidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada perubahan medan rendah 1,5 T, perlakuan panas 1573 K selama 1 jam melipatgandakan |ΔS_M| Gd₅Si₂Ge₂ lebih dari tiga kali lipat (dari 4,38 menjadi 13,32 J·kg⁻¹·K⁻¹) dibandingkan kondisi as-cast! Latihan: hitung rasio peningkatan |ΔS_M| antara anil 1573 K dan anil 1473 K.</p>
  <h4>Batas Cakupan</h4><p>Rincian diagram fasa terner Gd–Si–Ge penuh di suhu >1600 K berada di literatur metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya ilmu proses material di samping komposisi kimia murni. (Sumber: [S2], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu komposisi Gd₅Si₂Ge₂ buruk berdasarkan pengukuran sampel as-cast tanpa homogenisasi.</p>
  </details>
  <details>
  <summary><h3>E. Histeresis, Kerapuhan Mekanik, dan Substitusi Kimia Pengendali</h3></summary>
  <p><strong>Catatan:</strong> Menilai dua kelemahan utama Gd₅Si₂Ge₂ dalam operasi siklik serta upaya doping unsur kecil untuk menekannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran penambahan Fe, Mn, atau Ga dalam menekan histeresis magnetik tanpa mengorbankan seluruh GMCE.</p>
  <h4>Poin bahasan</h4><p>Histeresis magnetik/termal besar, keretakan mikro akibat perubahan volume kisi berulang saat bertransisi, serta tradeoff doping Fe (menekan histeresis namun melebarkan puncak).</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan histeresis magnetik terjadi karena substitusi Fe/Mn mengunci sebagian jembatan ikatan kovalen dan memperhalus penghalang nukleasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi rugi histeresis W_loss pada Gd₅Si₂Ge₂ murni vs terdoping. 2) Periksa penurunan nilai |ΔS_M^peak|. 3) Hitung RCP_eff = RCP − W_loss untuk menentukan apakah doping memberi keuntungan bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski doping Fe dalam jumlah sangat kecil (~1–2 at.%) memang menurunkan puncak |ΔS_M|, penurunan drastis histeresis sering kali menaikkan kapasitas pendinginan efektif (RCP_eff) per siklus. Latihan: mengapa sifat getas (brittle) senyawa intermetalik Gd₅Si₂Ge₂ menyulitkan pembentukan pelat tipis regenerator?</p>
  <h4>Batas Cakupan</h4><p>Model mekanika fraktur kontinu paduan intermetalik dibahas singkat pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan kuat munculnya keluarga alternatif berbiaya rendah berbasis besi (Bab 7). (Sumber: [S1], [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Hanya memfokuskan riset pada sampel serbuk kecil sekali pakai tanpa menguji ketahanan setelah 10⁵ siklus magnetisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keluarga La(Fe,Si)₁₃ dan Hidridasinya</h2></summary>
<p><strong>Catatan:</strong> Mengulas kandidat terkuat komersialisasi pendingin magnetik suhu ruang berbasis besi dengan struktur kubik NaZn₁₃.</p>
  <details>
  <summary><h3>A. Struktur Kubik NaZn₁₃ dan Transisi Metamagnetik Elektronik (IEM)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme transisi orde pertama itinerant electron metamagnetism (IEM) pada paduan La(Fe₁₋ₓSiₓ)₁₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan perbedaan antara mekanisme pemutusan ikatan dimer (Gd₅Si₂Ge₂) dan transisi IEM kubik isotropik (LaFeSi).</p>
  <h4>Poin bahasan</h4><p>Grup ruang Fm-3c (112 atom per sel satuan), posisi Wyckoff La (8a), Fe₁ (8b), dan Fe₂ (96i), kopling spin–kisi isotropik tanpa perubahan simetri kristal, serta rendahnya biaya unsur besi.</p>
  <h4>Definisi &amp; notasi</h4><p>LaFe₁₃₋ₓSiₓ (1,2 ≤ x ≤ 1,6) mempertahankan struktur kubik Fm-3c melintasi transisi FM ↔ PM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi komposisi Si agar berada di rezim orde pertama (IEM). 2) Amati perubahan volume isotropik (~1–1,5%) tanpa perubahan geser sudut kristal. 3) Evaluasi keunggulannya terhadap kerapuhan geser anisotropik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena sel satuan La(Fe,Si)₁₃ bersifat kubik isotropik dan tersusun mayoritas oleh atom besi yang murah (~85–90% atom logam), sifat magnetik lunaknya unggul dan biaya bahan bakunya jauh lebih rendah daripada Gd₅Si₂Ge₂. Latihan: hitung perbandingan fraksi jumlah atom tanah jarang dalam satu rumus La(Fe₀.₈₈Si₀.₁₂)₁₃ dibandingkan Gd₅Si₂Ge₂.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme IEM detail dalam teori fluktuasi spin Moriya hanya disajikan pada tingkat kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi pesaing utama Gd₅Si₂Ge₂ (Bab 6) dalam peta jalan komersialisasi. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira transisi orde pertama pada La(Fe,Si)₁₃ melibatkan perubahan struktur dari kubik ke monoklinik seperti Gd₅Si₂Ge₂.</p>
  </details>
  <details>
  <summary><h3>B. Penyetelan T_C melalui Hidridasi Interstisial (La(Fe,Si)₁₃H_y)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sisipan atom hidrogen memuai kisi kristal dan menaikkan T_C dari ~195 K ke suhu ruang (~280–330 K).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan antara ekspansi kisi oleh hidrogen dan penguatan interaksi pertukaran Fe–Fe.</p>
  <h4>Poin bahasan</h4><p>Masalah T_C rendah pada La(Fe₀.₈₈Si₀.₁₂)₁₃ murni (~195 K), efek sisipan hidrogen interstisial (y = 0 → 1,6 menaikkan T_C hingga ~330 K), sambil mempertahankan tajamnya efek GMCE.</p>
  <h4>Definisi &amp; notasi</h4><p>La(Fe₀.₈₈Si₀.₁₂)₁₃H_y: T_C(y = 0) ≈ 195 K → T_C(y = 1,6) ≈ 330 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan suhu kerja target antara 270 K dan 320 K. 2) Kendalikan jumlah hidrogen terserap y (metode gas termal atau elektrolisis). 3) Verifikasi tidak terjadinya pemisahan fase dua puncak (disproporsionasi hidrogen).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan menaikkan kadar hidrogen y dari 0 hingga 1,6, T_C paduan La(Fe₀.₈₈Si₀.₁₂)₁₃ bergeser +135 K (laju rata-rata sekitar +84 K per atom H!), tepat melewati rentang penuh pendinginan rumah tangga. Latihan: perkirakan nilai y yang dibutuhkan jika target T_C = 285 K dengan pendekatan linier sederhana.</p>
  <h4>Batas Cakupan</h4><p>Kestabilan jangka panjang difusi/desorpsi hidrogen di atas suhu 350 K disinggung singkat di Subbab 7E.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik keberhasilan rekayasa atom interstisial dalam material fungsional magnetik. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hidridasi pada suhu berlebih sehingga menyebabkan pelepasan kembali gas hidrogen atau dekomposisi menjadi α-Fe.</p>
  </details>
  <details>
  <summary><h3>C. Substitusi Parsial Co dan Mn untuk Stabilitas T_C</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi substitusi unsur logam transisi (Co menaikkan T_C; Mn menurunkan T_C) terhadap hidridasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi doping Mn/H untuk menstabilkan rentang suhu tanpa memicu desorpsi gas.</p>
  <h4>Poin bahasan</h4><p>Doping Co menaikkan T_C (tetapi cepat melemahkan orde pertama menuju SOPT), sedangkan doping Mn pada paduan terhidridasi penuh (jenuh H) menggeser T_C turun secara presisi dengan stabilitas tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Paduan komersial modern sering menggunakan sistem La(Fe,Mn,Si)₁₃H_y (jenuh hidrogen agar tak ada migrasi H).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jenuhkan kisi dengan hidrogen secara penuh hingga situs stabil terisi. 2) Tambahkan Mn dalam jumlah terkontrol (orde 0,1–0,4) untuk menyetel T_C turun ke rentang 275–315 K. 3) Verifikasi lebar histeresis yang rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam strategi hidridasi jenuh + doping Mn, atom hidrogen tidak mudah berpindah antarsitus saat beroperasi bertahun-tahun karena semua situs interstisial sudah penuh, berbeda dengan paduan sebagian-hidridasi. Latihan: mengapa substitusi Co terlalu banyak pada La(Fe,Co,Si)₁₃ cenderung menurunkan puncak |ΔS_M|?</p>
  <h4>Batas Cakupan</h4><p>Diagram komposisi kuaterner penuh berada pada referensi jurnal spesialis material.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknologi paduan komersial (seperti keluarga paduan komersial Calorivac dari Vacuumschmelze dan riset konsorsium CaloriCOOL). (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efek kimia Mn dan Co terhadap posisi suhu Curie pada kisi Fe₁₃.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis Cepat Melt Spinning dan Komposit Konduktif Termal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terobosan pemrosesan yang mengatasi lamanya waktu anil pembentukan fasa 1:13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan proses arc-melting konvensional (anil berhari-hari) dengan melt spinning (anil sangat singkat).</p>
  <h4>Poin bahasan</h4><p>Kesulitan kinetik reaksi peritektik pembentukan fasa NaZn₁₃ dari lelehan α-Fe + cairan kaya La, keunggulan pita melt-spun, serta pembuatan komposit La(Fe,Co,Si)₁₃/Cu untuk menaikkan konduktivitas termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan serbuk LaFeSi dengan matriks Cu/epoxy menekan kerapuhan dan meningkatkan difusivitas termal α_th.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan pendinginan ultra-cepat melt spinning untuk menghasilkan butiran halus homogen. 2) Anil singkat untuk melenyapkan sisa fasa α-Fe. 3) Ikat serbuk dengan pengikat konduktif termal tinggi (mis. Cu) agar mudah dibentuk menjadi pelat tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secara ilustrasi metalurgi, pita La(Fe,Si)₁₃ hasil melt spinning tebal ~30 μm memungkinkan difusi fase 1:13 homogen dalam waktu anil beberapa jam, jauh lebih singkat dibanding ingot peleburan busur berdiameter 10 mm (jarak difusi ~330× lebih besar sehingga waktu difusi t ~ L²/D meningkat drastis). Latihan: jika waktu anil pita 30 μm adalah 2 jam, jelaskan mengapa ketebalan ingot milimeter menuntut anil berhari-hari (dengan asumsi koefisien difusi D tetap). (Untuk fraksi massa pengikat w_mag dan konduktivitas termal komposit La(Fe,Co,Si)₁₃–Cu, lihat pembahasan khusus pada Bab 10D.)</p>
  <h4>Batas Cakupan</h4><p>Parameter kecepatan roda tembaga mesin melt spinning berada pada literatur metalurgi proses.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat fisika Bab 7A–C dengan syarat mekanik regenerator Bab 12–13. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap proses peleburan biasa langsung menghasilkan fasa tunggal La(Fe,Si)₁₃ tanpa perlakuan homogenisasi.</p>
  </details>
  <details>
  <summary><h3>E. Ekspansi Termal Negatif (NTE) dan Efek Barokalorik (BCE)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas fenomena bonus luar biasa keluarga La(Fe,Si/Al)₁₃ akibat kopling spin–kisi kuatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keterkaitan fisik antara anomali volume negatif di dekat T_C dengan sensitivitas tekanan (barokalorik).</p>
  <h4>Poin bahasan</h4><p>Sifat Negative Thermal Expansion (NTE) pada pemanasan melewati T_C, magnetostriksi raksasa, serta konsep pendinginan menggunakan tekanan mekanik (barocaloric effect).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontraksi kisi saat beralih dari FM (volume besar) ke PM (volume kecil) memberi dT_C/dp < 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati anomali volume ΔV/V pada transisi FM → PM. 2) Hubungkan dengan persamaan Clausius–Clapeyron tekanan dT_C/dp = ΔV/ΔS. 3) Nilai potensi gabungan multikalorik (medan magnet + tekanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena fase paramagnetik La(Fe,Si)₁₃ lebih padat (volume lebih kecil) daripada fase feromagnetiknya, pemberian tekanan hidrostatis mendorong transisi menuju suhu lebih rendah dan memicu efek barokalorik terbalik yang besar. Latihan: bandingkan keunggulan konsep barokalorik vs magnetokalorik dalam hal ketiadaan kebutuhan magnet permanen.</p>
  <h4>Batas Cakupan</h4><p>Pendinginan barokalorik penuh berada di luar fokus utama magnetokalorik Buku 37 namun relevan sebagai efek saudara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran menyeluruh keluarga La(Fe,Si)₁₃ sebelum beralih ke Heusler (Bab 8). (Sumber: [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua bahan logam pasti memuai saat dipanaskan melintasi seluruh rentang suhunya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Paduan Heusler Ni-Mn dan Efek Magnetokalorik Terbalik</h2></summary>
<p><strong>Catatan:</strong> Membahas keluarga paduan intermetalik X₂YZ yang menawarkan kopling magnetoelastis kuat dan inverse MCE tanpa unsur tanah jarang.</p>
  <details>
  <summary><h3>A. Struktur Kristal Full-Heusler (L2₁) dan Transisi Martensitik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur empat subkisi FCC saling menembus serta perubahannya menjadi struktur tetragonal/termodulasi saat didinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi perbedaan struktur austenit kubik (L2₁) terhadap martensit bersimetri rendah.</p>
  <h4>Poin bahasan</h4><p>Rumus umum X₂YZ (mis. Ni₂MnIn, Ni₂MnSn, Ni₂MnGa), empat subkisi FCC, suhu awal/akhir martensit (M_s, M_f) dan austenit (A_s, A_f).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi martensitik tanpa difusi (diffusionless): austenit (kubik L2₁, T tinggi) ↔ martensit (tetragonal/ortorombik, T rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan rasio elektron valensi per atom (e/a). 2) Hubungkan kenaikan e/a dengan kenaikan suhu transisi martensitik T_M. 3) Identifikasi selisih A_f − M_s sebagai ukuran histeresis termal bawaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada keluarga Ni-Mn-(In,Sn,Ga), peningkatan sedikit kadar Mn menggantikan In/Sn menaikkan rasio e/a dan menggeser suhu transisi martensitik menuju suhu ruang (~280–310 K). Latihan: mengapa transisi martensitik tidak melibatkan difusi atom jarak jauh?</p>
  <h4>Batas Cakupan</h4><p>Detail kristalografi modulasi 10M/14M tidak diuraikan penuh di tingkat pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar struktur untuk mekanisme inverse MCE pada Subbab 8B. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan struktur Heusler dengan paduan biner acak tanpa keteraturan subkisi X, Y, Z.</p>
  </details>
  <details>
  <summary><h3>B. Asal Fisika Inverse MCE pada Transisi Austenit–Martensit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemberian medan magnet dapat menstabilkan fase austenit suhu tinggi sehingga mendinginkan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri arah ΔS_M > 0 dan ΔT_ad < 0 berdasarkan lompatan magnetisasi ΔM antara martensit dan austenit.</p>
  <h4>Poin bahasan</h4><p>Kopling pertukaran Mn–Mn yang bergantung kuat jarak atom (antiferomagnetik di martensit termampatkan vs feromagnetik di austenit), sehingga M_austenit > M_martensit.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam persamaan Maxwell: karena M naik drastis saat pemanasan dari martensit ke austenit, (∂M/∂T)_H > 0 ⇒ ΔS_M > 0 dan ΔT_ad < 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Berikan medan magnet pada fase martensit di dekat T_M. 2) Medan menurunkan energi bebas austenit (−μ₀ M_A H < −μ₀ M_M H) sehingga memicu transisi ke austenit. 3) Karena entropi austenit lebih tinggi (S_A > S_M), sampel menyerap panas dari kisi sendiri dan mendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan besar antara magnetisasi austenit (feromagnetik kuat) dan martensit (feromagnetik lemah/antiferomagnetik) menjadikan paduan Heusler Ni-Mn-In salah satu kandidat bahan inverse MCE terkemuka bebas tanah jarang. Latihan: bagaimana tanda kemiringan kurva Clausius–Clapeyron dT_M / d(μ₀H) untuk bahan inverse MCE?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan energi pita DFT pertukaran Mn–Mn tidak ditampilkan.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata aplikasi teori inverse MCE dari Bab 2E. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyangka inverse MCE tidak dapat dipakai mendinginkan; justru sampel langsung mendingin saat medan magnet diterapkan.</p>
  </details>
  <details>
  <summary><h3>C. Kinerja Dual-MCE: Transisi Martensitik dan Curie Austenit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan potensi pemanfaatan dua efek berturut-turut (inverse MCE lalu normal MCE) dalam satu bahan Heusler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan rentang suhu kerja lebar pada sistem dengan dua puncak berbeda tanda.</p>
  <h4>Poin bahasan</h4><p>Keberadaan suhu martensitik T_M < T_C^A (Curie austenit), perbandingan magnitudo puncak tajam T_M vs puncak lebar T_C^A, serta risiko tumpang tindih jika keduanya terlalu dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada T < T_M: inverse MCE (ΔS_M > 0); pada T ≈ T_C^A: normal MCE (ΔS_M < 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan suhu T_M dan T_C^A dari kurva M(T). 2) Manfaatkan puncak terbalik di T_M atau puncak normal di T_C^A sesuai arsitektur siklus. 3) Optimalkan jarak T_C^A − T_M agar tidak saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu siklus regeneratif khusus, kombinasi transisi inverse dan normal secara spasial atau temporal membuka ide siklus magnetokalorik ganda untuk memperlebar rentang suhu pendinginan efektif. Latihan: apa yang terjadi pada ΔT_ad jika T_M berimpit dengan T_C^A?</p>
  <h4>Batas Cakupan</h4><p>Implementasi eksperimen skala kulkas untuk siklus ganda dual-MCE masih berada pada tahap riset awal.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan integrasi bahan yang diperkenalkan di Bab 4D. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif ΔS_M ketika menjumlahkan kapasitas pendinginan di sekitar T_M dan T_C^A.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Menekan Histeresis Termal pada Paduan Heusler</h3></summary>
  <p><strong>Catatan:</strong> Membahas teknik rekayasa kompatibilitas kisi (λ_2 → 1) dan substitusi Co untuk mempersempit histeresis termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan syarat geometris nilai eigen tengah matriks transformasi λ_2 = 1.</p>
  <h4>Poin bahasan</h4><p>Teori kofaktor dan kompatibilitas geometris austenit–martensit, doping unsur ke-4 (seperti Ni-Co-Mn-In, Ni-Co-Mn-Ti), serta hubungan langsung λ_2 → 1 dengan penurunan rugi energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kompatibilitas batas fasa: nilai eigen tengah tensor deformasi λ_2 = 1 (menekan energi regangan antarmuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur parameter kisi kedua fase dari difraksi sinar-X. 2) Hitung nilai λ_2 dari matriks deformasi. 3) Sesuaikan komposisi kimia (mis. doping Co/Ti) untuk menggeser λ_2 mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak paduan Heusler Ni-Mn-In awal memiliki histeresis termal lebar (15–30 K) yang melampaui ΔT_ad (2–5 K), sehingga kehilangan efek reversibelnya; penyetelan kompatibilitas kisi dan doping Ti/Co diarahkan untuk menekan histeresis di bawah 3–5 K. Latihan: mengapa histeresis termal yang lebih besar daripada ΔT_ad melumpuhkan siklus magnetik bolak-balik?</p>
  <h4>Batas Cakupan</h4><p>Aljabar tensor penuh teori nonlinier martensit tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung masalah histeresis Bab 3C pada keluarga bahan Heusler. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan hanya pada kenaikan puncak |ΔS_M| sambil membiarkan lebar histeresis termal melampaui 15 K.</p>
  </details>
  <details>
  <summary><h3>E. Efek Multikalorik dan Keunggulan Bebas Tanah Jarang</h3></summary>
  <p><strong>Catatan:</strong> Menilai peluang paduan Heusler berbasis Ni–Mn–Ti sebagai refrigeran bebas tanah jarang yang responsif terhadap medan sekaligus tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keuntungan elastokalorik (tekanan uniaksial) + magnetokalorik pada Heusler.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan unsur tanah jarang (Gd/La), respon besar terhadap tegangan mekanik (elastokalorik), serta tantangan kerapuhan batas butir (intergranular brittleness).</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi medan magnet ΔH dan tegangan mekanik Δσ dapat menghilangkan efek histeresis secara simultan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan tegangan tekan untuk memicu transisi martensit awal (menggeser T_M). 2) Gunakan medan magnet yang lebih kecil untuk menuntaskan siklus. 3) Nilai penghematan ukuran dan biaya magnet permanen NdFeB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendekatan multikalorik memungkinkan penurunan kebutuhan medan magnet dari >2 T menjadi <1 T dengan bantuan tegangan mekanik terkoordinasi, sangat menarik bagi miniaturisasi sistem pendingin masa depan. Latihan: sebutkan dua kelebihan utama Heusler dibandingkan keluarga Gd₅Si₂Ge₂.</p>
  <h4>Batas Cakupan</h4><p>Sistem aktuator mekanik untuk siklus elastokalorik terpisah berada di ranah mekanika material (Bidang 02).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian perbandingan keluarga Heusler sebelum membahas senyawa MnFe(P,Si) di Bab 9. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira paduan Heusler bebas tanah jarang otomatis murah total; harga nikel dan kemurnian tinggi proses peleburan tetap harus dihitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Senyawa MnFe(P,Si) dan Sistem Bebas Tanah Jarang Lainnya</h2></summary>
<p><strong>Catatan:</strong> Mengulas keluarga struktur heksagonal Fe₂P yang berhasil menyingkirkan arsenik beracun sekaligus mempertahankan GMCE tajam dan murah.</p>
  <details>
  <summary><h3>A. Evolusi dari MnFe(P,As) ke MnFe(P,Si) Ramah Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penggantian arsenik beracun dengan silikon menghasilkan senyawa magnetokalorik kelas industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pentingnya kelayakan toksikologi dalam pengembangan refrigeran suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Penemuan awal MnFeP₀.₄₅As₀.₅₅ (2002), larangan penggunaan arsenik dalam peralatan rumah tangga, serta keberhasilan substitusi MnFeP₁₋ₓSiₓ (dan sedikit B/N).</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur kristal heksagonal tipe Fe₂P (grup ruang P-62m) dengan perubahan rasio c/a kuat melintasi T_C.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pertahankan rasio Fe:Mn dan P:Si agar tetap pada struktur heksagonal Fe₂P. 2) Evaluasi pergeseran suhu Curie T_C terhadap rasio Mn/Fe dan P/Si. 3) Periksa sifat histeresis termal setelah substitusi Si.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secara ilustratif pada substitusi MnFeP₁₋ₓSiₓ dari x = 0,45 ke x = 0,55, fraksi atom silikon meningkat Δx = 0,10 (kenaikan 22,2% relatif terhadap x = 0,45) sementara arsenik dipertahankan tepat 0 at.% sehingga toksisitas unsur berat dihilangkan tanpa mengubah rasio stokiometri (Mn+Fe):(P+Si) = 2:1. Latihan: mengapa aspek toksikologi sama pentingnya dengan nilai |ΔS_M| untuk produk lemari es rumah tangga?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur penanganan bahan kimia arsenik pada laboratorium historis.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan bahan FOPT bebas tanah jarang dari Bab 4C dan Bab 8. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengutip performa tinggi MnFe(P,As) sebagai kandidat langsung komersialisasi tanpa menyebut penggantinya yang bebas arsenik.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Transisi Magnetoelastis pada Kisi Heksagonal Fe₂P</h3></summary>
  <p><strong>Catatan:</strong> Memahami fenomena 'mixed magnetism' antara dua situs atom Fe/Mn yang menghasilkan kontraksi sumbu c/a tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran situs piramidal (3g) dan tetrahedral (3f) terhadap munculnya transisi orde pertama.</p>
  <h4>Poin bahasan</h4><p>Perubahan besar rasio parameter kisi c/a (~2–3%) dengan perubahan volume total yang sangat kecil (<0,2%), serta dampak positifnya terhadap ketahanan siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV/V ≈ 0,1–0,2% (jauh lebih kecil dari La(Fe,Si)₁₃ yang mencapai ~1–1,5%), meminimalkan tegangan hidrostatis per siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur parameter kisi a dan c dengan XRD bergantung suhu. 2) Hitung rasio c/a melintasi suhu Curie. 3) Amati kompensasi antara pemendekan sumbu c dan pemuaian sumbu a yang menjaga volume hampir tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kisi heksagonal Fe₂P dengan parameter ilustratif Δa/a = +0,40% dan Δc/c = −0,75% saat transisi FM ↔ PM, perubahan volume sel relatif adalah ΔV/V ≈ 2(Δa/a) + (Δc/c) = 2(+0,40%) − 0,75% = +0,05%, jauh lebih kecil dibanding perubahan anisotropik tiap sumbu. Latihan: bandingkan sifat perubahan volume anisotropik (c/a) MnFe(P,Si) terhadap ekspansi isotropik La(Fe,Si)₁₃.</p>
  <h4>Batas Cakupan</h4><p>Analisis elektron valensi detail melalui spektroskopi Mössbauer tidak dibahas panjang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara mikroskopis perbedaan mekanisme dibanding Gd₅Si₂Ge₂ (Bab 6) dan La(Fe,Si)₁₃ (Bab 7). (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap transisi orde pertama GMCE pasti disertai perubahan volume sel satuan total yang besar.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena 'Virgin Effect' pada Siklus Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa siklus magnetisasi/pendinginan pertama pada MnFe(P,Si) sering menunjukkan suhu transisi berbeda dari siklus berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pentingnya prosedur pra-pengondisian (pre-cycling) sebelum pengukuran MCE.</p>
  <h4>Poin bahasan</h4><p>Pergeseran T_C sebesar 10–25 K antara pengukuran pemanasan pertama (virgin) dan siklus ke-2 ke atas akibat pelepasan tegangan dalam hasil sintesis.</p>
  <h4>Definisi &amp; notasi</h4><p>T_C^(siklus 1) ≠ T_C^(siklus 2 ≈ siklus N); stabil tercapai setelah ~2–5 siklus awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan siklus pemanasan–pendinginan atau magnetisasi pendahuluan minimal 3 kali sebelum merekam data. 2) Catat selisih suhu transisi siklus 1 terhadap siklus 2. 3) Pastikan bahan tidak menunjukkan pergeseran lanjutan setelah siklus ke-10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secara ilustratif, jika sampel sinter baru menunjukkan transisi pertama di T_C,1 = 296,5 K lalu bergeser pada siklus ke-2 menjadi T_C,2 = 292,0 K dan tetap di 291,8 K pada siklus ke-10, maka virgin shift terukur adalah ΔT_virgin = 296,5 − 292,0 = 4,5 K sedangkan pergeseran lanjutan siklus ke-2 hingga ke-10 hanya 0,2 K. Latihan: apa akibatnya bagi akurasi karakterisasi bila peneliti hanya mengukur siklus pertama?</p>
  <h4>Batas Cakupan</h4><p>Model nukleasi dislokasi skala atomik tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Menambah daftar kehati-hatian eksperimen setelah isu artefak Maxwell di Bab 3D. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan performa dua sampel dengan memakai data virgin effect siklus pertama salah satu sampel.</p>
  </details>
  <details>
  <summary><h3>D. Rekayasa Penyetelan T_C dan Pengurangan Histeresis dengan Doping Boron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penambahan sedikit unsur interstitial boron (B) meningkatkan ketangguhan dan memangkas histeresis termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami peran boron dalam menjaga tajamnya |ΔS_M| sekaligus memperbaiki keandalan mekanik.</p>
  <h4>Poin bahasan</h4><p>Doping MnFe(P,Si,B), pengaruh ukuran atom B di situs interstisial terhadap jarak ikatan, serta penurunan histeresis termal menjadi ~1–2 K.</p>
  <h4>Definisi &amp; notasi</h4><p>Komposisi khas: MnFe₀.₉₅P₀.₅Si₀.₅B_x (x ~ 0,02–0,05).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih fraksi doping boron yang cukup kecil agar tidak merusak struktur Fe₂P. 2) Verifikasi penurunan lebar histeresis termal ΔT_hyst di bawah 2 K. 3) Uji integritas mekanik sampel setelah ribuan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penyetelan ilustratif dengan doping boron, lebar histeresis termal turun dari ΔT_hys,0 = 6,5 K menjadi ΔT_hys,B = 1,8 K (penurunan 4,7 K atau 72,3%), sehingga rugi termal relatif terhadap rentang suhu kerja 20 K mengecil dari 32,5% menjadi hanya 9,0%. Latihan: sebutkan dua kriteria kunci agar suatu bahan GMCE dianggap siap untuk siklus AMR 2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh doping nitrogen (N) atau karbon (C) hanya diringkas sebagai jalur alternatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan bahan bebas tanah jarang bagi prototipe kulkas masa kini. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan boron bebas biaya tanpa mengecek risiko terbentuknya fasa sekunder borida non-magnetik.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Komparatif Empat Keluarga Utama GMCE</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis akhir perbandingan langsung antara Gd, Gd₅Si₂Ge₂, La(Fe,Si)₁₃H_y, Heusler Ni-Mn, dan MnFe(P,Si).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun argumen berbasis bukti untuk memilih satu material tertentu sesuai target aplikasi.</p>
  <h4>Poin bahasan</h4><p>Tabel sifat utama: jenis transisi, rentang T_C, |ΔS_M|, histeresis, bahan baku langka, ketahanan mekanik, dan kesiapan produksi massal.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter perbandingan: SOPT vs FOPT; tanah jarang (Gd/La) vs bebas tanah jarang (Ni-Mn, MnFePSi); isotropik vs anisotropik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan bobot prioritas aplikasi (biaya rendah vs performa puncak vs umur panjang). 2) Nilai setiap keluarga dengan skor objektif. 3) Tentukan apakah perlu susunan berlapis (layered AMR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebagai perbandingan biaya ilustrasi berkapasitas 1 kg, jika bahan aktif Gd diasumsikan $120/kg (0 K histeresis, |ΔS_M| ≈ 5 J·kg⁻¹·K⁻¹ pada 2 T) dibanding MnFe(P,Si,B) $15/kg (ΔT_hys ≈ 1,8 K, |ΔS_M| ≈ 12 J·kg⁻¹·K⁻¹ pada 2 T), rasio kapasitas entropi per dolar meningkat dari 0,042 menjadi 0,80 J·K⁻¹·USD⁻¹ (19× lebih hemat biaya bahan aktif). Latihan: pilih satu aplikasi (mis. pendingin server data center) dan beri rekomendasi material beserta 2 alasannya.</p>
  <h4>Batas Cakupan</h4><p>Data angka absolut tiap komposisi bergantung pada sejarah proses panas dan kemurnian sampel.</p>
  <h4>Keterkaitan</h4><p>Menutup blok material Bab 5–9 sebelum masuk ke teknik karakterisasi dan pengujian (Bab 10–11). (Sumber: [S1], [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mencari satu 'bahan terbaik mutlak' untuk semua kondisi suhu, medan magnet, dan biaya produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Magnetokalorik Skala Nano, Film Tipis, dan Komposit</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana pengecilan ukuran butir dan geometri berlapis memodifikasi transisi fase, histeresis, dan laju perpindahan panas.</p>
  <details>
  <summary><h3>A. Efek Ukuran Kristalit dan Pelebaran Puncak ΔS_M</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa nanopartikel magnetokalorik menunjukkan puncak |ΔS_M| lebih rendah namun lebih lebar (RCP tetap kompetitif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan fraksi atom permukaan tak teratur dengan pelemahan ketajaman transisi fase.</p>
  <h4>Poin bahasan</h4><p>Peningkatan rasio luas permukaan terhadap volume (S/V), efek ukuran berhingga (finite-size scaling), penurunan suhu Curie lokal, dan hilangnya sebagian histeresis orde pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi cangkang permukaan f_surf ≈ 6 t / D (untuk partikel bulat diameter D dan tebal cangkang mati t).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung fraksi cangkang permukaan non-magnetik/kacau spin untuk diameter D = 100 nm vs D = 10 μm. 2) Amati penurunan tinggi puncak |ΔS_M| dan kenaikan lebar ΔT_FWHM. 3) Evaluasi perubahan nilai RCP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tebal cangkang permukaan terganggu t = 2 nm, maka partikel mikro 10 μm hanya kehilangan f_surf ≈ 0,12% volumenya, sedangkan nanopartikel 20 nm kehilangan f_surf ≈ 60% volumenya! Latihan: hitung f_surf untuk diameter 100 nm dengan t = 2 nm.</p>
  <h4>Batas Cakupan</h4><p>Detail sintesis kimia basah nanopartikel oksida dibahas di cabang Nanosains dan Nanomaterial.</p>
  <h4>Keterkaitan</h4><p>Memberikan perspektif skala panjang terhadap bahan curah Bab 5–9. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira pengecilan ukuran ke skala nanometer selalu menaikkan nilai puncak |ΔS_M|.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Relaksasi Termal dan Keuntungan Geometri Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konstanta waktu difusi panas untuk membuktikan mengapa pelat tipis/mikropartikel wajib bagi AMR berfrekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ketebalan maksimum pelat regenerator untuk frekuensi operasi tertentu.</p>
  <h4>Poin bahasan</h4><p>Persamaan difusi panas, difusivitas termal α_th = k / (ρ c_p), skala waktu τ_th = L² / α_th, dan syarat τ_th ≪ τ_siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_th = L² / α_th (untuk pelat tebal 2L yang didinginkan kedua sisi, jarak difusi efektif = L).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi difusivitas termal α_th bahan dari k, ρ, dan c_p. 2) Hitung τ_th untuk ketebalan L = 0,5 mm dan L = 0,1 mm. 3) Bandingkan terhadap setengah periode siklus magnetisasi (1/(2f)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bahan logam berbasis Gd dengan difusivitas termal tipikal α_th ≈ 3,0 × 10⁻⁶ m²·s⁻¹, pelat dengan setengah ketebalan L = 0,5 mm memiliki τ_th = (5×10⁻⁴)² / (3×10⁻⁶) ≈ 83,3 ms. Untuk mencapai frekuensi siklus f = 5 Hz (setengah periode 100 ms), ketebalan L wajib lebih tipis dari 0,5 mm! Latihan: hitung τ_th jika L diperkecil menjadi 0,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Tahanan kontak termal antarmuka padat–fluida (bilangan Biot) dibahas lebih lanjut pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kuantitatif antara fisika bahan dan desain frekuensi operasi AMR (Bab 13). (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan balok bahan masif setebal beberapa sentimeter di dalam regenerator berfrekuensi 2 Hz.</p>
  </details>
  <details>
  <summary><h3>C. Film Tipis Magnetokalorik dan Efek Regangan Substrat</h3></summary>
  <p><strong>Catatan:</strong> Membahas potensi pendinginan lokal mikroelektronika (solid-state micro-cooling) menggunakan film tipis berregangan epitaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana ketidakcocokan kisi substrat dapat menggeser T_C film tipis.</p>
  <h4>Poin bahasan</h4><p>Film tipis Heusler/FeRh/Gd di atas substrat piezoelektrik (PMN-PT), kontrol tegangan in-situ dengan medan listrik, dan aplikasi sensor/pendingin chip mikro.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan biaxial ε = (a_sub − a_film) / a_film menggeser suhu transisi magnetostruktural secara terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan parameter kisi film dan substrat untuk menghitung regangan awal ε. 2) Evaluasi pergeseran T_C akibat tekanan/regangan elastis. 3) Identifikasi potensi aktuasi listrik rendah daya (strain-mediated multiferroic).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada struktur film tipis di atas substrat piezoelektrik PMN-PT, penerapan tegangan listrik kecil dapat mengubah regangan substrat sebesar ~0,1%—cukup untuk memodulasi transisi magnetostruktural di dekat suhu ruang tanpa magnet besar. Latihan: sebutkan satu tantangan utama pengukuran ΔT_ad langsung pada film tipis berketebalan <1 μm.</p>
  <h4>Batas Cakupan</h4><p>Pabrikasi epitaksial PLD/MBE rinci tidak masuk ke pembahasan ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep multikalorik Bab 8E ke perangkat mikro. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran kapasitas panas substrat yang ratusan kali lebih besar dari film tipis sehingga meredam perubahan suhu terukur.</p>
  </details>
  <details>
  <summary><h3>D. Komposit Polimer–MCE dan Logam–MCE untuk Proses Cetak</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan penggunaan pengikat (binder) polimer atau logam lunak (Cu/Al/Sn) dalam membentuk struktur mikrokanal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor pengenceran ΔS_M efektif akibat fraksi massa pengikat non-magnetik.</p>
  <h4>Poin bahasan</h4><p>Pengikat epoksi (isolator termal, mudah dibentuk) vs pengikat logam Cu/Sn (konduktivitas termal tinggi, mencegah korosi), serta fraksi volume optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔS_M^eff = w_mag × ΔS_M^mag (dengan w_mag = fraksi massa bahan magnetokalorik aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan fraksi massa bahan aktif w_mag dan pengikat w_bind (w_mag + w_bind = 1). 2) Hitung pengurangan ΔS_M^eff. 3) Evaluasi kenaikan konduktivitas termal efektif dan ketahanan mekanik sebagai kompensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila komposit La(Fe,Si)₁₃–Cu mengandung 15% massa tembaga (w_mag = 0,85), maka |ΔS_M^eff| turun 15%, namun ketahanan patah dan laju pelepasan panas ke fluida meningkat pesat. Latihan: hitung w_mag minimum jika tidak ingin kehilangan lebih dari 10% kinerja massa.</p>
  <h4>Batas Cakupan</h4><p>Teknik cetak 3D logam (LPBF) dan ekstrusi polimer spesifik hanya disebut sebagai jalur manufaktur modern.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan sintesis komposit La(Fe,Si)₁₃–Cu dari Bab 7D. (Sumber: [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan pengikat logam tembaga menambah kekuatan magnetisasi sampel.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Transfer Panas dan Tahanan Konveksi Komposit Berpori</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan luas kontak fluida dengan penurunan tekanan (pressure drop) dalam struktur mikrokanal cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali trade-off antara koefisien transfer panas h yang tinggi dan rugi daya pompa fluida.</p>
  <h4>Poin bahasan</h4><p>Porositas ideal ε ≈ 0,35–0,45 pada packed-bed, perbandingan bola vs pelat paralel vs struktur kisi gyroid cetak 3D, serta pengaruhnya pada efisiensi total COP.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_bersih = Q_cool / (W_mag + W_pompa).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya pompa tambahan W_pompa = Δp × V̇ akibat mengecilnya celah fluida. 2) Bandingkan terhadap kenaikan daya pendinginan Q_cool. 3) Tentukan ukuran celah optimal tempat COP_bersih mencapai maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperkecil celah pelat secara ekstrem memang mempercepat transfer panas, tetapi penurunan tekanan Δp dalam aliran laminar tumbuh sebanding dengan 1/d² sehingga daya pompa dapat menggerus keuntungan COP. Latihan: mengapa geometri pelat paralel umumnya memiliki pressure drop lebih rendah daripada tumpukan serbuk bola tak beraturan?</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD 3D lengkap aliran fluida dalam kisi gyroid berada pada ranah Teknik Mesin (Bidang 02).</p>
  <h4>Keterkaitan</h4><p>Transisi konseptual menuju pengujian alat (Bab 11) dan desain AMR (Bab 13). (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi pendingin magnetik semata dari kerja magnetisasi tanpa mengurangkan daya pompa fluida.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Metode Eksperimen dan Karakterisasi Efek Magnetokalorik</h2></summary>
<p><strong>Catatan:</strong> Membedah dua jalur pengukuran utama: metode tidak langsung (magnetisasi & kalorimetri) serta metode langsung (ΔT_ad termokopel/optik).</p>
  <details>
  <summary><h3>A. Pengukuran Tidak Langsung via Magnetometer VSM/SQUID</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur pengumpulan isoterm M(H) dan integrasi numerik hubungan Maxwell untuk memetakan ΔS_M(T, ΔH).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang protokol pengukuran VSM/SQUID bebas artefak termasuk penentuan langkah suhu ΔT dan medan ΔH.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja Vibrating Sample Magnetometer (VSM) dan SQUID, pemilihan langkah ΔT (lebih rapat di dekat T_C), protokol reset fase untuk FOPT, dan perkiraan galat integrasi ~5–10%.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus numerik trapesium: ΔS_M(T_avg) ≈ Σ_j [M(T_{k+1}, H_j) − M(T_k, H_j)] / (T_{k+1} − T_k) × μ₀ ΔH_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Rekam isoterm M(H) dari 0 hingga H_max dengan langkah suhu ΔT = 1–2 K di sekitar T_C. 2) Hitung turunan diskrit ΔM/ΔT pada tiap medan H_j. 3) Jumlahkan hasil kali dengan ΔH_j untuk memperoleh kurva ΔS_M(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ΔT = 2 K dan pada selang medan 0 → 1,5 T (ΔB = 1,5 T) terjadi penurunan rata-rata magnetisasi ΔM = −20 A·m²·kg⁻¹, maka perkiraan cepat ΔS_M ≈ (−20 / 2) × 1,5 = −15,0 J·kg⁻¹·K⁻¹. Latihan: mengapa langkah suhu ΔT yang terlalu lebar (mis. 10 K) meratakan dan menurunkan puncak tajam bahan GMCE?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi detail sensor pick-up coil dan koreksi geometri sampel SQUID merujuk buku manual instrumen.</p>
  <h4>Keterkaitan</h4><p>Landasan operasional bagi analisis data Bab 2B dan Bab 3D. (Sumber: [S1], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi medan demagnetisasi ketika menumpuk data M(H) hasil VSM untuk bahan berbentuk balok pendek.</p>
  </details>
  <details>
  <summary><h3>B. Kalorimetri Kapasitas Panas Adiabatik dan Relaksasi Dalam Medan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara memperoleh kurva entropi total S(T, H) secara eksak dari data C_p(T, H).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung baik ΔS_M maupun ΔT_ad dari dua kurva kapasitas kalor pada medan nol dan medan H.</p>
  <h4>Poin bahasan</h4><p>Kalorimeter relaksasi PPMS, integrasi entropi S(T, H) = ∫_0^T [C_p(T', H)/T'] dT', dan keunggulan ketelitian pada penentuan panas laten orde pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔS_M(T, ΔH) = S(T, H) − S(T, 0); ΔT_ad(T, ΔH) = T_S(S, H) − T_S(S, 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur C_p(T) pada medan nol dan medan target H mulai dari suhu rendah. 2) Integralkan C_p/T terhadap T untuk membangun kurva S(T, 0) dan S(T, H). 3) Baca jarak vertikal kedua kurva (ΔS_M) dan jarak horizontalnya (ΔT_ad).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu ruang sekitar 294 K, pergeseran garis horizontal antar dua kurva S(T, 0) dan S(T, 2 T) memberikan nilai ΔT_ad secara langsung tanpa terganggu artefak kecepatan sapuan medan seperti pada VSM. Latihan: mengapa ketidakpastian integrasi C_p/T sangat sensitif terhadap akurasi pengukuran C_p di suhu rendah?</p>
  <h4>Batas Cakupan</h4><p>Masalah keterlambatan kesetimbangan termal pada kalorimeter relaksasi tepat di titik transisi orde pertama hanya diringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding independen terkuat bagi metode VSM pada Subbab 11A. (Sumber: [S1]).</p>
  <h4>Kesalahan umum</h4><p>Mengira metode kapasitas panas selalu gagal di sekitar transisi orde pertama; dengan metode dual-slope atau kalorimetri pemindaian lambat, panas laten terukur presisi.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Langsung ΔT_ad (Kontak dan Non-Kontak)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan instrumen khusus yang mengukur perubahan suhu sampel seketika saat medan magnet dinyalakan/dimatikan secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan termokopel halus, sensor RTD, dan kamera termal inframerah (IR).</p>
  <h4>Poin bahasan</h4><p>Sistem magnet permanen Halbach bergerak cepat (waktu perpindahan <0,1 s), syarat kondisi adiabatik (τ_ukur ≪ τ_bocor_panas), serta koreksi kapasitas panas sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_ad = T_sesudah − T_sebelum (pada kondisi laju perubahan medan dB/dt besar, mis. >5 T/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan kontak termal baik antara sensor tipis dan tengah sampel. 2) Gerakkan sampel ke dalam celah medan magnet secara cepat (adiabatik). 3) Rekam lonjakan suhu ΔT_ad dan verifikasi penurunan kembali saat medan dilepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam pengukuran langsung ΔT_ad oleh Zeng dkk. pada paduan Gd₅Si₂Ge₂ di medan 1,5 T, terdeteksi dua puncak terpisah pada sampel as-cast (278 K dan 303 K), yang langsung membuktikan adanya fasa sekunder ortorombik! Latihan: mengapa termokopel yang terlalu tebal meredam pembacaan ΔT_ad sampel kecil?</p>
  <h4>Batas Cakupan</h4><p>Desain elektronik penguat jembatan Wheatstone sensor RTD tidak diulas detail.</p>
  <h4>Keterkaitan</h4><p>Metode pengujian paling relevan secara langsung dengan kondisi kerja pendingin magnetik nyata. (Sumber: [S3]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan suhu saat medan dinaikkan perlahan (0,01 T/s) mewakili ΔT_ad sejati; kebocoran panas ke udara sangat signifikan.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Ketidakpastian dan Validasi Silang Antar-Metode</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber galat utama dalam pengukuran MCE dan pentingnya menyajikan batas galat (error bar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan ketidakpastian suhu, medan magnet, dan massa sampel dengan aturan rambat galat.</p>
  <h4>Poin bahasan</h4><p>Galat massa sampel (~1%), ketidakakuratan kalibrasi suhu termometer (~0,2 K), non-seragaman medan magnet, serta ketidaksesuaian standar antar laboratorium.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk perhitungan ΔS_M lewat Maxwell: galat tipikal ±5% hingga ±15% tergantung ketajaman puncak dan langkah ΔT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan sumber galat acak dan sistematik (mis. kalibrasi VSM terhadap bola Ni). 2) Lakukan rambat galat kuadratur untuk ΔS_M dan ΔT_ad. 3) Verifikasi silang hasil tidak langsung VSM terhadap hasil langsung ΔT_ad atau kalorimetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila dua laboratorium melaporkan puncak |ΔS_M| berbeda 10% (mis. 12 vs 13,2 J·kg⁻¹·K⁻¹), perbedaan itu masih dapat berada dalam batas ketidakpastian gabungan ±8–10% metode Maxwell sehingga tidak boleh diklaim sebagai terobosan tanpa uji langsung ΔT_ad. Latihan: sebutkan dua kesalahan kalibrasi yang sering menggeser sumbu suhu T_C.</p>
  <h4>Batas Cakupan</h4><p>Rincian uji banding inter-laboratorium (round-robin) internasional hanya disebut sebagai praktik terbaik.</p>
  <h4>Keterkaitan</h4><p>Memastikan seluruh angka kinerja material dalam Bab 5–9 ditafsirkan secara kritis dan ilmiah. (Sumber: [S1], [S3]).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai |ΔS_M| hingga 4 angka di belakang koma (mis. 13,3247 J·kg⁻¹·K⁻¹) dari data VSM yang galatnya ±10%.</p>
  </details>
  <details>
  <summary><h3>E. Teknik In-Situ untuk Transisi Magnetostruktural</h3></summary>
  <p><strong>Catatan:</strong> Mengulas penggunaan difraksi sinar-X (XRD) dan mikroskopi optik/Kerr in-situ bergantung suhu dan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan perubahan puncak difraksi secara langsung dengan fraksi fasa yang bertransisi.</p>
  <h4>Poin bahasan</h4><p>XRD sinkrotron in-situ dalam medan magnet, pelacakan munculnya puncak fasa monoklinik vs ortorombik, dan pengamatan koeksistensi fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi fasa transformasi ξ(T, H) dapat dilacak dari perbandingan intensitas puncak Bragg khas masing-masing fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi dua puncak Bragg terpisah (satu milik fase FM, satu milik fase PM). 2) Lakukan pemindaian berulang saat menaikkan dan menurunkan medan/suhu. 3) Plot fraksi ξ terhadap suhu untuk mengukur histeresis mikroskopis secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melalui pengamatan in-situ difraksi sinar-X, fisikawan membuktikan secara langsung bahwa puncak raksasa Gd₅Si₂Ge₂ di 276 K bertepatan sempurna dengan perubahan fraksi volume fasa ortorombik ↔ monoklinik. Latihan: mengapa difraksi neutron in-situ juga penting untuk bahan berbasis hidrogen seperti La(Fe,Si)₁₃H_y?</p>
  <h4>Batas Cakupan</h4><p>Operasional fasilitas sinar sinkrotron dan reaktor neutron tidak menjadi bagian pembahasan dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti struktural Bab 6A, 7A, dan 8A. (Sumber: [S1], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu bahan tidak mengalami perubahan struktur kristal hanya karena XRD suhu ruang menunjukkan satu fasa tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Stabilitas Siklik, Kelelahan Magnetostruktural, dan Korosi</h2></summary>
<p><strong>Catatan:</strong> Mengkaji ketahanan operasional material GMCE selama jutaan hingga ratusan juta siklus kerja nyata.</p>
  <details>
  <summary><h3>A. Mekanisme Retak Mikro Akibat Perubahan Volume Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bahan FOPT yang mengalami lonjakan volume/parameter kisi rentan hancur menjadi serbuk setelah ribuan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan besarnya regangan transformasi ε_tr dengan umur kelelahan mekanik material.</p>
  <h4>Poin bahasan</h4><p>Tegangan dalam antarmuka fase FM–PM, inisiasi retak mikro di batas butir, penurunan integritas mekanik pelat tipis, dan perbandingan Gd₅Si₂Ge₂ vs La(Fe,Si)₁₃ vs MnFe(P,Si).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi regangan elastis U_el ∝ E (ε_tr)² (dengan E = modulus Young, ε_tr = regangan linier transformasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur perubahan volume atau parameter kisi ΔV/V dan Δ(c/a) melintasi transisi. 2) Hitung skala regangan linier ε ~ (1/3)(ΔV/V). 3) Nilai kecenderungan retak setelah 10⁴–10⁶ siklus termal/magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada La(Fe,Si)₁₃ dengan ΔV/V ≈ 1,2%, regangan linier isotropiknya mencapai ε ≈ 0,4%—nilai yang melampaui batas elastis banyak paduan intermetalik getas sehingga cenderung retak bila tidak diperkuat dengan komposit berpori atau pengikat logam ulet. Latihan: bandingkan risiko retak bahan dengan ΔV/V = 1,2% vs 0,15%.</p>
  <h4>Batas Cakupan</h4><p>Teori kelelahan fraktur Paris-law detail berada di ranah ilmu metalurgi dan Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urgensi penggunaan komposit Bab 10D untuk umur pakai nyata. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menguji performa bahan hanya selama 10 siklus laboratorium lalu mengklaim siap beroperasi 10 tahun (~10⁸ siklus).</p>
  </details>
  <details>
  <summary><h3>B. Target Umur Siklik Peralatan Pendingin Rumah Tangga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah total siklus magnetisasi–demagnetisasi selama masa pakai kulkas 10 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N_siklus = f × t_operasi untuk menilai standar uji ketahanan bahan.</p>
  <h4>Poin bahasan</h4><p>Frekuensi operasi AMR khas (0,5–4 Hz), faktor kerja (duty cycle ~30–50%), serta tuntutan stabilitas properti MCE tanpa degradasi melebihi 5–10%.</p>
  <h4>Definisi &amp; notasi</h4><p>N_siklus = f × t_tahun × (3,154 × 10⁷ s/tahun) × duty_cycle.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih frekuensi kerja target (mis. f = 2 Hz). 2) Kalikan dengan durasi 10 tahun dan faktor kerja (mis. 0,40). 3) Bandingkan angka N_siklus terhadap kemampuan uji rig laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada frekuensi 2 Hz dengan faktor kerja 40% selama 10 tahun, sebuah regenerator mengalami N_siklus = 2 × 10 × 3,154 × 10⁷ × 0,40 ≈ 2,52 × 10⁸ siklus (lebih dari 250 juta siklus!). Latihan: berapa siklus yang dialami selama 1 bulan pengujian dipercepat pada 4 Hz penuh (duty cycle 100%)?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan biaya pengujian dipercepat pabrik berada di luar lingkup akademis.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks rekayasa keras bagi pembahasan histeresis dan korosi Bab 12C–E. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan uji 1.000 siklus termal dengan kelayakan operasional peralatan komersial 10 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Korosi Elektrokimia dalam Fluida Pembawa Panas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi kimia antara logam aktif (Gd, La, Fe, Mn) dan fluida air, etilen/propilen glikol, atau oli silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi fluida dan inhibitor yang mencegah karat dan penyumbatan saluran mikro.</p>
  <h4>Poin bahasan</h4><p>Masalah korosi cepat pada besi/La/Gd dalam air biasa, pilihan inhibitor (mis. natrium silikat/borat/nitrit), penggunaan air terdeionisasi + aditif, atau pelapisan tipis inert.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan fluida berbasis air: kapasitas panas c_p ≈ 4.184 J·kg⁻¹·K⁻¹ (jauh lebih tinggi daripada oli silikon ~1.500 J·kg⁻¹·K⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan kapasitas panas dan viskositas fluida (air vs glikol vs oli). 2) Evaluasi potensi korosi galvanik antara bahan MCE dan wadah logam. 3) Tambahkan inhibitor korosi yang sesuai pH stabilitas material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun oli silikon hampir bebas korosi, kapasitas panasnya hanya ~36% dari air dan viskositasnya jauh lebih tinggi sehingga menaikkan rugi daya pompa; karena itu mayoritas sistem AMR tetap memakai campuran air-glikol berinhibitor. Latihan: mengapa pelapisan polimer pelindung tidak boleh terlalu tebal pada pelat regenerator?</p>
  <h4>Batas Cakupan</h4><p>Detail kimia elektrokimia kurva Tafel spesifik tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ilmu material dengan keandalan fluida kerja AMR (Bab 13). (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menguji regenerator berbasis besi/La(Fe,Si)₁₃ dengan air keran tanpa inhibitor korosi.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi Performa Magnetik dan Pergeseran T_C Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mekanisme penurunan |ΔS_M| seiring waktu akibat oksidasi, pelarutan fasa, atau kehilangan hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang protokol pemantauan degradasi dengan mengukur ulang kurva ΔT_ad dan T_C berkala.</p>
  <h4>Poin bahasan</h4><p>Efek penuaan hidrogen pada La(Fe,Si)₁₃H_y tak jenuh, oksidasi selektif di tepi butir, dan pembentukan fasa paramagnetik tak aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju degradasi d(ΔT_ad) / dN harus dijaga mendekati nol pada rentang 10⁷ siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai baseline T_C, |ΔS_M|, dan ΔT_ad pada siklus stabil awal. 2) Ulangi pengukuran pada N = 10³, 10⁴, 10⁵, 10⁶ siklus. 3) Plot tren penurunan kinerja untuk mengekstrapolasi umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehilangan sebagian kecil atom hidrogen interstisial dari La(Fe,Si)₁₃H_y akibat suhu berlebih dapat menggeser T_C turun puluhan kelvin—membuat lapisan regenerator keluar dari jendela suhu kerja desainnya. Latihan: mengapa penyimpanan sementara alat pendingin magnetik di gudang bersuhu 60 °C dapat memengaruhi bahan terhidridasi?</p>
  <h4>Batas Cakupan</h4><p>Metode pengujian umur dipercepat Arrhenius hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Menegaskan pentingnya strategi hidridasi jenuh + Mn pada Bab 7C. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap stabilitas fasa hanya bergantung pada pengujian di suhu ruang tanpa memperhitungkan paparan suhu penyimpanan ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Mitigasi: Struktur Berpori, Enkapsulasi, dan Pra-Kompresi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum solusi rekayasa terkini untuk memperpanjang umur mekanik dan kimia bahan GMCE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengusulkan kombinasi teknik mitigasi untuk suatu keluarga bahan FOPT tertentu.</p>
  <h4>Poin bahasan</h4><p>Penyangga pori (menampung ekspansi lokal tanpa meretakkan matriks), enkapsulasi polimer tipis tahan air, pengikatan logam ulet (Cu/Sn), dan perlakuan pra-siklus terkontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan desain: umur mekanik tinggi vs kehilangan daya pendinginan serendah mungkin (<15%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi mode kegagalan dominan bahan (retak volumetrik vs korosi vs desorpsi H). 2) Pilih metode mitigasi yang langsung menyasar mode tersebut. 3) Uji kembali rugi panas dan penurunan tekanan pasca-perlakuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: struktur regenerator cetak berpori yang diisi matriks tipis elastis memungkinkan setiap butir La(Fe,Si)₁₃ memuai dan menyusut secara independen tanpa meneruskan tegangan retak ke seluruh pelat. Latihan: padankan satu strategi mitigasi utama untuk masing-masing Gd₅Si₂Ge₂, La(Fe,Si)₁₃H_y, dan Ni-Mn-In.</p>
  <h4>Batas Cakupan</h4><p>Rincian paten formulasi pelapis komersial tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup kajian kelayakan bahan sebelum merancang perangkat regenerator aktif (Bab 13–14). (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pelapisan tebal anti-korosi tanpa mengecek lonjakan tahanan termal permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Siklus Termodinamika dan Active Magnetic Regenerator (AMR)</h2></summary>
<p><strong>Catatan:</strong> Membedah prinsip kerja regenerator magnetik aktif yang memungkinkan pendingin magnetik menembus batas ΔT_ad satu tahap.</p>
  <details>
  <summary><h3>A. Siklus Carnot, Ericsson, dan Brayton Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga siklus ideal magnetokalorik pada diagram suhu–entropi (T–S).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan keempat langkah siklus Brayton magnetik (2 adiabatik, 2 isomedan) dan menghitung kerja inputnya.</p>
  <h4>Poin bahasan</h4><p>Siklus Carnot magnetik (keterbatasan sempitnya ΔT_ad), siklus Ericsson (2 isotermal + 2 isomedan), dan siklus Brayton magnetik (paling dekat dengan kerja regenerator nyata).</p>
  <h4>Definisi &amp; notasi</h4><p>W_net = ∮ T dS = Q_H − Q_C; COP = Q_C / W_net.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar dua kurva S(T, 0) dan S(T, H) pada bidang T–S. 2) Hubungkan titik-titik operasi sesuai jenis siklus (isomedan vs isotermal vs adiabatik). 3) Evaluasi luas area tertutup sebagai kerja magnetisasi bersih per siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bahan dengan perubahan suhu adiabatik ΔT_ad = 4 K, siklus Carnot magnetik tunggal tidak mampu mendinginkan kulkas yang butuh rentang 20 K; inilah sebab utama siklus regeneratif wajib digunakan. Latihan: mengapa siklus Brayton magnetik lebih mudah diwujudkan secara fisik daripada Carnot pada alat berkecepatan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan analitik rugi ireversibilitas penuh siklus Ericsson tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Dasar konseptual langsung bagi cara kerja AMR pada Subbab 13B. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira pendingin magnetik hanya dapat bekerja dengan selisih suhu maksimal sebesar ΔT_ad bahan (mis. 4 K).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kerja Active Magnetic Regenerator (AMR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana matriks bahan MCE berperan ganda sebagai refrigeran sekaligus penukar panas regeneratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri keempat langkah siklus AMR (magnetisasi, tiup panas, demagnetisasi, tiup dingin).</p>
  <h4>Poin bahasan</h4><p>Gradien suhu tunak sepanjang panjang bed regenerator (dari T_C di ujung dingin ke T_H di ujung panas), peran fluida pembawa panas yang mengalir bolak-balik, dan amplifikasi rentang suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_span = T_H − T_C dapat mencapai 4× hingga 6× nilai ΔT_ad satu tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Magnetisasi bed secara adiabatik sehingga suhu seluruh bed naik +ΔT_ad. 2) Alirkan fluida dari ujung dingin ke panas (menyerap panas dan membuangnya di penukar panas panas). 3) Demagnetisasi bed sehingga suhu turun −ΔT_ad. 4) Alirkan fluida balik dari panas ke dingin (fluida menjadi lebih dingin dari T_C lalu menyerap beban dingin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: regenerator Gd yang ΔT_ad-nya hanya ~4,5 K pada 1,5 T mampu secara stabil menciptakan perbedaan suhu ujung-ke-ujung ΔT_span = 20–25 K dalam operasi tunak AMR. Latihan: apa yang terjadi jika fluida hanya mengalir satu arah terus-menerus (tidak bolak-balik)?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan detail katup solenoid atau pompa hidrolik putar.</p>
  <h4>Keterkaitan</h4><p>Konsep rekayasa paling krusial yang menjadikan pendinginan magnetik suhu ruang realistis. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyangka fluida selalu mengalir dalam satu arah melingkar seperti pada siklus kompresi uap konvensional.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Kunci AMR: Faktor Utilisasi (Utilization Factor)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio kapasitas termal fluida yang dipompa per tiupan terhadap kapasitas termal total bed padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor utilisasi Φ dan memilih rentang kerja optimalnya.</p>
  <h4>Poin bahasan</h4><p>Definisi Φ = (m_f c_pf) / (m_s c_ps), trade-off antara pendinginan daya tinggi (Φ besar) dan pencapaian rentang suhu besar (Φ kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ = (V_disp ρ_f c_pf) / (m_s c_ps); nilai optimal tipikal 0,4 ≤ Φ ≤ 1,2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kapasitas termal fluida yang melewati bed dalam satu tiupan (m_f c_pf). 2) Bagi dengan kapasitas termal padatan regenerator (m_s c_ps). 3) Sesuaikan kecepatan pompa untuk menjaga Φ di sekitar 0,5–0,8.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika massa padatan Gd dalam satu bed adalah m_s = 0,20 kg (c_ps ≈ 300 J·kg⁻¹·K⁻¹ ⇒ 60 J/K) dan fluida air yang ditiup per langkah adalah 0,010 kg (c_pf = 4184 J·kg⁻¹·K⁻¹ ⇒ 41,8 J/K), maka faktor utilisasi Φ = 41,8 / 60 ≈ 0,70—berada tepat pada kisaran kerja optimal! Latihan: apa akibatnya pada gradien suhu bed jika Φ dibuat terlalu besar (mis. Φ = 5)?</p>
  <h4>Batas Cakupan</h4><p>Optimasi numerik profil gelombang aliran fluida (sinusoidal vs persegi) berada di literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Parameter kontrol operasional utama yang dipakai bersama frekuensi f (Bab 10B). (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan laju alir fluida setinggi-tingginya dengan asumsi daya pendinginan akan selalu meningkat tanpa batas.</p>
  </details>
  <details>
  <summary><h3>D. Kehilangan Parasitik dalam AMR: Konduksi Aksial dan Rugi Arus Eddy</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber kerugian efisiensi yang menurunkan COP aktual AMR jauh di bawah COP teoritis Carnot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan empat rugi parasitik utama: konduksi aksial, panas mati (dead volume), arus eddy, dan gesekan pompa.</p>
  <h4>Poin bahasan</h4><p>Konduksi panas bocor balik dari T_H ke T_C sepanjang padatan, volume fluida tak aktif (dead volume) di ujung bed, pemanasan Joule arus eddy saat dB/dt besar, dan pressure drop.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_loss,kond = k_eff A (T_H − T_C) / L_bed; P_eddy ∝ (dB/dt)² t² / ρ_el.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kebocoran panas konduksi sepanjang panjang bed L_bed. 2) Tekan arus eddy dengan melaminasi pelat tipis atau memakai serbuk berisolasi listrik. 3) Minimalkan volume mati pipa antara bed dan penukar panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila pelat logam regenerator yang memiliki resistivitas rendah digunakan pada frekuensi tinggi tanpa laminasi tipis, pemanasan arus eddy P_eddy dapat secara diam-diam mengonsumsi separuh daya pendinginan bersih! Latihan: mengapa meningkatkan panjang bed L_bed menurunkan konduksi aksial tetapi menaikkan penurunan tekanan fluida?</p>
  <h4>Batas Cakupan</h4><p>Persamaan penuh Navier–Stokes dan pemodelan numerik 2D AMR tidak ditampilkan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik jarak antara COP aktual prototipe dengan batas ideal Bab 1D. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kerugian pada pendingin magnetik semata berasal dari histeresis bahan magnetokalorik.</p>
  </details>
  <details>
  <summary><h3>E. Penukar Panas Panas/Dingin (CHEX dan HHEX) dan Integrasi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran kedua penukar panas ujung untuk mengarahkan daya pendinginan ke ruang kabin dan membuang panas ke udara luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rugi selisih suhu ΔT_hx pada kedua ujung yang memperlebar beban kerja regenerator.</p>
  <h4>Poin bahasan</h4><p>T_span,bed = (T_amb + ΔT_HHEX) − (T_cab − ΔT_CHEX), efisiensi pompa dan katup sinkronisasi magnet.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan ΔT_span,bed sebesar +4 K akibat penukar panas buruk dapat memangkas kapasitas pendinginan Q_cool hingga 20–30%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan suhu udara luar T_amb dan suhu kabin T_cab. 2) Tambahkan rugi beda suhu kedua penukar panas untuk memperoleh T_span,bed sesungguhnya. 3) Optimalkan ukuran permukaan pipa dan kipas eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menjaga kabin kulkas di 5 °C pada lingkungan 25 °C (ΔT = 20 K), jika HHEX dan CHEX masing-masing memiliki rugi beda suhu 2,5 K, maka regenerator AMR sebenarnya harus bekerja pada ΔT_span,bed = 25 K! Latihan: mengapa memisahkan aliran fluida dingin dan panas dengan katup presisi sangat menentukan efisiensi?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan desain sirip aluminium penukar panas standar merujuk teknik termal Bidang 02.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan fisika inti regenerator ke bentuk prototipe sistem utuh pada Bab 14. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kinerja pendingin magnetik dengan asumsi ΔT_span,bed sama persis dengan selisih suhu kabin terhadap suhu ruangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sumber Medan Magnet Permanen dan Geometri Susunan Halbach</h2></summary>
<p><strong>Catatan:</strong> Mengkaji cara membangkitkan medan magnet ~1–2 T secara kompak dan efisien energi tanpa kumparan superkonduktor.</p>
  <details>
  <summary><h3>A. Kebutuhan Magnet Permanen NdFeB dan Sifat Remanensi</h3></summary>
  <p><strong>Catatan:</strong> Menilai mengapa magnet permanen berbasis Nd₂Fe₁₄B menjadi pilihan standar untuk pendingin magnetik suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan parameter B_r, H_c, dan produk energi maksimum (BH)_max dalam konteks desain magnet pendingin.</p>
  <h4>Poin bahasan</h4><p>Sifat NdFeB ((BH)_max hingga ~400 kJ/m³, B_r ≈ 1,3–1,4 T), keterbatasan suhu kerja (grade N/M/H), serta mengapa elektromagnet tembaga standar tidak efisien secara daya.</p>
  <h4>Definisi &amp; notasi</h4><p>(BH)_max = kepadatan energi magnetik maksimum yang dapat disimpan per satuan volume magnet.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan target medan celah udara B_gap (mis. 1,4 T) dan volume celah V_gap. 2) Estimasi volume magnet minimum dari relasi konservasi energi V_mag ∝ B_gap² V_gap / (μ₀ (BH)_max). 3) Pilih grade NdFeB tahan suhu kerja >60 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menghindari pemanasan rugi daya Joule I²R yang terus-menerus pada kumparan tembaga biasa (yang langsung merusak COP), hampir seluruh perangkat pendingin magnetik rumah tangga menggunakan susunan magnet permanen bergerak yang hanya memerlukan kerja mekanik untuk merotasi atau menggeser medan. Latihan: mengapa magnet superkonduktor (5–7 T) hanya cocok untuk demonstrasi riset dan bukan kulkas dapur?</p>
  <h4>Batas Cakupan</h4><p>Teori anisotropi magnetokristalin Nd₂Fe₁₄B tidak diturunkan ulang (lihat Buku 32).</p>
  <h4>Keterkaitan</h4><p>Menentukan batasan praktis kuat medan ΔB ≤ 1,5–2 T yang memandu seleksi bahan pada Bab 5–9. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan magnet 5 T dari hasil riset VSM selalu dapat direproduksi dengan mudah oleh magnet permanen dapur.</p>
  </details>
  <details>
  <summary><h3>B. Susunan Silinder Halbach: Medan Kuat di Dalam, Nol di Luar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis geometri susunan Halbach yang memfokuskan fluks magnetik di rongga pusat sekaligus meminimalkan kebocoran luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan medan dalam rongga silinder Halbach ideal dari rasio jari-jari r_out / r_in.</p>
  <h4>Poin bahasan</h4><p>Konsep rotasi arah magnetisasi kontinu θ_M = 2θ (dipole Halbach), peningkatan medan melewati B_r melalui rumus logaritmik, serta sifat self-shielding alami.</p>
  <h4>Definisi &amp; notasi</h4><p>B_in = B_r ln(r_out / r_in) (silinder Halbach ideal panjang tak berhingga).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan jari-jari dalam r_in (ukuran bed regenerator) dan target B_in. 2) Selesaikan rasio r_out / r_in = exp(B_in / B_r). 3) Hitung kebutuhan massa magnet per satuan panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan magnet NdFeB dengan B_r = 1,35 T untuk menghasilkan medan dalam B_in = 1,5 T, diperoleh rasio jari-jari ideal r_out / r_in = exp(1,5 / 1,35) ≈ 3,04! Artinya bila rongga dalam berjari-jari 2 cm, jari-jari luar magnetnya sekitar 6 cm. Latihan: hitung rasio r_out / r_in jika target medan dinaikkan menjadi 2,0 T (catatan: volume magnet naik sangat drastis!).</p>
  <h4>Batas Cakupan</h4><p>Koreksi efek ujung berhingga (finite-length 3D) diselesaikan lewat simulasi elemen hingga (FEM).</p>
  <h4>Keterkaitan</h4><p>Menjadi arsitektur magnet paling populer dalam desain prototipe pendingin magnetik rotari. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira kuat medan celah magnet permanen tidak pernah dapat melampaui nilai remanensi B_r magnet penyusunnya.</p>
  </details>
  <details>
  <summary><h3>C. Desain Konsentris Halbach Berputar (Variasi Medan Kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme dua silinder Halbach konsentris berputar berlawanan untuk menyalakan dan mematikan medan secara mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung superposisi vektor medan dalam rongga saat sudut relatif kedua silinder Δα berubah dari 0° ke 180°.</p>
  <h4>Poin bahasan</h4><p>Geometri Nested Halbach Cylinders (dipopulerkan DTU Risø), medan maksimum saat sejajar (Δα = 0°), medan nol saat berlawanan (Δα = 180°), dan torsi pemulih magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>B_tot(Δα) = √(B_1² + B_2² + 2 B_1 B_2 cos Δα); bila B_1 = B_2 = B_0 maka B_tot = 2 B_0 cos(Δα/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur B_1 ≈ B_2 untuk memastikan medan minimum tepat mendekati nol. 2) Hitung amplitudo puncak B_max = 2 B_0. 3) Analisis bahwa kerja rotasi dapat dikembalikan secara elastis/simetris antar regenerator multipasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua silinder Halbach konsentris masing-masing menghasilkan 0,75 T akan menghasilkan medan maksimum 1,50 T saat Δα = 0° dan membatalkan diri tepat ke 0,00 T saat Δα = 180°—tanpa menggeser regenerator yang berat! Latihan: hitung kuat medan saat sudut relatif Δα = 90°.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan gaya magnetik eksak per segmen trapesium dilakukan dengan perangkat lunak FEM.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi mekanika magnet dan kebutuhan siklus AMR berkesinambungan (Bab 13). (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa torsi magnetik saat memutar silinder dapat seimbang kembali bila dua set regenerator dirancang berlawanan fasa.</p>
  </details>
  <details>
  <summary><h3>D. Minimasi Gaya/Torsi Magnetik dan Pemulihan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa gaya tarik besar saat bahan feromagnetik masuk/keluar medan wajib diseimbangkan agar motor penggerak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip keseimbangan magnetik dua-bed (push–pull) untuk mengurangi daya motor.</p>
  <h4>Poin bahasan</h4><p>Gaya tarik Kelvin F = μ₀ ∫ (M · ∇) H dV, lonjakan torsi saat bed feromagnetik melewati gradien tepi magnet, serta teknik penyetelan fasa 180° antar bed kembar.</p>
  <h4>Definisi &amp; notasi</h4><p>W_tarik_net ≈ W_histeresis + W_kalorik (hampir seluruh energi kerja tarik kembali saat bed lain ditarik masuk secara simultan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi daerah gradien medan ∇H tertinggi pada tepi magnet. 2) Pasangkan dua bed identik pada fasa berlawanan sehingga saat bed A keluar medan, bed B masuk medan. 3) Ukur sisa torsi bersih yang hanya berasal dari efek magnetokalorik dan gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa desain simetris push–pull, motor harus menyediakan torsi puncak puluhan newton-meter untuk menarik bed Gd keluar dari celah 1,5 T; dengan keseimbangan fasa multipasang (seperti roda 8–12 bed), torsi bersih menyusut lebih dari 80%. Latihan: mengapa keberadaan rugi histeresis bahan tetap tidak dapat dipulihkan oleh keseimbangan mekanik?</p>
  <h4>Batas Cakupan</h4><p>Rincian desain gearbox dan bantalan mekanik tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Menentukan ukuran motor penggerak dan konsumsi daya nyata pada COP_bersih Bab 10E. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira motor listrik kecil hanya perlu menggerakkan berat massa bed tanpa melawan gaya tarik gradien magnet.</p>
  </details>
  <details>
  <summary><h3>E. Kendala Ekonomi dan Keberlanjutan Magnet Tanah Jarang</h3></summary>
  <p><strong>Catatan:</strong> Menilai proporsi biaya terbesar dalam prototipe pendingin magnetik yang ternyata sering terletak pada massa magnet NdFeB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter kinerja pemanfaatan magnet Λ_cool (daya pendinginan per kilogram magnet).</p>
  <h4>Poin bahasan</h4><p>Trade-off antara volume magnet besar (medan kuat, biaya mahal) vs volume magnet kecil (daya pendingin lebih rendah), serta urgensi menaikkan efisiensi kopling medan–bahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Λ_cool = Q_cool / m_magnet (W/kg_NdFeB); atau indeks M* = Q_cool / (V_mag B_peak²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio volume celah aktif terhadap volume total magnet (fill factor magnet). 2) Evaluasi daya pendinginan per kg magnet NdFeB. 3) Optimalkan panjang dan lebar celah untuk menaikkan Q_cool tanpa menambah massa magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam banyak prototipe kulkas magnetik awal, massa magnet NdFeB mencapai 3–10 kg dan menyumbang lebih dari separuh biaya material total perangkat—membuat optimasi rasio daya per kg magnet sama pentingnya dengan optimasi bahan MCE itu sendiri. Latihan: sebutkan dua cara mengurangi massa magnet tanpa menurunkan daya pendinginan secara drastis.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi harga pasar Nd dan Dy berada di luar cakupan fisika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis komparatif komersialisasi pada Bab 16. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar celah udara magnet secara sembarangan untuk mempermudah perakitan sehingga melipatgandakan massa magnet NdFeB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Arsitektur Prototipe Pendingin Magnetik dan Analisis Kinerja</h2></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan desain perangkat pendingin magnetik (bolak-balik vs rotari) dan membahas metrik evaluasi performa eksperimental.</p>
  <details>
  <summary><h3>A. Desain Resiprokasi (Linear) vs Desain Rotari Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua keluarga mekanisme penggerak utama dalam sejarah prototipe pendingin magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kelebihan dan kekurangan gerak linier bolak-balik dibanding gerak putar kontinu.</p>
  <h4>Poin bahasan</h4><p>Prototipe awal linier (gerak mudah dikendalikan, cocok untuk riset laboratorium) vs prototipe rotari modern (frekuensi tinggi, aliran kontinu, torsi seimbang, dimensi kompak).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju produksi daya pendinginan Q_cool ∝ f × m_MCE × ΔT_ad.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan frekuensi maksimum praktis (linier ≤1 Hz vs rotari 2–5 Hz). 2) Evaluasi getaran mekanik dan kebisingan. 3) Tentukan desain yang lebih tepat untuk target ruang terbatas seperti kulkas rumah tangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transisi desain dari mesin resiprokasi linear berkecepatan rendah menuju mesin rotari multi-bed berkecepatan 2–4 Hz merupakan salah satu lonjakan utama yang menaikkan kepadatan daya pendinginan menuju angka ratusan watt. Latihan: sebutkan satu keunggulan prototipe linear ketika digunakan untuk menguji sampel bahan MCE baru dalam jumlah sedikit.</p>
  <h4>Batas Cakupan</h4><p>Detail gambar teknik CAD dan toleransi permesinan berada pada ranah Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep medan Halbach rotari Bab 14C ke level sistem lengkap. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan sistem linear bolak-balik satu bed dapat bersaing dalam kekompakan dan kesenyapan melawan desain rotari seimbang.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Beban Pendinginan: Q_cool vs ΔT_span</h3></summary>
  <p><strong>Catatan:</strong> Memetakan karakteristik standar kinerja perangkat pendingin magnetik yang mirip dengan kurva kinerja mesin pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca titik beban nol (ΔT_span,max), titik daya maksimum (Q_cool,max), dan titik kerja nominal.</p>
  <h4>Poin bahasan</h4><p>Hubungan hampir linier menurun antara Q_cool dan ΔT_span, zona operasi optimum COP, serta pentingnya melaporkan Q_cool, ΔT_span, B_peak, f, dan m_MCE secara bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_cool(ΔT_span) ≈ Q_cool,max × (1 − ΔT_span / ΔT_span,max).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Rekam daya pemanas listrik pada ujung dingin pada berbagai suhu tunak ΔT_span. 2) Ekstrapolasi ke Q_cool = 0 untuk menemukan ΔT_span,max. 3) Cari titik operasi tempat COP = Q_cool / W_tot mencapai puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah prototipe yang memiliki ΔT_span,max = 24 K dan Q_cool,max = 120 W (pada ΔT_span = 0) akan memberikan daya pendinginan sekitar 60 W saat beroperasi pada selisih suhu nominal 12 K. Latihan: mengapa sangat menyesatkan jika seseorang melaporkan Q_cool,max tanpa menyebutkan nilai ΔT_span-nya?</p>
  <h4>Batas Cakupan</h4><p>Model non-linier saat bahan FOPT keluar dari jendela transisi hanya dijelaskan secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Tolok ukur baku pelaporan hasil eksperimen seluruh prototipe. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah perangkat sanggup mencapai Q_cool,max dan ΔT_span,max pada saat yang bersamaan.</p>
  </details>
  <details>
  <summary><h3>C. Kinerja Prototipe Bersejarah dan Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengulas tonggak angka kinerja dari prototipe Astronautics/Ames Lab (1997) hingga demonstrator kulkas anggur/display komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan evolusi ukuran magnet, jenis bahan (Gd vs LaFeSi), daya pendinginan, dan rentang suhu.</p>
  <h4>Poin bahasan</h4><p>Demonstrator superkonduktor awal (5 T, ratusan watt), prototipe magnet permanen Gd (1,5 T), dan generasi baru berbasis La(Fe,Mn,Si)₁₃H_y serta MnFe(P,Si) berlapis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kinerja prototipe magnet permanen terkini: ΔT_span ~ 15–30 K, Q_cool ~ 50–300 W (atau lebih pada unit komersial multi-modul).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan massa bahan aktif dan kuat medan antar generasi. 2) Evaluasi pergeseran dari magnet superkonduktor ke magnet permanen NdFeB. 3) Catat transisi dari Gd tunggal ke multi-lapisan LaFeSi/MnFePSi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: demonstrasi prototipe Ames Lab/Astronautics tahun 1997 membuktikan secara meyakinkan bahwa pendinginan magnetik dapat menghasilkan ratusan watt secara berkelanjutan, namun lompatan sebenarnya untuk aplikasi rumah tangga terjadi ketika medan magnet berhasil diturunkan ke level magnet permanen ~1,5 T. Latihan: hitung rasio efisiensi W/kg_bahan pada prototipe 150 W yang menggunakan 1,5 kg Gd.</p>
  <h4>Batas Cakupan</h4><p>Daftar komprehensif semua paten dan prototipe industri setelah 2024 hanya diringkas representatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti empiris bahwa teori Bab 1–14 bekerja nyata di luar laboratorium fisika dasar. (Sumber: [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pendingin magnetik gagal karena prototipe awal 1997 masih membutuhkan helium cair untuk magnet superkonduktor.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Rugi Daya Total dan Perhitungan COP Sistem Nyata</h3></summary>
  <p><strong>Catatan:</strong> Merinci neraca daya listrik total yang masuk ke perangkat: motor penggerak, pompa fluida, kipas penukar panas, dan kendali elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kontributor rugi energi terbesar guna meningkatkan COP sistem.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi W_total = W_motor + W_pompa + W_kipas + W_kontrol, efisiensi motor DC brushless, dan perbandingan COP sistem total vs COP regenerator internal.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_sys = Q_cool / (W_motor + W_pompa + W_kipas + W_kontrol).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur daya listrik masukan tiap komponen secara terpisah dengan power meter. 2) Hitung fraksi rugi tiap subsistem terhadap total daya masukan. 3) Fokuskan optimasi pada komponen dengan porsi rugi terbesar (sering kali pompa dan kipas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun efisiensi siklus termodinamika bed regenerator internal mencapai ~50% Carnot (COP_int ≈ 6,0), rugi daya pompa, kipas, dan gesekan bantalan dapat menurunkan COP_sys sistem nyata menjadi ~2,0–3,0. Latihan: hitung COP_sys jika Q_cool = 100 W, W_motor = 25 W, W_pompa = 12 W, dan W_kipas = 8 W.</p>
  <h4>Batas Cakupan</h4><p>Optimasi rangkaian driver elektronika daya motor BLDC berada di ranah Teknik Elektro (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali target COP teoretis Bab 1D dengan kenyataan pengukuran eksperimental. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan COP_int hanya berdasarkan kerja magnetik (W_mag) tanpa menghitung daya listrik pompa dan kipas.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi Pengujian dan Tantangan Skala-Up Modular</h3></summary>
  <p><strong>Catatan:</strong> Membahas perlunya standar uji serupa ISO kulkas konvensional agar perbandingan antar pengembang dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan arsitektur modular untuk meningkatkan daya dari ratusan watt ke kilowatt.</p>
  <h4>Poin bahasan</h4><p>Pengujian standar suhu ambien 25 °C/32 °C, skalasi modular paralel (bebas menambah ukuran satu magnet raksasa), dan keamanan isolasi medan bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala modular: N unit 100 W menghasilkan 100 N W dengan desain cetakan magnet dan regenerator identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan kondisi uji baku (suhu ambien, kelembapan, suhu kabin, kebocoran insulasi). 2) Bandingkan efisiensi biaya satu modul besar vs beberapa modul paralel standar. 3) Verifikasi batas keamanan paparan medan magnet bocor di permukaan luar bodi alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk aplikasi pendingin gedung atau data center berdaya beberapa kilowatt, menyusun modul-modul 500 W secara paralel lebih ekonomis secara manufaktur daripada membuat satu silinder Halbach raksasa berdiameter meter. Latihan: mengapa kebocoran medan magnet luar harus dibatasi sangat ketat pada perangkat yang diletakkan di ruang publik?</p>
  <h4>Batas Cakupan</h4><p>Rincian kode keamanan ICNIRP paparan medan statis penuh tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain prototipe ke pembahasan jalan komersialisasi Bab 16. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menguji performa perangkat tanpa mengisolasi ruang uji sehingga kebocoran panas sekitar mendistorsi nilai Q_cool.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesiapan Komersial, Dampak Lingkungan, dan Keekonomian</h2></summary>
<p><strong>Catatan:</strong> Menganalisis posisi teknologi pendingin magnetik terhadap regulasi gas rumah kaca global (Amandemen Kigali), rantai pasok, dan kelayakan manufaktur.</p>
  <details>
  <summary><h3>A. Regulasi Gas F dan Amandemen Kigali sebagai Pendorong Teknologi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penghapusan bertahap refrigeran HFC berpotensi pemanasan global tinggi dengan peluang pasar refrigerasi padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan nol GWP langsung dari refrigeran magnetokalorik padat.</p>
  <h4>Poin bahasan</h4><p>Pergeseran historis CFC → HCFC → HFC → HFO/CO₂/HC, ancaman emisi langsung kebocoran refrigeran gas, dan keunggulan struktural pendingin magnetokalorik yang memakai air sebagai fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Equivalent Warming Impact (TEWI) = Emisi langsung (kebocoran refrigeran × GWP) + Emisi tidak langsung (konsumsi listrik × faktor emisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan komponen emisi langsung: pendingin magnetokalorik = 0 kg CO₂e. 2) Evaluasi komponen emisi tidak langsung melalui COP sistem selama 10–15 tahun operasi. 3) Simpulkan kapan pendingin magnetik memiliki jejak karbon total lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung TEWI 10 tahun ilustratif (faktor emisi listrik 0,50 kg CO₂/kWh): unit uap dengan muatan 0,15 kg refrigeran R-134a (GWP = 1.430), kebocoran 5%/tahun, dan konsumsi 300 kWh/tahun menghasilkan emisi langsung 0,15 × 1.430 × 0,05 × 10 = 107,25 kg CO₂ ditambah emisi tidak langsung 1.500 kg CO₂ (total 1.607,25 kg CO₂). Unit magnetokalorik (emisi langsung = 0) dengan konsumsi 15% lebih hemat (255 kWh/tahun) menghasilkan total 1.275,00 kg CO₂—penghematan 332,25 kg CO₂ (20,7%). Latihan: mengapa pendingin magnetik ber-COP sangat rendah justru bisa memiliki TEWI lebih buruk dibanding kulkas uap efisien?</p>
  <h4>Batas Cakupan</h4><p>Rincian hukum kuota impor/ekspor HFC tiap negara berada di ranah kebijakan publik/lingkungan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi motivasi ekologis Bab 1D dengan metrik karbon kuantitatif. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mengira nol GWP fluida otomatis menjamin dampak iklim nol tanpa memperhitungkan sumber listrik pengoperasiannya.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Rantai Pasok: Unsur Kritis (Nd, Dy, Gd, Ge) vs Berlimpah</h3></summary>
  <p><strong>Catatan:</strong> Menilai risiko kelangkaan dan volatilitas harga elemen logam penyusun refrigeran maupun magnet permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerentanan rantai pasok bahan berbasis Gd/Ge terhadap bahan berbasis Fe/Mn/Si.</p>
  <h4>Poin bahasan</h4><p>Risiko pasokan tanah jarang berat (Gd, Dy), biaya tinggi germanium (Ge), keunggulan melimpahnya besi (Fe), mangan (Mn), silikon (Si), dan fosfor (P), serta potensi daur ulang magnet NdFeB.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keberlanjutan pasokan tinggi dicapai saat kedua komponen (MCE dan magnet) meminimalkan kandungan tanah jarang berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Inventarisasi seluruh elemen kimia dalam bahan MCE dan magnet permanen. 2) Tandai elemen kritis berisiko pasokan tinggi. 3) Bandingkan strategi substitusi (Gd → LaFeSi atau MnFePSi) dan efisiensi massa magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk perakitan silinder Halbach ilustratif bermassa magnet NdFeB 4,0 kg yang mengandung 28% massa Nd (1,12 kg) dan 2% massa Dy (0,08 kg), mengganti bahan aktif MCE dari 1,0 kg Gd₅Si₂Ge₂ ke 1,0 kg MnFePSi menghilangkan 100% ketergantungan Gd dan Ge pada bed, tetapi masih menyisakan 1,20 kg unsur tanah jarang pada stator magnet permanen. Latihan: mengapa penggantian Gd₅Si₂Ge₂ oleh La(Fe,Si)₁₃ mengurangi risiko biaya dua kali lipat (mengganti Gd sekaligus Ge)?</p>
  <h4>Batas Cakupan</h4><p>Data angka produksi tambang per tahun berubah dinamis sehingga diulas secara tren struktural.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi ekonomi magnet Bab 14E ke rantai pasok utuh. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira 'refrigeran bebas tanah jarang' berarti seluruh mesin pendingin magnetik bebas dari unsur tanah jarang.</p>
  </details>
  <details>
  <summary><h3>C. Manufaktur Skala Massal: Melt Spinning, Atomisasi, dan Sintering</h3></summary>
  <p><strong>Catatan:</strong> Meninjau metode produksi industri yang sanggup memproduksi ribuan ton serbuk/pelat magnetokalorik secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan melt spinning dan atomisasi gas untuk keseragaman T_C.</p>
  <h4>Poin bahasan</h4><p>Tuntutan toleransi T_C ±0,5 K pada produksi massal, bahaya pemisahan fasa α-Fe saat skala besar, serta kecepatan produksi pita tipis kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode industri utama: melt spinning (pendinginan cepat ~10⁶ K/s), gas atomization (serbuk bulat), dan powder metallurgy.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi keseragaman komposisi antar batch produksi. 2) Periksa waktu dan konsumsi energi tahap anil homogenisasi. 3) Ukur kemudahan pencetakan ke bentuk akhir pelat atau kisi berpori.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika satu jalur produksi melt spinning ilustratif bekerja pada laju keluaran 5 kg/jam selama 16 jam/hari dan 250 hari kerja/tahun, kapasitas tahunannya mencapai 5 × 16 × 250 = 20.000 kg (20 ton) pita per tahun—cukup untuk 20.000 unit pendingin bermuatan 1,0 kg bed per unit. Latihan: sebutkan satu tantangan teknis saat mengendalikan kadar hidrogen seragam pada tonase besar La(Fe,Si)₁₃H_y.</p>
  <h4>Batas Cakupan</h4><p>Analisis depresiasi mesin pabrik dan modal investasi (CAPEX) tidak menjadi cakupan buku fisika.</p>
  <h4>Keterkaitan</h4><p>Menjembatani skala gram laboratorium (Bab 7D & 11) ke skala ton industri. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan resep peleburan busur 5 gram di laboratorium dapat langsung diperbesar ke skala ton tanpa perubahan kinetika pendinginan.</p>
  </details>
  <details>
  <summary><h3>D. Ceruk Pasar Awal (Niche Markets) Sebelum Pasar Massal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan segmen aplikasi awal yang paling mampu menyerap biaya awal lebih tinggi dari sistem pendingin magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tiga nilai jual unik non-harga: kesenyapan, keandalan tanpa getaran, dan ketiadaan gas bertekanan.</p>
  <h4>Poin bahasan</h4><p>Lemari anggur premium bebas getaran, penyimpanan vaksin/medis sunyi, pendingin instrumen presisi/laboratorium, dan pendingin khusus kendaraan listrik/penerbangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva adopsi: ceruk premium (volume kecil, toleransi harga tinggi) → komersial ritel → rumah tangga massal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi aplikasi yang dirugikan oleh getaran dan kebisingan kompresor piston. 2) Evaluasi kesiapan ukuran daya (50–300 W). 3) Nilai keunggulan operasi rendah perawatan dan keamanan bebas kebocoran gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ilustratif pendingin anggur bervolume ruang 150 L yang membutuhkan daya pendinginan kontinu Q̇_c = 45 W di T_c = 12 °C (285,15 K) pada lingkungan T_h = 25 °C (298,15 K), rentang ΔT = 13 K memberi COP_Carnot = 285,15 / 13 = 21,93. Jika perangkat magnetokalorik bekerja pada 25% efisiensi Carnot (COP = 5,48), daya listrik input idealnya hanya 45 / 5,48 ≈ 8,21 W. Latihan: mengapa pendingin kendaraan listrik juga melirik potensi pendinginan bebas refrigeran gas?</p>
  <h4>Batas Cakupan</h4><p>Proyeksi pangsa pasar finansial dan strategi pemasaran berada di luar cakupan ilmiah.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks realistis mengenai tahapan adopsi teknologi pasca-riset. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teknologi magnetokalorik gagal jika belum langsung menyaingi harga kulkas dapur termurah di tahun pertama.</p>
  </details>
  <details>
  <summary><h3>E. Daur Ulang Akhir Masa Pakai (End-of-Life Recycling)</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur pemulihan logam bernilai tinggi dari unit pendingin magnetik bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan arsitektur modular yang memudahkan pembongkaran magnet NdFeB dan paduan MCE.</p>
  <h4>Poin bahasan</h4><p>Nilai ekonomi daur ulang NdFeB (jauh lebih tinggi daripada daur ulang kompresor baja/tembaga biasa), pemisahan perekat polimer/logam, serta kontribusi terhadap ekonomi sirkular.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain for disassembly (DfD): baut mekanik modular > lem epoksi permanen untuk memudahkan daur ulang magnet.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan rakitan magnet permanen tanpa merusak magnetisasi/struktur blok. 2) Pisahkan bed regenerator MCE untuk dilebur ulang atau dipulihkan unsurnya. 3) Kurangi limbah elektronik beracun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika satu unit bekas memiliki 4,0 kg stator NdFeB dengan tingkat pemulihan daur ulang 85%, maka massa magnet yang dapat digunakan kembali adalah 3,40 kg per unit; pada produksi ulang 10.000 unit, hal ini menghemat 34,0 ton pasokan NdFeB primer. Latihan: bagaimana cara menghindari penurunan kualitas akibat oksidasi saat mendaur ulang serbuk MCE bekas?</p>
  <h4>Batas Cakupan</h4><p>Rincian proses hidrometalurgi pemisahan tanah jarang dibahas di cabang Kimia/Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian keberlanjutan lingkungan Bab 16. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Merancang enkapsulasi epoksi permanen pada seluruh modul magnet sehingga membuat proses daur ulang tidak ekonomis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Arah Riset Lanjutan: Multikalorik, Data Sains, dan Material Baru</h2></summary>
<p><strong>Catatan:</strong> Menjelajahi garis depan riset masa depan di luar material GMCE konvensional: hibrida multikalorik, machine learning, dan transisi energi rendah.</p>
  <details>
  <summary><h3>A. Efek Multikalorik: Sinergi Medan Magnet, Tekanan, dan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memahami konsep penggabungan dua atau lebih stimulus luar (H, σ, E) untuk mengatasi batas histeresis dan medan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa stimulus mekanik atau listrik dapat mengurangi kebutuhan medan magnet permanen.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi efek kalorik: magnetokalorik (ΔH), barokalorik (Δp), elastokalorik (Δσ), elektrokalorik (ΔE), serta siklus multikalorik gabungan.</p>
  <h4>Definisi &amp; notasi</h4><p>dS_tot(T, H, σ) = (∂S/∂T)dT + (∂S/∂H)dH + (∂S/∂σ)dσ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi material yang peka terhadap dua stimulus sekaligus (mis. Heusler Ni-Mn atau LaFeSi). 2) Gunakan tekanan kecil untuk memicu transisi atau mengunci fase agar histeresis lenyap. 3) Hitung penurunan medan magnet puncak yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secara ilustratif pada sistem multikalorik magnetoelastis, jika perubahan medan magnet Δ(μ₀H) = 0,8 T menggeser suhu transisi sebesar +3,2 K (sensitivitas 4,0 K/T) dan tambahan tegangan uniaksial Δσ = 50 MPa menggeser −2,0 K (sensitivitas −0,04 K/MPa), maka kombinasi terkoordinasi keduanya menghasilkan total pergeseran efektif ΔT_trans = 5,2 K tanpa menaikkan medan ke 1,3 T. Latihan: sebutkan satu tantangan desain mekanik tambahan pada perangkat multikalorik dibanding magnetokalorik murni.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam elektrokalorik polimer ferroelektrik (PVDF) tidak masuk dalam cakupan buku magnetisme ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep multikalorik Bab 7E dan Bab 8E ke kerangka umum. (Sumber: [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira efek multikalorik berarti menjumlahkan secara naif ΔT_ad masing-masing efek tanpa memperhitungkan kopling silang termodinamikanya.</p>
  </details>
  <details>
  <summary><h3>B. Penemuan Material Berbasis Data dan Machine Learning</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cara algoritma pembelajaran mesin dan basis data DFT mempercepat penyaringan ribuan kandidat paduan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur kerja penemuan material: fitur kimia → model prediksi → verifikasi DFT → sintesis eksperimen.</p>
  <h4>Poin bahasan</h4><p>Basis data material terbuka (Materials Project, dll.), pemetaan fitur (massa atom, jari-jari kovalen, elektron valensi e/a, momen magnetik), serta prediksi T_C dan ΔS_M.</p>
  <h4>Definisi &amp; notasi</h4><p>Target penyaringan ganda: T_C ∈ [270, 320] K, ΔS_M tinggi, histeresis rendah, dan bebas elemen kritis/toksik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kumpulkan data eksperimen terverifikasi untuk melatih model regresi/klasifikasi. 2) Pilih deskriptor fisis yang relevan (rasio e/a, beda elektronegativitas, volume per atom). 3) Validasi prediksi teratas lewat perhitungan ab initio dan eksperimen laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam alur penyaringan ilustratif atas 25.000 kandidat paduan, filter stabilitas fase termodinamika (ΔH_hull ≤ 50 meV/atom) menyisakan 2.500 kandidat (10%), diikuti model ML dengan presisi target T_C = 285–310 K yang menyisakan 125 kandidat (0,5%), lalu validasi DFT akhir memilih 15 kandidat untuk sintesis—pengurangan beban eksperimen sebesar 1.667×. Latihan: mengapa kualitas dan konsistensi data latih (terutama protokol pengukuran MCE bebas artefak) menentukan keberhasilan model ML?</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode Python algoritma machine learning berada pada ranah Ilmu Komputer (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas karakterisasi eksperimen (Bab 11D) dengan metode komputasi modern. (Sumber: [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai prediksi |ΔS_M| dari model machine learning secara mentah tanpa memverifikasi kestabilan termodinamika fasa kristalnya.</p>
  </details>
  <details>
  <summary><h3>C. Desain Generasi Baru Bebas Histeresis di Dekat Titik Trikritis</h3></summary>
  <p><strong>Catatan:</strong> Membahas strategi teoritis menyetel material tepat di perbatasan orde pertama dan orde kedua untuk meraih puncak tinggi tanpa rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan termodinamika operasi di sekitar titik trikritis (η = 1 pada Bean–Rodbell).</p>
  <h4>Poin bahasan</h4><p>Sifat khas titik trikritis: diskontinuitas ΔM mengecil mendekati nol sementara kemiringan |(∂M/∂T)_H| menjadi sangat curam, sehingga |ΔS_M| tetap besar dengan histeresis nyaris hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik trikritis: koefisien Landau b = 0, c > 0 (atau parameter Bean–Rodbell η = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kendalikan komposisi paduan (mis. rasio Fe/Mn atau Si/Ge) untuk mendekati perubahan tanda kemiringan plot Arrott. 2) Ukur lebar histeresis termal hingga turun di bawah 0,5 K. 3) Verifikasi ketajaman puncak ΔS_M dan ΔT_ad.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secara ilustratif saat komposisi paduan digeser mendekati titik trikritis, lebar histeresis termal turun dari ΔT_hys = 8,0 K menjadi 1,2 K (penurunan 85%), sementara perubahan suhu adiabatik ΔT_ad berkurang moderat dari 4,2 K menjadi 3,6 K—sehingga rasio manfaat-terhadap-histeresis (ΔT_ad/ΔT_hys) melonjak dari 0,53 menjadi 3,00. Latihan: apa risiko jika fluktuasi komposisi kecil selama manufaktur menggeser sampel sedikit keluar dari titik trikritis?</p>
  <h4>Batas Cakupan</h4><p>Teori grup renormalisasi kritis lanjut di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Sintesis lanjutan dari kriteria Banerjee dan model Bean–Rodbell Bab 3A–B. (Sumber: [S1], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik trikritis mudah dicapai dan dipertahankan secara seragam pada skala produksi ton tanpa kontrol komposisi presisi.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Non-Kulkas: Pemanenan Energi Termomagnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kebalikan MCE: mengubah panas limbah suhu rendah (~40–100 °C) menjadi energi listrik melalui siklus termomagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip generator termomagnetik menggunakan bahan yang sama seperti La(Fe,Si)₁₃ atau Gd.</p>
  <h4>Poin bahasan</h4><p>Pemanasan/pendinginan siklik bahan magnetik di sekitar T_C untuk memodulasi fluks magnetik pada kumparan induksi (hukum Faraday) dan memanen panas buang industri.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_ind = −N dΦ_B / dt (perubahan fluks Φ_B dipicu oleh lompatan magnetisasi M saat suhu melintasi T_C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih bahan dengan T_C berada di tengah antara sumber panas limbah (mis. 70 °C) dan pendingin air (25 °C). 2) Arahkan panas dan dingin secara bergantian untuk menyalakan/mematikan magnetisasi. 3) Ekstrak daya listrik lewat kumparan induksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahan La(Fe,Si)₁₃ dan paduan berbasis Gd₅(Si,Ge)₄ juga diteliti sebagai generator termomagnetik untuk mengubah panas buang suhu rendah yang sulit dimanfaatkan turbin uap biasa menjadi listrik tegangan rendah. Latihan: mengapa transisi orde pertama dengan lompatan ΔM sangat tajam menguntungkan bagi amplitudo ε_ind?</p>
  <h4>Batas Cakupan</h4><p>Rangkaian penyearah daya rendah dan penyimpanan baterai berada pada ranah Teknik Elektro (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sisi lain yang menarik dari kurva magnetisasi–suhu tajam yang dipelajari sepanjang buku. (Sumber: [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengira efisiensi generator termomagnetik dapat melampaui batas Carnot suhu panas buang yang kecil (η_Carnot = 1 − T_C/T_H).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pertanyaan Terbuka dan Peta Jalan 2030+</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tantangan ilmiah dan rekayasa terpenting yang masih belum terpecahkan dalam bidang GMCE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan target kuantitatif yang harus ditembus agar pendingin magnetik menguasai pasar luas.</p>
  <h4>Poin bahasan</h4><p>Target bahan (ΔT_ad ≥ 4 K pada ΔB = 1 T, histeresis <0,5 K, biaya rendah), target magnet (hemat Nd/Dy), serta target sistem (COP ≥ 4 pada ΔT_span = 25 K).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator terukur: Kinerja/biaya ($/W pendinginan) dan keandalan (>10⁸ siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan hambatan yang bersifat fisika fundamental (kopling spin–kisi vs histeresis) dari hambatan rekayasa (manufaktur, korosi, biaya magnet). 2) Rumuskan satu hipotesis riset terukur untuk setiap hambatan. 3) Evaluasi kemajuan berdasarkan kriteria verifikasi langsung ΔT_ad.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan satu bahan bebas unsur kritis yang mampu memberikan ΔT_ad reversibel ≥ 4 K pada medan 1 T tanpa histeresis di rentang 270–315 K akan menjadi terobosan tunggal terbesar sepanjang sejarah pendinginan magnetik. Latihan: pilih satu target dalam peta jalan di atas dan uraikan eksperimen pembuktiannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat klaim spekulatif tanpa dukungan pustaka peer-reviewed.</p>
  <h4>Keterkaitan</h4><p>Transisi penutup menuju bab sintesis akhir (Bab 18). (Sumber: [S1], [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Menganggap terobosan material saja sudah cukup tanpa perbaikan serentak di bidang transfer panas, fluida, dan biaya magnet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Magnetisme dan Entropi serta Peta Baca Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh alur konseptual dari persamaan termodinamika Maxwell hingga desain sistem pendingin magnetik ramah lingkungan.</p>
  <details>
  <summary><h3>A. Tabel Ringkas Persamaan Kunci Termodinamika MCE/GMCE</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu lembar acuan tunggal yang menyatukan seluruh rumus penting dari Bab 1 hingga Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan memverifikasi ulang rumus kerja yang tepat untuk setiap analisis data maupun desain.</p>
  <h4>Poin bahasan</h4><p>Entropi molar maksimum, hubungan Maxwell, rumus ΔT_ad, Clausius–Clapeyron, RCP, medan demagnetisasi, waktu difusi termal, dan faktor utilisasi AMR.</p>
  <h4>Definisi &amp; notasi</h4><p>Maxwell: (∂S_M/∂H)_T = μ₀(∂M/∂T)_H; CC: dT_c/d(μ₀H) = −ΔM/ΔS; τ_th = L²/α_th; Φ = m_f c_pf / (m_s c_ps).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi satuan SI untuk setiap variabel. 2) Cek tanda fisik (±) untuk kasus MCE normal vs inverse. 3) Gunakan sebagai daftar periksa saat mengevaluasi hasil eksperimen baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi cepat pemeriksaan energi COP_Carnot = T_C/(T_H − T_C), batas demagnetisasi μ₀NM, dan waktu difusi L²/α_th memungkinkan pembaca mengaudit kelayakan suatu klaim prototipe pendingin magnetik hanya dalam beberapa menit. Latihan: cek dimensi satuan dari persamaan RCP = |ΔS_M| × ΔT_FWHM (harus menghasilkan J·kg⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan konvensi SI konsisten kecuali dikonversi secara eksplisit dari data sumber.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh rumus inti yang tersebar di Bab 2–14. (Sumber: [S1], [S3], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Mencampur persamaan Maxwell kontinu melintasi lonjakan diskontinu tanpa memverifikasi sifat orde transisi melalui plot Arrott.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Alur Desain Pendingin Magnetik dari Atom ke Sistem</h3></summary>
  <p><strong>Catatan:</strong> Merangkai lima jenjang skala yang saling mengunci: struktur atom → kristal/transisi → mikrostruktur/komposit → bed AMR → sistem utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri dampak perubahan satu parameter mikroskopis (mis. rasio Si/Ge) hingga ke efisiensi COP sistem akhir.</p>
  <h4>Poin bahasan</h4><p>Rantai sebab-akibat: momen magnetik & ikatan → T_C, ΔS_M, histeresis → difusivitas termal & ketahanan retak → faktor utilisasi & rugi pompa → COP_sys dan TEWI.</p>
  <h4>Definisi &amp; notasi</h4><p>Optimasi sejati bersifat sistemik (multi-skala), bukan parsial di satu skala saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari target akhir sistem (T_C, T_H, Q_cool, batas biaya). 2) Turunkan kebutuhan ke parameter bed AMR (B_gap, f, Φ, jumlah lapisan). 3) Terjemahkan menjadi spesifikasi material MCE dan proses manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan puncak |ΔS_M| bahan sebesar 20% namun sekaligus menambah histeresis yang memanaskan bed atau mempertebal pelat hingga τ_th terlalu lambat dapat menurunkan daya pendinginan bersih sistem di frekuensi 2 Hz. Latihan: susun satu rantai dampak jika ukuran celah fluida antar pelat regenerator diperkecil separuhnya.</p>
  <h4>Batas Cakupan</h4><p>Rincian integrasi kontrol elektronik dan perakitan pabrik berada di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Puncak sintesis intelektual seluruh Buku 37. (Sumber: [S1], [S2], [S4], [S5]).</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan performa bahan pada skala serbuk miligram tanpa memperhitungkan kendala transfer panas dan magnet di skala perangkat.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Salah Tafsir Terbesar dalam Efek Magnetokalorik</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi dan meluruskan miskonsepsi paling umum yang kerap dijumpai dalam riset maupun pemberitaan teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membantah lima salah kaprah kunci menggunakan bukti kuantitatif dan prinsip fisika dasar.</p>
  <h4>Poin bahasan</h4><p>Mitos 'GMCE baru ditemukan 1997', mitos 'ΔS_M puncak tertinggi = terbaik', mitos 'kulkas magnetik terbatas ΔT_ad satu tahap', mitos 'nol GWP = nol dampak iklim', dan mitos 'bebas tanah jarang = tanpa magnet NdFeB'.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi kuantitatif berbasis bukti [S1]–[S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan pernyataan miskonsepsi secara ringkas. 2) Berikan prinsip fisika tandingan. 3) Sertakan satu contoh numerik atau nama bahan pembantah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klaim 'pendingin magnetik hanya bisa mendinginkan maksimal 4 °C' langsung terbantahkan oleh prinsip Active Magnetic Regenerator (AMR) yang memperbesar ΔT_ad ~4,5 K menjadi ΔT_span = 20–25 K dalam operasi bolak-balik. Latihan: pilih satu miskonsepsi lain dan susun bantahan 3 kalimat.</p>
  <h4>Batas Cakupan</h4><p>Hanya memfokuskan pada miskonsepsi spesifik MCE/GMCE.</p>
  <h4>Keterkaitan</h4><p>Rangkuman seluruh label Kesalahan umum dari Bab 1–17. (Sumber: [S1], [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan klaim sensasional tentang 'kulkas magnetik abadi tanpa listrik' tanpa memahami kebutuhan kerja magnetisasi, pompa, dan kipas.</p>
  </details>
  <details>
  <summary><h3>D. Paket Soal Latihan Terpadu Lintas Bab</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan latihan evaluasi komprehensif yang mengintegrasikan termodinamika, analisis material, dan desain AMR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan masalah kuantitatif multi-langkah mulai dari sifat ion hingga efisiensi pendingin.</p>
  <h4>Poin bahasan</h4><p>Soal 1: hitung entropi maksimum R ln(2J+1) dan estimasi ΔT_ad Gd. Soal 2: gunakan Clausius–Clapeyron dan plot Arrott untuk menilai bahan GMCE. Soal 3: rancang tebal pelat (τ_th), faktor utilisasi (Φ), dan COP_sys prototipe 100 W.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci cek cepat: S_max(Gd) ≈ 109,95 J·kg⁻¹·K⁻¹; dT_c/dB ≈ 6,67 K/T; τ_th(0,5 mm) ≈ 83 ms; Φ ≈ 0,70.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kerjakan tiap soal secara mandiri memakai satuan SI konsisten. 2) Bandingkan hasil hitungan terhadap nilai tolok ukur di dalam bab. 3) Evaluasi asumsi fisik yang digunakan pada tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada soal terpadu 3, pembaca diminta menghubungkan daya motor, pompa, dan kipas dengan COP_Carnot untuk memverifikasi seberapa besar porsi batas teoritis yang berhasil dicapai prototipe. Latihan: lanjutkan perhitungan COP jika rugi histeresis menyumbang tambahan beban panas 15 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat simulasi numerik berbasis kode perangkat lunak berbayar.</p>
  <h4>Keterkaitan</h4><p>Evaluasi akhir penguasaan pembaca terhadap seluruh konsep Buku 37. (Sumber: [S1], [S3], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Melupakan konversi satuan suhu dari derajat Celsius ke kelvin saat menghitung COP_Carnot.</p>
  </details>
  <details>
  <summary><h3>E. Peta Baca Lanjutan ke Buku 31–36 dan Cabang Lain</h3></summary>
  <p><strong>Catatan:</strong> Memberikan jalur belajar sistematis berikutnya bagi pembaca di rumpun Magnetisme dan Superkonduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengarahkan bacaan selanjutnya sesuai minat: fisika magnet dasar, domain, superkonduktivitas, atau rekayasa termal.</p>
  <h4>Poin bahasan</h4><p>Rujukan balik ke Buku 31 (Langevin & Curie), Buku 32 (Weiss & Stoner, domain), Buku 33 (AFM/ferrimagnetisme), serta rujukan lanjut ke Buku 34–35 (superkonduktivitas), Buku 36 (spintronics), dan Bidang 02 Teknik Mesin (transfer panas & siklus termal).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta baca: fondasi (31 → 32 → 33) → aplikasi entropi & pendinginan (37) → integrasi rekayasa (Bidang 02).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah pembaca sudah menguasai hubungan Maxwell, plot Arrott, dan AMR. 2) Pilih buku tetangga yang melengkapi celah teori (mis. teori pita Stoner di Buku 32 atau penukar panas fluida di Bidang 02). 3) Rencanakan studi kasus eksperimen atau simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin memahami asal teoretis magnet permanen NdFeB dan domain magnetik diarahkan kembali ke Buku 32 (*Feromagnetisme dan Domain Magnetik: Weiss dan Stoner*), sedangkan yang ingin mendalami transfer panas sirip penukar panas diarahkan ke Bidang 02 Teknik Mesin. Latihan: susun rencana baca 2 minggu berdasarkan topik proyek riset Anda.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Buku 37 secara bersih tanpa melanggar batas cakupan buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kontrak navigasi yang dibuka pada Bab 1F. (Sumber: [S1], [S2], [S4]).</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke perancangan kulkas magnetik penuh tanpa menguasai prinsip dasar termodinamika MCE dan histeresis.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1] Pecharsky, V. K., &amp; Gschneidner, K. A., Jr. (1997)</strong> — <em>Giant Magnetocaloric Effect in Gd₅(Si₂Ge₂)</em>, Physical Review Letters, 78(23), 4494–4497. DOI: 10.1103/PhysRevLett.78.4494. Sumber primer penemuan GMCE orde pertama pada 276 K, data C_p medan nol, perbandingan ΔS_M dan ΔT_ad terhadap Gd murni. URL: <a href="https://www.osti.gov/biblio/548842">https://www.osti.gov/biblio/548842</a></li>
  <li><strong>[S2] Alves, C. S., et al. (2005)</strong> — <em>Giant magnetocaloric effect in Gd₅Si₂Ge₂ alloy with low purity Gd</em>, Materials Research. Kajian sejarah sejak Warburg (1881), potensi efisiensi pendingin magnetik Gd (~60% limit teoritis vs ~40% kompresi uap), serta efek kemurnian Gd 99,8 vs 99,9 at.%. URL: <a href="https://www.researchgate.net/publication/237972568_Giant_magnetocaloric_effect_in_Gd5Si2Ge2_alloy_with_low_purity_Gd">https://www.researchgate.net/publication/237972568_Giant_magnetocaloric_effect_in_Gd5Si2Ge2_alloy_with_low_purity_Gd</a></li>
  <li><strong>[S3] Zeng, H., et al. (2011)</strong> — <em>Magnetocaloric effect of Gd₅Si₂Ge₂ alloys in low magnetic field</em>, Bulletin of Materials Science, 34(4), 825–828. Data pengaruh anil suhu tinggi pada ΔB = 1,5 T (as-cast 4,38 → anil 1473 K 6,34 → anil 1573 K 13,32 J·kg⁻¹·K⁻¹) serta pengukuran langsung ΔT_ad. URL: <a href="https://www.ias.ac.in/article/fulltext/boms/034/04/0825-0828">https://www.ias.ac.in/article/fulltext/boms/034/04/0825-0828</a></li>
  <li><strong>[S4] Vinod, A., Babu, D. A., &amp; Wuppulluri, M. (2024)</strong> — <em>A Short Review on the Evolution of Magnetocaloric La(Fe,Si)₁₃ and Its Fabrication through Melt Spinning</em>. ACS Omega, 9(10), 11110–11128. DOI: 10.1021/acsomega.3c08622. Tinjauan sintesis LaFe₁₃₋ₓSiₓ, metode melt spinning, waktu anil, yield, dan kriteria RCP untuk pendinginan magnetik suhu ruang. URL: <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10938420/">https://pmc.ncbi.nlm.nih.gov/articles/PMC10938420/</a></li>
  <li><strong>[S5] Long, F., Song, Y., &amp; Chen, J. (2024)</strong> — <em>La(Fe,Si/Al)₁₃-based materials with exceptional magnetic functionalities: a review</em>, Microstructures. Tinjauan grup ruang Fm-3c (112 atom/sel), hidridasi elektrolisis/gas, komposit La(Fe,Co,Si)₁₃–Cu, ekspansi termal negatif (NTE), magnetostriksi, dan efek barokalorik (BCE). URL: <a href="https://www.oaepublish.com/articles/microstructures.2023.58">https://www.oaepublish.com/articles/microstructures.2023.58</a></li>
</ul>
