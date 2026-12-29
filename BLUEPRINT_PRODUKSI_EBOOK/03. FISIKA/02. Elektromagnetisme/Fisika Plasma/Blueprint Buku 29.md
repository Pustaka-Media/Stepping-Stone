<h1>Fusi Termonuklir: Dari Tokamak ke Bintang</h1>

<h2>Identitas dan Peta Cakupan Buku 29</h2>

<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 02. Elektromagnetisme / Fisika Plasma</p>
<p><strong>Sasaran Pembaca &amp; Level:</strong> Mahasiswa tingkat sarjana lanjut, peneliti pemula, dan pembaca sains teknis yang telah memahami mekanika klasik, termodinamika dasar, elektromagnetisme Maxwell, dan pengantar plasma (Buku 25–27).</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini membahas fisika plasma fusi termonuklir secara menyeluruh meliputi energetika reaksi ringan (D-T, D-D, D-3He), kriteria Lawson dan triple product, pengapungan magnetik versus inersial, keseimbangan dan geometri tokamak (JET, ITER) versus stellarator (Wendelstein 7-X), transport turbulen, ketidakstabilan MHD makroskopis dan mitigasi disrupsi, pemanasan RF/NBI, implosi laser dan penyalaan NIF, dinamika plasma terbakar, siklus bahan bakar tritium dan aspek keselamatan, perbandingan skala fusi bintang (rantai pp dan siklus CNO), diagnostik plasma tanpa kontak, interaksi plasma-dinding dan divertor, magnet superkonduktor suhu tinggi (HTS), spinoff teknologi, serta status kekinian (2024–2026) dan prospek menuju 2050. <strong>Tidak membahas:</strong> integrasi jaringan listrik dan desain pembangkitan daya konvensional (milik Bidang 04 Kelistrikan), derivasi mendalam struktur inti dan gaya nuklir kuat (milik cabang Fisika Nuklir dan Partikel), evolusi struktur interior bintang rinci (rujuk Buku 03 pada cabang Astrofisika, Kosmologi, dan Relativitas), dasar kriteria Debye dan gelombang Langmuir (Buku 25–26), MHD fluida umum (Buku 27), maupun stabilitas matahari secara menyeluruh (Buku 31).</p>

<h2>Daftar Bab Buku 29</h2>

<details>
<summary><h2>Bab 1: Energetika Fusi Termonuklir dan Penampang Reaksi Ringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dasar energetika plasma fusi dari sudut energi kinetik ion, defek massa sebagai input Q-value, serta perbandingan penampang lintang reaksi D-T, D-D, dan D-3He tanpa masuk ke derivasi model struktur inti cabang Fisika Nuklir dan Partikel.</p>
  <details>
  <summary><h3>A. Defek massa dan pembagian energi produk reaksi D-T, D-D, serta D-3He</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Q-value dan pembagian energi kinetik antara produk ringan dan berat dari konservasi momentum non-relativistik.</p>
  <h4>Poin bahasan</h4>
  <p>Konservasi energi-momentum reaksi dua badan; fraksi energi partikel alfa 3,52 MeV dan neutron 14,06 MeV pada reaksi D-T; perbandingan dua cabang D-D yang hampir sama peluang; keunggulan aneutronik relatif D-3He dan kebutuhan suhu jauh lebih tinggi [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q-value reaksi Q (MeV); massa inti m_D, m_T, m_alpha, m_n (u atau kg); laju cahaya c = 2,998 × 10⁸ m/s; energi kinetik produk E_1 dan E_2 (MeV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q = (m_awal - m_akhir) c². Pada reaksi dua badan di kerangka pusat massa, E_1 = Q · m_2 / (m_1 + m_2) dan E_2 = Q · m_1 / (m_1 + m_2). Verifikasi jumlah E_1 + E_2 = Q sebelum memodelkan pemanasan plasma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk D + T → ⁴He (4,0015 u) + n (1,0087 u) dengan Q = 17,58 MeV, E_alpha = 17,58 × 1,0087 / 5,0102 ≈ 3,54 MeV dan E_n ≈ 14,04 MeV. Latihan: hitung fraksi energi proton pada cabang D + D → T + p (Q = 4,03 MeV) dan bandingkan energi yang tertahan medan magnet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan gaya nuklir kuat, tingkat energi eksitasi inti, atau teori resonansi ⁵He* dari cabang Fisika Nuklir dan Partikel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan energetika untuk Bab 1.B (tumbukan Coulomb) dan Bab 2 (neraca daya serta fraksi pemanasan diri alfa f_alpha).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh 17,6 MeV reaksi D-T memanaskan plasma; hanya partikel bermuatan alfa (3,5 MeV) yang terkekang medan magnet, sedangkan neutron (14,1 MeV) keluar membawa energi.</p>
  </details>
  <details>
  <summary><h3>B. Penghalang Coulomb klasik dan penerowongan kuantum Gamow</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ion termal pada suhu puluhan keV tetap mampu berfusi melalui puncak Gamow meski jauh di bawah tinggi penghalang Coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Tinggi energi potensial Coulomb V_C antara dua inti bermuatan Z_1e dan Z_2e; perbandingan energi termal k_BT ≈ 15 keV terhadap V_C ≈ 400 keV untuk D-T; peluang penerowongan WKB; perkalian ekor Maxwell-Boltzmann dengan eksponensial Gamow membentuk jendela energi efektif [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta permitivitas vakum ε_0 (F/m); muatan elementer e (C); energi Gamow E_G (keV); energi puncak Gamow E_0 (keV); lebar jendela Δ (keV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_G = (π α Z_1 Z_2)² · 2 μ c² dengan massa tereduksi μ dan konstanta struktur halus α ≈ 1/137. Puncak Gamow E_0 = (E_G (k_BT)² / 4)^(1/3). Gunakan rumus ini untuk menentukan rentang energi ion penyumbang utama laju reaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk D-T (μ = 1,2 u, E_G ≈ 1.183 keV) pada k_BT = 10 keV, diperoleh E_0 ≈ 30,9 keV — lebih dari tiga kali suhu rata-rata. Latihan: hitung ulang E_0 untuk plasma D-3He pada k_BT = 30 keV dan simpulkan sensitivitas terhadap Z_1 Z_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Schrödinger radial tiga dimensi secara lengkap; penerowongan dipakai sebagai hasil kerja astrofisika dan fisika plasma.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.A dengan perhitungan reaktivitas termal ⟨σv⟩ pada Bab 1.C dan kondisi terbakar bintang pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan suhu fusi dengan tinggi penghalang Coulomb klasik sehingga menyimpulkan fusi D-T membutuhkan suhu ratusan keV.</p>
  </details>
  <details>
  <summary><h3>C. Reaktivitas termal ⟨σv⟩ dan kurva parameterisasi Bosch-Hale</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi laju reaksi fusi per pasang ion n_1 n_2 ⟨σv⟩ pada rentang suhu relevan reaktor 1–100 keV.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi integral reaktivitas pada distribusi Maxwell-Boltzmann isotropik; faktor astrofisika S(E) dan resonansi D-T dekat 64 keV; keunggulan ⟨σv⟩_DT dibanding D-D dan D-3He pada 10–20 keV; batas keabsahan parameterisasi empiris Bosch-Hale [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang lintang σ(E) (m²); kecepatan relatif v (m/s); reaktivitas ⟨σv⟩ (m³/s); suhu ion T_i (keV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>⟨σv⟩ = √(8/(π μ)) (k_BT)^(-3/2) ∫_0^∞ σ(E) E exp(-E/k_BT) dE. Untuk D-T pada T_i = 15 keV, nilai acuan Bosch-Hale mendekati 2,8 × 10⁻²² m³/s; hitung rapat daya fusi P_fus = n_D n_T ⟨σv⟩ Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma 50:50 D-T dengan n_e = 1,0 × 10²⁰ m⁻³ dan T_i = 15 keV, n_D = n_T = 5 × 10¹⁹ m⁻³, sehingga laju reaksi ≈ 7,0 × 10¹⁷ m⁻³ s⁻¹ dan P_fus ≈ 1,97 MW/m³. Latihan: bandingkan P_fus pada T_i = 10 keV dan 20 keV untuk densitas tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup distribusi ion non-Maxwellian akibat injeksi berkas netral berenergi tinggi (dibahas ringkas sebagai koreksi pada Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung untuk fungsi kriteria Lawson dan triple product di Bab 2 serta pemodelan profil daya di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil maksimum ⟨σv⟩ sekitar 64 keV sebagai titik kerja optimal tokamak; karena β magnetik terbatas, densitas turun saat T naik sehingga optimum ⟨σv⟩/T² berada sekitar 14–15 keV.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi reaktivitas bahan bakar aneutronik (p-11B) dan implikasi radiasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai trade-off fisika antara bahan bakar berbasis neutron (D-T) dan bahan bakar rendah/bebas neutron (D-3He, p-11B).</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan rasio energi bermuatan terhadap total energi reaksi; kenaikan kerugian bremsstrahlung yang sebanding dengan Z_eff²; kebutuhan suhu ion puluhan hingga ratusan keV bagi p-11B; perbandingan kemudahan pengapungan terhadap beban radiasi neutron [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Muatan efektif plasma Z_eff = Σ n_i Z_i² / n_e; rapat daya bremsstrahlung P_br (W/m³); faktor penguatan energi Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_br ≈ C_br · n_e² · Z_eff · √(T_e) dengan C_br ≈ 5,35 × 10⁻³⁷ W·m³·keV⁻¹/². Bandingkan rasio P_alpha / P_br antara D-T (T_i = 15 keV) dan p-11B (T_i = 150 keV, Z_eff ≈ 3) pada T_e = T_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada D-T murni (Z_eff = 1, T = 15 keV), P_alpha ≈ 0,39 MW/m³ jauh melampaui P_br ≈ 0,021 MW/m³; pada p-11B isotermal, kerugian bremsstrahlung mendekati atau melampaui daya fusi tanpa pemisahan T_i ≫ T_e. Latihan: hitung Z_eff untuk campuran 50% D dan 50% 3He.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelayakan ekonomi penambangan 3He di bulan atau rekayasa perisai reaktor rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan hampir seluruh fasilitas skala reaktor saat ini (ITER, JET) memprioritaskan D-T (Bab 6 dan Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahan bakar bebas neutron otomatis lebih mudah direalisasikan karena tidak ada aktivasi dinding, tanpa memperhitungkan rugi bremsstrahlung dan kendala pengapungan pada suhu ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Peran pengapungan energi partikel alfa dan perlambatan Coulomb (slowing-down)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana partikel alfa 3,5 MeV mentransfer energinya ke elektron dan ion plasma selama perlambatan.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme tumbukan sudut kecil Coulomb; energi kritis E_c tempat laju perlambatan pada elektron sama dengan pada ion; konsekuensi pemanasan selektif elektron pada suhu rendah; waktu perlambatan τ_s dan risiko kehilangan alfa sebelum termalisasi [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi kritis E_c (keV); waktu perlambatan Spitzer τ_s (s); suhu elektron T_e (keV); massa alfa m_α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_c ≈ 14,8 A_α (T_e / A_eff^(2/3)). Untuk plasma D-T (A_eff ≈ 2,5) pada T_e = 10 keV, E_c ≈ 320 keV. Jika E_α0 = 3.520 keV ≫ E_c, mayoritas energi alfa mula-mula masuk ke elektron terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan T_e = 15 keV, E_c ≈ 480 keV; fraksi energi awal yang diserahkan ke elektron mendominasi di atas ~0,75 sebelum turun ke ion melalui tumbukan termal. Latihan: hitung perubahan E_c jika T_e naik dari 5 keV menjadi 20 keV dan dampaknya pada rasio T_i/T_e.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika gelombang Alfvén akibat partikel alfa (TAE), yang dibahas pada Bab 9 dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani energetika reaksi Bab 1.A–C menuju definisi plasma terbakar (burning plasma) pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira partikel alfa langsung memanaskan ion bahan bakar secara seketika; pada realitasnya energi diserap elektron dulu lalu ditransfer ke ion melalui waktu ekuipartisi τ_ei.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Neraca Daya Plasma, Kriteria Lawson, dan Triple Product</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan kriteria pengapungan fusi dari konservasi energi global 0-D, membedakan gain plasma Q dari gain rekayasa Q_eng, serta menurunkan ambang triple product D-T acuan 3 × 10²¹ m⁻³ keV s.</p>
  <details>
  <summary><h3>A. Persamaan neraca daya nol-dimensi dan definisi waktu pengapungan energi τ_E</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun persamaan laju perubahan energi termal plasma terhadap daya pemanasan eksternal, pemanasan alfa, radiasi, dan rugi konduksi-konveksi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi energi termal tersimpan W = 3 n k_B T V untuk plasma kuasi-netral T_e = T_i; rugi transport dinyatakan sebagai W/τ_E; neraca tunak P_ext + P_α = P_loss + P_rad; batas model nol-dimensi dibanding profil radial [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal tersimpan W (J atau MJ); volume plasma V (m³); waktu pengapungan energi τ_E (s); daya eksternal P_ext (MW); daya radiasi P_rad (MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dW/dt = P_ext + P_α - P_rad - W/τ_E. Dalam keadaan tunak tanpa radiasi berlebih, τ_E = W / (P_ext + P_α - P_rad). Pastikan hanya daya terserap di dalam separatrix yang dimasukkan ke pembagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plasma ITER dengan target W ≈ 350 MJ dan P_heat = P_ext + P_α ≈ 150 MW (dikurangi P_rad ≈ 50 MW) memerlukan τ_E ≈ 3,5 s. Latihan: hitung penurunan W per detik jika seluruh P_ext dimatikan saat P_α = 0 dan τ_E = 1,2 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan transport profil radial 1-D atau difusivitas turbulen lokal (dibahas pada Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai P_α dari Bab 1.C dan menyediakan persamaan induk bagi kriteria Lawson (Bab 2.B) serta pengapungan inersial (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu pengapungan energi τ_E dengan waktu pengapungan partikel τ_p; pada praktiknya rasio τ_p/τ_E sering berkisar 3–10 akibat daur ulang tepi.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan kriteria Lawson asli (nτ_E) dan peran efisiensi konversi termal η</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan syarat impas energi asli John Lawson (1957) untuk plasma berpulsa yang memulihkan energi melalui siklus termal.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi siklus tertutup di mana seluruh daya keluar (P_loss + P_fus) diubah menjadi listrik dengan efisiensi η ≈ 0,33; syarat pengembalian daya ke plasma tanpa pemanasan diri; nilai acuan nτ_E ≈ 10²⁰ m⁻³ s untuk D-T pada ~10–15 keV [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas elektron n (m⁻³); waktu pengapungan energi τ_E (s); efisiensi konversi termal η (tak berdimensi); parameter Lawson nτ_E (m⁻³ s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>η (P_fus + P_br + W/τ_E) ≥ P_br + W/τ_E. Susun ulang untuk mengisolasi nτ_E = [3 k_B T] / {[η/(1-η)] (1/4) ⟨σv⟩ Q - C_br Z_eff √T}. Plot minimum fungsi ini terhadap T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 15 keV, Q = 17,6 MeV, η = 1/3, dan Z_eff = 1, suku pembilang 3 k_BT ≈ 7,2 × 10⁻¹⁵ J sedangkan penyebut menghasilkan nτ_E ≈ 0,6–1,0 × 10²⁰ m⁻³ s. Latihan: evaluasi kenaikan kebutuhan nτ_E jika η turun menjadi 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pemulihan energi langsung dari partikel bermuatan.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan evolusi historis langsung menuju kriteria penyalaan (ignition) dan triple product nTτ_E di Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan angka nτ_E impas Lawson (η = 1/3) dengan syarat penyalaan penuh (ignition) yang menuntut nilai lebih tinggi karena tidak ada daya eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Triple product fusi nTτ_E untuk penyalaan (ignition) dan titik optimum ~15 keV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan syarat penyalaan mandiri P_α ≥ P_loss + P_rad dalam bentuk nTτ_E dan membuktikan minimasinya sekitar 14–15 keV.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ignition (P_ext → 0, Q → ∞) di mana pemanasan alfa mengimbangi rugi konduksi dan bremsstrahlung; ketergantungan pada fungsi T² / ⟨σv⟩; nilai acuan industri/riset D-T nTτ_E ≈ 3 × 10²¹ m⁻³ keV s [S3] serta koreksi profil radial (faktor bentuk ~1,5–2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Triple product nTτ_E (m⁻³ keV s); densitas ion n (m⁻³); suhu ion T (keV); fraksi energi alfa f_α = E_α / Q ≈ 0,20.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari (1/4) n² ⟨σv⟩ E_α ≥ 3 n k_B T / τ_E (abaikan P_br untuk estimasi awal), diperoleh n T_keV τ_E ≥ 12 T_keV² / (⟨σv⟩ E_α,keV) (dengan T_keV = k_B T dalam satuan keV sehingga k_B diserap langsung ke dalam satuan energi). Evaluasi nilai minimum fungsi T²/⟨σv⟩ terhadap T pada rentang 5–30 keV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 15 keV dengan ⟨σv⟩ ≈ 2,8 × 10⁻²² m³/s dan E_α = 3.520 keV, nilai datar tanpa radiasi menghasilkan nTτ_E ≈ 2,7 × 10²¹ m⁻³ keV s; menyertakan bremsstrahlung dan profil mendekati acuan 3 × 10²¹ m⁻³ keV s [S3]. Latihan: cek ambang pada T = 8 keV dan T = 25 keV.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas acuan 3 × 10²¹ m⁻³ keV s berlaku untuk plasma D-T kuasi-netral bersih tanpa akumulasi abu helium berlebih.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metrik pembanding tunggal di Bab 3 (MCF vs ICF), Bab 6 (tokamak vs stellarator), dan Bab 13 (bintang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung triple product memakai suhu puncak inti T(0) dan membandingkannya langsung dengan ambang rata-rata volume tanpa koreksi faktor bentuk profil.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan gain fisika plasma Q_plasma, gain target Q_target, dan gain rekayasa Q_eng</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara tegas berbagai definisi 'net energy gain' yang sering disalahartikan dalam publikasi populer dan laporan fasilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Q_plasma = P_fus / P_ext untuk MCF; definisi Q_target = E_fus / E_laser untuk ICF (mis. NIF 8,6 MJ / 2,08 MJ = 4,13 [S2]); definisi Q_eng = P_listrik_keluar / P_listrik_sirkulasi; kerugian efisiensi plug-to-plasma pemanas RF/NBI/laser.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q_plasma, Q_target, Q_eng (tak berdimensi); efisiensi dinding-ke-plasma η_heat; efisiensi konversi termal η_th.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembangkit listrik bersih (Q_eng &gt; 1), secara sederhana η_th · η_heat · (Q + 1) &gt; 1 atau Q_plasma harus mencapai kisaran 20–40 (bila η_heat ≈ 0,4 dan η_th ≈ 0,35) tergantung daya bantu magnet/kriogenik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: NIF mencapai Q_target = 4,13 (8,6 MJ keluaran terhadap 2,08 MJ laser ke target) pada 7 April 2025 [S2], namun efisiensi laser dinding-ke-cahaya hanya ~0,5–1% sehingga Q_wall masih ≪ 1. Latihan: hitung Q_plasma minimum jika η_th = 0,35 dan η_heat = 0,5 dengan daya bantu 15%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang siklus daya uap/turbin atau integrasi jaringan listrik (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci interpretasi objektif data JET (Q=0,67), ITER (target Q=10 [S1]), NIF (Q_target=4,13 [S2]), dan peta jalan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penyalaan target Q_target &gt; 1 di laboratorium laser dengan pembangkit listrik fusi komersial yang sudah menghasilkan listrik bersih ke jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Suhu penyalaan ideal dan pengenceran bahan bakar oleh abu helium serta impuritas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh akumulasi abu helium-4 dan impuritas dinding (berilium, tungsten, karbon) terhadap ambang penyalaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan densitas bahan bakar D-T pada kuasi-netralitas tetap akibat fraksi impuritas f_Z = n_Z/n_e; kenaikan bremsstrahlung Z_eff; suhu ideal penyalaan tempat P_α = P_br (~4,3 keV untuk D-T murni); batas toleransi fraksi abu helium ~5–10% [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi impuritas f_Z; muatan efektif Z_eff = 1 + Σ f_Z Z(Z-1); faktor pengenceran (1 - Σ Z f_Z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_α = (1/4) n_e² (1 - Σ Z f_Z)² ⟨σv⟩ E_α. Agar penyalaan tetap mungkin, P_α &gt; P_br(Z_eff); pada impuritas tungsten Z ≈ 74 bahkan fraksi 10⁻⁴ mampu memadamkan plasma melalui radiasi garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika fraksi abu helium f_He = 0,10 (Z=2), maka faktor pengenceran ion bahan bakar turun menjadi (1 - 0,20)² = 0,64 (kehilangan 36% daya fusi) sementara Z_eff naik ke 1,20. Latihan: hitung fraksi oksigen (Z=8) yang menurunkan daya fusi sebesar 50%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model radiasi garis koronal multi-tingkat ionisasi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari kebutuhan divertor dan pengendalian interaksi plasma-dinding pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan radiasi garis impuritas berat dan hanya menghitung bremsstrahlung Z_eff saat menilai dampak erosi dinding logam tinggi-Z.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pengapungan Magnetik versus Inersial: Rezim Parameter dan Strategi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua jalur utama pencapaian triple product secara kuantitatif melalui perbedaan sembilan hingga dua belas orde besaran pada rapat partikel n dan waktu pengapungan τ.</p>
  <details>
  <summary><h3>A. Pemetaan dua ekstrem bidang n–τ: MCF berdensitas rendah vs ICF berdensitas ultra-tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pasangan parameter (n, τ, T) khas pada tokamak, stellarator, ICF laser, dan inti bintang deret utama.</p>
  <h4>Poin bahasan</h4>
  <p>Trade-off n × τ ≈ 10²⁰ m⁻³ s pada T ~ 15 keV; rezim MCF (n ~ 10²⁰ m⁻³, τ ~ 1–5 s) dibanding ICF (n ~ 10³¹ m⁻³, τ ~ 10⁻¹⁰ s); perbandingan densitas padatan D-T kriogenik (~4,5 × 10²⁸ m⁻³) terhadap kompresi seribu kali lipat [S3] [S7] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas partikel n (m⁻³); waktu pengapungan τ (s); rapat massa ρ (kg/m³); faktor kompresi ρ/ρ_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi hasil kali n · T · τ pada skala logaritmik: MCF ≈ 10²⁰ × 15 × 2 = 3 × 10²¹ m⁻³ keV s; ICF ≈ 10³¹ × 10 × 10⁻¹⁰ = 10²² m⁻³ keV s (skala hot spot lokal). Bandingkan pula tekanan p = 2 n k_B T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan plasma MCF (n = 10²⁰ m⁻³, T = 15 keV) ≈ 0,48 MPa (~5 atm), sedangkan tekanan hot spot ICF saat stagnasi menembus ratusan gigapascal (&gt; 10¹⁶ Pa). Latihan: hitung energi termal dalam kapsul D-T radius 50 μm pada kondisi ICF tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain optik laser 192 berkas (dibahas di Bab 10) atau desain kumparan superkonduktor (dibahas di Bab 5–6).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta pembanding makro bagi Bab 5–6 (MCF), Bab 10 (ICF), dan Bab 13 (fusi bintang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keduanya dapat dibandingkan hanya dari puncak daya sesaat; ICF menghasilkan gigawatt-terawatt dalam sub-nanodetik sehingga energi total per tembakan dalam orde megajoule.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan magnetik dan batas fisika parameter beta (β) dalam MCF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tekanan maksimum yang mampu ditahan medan magnet serta menjelaskan mengapa β menjadi pembatas ekonomi dan kerapatan daya MCF.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi parameter β = p / (B² / 2μ_0); ketergantungan rapat daya fusi P_fus ∝ β² B⁴; perbandingan β tokamak vs stellarator (W7-X mencapai β rata-rata volume 3% pada OP2.3 2025 [S3]); batas medan superkonduktor Nb₃Sn dan HTS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi magnetik B (T); permeabilitas vakum μ_0 = 4π × 10⁻⁷ H/m; tekanan plasma p (Pa); parameter beta β (tak berdimensi atau %).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan magnetik P_mag = B² / (2μ_0). Untuk B = 5,3 T (sekelas ITER), P_mag ≈ 11,2 MPa. Dengan β = 0,03, tekanan plasma maksimum ≈ 0,34 MPa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggandakan B dari 5 T ke 10 T menaikkan tekanan magnetik 4× dan berpotensi menaikkan rapat daya fusi P_fus hingga 16× pada β tetap. Latihan: hitung P_mag pada B = 12 T dan bandingkan dengan target β = 4–5% pembangkit listrik W7-X [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan batas ketidakstabilan Troyon secara tensorial (dibahas pada Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas medan magnet dengan skala ukuran mesin pada Bab 4–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan menaikkan medan magnet selalu bebas kendala; pada realitasnya tegangan mekanik Lorentz (∝ B²) dan batas arus kritis superkonduktor membatasi geometri.</p>
  </details>
  <details>
  <summary><h3>C. Parameter rapat-luas ρR dan fraksi pembakaran (burn-up fraction) dalam ICF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara waktu pengapungan inersial, kecepatan suara ion, rapat-luas ρR, serta efisiensi pembakaran bahan bakar.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi waktu penguraian kapsul τ_d ≈ R / c_s; syarat ρR ≥ 0,3–3 g/cm² agar partikel alfa 3,5 MeV berhenti di dalam hot spot dan menginisiasi burn wave; rumus empiris fraksi burn-up f_b = ρR / (ρR + H_B) [S3] [S7] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat-luas ρR (g/cm² atau kg/m²); parameter burn H_B ≈ 6–7 g/cm² untuk D-T; kecepatan suara ion c_s (m/s); radius kapsul R (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ρR = ∫_0^R ρ(r) dr. Fraksi pembakaran f_b ≈ ρR / (ρR + 6 g/cm²). Energi fusi per miligram D-T terbakar penuh ≈ 337 MJ/mg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kapsul mencapai ρR = 1,5 g/cm², maka f_b ≈ 1,5 / 7,5 = 0,20 (20% terbakar). Dari 0,2 mg D-T, energi keluaran ≈ 13,5 MJ. Latihan: hitung ρR yang diperlukan untuk mencapai burn-up 40%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan profil hidrodinamika kejutan 1-D atau instabilitas Rayleigh-Taylor (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan metrik analog triple product khusus ICF yang dipakai langsung saat menganalisis tembakan NIF 8,6 MJ [S2] di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kriteria ρR sama seperti kriteria nτ tanpa mengingat bahwa pada ICF massa kapsul dan penghentian partikel alfa yang menentukan perambatan gelombang nyala.</p>
  </details>
  <details>
  <summary><h3>D. Konsep pengapungan hibrida dan magnetisasi target (MTF / MagLIF)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali rezim antara (densitas 10²⁴–10²⁶ m⁻³, waktu μs) yang menggabungkan medan magnet awal dengan kompresi liner atau pulsa listrik.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme penekanan konduksi termal radial oleh medan magnet aksial terkompresi (fluks magnetik beku); pemanasan awal laser dan kompresi liner Z-pinch pada konsep MagLIF; pengurangan kebutuhan daya puncak laser dibanding ICF murni [S3] [S7] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius Larmor ion r_Li (m); parameter Hall ω_ci τ_i; fluks magnetik aksial Φ_B = B · A (Wb).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kompresi silinder ideal dengan fluks beku, B_akhir = B_awal · (R_awal / R_akhir)². Verifikasi apakah r_Li &lt; R_akhir agar partikel alfa tetap terperangkap secara magnetik saat stagnasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika B_awal = 10 T dan rasio konvergensi radial C_r = R_awal/R_akhir = 20, maka B_akhir ≈ 4.000 T (mengabaikan difusi resistif). Latihan: hitung radius Larmor partikel alfa 3,5 MeV pada B = 4.000 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci rekayasa rangkaian daya pulsa tegangan tinggi (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas peta parameter Bab 3.A sehingga pembaca memahami posisi konsep di luar tokamak/stellarator/laser murni.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konsep antara otomatis paling murah tanpa memperhatikan tantangan laju pengulangan (repetition rate) dan pergantian liner setiap tembakan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan jalur: operasi tunak versus pulsa dan tantangan siklus daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun matriks perbandingan fisika dan implikasi rekayasa dasar antara operasi tunak (stellarator), pulsa panjang (tokamak), dan pulsa cepat (ICF).</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan beban kejut termal pada dinding pertama; kebutuhan daya sirkulasi pemanas/driver; laju pengulangan target ICF (~10 Hz untuk pembangkit) dibanding durasi pulsa tokamak (ratusan-ribuan detik) dan W7-X (360 s pada OP2.3 [S3]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor beban siklus termal; frekuensi tembakan f_rep (Hz); turnover energi E_turn = P_in · t_pulse (GJ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk keluaran termal rata-rata P_avg = 1.000 MW dari tembakan ICF berenergi E_shot = 100 MJ, diperlukan f_rep = P_avg / E_shot = 10 Hz (~864.000 kapsul per hari).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembangkit ICF 10 Hz membutuhkan 3,15 × 10⁸ kapsul/tahun (vs ratusan tembakan/tahun di NIF saat ini), sementara stellarator W7-X OP2.3 telah mendemonstrasikan pelepasan kuasi-tunak 360 s berturut-turut dengan turnover energi 1,8 GJ [S3] (rincian daya rata-ratanya dibahas di Bab 6.D).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan analisis tekno-ekonomi (LCOE) atau proyeksi biaya modal pembangkit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka pembanding sebelum masuk ke desain geometris tokamak (Bab 5), stellarator (Bab 6), dan prospek 2050 (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kesiapan teknologi hanya dari satu angka rekor (mis. gain target atau suhu puncak) tanpa memperhitungkan durasi pulsa dan pembuangan panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Geometri Medan Magnet, Permukaan Fluks, dan Keseimbangan MHD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan keseimbangan gaya magnetohidrodinamika pada konfigurasi toroidal tanpa mengulang derivasi persamaan fluida MHD dasar yang telah dibahas pada Buku 27.</p>
  <details>
  <summary><h3>A. Alasan topologi torus dan kompensasi drift ∇B serta kurvatur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara fisika mengapa plasma tidak dapat dikekang dalam botol magnet lurus terbuka tanpa rugi ujung, dan mengapa torus murni juga mengalami drift pemisahan muatan.</p>
  <h4>Poin bahasan</h4>
  <p>Drift pemandu ∇B dan kurvatur pada medan toroidal B_φ ∝ 1/R; pemisahan ion ke satu arah vertikal dan elektron ke arah berlawanan; munculnya medan listrik vertikal E dan drift E × B yang melempar plasma ke luar dinding; perlunya puntiran garis medan (rotational transform) [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan drift v_∇B dan v_R (m/s); jari-jari mayor R (m); vektor satuan medan b = B/B; muatan q (C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>v_drift = (m / q B³) (v_⊥²/2 + v_∥²) (B × ∇B). Karena tanda q berlawanan bagi elektron dan ion, arah drift vertikal berlawanan sehingga memicu polarisasi E vertikal kecuali garis medan dipuntir secara heliks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk deuteron 15 keV pada R = 6 m dan B = 5 T, kecepatan drift vertikal ≈ 1,0 × 10³ m/s; tanpa puntiran, ion menempuh jarak 2 m hanya dalam 2 ms. Latihan: hitung perbandingan waktu keluar drift dengan target τ_E = 3 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teori gangguan orbit pemandu orde tinggi dari Buku 25–27.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi geometris utama munculnya medan poloidal pada tokamak (Bab 5) dan lilitan 3-D stellarator (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan magnet toroidal saja sudah cukup menahan plasma asalkan kuat; tanpa komponen poloidal, pemisahan muatan akan membubarkan plasma dalam milidetik.</p>
  </details>
  <details>
  <summary><h3>B. Faktor keselamatan q, transformasi rotasional ι, dan geseran magnetik (magnetic shear)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung keliling puntiran garis medan di torus serta peran permukaan rasional q = m/n terhadap stabilitas plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi faktor keselamatan q = (r B_φ) / (R B_θ) pada pendekatan silinder aspek besar; hubungan q = 2π / ι (iota-bar); beda permukaan rasional vs irasional; definisi geseran magnetik s = (r/q) dq/dr untuk meredam mode ketidakstabilan [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari minor r (m); jari-jari mayor R (m); medan poloidal B_θ (T); faktor keselamatan q; geseran magnetik s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>q(r) ≈ (r B_φ) / (R B_θ(r)). Pada tokamak, batas stabilitas tepi menuntut q_95 ≳ 3 dan q(0) ≈ 1 untuk menghindari mode kink besar. Hitung q(a) menggunakan B_θ(a) = μ_0 I_p / (2πa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 2 m, R = 6,2 m, B_φ = 5,3 T, dan arus plasma I_p = 15 MA (sekelas ITER), B_θ(a) = 1,5 T sehingga estimasi silinder q(a) ≈ 1,14 × (koreksi elongasi κ) → q_95 ≈ 3. Latihan: hitung q(a) jika B_φ diturunkan ke 3 T pada I_p tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi koordinat Boozer penuh untuk geometri 3-D.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar analisis mode kink/sawtooth di Bab 8 dan optimasi sudut iota stellarator di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan 'faktor keselamatan' sebagai rasio tegangan mekanis; dalam fisika plasma q adalah ukuran rasio jumlah putaran toroidal per satu putaran poloidal garis medan.</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan gaya radial J × B = ∇p dan persamaan Grad-Shafranov</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kondisi keseimbangan plasma simetri sumbu (axisymmetric) dalam bentuk persamaan eliptik Grad-Shafranov untuk fungsi fluks poloidal ψ.</p>
  <h4>Poin bahasan</h4>
  <p>Konservasi B · ∇p = 0 yang membuat tekanan konstan pada permukaan fluks magnetik ψ; hubungan B_φ R = F(ψ); interpretasi fisik suku tekanan p'(ψ) dan suku arus toroidal F F'(ψ) pada persamaan Grad-Shafranov; pergeseran Shafranov [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi fluks poloidal ψ (Wb/rad); operator eliptik Δ*; profil tekanan p(ψ); fungsi arus poloidal F(ψ) = R B_φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δ* ψ = R ∂/∂R ((1/R) ∂ψ/∂R) + ∂²ψ/∂Z² = -μ_0 R² p'(ψ) - F(ψ) F'(ψ). Solusi numerik menetapkan batas plasma terakhir tertutup (LCFS) dan lokasi titik-X divertor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tokamak a = 2,0 m, R = 6,2 m (a/R = 0,32), β_p = 1,0, dan l_i = 0,8, faktor (a/R)(β_p + l_i/2) · a/2 ≈ 0,32 × 1,4 × 1,0 ≈ 0,45 m (pergeseran sumbu magnetik ke arah luar R lebih besar). Latihan: tentukan tanda gradien tekanan di sisi dalam vs luar torus terhadap sumbu magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode komputasi solver FEM/EFIT secara algoritmik.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk keseimbangan MHD dasar di Buku 27 dan langsung dipakai untuk memahami bentuk-D (elongasi/triangularitas) tokamak di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sumbu magnetik selalu berhimpit dengan pusat geometris ruang vakum; kenaikan β selalu menggeser sumbu magnetik ke arah R lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk penampang D, elongasi κ, triangularitas δ, dan implikasi stabilitas vertikal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan fisika penampang plasma berbentuk D terelongasi serta trade-off munculnya ketidakstabilan vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan batas arus plasma dan β ketika penampang dibuat tidak bulat (elongasi κ ~ 1,7–1,8, triangularitas δ ~ 0,33–0,5); konfigurasi single-null vs double-null divertor; laju pertumbuhan mode vertikal (VDE) dan peran kumparan stabilisasi aktif [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Elongasi κ = b/a; triangularitas δ = (R_geo - R_top)/a; batas indeks medan n_decay.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pendekatan empiris, arus plasma maksimum yang diizinkan pada q_95 tetap bertambah sebanding dengan [1 + κ²(1 + 2δ²)]/2. Konsekuensi negatifnya, gradien medan poloidal memicu instabilitas gerak vertikal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meningkatkan κ dari 1,0 (lingkaran) ke 1,7 dengan δ = 0,33 meningkatkan faktor arus hampir 2,3× dibanding torus lingkaran pada R, a, dan B yang sama. Latihan: bandingkan risiko vertikal antara plasma κ = 1,0 dan κ = 1,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang pengontrol PID kumparan daya listrik untuk mitigasi VDE.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa ruang vakum tokamak modern (JET, ITER) berbentuk huruf D bukan lingkaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan elongasi setinggi mungkin tanpa batas; di atas κ ≈ 2, waktu tanggap stabilisasi aktif menjadi terlalu sempit sehingga risiko Vertical Displacement Event (VDE) melonjak.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan lintasan partikel passing, trapped, dan difusi neoklasik (banana orbit)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan orbit partikel bermuatan di medan toroidal tak seragam untuk memahami mengapa difusi melintasi garis medan jauh melampaui prediksi silinder klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Kesan efek cermin magnetik (mirror force) akibat variasi B(θ) ≈ B_0 / (1 + ε cos θ); syarat partikel terjebak (v_∥/v lebih kecil daripada √(2ε)); bentuk lintasan 'pisang' (banana orbit) dengan lebar Δr ≈ q r_L / √ε; skaling koefisien difusi neoklasik vs klasik [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek kebalikan ε = r/R; sudut pitch ξ = v_∥/v; lebar orbit banana w_b (m); difusivitas neoklasik χ_neo (m²/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi partikel terjebak f_t ≈ √(2ε). Lebar orbit banana w_b ≈ 2 q r_L / √ε. Koefisien difusi neoklasik di rezim pisang meningkat ~ q² / ε^(3/2) kali lipat dibanding difusi klasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ε = 0,3, q = 3, dan r_L ≈ 3 mm, lebar orbit banana w_b ≈ 2 × 3 × 3 / √0,3 ≈ 33 mm (~11 kali radius Larmor). Latihan: bandingkan fraksi partikel terjebak di pusat (ε = 0,05) vs tepi (ε = 0,32).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi transport turbulen anomali (dibahas pada Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan mengapa stellarator memerlukan optimasi isodinamik/quasi-symmetry agar partikel terjebak tidak hilang cepat (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan difusi klasik (skala r_L²) untuk mengestimasi waktu pengapungan tokamak; koreksi orbit pisang menaikkan kerugian bahkan tanpa turbulensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Arsitektur dan Fisika Tokamak: Dari JET hingga ITER</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip kerja tokamak sebagai perangkat pengapungan magnetik paling matang saat ini, dengan penekanan pada pencapaian final JET (69 MJ) dan target operasi ITER (Q = 10, 500 MW).</p>
  <details>
  <summary><h3>A. Sistem kumparan tokamak: Toroidal Field (TF), Poloidal Field (PF), dan Central Solenoid (CS)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan fungsi magnetik independen dari ketiga subsistem kumparan utama serta perannya terhadap pengapungan dan arus induksi plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Peran TF dalam membentuk medan utama B_φ; peran CS sebagai kumparan primer transformator induksi arus plasma I_p; peran PF untuk membentuk geometri D, titik-X, dan menahan keseimbangan radial terhadap gaya ekspansi lingkaran (hoop force) [S1] [S4] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus plasma I_p (MA); fluks magnetik solenoid Ψ_CS (Wb); medan toroidal puncak B_max (T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan fluks solenoid menginduksi tegangan putar V_loop = -dΨ_CS/dt yang menggerakkan I_p = V_loop / R_p. Karena fluks ΔΨ_CS terbatas, operasi induktif tokamak bersifat pulsa berdurasi ratusan detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma panas dengan R_p ≈ 10 nΩ dan I_p = 15 MA, V_loop ≈ 0,15 V; ketersediaan fluks bebas ~120 Wb membatasi flat-top induktif hingga orde ratusan detik. Latihan: hitung V_loop yang dibutuhkan jika suhu elektron turun setengahnya (ingat resistivitas Spitzer η_S ∝ T_e^(-3/2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail manufaktur penggulungan kabel Nb₃Sn atau kriogenik helium cair.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri Bab 4 dengan keterbatasan pulsa tokamak yang diatasi oleh arus non-induktif (Bab 5.D) atau stellarator (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kumparan TF sendiri mampu menginduksi arus plasma; arus I_p selalu berasal dari perubahan fluks CS (atau current drive non-induktif).</p>
  </details>
  <details>
  <summary><h3>B. Pemanasan awal ohmic dan kebutuhan pemanasan eksternal (NBI, ICRH, ECRH)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan fisik pemanasan Joule/ohmic pada suhu tinggi serta mekanisme fisika tiga metode pemanasan tambahan utama.</p>
  <h4>Poin bahasan</h4>
  <p>Skaling resistivitas Spitzer η_S ∝ T_e^(-3/2) yang membuat pemanasan ohmic meredup di atas ~3–5 keV; injeksi berkas netral (NBI) berenergi MeV pada ion negatif; resonansi siklotron ion (ICRH) dan elektron (ECRH) serta deposit daya terlokalisasi [S1] [S4] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistivitas Spitzer η_S (Ω·m); frekuensi siklotron ion ω_ci = Z_ieB/m_i dan elektron ω_ce = eB/m_e (rad/s); daya terinjeksi P_aux (MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_ohmic = η_S J². Untuk pemanasan resonansi gelombang, sesuaikan frekuensi sumber dengan ω = n ω_c(R); pada ECRH di B = 5,3 T, f_ce = eB / (2π m_e) ≈ 148 GHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung frekuensi fundamental ECRH pada B = 5,3 T menghasilkan ~148 GHz (menggunakan gyrotron 170 GHz pada sisi medan rendah/miring). Latihan: hitung frekuensi resonansi fundamental ion deuteron pada B = 5,3 T (~40 MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang pandu gelombang, antena RF, atau sumber ion negatif NBI secara mekanik.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung untuk pemanasan tambahan pada neraca daya Bab 2.A dan pengendalian ketidakstabilan lokal (NTM) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus plasma bisa dinaikkan terus untuk memanaskan plasma D-T hingga 15 keV; batas q dan penurunan η_S memaksa pemakaian pemanasan eksternal puluhan MW.</p>
  </details>
  <details>
  <summary><h3>C. Rezim pengapungan L-mode, H-mode, dan hukum penskalaan empiris IPB98(y,2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami transisi mendadak ke mode pengapungan tinggi (H-mode) serta memakai hukum penskalaan internasional untuk memproyeksikan τ_E.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme penekanan turbulensi tepi oleh geseran drift E × B pada ambang daya P_LH; terbentuknya pedestal tekanan tepi pada H-mode; kenaikan τ_E hampir 2× dibanding L-mode; bentuk regresi multi-mesin IPB98(y,2) dan eksponen ukurannya R^1,97 [S1] [S4] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya ambang P_LH (MW); waktu pengapungan τ_E,IPB98 (s); rasio elongasi κ; nomor massa efektif M (amu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>τ_E,IPB98(y,2) = 0,0562 · I_p^0,93 · B_T^0,15 · P^(-0,69) · n_19^0,41 · M^0,19 · R^1,97 · ε^0,58 · κ^0,78 (satuan: MA, T, MW, 10¹⁹ m⁻³, m). Perhatikan ketergantungan kuat pada ukuran R hampir kuadratik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: substitusi parameter ITER tipikal (I_p = 15 MA, B_T = 5,3 T, P = 100 MW, n_19 = 10, M = 2,5, R = 6,2 m, ε = 0,32, κ = 1,7) ke IPB98(y,2) menghasilkan τ_E ≈ 0,0562 × 12,4 × 1,28 × 0,0417 × 2,57 × 1,19 × 36,3 × 0,516 × 1,51 ≈ 3,2–3,4 s. Latihan: evaluasi dampak penggandaan daya pemanas P terhadap τ_E pada parameter lain tetap (efek degradasi P^(-0,69)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skenario alternatif I-mode atau QH-mode secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan dasar fisika mengapa proyek ITER harus dibangun sebesar dua kali ukuran JET [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah daya pemanas eksternal P akan selalu menaikkan τ_E; eksponen negatif -0,69 menunjukkan degradasi pengapungan seiring kenaikan daya.</p>
  </details>
  <details>
  <summary><h3>D. Arus bootstrap dan strategi operasi non-induktif (steady-state tokamak)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme arus self-driven akibat gradien tekanan serta peran arus non-induktif untuk memperpanjang durasi pulsa tokamak.</p>
  <h4>Poin bahasan</h4>
  <p>Asal fisika arus bootstrap dari gesekan antara partikel terjebak (banana) dan partikel bebas (passing) di hadapan gradien tekanan radial; fraksi bootstrap f_bs ∝ √ε β_p; kombinasi arus bootstrap dengan ECCD/NBCD untuk operasi hampir tunak [S1] [S4] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus bootstrap J_bs (MA/m²); poloidal beta β_p; fraksi arus bootstrap f_bs = I_bs / I_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala kasar f_bs ≈ C_bs √ε β_p. Target skenario operasi maju (advanced tokamak) mengincar f_bs ≈ 0,5–0,7 untuk mengurangi kebutuhan daya current drive eksternal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tokamak aspek sedang (ε = 0,3) dengan β_p = 2,0 dan C_bs ≈ 0,5, f_bs ≈ 0,55 sehingga lebih dari setengah arus plasma terbangkit mandiri tanpa solenoid. Latihan: identifikasi trade-off saat β_p dinaikkan terlalu tinggi terhadap batas stabilitas kink/RWM.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan koefisien matriks Onsager neoklasik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan komparatif menuju stellarator murni tanpa arus induksi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus bootstrap selalu seragam di pusat plasma; karena J_bs ∝ dp/dr, profilnya umumnya berlubang di sumbu magnetik dan harus dilengkapi arus eksternal.</p>
  </details>
  <details>
  <summary><h3>E. Pencapaian historis JET (pulsa #104522, 69 MJ) dan target serta jadwal baseline ITER 2024</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mensintesis pelajaran kuantitatif eksperimen D-T terbesar di dunia (JET) serta tujuan ilmiah dan jadwal terbarui ITER.</p>
  <h4>Poin bahasan</h4>
  <p>Rekor daya puncak JET 1997 (16 MW / 24 MW = Q 0,67 [S1]); rekor energi kampanye D-T terakhir JET 2023/publikasi 2024–2026 (pulsa #104522 menghasilkan 69 MJ dari 0,2 mg bahan bakar [S4] [S5]); revisi jadwal baseline ITER 2024 (tutup kriostat 2033, mulai operasi riset 2034, energi magnet penuh 2036, operasi D-T 2039 [S1]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi fusi terintegrasi E_fus (MJ); daya puncak P_fus (MW); faktor penguatan Q_plasma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi fusi per satuan massa bahan bakar: 69 MJ / 0,2 mg = 345 MJ/mg (catatan: efisiensi reaksi keseluruhan mencakup kehilangan/daur ulang di luar inti terbakar, nilai nominal reaksi penuh D-T murni adalah ~337 MJ/mg sehingga angka publikasi merujuk fuel burned). Bandingkan volume plasma JET (~90 m³) vs ITER (~840 m³).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: JET membuktikan mitigasi disrupsi dengan shattered pellet injector serta retensi bahan bakar pada dinding berilium-tungsten yang kini diadopsi ITER [S5]. Latihan: buat tabel perbandingan R, a, B_T, I_p, volume plasma, dan target Q antara JET dan ITER.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas politik pendanaan konsorsium internasional ITER.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur empiris utama sebelum membandingkan tokamak dengan stellarator (Bab 6) dan menyusun prospek 2050 (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip jadwal lama 'first plasma ITER 2025' yang sudah diganti oleh baseline resmi 2024 menuju start of research operation 2034 dan D-T 2039 [S1].</p>
  </details>
  <details>
  <summary><h3>F. Pengoperasian multi-tahap ITER dan validasi sistem terintegrasi sebelum D-T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rasional pentahapan eksperimen hidrogen/deuterium menuju D-T penuh agar seluruh subsistem diuji sebelum aktivasi neutron ruang vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap komisioning terintegrasi, plasma awal non-aktif (H/He) untuk mengkalibrasi diagnostik, kontrol vertikal, dan pemanas RF/NBI; pengujian mitigasi disrupsi SPI sebelum operasi D-T 2039; pengendalian risiko dosis radiasi pemeliharaan [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap operasi non-aktif vs aktif D-T; batas aktivasi neutron awal; kesiapan remote handling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kesiapan tiap gerbang operasi: sebelum memasukkan tritium, seluruh mode kontrol posisi, batas Greenwald, dan mitigasi disrupsi harus lolos pengujian di bawah energi magnet penuh (2036) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengalaman transisi dinding Be/W di JET (2011–2023) menunjukkan perlunya kampanye deuterium terlebih dahulu sebelum injeksi tritium agar kalibrasi pembuangan panas dan detritiasi terbukti andal [S5]. Latihan: sebutkan dua keuntungan ilmiah menjalankan tahap energi magnet penuh 3 tahun sebelum D-T.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rincian regulasi keselamatan nuklir lokal Prancis (ASN).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.E dan terhubung langsung ke jadwal 2033–2039 pada Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tahap non-aktif hanya membuang waktu; perbaikan komponen dalam bejana jauh lebih cepat dilakukan sebelum struktur teraktivasi neutron 14 MeV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Stellarator dan Optimasi Medan Magnet Tiga Dimensi: Wendelstein 7-X</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis cara stellarator menghasilkan transformasi rotasional sepenuhnya dari kumparan eksternal 3-D tanpa arus induksi plasma, termasuk capaian kampanye OP2.3 Wendelstein 7-X (2025).</p>
  <details>
  <summary><h3>A. Prinsip pengapungan murni eksternal dan ketiadaan arus toroidal bersih</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana simetri heliks eksternal meniadakan kebutuhan solenoid pusat dan secara inheren menghilangkan disrupsi yang dipicu arus plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangkitan medan toroidal dan poloidal serentak melalui kumparan non-planar 3-D (atau konfigurasi torsatron/heliotron); kemampuan operasi steady-state sejati tanpa batas fluks transformator; hilangnya ancaman disrupsi arus besar (major disruption) dibanding tokamak [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi rotasional eksternal ι_ext; jumlah periode medan simetri N_fp (mis. W7-X memiliki N_fp = 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis lintasan medan magnet vakum dilakukan melalui penelusuran garis medan (Poincaré plot) pada bidang poloidal Φ = konstan untuk memverifikasi adanya permukaan fluks tertutup bersarang tanpa pulau magnetik merusak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena tidak memerlukan arus I_p besar, W7-X dapat menjalankan pelepasan energi tinggi hingga 360 s berturut-turut (1,8 GJ energy turnover pada OP2.3) tanpa risiko kehabisan fluks solenoid [S3]. Latihan: bandingkan jumlah mode ketidakstabilan MHD berbasis gradien arus antara tokamak dan stellarator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail CNC/rekayasa mekanik pengecoran kumparan non-planar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan struktural langsung dengan Bab 5 (tokamak).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan stellarator sepenuhnya bebas masalah transport atau instabilitas; meski bebas disrupsi arus, stellarator tetap rentan terhadap transport neoklasik 1/ν jika medan 3-D tidak dioptimasi.</p>
  </details>
  <details>
  <summary><h3>B. Masalah transport neoklasik 1/ν dan konsep optimasi quasi-symmetry serta quasi-isodynamicity</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa stellarator klasik gagal pada suhu reaktor serta bagaimana desain numerik modern menekan kehilangan partikel terjebak.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab lolosnya partikel terjebak lokal (helical ripple traps) di stellarator tak teroptimasi sehingga difusivitas melonjak sebagai χ_neo ∝ 1/ν pada kolisionalitas rendah; dua jalur solusi: quasi-symmetry (QA/QH) dan quasi-isodynamicity (QI seperti W7-X) [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi tumbukan ν (s⁻¹); amplitudo riak magnetik efektif ε_eff; koefisien difusi rezim 1/ν D_1/ν.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rezim kolisionalitas rendah (ν* ≪ 1), D_1/ν ∝ ε_eff^(3/2) · v_d² / ν. Optimasi desain meminimalkan ε_eff hingga di bawah ~1% untuk mengembalikan performa pengapungan ke level tokamak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengurangan ε_eff dari 5% ke 0,5% menurunkan koefisien rugi transport 1/ν sebesar faktor 10^(3/2) ≈ 31,6×. Latihan: bedakan syarat kontur |B| pada permukaan fluks antara konfigurasi QA, QH, dan QI.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan algoritma optimasi kode STELLOPT/SIMSOPT secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar teoretis di balik pencapaian rekor triple product durasi panjang W7-X (Bab 6.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap optimasi medan 3-D hanya meminimalkan ukuran kumparan; tujuan utamanya adalah menjaga drift radial rata-rata partikel terjebak mendekati nol.</p>
  </details>
  <details>
  <summary><h3>C. Topologi tepi, island divertor, dan kendali pembuangan panas pada W7-X</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara stellarator mengarahkan fluks panas tepi ke pelat divertor melalui pulau magnetik alami tanpa kumparan titik-X terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan rantai pulau magnetik tepi (mis. ι = 5/5 pada konfigurasi standar W7-X) sebagai saluran alami pembuangan panas dan partikel (island divertor); panjang koneksi garis medan L_c yang panjang untuk menyebarkan beban panas; mode pelepasan radiatif (detachment) [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang koneksi L_c (m); kerapatan fluks panas puncak q_t (MW/m²); nilai batas material divertor (~10 MW/m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban panas tegak lurus pelat q_t = q_∥ sin(α_inc), dengan sudut datang garis medan α_inc kecil (~1–3°). Panjang koneksi besar memberi ruang bagi pendinginan radiatif tepi sebelum plasma menyentuh pelat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan α_inc = 1,5° (sin 1,5° ≈ 0,026), fluks paralel 300 MW/m² terproyeksi menjadi ~7,8 MW/m² pada pelat divertor, masih di bawah batas desain pendinginan air ~10 MW/m². Latihan: hitung perubahan q_t jika sudut datang meningkat menjadi 4°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia erosi pelat karbon-CFC atau tungsten secara metalurgis (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan divertor titik-X tokamak pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pulau magnetik selalu merusak pengapungan; pada inti plasma memang dihindari, namun pada tepi stellarator justru dimanfaatkan secara presisi sebagai arsitektur divertor.</p>
  </details>
  <details>
  <summary><h3>D. Capaian kampanye OP2.3 Wendelstein 7-X (2025): triple product, energy turnover, dan β volume</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi bukti eksperimental terkini W7-X yang memvalidasi konsep stellarator menuju reaktor tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Rekor dunia triple product untuk durasi plasma panjang (&gt; 30 s, rentang 30–40 s) pada 22 Mei 2025 [S3]; kenaikan energy turnover mencapai 1,8 GJ dalam pelepasan 360 s (melampaui rekor sebelumnya 1,3 GJ Feb 2023 dan pelepasan 1.000 s EAST) [S3]; pencapaian β rata-rata volume 3% dengan suhu puncak ion ~40 juta °C (target pembangkit 4–5%) [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy turnover E_turn (GJ); durasi pelepasan t_p (s); volume-averaged beta ⟨β⟩ (%); suhu ion puncak T_i(0) (keV atau °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi suhu ion: 40 juta °C ≈ 40 × 10⁶ K → k_BT_i ≈ 3,45 keV. Evaluasi daya pemanas rata-rata pada rekor energy turnover: P_avg = 1,8 GJ / 360 s = 5,0 MW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen β = 3%, medan magnet sengaja diturunkan ke ~70% nilai nominal untuk menurunkan tekanan magnetik sehingga tekanan plasma relatif naik menuju kondisi pembangkit [S3]. Latihan: hitung faktor kenaikan tekanan plasma yang masih diperlukan untuk mencapai target ⟨β⟩ = 4,5% pada B tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan penting: W7-X saat ini beroperasi memakai plasma hidrogen/deuterium tanpa tritium (bukan fasilitas bahan bakar D-T).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan bukti empiris terkini bagi matriks pembanding Bab 6.E dan prospek 2050 di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpretasikan rekor 1,8 GJ energy turnover W7-X sebagai keluaran energi fusi; angka itu adalah produk daya pemanas injeksi × durasi plasma untuk membuktikan ketahanan pembuangan panas.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis komparatif tokamak versus stellarator untuk desain pembangkit masa depan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun penilaian kuantitatif seimbang atas kelebihan, kekurangan, dan hambatan riset terbuka antara kedua arsitektur MCF utama.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan daya sirkulasi pemeliharaan arus; risiko disrupsi; kompleksitas toleransi manufaktur kumparan 3-D (~mm pada diameter &gt; 10 m); ruang akses pemeliharaan selimut pembiak tritium (breeding blanket); status kesiapan data D-T [S3] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi penyelarasan magnetik δB/B; ketersediaan ruang dalam torus (clearance blanket).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rubrik perbandingan berbasis parameter terukur: durasi pulsa, ⟨β⟩ tercapai, kebutuhan current drive eksternal, kerumitan geometris magnet, dan pengalaman operasi D-T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tokamak unggul pada kesederhanaan kumparan dan kematangan data D-T (JET/ITER), sedangkan stellarator unggul pada ketiadaan disrupsi arus dan operasi steady-state alami (W7-X) [S1] [S3]. Latihan: susun argumen mengapa kedua jalur masih dikejar paralel hingga 2040-an.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memilih satu 'pemenang' tunggal karena keputusan rekayasa komersial masih bergantung pada validasi pembakaran D-T ITER dan generasi stellarator berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup segmen arsitektur MCF sebelum masuk ke transport turbulen (Bab 7) dan ketidakstabilan MHD (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan keduanya hanya dari rekor triple product sesaat tanpa memasukkan faktor disrupsi, daya sirkulasi arus, dan kesulitan manufaktur magnet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transport Turbulen, Mikroturbulensi, dan Rezim Pengapungan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa laju kebocoran panas pada tokamak maupun stellarator puluhan hingga ratusan kali lebih besar dari prediksi neoklasik, serta mekanisme penekanan turbulensi.</p>
  <details>
  <summary><h3>A. Kesenjangan transport anomali terhadap difusi klasik dan neoklasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuantifikasi selisih antara difusivitas panas eksperimental dan nilai teoretis neoklasik menggunakan data profil radial.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran gradien suhu dan fluks panas radial untuk mengekstrak χ_eff eksperimental; perbandingan χ_e dan χ_i terhadap prediksi klasik/neoklasik; konsep gyro-Bohm scaling χ_GB ~ (r_L/a) (k_BT/eB) [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Difusivitas panas efektif χ_eff (m²/s); panjang skala gradien L_T = -T / (dT/dr) (m); parameter skala ρ* = r_L / a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari hukum Fourier radial efektif q_r = -n χ_eff (dT/dr), estimasi τ_E ≈ a² / (4 χ_eff). Verifikasi apakah χ_eff skala dengan 1/B (Bohm) atau r_L/aB (gyro-Bohm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk plasma a = 2 m dengan target τ_E = 3 s, difusivitas rata-rata maksimum χ_eff ≈ 4 / 12 ≈ 0,33 m²/s — nilai ini tetap jauh lebih tinggi daripada difusi klasik elektron. Latihan: hitung perubahan χ_GB jika ukuran mesin diperbesar 2× pada B dan T tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan gyrokinetik lima dimensi secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan orbit banana (Bab 4.E) dengan mode mikroturbulensi spesifik di Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan plasma tenang selama tidak ada instabilitas MHD besar; bahkan tanpa mode MHD makroskopis, mikroturbulensi terus-menerus memompa panas keluar.</p>
  </details>
  <details>
  <summary><h3>B. Mode mikroturbulensi utama: ITG, TEM, dan ETG</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pemicu, panjang skala tegak lurus, dan kanal kerugian (ion vs elektron) bagi tiga mode mikroturbulensi utama.</p>
  <h4>Poin bahasan</h4>
  <p>Mode Ion Temperature Gradient (ITG) pada k_⊥ r_Li ~ 0,1–1 yang mendominasi kehilangan panas ion; Trapped Electron Mode (TEM) akibat resonansi presesi elektron terjebak; Electron Temperature Gradient (ETG) pada skala k_⊥ r_Le yang menguras panas elektron [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang skala gradien ternormalisasi R/L_Ti, R/L_Te, R/L_n; rasio suhu η_i = L_n / L_Ti; vektor gelombang tegak lurus k_⊥ (m⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang kritis ITG muncul saat R/L_Ti melampaui (R/L_Ti)_crit ≈ 4–6; di atas ambang ini fluks panas meningkat tajam (stiff profiles).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada skala B = 5 T dan T = 10 keV, r_Li ≈ 2,9 mm sehingga pusaran ITG berdimensi sentimeter, sedangkan r_Le ≈ 0,05 mm sehingga pusaran ETG berdimensi sub-milimeter. Latihan: bandingkan dampak profil densitas datar terhadap aktivasi TEM vs ITG.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi komputasi superkomputer PIC/Eulerian gyrokinetik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi target penekanan oleh aliran zonal (Bab 7.C) dan penghalang transport internal (Bab 7.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh fluks panas disebabkan oleh satu jenis turbulensi saja; rasio kerugian elektron terhadap ion berubah bergantung pada metode pemanasan (NBI vs ECRH).</p>
  </details>
  <details>
  <summary><h3>C. Aliran zonal (zonal flows) dan penekanan turbulensi oleh geseran E × B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme umpan balik mandiri tempat turbulensi meredam dirinya sendiri melalui aliran geser poloidal E × B.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangkitan aliran zonal berbilang gelombang toroidal n=0, poloidal m=0 dari tegangan Reynolds turbulensi; syarat pemotongan pusaran ketika laju geseran ω_E×B melebihi laju pertumbuhan linier maksimum γ_max; siklus predator-mangsa menjelang transisi L-H [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju geseran E × B ω_E×B = (r/q) d/dr (q E_r / rB) (s⁻¹); laju pertumbuhan linier mode γ_max (s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria penekanan Waltz: ω_E×B ≳ γ_max. Pada tepi plasma saat daya mendekati ambang P_LH, gradien tekanan tajam memperbesar E_r radial sehingga memicu lompatan pengapungan H-mode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pusaran ITG tumbuh pada γ_max = 1 × 10⁵ s⁻¹ dan geseran E_r lokal menghasilkan ω_E×B = 1,5 × 10⁵ s⁻¹, maka korelasi radial pusaran pecah sehingga χ_i anjlok. Latihan: jelaskan mengapa E_r negatif tajam menstabilkan pedestal tepi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan kopel mode wave-kinetic tiga gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan penjelasan fisik di balik hukum penskalaan H-mode IPB98(y,2) pada Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan listrik radial E_r selalu merusak pengapungan; justru gradien E_r (geserannya) merupakan perisai alami terbaik terhadap mikroturbulensi.</p>
  </details>
  <details>
  <summary><h3>D. Penghalang Transport Internal (ITB) dan kontrol profil geseran magnetik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi teknik penciptaan zona pengapungan unggul di inti plasma melalui geseran magnetik negatif/lemah dan profil q khusus.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep reversed/negative magnetic shear (dq/dr bernilai negatif) untuk menekan pertumbuhan ITG di inti; peranan injeksi berkas netral dan arus lokal ECCD; keterbatasan kestabilan ITB terhadap gradien tekanan ekstrem dan akumulasi impuritas inti [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Geseran magnetik s = (r/q) dq/dr; lokasi jari-jari kaki ITB r_ITB/a; faktor peningkatan pengapungan H_98.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi posisi q_min pada profil q(r); gradien tekanan lokal di dalam ITB memicu arus bootstrap besar sehingga dapat menopang operasi steady-state bila profil tidak kolaps oleh instabilitas MHD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skenario hybrid dan reversed-shear di tokamak sering mencapai faktor H_98 = 1,2–1,5 di atas standar H-mode, namun rentan menumpuk impuritas berat di sumbu akibat turunnya difusivitas turbulen. Latihan: bandingkan risiko akumulasi abu helium di inti antara L-mode dan ITB kuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sistem kontrol umpan balik waktu nyata untuk mempertahankan lokasi q_min.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.D (arus bootstrap) dengan tantangan kontrol MHD Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ITB yang makin curam selalu lebih baik; akumulasi abu helium dan risiko mode balon/kink tepi ITB dapat memicu keruntuhan termal cepat.</p>
  </details>
  <details>
  <summary><h3>E. Hukum penskalaan transport tepi, lebar SOL (scrape-off layer), dan masalah beban panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konsekuensi lebar lapisan buang panas sempit (λ_q) di luar separatrix terhadap daya tahan pelat divertor mesin skala reaktor.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan keseimbangan konduksi paralel Spitzer-Härm vs difusi tegak lurus di SOL; hukum penskalaan empiris Eich yang menunjukkan λ_q ∝ B_p^(-1,19) (sangat tipis pada tokamak medan tinggi); implikasi proyeksi λ_q ≈ 1 mm untuk ITER [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar peluruhan fluks panas λ_q (mm); medan poloidal tepi B_p (T); fluks panas paralel q_∥ (GW/m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan daya lintas separatrix P_SOL dan jari-jari mayor R, perkiraan beban panas paralel ≈ P_SOL / (2π R λ_q B_p / B_T). Cek sensitivitas beban puncak terhadap penurunan λ_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk P_SOL = 100 MW, R = 6,2 m, λ_q = 1 mm, dan B_p/B_T = 0,25, fluks paralel q_∥ = 100 MW / (2π × 6,2 × 0,001 × 0,25) ≈ 10,3 GW/m²; melebarnya λ_q ke 5 mm menurunkan q_∥ menjadi ≈ 2,05 GW/m². Latihan: hitung q_t pada pelat divertor untuk sudut miring 2°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia plasma netral atau molekul di ruang divertor (dirujuk ke Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani transport inti (Bab 7.A–D) dengan fisika interaksi plasma-dinding dan divertor (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan λ_q membesar otomatis seiring membesarnya jari-jari mesin R; data Eich justru menunjukkan λ_q tidak bergantung pada R melainkan mengecil terhadap B_p.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ketidakstabilan MHD Makroskopis dan Batas Operasi Tokamak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mode ketidakstabilan skala besar yang menentukan batas tekanan, batas densitas, dan risiko disrupsi fatal pada tokamak; konsep dasar MHD linier dirujuk ke Buku 27.</p>
  <details>
  <summary><h3>A. Prinsip energi δW dan klasifikasi mode digerakkan arus vs digerakkan tekanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria energi potensial ideal MHD δW untuk membedakan ketidakstabilan kink, interchange, dan ballooning.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan stabilitas ΔW = δW_F + δW_S + δW_V; mode stabil jika δW &gt; 0 untuk seluruh pergeseran ξ yang sah; peran arus paralel J_∥ dalam memicu kink vs peran gradien tekanan ∇p di sisi kurvatur buruk dalam memicu mode ballooning [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan energi potensial δW (J); vektor pergeseran plasma ξ (m); angka mode poloidal m dan toroidal n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mode resonan berada di permukaan fluks rasional q(r_s) = m/n. Evaluasi apakah permukaan rasional terletak di dalam plasma (mode internal) atau melintasi tepi (mode eksternal yang diperparah atau distabilkan dinding konduktor).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mode eksternal kink m/n = 2/1, permukaan rasional q = 2 berada dekat tepi plasma; mendekatkan dinding konduktor mengurangi energi vakum δW_V dan memperlambat pertumbuhan. Latihan: klasifikasikan mode 1/1 di inti sebagai mode digerakkan arus atau tekanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan variasi integral volume δW_F secara aljabar penuh dari Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka tunggal untuk menganalisis seluruh instabilitas Bab 8.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh mode dengan q rasional pasti merusak plasma; mode dapat tetap stabil apabila geseran magnetik s tinggi atau arus tepi dijaga landai.</p>
  </details>
  <details>
  <summary><h3>B. Osilasi sawtooth (q = 1) dan batas kerapatan Greenwald (n_G)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme perataan suhu inti berulang akibat sawtooth serta batas densitas empiris yang menghentikan arus plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Dinamika rekoneksi magnetik parsial Kadomtsev saat q(0) turun di bawah 1; peranan sawtooth membuang abu helium namun berpotensi memicu NTM; definisi batas Greenwald n_G = I_p / (π a²) dan konsekuensi radiasi tepi bila n &gt; n_G [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kerapatan Greenwald n_G (10²⁰ m⁻³); arus plasma I_p (MA); jari-jari minor a (m); faktor fraksi Greenwald f_GW = n̄_e / n_G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n_G [10²⁰ m⁻³] = I_p [MA] / (π a² [m²]). Pada operasi normal, tokamak dijaga pada f_GW ≈ 0,8–0,9 karena melampaui 1,0 sering memicu keruntuhan radiasi tepi (MARFE) menuju disrupsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ITER dengan I_p = 15 MA dan a = 2,0 m, n_G = 15 / (4π) ≈ 1,19 × 10²⁰ m⁻³; target kerja ~1,0 × 10²⁰ m⁻³ berada pada f_GW ≈ 0,85. Latihan: hitung n_G untuk tokamak kompak a = 1,0 m dengan I_p = 8 MA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan efek kinetik partikel cepat pada stabilisasi sawtooth secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung untuk batas parameter kerja di Bab 5 dan batas disrupsi di Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira densitas bahan bakar selalu bisa dinaikkan bebas demi mendongkrak triple product; melampaui batas Greenwald memicu pendinginan tepi dan disrupsi.</p>
  </details>
  <details>
  <summary><h3>C. Mode tearing resistif dan Neoclassical Tearing Modes (NTM)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis terbentuknya pulau magnetik resistif akibat hilangnya arus bootstrap di dalam pulau saat β plasma tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Beda mode tearing klasik (digerakkan Δ' &gt; 0) vs NTM (digerakkan defisit arus bootstrap δJ_bs di dalam pulau); persamaan Rutherford termodifikasi untuk laju pertumbuhan lebar pulau w; penekanan NTM melalui penyuntikan arus lokal ECCD tepat di titik-O pulau [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar pulau magnetik w (m); indeks stabilitas tearing Δ'; lebar pulau ambang w_seed (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dw/dt ∝ Δ' + C_bs β_p / w - C_pol (w_pol/w³). Bila benih pulau dari sawtooth/ELM melebihi w_seed, pulau tumbuh besar mengunci rotasi plasma dan memicu disrupsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mode NTM 3/2 atau 2/1 mampu memangkas waktu pengapungan energi τ_E sebesar 20–50% jika dibiarkan tumbuh melampaui w ≈ 0,1 a. Latihan: jelaskan mengapa ECCD sangat selektif secara radial ketika ditembakkan pada permukaan q = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kontrol radar/cermin kemudi ECCD waktu nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemanasan lokal ECRH (Bab 5.B) dengan strategi menjaga β stabil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap NTM akan hilang sendiri bila Δ' &lt; 0; selama β_p tinggi dan benih pulau ada, defisit arus bootstrap terus membesarkan pulau.</p>
  </details>
  <details>
  <summary><h3>D. Batas beta Troyon dan Edge Localized Modes (ELM) pada pedestal H-mode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas tekanan maksimum sebelum mode kink/ballooning meledak serta menganalisis pelepasan energi periodik di tepi H-mode.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter beta ternormalisasi β_N = β(%) · a · B / I_p dan batas empiris Troyon β_N ≈ 2,8–3,5; fisika kopel peeling-ballooning yang memicu ELM tipe-I; beban pulsa energi ELM pada pelat divertor tungsten; metode mitigasi dengan Resonant Magnetic Perturbations (RMP) atau pelet cepat [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beta ternormalisasi β_N (%·m·T/MA); kehilangan energi per ELM ΔW_ELM (MJ); fluks energi sesaat ke divertor (MJ/m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas Troyon: β_max (%) ≈ g_T · I_p [MA] / (a [m] · B_T [T]), dengan g_T ≈ 2,8 (tanpa dinding stabilisasi) hingga ~3,5–4,0 (dengan dinding). Untuk α_ELM, jaga beban pulsa divertor di bawah batas leleh/retak tungsten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ITER pada I_p = 15 MA, a = 2 m, B_T = 5,3 T memiliki I_p/(aB_T) ≈ 1,42 MA/(m·T), sehingga batas β_N = 2,8 memberi β_max ≈ 4,0%. Latihan: hitung energi yang terlepas per ELM jika ΔW_ELM = 5% dari energi pedestal ~100 MJ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skenario operasi ELM-free (QH-mode/I-mode) secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas tahan beban divertor yang dibahas lebih lanjut pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua ELM harus dimatikan tanpa memperhatikan efek pembersihan impuritas; penghilangan ELM murni menuntut kanal pengganti pembuangan impuritas tepi.</p>
  </details>
  <details>
  <summary><h3>E. Disrupsi tokamak, elektron pelari (runaway electrons), dan mitigasi Shattered Pellet Injection</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan urutan fisika disrupsi besar serta strategi mitigasi terkini hasil warisan eksperimen JET untuk melindungi ruang vakum ITER.</p>
  <h4>Poin bahasan</h4>
  <p>Dua fase disrupsi: thermal quench (TQ, &lt; 1 ms) yang mengosongkan energi termal ke dinding, diikuti current quench (CQ, 10–100 ms) yang memicu arus halo dan tegangan induksi besar; akselerasi longsoran elektron pelari hingga puluhan MeV; mitigasi Shattered Pellet Injection (SPI) neon/argon [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu quench termal τ_TQ (ms); laju peluruhan arus dI_p/dt (MA/ms); batas gaya elektro-magnetik halo; faktor mitigasi radiasi f_rad.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Medan listrik induksi E_∥ ≈ L (dI_p/dt) / (2πR). Jika E_∥ melampaui medan kritis Connor-Hastie E_c = (n_e e³ lnΛ) / (4π ε_0² m_e c²), elektron mengalami akselerasi longsoran relativistik (avalanche).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika I_p = 15 MA runtuh dalam τ_CQ = 30 ms dengan L ≈ 10 μH pada R = 6,2 m, E_∥ dapat mencapai puluhan V/m, jauh di atas E_c ~ 0,1 V/m sehingga berisiko membentuk berkas runaway MeV. Latihan: jelaskan bagaimana SPI menaikkan n_e secara merata untuk meredam elektron pelari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain katup kriogenik atau perancangan baut penyangga mekanik ruang vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil riset keselamatan terakhir JET (Vianello et al. 2026 [S5]) untuk desain sistem mitigasi ITER [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira disrupsi hanya mematikan plasma secara halus; tanpa SPI, arus halo dan berkas runaway berenergi MeV mampu melelehkan pelat dinding pertama dalam satu kejadian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Gelombang, Pemanasan Frekuensi Radio, dan Interaksi Partikel Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori gelombang elektromagnetik dalam plasma bermagnet (terpisah dari osilasi Langmuir dasar Buku 26) untuk pemanasan tambahan, kontrol arus, serta ketidakstabilan partikel alfa.</p>
  <details>
  <summary><h3>A. Peta cut-off dan resonansi pada plasma bermagnet (diagram CMA ringkas)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan wilayah perambatan, pemantulan (cut-off), dan penyerapan daya (resonansi) gelombang RF pada profil densitas dan medan magnet tokamak.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan antara frekuensi plasma ω_pe, frekuensi siklotron ω_ce, dan ω_ci terhadap aksesibilitas gelombang O-mode dan X-mode; konsep batas densitas cut-off bagi ECRH; resonansi hibrida atas (UH) dan bawah (LH) [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi plasma elektron ω_pe = √(n_e e² / ε_0 m_e) (rad/s); rasio ω_pe / ω_ce; indeks bias n_ref = ck / ω.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gelombang O-mode memantul ketika ω = ω_pe (n_cut = ε_0 m_e ω² / e²). Untuk f = 170 GHz, hitung n_cut ≈ 3,6 × 10²⁰ m⁻³ dan verifikasi terhadap densitas inti ITER.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada densitas inti 1,0 × 10²⁰ m⁻³, ω_pe ≈ 5,64 × 10¹¹ rad/s (f_pe ≈ 90 GHz), sehingga gyrotron 170 GHz O-mode dapat menembus bebas hingga pusat plasma ITER. Latihan: cek apakah f = 85 GHz O-mode dapat mencapai pusat pada densitas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tensor dielektrik plasma dingin 3×3 penuh dari Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan perancangan frekuensi sistem pemanas dan diagnostik interferometri/reflektometri (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menaikkan frekuensi gyrotron tanpa batas selalu lebih mudah; di atas 170–240 GHz teknologi tabung vakum daya MW masih terbatas secara termal.</p>
  </details>
  <details>
  <summary><h3>B. Pemanasan dan pembangkitan arus ECRH/ECCD serta Lower Hybrid (LHCD)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penyerapan resonansi siklotron elektron yang terlokalisasi serta mekanisme asimetri momentum elektron untuk pembangkitan arus non-induktif.</p>
  <h4>Poin bahasan</h4>
  <p>Resonansi Doppler-tergeser ω - k_∥ v_∥ = n ω_ce / γ; efisiensi pembangkitan arus Fisch-Boozer akibat turunnya laju tumbukan elektron cepat; perbedaan lokasi deposisi presisi tinggi ECCD (untuk kontrol NTM) dibanding efisiensi tinggi LHCD di tepi [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi current drive η_CD = n̄_20 R I_CD / P_CD (A·m⁻²/W); indeks bias paralel n_∥ = ck_∥/ω.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung arus yang dibangkitkan: I_CD = η_CD · P_CD / (n̄_20 R). Untuk ECCD dengan η_CD ≈ 0,25 × 10²⁰ A/(W·m²), nilai n̄_20 tinggi membuat daya yang dibutuhkan melonjak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan η_CD = 0,25, n̄_20 = 1,0, R = 6,2 m, dan P_CD = 20 MW, arus yang dihasilkan I_CD ≈ 0,81 MA. Latihan: bandingkan daya yang dibutuhkan jika η_CD = 0,40 pada densitas setengahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain peluncur cermin steerable secara mekanik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan alat kendali bagi NTM (Bab 8.C) dan operasi steady-state tokamak (Bab 5.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi current drive tetap konstan saat densitas meningkat; arus yang dibangkitkan justru berbanding terbalik dengan densitas n_e.</p>
  </details>
  <details>
  <summary><h3>C. Pemanasan ICRH, mode konversi, dan pemanasan minoritas ion</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme gelombang cepat magnetosonik (fast wave) memanaskan ion mayoritas maupun minoritas di inti plasma berdensitas tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Kendala polarisasi listrik tangan kanan vs tangan kiri pada resonansi fundamental mayoritas; solusi penambahan fraksi minoritas (mis. 5% ³He dalam D-T atau H dalam D); pembentukan ekor ion energi tinggi yang selanjutnya memanaskan elektron/ion termal [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi minoritas f_min = n_min / n_e; frekuensi resonansi harmonik kedua 2ω_cT; impedansi kopling antena.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat resonansi harmonik kedua tritium (2ω_cT) berhimpit dengan fundamental ³He (ω_c3He) pada medan B yang sama karena (Z/A)_3He = 2/3 = 2 × (1/3) = 2(Z/A)_T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada B = 5,3 T, f_c3He ≈ 54 MHz; menyetel antena ICRH ke frekuensi ini memungkinkan pemanasan inti plasma D-T tanpa terhalang cut-off densitas tinggi. Latihan: hitung fraksi daya yang diserap ion vs elektron bila ekor ion melebihi energi kritis E_c.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain Faraday screen dan pencocokan impedansi saluran koaksial.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan NBI/ECRH pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memanaskan deuterium murni pada ω_cD fundamental saja; efek perisai polarisasi plasma menekan komponen E_+ sehingga penyerapan langsung menjadi sangat lemah.</p>
  </details>
  <details>
  <summary><h3>D. Injeksi Berkas Netral (NBI) dan fisika ionisasi di dalam plasma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan jalur netralisasi berkas ion energi MeV agar mampu menembus medan magnet toroidal, lalu terionisasi dan mendepositkan energi serta momentum.</p>
  <h4>Poin bahasan</h4>
  <p>Beda efisiensi netralisasi ion positif (anjlok di atas ~100 keV) vs ion negatif D⁻ (~60% hingga 1 MeV untuk ITER); penampang lintang ionisasi tumbukan elektron, ion, dan pertukaran muatan; profil deposisi daya dan efek shine-through pada densitas rendah [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi berkas E_b (MeV); panjang rata-rata bebas ionisasi λ_ion (m); fraksi shine-through f_st = exp(-∫ n σ_eff dl).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Intensitas berkas meluruh eksponensial sepanjang lintasan chord: I(s) = I_0 exp(-∫_0^s n_e(l) σ_eff dl). Jaga f_st &lt; 5% agar tidak membakar dinding sisi jauh (beam dump).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada E_b = 1 MeV untuk lintasan 5 m dengan n̄_e = 1,0 × 10²⁰ m⁻³ dan σ_eff ≈ 1,0 × 10⁻²⁰ m², diperoleh n̄_e L σ_eff = 5 sehingga shine-through exp(-5) ≈ 0,67%. Latihan: hitung fraksi shine-through jika densitas awal diturunkan menjadi 0,2 × 10²⁰ m⁻³.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sumber ion cesium atau sistem pompa kriogenik kamar netralisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memasok torsi rotasi toroidal yang penting untuk meredam mode NTM dan RWM (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan berkas 1 MeV ke plasma berdensitas sangat rendah saat startup; energi berkas akan menembus langsung (shine-through) dan merusak pelindung dinding.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakstabilan Toroidal Alfvén Eigenmodes (TAE) akibat partikel alfa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana partikel alfa 3,5 MeV mampu mengeksitasi gelombang geser Alfvén dan terlempar keluar sebelum sempat memanaskan plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat resonansi kecepatan partikel alfa v_α dibanding kecepatan Alfvén v_A = B / √(μ_0 ρ); celah frekuensi (gap) TAE akibat kopling poloidal m dan m+1 dalam torus; risiko kehilangan energi alfa lokal yang memanaskan pelindung dinding pertama [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan Alfvén v_A (m/s); kecepatan awal alfa v_α0 ≈ 1,3 × 10⁷ m/s; rasio v_α0 / v_A; laju pertumbuhan resonansi γ_α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>v_A = B / √(μ_0 n_i m_i). Resonansi kuat terjadi pada v_α ≈ v_A atau v_A/3. Periksa rasio v_α0 / v_A pada parameter D-T reaktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma D-T (m_i = 2,5 u) dengan B = 5,3 T dan n_i = 1,0 × 10²⁰ m⁻³, v_A ≈ 7,3 × 10⁶ m/s; karena v_α0 ≈ 1,3 × 10⁷ m/s &gt; v_A, resonansi TAE aktif terjadi selama perlambatan alfa. Latihan: cek dampak kenaikan densitas menjadi 2,0 × 10²⁰ m⁻³ terhadap rasio v_α0/v_A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan eigenmode Alfvén kontinuum penuh dalam geometri 3-D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perlambatan alfa Bab 1.E dengan kestabilan plasma terbakar Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua partikel alfa yang lahir pasti termalisasi di inti; eksitasi TAE atau riak kumparan TF dapat meredistribusi alfa secara radial hingga merusak dinding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Fisika Pengapungan Inersial (ICF): Hohlraum, Kompresi, dan Penyalaan NIF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme implosi laser penggerak tak langsung (indirect-drive) berbasis sinar-X, instabilitas hidrodinamika Rayleigh-Taylor, serta analisis tembakan rekor 8,6 MJ NIF (7 April 2025).</p>
  <details>
  <summary><h3>A. Penggerak langsung versus tak langsung (hohlraum) dan efisiensi kopling sinar-X</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan deposisi energi laser langsung ke ablator kapsul terhadap konversi menjadi rendaman sinar-X termal di dalam silinder emas/uranium.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme hohlraum (indirect-drive) untuk meratakan simetri iradiasi dengan mengorbankan efisiensi konversi laser-ke-sinar-X (~80–85% menjadi radiasi, hanya ~10–15% diserap kapsul); suhu radiasi T_r ≈ 300 eV; keuntungan direct-drive pada efisiensi energi namun rentan terhadap laser imprinting [S2] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu radiasi hohlraum T_r (eV); fluks Stefan-Boltzmann F = σ T_r⁴ (W/m²); efisiensi kopling kapsul η_cap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>F = σ_SB T_r⁴. Pada T_r = 300 eV (~3,48 × 10⁶ K), intensitas radiasi termal di dalam dinding hohlraum mencapai ~8,3 × 10¹⁸ W/m² yang memanaskan permukaan ablator karbon/berilium secara cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari energi laser 2,08 MJ pada tembakan NIF April 2025 [S2], sekitar ~200–250 kJ terserap ke ablator kapsul dan hanya ~15–20 kJ masuk sebagai energi kinetik implosi ke bahan bakar D-T. Latihan: hitung kehilangan energi pada tiap tahap rantai konversi laser → sinar-X → kapsul → hot spot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penguatan pulsa laser optik non-linier atau kristal frekuensi-tiga KDP secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pemetaan rezim ICF di Bab 3.A dan 3.C ke arsitektur eksperimen nyata NIF.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh 2,08 MJ sinar laser langsung diserap oleh inti bahan bakar D-T; sebagian besar energi hilang sebagai panas dinding hohlraum dan energi ablator yang terlempar keluar.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan ablasi, persamaan roket sferis, dan pembentukan gelombang kejut berurutan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penguapan cepat lapisan luar (ablator) mendorong bahan bakar ke dalam pada kecepatan ~400 km/s sambil menjaga entropi tetap rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Analog persamaan roket Tsiolkovsky pada geometri sferis; kecepatan implosi v_imp ≈ 350–400 km/s; efisiensi hidrodinamika η_hydro (~10%); pembentukan pulsa laser bertingkat (3–4 shock pulses) agar kompresi berlangsung mendekati isentropik (parameter adiabat α_ad rendah) [S2] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan implosi v_imp (km/s); tekanan ablasi P_abl (Mbar); parameter adiabat α_ad = P / P_Fermi; rasio massa tersisa m_f/m_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pendekatan roket, v_imp = v_ex ln(m_0/m_f). Untuk kompresi efisien menuju ρ ~ 1.000 g/cm³, bahan bakar harus dijaga tetap 'dingin' secara relatif (α_ad ≈ 1–2) agar tidak melawan kompresi sebelum stagnasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan v_imp = 400 km/s dan massa bahan bakar terkompresi m_DT = 0,2 mg, energi kinetik implosi E_k = 0,5 m v_imp² = 16 kJ. Latihan: hitung faktor kenaikan tekanan Fermi jika α_ad naik dari 1,5 menjadi 3,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hidrodinamika persamaan keadaan (EOS) terdegenerasi elektron secara statistik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain pulsa laser dengan pencapaian rapat-luas ρR tinggi di Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim satu pulsa persegi tunggal berdaya puncak tinggi sejak awal; hal itu akan memicu kejutan kuat yang memanaskan dini (preheat) bahan bakar sehingga gagal terkompresi padat.</p>
  </details>
  <details>
  <summary><h3>C. Instabilitas hidrodinamika Rayleigh-Taylor (RTI) dan Richtmyer-Meshkov (RMI)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa ketidakteraturan permukaan kapsul dalam skala sub-mikron dapat merusak simetri implosi dan memicu pencampuran (mix) fatal.</p>
  <h4>Poin bahasan</h4>
  <p>Fase akselerasi RTI di permukaan luar ablator (fluida ringan mendorong fluida berat) dan fase deselerasi RTI di permukaan hot spot saat stagnasi; redaman ablasi (ablative stabilization) yang membatasi pertumbuhan mode panjang gelombang pendek; efek pencampuran atom ablator ber-Z tinggi ke hot spot [S2] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju pertumbuhan linier γ_RT = √(A g k) - β_abl k v_abl; bilangan Atwood A = (ρ_2 - ρ_1)/(ρ_2 + ρ_1); percepatan implosi g (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bilangan Atwood A di antarmuka ablator-bahan bakar; pada A ≈ 0,5 dan g ≈ 10¹⁴ m/s², gangguan kecil ber-λ = 20 μm tumbuh beberapa e-foldings hanya dalam ratusan pikodetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = 0,5, g = 10¹⁴ m/s², dan λ = 20 μm (k = 3,14 × 10⁵ m⁻¹), laju pertumbuhan klasik √(Agk) ≈ 1,25 × 10¹⁰ s⁻¹ (waktu e-folding ≈ 80 ps); peningkatan kualitas kapsul diamond/HDC menekan benih awal gangguan sehingga yield NIF melonjak dari 5,2 MJ (Feb 2024) ke 8,6 MJ (April 2025) [S2]. Latihan: jelaskan mengapa peningkatan simetri laser mengurangi laju mix karbon ke inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi hidrodinamika radiasi 3-D (HYDRA/LASNEX).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisika mengapa kemurnian target dan simetri berkas menjadi penentu utama keberhasilan penyalaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira instabilitas plasma hanya ada di tokamak/MHD; pada ICF instabilitas fluida klasik RTI/RMI justru merupakan penghalang utama pencapaian gain tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Penyalaan hot spot pusat, self-heating alfa, dan analisis rekor NIF 8,6 MJ (2025)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kondisi stagnasi pusat kapsul serta menafsirkan secara kritis tonggak sejarah penyalaan NIF dari 3,15 MJ (2022) hingga 8,6 MJ (2025).</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur central hot-spot ignition: inti panas berdensitas sedang (~50–100 g/cm³, T ~ 5–10 keV, R ~ 30–50 μm) dikelilingi cangkang D-T dingin sangat padat (~1.000 g/cm³); syarat pemanasan alfa melampaui rugi konduksi elektron dan bremsstrahlung; data rekor 7 April 2025: 8,6 MJ keluaran, 2,08 MJ laser, puncak 456 TW, target gain 4,13 (melampaui 5,2 MJ Feb 2024) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi keluaran E_fus (MJ); energi laser ke target E_laser (MJ); target gain G = E_fus / E_laser; daya puncak P_peak (TW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung target gain: G = 8,6 MJ / 2,08 MJ ≈ 4,13 [S2]. Perhatikan rasio energi fusi terhadap energi kinetik implosi (~16–20 kJ) yang jauh melampaui 400× di dalam hot spot (regime burning plasma).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Juni 2025, eksperimen lanjutan THOR berhasil mempertahankan penyalaan (2,4 MJ) meski jendela sinar-X dimodifikasi untuk diagnostik [S2]. Latihan: hitung massa bahan bakar D-T yang benar-benar berfusi untuk menghasilkan 8,6 MJ (petunjuk: ~337 MJ/mg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aplikasi ketahanan nuklir pertahanan maupun detail perawatan 192 Integrated Optics Modules (IOMs) di luar konteks batasan eksperimental [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi studi kasus empiris tertinggi ICF sebelum dibandingkan dengan MCF pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan target gain 4,13 berarti NIF menghasilkan listrik bersih; energi listrik masukan ke bank kapasitor laser masih dalam orde ~300–400 MJ per tembakan.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif penyalaan cepat (fast ignition) dan kendala reaktor ICF berulang (10 Hz)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep pemisahan tahap kompresi dan penyalaan serta hambatan fisika-material menuju pembangkit listrik inersial.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep fast ignition memakai laser picosecond/petawatt untuk memanaskan tepi cangkang terkompresi melalui elektron/proton cepat; tantangan efisiensi konversi laser-ke-elektron dan divergensi berkas; kendala pembersihan kamar target, injeksi kapsul kriogenik pada 10 Hz, dan umur optik akhir [S2] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi pulsa pemicu (kJ); durasi pulsa τ_p (ps); frekuensi tembakan pembangkit f_rep (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan keluaran per tembakan 100 MJ dan target listrik bersih ~300 MW_e (η_th ≈ 0,35), daya termal ~900 MW memerlukan laju tembakan ~9–10 Hz dan biaya fabrikasi target jauh di bawah nilai listrik per kapsul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 10 Hz dan ~0,3 MJ/kapsul terkompresi, setiap detik kamar target harus menyerap semburan neutron 14,1 MeV dan sinar-X tanpa merusak cermin final atau meninggalkan uap logam penghambat berkas berikutnya. Latihan: identifikasi tiga parameter optik/target yang berubah antara single-shot NIF dan reaktor 10 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ekonomi pabrik fabrikasi target kriogenik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup segmen ICF dan menyiapkan perbandingan prospek 2050 pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kendala tunggal menuju pembangkit ICF tinggal menaikkan G dari 4 menjadi 100; laju tembakan 10 Hz, efisiensi laser dinding-ke-cahaya, dan pembersihan kamar sama-sama krusial.</p>
  </details>
  <details>
  <summary><h3>F. Ketidaksimetrian implosi, efek tangkai pengisi (fill tube), dan optimasi target berlian HDC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana detail rekayasa mikro-target menentukan keberhasilan lonjakan yield NIF dari 3,15 MJ menuju 8,6 MJ.</p>
  <h4>Poin bahasan</h4>
  <p>Peran tangkai pengisi kaca mikroskopis (berdiameter beberapa mikron) dan selaput penopang (tent) sebagai benih gangguan Rayleigh-Taylor; transisi dari ablator plastik (CH) ke high-density carbon (HDC/diamond) untuk mempercepat implosi; pengurangan cacat mikroskopis (void) pada target tembakan April 2025 [S2] [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter fill tube (μm); densitas ablator HDC (g/cm³); amplitudo asimetri Legendre P2 dan P4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bentuk hot spot melalui citra emisi sinar-X pada mode harmonik Legendre (P2 = lonjong/pipih, P4 = persegi). Keseimbangan radiasi hohlraum disetel melalui transfer energi antar-berkas (cross-beam energy transfer) agar |P2/P0| &lt; beberapa persen [S2] [S8].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peningkatan kualitas permukaan target HDC bersama penyetelan laser berkas dalam disebut LLNL sebagai faktor kunci lonjakan yield 5,2 MJ (Feb 2024) menjadi 8,6 MJ (April 2025) [S2]. Latihan: jelaskan mengapa ablator berdensitas lebih tinggi (HDC ~3,5 g/cm³) memungkinkan pulsa laser lebih singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur deposisi kimia uap berlian sintetis skala industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mendalami faktor rekayasa mikro di balik instabilitas Bab 10.C dan rekor NIF Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peningkatan yield hanya berasal dari menaikkan energi laser semata; ketidakteraturan target sub-mikron mampu menggagalkan penyalaan bahkan pada energi laser maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fisika Plasma Terbakar (Burning Plasma) dan Dinamika Pemanasan Diri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas rezim fisika baru tempat pemanasan internal oleh partikel alfa mendominasi pemanasan eksternal (Q ≥ 5), yang menjadi misi ilmiah inti ITER dan telah dicapai secara singkat pada ICF NIF.</p>
  <details>
  <summary><h3>A. Definisi ambang plasma terbakar (Q = 5) dan kopling non-linier profil suhu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara fraksi daya pemanasan diri f_self dan faktor penguatan Q untuk mendefinisikan transisi ke rezim burning plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan fraksi energi alfa f_α = 0,20, daya alfa P_α = 0,20 Q P_ext; syarat P_α &gt; P_ext setara dengan Q &gt; 5 (ambang burning plasma); munculnya umpan balik non-linier kuat antara suhu inti, laju fusi, dan profil tekanan [S1] [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi pemanasan diri f_self = P_α / (P_α + P_ext); gain plasma Q = P_fus / P_ext.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f_self = (0,20 Q) / (1 + 0,20 Q). Untuk Q = 5, f_self = 0,50 (50% pemanasan dari alfa); untuk Q = 10 (target ITER [S1]), f_self = 0,67 (67% dari alfa); untuk Q → ∞ (ignition), f_self → 1,0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Q = 0,67 (rekor daya JET 1997 [S1]), f_self hanya ≈ 0,12 (12% pemanasan berasal dari alfa), sehingga plasma masih sangat dikendalikan pemanas eksternal. Latihan: hitung Q yang dibutuhkan agar 80% pemanasan berasal dari reaksi fusi sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skenario bahan bakar non-DT dengan nilai f_α berbeda di luar rujukan ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1.E (perlambatan alfa) dan Bab 2.D (definisi Q) ke dalam rezim operasi ITER [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira plasma pada Q = 2 sudah dikategorikan burning plasma; pada Q = 2 pemanasan eksternal masih menyumbang lebih dari 71% total pemanasan plasma.</p>
  </details>
  <details>
  <summary><h3>B. Stabilitas termal, pelarian suhu (thermal runaway), dan pengendalian titik kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kestabilan keseimbangan daya dW/dt = 0 terhadap fluktuasi suhu kecil di cabang suhu rendah vs cabang suhu tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Linearisasi neraca daya δ(dW/dt)/dT = dP_α/dT - dP_loss/dT - dP_rad/dT; kondisi tak stabil pada lereng bawah kurva reaktivitas (sekitar 8–15 keV) vs stabil alami pada suhu lebih tinggi (&gt; 20 keV); peranan degradasi τ_E ∝ P^(-0,69) dalam menahan runaway secara alami [S1] [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju pertumbuhan termal γ_th (s⁻¹); eksponen suhu reaktivitas α_sv = d ln⟨σv⟩ / d ln T; titik kerja tunak T_0 (keV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika P_α ∝ T^(α_sv) dan P_loss ∝ T/τ_E(T), plasma stabil secara termal bila d ln(P_α)/d ln T &lt; d ln(P_loss)/d ln T. Untuk degradasi IPB98 (τ_E ∝ P^(-0,69)), P_loss efektif tumbuh lebih tajam sehingga memperluas jendela stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 10 keV, α_sv ≈ 2,8 sehingga tanpa degradasi transport atau kontrol eksternal, kenaikan suhu 1% mendorong P_α naik 2,8% dan memicu runaway menuju batas β. Latihan: uji tanda kestabilan pada T = 30 keV di mana α_sv &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang algoritma pengontrol umpan balik bahan bakar/injeksi impuritas secara digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas Troyon (Bab 8.D) dengan skenario operasi Q = 10 ITER.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma terbakar akan otomatis meledak seperti bom bila suhu naik sedikit; keterbatasan bahan bakar sesaat, radiasi, dan batas β membatasi energi dalam plasma ke orde ratusan MJ.</p>
  </details>
  <details>
  <summary><h3>C. Pembuangan abu helium (helium ash exhaust) dan rasio τ*_He / τ_E</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung syarat pemompaan divertor agar akumulasi abu helium tidak memadamkan reaksi fusi dalam operasi pulsa panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi waktu pengapungan efektif helium τ*_He = τ_p,He / (1 - R_eff) yang melibatkan koefisien daur ulang dinding R_eff; batas kritis ρ_He = τ*_He / τ_E ≲ 10–15 untuk mempertahankan pembakaran D-T tunak; perbandingan transport inti vs efisiensi pompa kriogenik divertor [S1] [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pengapungan efektif helium τ*_He (s); rasio ρ_He = τ*_He / τ_E; koefisien daur ulang R_eff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam keseimbangan tunak, laju produksi abu (1/4) n_DT² ⟨σv⟩ = n_He / τ*_He. Kombinasi dengan syarat daya menghasilkan batas atas ρ_He &lt; 10–15 agar fraksi f_He tetap di bawah ~10%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika τ_E = 3,5 s dan daur ulang dinding menyebabkan ρ_He = 12, maka τ*_He ≈ 42 s; jika efisiensi pompa divertor buruk sehingga R_eff → 0,98, τ*_He melonjak dan memadamkan pembakaran dalam hitungan puluhan detik. Latihan: evaluasi penurunan P_fus ketika f_He naik dari 5% ke 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanik pompa kriogenik arang aktif di bawah kaset divertor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tautan langsung antara Bab 2.E (pengenceran bahan bakar) dan fisika divertor Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien daur ulang dinding R_eff dan mengira helium otomatis terbuang sekali menyentuh dinding divertor.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh pemanasan alfa terhadap mikroturbulensi dan rotasi intrinsik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah bagaimana profil suhu yang didominasi pemanasan elektron oleh partikel alfa memengaruhi mode turbulensi dan stabilitas pedestal.</p>
  <h4>Poin bahasan</h4>
  <p>Dominasi pemanasan elektron oleh alfa 3,5 MeV (Bab 1.E) sehingga rasio T_e/T_i cenderung naik; sensitivitas mode ITG dan TEM terhadap T_e/T_i; rendahnya injeksi torsi eksternal pada ITER dibanding mesin kecil yang berdampak pada kecepatan rotasi toroidal dan geseran E × B [S1] [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio suhu T_e / T_i; frekuensi rotasi toroidal ω_φ (rad/s); momen inersia efektif plasma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa efek kenaikan T_e/T_i pada ambang kritis R/L_Ti; pada pemanasan alfa murni tanpa NBI energi tinggi yang kuat, rasio torsi/daya (torque-to-power ratio) sangat kecil sehingga plasma bergantung pada rotasi intrinsik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ITER, NBI 1 MeV hanya menyumbang sedikit torsi dibanding pulsa NBI 100 keV di tokamak generasi lalu, sehingga penekanan turbulensi bergantung pada arus zonal dan geseran profil pedestal alami. Latihan: jelaskan potensi risiko penguncian mode tearing (mode locking) saat rotasi toroidal rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi multi-skala gyrokinetik kopel ITG-ETG penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7.C (geseran E × B) dan Bab 9.E (TAE) pada kondisi reaktor nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin langsung kinerja H-mode dari tokamak berpenggerak torsi NBI tinggi ke ITER tanpa memperhitungkan rendahnya rotasi eksternal dan dominasi pemanasan elektron oleh alfa.</p>
  </details>
  <details>
  <summary><h3>E. Dinamika pembakaran terlokalisasi dan perambatan gelombang nyala (burn wave) ICF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan burning plasma homogen kuasi-tunak MCF terhadap gelombang nyala termonuklir yang merambat supersonik/subsonik di cangkang ICF.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi bootstrap heating di hot spot pusat ICF; syarat α-stopping range λ_α &lt; R_hs agar energi alfa terdeposit lokal; perambatan gelombang nyala ke lapisan bahan bakar dingin di sekitarnya melalui alfa, elektron konduktif, dan foton sebelum kapsul meledak buyar [S1] [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak berhenti partikel alfa ρλ_α (g/cm²); laju perambatan burn wave v_bw (m/s); kecepatan suara panas c_s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada T_hs ≈ 10 keV, ρλ_α ≈ 0,3 g/cm². Jika ρR_hs ≥ 0,3 g/cm², gelombang nyala menyebar keluar membakar cangkang dingin hingga tercapai fraksi burn-up f_b ≈ ρR / (ρR + 6 g/cm²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan total massa D-T 0,22 mg dan yield 8,6 MJ pada tembakan NIF April 2025 [S2] (energi penuh ~337 MJ/mg), fraksi burn-up rata-rata ≈ 8,6 / (0,22 × 337) ≈ 0,116 (11,6%), konsisten dengan nilai efektif ρR ≈ 0,8 g/cm² dari rumus f_b = ρR / (ρR + 6). Latihan: bandingkan skala waktu burn wave ICF (~tens ps) terhadap durasi pembakaran target ITER (~400 s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model radiasi opacity multi-grup penuh di dalam cangkang padat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan rezim burning plasma MCF vs ICF dari Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kapsul D-T menyala serentak pada suhu yang sama; hanya inti hot spot kecil (~1–5% massa) yang dipanaskan ke suhu penyalaan oleh implosi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Fisika Siklus Bahan Bakar D-T, Pembiakan Tritium, dan Aspek Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan keterbatasan pasokan tritium alami, reaksi pembiakan litium-neutron sebagai syarat mutlak kemandirian bahan bakar, serta sifat keselamatan pasif fusi (tanpa reaksi berantai nuklir).</p>
  <details>
  <summary><h3>A. Kelangkaan tritium alami, peluruhan radioaktif, dan kebutuhan inventaris awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju konsumsi tritium pembangkit fusi berdaya gigawatt dan membuktikan mengapa pasokan tritium global saat ini tidak mencukupi.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu paruh peluruhan beta tritium T_1/2 = 12,32 tahun (konstanta peluruhan ~5,47%/tahun); konsumsi sekitar 55,8 kg tritium per tahun untuk pembangkit termal 1 GW pada faktor kapasitas 100%; stok komersial dunia dari reaktor CANDU yang terbatas (~20–30 kg) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu paruh T_1/2 (tahun); laju konsumsi ṁ_T (kg/tahun); inventaris situs (kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari E = 17,6 MeV per atom tritium terbakar (m_T ≈ 3,016 u), hitung massa per GJ: m_T / Q ≈ 1,78 × 10⁻⁶ kg/GJ ≈ 56 kg per GW_th·tahun. Verifikasi kebutuhan Tritium Breeding Ratio (TBR) &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembangkit fusi komersial 2,5 GW_th dengan faktor kapasitas 80% membakar ~112 kg tritium/tahun — melampaui seluruh cadangan sipil dunia beberapa kali lipat sehingga pembiakan mandiri mutlak wajib [S1]. Latihan: hitung fraksi massa tritium yang hilang karena peluruhan alami jika disimpan selama 5 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasar perdagangan isotop nuklir atau protokol pengamanan proliferasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif misi pengujian Test Blanket Module (TBM) di ITER [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tritium dapat ditambang langsung seperti deuterium dari air laut; deuterium melimpah (~0,015% hidrogen laut), sedangkan tritium nyaris tidak ada di alam.</p>
  </details>
  <details>
  <summary><h3>B. Reaksi pembiakan litium (⁶Li dan ⁷Li) serta konsep Tritium Breeding Ratio (TBR)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dua reaksi inti litium dengan neutron 14,1 MeV serta peran pengganda neutron (berilium/timbal) untuk mencapai TBR &gt; 1,05–1,15.</p>
  <h4>Poin bahasan</h4>
  <p>Reaksi eksotermik ⁶Li + n → ⁴He + T + 4,78 MeV (efektif pada neutron termal) dan reaksi endotermik ⁷Li + n → ⁴He + T + n' - 2,47 MeV (memerlukan neutron cepat); perlunya neutron multiplier (Be atau Pb) karena kebocoran geometri dan bukaan diagnostik; target TBR bersih &gt; 1,05–1,15 [S1] [S5] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tritium Breeding Ratio TBR = N_T,dihasilkan / N_T,dikonsumsi; fraksi cakupan selimut (coverage fraction); pengayaan ⁶Li (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>TBR_net = TBR_lokal × f_coverage - f_loss. Karena lubang antena RF, divertor, dan jendela diagnostik memakan 15–25% luas dinding, selimut pembiak harus didesain memiliki TBR lokal ≳ 1,3–1,4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: reaksi ⁶Li(n,α)T juga menambah energi panas berguna sebesar 4,78 MeV per reaksi (~27% tambahan di atas 17,6 MeV D-T), sehingga total energi termal per reaksi efektif mendekati ~22,4 MeV. Latihan: hitung pengurangan energi jika fraksi cakupan selimut turun dari 0,85 ke 0,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kimia ekstraksi tritium dari paduan PbLi cair atau keramik litium silikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan ilmiah bagi integrasi Test Blanket Module di ITER [S1] dan desain DEMO.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira TBR = 1,00 sudah cukup untuk swasembada bahan bakar; rugi peluruhan 12,32 tahun, retensi dinding, dan jendela pemrosesan siklus menuntut TBR minimum ~1,05–1,15.</p>
  </details>
  <details>
  <summary><h3>C. Retensi bahan bakar di dinding pertama dan pembelajaran dari dekomisioning JET</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme terperangkapnya tritium di dalam material pelindung plasma serta perbandingan dinding karbon vs berilium-tungsten.</p>
  <h4>Poin bahasan</h4>
  <p>Co-deposition tritium bersama karbon tererosi vs implantasi dan difusi di logam Be/W; perbandingan laju retensi dinding logam penuh (ITER-like wall) di JET yang turun orde besaran dibanding dinding karbon; teknik pengukuran gas-balance, analisis post-mortem, dan laser-induced desorption spectroscopy [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju retensi bahan bakar f_ret (%); inventaris tritium dalam bejana I_T (g atau kg); fluks implantasi ion (m⁻² s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas keselamatan lisensi inventaris tritium bergerak (mobilizable tritium) di dalam bejana vakum (mis. skala ratusan gram hingga ~1 kg di ITER) membatasi durasi kampanye sebelum pembersihan/baking dinding wajib dilakukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil akhir kampanye JET [S5] membuktikan retensi tritium jauh lebih rendah pada kombinasi dinding Be/W dibanding CFC karbon, tetapi tetap menuntut strategi detritiasi terjadwal. Latihan: bandingkan dampak batas retensi terhadap frekuensi shutdown pemeliharaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kimia dekontaminasi limbah radioaktif berlevel rendah-menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data final JET (Vianello et al. 2026 [S5]) dengan pemilihan material Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh bahan bakar yang tidak terbakar langsung terpompa bersih kembali ke sistem injeksi; sebagian besar dapat terikat di lapisan endapan dinding bila material tidak tepat.</p>
  </details>
  <details>
  <summary><h3>D. Sifat keselamatan inheren fusi dibanding fisi nuklir</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara objektif profil risiko radiologis dan termal reaktor fusi dari reaktor fisi tanpa mengklaim fusi 'nol radioaktivitas'.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiadaan reaksi berantai kritis (tidak ada meltdown inti karena massa bahan bakar di bejana &lt; 1 g); ketiadaan produk fisi berumur panjang (plutonium, sesium, stronsium); keberadaan risiko nyata berupa aktivasi neutron struktur baja (14,1 MeV) dan toksisitas radiologis tritium yang wajib ditangani dengan containment ganda [S1] [S5] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa bahan bakar aktif di ruang plasma (g); dosis radiasi aktivasi struktural (Sv/jam); batas kelas limbah berumur pendek-menengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung massa gas D-T di dalam ruang vakum ITER (V ≈ 840 m³, n ≈ 10²⁰ m⁻³): N = nV ≈ 8,4 × 10²² atom; dengan massa rata-rata 2,5 u, total massa bahan bakar hanya ≈ 0,35 gram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: padamnya pengapungan magnetik seketika mematikan reaksi fusi dalam hitungan milidetik (selain risiko disrupsi mekanik dinding). Meski demikian, material baja struktural di sekitar bejana teraktivasi neutron sehingga memerlukan penanganan jarak jauh (remote handling) [S1]. Latihan: bandingkan massa bahan bakar aktif dan umur limbah dominan antara PLTN fisi 1 GW dan reaktor fusi 1 GW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan perizinan badan pengawas nuklir negara tertentu secara hukum rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab klaim populer keliru tentang limbah fusi dan mendukung pembahasan prospek 2050 (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan fusi 'sepenuhnya bersih tanpa limbah radioaktif sedikit pun'; neutron 14,1 MeV mengaktivasi dinding logam menjadi limbah radioaktif yang meluruh dalam skala puluhan hingga ~100 tahun jika memakai baja low-activation (RAFM).</p>
  </details>
  <details>
  <summary><h3>E. Peran diagnostik neutron dan manajemen beban fluks panas/radiasi pada selimut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip fisika pemanfaatan fluks neutron 14,1 MeV sebagai pengukur langsung daya fusi dan beban dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi beban dinding neutron P_nw (MW/m²); kerusakan perpindahan atom (dpa — displacements per atom) akibat neutron cepat; pemanfaatan detektor neutron (kamar fisi, spektrometer, aktivasi foil) untuk kalibrasi daya fusi total real-time [S1] [S5] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban dinding neutron P_nw (MW/m²); dosis kerusakan dpa; penampang reaksi aktivasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada daya fusi 500 MW (400 MW adalah daya neutron), jika luas dinding pertama ITER ≈ 680 m², beban rata-rata dinding neutron P_nw ≈ 400 / 680 ≈ 0,59 MW/m² (di reaktor komersial DEMO ditargetkan 2–3 MW/m²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pembangkit 3 MW/m² berumur 5 tahun penuh, baja struktural mengalami &gt; 100 dpa — melampaui pengalaman banyak baja konvensional dan menuntut fasilitas uji neutron seperti IFMIF-DONES. Latihan: hitung perbandingan beban dinding neutron ITER terhadap target pembangkit listrik komersial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian mekanik tarik-lelah logam setelah iradiasi (dibahas ringkas di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan siklus D-T Bab 12.A–B dengan tantangan material Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberhasilan plasma Q = 10 selama 400 s sudah menyelesaikan masalah ketahanan material pembangkit yang harus beroperasi puluhan ribu jam pada dpa tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fusi Termonuklir di Bintang: Skala Alam dan Mekanisme Rantai Proton-Proton</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan diri pada perbandingan fisika plasma fusi di inti bintang deret utama (keterbatasan penerowongan interaksi lemah, pengapungan gravitasi) sebagai pembanding alam bagi tokamak dan NIF; evolusi bintang rinci dirujuk ke Buku 03 Astrofisika dan stabilitas matahari dirujuk ke Buku 31.</p>
  <details>
  <summary><h3>A. Pengapungan gravitasi dan kesetimbangan hidrostatik inti bintang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana gaya gravitasi menggantikan peran kumparan magnet (tokamak) dan inersia laser (ICF) dalam mengekang plasma bintang selama miliaran tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan kesetimbangan hidrostatik dP/dr = -G M(r) ρ(r) / r²; estimasi tekanan pusat dan suhu inti Matahari dari teorema virial (~1,5 × 10⁷ K ≈ 1,3 keV); densitas inti ρ_c ≈ 1,5 × 10⁵ kg/m³ (n_c ~ 10³² m⁻³) [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta gravitasi G = 6,674 × 10⁻¹¹ N·m²/kg²; rapat massa inti ρ_c (kg/m³); suhu inti T_c (keV atau K); tekanan inti P_c (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi virial orde besaran: k_BT_c ≈ (G M_☉ m_p) / (2 R_☉). Dengan M_☉ = 1,989 × 10³⁰ kg dan R_☉ = 6,96 × 10⁸ m, hitung T_c dalam K dan keV lalu bandingkan terhadap tokamak (15 keV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu inti Matahari ≈ 1,3 keV — lebih dari sepuluh kali lebih dingin dibanding inti ITER (~15 keV), namun tekanan inti Matahari mencapai ~2,5 × 10¹⁶ Pa (~250 miliar atm) karena densitas yang jauh lebih besar. Latihan: hitung perbandingan parameter tekanan inti Matahari vs tokamak (0,5 MPa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Lane-Emden atau struktur interior polytropic bintang (milik Buku 03 Astrofisika).</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan bintang secara tepat pada peta n–T–τ Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap inti Matahari lebih panas daripada reaktor fusi di Bumi; justru reaktor D-T buatan wajib 10× lebih panas daripada inti Matahari karena tidak memiliki tekanan gravitasi ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Rantai proton-proton (pp) dan hambatan interaksi lemah (weak interaction)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa bintang mampu membakar hidrogen secara sangat lambat selama 10 miliar tahun alih-alih meledak seperti bom hidrogen.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah pertama krusial p + p → D + e⁺ + ν_e yang mensyaratkan konversi proton menjadi neutron melalui gaya lemah tepat saat dua proton menerowong penghalang Coulomb; penampang lintang sangat kecil (~10⁻⁴⁷ cm²); implikasi waktu hidup rata-rata satu proton di inti Matahari (~9 miliar tahun) [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju reaksi pp r_pp (m⁻³ s⁻¹); energi total Q_eff ≈ 26,73 MeV per 4 proton (dikurangi energi neutrino ~2%); rapat daya rata-rata ε_☉ (W/m³).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rapat daya fusi inti Matahari: dengan volume Matahari V_☉ = 1,412 × 10²⁷ m³, rapat daya rata-rata zona inti r ≤ 0,25 R_☉ (V_core ≈ 0,0156 V_☉ ≈ 2,20 × 10²⁵ m³) adalah L_☉ / V_core ≈ 17,4 W/m³ (≈ 16,9 W/m³ bila memakai 0,016 V_☉), sedangkan rapat daya puncak tepat di pusat inti mencapai ~276 W/m³ (rata-rata seluruh volume Matahari ≈ 0,27 W/m³). Bandingkan angka ini dengan rapat daya tokamak (~1–5 MW/m³).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: secara mengejutkan, per meter kubik inti Matahari menghasilkan daya lebih kecil daripada tumpukan kompos hangat (rata-rata zona inti ~17 W/m³, puncak tepat di pusat ~276 W/m³), namun karena volumenya raksasa, daya totalnya mencapai 3,83 × 10²⁶ W. Latihan: hitung rasio rapat daya tokamak D-T (2 MW/m³) terhadap inti Matahari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas cabang pp-II, pp-III, dan spektroskopi neutrino surya secara rinci (rujuk Buku 03 / cabang Fisika Nuklir).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab langsung mengapa manusia tidak dapat meniru reaksi pp murni di Bumi dan terpaksa memilih reaksi gaya kuat D-T.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Matahari menghasilkan daya raksasa karena intensitas fusi per meter kubiknya sangat tinggi; sebenarnya kehebatannya berasal dari volume besar dan kekekalan pengapungan gravitasi.</p>
  </details>
  <details>
  <summary><h3>C. Siklus CNO sebagai jalur alternatif bintang bermassa lebih besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sensitivitas suhu ekstrem siklus katalitik CNO (karbon-nitrogen-oksigen) terhadap rantai pp.</p>
  <h4>Poin bahasan</h4>
  <p>Peran inti C, N, O sebagai katalis pembakaran 4 proton menjadi helium-4; penghalang Coulomb yang jauh lebih tinggi karena Z = 6–8; eksponen suhu ekstrem ε_CNO ∝ T^16–20 vs ε_pp ∝ T^4; dominasi CNO pada bintang di atas ~1,3 M_☉ [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksponen ketergantungan suhu ν = d ln ε / d ln T; massa bintang dalam satuan M_☉.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu inti ~15 × 10⁶ K (Matahari), pp menyumbang &gt;98% daya. Jika suhu inti naik menjadi ~20 × 10⁶ K, (20/15)^17 ≈ 133× menaikkan laju CNO hingga melampaui pp secara dramatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena ketergantungan T^17 yang curam, energi bintang bermassa besar terkonsentrasi di pusat hingga memicu gradien suhu super-adiabatik dan inti konvektif. Latihan: hitung rasio ε_CNO/ε_pp ketika T naik 15%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nucleosynthesis pasca-deret utama (triple-alpha helium burning).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman variasi energi reaksi fusi bintang sebagai pembanding reaksi D-T/D-D di Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira siklus CNO mengonsumsi karbon hingga habis; C, N, dan O hanya bertindak sebagai katalis yang kembali terbentuk di akhir siklus.</p>
  </details>
  <details>
  <summary><h3>D. Peran transpor radiatif, konveksi, dan waktu pengapungan energi foton di Matahari</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan mekanisme keluarnya energi panas dari inti ke permukaan bintang (random walk foton) terhadap transport turbulen di tokamak.</p>
  <h4>Poin bahasan</h4>
  <p>Perjalanan acak (random walk) foton gamma dari inti menuju batas zona konveksi akibat hamburan Thomson/opasitas Kramer; waktu tempuh energi τ_E,☉ ~ 10⁴–10⁵ tahun (skala difusi foton) hingga jutaan tahun (skala Kelvin-Helmholtz); keterbatasan model termal statis [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang rata-rata bebas foton l_mfp (m); waktu difusi t_diff ≈ R² / (c · l_mfp) (tahun); opasitas κ (m²/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan R_☉ ≈ 7 × 10⁸ m dan l_mfp rata-rata ~1 mm di interior padat, jumlah langkah acak N ≈ (R/l_mfp)² ≈ 5 × 10²³ sehingga jarak tempuh total / c menghasilkan skala waktu puluhan hingga ratusan ribu tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika reaksi fusi di inti Matahari berhenti detik ini, radiasi permukaannya tidak akan meredup seketika melainkan tetap terang selama ribuan hingga jutaan tahun pada skala Kelvin-Helmholtz. Latihan: bandingkan mekanisme transport utama di tokamak (turbulensi ITG/TEM) vs bintang (difusi radiatif/konveksi).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan stabilitas matahari makroskopis diserahkan ke Buku 31 (Studi Kasus Plasma: Mengapa Matahari Stabil).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep waktu pengapungan energi τ_E (Bab 2.A) dengan skala astronomis bintang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu tempuh neutrino (~2,3 detik keluar Matahari) dengan waktu tempuh energi foton yang memakan puluhan ribu tahun.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis skala: mengapa reaktor Bumi tidak dapat meniru persis kondisi bintang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun perbandingan lintas-skala terpadu (parameter n, T, τ, P_fus/V, mekanisme gaya) antara tokamak, stellarator, ICF, dan inti bintang.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks terpadu: pengapungan (magnetik vs inersial vs gravitasi), reaksi dominan (D-T gaya kuat vs pp gaya lemah), suhu (15 keV vs 1,3 keV), waktu pengapungan (detik vs sub-ns vs miliar tahun), dan rapat daya (MW/m³ vs ratusan W/m³) [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel parameter komparatif n, T, τ, nTτ, P_fus/V, dan mekanisme reaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa meski semua mengikuti kriteria dasar P_fus ≥ P_loss, optimasi di Bumi memaksimalkan P_fus/V menggunakan D-T pada T ≈ 15 keV karena kita tidak memiliki volume seukuran planet atau bintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: triple product inti Matahari n_c T_c τ_KH ≈ 10³² × 1,3 × 10¹⁴ ≈ 10⁴⁶ m⁻³ keV s — 25 orde besaran di atas D-T bumi, tetapi itu murni akibat τ yang sangat lama dari reaksi gaya lemah. Latihan: jelaskan mengapa jargon populer 'membawa matahari ke Bumi' hanya tepat secara metaforis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang uraian rinci cabang evolusi bintang raksasa merah atau supernova.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan puncak antara judul buku 'Dari Tokamak ke Bintang' dengan bab aplikasi rekayasa (Bab 14–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim reaktor D-T memiliki parameter yang 'lebih mudah' daripada Matahari semata karena suhu tercapai lebih tinggi; pada realitasnya bintang memiliki stabilitas gravitasi tanpa risiko disrupsi dinding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Diagnostik Plasma Fusi: Mengukur Suhu, Densitas, dan Medan Magnet Tanpa Kontak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana fisikawan mengukur plasma bersuhu 150 juta °C secara presisi tinggi tanpa memasukkan probe material yang akan langsung menguap.</p>
  <details>
  <summary><h3>A. Diagnostik magnetik (loop fluks, probe Mirnov) dan rekonstruksi keseimbangan EFIT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara mengukur arus plasma I_p, energi tersimpan, posisi sumbu magnetik, dan osilasi MHD secara waktu nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum induksi Faraday pada kumparan Rogowski (arus total), loop diamagnetik (energi termal W_⊥), dan probe Mirnov frekuensi tinggi (deteksi mode m/n tearing dan TAE); inversi data eksternal untuk menyelesaikan persamaan Grad-Shafranov (kode EFIT) [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan induksi V = -dΦ/dt (V); posisi sumbu R_mag (m); rekonstruksi fluks ψ(R,Z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Melalui hukum Ampère integral pada kumparan Rogowski: I_p = (1/μ_0) ∮ B · dl. Untuk deteksi fase mode MHD, beda fasa antara dua probe Mirnov bersudut toroidal Δφ mengungkap angka mode n = Δθ_fasa / Δφ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: susunan probe Mirnov di dinding JET dan ITER mampu mengidentifikasi lahirnya benih pulau NTM 2/1 beberapa milidetik sebelum mode mengunci rotasi sehingga memicu ECCD mitigasi tepat waktu. Latihan: tentukan angka mode toroidal n jika dua probe terpisah 45° mencatat beda fasa 90°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur elektronika ADC/FPGA pencacahan data.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi empiris keseimbangan Bab 4.C dan peringatan dini disrupsi Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap diagnostik magnetik mampu mengukur langsung suhu ion atau elektron inti; sensor ini mengukur tekanan global dan geometri medan.</p>
  </details>
  <details>
  <summary><h3>B. Hamburan Thomson (Thomson Scattering) untuk profil T_e(r) dan n_e(r)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip hamburan elastis cahaya laser oleh elektron bebas untuk memperoleh profil radial suhu dan densitas elektron resolusi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pelebaran Doppler spektrum cahaya terhambur yang berbanding lurus dengan √T_e; intensitas total cahaya terhambur yang sebanding dengan n_e; sistem laser Nd:YAG berpulsa cepat (puluhan Hz) sepanjang lintasan vertikal atau radial; tantangan pantulan liar (stray light) dan radiasi neutron pada jendela optik [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang Thomson σ_T = 6,65 × 10⁻²⁹ m²; pergeseran panjang gelombang Δλ/λ_0 ≈ √(2k_BT_e / m_ec²) sin(θ/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk hamburan tegak lurus (θ = 90°) dengan λ_0 = 1.064 nm dan T_e = 10 keV, hitung pelebaran termal dengan k_B T_e = 10 keV dan m_e c² = 511 keV, √(2 × 10 / 511) ≈ 0,198 sehingga setengah-lebar Doppler 1/e adalah Δλ ≈ 1.064 × 0,198 × 0,707 ≈ 149 nm (sangat lebar dan mudah dipisahkan filter polikromator).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T_e = 5 keV (pedestal tepi H-mode), θ = 90°, dan λ_0 = 1.064 nm, pelebaran setengah-lebar 1/e menjadi Δλ ≈ 1.064 × √(10/511) × 0,707 ≈ 105 nm (vs ~149 nm pada inti 10 keV). Latihan: hitung rasio sinyal hamburan terhadap radiasi bremsstrahlung latar saat densitas meningkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain laser pulsa daya tinggi atau pelapisan jendela safir tahan radiasi secara mekanik.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber data primer bagi validasi profil H-mode (Bab 5.C) dan transport turbulen (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hamburan Thomson bekerja pada elektron terikat di atom netral; pada plasma panas penuh seluruh elektron bebas menghasilkan hamburan non-koheren.</p>
  </details>
  <details>
  <summary><h3>C. Interferometri, reflektometri gelombang mikro, dan pengukuran profil densitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua metode gelombang elektromagnetik untuk melacak kerapatan elektron terintegrasi garis maupun profil lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran fasa interferometer laser inframerah/far-infrared Δφ ∝ ∫ n_e dl untuk mengendalikan umpan balik pemasukan bahan bakar; prinsip pantulan reflektometri pada lapisan cut-off ω = ω_pe untuk melacak tepi plasma dan turbulensi radial [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran fasa Δφ (rad); frekuensi cutoff f_pe (GHz); densitas terintegrasi garis (m⁻²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δφ ≈ (e² λ / (4π ε_0 m_e c²)) ∫ n_e(l) dl. Untuk memetakan profil densitas, reflektometri menyapu frekuensi f dari puluhan hingga ratusan GHz dan mengukur waktu tunda pantulan (time-of-flight).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk interferometer CO₂ (λ = 10,6 μm) melintasi jalur L = 4 m pada n̄_e = 1,0 × 10²⁰ m⁻³, pergeseran fasa Δφ = (2,82 × 10⁻¹⁵) × (1,06 × 10⁻⁵) × (4 × 10²⁰) ≈ 12,0 rad (≈ 1,9 fringe penuh). Latihan: hitung f_pe maksimum yang diperlukan reflektometri untuk menembus inti 1,0 × 10²⁰ m⁻³.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci inversi Abel numerik untuk mengubah integral chord menjadi profil radial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sensor utama penjagaan batas Greenwald (Bab 8.B) dan pemantauan lebar SOL.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fenomena 'fringe jump' saat disrupsi atau injeksi pelet cepat yang membuat interferometri kehilangan hitungan fasa jika tidak dikoreksi.</p>
  </details>
  <details>
  <summary><h3>D. Spektroskopi pertukaran muatan (CXRS) untuk T_i(r), rotasi toroidal, dan impuritas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara mengukur suhu ion dan kecepatan rotasi inti plasma menggunakan berkas netral sebagai probe cahaya tidak langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme Charge eXchange Recombination Spectroscopy: atom netral injeksi NBI menyumbangkan elektron ke ion impuritas terionisasi penuh (mis. C⁶⁺ atau He²⁺) yang kemudian memancarkan garis spektrum tampak saat meluruh; lebar Doppler memberi T_i, pergeseran Doppler memberi v_φ, dan intensitas memberi konsentrasi abu helium [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang garis emisi Δλ_D (nm); suhu ion T_i (keV); kecepatan rotasi toroidal v_φ (km/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran sentral Δλ / λ_0 = v_φ / c; lebar setengah maksimum FWHM = λ_0 √(8 ln2 · k_B T_i / (m_imp c²)). Pengukuran pada ion ringan meminimalkan efek Zeeman dan Stark.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk garis emisi C VI (λ_0 = 529,1 nm, A = 12) pada T_i = 10 keV, FWHM = 529,1 × √(8 ln2 × 10 / (12 × 931.500)) ≈ 1,17 nm — terukur jelas oleh spektrometer resolusi tinggi sekaligus melacak rasio abu helium. Latihan: hitung pergeseran panjang gelombang garis He II (468,6 nm) akibat rotasi toroidal v_φ = 300 km/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi koefisien emisi atomik efektif (ADAS).</p>
  <h4>Keterkaitan</h4>
  <p>Sumber data kritis untuk evaluasi pembuangan abu helium (Bab 11.C) dan geseran E × B (Bab 7.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap T_i selalu sama persis dengan T_e di seluruh profil; pada pemanasan ECRH dominan, T_e sering jauh melebihi T_i.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik partikel fusi (neutron, gamma) dan pengukur profil radiasi (bolometer)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan pengukuran langsung laju reaksi fusi dan daya radiasi total untuk menutup persamaan neraca daya plasma secara eksperimental.</p>
  <h4>Poin bahasan</h4>
  <p>Kamera neutron (kolimator multi-chord) untuk memetakan profil sumber fusi; spektrometer gamma untuk mendeteksi partikel alfa cepat dan runaway electron bremsstrahlung; bolometer foil emas untuk mengukur seluruh daya radiasi (P_rad) dari ultraviolet ekstrem hingga sinar-X lunak [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju fluks neutron S_n (n/s); energi radiasi terukur P_rad (MW); rasio radiasi f_rad = P_rad / P_heat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya fusi total P_fus = S_n × Q_DT (dengan Q_DT = 17,58 MeV = 2,82 × 10⁻¹² J). Pastikan bolometer mencakup spektrum luas termasuk radiasi tepi divertor agar neraca P_heat = P_SOL + P_rad tertutup konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kampanye rekor JET 69 MJ [S4], kalibrasi lintas detektor neutron menentukan total ~2,4 × 10¹⁹ reaksi D-T terjadi selama pulsa. Latihan: hitung laju neutron per detik untuk target ITER 500 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain perisai kolimator neutron beton berat di sekitar aula tokamak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai validasi neraca daya (Bab 2.A) serta verifikasi capaian energi JET/ITER (Bab 5.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur P_rad hanya dengan spektrometer cahaya tampak; sebagian besar radiasi plasma panas keluar sebagai sinar-X lunak dan VUV sehingga wajib menggunakan bolometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Interaksi Plasma-Dinding, Fisika Divertor, dan Material Tahan Panas Ekstrem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah zona terkeras di dalam reaktor fusi — antarmuka tempat plasma bersuhu eV–puluhan eV berinteraksi dengan pelat dinding padat tungsten dan berilium di bawah fluks panas ~10 MW/m².</p>
  <details>
  <summary><h3>A. Pembentukan selubung plasma (Debye sheath) dan energi jatuh ion ke dinding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung potensial selubung sheath dan energi kinetik akhir ion saat menumbuk permukaan divertor untuk memprediksi laju sputtering.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme perbedaan mobilitas elektron vs ion membentuk potensial negatif permukaan V_s ≈ -3 k_BT_e / e; syarat kecepatan Bohm c_s saat memasuki sheath; total energi jatuh ion E_impact ≈ 2 T_i + 3 Z T_e [S1] [S3] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial selubung V_s (V); kecepatan suara ion Bohm c_s = √((T_e + γ T_i)/m_i) (m/s); energi tumbukan ion E_impact (eV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk plasma isotermal T_e = T_i = T_d di depan divertor, E_impact ≈ 5 T_d. Agar tidak melampaui ambang sputtering fisik tungsten (~100–200 eV oleh D/T), suhu plasma tepat di depan pelat divertor harus diturunkan ke T_d &lt; 5–10 eV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T_d = 30 eV tanpa pendinginan radiatif, ion D⁺ menumbuk tungsten pada ~150 eV sehingga memicu erosi impuritas berat; menurunkan T_d ke 5 eV memangkas energi jatuh ke ~25 eV (hampir nol sputtering fisik). Latihan: hitung energi jatuh ion impuritas bermuatan ganda (Z=2) pada T_d = 20 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Poisson-Boltzmann selubung plasma dasar secara umum dari Buku 25 dan 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan lebar lapisan buang panas SOL (Bab 7.E) dengan syarat suhu aman pelat divertor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ion datang ke dinding hanya dengan energi termal 3/2 T_i; percepatan jatuh di dalam selubung sheath menyumbang energi tambahan ~3 Z T_e.</p>
  </details>
  <details>
  <summary><h3>B. Mode pelepasan radiatif (divertor detachment) dan penyuntikan gas penyemai (seeding)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan strategi fisika utama untuk mengubah sebagian besar fluks panas terfokus menjadi radiasi isotropik sebelum menyentuh pelat logam.</p>
  <h4>Poin bahasan</h4>
  <p>Injeksi gas penyemai ber-Z sedang (nitrogen, neon, argon) di ruang divertor untuk meradiasikan daya secara merata ke seluruh permukaan dinding; munculnya kondisi detachment di mana gradien tekanan paralel turun, rekombinasi ion-elektron mendominasi, dan suhu turun &lt; 5 eV; keseimbangan agar impuritas tidak merembes ke inti [S1] [S3] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi radiasi divertor f_rad,div; penurunan tekanan paralel; fluks panas puncak q_t (MW/m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban panas tanpa detachment dapat menembus &gt; 30–50 MW/m² pada ITER. Target operasi memerlukan f_rad ≈ 70–85% di SOL/divertor sehingga beban puncak turun di bawah batas desain pendinginan air ~10 MW/m².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen JET dan W7-X (island divertor Bab 6.C), mode detachment penuh atau parsial berhasil menjaga suhu pelat di bawah batas erosi selama pelepasan daya tinggi berdurasi panjang [S3] [S5]. Latihan: bandingkan keunggulan nitrogen vs neon sebagai gas seeding pada suhu tepi divertor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia molekuler hidrogen-amonium akibat injeksi nitrogen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kendala lebar SOL tipis λ_q ~ 1 mm dari Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan terlalu banyak gas seeding tanpa kontrol umpan balik; hal ini mendorong front radiasi menembus X-point menuju inti (MARFE) dan memicu disrupsi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan material pelindung plasma: tungsten, berilium, dan batas termal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan dan risiko fisika tungsten (W), berilium (Be), dan komposit karbon (CFC) sebagai armor dinding pertama dan divertor.</p>
  <h4>Poin bahasan</h4>
  <p>Titik leleh tungsten tertinggi di antara logam (3.422 °C) dan laju sputtering sangat rendah, namun bersifat racun radiasi ekstrem bila masuk inti (fraksi &gt; 10⁻⁴); keunggulan berilium Z rendah (Z=4) sebagai getter oksigen namun titik leleh lebih rendah (1.287 °C) dan beracun secara debu; penghapusan karbon di ITER akibat retensi tritium tinggi [S1] [S3] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik leleh T_m (°C); konduktivitas termal k (W/m·K); fraksi toleransi inti f_W,max; nomor atom Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas fluks panas tunak pada monoblock tungsten berpendingin air tembaga (CuCrZr) ≈ 10 MW/m² (dan transient 20 MW/m²). Bandingkan koefisien ekspansi termal dan risiko retak lelah saat siklus ELM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berdasarkan evaluasi ITER terbaru dan eksperimen dinding penuh JET [S5], divertor memakai monoblock tungsten sementara rencana dinding pertama juga dievaluasi menuju konfigurasi tahan radiasi dan erosi rendah. Latihan: jelaskan mengapa batas toleransi tungsten di inti plasma jauh lebih ketat (~10⁻⁵) dibanding berilium (~10⁻²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci proses metalurgi serbuk sintering atau pengelasan difusi CuCrZr.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konteks fisik hasil retensi bahan bakar JET (Bab 12.C) dan radiasi bremsstrahlung (Bab 2.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tungsten otomatis aman untuk semua zona karena titik lelehnya tinggi; tungsten tetap bisa retak dan membentuk gelembung helium (fuzz) pada fluks tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Kerusakan iradiasi neutron 14 MeV, baja RAFM, dan kebutuhan fasilitas uji material</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis efek jangka panjang neutron cepat terhadap ketahanan mekanik struktur reaktor di belakang pelindung plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangkitan kekosongan kisi (vacancies) dan atom interstisial (dpa) sekaligus produksi gas helium/hidrogen internal melalui reaksi (n,α) dan (n,p) yang memicu pembengkakan (swelling) dan penggetasan; pengembangan Reduced-Activation Ferritic-Martensitic (RAFM) steel seperti EUROFER97; peran fasilitas uji neutron IFMIF-DONES [S1] [S3] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerusakan perpindahan atom (dpa); produksi helium (appm He/dpa); suhu transisi getas-liat DBTT (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pembangkit fusi komersial, struktur selimut harus bertahan puluhan hingga ~100 dpa tanpa kehilangan daktilitas fatal akibat transmutasi helium internal (rasio He/dpa di fusi jauh lebih tinggi dibanding reaktor fisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena tidak ada reaktor fusi tunak saat ini, data iradiasi neutron 14 MeV skala &gt; 50 dpa sangat terbatas dan akan dilengkapi oleh sumber neutron berbasis akselerator deuteron-litium (IFMIF-DONES). Latihan: bandingkan dampak rasio He/dpa antara spektrum neutron fisi (~2 MeV) dan fusi (14,1 MeV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi dinamika molekuler kaskade tumbukan atom secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan beban dinding neutron P_nw pada Bab 12.E menuju tantangan DEMO/2050.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberhasilan uji material di reaktor fisi komersial sudah cukup membuktikan ketahanan struktur pembangkit fusi.</p>
  </details>
  <details>
  <summary><h3>E. Desain alternatif geometri divertor lanjutan (Super-X, Snowflake, dan dinding logam cair)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali inovasi konseptual untuk memperluas area buang panas divertor melampaui kapasitas divertor vertikal konvensional.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep Super-X divertor (ekspansi jari-jari R titik-tumbuk untuk menurunkan fluks panas secara geometris dan memperpanjang L_c); konfigurasi Snowflake (titik-X orde kedua); gagasan dinding logam cair (litium/timah cair) yang dapat beregenerasi otomatis dari erosi dan kejut panas [S1] [S3] [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor ekspansi fluks f_x; jarak jari-jari target R_t / R_X; panjang koneksi paralel L_c (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena q_t ∝ 1 / (R_t f_x), menggeser titik tumbuk ke jari-jari R_t dua kali lebih besar (konsep Super-X) secara otomatis memangkas fluks panas lokal hampir separuh sebelum efek radiatif diperhitungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen MAST-U berhasil mendemonstrasikan penurunan beban panas signifikan dan detachment lebih stabil pada konfigurasi Super-X dibanding divertor konvensional. Latihan: identifikasi satu keuntungan dan satu risiko baru (mis. uap litium/pengaruh disrupsi arus MHD) dari konsep dinding logam cair.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi elektromagnetik kumparan eksternal Super-X secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi potensial jangka panjang jika beban panas pembangkit DEMO melampaui batas tungsten konvensional.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira desain divertor canggih meniadakan kebutuhan gas seeding; pada daya ratusan MW, kombinasi ekspansi geometris dan detachment radiatif tetap dibutuhkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Inovasi Magnet Superkonduktor Suhu Tinggi (HTS) dan Konsep Tokamak Kompak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji dampak terobosan pita superkonduktor suhu tinggi (REBCO) terhadap ukuran, medan magnet, dan strategi waktu pembangunan generasi baru eksperimen fusi kompak.</p>
  <details>
  <summary><h3>A. Perbandingan superkonduktor suhu rendah (LTS: NbTi, Nb₃Sn) terhadap HTS (REBCO)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan batas medan magnet kritis, suhu operasi kriogenik, dan toleransi rapat arus antara teknologi ITER (Nb₃Sn) dan generasi baru (REBCO).</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan NbTi (~8–9 T) dan Nb₃Sn (~12–13 T pada konduktor skala besar di 4,2 K) terhadap sifat getasnya; keunggulan pita Rare-Earth Barium Copper Oxide (REBCO) yang mempertahankan arus kritis tinggi hingga &gt; 20 T pada 15–20 K; margin stabilitas termal dan penghematan daya pendingin kriogenik [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan magnet puncak di kumparan B_coil (T); suhu operasi kriogenik T_op (K); rapat arus rekayasa J_eng (A/mm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena daya fusi MCF berskala P_fus ∝ β² B⁴ V (Bab 3.B), menggandakan B di pusat plasma dari 5,3 T (ITER) ke ~12 T memungkinkan pengurangan volume plasma V hingga (12/5,3)⁴ ≈ 26× untuk target rapat daya setara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prototipe kumparan TF HTS berkapasitas &gt; 20 T mendemonstrasikan lompatan kerapatan medan dibanding magnet LTS konvensional ~12 T di lilitan ITER. Latihan: hitung rasio efisiensi pendinginan Carnot antara suhu operasi 20 K dan 4,2 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci proses fabrikasi deposisi uap pita REBCO lapis demi lapis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung potensi penyusutan skala fisik dari rumus penskalaan IPB98 dan β²B⁴ Bab 3.B &amp; 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'suhu tinggi' pada HTS berarti bekerja pada suhu ruang; REBCO tetap memerlukan pendinginan kriogenik sekitar 15–20 K (meski jauh lebih efisien daripada helium cair 4,2 K).</p>
  </details>
  <details>
  <summary><h3>B. Dampak medan magnet tinggi terhadap batas kerapatan daya, Greenwald, dan tegangan mekanik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan fisika serta batasan struktural yang muncul ketika ukuran torus diperkecil dan medan magnet dilipatgandakan.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan otomatis batas kerapatan Greenwald (n_G ∝ I_p/a² ∝ B/R) pada faktor keselamatan q tetap; penurunan risiko mode TAE akibat kenaikan kecepatan Alfvén v_A; tantangan tekanan magnetik Lorentz B²/2μ_0 yang melonjak tajam dan membatasi ketebalan selimut pelindung neutron [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan magnetik P_mag (MPa); tegangan melingkar σ_hoop (MPa); ruang selimut pelindung Δ_shield (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada B = 12 T, P_mag = B² / (2μ_0) ≈ 57 MPa (~565 atm) — lebih dari 5× tekanan magnetik di pusat ITER (5,3 T ≈ 11,2 MPa). Pastikan ketebalan penyangga baja mampu menahan gaya siklik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mesin kompak R ≈ 1,85 m dan B_0 ≈ 12,2 T, ruang antara plasma dan kumparan TF sangat sempit sehingga perisai neutron harus dibuat ultra-efisien untuk mencegah pemanasan kriogenik kumparan HTS. Latihan: hitung kenaikan tekanan magnetik jika B_coil naik dari 12 T ke 20 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan analisis elemen hingga (FEA) distribusi tegangan mekanik pada kotak kumparan baja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas medan magnet Bab 3.B dengan keterbatasan ruang selimut pembiak Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira volume mesin kompak dapat diperkecil tanpa batas; panjang pelemahan neutron 14 MeV tetap membutuhkan ketebalan perisai minimum ~0,5–1 meter.</p>
  </details>
  <details>
  <summary><h3>C. Tantangan proteksi quench magnet HTS dan konsep kumparan demountable</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan risiko fisika lambatnya perambatan zona normal (quench) pada pita HTS serta peluang pemeliharaan cepat melalui sambungan lepas-pasang.</p>
  <h4>Poin bahasan</h4>
  <p>Rendahnya kecepatan perambatan quench pada REBCO (orde cm/s dibanding m/s pada LTS) sehingga panas berisiko terkonsentrasi di satu titik leleh sebelum terdeteksi; metode isolasi parsial (no-insulation / metal-insulated coils); gagasan sambungan demountable untuk mengganti komponen dalam bejana tanpa memotong magnet permanen [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan rambat zona normal v_nzp (cm/s); konstanta waktu buang energi τ_dump (s); resistansi sambungan R_joint (nΩ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi magnetik tersimpan E_mag = ∫ (B² / 2μ_0) dV dapat mencapai ratusan MJ hingga puluhan GJ; saat quench terjadi, sistem harus mendeteksi lonjakan tegangan mV dan membuang arus dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika E_mag = 50 GJ (sekelas kumparan TF ITER) dan waktu pembuangan adalah 10 s, rata-rata daya disipasi pada resistor dump mencapai 5 GW. Latihan: bandingkan risiko pemanasan lokal sambungan resistif demountable dengan kebutuhan daya kriogenik tambahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sirkuit saklar pemutus arus searah tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman rekayasa magnet tokamak (Bab 5.A) dan stellarator (Bab 6.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap margin suhu HTS lebih tinggi berarti kebal terhadap quench; jika titik cacat memanas, kerusakannya justru lebih sulit dideteksi dini karena rambatannya lambat.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Spherical Tokamak (ST) dan geometri rasio aspek sangat rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan pengapungan dan stabilitas β tinggi spherical tokamak terhadap keterbatasan kolom tengah (central column).</p>
  <h4>Poin bahasan</h4>
  <p>Rasio aspek rendah A = R/a ≈ 1,3–1,8 (berbentuk menyerupai apel berlubang dibanding donat ramping A ≈ 3); kemampuan mencapai β sangat tinggi (&gt; 10–30%) dan pengapungan kuat; kendala sempitnya ruang kolom tengah yang menyulitkan pemasangan solenoid dan perisai neutron bagi magnet TF [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek A = R/a; faktor elongasi κ (sering &gt; 2,5); parameter beta toroidal β_T (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ST dengan β tinggi, batas arus plasma dapat dioperasikan tanpa solenoid induksi penuh memakai startup non-induktif (coaxial helicity injection / ECRH). Periksa batas kerapatan daya neutron pada kolom tengah berdiameter kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fasilitas seperti MAST-U dan NSTX-U menguji fisika ST β tinggi serta divertor Super-X (Bab 15.E) untuk mendukung desain prototipe pembangkit ST kompak. Latihan: bandingkan kelebihan ruang pemasangan breeding blanket antara A = 1,5 dan A = 3,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ekonomi spesifik perusahaan swasta ST.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas variasi topologi tokamak di luar desain konvensional Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio aspek rendah otomatis lebih mudah menjadi pembangkit D-T; ketiadaan ruang perisai neutron di tiang tengah menimbulkan ancaman kerusakan radiasi ekstrem pada lilitan dalam.</p>
  </details>
  <details>
  <summary><h3>E. Ekosistem eksperimen generasi baru dan peran sinergis bersama fasilitas publik (ITER/W7-X)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan proyek medan tinggi kompak dan stellarator teroptimasi baru secara objektif berdampingan dengan program riset internasional berskala besar.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan misi: fasilitas publik besar (ITER, W7-X) membangun basis data fisika terbuka jangka panjang, diagnostik lengkap, dan standar keselamatan lisensi, sedangkan fasilitas kompak berkecepatan tinggi menguji batas magnet HTS, Q &gt; 1–2 lebih cepat, dan arsitektur modular [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala waktu pembangunan (tahun); tujuan target Q_plasma; status validasi data eksperimental D-T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip verifikasi independen: pisahkan capaian eksperimental yang sudah dipublikasikan secara telaah sejawat (mis. JET 69 MJ [S4] [S5], NIF 8,6 MJ [S2], W7-X OP2.3 [S3]) dari target simulasi/proyeksi mesin yang masih dibangun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data empiris transportasi turbulen, detachment divertor, dan mitigasi disrupsi dari JET/ITER/W7-X menjadi fondasi validasi bagi seluruh mesin generasi baru. Latihan: susun daftar tiga parameter yang wajib dibuktikan secara eksperimental sebelum klaim kesiapan komersial sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan rekomendasi investasi atau penilaian valuasi finansial startup fusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan evaluasi objektif peta jalan 2050 pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima klaim jadwal komersialisasi agresif tanpa memeriksa apakah bukti pembiakan tritium, ketahanan dpa material, dan Q_eng &gt; 1 sudah teruji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Spinoff Teknologi Riset Fusi ke Sains Terapan, Medis, dan Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan manfaat teknologi nyata yang telah lahir dari riset fisika plasma fusi selama tujuh dekade tanpa melebih-lebihkan klaim di luar bukti historis.</p>
  <details>
  <summary><h3>A. Pemanfaatan magnet superkonduktor skala besar dan sistem kriogenik helium</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan transfer teknologi pengembangan magnet kuat dan kriogenik dari program tokamak ke kedokteran pencitraan dan akselerator partikel.</p>
  <h4>Poin bahasan</h4>
  <p>Pengembangan standar kawat NbTi/Nb₃Sn arus tinggi serta plant kriogenik tertutup helium; aplikasi langsung pada mesin MRI medan tinggi (3 T hingga &gt; 7 T), spektrometer NMR struktural protein, dan kumparan pengarah berkas di akselerator partikel energi tinggi [S1] [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan medan magnet (T); laju kehilangan helium cair (L/hari); kerapatan arus kritis J_c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi parameter spesifikasi bersama antara kumparan fusi (homogenitas medan, stabilitas termal, ketahanan quench) dan spesifikasi MRI/NMR klinis maupun riset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produksi massal kawat Nb₃Sn untuk kebutuhan konstruksi ITER mendorong penurunan biaya dan peningkatan keandalan manufaktur superkonduktor global bagi riset fisika energi tinggi. Latihan: bedakan persyaratan operasional magnet MRI (tunak konstan statis) vs magnet PF tokamak (berdenyut dinamis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode diagnosis klinis menggunakan citra MRI (milik bidang 05 Kedokteran).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bahasan magnet Bab 5.A dan Bab 16.A ke dampak teknologi lintas disiplin.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim MRI diciptakan murni oleh fisikawan fusi saja; evolusinya merupakan sinergi antara riset fisika nuklir/NMR, energi tinggi, dan rekayasa kriogenik fusi.</p>
  </details>
  <details>
  <summary><h3>B. Teknologi sumber frekuensi tinggi gyrotron, laser daya puncak, dan optik presisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis spinoff pengembangan pemanas ECRH (gyrotron MW) dan penggerak ICF (laser terawatt/petawatt) ke industri dan sains material.</p>
  <h4>Poin bahasan</h4>
  <p>Gyrotron gelombang milimeter kontinu daya megawatt untuk sintering keramik presisi, radar resolusi tinggi, dan pemanasan plasma industri; kemajuan optik tahan kerusakan fluks tinggi, cermin pelapis dielektrik, dan laser ultra-cepat yang lahir dari fasilitas sekelas NIF [S1] [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi gelombang (GHz); daya kontinu (MW); ambang kerusakan laser LIDT (J/cm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi metrik efisiensi konversi energi listrik-ke-gelombang mikro (η_gyrotron ~ 50%) dan kebutuhan pendinginan cermin optik pada beban fluks puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknologi penguatan pulsa laser berenergi tinggi dan optik presisi dari program ICF mendukung aplikasi manufaktur semikonduktor litografi EUV serta pemrosesan material nano. Latihan: identifikasi satu kendala teknis yang sama antara laser ICF dan laser industri berdaya tinggi (manajemen panas/repetisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci rancangan rangkaian penguat pulsa optik komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bab pemanasan RF (Bab 9.B) dan ICF (Bab 10.A) ke ekosistem industri presisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh inovasi laser komersial berasal dari proyek NIF semata; banyak riset laser fundamental berkembang paralel di universitas dan industri telekomunikasi.</p>
  </details>
  <details>
  <summary><h3>C. Robotika pemeliharaan jarak jauh (remote handling) dan manipulasi lingkungan ekstrem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan transfer teknologi kontrol tele-operasi presisi tinggi dari interior reaktor teraktivasi neutron ke industri berisiko tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan penggantian ribuan ubin dinding pertama dan kaset divertor tanpa paparan manusia di JET dan ITER [S1] [S5]; perkembangan lengan robot tele-operasi umpan balik gaya (force-feedback), kendali visual tahan radiasi, dan perencanaan jalur bebas tabrakan; aplikasi pada dekomisioning nuklir, eksplorasi laut dalam, dan antariksa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas beban angkat (ton); ketepatan posisi (mm); dosis radiasi toleransi elektronik (kGy atau MGy).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi trade-off antara kekuatan mekanik aktuator pengangkat kaset divertor (berat beberapa ton) dengan akurasi penyelarasan celah antar-modul dalam milimeter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem remote handling JET telah sukses memasang dan membongkar lebih dari ribuan komponen dinding dalam lingkungan berilium beracun dan teraktivasi, menyediakan cetak biru langsung bagi sistem pemeliharaan ITER [S1] [S5]. Latihan: sebutkan dua tantangan sensor elektronik di bawah radiasi gamma konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman ROS atau kontrol servo motor secara algoritmik.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan aspek aktivasi neutron dinding di Bab 12.D dan 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap robot otonom berbasis AI modern langsung siap menggantikan remote handling fusi tanpa pengujian sertifikasi radiasi.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan komputasi plasma, superkomputasi, dan kecerdasan buatan untuk kontrol waktu nyata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kontribusi kode simulasi turbulensi/MHD fusi serta teknik pembelajaran mesin prediktif terhadap kontrol sistem dinamis kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Tantangan pemecahan persamaan gyrokinetik 5-D dan hidrodinamika radiasi 3-D yang mendorong pengembangan kode paralel masif pada superkomputer kelas exascale; pemanfaatan jaringan saraf tiruan dan reinforcement learning untuk memprediksi disrupsi puluhan milidetik lebih awal dan membentuk profil magnetik secara real-time [S1] [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tanggap prediksi disrupsi Δt_pred (ms); tingkat alarm palsu (false alarm rate %); ukuran mesh/partikel simulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas latensi siklus kontrol: bila thermal quench terjadi dalam &lt; 1 ms, peringatan dini dan aktivasi katup SPI memerlukan Δt_pred ≳ 20–50 ms dengan akurasi &gt; 95%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: algoritma prediksi disrupsi berbasis data ribuan pulsa JET telah diuji lintas-mesin sebagai langkah awal menuju sistem proteksi prediktif ITER. Latihan: jelaskan bahaya ketergantungan penuh pada model AI 'black-box' yang belum pernah melihat data burning plasma Q = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode arsitektur transformer atau library pembelajaran mesin secara teknis (milik bidang 08 Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bahasan disrupsi Bab 8.E dan diagnostik real-time Bab 14 dengan ilmu komputasi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira simulasi komputer telah mampu menggantikan eksperimen fisik; turbulensi multi-skala dan interaksi plasma-dinding tetap wajib divalidasi langsung pada perangkat nyata.</p>
  </details>
  <details>
  <summary><h3>E. Propulsi ruang angkasa berbasis plasma, sumber neutron kompak, dan produksi isotop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengulas aplikasi turunan energi dan partikel dari teknologi fusi yang relevan bagi eksplorasi antariksa dan industri medis.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan konsep pengurungan magnetik dan pemanasan RF pada pendorong ion/plasma dorong spesifik tinggi (mis. VASIMR, Hall thruster — catatan: rujuk teknologi laboratorium Buku 30); pemanfaatan reaksi fusi D-D dan D-T skala kecil sebagai sumber neutron kompak non-reaktor untuk radiografi industri dan riset isotop medis [S1] [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Impuls spesifik I_sp (s); fluks neutron sumber kompak (n/s); energi pembuangan gas buang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pendorong plasma, kecepatan buang v_e = g_0 I_sp jauh melampaui roket kimia (~300–450 s menjadi ribuan detik), namun membutuhkan rasio massa-daya listrik (kg/kW) yang sangat kecil agar percepatan layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: generator neutron D-T portabel digunakan secara luas untuk penjelajahan sumur minyak/gas (neutron logging) serta deteksi material terlarang tanpa risiko limbah nuklir fisi. Latihan: bedakan skala daya dan ukuran sumber neutron kompak D-T terhadap reaktor pembangkit listrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendorong plasma non-fusi busur/glow discharge secara rinci (diserahkan ke Buku 30).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta aplikasi teknologi lintas cabang di luar pembangkitan listrik jaringan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan pendorong plasma bertenaga listrik surya/fisi (yang sudah terbang) dengan pendorong roket fusi termonuklir mandiri (yang masih konseptual).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Status Kekinian (2024–2026), Peta Jalan Reaktor Demonstrasi, dan Prospek 2050</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyintesiskan status faktual eksperimen fusi dunia terkini hingga 2026, memetakan hambatan ilmiah dan rekayasa tersisa, serta menyajikan skenario realistis kontribusi fusi menuju 2050.</p>
  <details>
  <summary><h3>A. Dasbor tonggak empiris terkini: JET (2024–2026), NIF (2025), dan W7-X (2025)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum secara terverifikasi capaian puncak ketiga jalur utama fusi dunia tanpa distorsi klaim promosi.</p>
  <h4>Poin bahasan</h4>
  <p>JET (tokamak D-T): pulsa #104522 menghasilkan 69 MJ dari 0,2 mg bahan bakar [S4] [S5]; NIF (ICF laser): tembakan 7 April 2025 menghasilkan 8,6 MJ keluaran dari 2,08 MJ laser (target gain 4,13) [S2]; Wendelstein 7-X (stellarator): kampanye OP2.3 (Mei–Juni 2025) mencatat rekor dunia triple product durasi 30–40 s, energy turnover 1,8 GJ (360 s), dan β volume 3% [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik perbandingan: E_fus (MJ), Q_plasma / Q_target, durasi pulsa t_p (s), energy turnover (GJ), bahan bakar (D-T vs H/D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip perbandingan apel-dengan-apel: catat selalu apakah angka berasal dari bahan bakar D-T sejati (JET, NIF) atau plasma surrograte H/D (W7-X), serta pisahkan Q_target dari Q_wall/Q_eng.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: per Juni 2025/2026, belum ada satu pun fasilitas fusi di dunia yang mencapai Q_eng &gt; 1 (listrik keluar ke jaringan melebihi listrik masuk total). Latihan: tempatkan JET, NIF, dan W7-X pada grafik logaritmik nTτ vs durasi pulsa t_p.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka disandarkan strictly pada rilis resmi dan publikasi ilmiah 2024–2026 yang dirujuk dalam daftar pustaka [S1–S5].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman pembuktian bagi klaim komparatif sepanjang Bab 2, 3, 5, 6, dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan rekor energi tunggal dari tiga jenis perangkat berbeda (MJ energi fusi vs GJ energi pemanas input) seolah berada pada satu skala yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Jadwal baseline baru ITER (2024) dan perannya menjembatani DEMO</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi arti strategis revisi jadwal ITER 2024 bagi kesiapan pembangkit demonstrasi listrik fusi Eropa/Asia/global.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan tonggak resmi baseline 2024 ITER: penutupan kriostat 2033, komisioning terintegrasi 2033–2034, mulai operasi riset 2034, pencapaian energi magnet penuh 2036, dan mulai operasi Deuterium-Tritium 2039 [S1]; tujuan utama Q = 10 (500 MW / 50 MW), pengujian selimut pembiak tritium, dan demonstrasi keselamatan terintegrasi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahapan milestone (tahun); target daya termal P_fus (MW); faktor penguatan Q_plasma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selang waktu dari start operasi D-T ITER (2039) menuju pencapaian data pembakaran tunak dan uji TBM penuh (~2040-an awal), lalu kaitkan dengan waktu desain konstruksi reaktor demonstrasi DEMO (bertarget menghasilkan listrik bersih ratusan MW).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski jadwal D-T bergeser ke 2039, penggunaan kembali pelajaran mitigasi disrupsi dan dinding Be/W dari JET [S5] memangkas risiko operasional ITER secara signifikan. Latihan: identifikasi dua tujuan ilmiah ITER yang tidak bisa digantikan oleh fasilitas kompak kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika politik atau perubahan anggaran konsorsium negara anggota ITER.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan ekspektasi jadwal dari Bab 5.E dan Bab 12.B terhadap lini masa realistis menuju 2050.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keterlambatan jadwal ITER berarti fisika tokamak gagal; sebagian besar kendala berasal dari toleransi manufaktur berskala mega, rantai pasok global, dan kualifikasi keselamatan nuklir.</p>
  </details>
  <details>
  <summary><h3>C. Tiga hambatan kritis yang belum terpecahkan menuju pembangkit listrik komersial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi secara jujur kesenjangan riset tersisa di luar pencapaian fisika plasma murni.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pilar kesenjangan: (1) penutupan siklus bahan bakar tritium dengan TBR bersih &gt; 1,05–1,15 pada skala penuh; (2) ketahanan material struktural dan divertor terhadap dosis iradiasi neutron 14 MeV (&gt; 50–100 dpa) dan beban panas ~10 MW/m² selama bertahun-tahun; (3) pencapaian Q_eng &gt; 1 yang ekonomis pada laju ketersediaan (capacity factor) tinggi [S1] [S2] [S3] [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TBR bersih; kerusakan dpa maksimum; Q_eng; faktor ketersediaan pembangkit (availability %).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kesiapan teknologi (Technology Readiness Level — TRL) secara terpisah untuk fisika plasma inti (TRL tinggi pada skala riset), teknologi pembiakan tritium (TRL rendah-menengah), dan ketahanan material jangka panjang (TRL rendah-menengah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski fisika plasma terbakar berhasil dibuktikan pada 2030-an, tanpa uji material 14 MeV pada dosis tinggi (IFMIF-DONES), otoritas pengawas nuklir belum dapat melisensikan operasi pembangkit komersial berumur 30 tahun. Latihan: urutkan ketiga hambatan tersebut berdasarkan ketergantungan jadwalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek perizinan lahan, transmisi listrik, atau kebijakan subsidi energi.</p>
  <h4>Keterkaitan</h4>
  <p>Mensintesis temuan Bab 12 (tritium), Bab 15 (material), dan Bab 2.D (Q_eng).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberhasilan Q_plasma &gt; 10 otomatis menyelesaikan seluruh persoalan rekayasa pembangkit listrik fusi.</p>
  </details>
  <details>
  <summary><h3>D. Skenario realistis peran fusi dalam bauran energi global hingga 2050</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun proyeksi bertahap yang membedakan antara demonstrasi listrik percontohan (pilot plant) dan penetrasi kapasitas jaringan skala gigawatt.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario konservatif (DEMO publik terhubung jaringan 2040-an akhir–2050-an), skenario akselerasi (pilot plant HTS kompak atau stellarator modular mencapai listrik bersih perdana 2035–2045), serta batas waktu kurva adopsi infrastruktur energi besar; posisi fusi sebagai pelengkap baseload nol-karbon bersama surya/angin/baterai dan fisi generasi lanjut [S1] [S2] [S3] [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang tahun pilot plant; kapasitas listrik bersih demonstrasi (MW_e); waktu adopsi industri (dekade).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan analisis laju pertumbuhan historis teknologi energi skala besar (seperti PLTN fisi, surya, dan angin) untuk memvalidasi bahwa dari listrik perdana (first-of-a-kind) hingga kontribusi &gt; 1% bauran global biasanya memerlukan 15–30 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan jika satu prototipe pembangkit fusi swasta berhasil menyalurkan 200 MW_e ke jaringan pada 2040, penskalaan rantai pasok magnet HTS, pabrik tritium, dan manufaktur selimut membuat kontribusi signifikan skala terawatt baru realistis melampaui 2050. Latihan: susun argumen seimbang mengapa fusi tetap layak didanai sebagai opsi energi abad ke-21 meski bukan solusi instan krisis iklim 2030.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pemodelan makroekonomi harga karbon atau prediksi harga listrik spesifik per wilayah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup narasi panjang dari fisika reaksi inti ringan (Bab 1) hingga dampak energi global (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambarkan fusi sebagai 'pengganti langsung energi fosil pada tahun 2030' atau sebaliknya menyebutnya 'selalu 30 tahun lagi' tanpa membaca akselerasi bukti eksperimental 2022–2025.</p>
  </details>
  <details>
  <summary><h3>E. Pertanyaan terbuka fisika plasma fusi untuk generasi peneliti berikutnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum agenda riset terbuka lintas teori, eksperimen, dan komputasi yang menentukan wajah fisika fusi dekade mendatang.</p>
  <h4>Poin bahasan</h4>
  <p>Pertanyaan terbuka utama: prediksi akurat dan kontrol penuh turbulensi multi-skala di plasma terbakar dominasi pemanasan alfa; pencapaian detachment divertor tanpa kehilangan H-mode pada skala ITER/DEMO; validasi penuh pemodelan runaway electron mitigation; desain stellarator quasi-isodynamic/quasi-symmetric berbiaya manufaktur rendah dengan ruang selimut memadai; serta laju repetisi tinggi dan target murah bagi ICF [S1] [S2] [S3] [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pertanyaan riset terbuka beserta metode verifikasi (eksperimen, teori, simulasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan setiap pertanyaan terbuka ke fasilitas eksperimen atau kode komputasi yang berwenang mengujinya pada periode 2026–2040 (ITER, W7-X, SPARC/tokamak kompak, NIF/upgrade laser, IFMIF-DONES).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memahami apakah efek partikel alfa 3,5 MeV menstabilkan atau memperburuk turbulensi ITG/TEM pada skala ITER merupakan salah satu masalah terbuka paling penting yang tidak dapat diuji penuh tanpa plasma D-T berskala besar [S1]. Latihan: pilih satu pertanyaan terbuka dan rumuskan eksperimen konseptual serta metrik diagnostik (Bab 14) untuk mengujinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menetapkan jawaban spekulatif atas masalah yang masih aktif diteliti komunitas internasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup reflektif dan undangan riset lanjutan ke seluruh seri cabang Fisika Plasma.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup buku seolah seluruh fisika plasma fusi sudah tuntas dan tinggal masalah konstruksi mekanik.</p>
  </details>
  <details>
  <summary><h3>F. Metodologi evaluasi kritis klaim terobosan fusi di media dan literatur ilmiah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan kerangka kerja verifikasi ilmiah bagi pembaca untuk menilai klaim berita fusi dari institusi publik maupun perusahaan rintisan.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa lima pertanyaan wajib: (1) apakah bahan bakar yang dipakai D-T sejati atau plasma surrograte H/D; (2) apakah gain yang disebut Q_plasma, Q_target, atau Q_eng; (3) berapa durasi pulsa dan turnover energi; (4) apakah sudah melalui telaah sejawat independen; (5) apakah masalah tritium dan material dpa sudah diuji [S1] [S2] [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist verifikasi klaim teknis (5 kriteria objektif); label status bukti (terverifikasi vs proyeksi simulasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji konsistensi energi: setiap klaim 'net energy' wajib dibandingkan terhadap total energi listrik dinding (wall-plug) untuk seluruh sistem laser, pemanas RF, kriogenik, dan pompa vakum [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan kerangka ini pada pengumuman NIF 8,6 MJ (2025) menempatkannya secara akurat sebagai tonggak ilmiah target gain 4,13 (bukan Q_eng &gt; 1) [S2], dan pada W7-X 1,8 GJ (2025) menempatkannya sebagai rekor ketahanan daya injeksi non-DT (bukan keluaran fusi) [S3]. Latihan: evaluasi satu siaran pers fusi terkini memakai lima kriteria di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai kelayakan bisnis atau valuasi saham perusahaan fusi swasta.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup buku dengan keterampilan literasi sains praktis yang merangkum seluruh Bab 1–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka tunggal seperti suhu puncak '100 juta °C' sebagai bukti pembangkit fusi siap beroperasi tanpa memeriksa densitas, durasi τ_E, dan neraca daya total.</p>
  </details>
</details>

<h2>Daftar Pustaka Kunci</h2>
<ul>
  <li><strong>[S1]</strong> ITER Organization (2024–2026). <em>ITER in a few lines: Goals, Science, and Updated 2024 Baseline Schedule</em>. <a href="https://www.iter.org/few-lines">https://www.iter.org/few-lines</a></li>
  <li><strong>[S2]</strong> Lawrence Livermore National Laboratory (2025). <em>National Ignition Facility — FY 2025 Annual Report (8.6 MJ Yield, Target Gain 4.13 on April 7, 2025)</em>. <a href="https://annual.llnl.gov/fy-2025/national-ignition-facility-2025">https://annual.llnl.gov/fy-2025/national-ignition-facility-2025</a></li>
  <li><strong>[S3]</strong> Max-Planck-Institut für Plasmaphysik (2025). <em>Wendelstein 7-X sets new performance records in fusion research (OP2.3 Campaign, June 3, 2025)</em>. <a href="https://www.ipp.mpg.de/5532945/w7x">https://www.ipp.mpg.de/5532945/w7x</a></li>
  <li><strong>[S4]</strong> Max-Planck-Institut für Plasmaphysik (2024). <em>Nuclear fusion: European joint experiment JET achieves 69 MJ energy record (pulse #104522)</em>. <a href="https://www.ipp.mpg.de/5405892/jet_rekord_2024">https://www.ipp.mpg.de/5405892/jet_rekord_2024</a></li>
  <li><strong>[S5]</strong> Vianello, N. et al. / EUROfusion (2026). <em>Results from the last DD and DT JET campaigns in the framework of the EUROfusion Tokamak Exploitation Work Package activity</em>. <em>Nuclear Fusion</em> 66, 116010. DOI: 10.1088/1741-4326/ae71ec. <a href="https://euro-fusion.org/eurofusion-news/jets-final-fusion-campaigns-set-a-new-energy-record-and-hand-iter-a-legacy-of-irreplaceable-data/">https://euro-fusion.org/eurofusion-news/jets-final-fusion-campaigns-set-a-new-energy-record-and-hand-iter-a-legacy-of-irreplaceable-data/</a></li>
  <li><strong>[S6]</strong> Wesson, J. (2011). <em>Tokamaks</em> (4th ed.). Oxford University Press.</li>
  <li><strong>[S7]</strong> Freidberg, J. P. (2007). <em>Plasma Physics and Fusion Energy</em>. Cambridge University Press.</li>
  <li><strong>[S8]</strong> Atzeni, S., &amp; Meyer-ter-Vehn, J. (2004). <em>The Physics of Inertial Fusion</em>. Oxford University Press.</li>
</ul>
