<h1>Optika Nonlinier: Generasi Harmonik dan Penggandaan Frekuensi</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Pembahasan lengkap fisika dan rekayasa optika nonlinier: polarisasi deret pangkat χ⁽²⁾/χ⁽³⁾, model anharmonik, simetri inversi, tensor d_eff, dan indeks bias nonlinier n₂; persamaan gelombang berpenggerak, SVEA, kopling tiga-gelombang, dan relasi Manley–Rowe; generasi harmonik kedua (SHG), panjang koherensi, dan deplesi pompa; pencocokan fasa (birefringent, walk-off, NCPM suhu, dan QPM/PPLN); perbandingan kristal (BBO, LBO, KDP, KTP, LiNbO₃, ZGP); pencampuran frekuensi (SFG/THG, DFG, FHG, optical rectification THz, up-conversion); OPA/OPO/NOPA; efek χ⁽³⁾ (THG, self-focusing, filamentasi, Z-scan, TPA); konversi pulsa ultracepat (GVM, efek kaskade, XPW); hamburan terstimulasi (SRS, CARS, SBS, OPC); aplikasi industri dan kuantum; optika terpandu/microcomb; pemodelan numerik RK4/SSFM; eksperimen dan K3 radiasi ganda; dua studi kasus desain lengkap; serta pemecahan masalah. TIDAK membahas aplikasi spektroskopi nonlinier molekular (milik cabang Spektroskopi).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Boyd, R. W. (2020). <em>Nonlinear Optics</em> (4th ed.). Academic Press / Elsevier. ISBN 978-0-12-811002-7 / 978-0-323-85057-5.</li>

  <li>Saleh, B. E. A., &amp; Teich, M. C. (2019/2020). <em>Fundamentals of Photonics</em> (3rd ed.). Wiley. ISBN 978-1-119-50687-4 (cetak) / 978-1-119-75081-9 (e-book).</li>

  <li>Agrawal, G. P. (2019). <em>Nonlinear Fiber Optics</em> (6th ed.). Academic Press / Elsevier. ISBN 978-0-12-817042-7.</li>

</ul>

<details>
<summary><h2>Bab 1: Fondasi Polarisasi Nonlinier dan Suseptibilitas Optik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperluas respons linier P = ε₀χ⁽¹⁾E menjadi ekspansi deret pangkat medan listrik tinggi yang melahirkan generasi harmonik dan pencampuran frekuensi.</p>

  <details>
  <summary><h3>A. Ekspansi deret polarisasi P(E) pada medan laser kuat</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Ekspansi deret polarisasi P(E) pada medan laser kuat</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan polarisasi listrik total sebagai jumlah suku linier dan nonlinier orde dua (χ⁽²⁾) serta orde tiga (χ⁽³⁾).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1A: Ekspansi deret polarisasi P(E) pada medan laser kuat.</li>

    <li>Besaran dan konsep utama: P, suseptibilitas χ⁽²⁾, χ⁽³⁾.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P = ε₀[χ⁽¹⁾E + χ⁽²⁾E² + χ⁽³⁾E³ + ...]; suseptibilitas χ⁽²⁾ (m/V); χ⁽³⁾ (m²/V²); medan atomik E_at ≈ 5×10¹¹ V/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan amplitudo medan laser E terhadap medan atomik E_at.</li>

    <li>Identifikasi orde nonlinier dominan (χ⁽²⁾ ≈ 1/E_at).</li>

    <li>Nyatakan bahwa respon nonlinier baru berarti pada intensitas laser MW/cm² hingga GW/cm².</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar matahari biasa memiliki medan hanya E ≈ 600 V/m (E/E_at ≈ 10⁻⁹, sepenuhnya linier); sebaliknya pulsa laser terfokus 10¹⁰ W/cm² menghasilkan E ≈ 2,7×10⁸ V/m (E/E_at ≈ 5×10⁻⁴) sehingga efek harmonik langsung tampak terang. Latihan: hitung besar medan listrik E puncak pada intensitas 1 GW/cm² di udara (n = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi serapan nonlinier molekular milik cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh Bab 2–12 sesuai Boyd (2020), Ch. 1.1. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat intensitas tinggi dan berharap lampu LED biasa membangkitkan gelombang harmonik kedua di dalam kristal.</p>

  </details>

  <details>
  <summary><h3>B. Model osilator anharmonik klasik (Lorentz nonlinier)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Model osilator anharmonik klasik (Lorentz nonlinier)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan asal mikroskopis χ⁽²⁾ dan χ⁽³⁾ dari elektron terikat dalam sumur potensial tak simetris (suku ax²) maupun simetris (suku bx³).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1B: Model osilator anharmonik klasik (Lorentz nonlinier).</li>

    <li>Besaran dan konsep utama: Persamaan gerak ẍ + 2γẋ + ω₀²x + ax², solusi pertubatif x, aturan Miller..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan gerak ẍ + 2γẋ + ω₀²x + ax² = −(e/m)E(t); solusi pertubatif x = x⁽¹⁾ + x⁽²⁾ + x⁽³⁾; aturan Miller.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selesaikan persamaan linier orde pertama x⁽¹⁾(ω).</li>

    <li>Masukkan [x⁽¹⁾]² ke suku ax² untuk menemukan gaya penggerak frekuensi 2ω dan DC (optical rectification).</li>

    <li>Tentukan bentuk kualitatif χ⁽²⁾(2ω; ω, ω).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sumur potensial tidak simetris (a ≠ 0), respons harmonik kedua sebanding dengan −a·χ⁽¹⁾(2ω)[χ⁽¹⁾(ω)]² (aturan Miller), menjelaskan mengapa material berindeks bias tinggi umumnya punya χ⁽²⁾ besar. Latihan: buktikan bahwa jika potensial simetris (a = 0), maka x⁽²⁾ tepat bernilai nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori mekanika kuantum perturbatif densitas matriks penuh diulas pada literatur pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 1.4. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua atom selalu memiliki respons orde dua χ⁽²⁾ tanpa mengecek simetri sumur potensial kristalnya.</p>

  </details>

  <details>
  <summary><h3>C. Syarat simetri inversi: mengapa χ⁽²⁾ nol di kaca dan udara?</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Syarat simetri inversi: mengapa χ⁽²⁾ nol di kaca dan udara</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa medium centrosymmetric (kaca silika, cairan, gas, kristal kubik simetris) melarang keras keberadaan χ⁽²⁾ ≠ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1C: Syarat simetri inversi: mengapa χ⁽²⁾ nol di kaca dan udara.</li>

    <li>Besaran dan konsep utama: Operasi inversi r → −r, E → −E, P → −P.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi inversi r → −r; E → −E; P → −P; syarat P⁽²⁾(−E) = −P⁽²⁾(E) memaksa χ⁽²⁾ = −χ⁽²⁾ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa grup titik kristal (point group) material optik.</li>

    <li>Pastikan kristal bersifat non-centrosymmetric (tidak memiliki pusat inversi, seperti BBO, KDP, LiNbO₃).</li>

    <li>Gunakan χ⁽³⁾ bila mediumnya isotropik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 32 kelas simetri kristal, hanya 21 kelas tanpa pusat inversi (misalnya KDP, BBO, KTP, LBO, LiNbO₃) yang dapat menggandakan frekuensi secara langsung lewat χ⁽²⁾. Latihan: mengapa kaca fused silica dapat menghasilkan THG (χ⁽³⁾) tetapi bukan SHG (χ⁽²⁾)?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek SHG lemah di permukaan/antarmuka kaca akibat patahan simetri hanya disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pemilihan kristal pada Bab 5 sesuai Boyd (2020), Ch. 1.5. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghasilkan SHG curah (bulk) di dalam kubus kaca optik BK7 atau air murni.</p>

  </details>

  <details>
  <summary><h3>D. Notasi tensor d_ijk, simetri Kleinman, dan matriks terkontraksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Notasi tensor d_ijk, simetri Kleinman, dan matriks terkontraksi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan tensor orde tiga χ⁽²⁾_ijk (27 komponen) menjadi matriks d_il (3×6) melalui simetri indeks bebas dan kondisi jauh dari resonansi (Kleinman).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1D: Notasi tensor d_ijk, simetri Kleinman, dan matriks terkontraksi.</li>

    <li>Besaran dan konsep utama: Koefisien efektif d_eff, notasi Voigt l, d_il.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien efektif d_eff (pm/V); notasi Voigt l = 1..6 (xx, yy, zz, yz, xz, xy); d_il = ½χ⁽²⁾_ijk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan polarisasi datang dan keluar relatif terhadap sumbu kristal.</li>

    <li>Gunakan matriks d_il resmi kristal.</li>

    <li>Hitung d_eff(θ, φ) untuk sudut perambatan yang dipilih.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal LiNbO₃ memiliki d₃₃ ≈ 25–27 pm/V (sangat besar untuk quasi-phase matching!) dibanding KDP yang hanya memiliki d₃₆ ≈ 0,39 pm/V. Latihan: tentukan nilai d_eff² yang menentukan perbandingan efisiensi relatif kedua kristal tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel lengkap tensor seluruh 21 kelas kristal merujuk Boyd (2020), Ch. 1.5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung perhitungan efisiensi konversi Bab 3B. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 2 antara definisi d_il dan χ⁽²⁾_ijk saat mengonversi angka dari dua makalah berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Efek indeks bias nonlinier n₂ (Kerr) dan hubungannya ke χ⁽³⁾</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Efek indeks bias nonlinier n₂ (Kerr) dan hubungannya ke χ⁽³⁾</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan indeks bias bergantung intensitas n(I) = n₀ + n₂·I dari suku orde tiga χ⁽³⁾(ω; ω, −ω, ω) beserta konversi satuan SI ke CGS.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1E: Efek indeks bias nonlinier n₂ (Kerr) dan hubungannya ke χ⁽³⁾.</li>

    <li>Besaran dan konsep utama: n, n₂, konversi n₂[m²/W] ↔ n₂[cm²/W]..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = n₀ + n₂·I; n₂ (SI) = 3·χ⁽³⁾ / (4·ε₀·c·n₀²) (m²/W); konversi n₂[m²/W] ↔ n₂[cm²/W].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur atau ambil nilai χ⁽³⁾ material.</li>

    <li>Hitung n₂ menggunakan konstanta SI.</li>

    <li>Evaluasi besar pergeseran indeks bias Δn = n₂·I pada intensitas laser target.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kaca silika (n₀ = 1,45, n₂ ≈ 2,6×10⁻²⁰ m²/W), pulsa laser berintensitas 10¹¹ W/cm² (10¹⁵ W/m²) hanya mengubah indeks bias sebesar Δn ≈ 2,6×10⁻⁵—namun sepanjang beberapa milimeter sudah cukup memicu pemfokusan mandiri (self-focusing). Latihan: hitung Δn pada intensitas 1 GW/cm².</p>

  <h4>Batas Cakupan</h4>
  <p>Efek SPM/soliton di serat optik panjang dibahas penuh pada Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menyambungkan ke efek χ⁽³⁾ Bab 8 sesuai Boyd (2020), Ch. 4.1. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah faktor 10⁴ saat mengonversi satuan n₂ dari cm²/W ke m²/W.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan Gelombang Nonlinier dan Kopling Amplitudo</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan gelombang berpenggerak P_NL dari persamaan Maxwell serta penyederhanaan amplop berubah perlahan (SVEA) menuju persamaan gelombang terkopel.</p>

  <details>
  <summary><h3>A. Penurunan persamaan gelombang optik berpenggerak P_NL</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Penurunan persamaan gelombang optik berpenggerak P_NL</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan hukum Faraday dan Ampère–Maxwell dengan polarisasi terpisah P = P_L + P_NL untuk memperoleh persamaan gelombang non-homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2A: Penurunan persamaan gelombang optik berpenggerak P_NL.</li>

    <li>Besaran dan konsep utama: ∇×∇×E +, suku sumber radiasi gelombang baru..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∇×∇×E + (1/c²)∂²/∂t²[ε_r·E] = −μ₀(∂²P_NL/∂t²); suku sumber radiasi gelombang baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Substitusikan D = ε₀E + P_L + P_NL ke persamaan curl Maxwell.</li>

    <li>Asumsikan media netral bebas arus (ρ = 0, J = 0).</li>

    <li>Pisahkan suku linier di ruas kiri dan suku penggerak nonlinier di ruas kanan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Turunan waktu kedua ∂²P_NL/∂t² bertindak tepat seperti antena dipol berosilasi pada frekuensi baru (2ω, ω₁+ω₂) yang memancarkan gelombang elektromagnetik di dalam kristal. Latihan: mengapa frekuensi 2ω dihasilkan oleh suku P_NL(2ω) = ε₀χ⁽²⁾E(ω)²?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan bebas-pantulan dan propagasi searah diulas pada Bab 2B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.1 &amp; Saleh &amp; Teich (2019), Ch. 21. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor μ₀ pada ruas kanan persamaan gelombang SI.</p>

  </details>

  <details>
  <summary><h3>B. Pendekatan Amplop Berubah Perlahan (SVEA)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pendekatan Amplop Berubah Perlahan (SVEA)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan gelombang orde dua menjadi persamaan diferensial orde satu dengan mengabaikan |∂²A/∂z²| ≪ |k·∂A/∂z|.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2B: Pendekatan Amplop Berubah Perlahan (SVEA).</li>

    <li>Besaran dan konsep utama: E, syarat |d²A/dz²| ≪ k|dA/dz|, reduksi ke dA/dz..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(z,t) = A(z)exp[i(kz − ωt)] + c.c.; syarat |d²A/dz²| ≪ k|dA/dz|; reduksi ke dA/dz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung turunan kedua z terhadap bentuk amplop A(z)exp(ikz).</li>

    <li>Coret suku d²A/dz² yang sangat kecil dibanding 2ik·dA/dz.</li>

    <li>Dapatkan laju pertumbuhan gelombang terkopel sepanjang sumbu z.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam kristal optik dengan λ = 1 μm (k ≈ 6×10⁶ m⁻¹), amplop daya berubah dalam skala milimeter sehingga suku d²A/dz² sekitar seribu kali lebih kecil dari k·dA/dz. Latihan: kapan pendekatan SVEA mulai runtuh? (pulsa single-cycle).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode FDTD penuh tanpa SVEA dibahas pada komputasi elektrodinamika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penurunan seluruh persamaan Bab 3–7. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai SVEA pada struktur cermin kisi Bragg ultra-pendek di mana amplitudo berubah tajam tiap setengah panjang gelombang.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan tiga-gelombang terkopel (Coupled-Wave Equations)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Persamaan tiga-gelombang terkopel (Coupled-Wave Equations)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan tiga persamaan diferensial serentak untuk interaksi ω₁ + ω₂ = ω₃ beserta ketidakcocokan fasa Δk = k₁ + k₂ − k₃.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2C: Persamaan tiga-gelombang terkopel (Coupled-Wave Equations).</li>

    <li>Besaran dan konsep utama: dA₁/dz ∝ iA₃A₂*e^, dA₂/dz ∝ iA₃A₁*e^, dA₃/dz ∝ iA₁A₂e^.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dA₁/dz ∝ iA₃A₂*e^(−iΔkz); dA₂/dz ∝ iA₃A₁*e^(−iΔkz); dA₃/dz ∝ iA₁A₂e^(iΔkz); vektor mismatch Δk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan kekekalan energi ω₁ + ω₂ = ω₃.</li>

    <li>Tulis ketiga persamaan amplitudo terkopel.</li>

    <li>Evaluasi suku eksponensial osilasi exp(iΔkz) sebagai penentu efisiensi transfer daya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Δk = 0 (phase matching sempurna), seluruh gaya dorong eksponensial bernilai 1 sepanjang kristal sehingga daya mengalir searah secara konstruktif dari pompa menuju gelombang keluaran. Latihan: apa yang terjadi bila Δk sangat besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi dalam kondisi pompa tak terkuras (undepleted pump) dibahas di Bab 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.2. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada konjugat kompleks (A*) di dalam suku pembangkit frekuensi selisih (DFG).</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan pompa tak terkuras (Undepleted Pump Approximation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pendekatan pompa tak terkuras (Undepleted Pump Approximation)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan sistem tiga persamaan nonlinier menjadi satu integral sederhana ketika efisiensi konversi masih rendah (&lt; 10%).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2D: Pendekatan pompa tak terkuras (Undepleted Pump Approximation).</li>

    <li>Besaran dan konsep utama: A₁, A₂ ≈ konstan, A₃, fungsi sinc.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A₁, A₂ ≈ konstan; A₃(L) ∝ L·sinc(Δk·L/2); fungsi sinc(x) = sin(x)/x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pertahankan amplitudo pompa konstan.</li>

    <li>Integrasikan langsung dA₃/dz dari z = 0 hingga L.</li>

    <li>Kuadratkan modulus |A₃(L)|² untuk memperoleh intensitas keluaran I₃ ∝ L²·sinc²(ΔkL/2).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi sinc²(ΔkL/2) menunjukkan bahwa pada ΔkL/2 = π, intensitas gelombang baru jatuh tepat kembali ke nol—menjelaskan lahirnya konsep panjang koherensi L_c = π/|Δk|! Latihan: hitung rasio efisiensi bila L digandakan pada Δk = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi fungsi eliptik Jacobi untuk rezim deplesi pompa tinggi dibahas pada Bab 3C.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis efisiensi SHG Bab 3B. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus efisiensi linier kuadrat (I_SHG ∝ I_ω²) melampaui 100% efisiensi pada intensitas sangat tinggi (mengabaikan deplesi pompa).</p>

  </details>

  <details>
  <summary><h3>E. Relasi Manley–Rowe dan kekekalan jumlah foton</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Relasi Manley–Rowe dan kekekalan jumlah foton</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam setiap proses nonlinier parametrik bebas serapan, energi total dan jumlah foton mematuhi perbandingan eksak ΔN₃ = −ΔN₁ = −ΔN₂.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2E: Relasi Manley–Rowe dan kekekalan jumlah foton.</li>

    <li>Besaran dan konsep utama: I_j / ω_j, d/dz, kekekalan energi total..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_j / ω_j (fluks foton); d/dz(I₁/ω₁) = d/dz(I₂/ω₂) = −d/dz(I₃/ω₃); kekekalan energi total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kalikan masing-masing persamaan gelombang terkopel dengan konjugat kompleksnya.</li>

    <li>Jumlahkan bagian riil untuk membuktikan perubahan fluks foton tepat berimbang.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada generasi harmonik kedua (SHG: ω + ω → 2ω), setiap satu foton hijau 532 nm yang tercipta wajib mengorbankan tepat dua foton inframerah 1064 nm. Pada DFG (ω₃ → ω₁ + ω₂), tercipta tepat satu foton sinyal dan satu foton idler secara bersamaan. Latihan: hitung daya idler 3,5 μm bila pompa 1064 nm menghasilkan 1 W sinyal 1529 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila kristal menyerap cahaya secara kuat (disipasi termal).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menjadi pengecek wajib kebenaran seluruh proses konversi Bab 3–7. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi foton diciptakan bebas pada kristal nonlinier tanpa mengorbankan fluks foton pompa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Generasi Harmonik Kedua (SHG) dan Penggandaan Frekuensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara mendalam proses nonlinier χ⁽²⁾ paling populer: penggandaan frekuensi (ω + ω → 2ω), efisiensi konversi, panjang koherensi, dan batas deplesi pompa.</p>

  <details>
  <summary><h3>A. Fisika SHG dan perubahan warna inframerah ke hijau</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Fisika SHG dan perubahan warna inframerah ke hijau</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme dua foton fundamental ω bergabung serentak membentuk satu foton berenergi ganda 2ω di dalam kristal non-centrosymmetric.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3A: Fisika SHG dan perubahan warna inframerah ke hijau.</li>

    <li>Besaran dan konsep utama: ω₂, intensitas I₂ω ∝ d_eff² · I_ω² · L² · sinc², contoh 1064 nm → 532 nm..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω₂ = 2ω₁ (λ₂ = λ₁/2); intensitas I₂ω ∝ d_eff² · I_ω² · L² · sinc²(ΔkL/2); contoh 1064 nm → 532 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih laser fundamental (mis. Nd:YAG 1064 nm).</li>

    <li>Masukkan ke kristal pengganda frekuensi (KTP/LBO/BBO).</li>

    <li>Saring sisa cahaya 1064 nm memakai filter dikroik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser hijau penunjuk (green laser pointer) modern menggunakan dioda IR 808 nm → kristal Nd:YVO₄ 1064 nm → kristal KTP pengganda frekuensi untuk memancarkan cahaya hijau terang 532 nm. Latihan: hitung panjang gelombang keluaran SHG dari laser Ti:Sapphire 800 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi harmonik orde lebih tinggi (THG/FHG) dibahas di Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.6. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi laser keluar dari kristal SHG lebih besar dari energi laser pompa awal.</p>

  </details>

  <details>
  <summary><h3>B. Rumus efisiensi konversi SHG pada batas pompa tak terkuras</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Rumus efisiensi konversi SHG pada batas pompa tak terkuras</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi η_SHG = I_2ω / I_ω dalam satuan SI menggunakan d_eff, panjang kristal L, indeks bias n, dan intensitas pompa I_ω.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3B: Rumus efisiensi konversi SHG pada batas pompa tak terkuras.</li>

    <li>Besaran dan konsep utama: η_SHG, ketergantungan linear pada I_ω..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_SHG = (8π² d_eff² L² I_ω) / (ε₀ n_ω² n_2ω c λ_ω²) · sinc²(ΔkL/2); ketergantungan linear pada I_ω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan semua satuan berada dalam SI (d_eff dalam m/V, L dalam m, I_ω dalam W/m², λ dalam m).</li>

    <li>Evaluasi nilai saat Δk = 0 (phase matched).</li>

    <li>Gunakan hasil hanya bila η &lt; 15%.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 5 mm KTP (d_eff ≈ 3,2 pm/V, n ≈ 1,8) dan λ = 1064 nm, efisiensi kecil pada mode CW berdaya rendah, namun melonjak drastis saat memakai laser pulsa Q-switched berintensitas ratusan MW/cm². Latihan: bagaimana efisiensi berubah bila L dilipatgandakan menjadi 10 mm?</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk efisiensi tinggi (&gt; 20%–80%), gunakan solusi tangen hiperbolik Bab 3C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan hasil Bab 2D sesuai Boyd (2020), Ch. 2.6. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan panjang kristal tanpa batas ketika Δk ≠ 0 sehingga efisiensi justru berosilasi turun-naik terhadap nol.</p>

  </details>

  <details>
  <summary><h3>C. Rezim deplesi pompa tinggi (solusi tanh²)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Rezim deplesi pompa tinggi (solusi tanh²)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pada pencocokan fasa sempurna (Δk = 0) dan intensitas tinggi, efisiensi SHG mendekati 100% mengikuti fungsi tangen hiperbolik kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3C: Rezim deplesi pompa tinggi (solusi tanh²).</li>

    <li>Besaran dan konsep utama: η_SHG, panjang karakteristik konversi L_SHG, deplesi penuh energi pompa..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_SHG = tanh²(L / L_SHG); panjang karakteristik konversi L_SHG; deplesi penuh energi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung L_SHG = 1/√(8π² d_eff² I_ω / (ε₀ n³ c λ²)).</li>

    <li>Substitusikan ke η = tanh²(L/L_SHG).</li>

    <li>Pastikan tidak melampaui ambang kerusakan termal kristal (LIDT).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 1,5·L_SHG, efisiensi mencapai tanh²(1,5) ≈ 0,82 (82% energi pompa berubah menjadi hijau!). Pada L = 3·L_SHG, efisiensi melampaui 99% secara teoretis pada berkas datar ideal. Latihan: hitung nilai η untuk L/L_SHG = 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Gaussian spasial dan temporal menurunkan efisiensi terintegrasi dibanding gelombang datar ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3B menurut Saleh &amp; Teich (2019), Ch. 21. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan efisiensi tanh² untuk pulsa broadband tanpa mempertimbangkan pelebaran mismatch spektral (GVM).</p>

  </details>

  <details>
  <summary><h3>D. Panjang koherensi (L_c) dan osilasi Maker fringes</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Panjang koherensi (L_c) dan osilasi Maker fringes</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa tanpa phase matching, sinyal SHG berosilasi lemah tiap kelipatan L_c = λ / [4(n_2ω − n_ω)] akibat gelombang saling menghapus destruktif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3D: Panjang koherensi (L_c) dan osilasi Maker fringes.</li>

    <li>Besaran dan konsep utama: Δk, panjang koherensi L_c.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δk = k_2ω − 2k_ω = (4π/λ)(n_2ω − n_ω); panjang koherensi L_c = π/|Δk| = λ/[4|n_2ω − n_ω|].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil indeks bias n(λ) dan n(λ/2) dari persamaan Sellmeier.</li>

    <li>Hitung |Δn| = |n_2ω − n_ω|.</li>

    <li>Hitung L_c = λ / (4Δn) untuk mengetahui ketebalan maksimum efektif tanpa phase matching.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kristal KDP di λ = 1064 nm dengan selisih indeks bias biasa Δn ≈ 0,018, panjang koherensi hanya L_c = 1,064 / (4 × 0,018) ≈ 14,8 μm—tidak berguna untuk kristal tebal tanpa teknik pencocokan fasa! Latihan: hitung L_c untuk λ = 800 nm dan Δn = 0,025.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran Maker fringes dipakai untuk menentukan koefisien d_ij kristal baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan mutlak mengapa seluruh Bab 4 membahas teknik phase matching. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 4 pada penyebut rumus panjang koherensi SHG L_c = λ/(4|n_2ω − n_ω|).</p>

  </details>

  <details>
  <summary><h3>E. SHG intrarongga (Intracavity SHG) dan masalah &#x27;green problem&#x27;</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>SHG intrarongga (Intracavity SHG) dan masalah &#x27;green problem&#x27;</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan meletakkan kristal pengganda frekuensi langsung di dalam rongga laser CW agar memanfaatkan intensitas intrarongga 50×–100× lebih kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3E: SHG intrarongga (Intracavity SHG) dan masalah &#x27;green problem&#x27;.</li>

    <li>Besaran dan konsep utama: Coupling antar mode longitudinal, fluktuasi derau daya acak, solusi rongga single-frequency..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Coupling antar mode longitudinal; fluktuasi derau daya acak (green problem); solusi rongga single-frequency.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tempatkan kristal di titik fokus pinggang mode rongga.</li>

    <li>Gunakan cermin keluaran berlapis refleksi tinggi pada λ fundamental dan transmisi tinggi pada λ/.</li>

    <li>Tekan fluktuasi dengan mode tunggal atau kristal pendek.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hampir seluruh laser hijau penunjuk dan laser pompa Ti:Sapphire CW (532 nm multi-watt) menggunakan arsitektur intracavity SHG agar efisiensi konversi tetap tinggi meski daya pompa moderat. Latihan: mengapa meletakkan kristal di dalam rongga memperbesar efisiensi secara drastis?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dinamika kaos multi-mode Baer tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan resonansi rongga laser dengan konversi harmonik Bab 3A. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai cermin output coupler standar yang membuang habis cahaya fundamental ke luar alih-alih memantulkannya kembali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik Phase Matching: Birefringent, NCPM, dan QPM</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga metode utama menyamakan kecepatan fase gelombang fundamental dan harmonik (n_2ω = n_ω): pencocokan sudut (BPM), pencocokan suhu tak kritis (NCPM), serta quasi-phase matching (QPM).</p>

  <details>
  <summary><h3>A. Pencocokan fasa birefringent sudut (Angle PM: Tipe I &amp; II)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pencocokan fasa birefringent sudut (Angle PM: Tipe I &amp; II)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat bias ganda (ordinary n_o vs extraordinary n_e) kristal uniaksial agar n_e(2ω, θ_m) = n_o(ω) (Tipe I) atau polarisasi ortogonal campuran (Tipe II).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4A: Pencocokan fasa birefringent sudut (Angle PM: Tipe I &amp; II).</li>

    <li>Besaran dan konsep utama: Kristal negatif uniaksial, sudut phase matching θ_m, sin²θ_m..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kristal negatif uniaksial (n_e &lt; n_o: BBO, KDP, LiNbO₃); sudut phase matching θ_m; sin²θ_m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan jenis kristal (negatif/positif).</li>

    <li>Pada Tipe I (o + o → e), samakan n_e(2ω, θ_m) = n_o(ω).</li>

    <li>Hitung θ_m dari elipsoid indeks bias kristal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal BBO negatif uniaksial memenuhi kondisi phase matching Tipe I SHG dari 1064 nm → 532 nm tepat pada sudut potong θ_m ≈ 22,8° terhadap sumbu optik c. Latihan: bedakan polarisasi dua foton fundamental pada Tipe I vs Tipe II.</p>

  <h4>Batas Cakupan</h4>
  <p>Kristal biaksial (LBO, KTP) menggunakan dua sudut (θ, φ) untuk optimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.3 &amp; Saleh &amp; Teich (2019), Ch. 21. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan berkas laser fundamental dengan polarisasi yang salah terhadap sumbu optik kristal sehingga konversi tepat nol.</p>

  </details>

  <details>
  <summary><h3>B. Efek spatial walk-off (Poynting vector walk-off) dan batas L</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Efek spatial walk-off (Poynting vector walk-off) dan batas L</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemisahan arah rambat energi (vektor Poynting) dari arah vektor gelombang k untuk sinar extraordinary sehingga dua berkas saling bergeser keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4B: Efek spatial walk-off (Poynting vector walk-off) dan batas L.</li>

    <li>Besaran dan konsep utama: Sudut walk-off ρ, panjang apertur L_a, penyempitan efisiensi pada fokus ketat..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut walk-off ρ (°); panjang apertur L_a = √π·w₀/ρ; penyempitan efisiensi pada fokus ketat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung sudut walk-off ρ dari turunan indeks n_e terhadap sudut θ.</li>

    <li>Hitung panjang interaksi efektif sebelum berkas terpisah.</li>

    <li>Pilih berkas tidak terlalu ketat atau beralih ke NCPM.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal BBO terkenal memiliki sudut walk-off besar (ρ ≈ 3,2° pada 1064 nm): dua berkas berjari-jari w₀ = 100 μm mulai terpisah tuntas setelah menempuh hanya ~3 mm kristal! Latihan: hitung panjang walk-off jika jari-jari fokus diperbesar menjadi 500 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Kompensasi walk-off memakai dua kristal berorientasi berlawanan (twin-crystal walk-off compensation).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan sudut BPM pada Bab 4A. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memfokuskan berkas sangat kecil di dalam kristal BBO panjang dengan asumsi efisiensi akan terus naik.</p>

  </details>

  <details>
  <summary><h3>C. Non-Critical Phase Matching (NCPM / 90° Temperature Tuning)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Non-Critical Phase Matching (NCPM / 90° Temperature Tuning)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan penyetelan suhu kristal pada sudut propagasi tepat θ = 90° (atau 0°) sehingga sudut walk-off tepat nol dan sudut terima melebar drastis!</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4C: Non-Critical Phase Matching (NCPM / 90° Temperature Tuning).</li>

    <li>Besaran dan konsep utama: θ_m, walk-off ρ, acceptance angle lebar.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ_m = 90°; walk-off ρ = 0°; acceptance angle lebar; pemanas oven kristal presisi (±0,1 °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih kristal (seperti LBO atau LiNbO₃) yang memenuhi n_e(2ω, T) = n_o(ω, T) pada sudut 90°.</li>

    <li>Pasang kristal dalam oven terkontrol PID.</li>

    <li>Setel suhu hingga efisiensi SHG memuncak maksimum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal LBO memfasilitasi NCPM SHG dari 1064 nm ke 532 nm pada suhu sekitar ~148 °C dengan zero walk-off, memungkinkan kristal sepanjang 20–30 mm mencapai efisiensi konversi sangat tinggi! Latihan: sebutkan dua keunggulan utama NCPM dibanding BPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketergantungan indeks bias terhadap suhu (dn/dT) dirujuk pada persamaan Sellmeier-T pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengatasi langsung masalah walk-off Bab 4B sesuai Boyd (2020), Ch. 2.3. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kristal NCPM di suhu ruang tanpa oven pengontrol suhu sehingga Δk melenceng jauh dari nol.</p>

  </details>

  <details>
  <summary><h3>D. Quasi-Phase Matching (QPM) dan kristal PPLN/PPKTP</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Quasi-Phase Matching (QPM) dan kristal PPLN/PPKTP</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan teknik membalik arah sumbu polaritas feroelektrik kristal secara periodik setiap satu panjang koherensi Λ = 2·L_c untuk menjaga pertumbuhan daya selalu positif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4D: Quasi-Phase Matching (QPM) dan kristal PPLN/PPKTP.</li>

    <li>Besaran dan konsep utama: Periode polling Λ, PPLN, d_eff,QPM.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode polling Λ = 2L_c = λ / [2(n_2ω − n_ω)]; PPLN (Periodically Poled LiNbO₃); d_eff,QPM = (2/π)·d₃₃.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung panjang koherensi L_c pada panjang gelombang kerja.</li>

    <li>Rancang periode pembalikan domain Λ = 2L_c.</li>

    <li>Manfaatkan komponen tensor terbesar kristal (d₃₃) tanpa memerlukan birefringence.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kristal PPLN, pemanfaatan d₃₃ ≈ 27 pm/V dengan faktor 2/π memberi d_eff,QPM ≈ 17 pm/V—sekitar 5× lebih besar dari d_eff birefringent (efisiensi ~25× lebih tinggi!) dengan zero walk-off. Latihan: hitung periode Λ yang dibutuhkan untuk SHG 1550 nm dengan Δn = 0,04.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses fabrikasi electrical poling tegangan kV tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.4. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor 2/π merugikan efisiensi dibanding kristal biasa (dengan d₃₃ raksasa, QPM justru menang telak).</p>

  </details>

  <details>
  <summary><h3>E. Lebar pita penerimaan (acceptance bandwidth: sudut, suhu, spektrum)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Lebar pita penerimaan (acceptance bandwidth: sudut, suhu, spektrum)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung toleransi pergeseran sudut Δθ, suhu ΔT, dan panjang gelombang Δλ tempat efisiensi konversi turun ke 50% puncak (sinc² = 0,5).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4E: Lebar pita penerimaan (acceptance bandwidth: sudut, suhu, spektrum).</li>

    <li>Besaran dan konsep utama: Δθ·L, ΔT·L, Δλ·L.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δθ·L (mrad·cm); ΔT·L (°C·cm); Δλ·L (nm·cm); syarat pulsa ultracepat broadband.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ekspansikan Δk terhadap variasi kecil θ, T, atau λ.</li>

    <li>Tetapkan |Δk·L/2| = 1,39 rad (titik setengah puncak sinc²).</li>

    <li>Pilih panjang kristal L pendek bila pulsa laser berspektrum sangat lebar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pulsa femtosekon berlebar pita 20 nm, penggunaan kristal LBO panjang 10 mm akan memotong spektrum secara drastis; ketebalan kristal wajib dipangkas menjadi &lt; 0,5–1 mm agar seluruh warna cocok fasa. Latihan: bandingkan trade-off antara efisiensi vs lebar pita saat L diperpanjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelebaran pulsa akibat Group Velocity Mismatch (GVM) dibahas pada Bab 10A.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi panduan langsung pemilihan kristal Bab 5. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kristal nonlinier panjang 20 mm untuk menggandakan frekuensi pulsa 30 fs.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Material Kristal Nonlinier Industri dan Kriteria Pemilihan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan enam kristal nonlinier χ⁽²⁾ utama (BBO, LBO, KTP, KDP, LiNbO₃, ZnGeP₂) dari rentang transmisi, d_eff, LIDT, hingga sifat higroskopis.</p>

  <details>
  <summary><h3>A. Keluarga borat: BBO (β-BaB₂O₄) dan LBO (LiB₃O₅)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Keluarga borat: BBO (β-BaB₂O₄) dan LBO (LiB₃O₅)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan BBO (rentang UV luas, d_eff sedang, walk-off besar) terhadap LBO (LIDT tertinggi, NCPM mudah, walk-off kecil).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5A: Keluarga borat: BBO (β-BaB₂O₄) dan LBO (LiB₃O₅).</li>

    <li>Besaran dan konsep utama: BBO, LBO.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BBO (190–3500 nm, d_eff ~2 pm/V, higroskopis ringan); LBO (160–2600 nm, LIDT &gt; 10 GW/cm², tahan lama).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih BBO untuk pulsa ultracepat broadband dan konversi UV dalam (266/213 nm).</li>

    <li>Pilih LBO untuk sistem industri berdaya tinggi 532/355 nm dan NCPM.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hampir seluruh laser industri 532 nm dan 355 nm berdaya puluhan watt memilih pasangan kristal LBO ganda (SHG lalu THG) berkat ketahanan kerusakan permukaan tertinggi di kelasnya. Latihan: sebutkan satu keunggulan BBO atas LBO.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pertumbuhan kristal fluks suhu tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter Bab 4 ke pemilihan material nyata. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kristal BBO di udara sangat lembap tanpa segel oven pemanas sehingga permukaan buram rusak.</p>

  </details>

  <details>
  <summary><h3>B. KDP/DKDP dan KTP untuk energi pulsa besar dan efisiensi tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>KDP/DKDP dan KTP untuk energi pulsa besar dan efisiensi tinggi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas peran KDP yang mampu ditumbuhkan raksasa (ukuran puluhan cm untuk fusi laser NIF) serta KTP (d_eff tinggi untuk laser hijau pointer/medis).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5B: KDP/DKDP dan KTP untuk energi pulsa besar dan efisiensi tinggi.</li>

    <li>Besaran dan konsep utama: KDP, KTP.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>KDP (sangat higroskopis, apertur besar); KTP (d_eff ≈ 3,2 pm/V, gray-tracking pada daya tinggi UV/hijau).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih KDP/DKDP untuk sistem laser joule berapertur lebar (berkas &gt; 5 cm); gunakan KTP hanya pada daya sedang di 532 nm dengan pemantauan efek gray-tracking.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fasilitas fusi laser raksasa NIF menggunakan lempeng kristal DKDP berukuran 40 × 40 cm untuk mengubah 1053 nm (IR) menjadi 351 nm (UV) dengan efisiensi tinggi! Latihan: mengapa KTP tidak ideal untuk laser UV 355 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Penyusunan sel Pockels elektro-optik KDP tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan kristal Bab 5A. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Membersihkan kristal KDP memakai air atau alkohol lembap yang langsung melarutkan permukaannya.</p>

  </details>

  <details>
  <summary><h3>C. Lithium Niobate (LiNbO₃ / PPLN) dan kristal QPM modern</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Lithium Niobate (LiNbO₃ / PPLN) dan kristal QPM modern</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan besar PPLN (d₃₃ ≈ 27 pm/V) untuk OPO/DFG mid-IR serta versi MgO-doped untuk mencegah kerusakan fotorefraktif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5C: Lithium Niobate (LiNbO₃ / PPLN) dan kristal QPM modern.</li>

    <li>Besaran dan konsep utama: Transmisi 0,4–4,5 μm, MgO:PPLN, suhu kerja oven 30–180 °C.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmisi 0,4–4,5 μm; MgO:PPLN (tahan photorefractive); suhu kerja oven 30–180 °C; apertur tipis (0,5–1 mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selalu pilih versi doping MgO (5 mol%) untuk menahan daya hijau/IR tinggi tanpa kerusakan indeks bias.</li>

    <li>Gunakan oven presisi untuk menyetel panjang gelombang keluaran.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kristal MgO:PPLN berpola kipas (fan-out grating) memungkinkan penyetelan kontinu keluaran laser mid-IR dari 2,5 μm hingga 4,5 μm hanya dengan menggeser kristal secara lateral! Latihan: apa kelemahan dimensi fisik kristal PPLN?</p>

  <h4>Batas Cakupan</h4>
  <p>Proses litografi dan poling feroelektrik berada di bidang Teknik Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong aplikasi QPM Bab 4D dan OPO Bab 7B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kristal LiNbO₃ murni tanpa doping MgO pada laser berdaya watt sehingga berkas terbelok akibat efek fotorefraktif.</p>

  </details>

  <details>
  <summary><h3>D. Kristal nonlinier Mid-IR non-oksida: AgGaS₂, AgGaSe₂, dan ZGP</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Kristal nonlinier Mid-IR non-oksida: AgGaS₂, AgGaSe₂, dan ZGP</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan keluarga semikonduktor kalkopirit transparan hingga 10–12 μm untuk konversi DFG/OPO ke daerah sidik jari molekular.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5D: Kristal nonlinier Mid-IR non-oksida: AgGaS₂, AgGaSe₂, dan ZGP.</li>

    <li>Besaran dan konsep utama: ZnGeP₂, AgGaS₂/Se₂, serapan dua-foton..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ZnGeP₂ (ZGP, d_eff ≈ 75 pm/V!, pompa &gt; 2 μm); AgGaS₂/Se₂ (transmisi hingga 12–18 μm); serapan dua-foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan panjang gelombang pompa selalu berada di atas batas serapan dua-foton (mis. pompa ZGP wajib menggunakan laser Ho/Tm 2 μm, bukan 1 μm!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal ZGP memiliki koefisien nonlinier raksasa sekitar 75 pm/V—ratusan kali lebih besar dari KDP—menjadikannya pilihan utama generator laser 3–8 μm untuk aplikasi pengindraan jauh. Latihan: mengapa ZGP tidak bisa dipompa langsung oleh Nd:YAG 1064 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Batas toksisitas manufaktur kristal arsenik/selenida berada di bidang K3 Kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta transmisi hingga mid-IR jauh. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menembakkan laser 1064 nm kuat ke kristal ZGP hingga energi diserap habis dan memicu kerusakan termal seketika.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria seleksi kristal dan ambang kerusakan (LIDT)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Kriteria seleksi kristal dan ambang kerusakan (LIDT)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa pemilihan kristal terpadu: jendela transmisi, d_eff, walk-off, LIDT, stabilitas lingkungan, dan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5E: Kriteria seleksi kristal dan ambang kerusakan (LIDT).</li>

    <li>Besaran dan konsep utama: LIDT, MW/cm² untuk CW), faktor mutu FOM.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LIDT (J/cm² untuk pulsa; MW/cm² untuk CW); faktor mutu FOM = d_eff² / n³; ketahanan kelembapan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Eliminasi kandidat yang menyerap panjang gelombang pompa atau output.</li>

    <li>Bandingkan FOM = d_eff²/n³.</li>

    <li>Periksa batas LIDT pada intensitas fokus aktual dengan faktor aman 2×–3×.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun AgGaS₂ punya d_eff besar, batas LIDT-nya jauh lebih rendah dari LBO sehingga dalam aplikasi berintensitas sangat tinggi LBO tetap unggul jauh secara efisiensi aman. Latihan: susun tabel rekomendasi kristal untuk SHG 1064→532, THG 1064→355, dan DFG→4 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian sertifikasi LIDT ISO 21254 merujuk standar optika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan analisis pencampuran frekuensi Bab 6. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kristal hanya berdasarkan angka d_eff terbesar tanpa memeriksa serapan panjang gelombang dan batas LIDT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pencampuran Frekuensi: SFG, DFG, dan Generasi Harmonik Ketiga (THG)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas konsep SHG menjadi penjumlahan dua frekuensi berbeda (SFG: ω₁+ω₂=ω₃), selisih frekuensi (DFG: ω₃−ω₁=ω₂), serta THG (1064+532→355 nm).</p>

  <details>
  <summary><h3>A. Sum-Frequency Generation (SFG) dan THG bertingkat (1064→355 nm)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Sum-Frequency Generation (SFG) dan THG bertingkat (1064→355 nm)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana laser UV 355 nm industri dihasilkan lewat dua tahap χ⁽²⁾ berurutan (SHG 1064→532 nm, lalu SFG 1064+532→355 nm) karena jauh lebih efisien dari χ⁽³⁾.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6A: Sum-Frequency Generation (SFG) dan THG bertingkat (1064→355 nm).</li>

    <li>Besaran dan konsep utama: ω₃, tahap 1, rasio foton optimal 1:1..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω₃ = ω₁ + ω₂ (1/λ₃ = 1/λ₁ + 1/λ₂); tahap 1 (SHG) + tahap 2 (SFG); rasio foton optimal 1:1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Konversikan sekitar 67% daya pompa 1064 nm ke 532 nm pada kristal pertama (agar rasio jumlah foton 1064 vs 532 tepat 1:1!).</li>

    <li>Campurkan keduanya di kristal SFG kedua untuk menghasilkan 355 nm.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tahap kedua 1064 + 532 → 355 nm, pencampuran rasio energi 1:2 (33% IR + 67% hijau) menghasilkan kesetaraan jumlah foton 1:1 sehingga efisiensi konversi total ke UV bisa melampaui 50%! Latihan: hitung panjang gelombang SFG bila 1064 nm dicampur dengan 800 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi spektroskopi permukaan SFG dibahas terpisah di cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.7. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksimalkan konversi SHG tahap pertama hingga 95% (menyisakan terlalu sedikit foton 1064 nm untuk tahap SFG).</p>

  </details>

  <details>
  <summary><h3>B. Difference-Frequency Generation (DFG) untuk laser Mid-IR &amp; THz</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Difference-Frequency Generation (DFG) untuk laser Mid-IR &amp; THz</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme dua berkas masuk (ω₃ dan ω₁) saling berinteraksi menghasilkan gelombang selisih (ω₂ = ω₃ − ω₁) sembari memperkuat ω₁!</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6B: Difference-Frequency Generation (DFG) untuk laser Mid-IR &amp; THz.</li>

    <li>Besaran dan konsep utama: ω₂, syarat kekekalan energi &amp; momentum, amplifikasi foton sinyal.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω₂ = ω₃ − ω₁; syarat kekekalan energi &amp; momentum; amplifikasi foton sinyal; sumber tunable mid-IR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan pompa ω₃ kuat dan sinyal ω₁ lemah secara kolinear.</li>

    <li>Penuhi Δk = k₃ − k₁ − k₂ =.</li>

    <li>Kumpulkan gelombang idler ω₂ berfrekuensi jauh lebih rendah.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pencampuran laser 1064 nm dengan laser tunable 1300–1600 nm di dalam kristal PPLN membangkitkan radiasi mid-IR 3,1–5,8 μm yang sangat tajam untuk deteksi jejak gas metana dan CO₂. Latihan: hitung λ idler bila λ pompa = 1064 nm dan λ sinyal = 1550 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail sumber THz pulsa femtosekon (optical rectification) disinggung pada Bab 12C.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan relasi Manley–Rowe Bab 2E secara langsung. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah arah vektor k pada pencocokan momentum DFG (k₂ = k₃ − k₁, bukan k₃ + k₁).</p>

  </details>

  <details>
  <summary><h3>C. Fourth-Harmonic Generation (FHG: 266 nm) dan UV dalam</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Fourth-Harmonic Generation (FHG: 266 nm) dan UV dalam</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penggandaan berulang dari hijau 532 nm ke UV 266 nm memakai BBO atau CLBO, termasuk tantangan serapan dua-foton dan degradasi kristal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6C: Fourth-Harmonic Generation (FHG: 266 nm) dan UV dalam.</li>

    <li>Besaran dan konsep utama: 532 nm → 266 nm, kristal BBO/CLBO, batas transmisi UV dalam.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>532 nm → 266 nm; kristal BBO/CLBO; batas transmisi UV dalam (&lt; 200 nm pada KBBF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan kristal berbatas serapan jauh di bawah 266 nm.</li>

    <li>Jaga aliran udara kering/nitrogen agar tidak menyerap UV.</li>

    <li>Geser posisi berkas periodik (crystal shifting) bila muncul kerusakan warna UV.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser 266 nm banyak dimanfaatkan untuk inspeksi cacat permukaan wafer semikonduktor dan spektroskopi Raman UV bebas fluoresensi. Latihan: hitung frekuensi harmonik keempat dari laser Nd:YAG 1064 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Generasi harmonik tinggi gas mulia (HHG) melampaui 100 nm dibahas di Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rantai harmonik 1064→532→355→266 nm. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lensa kaca borosilikat BK7 standar pada keluaran UV 266 nm yang langsung menyerap habis sinarnya.</p>

  </details>

  <details>
  <summary><h3>D. Optical Rectification (OR) untuk pembangkitan pulsa Terahertz</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Optical Rectification (OR) untuk pembangkitan pulsa Terahertz</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kasus batas DFG ketika selisih frekuensi antar-komponen warna di dalam satu pulsa femtosekon menghasilkan radiasi elektromagnetik 0,1–10 THz.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6D: Optical Rectification (OR) untuk pembangkitan pulsa Terahertz.</li>

    <li>Besaran dan konsep utama: P_DC/THz ∝ χ⁽²⁾|E, kristal ZnTe, GaP, LiNbO₃, deteksi elektro-optik..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_DC/THz ∝ χ⁽²⁾|E(t)|²; kristal ZnTe, GaP, LiNbO₃ (tilted pulse front); deteksi elektro-optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Fokuskan pulsa femtosekon ke kristal EO (mis. ZnTe).</li>

    <li>Cocokkan kecepatan grup optik (v_g) terhadap kecepatan fase THz (v_φ,THz).</li>

    <li>Kumpulkan gelombang THz dengan cermin parabolik emas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembangkitan THz berbasis LiNbO₃ miring (tilted pulse front) mampu memancarkan energi pulsa puluhan mikrojoule pada frekuensi 1 THz untuk pencitraan keamanan dan spektroskopi semikonduktor. Latihan: mengapa kaca biasa tidak cocok untuk membangkitkan THz lewat OR?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain antena fotokonduktif (PCA) THz dibahas pada rumpun Fotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan efek DC pada osilator anharmonik Bab 1B ke aplikasi nyata. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap optical rectification hanya menghasilkan tegangan statis DC murni pada pulsa laser berdurasi singkat.</p>

  </details>

  <details>
  <summary><h3>E. Up-conversion deteksi inframerah ke kamera terlihat</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Up-conversion deteksi inframerah ke kamera terlihat</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan SFG untuk menggeser foton inframerah lemah (sulit dideteksi) ke panjang gelombang tampak agar dapat dipotret oleh kamera silikon CMOS/CCD murah berderau rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6E: Up-conversion deteksi inframerah ke kamera terlihat.</li>

    <li>Besaran dan konsep utama: Single-photon up-conversion, pompa kuat IR jauh, efisiensi kuantum konversi tinggi.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Single-photon up-conversion; pompa kuat IR jauh; efisiensi kuantum konversi tinggi; kamera Si (400–1000 nm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Campurkan sinyal lemah mid-IR dengan pompa CW kuat di dalam kristal PPLN.</li>

    <li>Saring habis sisa cahaya pompa.</li>

    <li>Tangkap citra terkonversi di sensor silikon standar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknologi pencitraan up-conversion memungkinkan deteksi gas industri dan pencitraan kuantum mid-IR dengan sensitivitas jauh melebihi kamera termal InSb/MCT berpendingin kriogenik. Latihan: hitung λ hasil konversi bila sinyal 3,4 μm dicampur pompa 1,064 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian optika pencitraan resolusi sub-difraksi tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mengantar ke penguatan parametrik Bab 7. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan filter pemisah cahaya pompa sehingga jutaan foton pompa menyilaukan dan merusak sensor CMOS.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Optical Parametric Amplification (OPA) dan Oscillator (OPO)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembangkitan cahaya laser yang panjang gelombangnya dapat disetel sangat luas (tunable) dari UV hingga mid-IR menggunakan penguatan parametrik χ⁽²⁾.</p>

  <details>
  <summary><h3>A. Prinsip dasar OPA: penguatan sinyal dan penciptaan idler</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Prinsip dasar OPA: penguatan sinyal dan penciptaan idler</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana satu foton pompa kuat terbelah secara terstimulasi menjadi satu foton sinyal dan satu foton idler di bawah syarat ω_p = ω_s + ω_i.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7A: Prinsip dasar OPA: penguatan sinyal dan penciptaan idler.</li>

    <li>Besaran dan konsep utama: Penguatan eksponensial G, titik degenerasi, tanpa inversi populasi..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan eksponensial G = cosh²(gL); titik degenerasi (ω_s = ω_i = ω_p/2); tanpa inversi populasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan pompa dan sinyal tiba serentak secara ruang dan waktu di kristal.</li>

    <li>Penuhi kondisi Δk =.</li>

    <li>Setel panjang gelombang keluaran dengan memutar sudut kristal atau mengubah suhunya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sistem laser pompa tunggal 800 nm yang mengumpan OPA modern sanggup menyetel panjang gelombang keluaran secara kontinu dari 240 nm (UV) hingga melampaui 20 μm (IR jauh)! Latihan: hitung λ idler saat pompa 532 nm menghasilkan sinyal 800 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan terhadap sistem OPCPA daya puncak petawatt diulas pada Buku 29 Bab 7E.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.8 &amp; Saleh &amp; Teich (2019), Ch. 21. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kristal OPA menyimpan panas dan energi seperti batang penguat laser inversi populasi biasa.</p>

  </details>

  <details>
  <summary><h3>B. Optical Parametric Oscillator (OPO): SRO vs DRO</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Optical Parametric Oscillator (OPO): SRO vs DRO</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan OPO beresonansi tunggal (Singly Resonant: hanya sinyal dipantulkan) terhadap beresonansi ganda (Doubly Resonant: sinyal &amp; idler dipantulkan).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7B: Optical Parametric Oscillator (OPO): SRO vs DRO.</li>

    <li>Besaran dan konsep utama: Ambang daya pompa SRO, penyetelan kontinu..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang daya pompa SRO (lebih tinggi, stabil) vs DRO (rendah, sensitif kluster mode); penyetelan kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih SRO untuk kestabilan operasional dan kemudahan penyetelan panjang gelombang di laboratorium.</li>

    <li>Pilih DRO hanya ketika daya pompa CW sangat terbatas dan kontrol stabilisasi rongga presisi tersedia.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>OPO beresonansi tunggal (SRO) berbahan PPLN yang dipompa laser fiber 1064 nm mampu menghasilkan radiasi kontinu multi-watt yang mudah disetel di rentang 2,5–4,5 μm tanpa lompatan mode liar. Latihan: sebutkan satu keunggulan dan satu kelemahan DRO dibanding SRO.</p>

  <h4>Batas Cakupan</h4>
  <p>Stabilisasi frekuensi tunggal Pound-Drever-Hall dibahas pada Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan OPA Bab 7A. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cermin rongga OPO standar harus memantulkan panjang gelombang pompa (padahal pompa cukup sekali lewat).</p>

  </details>

  <details>
  <summary><h3>C. Optical Parametric Generation (OPG) dan titik degenerasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Optical Parametric Generation (OPG) dan titik degenerasi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penguatan spontan vakum kuantum (SPDC) pada intensitas sangat tinggi tanpa sinyal benih maupun rongga cermin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7C: Optical Parametric Generation (OPG) dan titik degenerasi.</li>

    <li>Besaran dan konsep utama: Spontaneous Parametric Down-Conversion, pasangan foton terbelit, pelebaran pita di sekitar degenerasi..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spontaneous Parametric Down-Conversion (SPDC); pasangan foton terbelit (entanglement); pelebaran pita di sekitar degenerasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan pulsa pompa sangat kuat (GW/cm²).</li>

    <li>Biarkan derau vakum kuantum memperkuat dirinya sendiri (OPG).</li>

    <li>Manfaatkan titik degenerasi (λ_s = λ_i = 2λ_p) untuk lebar pita ekstrem.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada intensitas rendah, proses yang sama persis (SPDC) merupakan sumber utama pasangan foton terbelit kuantum untuk eksperimen komputasi dan kriptografi kuantum! Latihan: hitung lebar spektrum alami yang selalu paling lebar di dekat titik degenerasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksperimen ketidaksamaan Bell optika kuantum dibahas pada buku Optika Kuantum terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong jembatan menuju optika kuantum di Bab 12. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sumber OPG memiliki koherensi temporal serapi osilator laser benih.</p>

  </details>

  <details>
  <summary><h3>D. Kurva tuning OPA/OPO terhadap sudut dan suhu kristal</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Kurva tuning OPA/OPO terhadap sudut dan suhu kristal</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca grafik hubungan sudut potong θ atau suhu T terhadap pasangan panjang gelombang (λ_signal, λ_idler) guna merancang jendela penyetelan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7D: Kurva tuning OPA/OPO terhadap sudut dan suhu kristal.</li>

    <li>Besaran dan konsep utama: Tuning curve, titik balik, pemisahan dikroik sinyal vs idler..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tuning curve; titik balik (retracing point) untuk bandwidth lebar; pemisahan dikroik sinyal vs idler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Cari persamaan Sellmeier kristal pada dua sumbu polarisasi.</li>

    <li>Pecahkan Δk(θ, λ_s) = 0 secara numerik untuk tiap λ_s.</li>

    <li>Plotkan kurva ganda sinyal dan idler terhadap sudut θ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva tuning BBO yang dipompa 800 nm, daerah di mana kemiringan dλ/dθ menjadi vertikal memungkinkan pembangkitan pulsa super-pendek broadband &lt; 20 fs (NOPA). Latihan: mengapa pemisahan sinyal–idler makin mudah bila jauh dari titik degenerasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik ray tracing NOPA tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep phase matching Bab 4A dan 4C. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang optik cermin biasa yang memotong separuh rentang penyetelan kurva tuning OPO.</p>

  </details>

  <details>
  <summary><h3>E. Noncollinear OPA (NOPA) untuk pulsa ultra-pendek &lt; 10 fs</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Noncollinear OPA (NOPA) untuk pulsa ultra-pendek &lt; 10 fs</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sudut non-kolinear kecil α antara berkas pompa dan sinyal agar kecepatan grup sinyal dan idler saling cocok di seluruh spektrum ratusan nanometer!</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7E: Noncollinear OPA (NOPA) untuk pulsa ultra-pendek &lt; 10 fs.</li>

    <li>Besaran dan konsep utama: Sudut non-kolinear α, pencocokan v_g,signal, pulsa sub-10 fs tampak..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut non-kolinear α (~2°–4° pada BBO); pencocokan v_g,signal = v_g,idler·cos Ω; pulsa sub-10 fs tampak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih sudut α tepat antara pompa dan sinyal agar lebar pita penguatan melebar ekstrem.</li>

    <li>Gunakan cermin chirped untuk mengompresi pulsa keluaran.</li>

    <li>Dapatkan pulsa terpendek yang dapat disetel di cahaya tampak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>NOPA berbahan BBO yang dipompa laser 400 nm (SHG Ti:Sapphire) menjadi instrumen andalan laboratorium spektroskopi ultracepat untuk menghasilkan pulsa &lt; 10 fs di rentang 500–750 nm. Latihan: sebutkan kerugian geometris kecil akibat berkas non-kolinear (angular chirp pada idler).</p>

  <h4>Batas Cakupan</h4>
  <p>Kompresi akhir menggunakan prism/chirped mirror merujuk pada Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menghubungkan kembali ke teknik kompresi Buku 29. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan berkas idler keluar dari NOPA bebas angular chirp seperti berkas sinyalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Optika Nonlinier Orde Tiga (χ⁽³⁾): THG dan Self-Focusing</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas efek nonlinier χ⁽³⁾ yang berlaku di SEMUA material (termasuk gas, cairan, dan kaca): THG langsung, self-focusing, filamentasi, serta teknik pengukuran Z-scan.</p>

  <details>
  <summary><h3>A. Generasi Harmonik Ketiga (THG) langsung via χ⁽³⁾</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Generasi Harmonik Ketiga (THG) langsung via χ⁽³⁾</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penggabungan serentak tiga foton ω → 3ω di dalam medium isotropik (kaca, gas, cairan) tanpa syarat ketiadaan pusat inversi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8A: Generasi Harmonik Ketiga (THG) langsung via χ⁽³⁾.</li>

    <li>Besaran dan konsep utama: P⁽³⁾, I_3ω ∝, pemfokusan ketat pada batas antarmuka.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P⁽³⁾(3ω) = ε₀χ⁽³⁾E³(ω); I_3ω ∝ (χ⁽³⁾)²·I_ω³; pemfokusan ketat pada batas antarmuka (efek Gouy phase).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan berkas berintensitas sangat tinggi (GW/cm²–TW/cm²).</li>

    <li>Perhatikan pergeseran fasa Gouy (π) yang membatalkan sinyal THG di dalam medium homogen sempurna.</li>

    <li>Manfaatkan antarmuka atau mikroskopi THG untuk mendapatkan sinyal kuat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam mikroskopi biologi tanpa pewarna (label-free THG microscopy), sinyal harmonik ketiga muncul terang tepat di batas membran sel dan tetesan lipid karena perubahan mendadak suseptibilitas χ⁽³⁾. Latihan: mengapa efisiensi THG curah di dalam kaca seragam dengan fokus ketat hampir nol?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi pencitraan medis klinis berada di bidang 05 KEDOKTERAN.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.10 &amp; Ch. 4.1. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira THG hanya bisa terjadi di dalam kristal berstruktur asimetris seperti SHG.</p>

  </details>

  <details>
  <summary><h3>B. Self-focusing Kerr dan daya kritis Townes (P_cr)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Self-focusing Kerr dan daya kritis Townes (P_cr)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa berkas laser Gaussian menciptakan lensa cembung di dalam medium (n₂ &gt; 0) yang meruntuhkan berkas sendiri apabila dayanya melampaui daya kritis P_cr.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8B: Self-focusing Kerr dan daya kritis Townes (P_cr).</li>

    <li>Besaran dan konsep utama: P_cr, tidak bergantung ukuran diameter berkas!, bencana kerusakan kaca..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_cr = (3,77 λ₀²) / (8π n₀ n₂) (W); tidak bergantung ukuran diameter berkas!; bencana kerusakan kaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung P_cr untuk material optik (udara, kaca, kristal).</li>

    <li>Bandingkan daya puncak pulsa P_peak terhadap P_cr.</li>

    <li>Jika P_peak &gt; P_cr, perlebar/regangkan pulsa atau kurangi panjang kaca.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kaca silika di λ = 800 nm (n₀ = 1,45, n₂ = 2,6×10⁻²⁰ m²/W), daya kritis hanya P_cr ≈ 2,5 MW! Di udara bebas (n₂ ≈ 3×10⁻²³ m²/W), P_cr ≈ 3,2 GW. Latihan: hitung P_cr kaca silika pada λ = 1030 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketidakstabilan pemecahan berkas filamen (small-scale self-focusing) diulas pada Bab 8C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas fundamental sistem CPA (Buku 29) sesuai Boyd (2020), Ch. 7.1. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghindari self-focusing hanya dengan memperbesar ukuran lensa/berkas (P_cr murni bergantung daya total P, bukan intensitas I!).</p>

  </details>

  <details>
  <summary><h3>C. Filamentasi laser femtosekon di udara terbuka</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Filamentasi laser femtosekon di udara terbuka</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan keseimbangan dinamis antara pemfokusan Kerr dan pembelokan plasma (plasma defocusing) yang memungkinkan pulsa terawatt membentuk kanal cahaya tipis sepanjang puluhan meter.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8C: Filamentasi laser femtosekon di udara terbuka.</li>

    <li>Besaran dan konsep utama: Ionisasi multiphoton udara, indeks bias plasma negatif, kanal plasma self-guiding..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ionisasi multiphoton udara; indeks bias plasma negatif (Δn = −n_e/2n_c); kanal plasma self-guiding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lampaui daya kritis udara (~3 GW).</li>

    <li>Saat berkas menguncup, intensitas mencapai ~5×10¹³ W/cm² dan mengionisasi udara.</li>

    <li>Plasma melebarkan berkas kembali hingga berulang stabil sepanjang jalur.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Filamentasi udara memungkinkan penciptaan kanal konduktif pendek yang pernah diuji di puncak gunung untuk memicu dan mengarahkan sambaran petir atmosfer secara terkendali! Latihan: sebutkan dua gaya optik yang saling menyeimbangkan di dalam filamen.</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika plasma detail dari indeks bias negatif merujuk pada Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara menarik Buku 24 (Petir), Buku 26 (Plasma), dan Buku 30 (Optika Nonlinier). <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pulsa terawatt di udara akan memfokus menjadi satu titik energi tak terhingga.</p>

  </details>

  <details>
  <summary><h3>D. Teknik Z-scan untuk mengukur nilai n₂ dan absorpsi dua-foton (β)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Teknik Z-scan untuk mengukur nilai n₂ dan absorpsi dua-foton (β)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan metode eksperimen sederhana menggeser sampel tipis melewati titik fokus lensa (sumbu Z) dengan celah apertur untuk menentukan tanda dan besar n₂.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8D: Teknik Z-scan untuk mengukur nilai n₂ dan absorpsi dua-foton (β).</li>

    <li>Besaran dan konsep utama: Closed-aperture Z-scan, open-aperture Z-scan, selisih ΔT_p-v..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Closed-aperture Z-scan (n₂, puncak–lembah); open-aperture Z-scan (absorpsi dua-foton β); selisih ΔT_p-v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rekam transmisi daya melalui sampel saat digeser dari −Z ke +Z.</li>

    <li>Pola lembah-lalu-puncak menandakan n₂ &gt; 0 (self-focusing); puncak-lalu-lembah menandakan n₂ &lt;.</li>

    <li>Hitung n₂ dari ΔT_p-v.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran Z-scan adalah metode standar internasional untuk mengkarakterisasi cepat kaca optik baru, polimer, dan material 2D graphene pada panjang gelombang laser tertentu. Latihan: sebutkan fungsi utama menghapus apertur (open-aperture) saat Z-scan.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur koreksi termal pada laser repetisi tinggi tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 4.1. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek pemanasan termal akumulatif saat memakai laser CW atau MHz yang meniru sinyal n₂ palsu.</p>

  </details>

  <details>
  <summary><h3>E. Absorpsi dua-foton (TPA) dan pembatasan optik (optical limiting)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Absorpsi dua-foton (TPA) dan pembatasan optik (optical limiting)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagian imajiner suseptibilitas χ⁽³⁾ yang memicu penyerapan proporsional kuadrat intensitas (dI/dz = −αI − βI²).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8E: Absorpsi dua-foton (TPA) dan pembatasan optik (optical limiting).</li>

    <li>Besaran dan konsep utama: Koefisien TPA β, syarat 2ħω ≥ E_g semikonduktor, optical limiter pelindung sensor..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien TPA β (cm/GW); syarat 2ħω ≥ E_g semikonduktor; optical limiter pelindung sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan energi foton tunggal terhadap celah pita material E_g.</li>

    <li>Gunakan material dengan TPA tinggi pada pulsa kuat untuk memotong otomatis lonjakan daya berbahaya (optical limiting).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kaca semikonduktor atau kristal yang transparan pada cahaya biasa menjadi menyerap kuat terhadap pulsa laser berbahaya berintensitas GW/cm², melindungi mata dan kamera satelit. Latihan: hitung transmisi melalui pelat 1 mm bila β = 5 cm/GW dan I₀ = 1 GW/cm².</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi mikroskopi fluoresensi dua-foton dibahas pada Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan melengkapi gambaran penuh bagian riil serta imajiner χ⁽³⁾. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira material transparan terhadap cahaya rendah otomatis tetap transparan terhadap pulsa femtosekon berintensitas ekstrem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Konversi Nonlinier dalam Rezim Pulsa Ultracepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tantangan khusus ketika memproses pulsa femtosekon di dalam kristal nonlinier: perbedaan kecepatan grup (GVM), temporal walk-off, dan konversi super-lebar.</p>

  <details>
  <summary><h3>A. Group Velocity Mismatch (GVM) dan temporal walk-off</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Group Velocity Mismatch (GVM) dan temporal walk-off</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih waktu tempuh antara pulsa fundamental (ω) dan pulsa harmonik (2ω) di dalam kristal akibat dispersi indeks bias grup.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9A: Group Velocity Mismatch (GVM) dan temporal walk-off.</li>

    <li>Besaran dan konsep utama: GVM δ, panjang interaksi temporal L_t.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GVM δ = 1/v_g(ω) − 1/v_g(2ω) (fs/mm); panjang interaksi temporal L_t = τ_p / |δ|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung v_g untuk λ fundamental dan λ harmonik dari Sellmeier.</li>

    <li>Tentukan δ (fs/mm).</li>

    <li>Batasi ketebalan kristal L ≤ L_t agar kedua pulsa tidak berpisah meninggalkan satu sama lain.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kristal BBO untuk SHG 800→400 nm, GVM mencapai δ ≈ 194 fs/mm! Untuk pulsa τ_p = 50 fs, panjang interaksi hanya L_t = 50/194 ≈ 0,26 mm—kristal tebal hanya melebarkan pulsa biru! Latihan: hitung tebal maksimum BBO agar pulsa 100 fs tidak terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi GVM pada pulsa panjang nanosekon biasanya dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori dispersi Buku 29 Bab 2 dengan efisiensi SHG Buku 30. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kristal sepanjang 10 mm untuk menggandakan pulsa 40 fs lalu bingung mengapa pulsa keluaran melebar menjadi 2 pikosekon.</p>

  </details>

  <details>
  <summary><h3>B. Pelebaran spektrum dan kompresi pulsa harmonik</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pelebaran spektrum dan kompresi pulsa harmonik</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana ketebalan kristal yang melampaui L_t menyaring lebar pita harmonik dan membentuk pulsa persegi panjang berdurasi δ·L.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9B: Pelebaran spektrum dan kompresi pulsa harmonik.</li>

    <li>Besaran dan konsep utama: Durasi akhir ≈ δ·L, penyempitan spektrum sinc², trade-off efisiensi vs durasi..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi akhir ≈ δ·L; penyempitan spektrum sinc²; trade-off efisiensi vs durasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi lebar pita penerimaan spektral Δλ (Bab 4E).</li>

    <li>Gunakan kristal tipis (0,1–0,3 mm) bila prioritas utama adalah menjaga durasi pulsa ultracepat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti kristal BBO 2 mm ke BBO 0,2 mm memangkas sedikit daya keluaran tetapi mengembalikan durasi pulsa biru dari 380 fs menjadi tepat 55 fs! Latihan: mengapa lebar spektrum harmonik dapat menyempit meski pulsa fundamental lebar?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembentukan pulsa pra-chirped sebelum SHG (sum-frequency chirped) diulas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan acceptance bandwidth Bab 4E. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira durasi pulsa harmonik kedua selalu otomatis lebih pendek sebesar faktor 1/√2 di setiap ketebalan kristal.</p>

  </details>

  <details>
  <summary><h3>C. Efek kaskade χ⁽²⁾:χ⁽²⁾ sebagai pengganti χ⁽³⁾ efektif</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Efek kaskade χ⁽²⁾:χ⁽²⁾ sebagai pengganti χ⁽³⁾ efektif</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana proses SHG diikuti konversi balik DFG pada Δk ≠ 0 kecil meniru pergeseran fase nonlinier n₂ (baik positif maupun negatif!).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9C: Efek kaskade χ⁽²⁾:χ⁽²⁾ sebagai pengganti χ⁽³⁾ efektif.</li>

    <li>Besaran dan konsep utama: n₂,eff ∝ −d_eff² / Δk, kompresi soliton pada dispersi normal, tanda n₂ dapat diatur sudut kristal..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n₂,eff ∝ −d_eff² / Δk; kompresi soliton pada dispersi normal; tanda n₂ dapat diatur sudut kristal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Atur kristal sedikit miring keluar dari Δk =.</li>

    <li>Pilih tanda Δk positif atau negatif untuk memilih tanda n₂,eff yang diinginkan.</li>

    <li>Manfaatkan untuk mode-locking atau kompresi pulsa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Efek kaskade χ⁽²⁾:χ⁽²⁾ mampu menghasilkan nilai n₂,eff negatif besar di dalam kristal BBO sehingga memungkinkan kompresi pulsa soliton langsung pada panjang gelombang dispersi normal! Latihan: sebutkan satu keunggulan n₂,eff kaskade dibanding n₂ kaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis persamaan dua-gelombang kaskade lanjut dibahas di literatur riset.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan jembatan unik antara nonlinieritas orde dua dan orde tiga. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tanda indeks bias nonlinier n₂ selalu positif di seluruh kondisi kristal nonlinier.</p>

  </details>

  <details>
  <summary><h3>D. Pencocokan kecepatan grup pada NOPA broadband</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pencocokan kecepatan grup pada NOPA broadband</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa geometri non-kolinear mampu menyamakan proyeksi kecepatan grup sinyal dan idler untuk menopang pulsa &lt; 10 fs.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9D: Pencocokan kecepatan grup pada NOPA broadband.</li>

    <li>Besaran dan konsep utama: Syarat v_g,s, lebar pita &gt; 100 THz, kestabilan penyelarasan sudut..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat v_g,s = v_g,i·cos Ω; lebar pita &gt; 100 THz; kestabilan penyelarasan sudut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kalkulator geometri vektor k untuk menentukan sudut tepat antara berkas pompa dan sinyal pada kristal BBO/LBO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menjaga proyeksi vektor kecepatan grup sejajar, NOPA mampu menguatkan pulsa lebih dari setengah oktaf spektrum secara serentak tanpa distorsi GVM berat. Latihan: sebutkan satu kelemahan teknis penyelarasan NOPA.</p>

  <h4>Batas Cakupan</h4>
  <p>Sudah dikenalkan secara arsitektural pada Bab 7E.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis temporal pada Bab 9A. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dispersi tinggi dari optik lensa pasca-NOPA sehingga pulsa tetap terukur lebar.</p>

  </details>

  <details>
  <summary><h3>E. Cross-Polarized Wave Generation (XPW) untuk kontras pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Cross-Polarized Wave Generation (XPW) untuk kontras pulsa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas pemakaian kristal χ⁽³⁾ anisotropik (seperti BaF₂) di antara dua polarizer silang untuk memfilter bersih pedestal pra-pulsa pada sistem CPA.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9E: Cross-Polarized Wave Generation (XPW) untuk kontras pulsa.</li>

    <li>Besaran dan konsep utama: I_XPW ∝ I_in³, efisiensi 10%–20%, tanpa pergeseran panjang gelombang..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_XPW ∝ I_in³ (peningkatan kontras pangkat tiga!); efisiensi 10%–20%; tanpa pergeseran panjang gelombang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Letakkan kristal BaF₂ tipis di antara polarizer masukan dan keluaran bersilang 90°.</li>

    <li>Puncak pulsa kuat memutar polarisasi dan lolos sementara latar lemah terblokir habis.</li>

    <li>Ukur lonjakan rasio kontras hingga 10¹⁰.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tahap XPW sederhana mampu meningkatkan rasio kontras temporal pulsa femtosekon sebesar 3–4 orde besaran sekaligus sedikit memperlebar spektrum untuk kompresi lebih pendek! Latihan: mengapa proses XPW membutuhkan energi masukan yang stabil?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung pembersih pulsa sistem petawatt dibahas di Buku 29 Bab 7C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan aplikasi nonlinier ultracepat kelas dunia. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan polarizer murahan ber-extinction ratio rendah (&lt; 10³) yang membocorkan latar pra-pulsa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Hamburan Nonlinier Terstimulasi: SRS dan SBS</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas interaksi nonlinier antara gelombang optik dengan getaran kisi molekul (Raman/SRS) dan gelombang akustik (Brillouin/SBS).</p>

  <details>
  <summary><h3>A. Hamburan Raman Terstimulasi (SRS) dan pergeseran Stokes</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Hamburan Raman Terstimulasi (SRS) dan pergeseran Stokes</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan hamburan elastis Rayleigh dari hamburan inelastis Raman yang menggeser frekuensi cahaya keluar sebesar frekuensi vibrasi molekul (ω_S = ω_p − Ω_R).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10A: Hamburan Raman Terstimulasi (SRS) dan pergeseran Stokes.</li>

    <li>Besaran dan konsep utama: Stokes shift Ω_R, 39,9 THz di berlian), anti-Stokes.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stokes shift Ω_R (13,2 THz di silika; 39,9 THz di berlian); anti-Stokes; penguatan Raman g_R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi frekuensi vibrasi dominan medium.</li>

    <li>Hitung panjang gelombang Stokes dari 1/λ_S = 1/λ_p − ν_R/c.</li>

    <li>Evaluasi ambang daya SRS pada kristal/serat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser Raman berlian modern memanfaatkan pergeseran vibrasi raksasa berlian (1332 cm⁻¹ / 39,9 THz) untuk mengubah laser 1064 nm menjadi 1240 nm berdaya ratusan watt dengan kualitas berkas menakjubkan. Latihan: hitung λ Stokes pertama bila pompa 532 nm melewati berlian (1332 cm⁻¹).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan SRS untuk identifikasi kimia diulas di cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 10.2–10.3 &amp; Agrawal (2019), Ch. 8. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira SRS menuntut pencocokan fasa kritis sudut kristal seperti SHG (SRS otomatis cocok fasa!).</p>

  </details>

  <details>
  <summary><h3>B. CARS (Coherent Anti-Stokes Raman Scattering)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>CARS (Coherent Anti-Stokes Raman Scattering)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penggabungan tiga gelombang (2ω_p − ω_S = ω_AS) yang menghasilkan sinyal anti-Stokes koheren jutaan kali lebih terang untuk pencitraan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10B: CARS (Coherent Anti-Stokes Raman Scattering).</li>

    <li>Besaran dan konsep utama: ω_AS, resonansi vibrasi Ω_R, pencitraan biologi bebas pewarna..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_AS = 2ω_p − ω_S; resonansi vibrasi Ω_R = ω_p − ω_S; pencitraan biologi bebas pewarna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Setel selisih dua warna laser (pump dan Stokes) tepat sama dengan frekuensi ikatan C–H/O–H molekul target.</li>

    <li>Kumpulkan sinyal biru-tergeser ω_AS secara koheren.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikroskopi CARS sanggup merekam video real-time pergerakan lipid dan obat di dalam sel hidup tanpa perlu menyuntikkan zat pewarna fluoresensi asing. Latihan: sebutkan perbedaan arah pergeseran warna Stokes vs anti-Stokes.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi latar non-resonan biologis berada di ranah Biofotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi positif dari proses FWM χ⁽³⁾ resonan. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal anti-Stokes selalu muncul lebih kuat dari sinyal Stokes dalam hamburan spontan suhu ruang.</p>

  </details>

  <details>
  <summary><h3>C. Hamburan Brillouin Terstimulasi (SBS) dan pemantulan balik</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Hamburan Brillouin Terstimulasi (SBS) dan pemantulan balik</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan interaksi cahaya dengan gelombang akustik suara yang memantulkan hampir 100% daya laser narrow-linewidth kembali ke sumbernya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10C: Hamburan Brillouin Terstimulasi (SBS) dan pemantulan balik.</li>

    <li>Besaran dan konsep utama: Pergeseran Brillouin Ω_B, ambang daya SBS sangat rendah untuk CW sempit..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran Brillouin Ω_B (~11 GHz di silika 1550 nm); ambang daya SBS sangat rendah untuk CW sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa lebar garis laser (Δν): bila Δν lebih sempit dari lebar pita Brillouin (~30–50 MHz), SBS sangat mudah muncul.</li>

    <li>Perlebar garis laser (phase dithering) atau pendekkan serat untuk menekan SBS.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sistem serat optik CW berlebar garis sempit (&lt; 10 MHz), SBS bisa memantulkan lebih dari 90% daya laser kembali pada daya hanya beberapa miliwatt hingga membakar isolator sumber! Latihan: mengapa pulsa ultra-pendek femtosekon hampir kebal terhadap SBS?</p>

  <h4>Batas Cakupan</h4>
  <p>Sensor suhu dan regangan terdistribusi serat optik (BOTDA) diulas pada Fotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 9.2 &amp; Agrawal (2019), Ch. 9. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara pergeseran Raman (skala THz, ke arah maju/mundur) dan Brillouin (skala GHz, khusus pantul mundur).</p>

  </details>

  <details>
  <summary><h3>D. Phase Conjugation (OPC) berbasis SBS untuk koreksi aberasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Phase Conjugation (OPC) berbasis SBS untuk koreksi aberasi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana cermin konjugasi fasa (Phase Conjugate Mirror) memantulkan kembali muka gelombang terdistorsi sehingga kembali rata sempurna melewati kaca pengabur.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10D: Phase Conjugation (OPC) berbasis SBS untuk koreksi aberasi.</li>

    <li>Besaran dan konsep utama: E_reflected ∝ E_incident*, koreksi otomatis aberasi termal penguat, SBS cell berisi CS₂/FC-72..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_reflected ∝ E_incident*; koreksi otomatis aberasi termal penguat; SBS cell berisi CS₂/FC-72.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lewatkan berkas bersih melewati medium pengganggu.</li>

    <li>Pantulkan di dalam sel SBS konjugasi fasa.</li>

    <li>Lewatkan kembali berkas melalui medium pengganggu yang sama hingga distorsi terhapus.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Konjugasi fasa SBS dipakai dalam penguat laser energi tinggi multi-lintasan untuk menghilangkan lensa termal dan menjaga kualitas berkas mendekati batas difraksi. Latihan: sebutkan perbedaan sifat pantul cermin datar biasa vs cermin konjugasi fasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi FWM photorefractive untuk OPC dibahas pada literatur riset.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi positif hamburan Brillouin Bab 10C. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pantulan konjugasi fasa dapat mengoreksi gangguan yang berubah jauh lebih cepat dari waktu tempuh bolak-balik cahaya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan menyeluruh: SRS vs SBS vs SHG</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Perbandingan menyeluruh: SRS vs SBS vs SHG</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan lima sumbu: mekanisme mikroskopis, besaran pergeseran frekuensi, syarat phase matching, arah rambat, dan ketergantungan lebar pita.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10E: Perbandingan menyeluruh: SRS vs SBS vs SHG.</li>

    <li>Besaran dan konsep utama: SRS, SBS, SHG.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SRS (THz, optik fonon); SBS (GHz, akustik fonon, mundur); SHG (ω→2ω, χ⁽²⁾, wajib PM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bagan matriks ini untuk langsung mengenali sumber puncak parasit baru yang tiba-tiba muncul di penganalisis spektrum (OSA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika di laser 1064 nm muncul puncak baru di 1117 nm (+13,2 THz), itu pasti SRS; jika daya maju terpotong dan daya pantul balik melonjak di ~1064,06 nm, itu SBS; jika muncul cahaya hijau 532 nm, itu SHG. Latihan: identifikasi penyebab ketiga gejala spektrum tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Hamburan Compton foton–elektron bebas berada di Fisika Nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 secara terintegrasi. <strong>Sumber:</strong> Boyd (2020), Nonlinear Optics (4th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menekan SRS/SBS menggunakan teknik penyetelan sudut kristal seperti pada SHG.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Optika Nonlinier dalam Sains, Metrologi, dan Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum manfaat nyata generasi harmonik dan konversi frekuensi di berbagai industri modern: litografi UV, komunikasi kuantum, biosains, dan pengindraan jauh.</p>

  <details>
  <summary><h3>A. Konversi harmonik industri: 1064→532→355 nm untuk manufaktur</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Konversi harmonik industri: 1064→532→355 nm untuk manufaktur</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas dominasi laser UV 355 nm DPSS dalam pemotongan papan sirkuit fleksibel (FPC), pelubangan via semikonduktor, dan penandaan kaca presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11A: Konversi harmonik industri: 1064→532→355 nm untuk manufaktur.</li>

    <li>Besaran dan konsep utama: Efisiensi konversi total IR→UV, fokus spot UV lebih kecil, absorpsi tinggi polimer/kaca..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi konversi total IR→UV (~35%–50%); fokus spot UV lebih kecil (λ/NA); absorpsi tinggi polimer/kaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan panjang gelombang pendek (UV) untuk memaksimalkan resolusi fokus dan menguraikan ikatan kimia langsung (photo-ablation) tanpa panas lebur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas panjang gelombang dari 1064 nm ke 355 nm mengecilkan diameter titik fokus minimum 3× lipat (luas 9× lebih rapat!) dan menurunkan ambang kerusakan pada PCB tembaga. Latihan: hitung perbandingan batas difraksi titik fokus antara 1064, 532, dan 355 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasional mesin laser pengelasan logam kontinu berada di Buku 46 Teknik Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan rantai harmonik Bab 6A ke dampak industri nyata. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya keluaran UV 355 nm selalu lebih hemat listrik dibanding 1064 nm (efisiensi wall-plug UV justru lebih rendah akibat rugi dua tahap konversi).</p>

  </details>

  <details>
  <summary><h3>B. Sumber foton terbelit (SPDC) untuk kriptografi dan komputasi kuantum</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Sumber foton terbelit (SPDC) untuk kriptografi dan komputasi kuantum</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kristal BBO atau PPKTP membelah satu foton pompa biru menjadi pasangan foton terbelit (entangled photon pairs) untuk distribusi kunci kuantum (QKD).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11B: Sumber foton terbelit (SPDC) untuk kriptografi dan komputasi kuantum.</li>

    <li>Besaran dan konsep utama: Tipe I / Tipe II SPDC, fidelitas entanglement, transmisi lewat serat telekom.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe I / Tipe II SPDC; fidelitas entanglement (&gt; 98%); transmisi lewat serat telekom (1550 nm) atau satelit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih pompa 405 nm atau 775 nm.</li>

    <li>Gunakan dua kristal BBO tipis bersilang 90° (Kwiat source) atau PPKTP dalam Sagnac loop.</li>

    <li>Filter ketat dan deteksi dengan detektor foton tunggal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satelit komunikasi kuantum Micius memanfaatkan sumber SPDC BBO untuk mendistribusikan kunci kriptografi tak terpecahkan antar benua sejauh lebih dari 1.200 km! Latihan: hitung λ kembar saat foton 405 nm terbelah degenerasi di kristal BBO.</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol algoritma kuantum Shor/BB84 berada di Ilmu Komputer/Optika Kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan OPG/SPDC Bab 7C. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pasangan foton SPDC hanya bersifat berkorelasi klasik seperti melempar dua bola berwarna sama.</p>

  </details>

  <details>
  <summary><h3>C. Mikroskopi SHG untuk pencitraan kolagen dan struktur kristal</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Mikroskopi SHG untuk pencitraan kolagen dan struktur kristal</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat simetri χ⁽²⁾ untuk memotret serat kolagen jaringan biologis, otot lurik, dan domain feroelektrik secara tajam tanpa pewarna.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11C: Mikroskopi SHG untuk pencitraan kolagen dan struktur kristal.</li>

    <li>Besaran dan konsep utama: Selektivitas non-centrosymmetric, bebas bleaching pewarna, pencitraan 3D dalam jaringan..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selektivitas non-centrosymmetric; bebas bleaching pewarna; pencitraan 3D dalam jaringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan pulsa femtosekon IR ke sampel, pasang filter yang memblokir penuh IR dan meloloskan hanya cahaya tepat setengah panjang gelombang (λ/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada riset kanker dan dermatologi, mikroskopi SHG membedakan dengan jelas arsitektur jaringan kolagen sehat dari stroma tumor tanpa merusak atau mewarnai sampel biopsi. Latihan: mengapa molekul air di dalam jaringan tidak menghasilkan sinyal SHG?</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis patologi medis berada di bidang 05 KEDOKTERAN.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat simetri Bab 1C ke pencitraan medis. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan laser CW daya rendah dengan asumsi tetap memberikan gambar SHG terang.</p>

  </details>

  <details>
  <summary><h3>D. LIDAR diferensial (DIAL) dan pengindraan jauh atmosfer</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>LIDAR diferensial (DIAL) dan pengindraan jauh atmosfer</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan laser tunable OPO/DFG mid-IR untuk memetakan konsentrasi gas rumah kaca (CH₄, CO₂, N₂O) di atmosfer bumi dari jarak kilometer.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11D: LIDAR diferensial (DIAL) dan pengindraan jauh atmosfer.</li>

    <li>Besaran dan konsep utama: Pita serapan vibrasi gas, dua panjang gelombang, jarak tempuh km..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita serapan vibrasi gas (2–5 μm); dua panjang gelombang (on-line vs off-line); jarak tempuh km.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pancarkan dua pulsa OPO berdekatan panjang gelombangnya.</li>

    <li>Bandingkan rasio gema pantul balik.</li>

    <li>Hitung konsentrasi gas terintegrasi sepanjang jalur atmosfer.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun pengindraan jauh lingkungan menggunakan DIAL berbasis PPLN OPO untuk melacak kebocoran gas metana di kilang minyak dari jarak beberapa kilometer secara real-time. Latihan: jelaskan fungsi pulsa referensi off-line.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan penyebaran polutan udara atmosfer dibahas di bidang 09 ILMU LINGKUNGAN.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan sumber tunable OPO/DFG dari Bab 6B dan 7B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur hanya satu panjang gelombang serapan tanpa referensi pembanding sehingga terganggu perubahan kabut/aerosol.</p>

  </details>

  <details>
  <summary><h3>E. Standar dan pemetaan batas dengan rumpun Spektroskopi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Standar dan pemetaan batas dengan rumpun Spektroskopi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga disiplin batas cakupan antara fisika konversi frekuensi optik (Buku 30) dengan interpretasi struktur energi molekul pada spektroskopi nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11E: Standar dan pemetaan batas dengan rumpun Spektroskopi.</li>

    <li>Besaran dan konsep utama: Fokus Buku 30, fokus cabang Spektroskopi.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus Buku 30 (efisiensi, phase matching, kristal, OPA/OPO, THG/SHG); fokus cabang Spektroskopi (analisis molekul).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap pembahasan aplikasi (SFG, CARS, DIAL) di buku ini berhenti pada prinsip pembangkitan dan pencocokan fasa sinarnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemisahan tegas ini mencegah tumpang tindih dengan buku spektroskopi molekular pada cabang Fisika Atom dan Molekul yang sama. Latihan: sebutkan dua topik yang wajib diserahkan ke cabang Spektroskopi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 dengan penegakan batas kurikulum lintas rumpun.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan kembali terhadap Batas Cakupan awal Buku 30. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan tabel penuh interpretasi vibrasi gugus fungsi kimia organik ke dalam buku fisika konversi frekuensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Optika Nonlinier Terpandu (Waveguide) dan Fotonika Terintegrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas lompatan efisiensi konversi ketika cahaya dikurung di dalam pandu gelombang PPLN atau chip silikon nitrida (Si₃N₄) berukuran mikrometer.</p>

  <details>
  <summary><h3>A. Pengurungan mode di waveguide PPLN untuk efisiensi raksasa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pengurungan mode di waveguide PPLN untuk efisiensi raksasa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa pengurangan luas penampang A_eff dari mm² ke μm² mendongkrak efisiensi SHG hingga ratusan–ribuan kali lipat pada daya mW.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12A: Pengurungan mode di waveguide PPLN untuk efisiensi raksasa.</li>

    <li>Besaran dan konsep utama: Efisiensi ternormalisasi η_norm, TFLN, pemanduan mode kuat..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi ternormalisasi η_norm (%/W·cm²); TFLN (Thin-Film Lithium Niobate); pemanduan mode kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kurung cahaya fundamental dan harmonik dalam inti waveguide sub-mikron.</li>

    <li>Manfaatkan interaksi panjang (cm) tanpa difraksi.</li>

    <li>Capai efisiensi konversi &gt; 50% hanya dengan laser dioda mW!.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Platform Thin-Film Lithium Niobate (TFLN) modern mencapai efisiensi SHG melampaui 2.000 %/(W·cm²)—ratusan kali lebih efisien dari kristal bulk tradisional. Latihan: mengapa difraksi membatasi efisiensi kristal bulk dibanding waveguide?</p>

  <h4>Batas Cakupan</h4>
  <p>Proses etsa nano-litografi chip fotonika berada di ranah Teknik Elektro/Material.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada pengembangan modern dari QPM Bab 4D. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rugi penyambungan (coupling loss) saat memasukkan berkas dari serat optik ke waveguide mikron.</p>

  </details>

  <details>
  <summary><h3>B. Microresonator Kerr dan pembangkitan soliton frekuensi comb (DKS)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Microresonator Kerr dan pembangkitan soliton frekuensi comb (DKS)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana rongga cincin mikro (micro-ring) berfaktor mutu Q &gt; 10⁶ mengubah satu laser CW menjadi ratusan gigi frekuensi comb lewat χ⁽³⁾.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12B: Microresonator Kerr dan pembangkitan soliton frekuensi comb (DKS).</li>

    <li>Besaran dan konsep utama: Dissipative Kerr Soliton, micro-ring Si₃N₄, ambang daya mW.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dissipative Kerr Soliton (DKS); micro-ring Si₃N₄; ambang daya mW; aplikasi LiDAR &amp; komunikasi data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pompa micro-ring tepat pada resonansi di rezim dispersi anomal.</li>

    <li>Sapu laser sedikit ke merah untuk memicu terbentuknya satu soliton berputar.</li>

    <li>Kumpulkan comb chip-scale.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Microcomb chip silikon nitrida berukuran lebih kecil dari koin logam mampu menyediakan ratusan kanal cahaya serentak untuk pusat data optik masa depan berkecepatan terabit/detik. Latihan: sebutkan syarat tanda dispersi utama microcomb soliton terang.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi sirkuit elektronik kendali chip dibahas pada Teknik Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efek Kerr Bab 1E dengan teknologi comb Buku 29. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua microresonator langsung menghasilkan comb bersih tanpa penyetelan detuning ke rezim soliton.</p>

  </details>

  <details>
  <summary><h3>C. Pencocokan fasa modal dalam pandu gelombang terintegrasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pencocokan fasa modal dalam pandu gelombang terintegrasi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan cara mencapai Δk = 0 tanpa sudut birefringence maupun poling dengan memanfaatkan perbedaan dispersi antara mode spasial TE₀₀ dan TM₂₀.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12C: Pencocokan fasa modal dalam pandu gelombang terintegrasi.</li>

    <li>Besaran dan konsep utama: Modal phase matching, engineering dimensi lebar/tinggi waveguide, n_eff.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modal phase matching; engineering dimensi lebar/tinggi waveguide; n_eff(ω, TE₀₀) = n_eff(2ω, TM₂₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Simulasikan indeks bias efektif n_eff tiap mode terhadap lebar waveguide.</li>

    <li>Pilih lebar tepat di titik potong kedua kurva.</li>

    <li>Pastikan faktor tumpang tindih mode (overlap integral) tetap besar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun modal phase matching mudah dibuat pada chip non-feroelektrik seperti Si₃N₄, faktor tumpang tindih antar-mode berbeda kerap menurunkan efisiensi efektif dibanding QPM. Latihan: mengapa integrasi overlap mode orde genap dengan orde ganjil bisa bernilai nol?</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi mode numerik FDE/FEM tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4 dengan teknik khusus cip fotonika. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyamakan nilai n_eff dua mode tanpa memeriksa apakah integral tumpang tindih spasial keduanya tidak nol.</p>

  </details>

  <details>
  <summary><h3>D. Penguatan parametrik optik serat dan empat-gelombang (FOPA)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Penguatan parametrik optik serat dan empat-gelombang (FOPA)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penguat optik pita sangat lebar berbasis efek χ⁽³⁾ FWM di dalam serat sangat nonlinier (HNLF) yang bebas dari batas pita dopant Er³⁺.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12D: Penguatan parametrik optik serat dan empat-gelombang (FOPA).</li>

    <li>Besaran dan konsep utama: 2ω_p, lebar pita penguatan &gt; 100 nm, regenerasi sinyal.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2ω_p = ω_s + ω_i; lebar pita penguatan &gt; 100 nm; regenerasi sinyal; derau ultra-rendah (phase-sensitive amp).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pompa serat HNLF dekat panjang gelombang nol dispersi (ZDW).</li>

    <li>Jaga Δβ_lin + 2γP_p =.</li>

    <li>Dapatkan penguatan tinggi dan konversi panjang gelombang instan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Phase-Sensitive Amplifier (PSA) berbasis FOPA secara teoretis sanggup memperkuat sinyal optik di bawah batas derau kuantum 3 dB yang mengikat semua penguat laser konvensional! Latihan: sebutkan satu keunggulan FOPA dibanding EDFA.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan FWM dalam komunikasi serat panjang juga dibahas pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan FWM dengan aplikasi telekomunikasi canggih. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan serat panjang berfluktuasi ZDW acak yang menghancurkan kecocokan fasa FOPA.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan daya tinggi: kerusakan fototermal dan photorefractive</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Keterbatasan daya tinggi: kerusakan fototermal dan photorefractive</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi mekanisme kegagalan khusus pada waveguide mikro ketika daya mW dikurung ke luas μm² sehingga intensitas tetap mencapai ratusan MW/cm².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12E: Keterbatasan daya tinggi: kerusakan fototermal dan photorefractive.</li>

    <li>Besaran dan konsep utama: Intensitas inti I, absorpsi dua-foton di silikon, green-induced IR absorption..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas inti I = P/A_eff; absorpsi dua-foton di silikon (1550 nm); green-induced IR absorption.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung intensitas aktual di dalam inti waveguide sebelum menyalakan pompa.</li>

    <li>Gunakan platform bebas TPA (Si₃N₄ atau TFLN) untuk daya lebih tinggi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun silikon murni sangat murah, absorpsi dua-foton kuat pada 1550 nm membatasi efisiensi konversi nonliniernya dibanding silikon nitrida yang punya celah pita jauh lebih lebar. Latihan: hitung intensitas I jika daya 100 mW dikurung ke luas 1 μm².</p>

  <h4>Batas Cakupan</h4>
  <p>Uji ketahanan usia pakai perangkat komersial mengikuti standar Telcordia.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab optika nonlinier terpandu. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya 100 mW di dalam chip mikro sepenuhnya aman dari efek kerusakan nonlinier.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Komputasi Numerik dan Pemodelan Optika Nonlinier</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode simulasi numerik standar untuk memecahkan persamaan gelombang terkopel tanpa pendekatan pompa tak terkuras maupun pulsa pendek.</p>

  <details>
  <summary><h3>A. Integrasi Runge–Kutta orde 4 (RK4) untuk persamaan tiga-gelombang</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Integrasi Runge–Kutta orde 4 (RK4) untuk persamaan tiga-gelombang</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan secara eksak ketiga persamaan diferensial terkopel SHG/SFG/DFG sepanjang sumbu z dengan memperhitungkan deplesi pompa dan Δk sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13A: Integrasi Runge–Kutta orde 4 (RK4) untuk persamaan tiga-gelombang.</li>

    <li>Besaran dan konsep utama: Variabel kompleks A₁, langkah Δz, cek kekekalan Manley–Rowe di tiap langkah..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kompleks A₁(z), A₂(z), A₃(z); langkah Δz; cek kekekalan Manley–Rowe di tiap langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pisahkan persamaan ke bentuk sistem ODE orde satu.</li>

    <li>Jalankan langkah RK4 sepanjang 0→L.</li>

    <li>Verifikasi bahwa jumlah foton total tetap konstan dengan galat &lt; 10⁻⁶.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi RK4 langsung memperlihatkan efek back-conversion pada intensitas sangat tinggi ketika Δk ≠ 0: efisiensi mencapai puncak lalu berbalik mengalir kembali ke pompa! Latihan: mengapa cek kekekalan energi penting untuk mendeteksi galat kode?</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan pulsa bergantung waktu membutuhkan metode Split-Step Fourier.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi solusi analitis Bab 2C dan 3C secara komputasional. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai metode Euler orde satu dengan langkah besar yang merusak kekekalan jumlah foton.</p>

  </details>

  <details>
  <summary><h3>B. Metode Split-Step Fourier (SSFM) untuk pulsa ultracepat</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Metode Split-Step Fourier (SSFM) untuk pulsa ultracepat</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan evolusi dispersi (di domain frekuensi ω) dan nonlinieritas Kerr/SHG (di domain waktu t) secara bergantian di tiap irisan tipis Δz.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13B: Metode Split-Step Fourier (SSFM) untuk pulsa ultracepat.</li>

    <li>Besaran dan konsep utama: FFT dan IFFT cepat, langkah linear D̂ dan nonlinier N̂, kesalahan urutan symmetrized SSFM O.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FFT dan IFFT cepat; langkah linear D̂ dan nonlinier N̂; kesalahan urutan symmetrized SSFM O(Δz³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Maju setengah langkah Δz/2 dengan operator dispersi di domain ω via FFT.</li>

    <li>Terapkan operator nonlinier penuh Δz di domain t.</li>

    <li>Selesaikan setengah langkah dispersi Δz/2.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>SSFM adalah algoritma tulang punggung seluruh perangkat lunak desain optika nonlinier profesional karena mampu memodelkan GVM, SPM, TOD, dan SHG pulsa femtosekon sekaligus. Latihan: mengapa bentuk simetris (half-full-half) lebih akurat dari bentuk asimetris?</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi penuh NLSE/GNLSE merujuk Agrawal (2019), Ch. 2.4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori dispersi (Buku 29) dan nonlinieritas (Buku 30). <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Ch. 2.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jendela waktu terlalu sempit pada FFT sehingga ekor pulsa memantul balik (aliasing wrap-around).</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan numerik kurva Sellmeier dan sudut phase matching</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pemetaan numerik kurva Sellmeier dan sudut phase matching</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat skrip pencarian akar (root finding) untuk menghitung sudut θ_m, suhu NCPM, dan periode polling QPM (Λ) pada sembarang pasangan panjang gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13C: Pemetaan numerik kurva Sellmeier dan sudut phase matching.</li>

    <li>Besaran dan konsep utama: Persamaan Sellmeier kristal, scipy.optimize.brentq, kurva Δk.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Sellmeier kristal; scipy.optimize.brentq; kurva Δk(θ, λ) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Definisikan fungsi n_o(λ) dan n_e(λ).</li>

    <li>Bentuk fungsi selisih f(θ) = n_e(2ω, θ) − n_o(ω).</li>

    <li>Cari akar f(θ) = 0 di rentang 0°–90°.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan hanya 30 baris kode Python, perancang dapat menghasilkan grafik tuning lengkap OPA maupun periode QPM PPLN untuk ratusan kombinasi panjang gelombang pompa. Latihan: uji fungsi Sellmeier BBO pada λ = 1064 nm dan 532 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien Sellmeier bervariasi tipis antar pabrikan kristal; selalu konfirmasi lembar data aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Mengotomatisasi perhitungan Bab 4A–4D. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi satuan panjang gelombang dari nm ke μm saat memasukkan ke rumus Sellmeier standar.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi efisiensi spasial berkas Gaussian (Boyd–Kleinman)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Simulasi efisiensi spasial berkas Gaussian (Boyd–Kleinman)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara konseptual parameter pemfokusan optimal ξ = L / (2z_R) menurut teori Boyd–Kleinman untuk memaksimalkan konversi SHG berkas terfokus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13D: Simulasi efisiensi spasial berkas Gaussian (Boyd–Kleinman).</li>

    <li>Besaran dan konsep utama: Panjang konfokal b, rasio fokus ξ, nilai optimal ξ_opt ≈ 2,84.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang konfokal b = 2·z_R; rasio fokus ξ = L/b; nilai optimal ξ_opt ≈ 2,84 (tanpa walk-off).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hindari fokus terlalu lemah (intensitas kurang) maupun terlalu ketat (panjang konfokal terlalu pendek).</li>

    <li>Targetkan rasio L/b ≈ 2,84 untuk kristal tanpa walk-off.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Teori klasik Boyd–Kleinman (1968) membuktikan bahwa pemfokusan tepat pada ξ = 2,84 memaksimalkan efisiensi konversi total berkas Gaussian di dalam kristal SHG bebas walk-off. Latihan: bagaimana perubahan ξ_opt bila sudut walk-off ρ besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi penuh fungsi h(σ, B, ξ) Boyd–Kleinman berada di literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Boyd (2020), Ch. 2.11. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira makin kecil titik fokus di tengah kristal panjang selalu memaksimalkan total daya SHG keluar.</p>

  </details>

  <details>
  <summary><h3>E. Validasi visual profil berkas dan uji sensitivitas parameter</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Validasi visual profil berkas dan uji sensitivitas parameter</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan plot kontur 2D untuk memetakan sensitivitas efisiensi terhadap deviasi kecil suhu, sudut, dan celah ketidakcocokan fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13E: Validasi visual profil berkas dan uji sensitivitas parameter.</li>

    <li>Besaran dan konsep utama: Peta kontur η, analisis toleransi mekanis mount kristal, verifikasi eksperimen..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kontur η(Δθ, ΔT); analisis toleransi mekanis mount kristal; verifikasi eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Sapu parameter secara bersamaan dalam grid 2D.</li>

    <li>Tentukan batas presisi dudukan cermin/oven agar efisiensi tidak jatuh di bawah 90% puncak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta sensitivitas langsung memberi tahu insinyur apakah dudukan kristal cukup memakai mikrometer standar atau wajib memakai pengatur sudut piezo-elektrik presisi tinggi. Latihan: buat peta kontur sederhana sinc²(x) terhadap variasi panjang L.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi desain optik komersial Zemax tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pemodelan komputasional optika nonlinier. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil simulasi puncak ideal tanpa menganalisis seberapa peka hasil tersebut terhadap getaran meja optik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Eksperimen dan Penyelarasan Laboratorium Kristal Nonlinier</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan panduan praktis laboratorium untuk menyelaraskan kristal SHG/THG/OPA secara aman, memverifikasi polarisasi, serta mengukur efisiensi aktual.</p>

  <details>
  <summary><h3>A. Penentuan sumbu optik dan penyelarasan polarisasi masukan</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Penentuan sumbu optik dan penyelarasan polarisasi masukan</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan half-wave plate (HWP) untuk memutar tepat bidang polarisasi laser fundamental agar cocok terhadap sumbu ordinary/extraordinary kristal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14A: Penentuan sumbu optik dan penyelarasan polarisasi masukan.</li>

    <li>Besaran dan konsep utama: Half-wave plate, polarizer kubus, orientasi tanda panah sumbu kristal pada mount..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Half-wave plate (HWP); polarizer kubus; orientasi tanda panah sumbu kristal pada mount.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Verifikasi arah polarisasi laser awal dengan polarizer.</li>

    <li>Putar HWP di depan kristal untuk memaksimalkan sinyal harmonik.</li>

    <li>Pastikan berkas masuk tepat tegak lurus muka kristal (pantulan balik berimpit).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan orientasi sudut polarisasi hanya 45° memangkas efisiensi SHG Tipe I sebesar 50% (sin²45° = 0,5) hingga 100% nol pada 90°! Latihan: sebutkan 3 langkah cepat memeriksa sumbu polarisasi pada meja optik.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan polarimeter elektronik tidak diwajibkan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan syarat polarisasi Tipe I/II Bab 4A. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan laser fundamental terpolarisasi eliptis atau acak masuk ke kristal pengganda frekuensi.</p>

  </details>

  <details>
  <summary><h3>B. Penyetelan sudut/suhu dan pemisahan warna keluaran</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Penyetelan sudut/suhu dan pemisahan warna keluaran</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan kemiringan sudut pitch/yaw kristal atau suhu oven secara bertahap dan memisahkan cahaya fundamental dari harmonik memakai cermin dikroik/prisma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14B: Penyetelan sudut/suhu dan pemisahan warna keluaran.</li>

    <li>Besaran dan konsep utama: Cermin dikroik, filter absorpsi/bandpass, beam dump aman..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cermin dikroik (HR 532 / HT 1064); filter absorpsi/bandpass; beam dump aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan daya pompa rendah yang aman selama penyelarasan awal.</li>

    <li>Putar sudut kristal halus sembari memantau daya harmonik.</li>

    <li>Arahkan sisa pompa yang tidak terkonversi ke beam dump berpendingin.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Memakai hanya filter kaca berwarna merah/hijau untuk membuang sisa pompa 1064 nm berdaya watt kerap memecahkan kaca akibat panas; gunakan cermin dikroik reflektif sebagai pemisah utama. Latihan: mengapa sisa pompa perlu ditangkap di beam dump gelap?</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran spektrum keluaran dengan OSA merujuk Bab 14 Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang keselamatan dan akurasi eksperimen nyata. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira filter warna biasa yang menghalangi mata manusia juga aman menahan daya watt inframerah tak tampak.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur efisiensi konversi sejati dan koreksi rugi Fresnel</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Mengukur efisiensi konversi sejati dan koreksi rugi Fresnel</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi eksternal (termasuk pantulan permukaan) vs efisiensi internal di dalam kristal guna mengevaluasi kualitas pelapisan AR.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14C: Mengukur efisiensi konversi sejati dan koreksi rugi Fresnel.</li>

    <li>Besaran dan konsep utama: Rugi Fresnel R, η_ext, η_int.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi Fresnel R = ((n−1)/(n+1))²; η_ext = P_2ω / P_ω,in; η_int = η_ext / (T_ω²·T_2ω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur daya pompa tepat di depan kristal dan daya harmonik tepat di belakang filter pemisah.</li>

    <li>Koreksi transmisi filter.</li>

    <li>Bandingkan η_int terhadap teori RK4.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal tanpa lapisan anti-refleksi (uncoated) dengan n = 1,8 memantulkan ~8,2% di tiap muka—menurunkan total efisiensi terukur lebih dari 20% akibat rugi masuk-keluar! Latihan: hitung transmisi total melewati dua permukaan kaca n = 1,5 tanpa AR.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pengukur energi pulsa piroelektrik dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi rumus efisiensi Bab 3B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur daya sebelum lensa dan sesudah tiga filter tanpa memperhitungkan rugi transmisi optik.</p>

  </details>

  <details>
  <summary><h3>D. Pencegahan kerusakan kristal: kebersihan, suhu, dan kelembapan</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pencegahan kerusakan kristal: kebersihan, suhu, dan kelembapan</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan disiplin perawatan harian kristal optik bernilai tinggi dari debu terbakar, kondensasi uap air, dan kejutan termal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14D: Pencegahan kerusakan kristal: kebersihan, suhu, dan kelembapan.</li>

    <li>Besaran dan konsep utama: Penyimpanan desikator kering, laju pemanasan oven, pembersihan kertas lensa..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyimpanan desikator kering (RH &lt; 30%); laju pemanasan oven (≤ 2–5 °C/min); pembersihan kertas lensa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Simpan kristal higroskopis (KDP, BBO) di ruang desikator tertutup.</li>

    <li>Panaskan oven kristal secara bertahap.</li>

    <li>Hindari meniup debu dengan mulut atau menyentuh muka optik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan suhu oven LiNbO₃ secara mendadak 100 °C/menit dapat memicu tegangan termal yang meretakkan kristal dalam sekejap. Latihan: sebutkan dua kesalahan umum yang merusak lapisan AR kristal.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur keselamatan kacamata laser ganda (IR + tampak/UV) dibahas pada Bab 15E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perlindungan fisik kristal Bab 5. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata pelindung hanya untuk panjang gelombang fundamental (mis. 1064 nm) saat kristal sedang memancarkan hijau 532 nm yang sangat menyilaukan mata.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan radiasi ganda (IR + Hijau/UV) di meja nonlinier</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Keselamatan radiasi ganda (IR + Hijau/UV) di meja nonlinier</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingatkan bahaya unik eksperimen konversi frekuensi: munculnya dua atau tiga panjang gelombang berbahaya secara bersamaan (mis. 1064 nm + 532 nm + 355 nm).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14E: Keselamatan radiasi ganda (IR + Hijau/UV) di meja nonlinier.</li>

    <li>Besaran dan konsep utama: Kacamata pelindung multi-band OD, pelindung wajah UV untuk 266/355 nm, tirai pemisah meja..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kacamata pelindung multi-band OD; pelindung wajah UV untuk 266/355 nm; tirai pemisah meja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Cek rating OD kacamata pada SELURUH panjang gelombang yang mungkin tercipta (fundamental + harmonik).</li>

    <li>Kurung berkas UV untuk menghindari kerusakan kulit dan ozon.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Seseorang yang mengenakan kacamata pemblokir 1064 nm tetap bisa buta seketika terkena pantulan cahaya hijau 532 nm yang tidak tersaring oleh lensa tersebut! Latihan: sebutkan panjang gelombang yang wajib ditahan kacamata pada sistem THG 1064→355 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar hukum K3 laser merujuk ANSI Z136.1 / IEC 60825-1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab eksperimen dengan penegakan K3 mutlak. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cahaya pantulan biru/UV lemah dari kristal aman dilihat langsung tanpa pelindung mata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Desain Studi Kasus 1: Penggandaan Frekuensi Nd:YAG 1064 ke 532 nm</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perancangan lengkap satu unit pengganda frekuensi (SHG) untuk laser pulsa nanosekon 1064 nm menuju hijau 532 nm berefisiensi tinggi.</p>

  <details>
  <summary><h3>A. Spesifikasi laser input dan pemilihan kristal LBO vs KTP</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Spesifikasi laser input dan pemilihan kristal LBO vs KTP</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pilihan kristal terbaik untuk laser Q-switched Nd:YAG 1064 nm, E_p = 50 mJ, τ_p = 10 ns, f_rep = 10 Hz, M² = 1,5.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15A: Spesifikasi laser input dan pemilihan kristal LBO vs KTP.</li>

    <li>Besaran dan konsep utama: Daya puncak P_peak ≈ 5 MW, perbandingan FOM dan LIDT antara LBO dan KTP..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya puncak P_peak ≈ 5 MW; perbandingan FOM dan LIDT antara LBO dan KTP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung intensitas pada diameter berkas 3 mm.</li>

    <li>Bandingkan ambang kerusakan LIDT terhadap faktor aman 2×.</li>

    <li>Pilih LBO karena ketahanan daya sangat tinggi dan bebas gray-tracking.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada diameter berkas 3 mm (A ≈ 0,071 cm²), intensitas puncak mencapai ~70 MW/cm²—jauh di dalam zona aman LBO (LIDT &gt; 1 GW/cm² pada 10 ns) namun berisiko merusak KTP jangka panjang. Latihan: hitung intensitas jika berkas diperkecil menjadi 1 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan rongga laser Nd:YAG pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kriteria seleksi Bab 5E. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kristal KTP ber-LIDT lebih rendah untuk energi puluhan milijoule berulang tanpa uji keamanan.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan mode NCPM vs BPM dan perhitungan sudut/suhu</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pemilihan mode NCPM vs BPM dan perhitungan sudut/suhu</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan desain NCPM suhu ~148 °C (zero walk-off) terhadap BPM sudut ruang kamar (θ = 90°, φ ≈ 11,6° pada bidang XY).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15B: Pemilihan mode NCPM vs BPM dan perhitungan sudut/suhu.</li>

    <li>Besaran dan konsep utama: LBO tipe I, NCPM, panjang kristal 12 mm..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LBO tipe I (XY plane, φ ≈ 11,6°, ρ ≈ 0,4°); NCPM (148 °C, ρ = 0°); panjang kristal 12 mm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi apakah biaya oven NCPM sebanding dengan kebutuhan kestabilan.</li>

    <li>Hitung toleransi sudut penerimaan Δθ·L.</li>

    <li>Pilih panjang 12 mm untuk mencapai efisiensi &gt; 50%.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemakaian industri suhu ruang sederhana, LBO bidang XY dengan sudut walk-off sangat kecil (0,4°) dan panjang 12 mm mampu mencapai efisiensi ~55% tanpa perlu oven panas tinggi. Latihan: mengapa walk-off kecil membuat LBO ideal untuk kristal panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter Sellmeier LBO merujuk katalog resmi kristal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4A–4C secara langsung. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kristal LBO tanpa mengonfirmasi potongan bidang kristal (XY vs XZ plane).</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan efisiensi konversi teoretis (deplesi pompa)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Perhitungan efisiensi konversi teoretis (deplesi pompa)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung proyeksi efisiensi keluaran hijau menggunakan rumus tangen hiperbolik dengan memasukkan faktor koreksi profil Gaussian spasial dan temporal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15C: Perhitungan efisiensi konversi teoretis (deplesi pompa).</li>

    <li>Besaran dan konsep utama: d_eff LBO ≈ 0,83 pm/V, n ≈ 1,59, L.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d_eff LBO ≈ 0,83 pm/V; n ≈ 1,59; L = 12 mm; η_teori datar vs aktual terintegrasi (~55%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung parameter konversi Γ = L/L_SHG pada puncak pulsa.</li>

    <li>Evaluasi nilai tanh²(Γ).</li>

    <li>Kurangi ~20%–30% untuk memperhitungkan sayap ruang/waktu Gaussian.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun puncak tengah pulsa mencapai konversi &gt; 80%, bagian tepi berkas dan ekor pulsa berintensitas lebih rendah sehingga rata-rata efisiensi total stabil di kisaran 50%–60% (~25–30 mJ hijau). Latihan: hitung ulang jika intensitas digandakan dua kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis numerik 3D lengkap dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 3C secara realistis. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan efisiensi aktual pulsa Gaussian mencapai tepat 99% seperti gelombang datar ideal.</p>

  </details>

  <details>
  <summary><h3>D. Desain pemisahan dikroik dan manajemen panas residual</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Desain pemisahan dikroik dan manajemen panas residual</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menata dua cermin dikroik berurutan agar membuang &gt; 99,9% sisa cahaya 1064 nm ke beam dump tanpa memanaskan optik hilir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15D: Desain pemisahan dikroik dan manajemen panas residual.</li>

    <li>Besaran dan konsep utama: Dikroik HR 532 / HT 1064, beam dump hitam anodized..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dikroik HR 532 / HT 1064 (R_532 &gt; 99,5%, T_1064 &gt; 98%); beam dump hitam anodized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tempatkan dikroik pertama pada sudut 45° (sesuai desain pelapisan).</li>

    <li>Gunakan dikroik kedua untuk pemurnian spektral akhir.</li>

    <li>Periksa suhu permukaan kristal setelah 1 jam operasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu cermin dikroik tunggal hanya menekan sisa IR sekitar ~98%; pemasangan dua cermin berurutan menekan kebocoran IR ke bawah 0,04% sehingga berkas hijau murni aman bagi pengukuran hilir. Latihan: sebutkan mengapa pelapisan AR ganda pada muka kristal penting.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem pendingin air eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip eksperimental Bab 14B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai cermin dikroik sudut 45° pada posisi sudut 0° yang menggeser panjang gelombang potongnya.</p>

  </details>

  <details>
  <summary><h3>E. Uji terima performa dan daftar periksa K3 ganda</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Uji terima performa dan daftar periksa K3 ganda</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi energi hijau, stabilitas denyut-ke-denyut, kualitas M², dan ketersediaan kacamata pengaman ganda 1064/532 nm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15E: Uji terima performa dan daftar periksa K3 ganda.</li>

    <li>Besaran dan konsep utama: Output ≥ 25 mJ @ 532 nm, fluktuasi &lt; 2% RMS, kacamata OD6+ @1064 &amp; OD5+ @532..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Output ≥ 25 mJ @ 532 nm; fluktuasi &lt; 2% RMS; kacamata OD6+ @1064 &amp; OD5+ @532.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur daya rata-rata dan hitung energi per pulsa.</li>

    <li>Rekam stabilitas selama 2 jam.</li>

    <li>Pastikan ruang kerja bebas pantulan nyasar hijau dan IR.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit SHG berhasil mengeluarkan 27,5 mJ per pulsa (efisiensi total 55%) dengan stabilitas tinggi dan nol kerusakan lapisan setelah uji ketahanan satu juta pulsa. Latihan: susun daftar periksa serah terima unit SHG.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan laser mengacu ANSI Z136.1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus desain SHG pertama. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Meninggalkan lensa pengujian tak berlapis di jalur keluar 532 nm yang memantulkan sinar berbahaya ke arah mata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Desain Studi Kasus 2: OPO Mid-IR Berbahan PPLN untuk Pengindraan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perancangan sumber laser tunable 2,5–4,2 μm berbahan MgO:PPLN yang dipompa oleh laser fiber Yb 1064 nm.</p>

  <details>
  <summary><h3>A. Penentuan jendela panjang gelombang dan periode polling Λ</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Penentuan jendela panjang gelombang dan periode polling Λ</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rentang periode kisi pembalikan domain Λ pada MgO:PPLN untuk menyetel keluaran idler dari 2,5 μm hingga 4,2 μm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16A: Penentuan jendela panjang gelombang dan periode polling Λ.</li>

    <li>Besaran dan konsep utama: Pompa λ_p, sinyal λ_s, idler λ_i.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pompa λ_p = 1064 nm; sinyal λ_s = 1417–1853 nm; idler λ_i = 2500–4200 nm; Λ ≈ 27–31 μm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung pasangan λ_s dari 1/λ_s = 1/λ_p − 1/λ_i.</li>

    <li>Gunakan rumus periode QPM Λ = [1/(n_p/λ_p − n_s/λ_s − n_i/λ_i)].</li>

    <li>Pilih kristal multi-grating dengan 5–7 jalur periode berbeda.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu oven 100 °C, satu chip kristal MgO:PPLN sepanjang 40 mm dengan rentang periode 27–31 μm sanggup menyapu tuntas seluruh pita serapan hidrokarbon 3–4 μm! Latihan: hitung λ_s yang berpasangan dengan λ_i = 3,4 μm (serapan CH₄).</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien Sellmeier MgO:PPLN merujuk data resmi pabrikan kristal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4D, Bab 5C, dan Bab 7B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan penyerapan inframerah kristal LiNbO₃ yang mulai naik tajam di atas 4,5 μm.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan arsitektur SRO dan reflektansi cermin rongga</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pemilihan arsitektur SRO dan reflektansi cermin rongga</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang rongga resonansi tunggal (SRO) untuk sinyal (1,4–1,85 μm) dengan cermin bertransmisi tinggi untuk pompa dan idler.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16B: Pemilihan arsitektur SRO dan reflektansi cermin rongga.</li>

    <li>Besaran dan konsep utama: R_s &gt; 99%, T_p &gt; 95%, T_i &gt; 95%.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_s &gt; 99% (cermin rongga); T_p &gt; 95% (pompa sekali lewat); T_i &gt; 95% (idler keluar bebas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan substrat CaF₂ atau ZnSe untuk cermin keluaran idler agar cahaya mid-IR tidak diserap kaca silika biasa.</li>

    <li>Pilih jari-jari kelengkungan cermin untuk menyesuaikan ukuran mode.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan memilih substrat cermin keluaran berbahan kaca BK7 biasa akan menyerap 100% cahaya idler 3,4 μm sehingga keluaran mid-IR tepat nol! Latihan: sebutkan dua material jendela transparan untuk rentang 3–5 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kestabilan rongga Gaussian ABCD diulas di Optika Laser.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip SRO Bab 7B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai cermin output coupler ber-HR pada gelombang idler sehingga memicu ketidakstabilan DRO tak diinginkan.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan ambang osilasi dan optimasi fokus pompa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Perhitungan ambang osilasi dan optimasi fokus pompa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan daya pompa minimum yang dibutuhkan agar penguatan parametrik melampaui rugi putaran rongga (round-trip loss ~2%–5%).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16C: Perhitungan ambang osilasi dan optimasi fokus pompa.</li>

    <li>Besaran dan konsep utama: Ambang daya CW/pulsa P_th, rugi putaran rongga, pencocokan ukuran mode pompa dan sinyal..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang daya CW/pulsa P_th; rugi putaran rongga; pencocokan ukuran mode pompa dan sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung rugi total tiap putaran rongga (serapan + pantulan).</li>

    <li>Gunakan parameter Boyd–Kleinman mendekati ξ ≈ 1–.</li>

    <li>Pastikan daya pompa tersedia 3×–5× di atas ambang P_th.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena besarnya nilai d_eff PPLN (~17 pm/V) dan panjang 40 mm, ambang osilasi SRO CW hanya berada di sekitar 1,5–3 W sehingga mudah dipompa oleh laser fiber Yb kompak! Latihan: bagaimana perubahan panjang kristal memengaruhi ambang P_th?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek lensa termal idler pada daya &gt; 10 W dibahas di literatur lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7A dan Bab 13D. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain fokus pompa terlalu longgar sehingga daya pompa aktual berada di bawah ambang osilasi.</p>

  </details>

  <details>
  <summary><h3>D. Sistem penyetelan suhu dan stabilisasi keluaran mid-IR</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Sistem penyetelan suhu dan stabilisasi keluaran mid-IR</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang oven kristal terkontrol PID presisi (±0,05 °C) untuk menggeser mulus panjang gelombang tanpa melompat mode.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16D: Sistem penyetelan suhu dan stabilisasi keluaran mid-IR.</li>

    <li>Besaran dan konsep utama: Koefisien tuning suhu, kestabilan ±0,05 °C, sensor termistor presisi..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien tuning suhu (~0,5–1,5 nm/°C); kestabilan ±0,05 °C; sensor termistor presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan kontak termal antara kristal dan blok tembaga oven merata (lapisan indium foil).</li>

    <li>Isolasi oven dari aliran angin AC ruang kerja.</li>

    <li>Kalibrasi kurva suhu terhadap pembacaan wavemeter.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan lapisan tipis indium foil di sisi atas-bawah kristal MgO:PPLN meratakan suhu sepanjang 40 mm kristal dan menghilangkan distorsi termal. Latihan: mengapa kestabilan suhu lebih kritis pada kristal PPLN panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain kontrol PID elektronik berada di bidang Teknik Elektro.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4C dan Bab 7D. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit kristal feroelektrik langsung di atas aluminium telanjang tanpa foil pelunak sehingga memicu retakan termal.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi performa akhir dan aplikasi deteksi gas</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Evaluasi performa akhir dan aplikasi deteksi gas</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi daya idler, lebar garis spektrum, dan stabilitas saat memindai pita serapan gas metana (CH₄) sekitar 3,31 μm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16E: Evaluasi performa akhir dan aplikasi deteksi gas.</li>

    <li>Besaran dan konsep utama: Daya idler &gt; 500 mW, lebar garis &lt; 1 GHz, jendela tuning kontinu 2,5–4,2 μm..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya idler &gt; 500 mW; lebar garis &lt; 1 GHz; jendela tuning kontinu 2,5–4,2 μm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur daya menggunakan power meter termopile berlapis pita lebar IR.</li>

    <li>Pindai melewati sel gas referensi CH₄.</li>

    <li>Verifikasi puncak serapan sesuai pangkalan data HITRAN.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit OPO berhasil memindai spektrum serapan penuh metana dengan rasio sinyal-terhadap-derau (SNR) tinggi, siap dipakai dalam instrumen DIAL pemantau lingkungan. Latihan: sebutkan satu keunggulan OPO dibanding laser dioda QCL untuk mid-IR.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi kimia atmosfer berada di bidang Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus desain kedua. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan power meter fotodioda silikon standar untuk mencoba mengukur radiasi mid-IR 3,4 μm (silikon buta di atas 1,1 μm!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Analisis Kegagalan dan Pemecahan Masalah Sistem Nonlinier</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan panduan diagnosis praktis bagi masalah umum di meja optik: efisiensi anjlok, kualitas berkas buruk, kerusakan permukaan, dan fluktuasi daya.</p>

  <details>
  <summary><h3>A. Diagnosis efisiensi konversi tiba-tiba merosot</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Diagnosis efisiensi konversi tiba-tiba merosot</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak penyebab penurunan tajam daya harmonik melalui urutan periksa: daya pompa, polarisasi, posisi sudut/suhu, fokus, dan kebersihan muka kristal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17A: Diagnosis efisiensi konversi tiba-tiba merosot.</li>

    <li>Besaran dan konsep utama: Daya input, sudut HWP, suhu oven.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya input; sudut HWP; suhu oven; debu titik masuk; deviasi panjang gelombang pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur kembali daya pompa tepat di depan kristal.</li>

    <li>Putar perlahan HWP dan suhu/sudut kristal.</li>

    <li>Inspeksi visual muka optik dengan senter LED sudut miring.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada banyak kasus laboratorium, anjloknya daya hijau sebesar 50% ternyata hanya disebabkan sedikit pergeseran suhu ruang yang menggeser suhu kristal keluar dari lebar pita penerimaan 0,5 °C. Latihan: urutkan 5 langkah diagnosis efisiensi turun.</p>

  <h4>Batas Cakupan</h4>
  <p>Kerusakan internal resonator pompa berada di ranah Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4E dan Bab 14A. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti kristal baru yang mahal sebelum memeriksa apakah suhu oven atau polarisasi input bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Mengatasi kerusakan optik gray-tracking dan permukaan terbakar</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Mengatasi kerusakan optik gray-tracking dan permukaan terbakar</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola penggelapan internal kristal KTP (gray-tracking) serta bekas titik hangus debu di lapisan AR.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17B: Mengatasi kerusakan optik gray-tracking dan permukaan terbakar.</li>

    <li>Besaran dan konsep utama: Gray-tracking, pinpoint AR damage, pengurangan intensitas puncak..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gray-tracking (ion Ti³⁺ tereduksi); pinpoint AR damage; pengurangan intensitas puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa jejak cahaya di dalam kristal dengan cahaya putih redup.</li>

    <li>Jika terlihat garis abu-abu redup di KTP, turunkan intensitas atau pindah titik posisi (translasi) lalu pertimbangkan ganti ke LBO.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggeser kristal KTP secara lateral sejauh 1 mm ke titik segar memulihkan daya sementara, tetapi migrasi ke LBO adalah solusi permanen untuk daya tinggi kontinu. Latihan: bedakan kerusakan gray-tracking vs debu permukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia cacat titik kristal padat diulas pada Fisika Zat Padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sifat kristal Bab 5B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan berkas laser tetap menembak titik hangus debu sehingga kerusakan menjalar melubangi seluruh ketebalan kristal.</p>

  </details>

  <details>
  <summary><h3>C. Diagnosis profil berkas eliptis dan degradasi M²</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Diagnosis profil berkas eliptis dan degradasi M²</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri penyebab bentuk berkas harmonik memanjang lonjong akibat walk-off besar, lensa termal asimetris, atau pemotongan fokus berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17C: Diagnosis profil berkas eliptis dan degradasi M².</li>

    <li>Besaran dan konsep utama: Beam ellipticity, rasio sumbu mayor/minor, koreksi lensa silindris..</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beam ellipticity; rasio sumbu mayor/minor; koreksi lensa silindris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur profil berkas di bidang dekat dan bidang jauh dengan beam profiler.</li>

    <li>Jika lonjong searah sumbu kristal, penyebabnya walk-off; koreksi dengan pasangan lensa silindris bila diperlukan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berkas 266 nm keluaran BBO yang memanjang 3:1 akibat walk-off besar dirapikan kembali menjadi bulat sempurna (1,05:1) memakai teleskop lensa silindris kuarsa. Latihan: mengapa lensa silindris dipasang setelah dikroik pemisah?</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran standar M² merujuk ISO 11146.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efek walk-off Bab 4B dengan kualitas berkas akhir. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan cacat kualitas cermin pemisah ketika penyebab lonjongnya adalah sudut walk-off intrinsik kristal.</p>

  </details>

  <details>
  <summary><h3>D. Pemecahan masalah osilasi fluktuasi daya pada OPO/SHG</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Pemecahan masalah osilasi fluktuasi daya pada OPO/SHG</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumber derau intensitas: pantulan balik ke laser pompa, green problem intracavity, dan getaran aliran udara oven.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17D: Pemecahan masalah osilasi fluktuasi daya pada OPO/SHG.</li>

    <li>Besaran dan konsep utama: Optical feedback, isolator Faraday, kestabilan arus pompa.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optical feedback; isolator Faraday; kestabilan arus pompa; penutup pelindung aliran angin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan terdapat isolator optik di antara pompa dan kristal/OPO.</li>

    <li>Tutup meja kristal dengan kotak pelindung akrilik untuk memblokir hembusan angin AC.</li>

    <li>Periksa kestabilan loop PID oven.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fluktuasi daya 15% pada OPO berfrekuensi 0,2 Hz langsung hilang menjadi &lt; 0,5% begitu celah penutup kotak kristal dipasang dan aliran udara AC tidak lagi meniup blok oven. Latihan: mengapa OPO sangat sensitif terhadap pantulan balik?</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian elektronik low-noise PID berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3E dan Bab 7B. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan parameter proporsional kontrol PID secara berlebihan hingga suhu oven berosilasi tanpa henti.</p>

  </details>

  <details>
  <summary><h3>E. Protokol pencatatan log daya dan penggantian kristal preventif</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Protokol pencatatan log daya dan penggantian kristal preventif</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kebiasaan pencatatan parameter berkala agar umur pakai kristal, lapisan AR, dan pergeseran kinerja dapat diprediksi secara terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17E: Protokol pencatatan log daya dan penggantian kristal preventif.</li>

    <li>Besaran dan konsep utama: Log daya input/output, suhu oven, posisi koordinat X-Y kristal.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log daya input/output; suhu oven; posisi koordinat X-Y kristal; jam operasi kumulatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rekam efisiensi aktual mingguan.</li>

    <li>Tandai peta titik kerusakan pada kristal UV.</li>

    <li>Jadwalkan pembersihan/penggantian sebelum target eksperimen terganggu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta koordinat lokasi titik UV pada kristal CLBO memperpanjang umur pakai satu kristal hingga 4× lipat karena setiap area segar digunakan teratur tanpa tumpang tindih. Latihan: buat templat catatan kinerja SHG/THG 1 halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen inventaris laboratorium umum di luar lingkup fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pemecahan masalah menuju ringkasan akhir Bab 18. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser posisi kristal UV secara acak hingga tak sengaja kembali menembak bekas titik rusak lama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ringkasan Akhir, Konsistensi Rumus, dan Jembatan ke Interferometri</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rumus inti optika nonlinier χ⁽²⁾ dan χ⁽³⁾, memeriksa konsistensi satuan SI, serta menjembatani ke Buku 31 (Interferometri Laser).</p>

  <details>
  <summary><h3>A. Lembar rujukan persamaan inti optika nonlinier Buku 30</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18A membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Lembar rujukan persamaan inti optika nonlinier Buku 30</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun dalam satu panduan cepat persamaan utama: P(E), d_eff, L_c, η_SHG (kecil &amp; tanh²), n₂, P_cr, GVM, dan Manley–Rowe.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18A: Lembar rujukan persamaan inti optika nonlinier Buku 30.</li>

    <li>Besaran dan konsep utama: P, L_c, P_cr.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P = ε₀[χ⁽¹⁾E+χ⁽²⁾E²+χ⁽³⁾E³]; L_c = λ/(4|Δn|); P_cr = 3,77λ²/(8πn₀n₂); Λ = 2L_c; Δk = k₃−k₁−k₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa konsistensi satuan SI di setiap rumus (m, V, W, pm/V, m²/W).</li>

    <li>Bedakan rumus sóng datar ideal dari koreksi pulsa/Gaussian.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Lembar rujukan satu halaman ini menghindarkan kekeliruan klasik faktor 2 antara d_il dan χ⁽²⁾ maupun faktor 10⁴ antara cm²/W dan m²/W. Latihan: uji dimensi satuan pada rumus efisiensi η_SHG.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan derivasi penuh kuantisasi medan cahaya.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh teori utama Boyd (2020) dan Saleh &amp; Teich (2019/2020). <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus efisiensi dari buku CGS ke hitungan SI tanpa mengonversi faktor 4πε₀.</p>

  </details>

  <details>
  <summary><h3>B. Peta perbandingan proses: χ⁽²⁾ vs χ⁽³⁾</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18B membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Peta perbandingan proses: χ⁽²⁾ vs χ⁽³⁾</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukuhkan perbedaan lima sumbu utama antara efek orde dua (SHG, SFG, DFG, OPA) dan orde tiga (THG, Kerr, SRS, SBS, FWM).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18B: Peta perbandingan proses: χ⁽²⁾ vs χ⁽³⁾.</li>

    <li>Besaran dan konsep utama: Syarat simetri, ambang intensitas, kebutuhan phase matching.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat simetri; ambang intensitas; kebutuhan phase matching; ketergantungan polarisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks perbandingan untuk langsung mengenali apakah suatu fenomena dapat terjadi di kaca/gas isotropik atau wajib memakai kristal tanpa pusat inversi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemahaman simetri ini merupakan kompas fundamental bagi seluruh perancang sistem konversi frekuensi dan optika kuantum. Latihan: kelompokkan 6 efek (SHG, THG, DFG, SRS, SPM, OR) ke orde χ⁽²⁾ atau χ⁽³⁾.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek orde lebih tinggi non-perturbatif (HHG) dibahas pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup sintesis konseptual Bab 1–17. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua fenomena nonlinier wajib memakai kristal birefringent asimetris.</p>

  </details>

  <details>
  <summary><h3>C. Jembatan kurikulum menuju Buku 31: Interferometri Laser</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18C membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Jembatan kurikulum menuju Buku 31: Interferometri Laser</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana stabilitas frekuensi laser, konversi harmonik, dan kualitas koherensi berperan penting metrologi presisi dan detektor gelombang gravitasi (LIGO).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18C: Jembatan kurikulum menuju Buku 31: Interferometri Laser.</li>

    <li>Besaran dan konsep utama: Laser stabil &amp; SHG.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser stabil &amp; SHG (Buku 30) → penguncian rongga Fabry–Perot &amp; interferometer Michelson (Buku 31).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan keterhubungan langsung: interferometer optik modern memanfaatkan cahaya hijau 532 nm (SHG) serta squeezed light berbasis OPO (χ⁽²⁾) untuk melampaui batas derau kuantum!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Detektor gelombang gravitasi LIGO memanfaatkan proses OPO degenerasi (χ⁽²⁾) untuk menyuntikkan cahaya terkompresi kuantum (squeezed vacuum) demi meningkatkan sensitivitas hingga orde 10⁻¹⁹ m! Latihan: sebutkan dua peran optika nonlinier pada metrologi laser modern.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail Michelson dan Fabry–Perot berada di Blueprint Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan utuh rumpun Laser dan Optika Kuantum. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari konversi harmonik dan interferometri tanpa melihat bagaimana squeezed light χ⁽²⁾ memecahkan batas derau detektor.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi miskonsepsi umum tentang konversi frekuensi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18D membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Koreksi miskonsepsi umum tentang konversi frekuensi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kekeliruan klasik: konversi melanggar kekekalan energi, kristal menghasilkan daya lebih besar, atau L makin panjang selalu makin baik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18D: Koreksi miskonsepsi umum tentang konversi frekuensi.</li>

    <li>Besaran dan konsep utama: Kekekalan Manley–Rowe, batas GVM &amp; walk-off, batas kerusakan LIDT.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekekalan Manley–Rowe; batas GVM &amp; walk-off; batas kerusakan LIDT; syarat simetri inversi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap mitos dengan bukti numerik dan hukum kekekalan yang telah diturunkan sepanjang bab-bab sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Miskonsepsi terbesar—bahwa kristal tebal otomatis memberi cahaya hijau lebih terang pada pulsa femtosekon—langsung terbantahkan oleh perhitungan GVM Bab 9A. Latihan: berikan koreksi singkat untuk 3 miskonsepsi favorit tentang laser hijau SHG.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ulasan pemasaran produk pointer komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat literasi optika kuantum dan klasik lintas Bab 1–17. <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan efisiensi konversi melebihi 100% dari kristal nonlinier tanpa sumber pompa tambahan.</p>

  </details>

  <details>
  <summary><h3>E. Audit akhir kesiapan naskah dan keterlacakan rujukan</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18E membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Audit akhir kesiapan naskah dan keterlacakan rujukan</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kelengkapan pustaka Boyd (2020) dan Saleh &amp; Teich (2019/2020), konsistensi batas cakupan non-spektroskopi, serta keakuratan seluruh contoh terhitung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18E: Audit akhir kesiapan naskah dan keterlacakan rujukan.</li>

    <li>Besaran dan konsep utama: Rujukan primer terverifikasi, nol karakter rusak, bebas duplikasi contoh.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan primer terverifikasi; nol karakter rusak; bebas duplikasi contoh; standar K3 ANSI Z136.1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang setiap nilai d_eff, n₂, dan sudut phase matching terhadap lembar data kristal primer sebelum memasuki penulisan naskah penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi menyeluruh memastikan seluruh persamaan SHG, SFG, DFG, QPM, dan SRS konsisten dengan edisi ke-4 buku teks standar Robert W. Boyd. Latihan: susun daftar 10 diagram skema wajib untuk Buku 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak grafis dan cetak akhir di luar lingkup blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan produksi Buku 30 sebelum verifikasi glosarium akhir (Bab 18F). <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan pembahasan panjang analisis kimia spektroskopi SFG/CARS yang milik cabang Spektroskopi.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa notasi simbol dan konstanta optik SI</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18F membahas mekanisme fisis, besaran SI, serta batasan eksperimen pada topik <em>Daftar periksa notasi simbol dan konstanta optik SI</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin keseragaman penuh penulisan simbol (χ⁽²⁾, χ⁽³⁾, d_eff, n₂, Δk, L_c, Λ, ρ, GVM, P_cr) di seluruh naskah akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18F: Daftar periksa notasi simbol dan konstanta optik SI.</li>

    <li>Besaran dan konsep utama: ε₀, c, satuan d_eff.</li>

    <li>Analisis pencocokan fasa, efisiensi konversi, dan batas daya kristal pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε₀ = 8,854×10⁻¹² F/m; c = 2,998×10⁸ m/s; satuan d_eff (pm/V); n₂ (m²/W); Δk (rad/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pisahkan tegas indeks bias linier n₀ dari indeks nonlinier n₂.</li>

    <li>Gunakan tanda konsisten Δk = k₃ − k₁ − k₂ di seluruh bab.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Glosarium simbol seragam menghindarkan salah tafsir tanda pada persamaan tiga-gelombang maupun konversi satuan SI vs CGS. Latihan: susun tabel glosarium mini berisi 12 simbol utama Buku 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Tipografi rumus akhir ditangani pada tahap produksi penerbitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 30 berdasarkan Boyd (2020) dan Saleh &amp; Teich (2019/2020). <strong>Sumber:</strong> Boyd (2020), Ch. 1–4 &amp; Saleh &amp; Teich (2019/2020), Ch. 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol γ secara bergantian untuk faktor redaman osilator sekaligus parameter nonlinier serat dalam satu bab yang sama.</p>

  </details>

</details>
