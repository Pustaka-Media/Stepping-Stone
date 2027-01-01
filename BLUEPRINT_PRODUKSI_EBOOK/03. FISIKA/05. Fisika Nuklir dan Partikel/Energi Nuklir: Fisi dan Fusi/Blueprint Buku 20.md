<h1>Fusi Nuklir: D-T, D-D, dan Reaksi Termonuklir</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Membahas dasar reaksi fusi termonuklir D–T (17,6 MeV) dan D–D, kelimpahan deuterium dan pembiakan tritium, penampang lintang fusi σ(E) dan puncak Gamow, reaktivitas termal ⟨σv⟩, kerugian radiasi Bremsstrahlung serta kriteria Lawson (nTτ<sub>E</sub>), perbandingan prinsip kurungan magnetik (MCF) versus kurungan inersia (ICF), faktor penguatan Q (Q<sub>sci</sub>, burning plasma, Q<sub>eng</sub>), profil spasial 1-D dan batas Greenwald, stabilitas termal/burn control, fluks neutron 14,1 MeV serta perisai material, bahan bakar lanjut (D–³He, p–¹¹B), diagnostik plasma, dan studi kasus terpadu 500 MW / 1.000 MW. <strong>Tidak</strong> membahas arsitektur rinci tokamak dan ITER (dibahas pada Buku 21) maupun rekayasa driver laser ICF (dibahas pada Buku 22).</p>

<p><strong>Rujukan Primer Utama:</strong> ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (<a href="https://www.iter.org/sites/default/files/media/2026-01/vol.1_ch.04_role_and_distinctive_feature_dv4qgd_v2_0.pdf">iter.org PDF</a>); IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (<a href="https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1562_web.pdf">iaea.org PDF</a>); J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press (<a href="https://global.oup.com/academic/product/tokamaks-9780199592234">oup.com</a>); NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">physics.nist.gov PDF</a>).</p>

<details>
<summary><h2>Bab 1: Dasar Energi Fusi Termonuklir dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan fisika penggabungan inti ringan, kurva energi ikat per nukleon, serta batas cakupan Buku 20 terhadap rekayasa tokamak ITER di Buku 21.</p>

  <details>
  <summary><h3>A. Kurva Energi Ikat per Nukleon dan Sumber Energi Fusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi peleburan Q = Δm·c² dari selisih massa reaktan dan produk reaksi fusi. Fokus subbab: Menjelaskan mengapa penggabungan inti ringan (Z rendah) melepas energi per nukleon jauh lebih besar dibanding pembelahan inti berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak energi ikat per nukleon berada di sekitar Fe-56 (~8,8 MeV/nukleon).</li>
    <li>Inti hidrogen sangat ringan (D: 1,11 MeV/nukleon; T: 2,83 MeV/nukleon) melonjak tajam menuju He-4 (7,07 MeV/nukleon) saat berfusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q = (m_reaktan − m_produk) c²; 1 u·c² = 931,494 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah massa atom reaktan Σm_r (dalam u). 2. Kurangkan jumlah massa produk Σm_p. 3. Kalikan selisih Δm dengan 931,494 MeV/u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaksi D + T → ⁴He + n, selisih massa Δm ≈ 0,01889 u, menghasilkan energi total Q = 0,01889 × 931,494 ≈ 17,59 MeV (≈ 17,6 MeV). Dibagi 5 nukleon, pelepasannya ≈ 3,52 MeV/nukleon (4× lipat lebih tinggi dari fisi!). Latihan: bila 1,00 g selisih massa berubah sempurna menjadi energi, berapa Joule yang dilepas? (Kunci: 9,00 × 10¹³ J = 90 TJ). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail desain kumparan tokamak ITER (dibahas di Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka rincian reaksi D–T, D–D, dan D–³He pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap penggabungan inti (misalnya Fe + Fe) selalu bersifat eksotermik menghasilkan energi.</p>

  </details>

  <details>
  <summary><h3>B. Rintangan Coulomb dan Energi Pengaktifan Termonuklir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tinggi penghalang Coulomb U_C = Z₁Z₂e² / (4πε₀R) pada skala beberapa femtometer. Fokus subbab: Menghitung tinggi penghalang elektrostatik Coulomb antar dua inti bermuatan positif sebelum gaya nuklir kuat mengambil alih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya nuklir kuat hanya bekerja pada jarak ~2–3 fm.</li>
    <li>Untuk saling menyentuh, dua proton (Z₁ = Z₂ = 1) menghadapi tolakan Coulomb sekitar ~0,3–0,5 MeV — setara suhu klasik miliaran Kelvin!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U_C ≈ 1,44 Z₁ Z₂ / R(fm) [MeV].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan bilangan atom Z₁ dan Z₂ kedua inti. 2. Taksir jarak sentuh inti R ≈ R₁ + R₂ (≈ 3–5 fm). 3. Hitung U_C = 1,44 Z₁Z₂ / R (MeV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua inti D (Z=1) dan T (Z=1) dengan jarak sentuh efektif R ≈ 4,0 fm menghadapi penghalang Coulomb U_C ≈ 1,44 / 4,0 ≈ 0,36 MeV (360 keV!). Berkat efek terobosan kuantum Gamow, fusi tetap berlangsung kencang pada suhu plasma ~15–25 keV (jauh di bawah 360 keV!). Latihan: hitung tinggi penghalang Coulomb untuk reaksi p–¹¹B (Z₁ = 1, Z₂ = 5) pada R = 4,5 fm. (Kunci: 1,44×5 / 4,5 = 1,60 MeV — jauh lebih sulit!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan WKB penghalang Coulomb secara penuh (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan munculnya puncak Gamow pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu plasma fusi harus mencapai 360 keV agar reaksi D–T dapat berlangsung.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Plasma Panas Wajib Terionisasi Penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi suhu plasma antara satuan keV dan Kelvin (1 keV ≈ 1,16 × 10⁷ K). Fokus subbab: Menjelaskan kondisi suhu 10–30 keV (~100–350 juta K) ketika elektron lepas seluruhnya dari inti membentuk plasma kuasi-netral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam fisika fusi, suhu selalu dinyatakan dalam energi k_B T (eV/keV).</li>
    <li>Suhu optimal operasi reaktor D–T berada di sekitar 10–29 keV (~116–336 juta K).</li>
    <li>Plasma wajib terisolasi dari dinding material padat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 keV / k_B = 11.604.518 K ≈ 1,16 × 10⁷ K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan suhu plasma dalam keV dengan 1,160 × 10⁷ untuk memperoleh Kelvin. 2. Periksa bahwa k_B T jauh lebih besar dari energi ionisasi hidrogen (13,6 eV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plasma ITER dirancang beroperasi pada suhu inti T ≈ 15 keV, yang setara 15 × 1,160 × 10⁷ ≈ 1,74 × 10⁸ K (174 juta Kelvin — lebih dari sepuluh kali lipat lebih panas dari inti Matahari yang ~15 juta K!). Latihan: konversi suhu plasma T = 25 keV ke satuan Kelvin. (Kunci: ≈ 2,90 × 10⁸ K = 290 juta K). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses pemanasan eksternal NBI/ICRH secara detail (dibahas di Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi suhu plasma ke parameter triple product Lawson di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan suhu inti Matahari (~1,3 keV) dengan suhu reaktor D–T terestrial (~15 keV).</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 20 terhadap Tokamak &amp; ITER (Buku 21)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan mana pokok yang tuntas di Buku 20 dan mana yang dilanjutkan ke Buku 21. Fokus subbab: Menegaskan pemisahan tegas antara fisika reaksi nuklir/kinetika plasma umum di Buku 20 dan rekayasa tokamak ITER di Buku 21.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 20 mencakup reaksi D–T, D–D, D–³He, p–¹¹B, penampang lintang σ(E), puncak Gamow, laju reaksi ⟨σv⟩, rugi radiasi Bremsstrahlung, kriteria Lawson, serta perbandingan konsep pengurungan magnetik vs inersia.</li>
    <li>Rekayasa koil TF/PF, divertor, dan parameter rinci ITER dibahas di Buku 21.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 20: Reaksi + σ(E) + Lawson; Buku 21: Tokamak &amp; ITER.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah topik membahas fisika reaksi/energi/kriteria penyalaan. 2. Gunakan parameter referensi ITER (500 MW, Q = 10) hanya sebagai ilustrasi numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung energi partikel alfa 3,5 MeV dan kriteria triple product nTτ_E lebih dari 3 × 10²¹ keV·s·m⁻³ adalah inti Buku 20; merancang sistem kumparan toroidal superkonduktor Nb₃Sn ITER adalah inti Buku 21. Latihan: masuk buku manakah perbandingan cabang reaksi D–D (50% T+p vs 50% ³He+n)? (Kunci: Buku 20). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika laser target kapsul ICF secara rinci (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumpun Energi Nuklir: Fisi dan Fusi bersama Buku 19 dan Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Membahas secara berulang geometri penampang D-shape dan skenario ELM tokamak di dalam Buku 20.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Skala Fusi vs Fisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa bahan bakar D–T yang dibutuhkan per hari oleh pembangkit fusi berdaya termal 1.000 MWt. Fokus subbab: Menyandingkan densitas energi bahan bakar, reaksi berantai, keamanan pasif, dan limbah antara fisi U-235 dan fusi D–T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fusi D–T melepas 3,4 × 10¹⁴ J/kg (~4× lebih besar dari fisi).</li>
    <li>Tidak memiliki reaksi berantai superkritis (padam instan saat pasok/pengurungan berhenti).</li>
    <li>Tidak menghasilkan aktinida minor berumur ratusan ribu tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_DT ≈ 17,6 MeV/reaksi ≈ 3,39 × 10¹⁴ J/kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah reaksi per detik R = P_fusi / (17,6 MeV × 1,602 × 10⁻¹³ J/MeV). 2. Kalikan R dengan massa total 5 u (8,35 × 10⁻²⁷ kg) dan 86.400 s/hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk target daya fusi ITER sebesar P_fusion = 500 MWt, laju reaksi D–T adalah 500 × 10⁶ / (2,82 × 10⁻¹²) ≈ 1,77 × 10²⁰ reaksi per detik — hanya membakar sekitar 1,47 mg bahan bakar D–T per detik (≈ 127 gram/hari!). Latihan: berapa gram deuterium dan tritium yang terbakar per hari untuk pembangkit listrik fusi 1.000 MWt? (Kunci: ≈ 254 gram/hari!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efisiensi konversi termal turbin atau selimut pembiak tritium secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi kuantitatif bagi seluruh kajian reaksi termonuklir di Bab 2–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa reaktor fusi membutuhkan berton-ton deuterium dan tritium per hari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Reaksi Fusi Utama: D–T, D–D, dan Bahan Bakar Lanjut</h2></summary>

<p><strong>Catatan:</strong> Membedah persamaan reaksi, pembagian energi kinetik berdasarkan kekekalan momentum, serta keunggulan dan tantangan bahan bakar D–T, D–D, D–³He, dan p–¹¹B.</p>

  <details>
  <summary><h3>A. Reaksi Deuterium–Tritium (D–T): 17,6 MeV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dari kekekalan momentum bahwa partikel alfa membawa 3,52 MeV dan neutron membawa 14,07 MeV. Fokus subbab: Menjelaskan reaksi fusi paling mudah dicapai di laboratorium beserta pembagian energi 20% alfa dan 80% neutron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kerangka pusat massa yang hampir diam, dua produk terbang berlawanan arah dengan momentum sama besar.</li>
    <li>Akibatnya energi terbagi berbanding terbalik dengan massanya: E_α / E_n = m_n / m_α ≈ 1/4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>²H + ³H → ⁴He (3,5 MeV, 20%) + n (14,1 MeV, 80%); Q = 17,6 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kekekalan energi E_α + E_n = Q dan kekekalan momentum m_α v_α = m_n v_n. 2. Diperoleh E_α = [m_n/(m_α + m_n)]Q ≈ (1/5)Q dan E_n ≈ (4/5)Q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan Q = 17,59 MeV, m_n ≈ 1,0087 u, dan m_α ≈ 4,0015 u, diperoleh E_α = (1,0087/5,0102)×17,59 ≈ 3,54 MeV (20%) dan E_n ≈ 14,05 MeV (80%). Hanya partikel alfa bermuatan yang terperangkap medan magnet untuk memanaskan plasma sendiri! Latihan: pada daya fusi total P_fusion = 500 MW, berapakah daya pemanasan diri alfa P_α? (Kunci: 20% × 500 MW = 100 MW!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelebaran energi Doppler kecil akibat suhu termal ion.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung definisi gain fusi Q = 5 P_α / P_heat di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa neutron 14,1 MeV ikut terperangkap medan magnet untuk memanaskan plasma.</p>

  </details>

  <details>
  <summary><h3>B. Dua Cabang Reaksi Deuterium–Deuterium (D–D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan kedua cabang reaksi D–D beserta energi produk dan keuntungannya (bebas tritium awal). Fokus subbab: Menjelaskan dua kanal reaksi D–D yang terjadi dengan peluang hampir seimbang (~50% : 50%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang 1 menghasilkan tritium + proton (Q = 4,03 MeV).</li>
    <li>Cabang 2 menghasilkan helium-3 + neutron (Q = 3,27 MeV).</li>
    <li>Tidak memerlukan pembiakan tritium awal tetapi butuh suhu jauh lebih tinggi dan penampang lintangnya ~100× lebih kecil dari D–T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D + D → T (1,01 MeV) + p (3,02 MeV) [50%]; D + D → ³He (0,82 MeV) + n (2,45 MeV) [50%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung pembagian energi E₁ = [m₂/(m₁+m₂)]Q pada masing-masing cabang. 2. Evaluasi rata-rata energi per reaksi D–D ≈ 3,65 MeV. 3. Perhatikan fraksi energi bermuatan (~66% rata-rata!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata dari kedua cabang D–D memberi energi total (4,03 + 3,27)/2 = 3,65 MeV per reaksi (sekitar 1/5 dari D–T). Pada cabang 1, seluruh 4,03 MeV dibawa partikel bermuatan (T dan p). Latihan: hitung fraksi energi yang dibawa partikel bermuatan pada cabang 2 (³He + n). (Kunci: 0,82 / 3,27 ≈ 25%). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reaksi sekunder terkatalisis D–T dan D–³He dari produk D–D secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama D–T dalam kurva ⟨σv⟩ Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa reaksi D–D hanya menghasilkan satu pasangan produk tunggal (selalu 2 cabang ~50:50!).</p>

  </details>

  <details>
  <summary><h3>C. Reaksi D–³He: Reaksi Aneutronik Parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembagian energi ⁴He (3,67 MeV) dan proton (14,67 MeV) serta tantangan kelangkaan ³He. Fokus subbab: Mengulas reaksi D + ³He → ⁴He + p (Q = 18,3 MeV) yang hampir bebas neutron namun langka bahan bakar ³He.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi D–³He menghasilkan energi tertinggi di kelas hidrogen–helium (18,3 MeV) seluruhnya pada partikel bermuatan.</li>
    <li>Meminimalkan kerusakan dinding oleh neutron.</li>
    <li>Namun reaksi samping D–D tetap memproduksi sedikit neutron 2,45 MeV dan ³He sangat langka di Bumi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D + ³He → ⁴He (3,67 MeV) + p (14,67 MeV); Q = 18,3 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan m_p/(m_α+m_p) ≈ 4/5 untuk E_p = 14,67 MeV dan 1/5 untuk E_α = 3,67 MeV. 2. Evaluasi suhu operasi optimal (~60–100 keV) yang jauh lebih tinggi dari D–T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh 18,3 MeV energi D–³He berada pada ion bermuatan yang secara teoretis bisa dikonversi langsung ke listrik dengan efisiensi tinggi ( lebih dari 60%). Namun penghalang Coulombnya dua kali lebih tinggi dari D–T (Z₁Z₂ = 2). Latihan: hitung rasio penghalang Coulomb D–³He terhadap D–T pada jari-jari sama. (Kunci: 2 / 1 = 2 kali lebih tinggi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proposal penambangan ³He dari regolith Bulan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan tantangan aneutronik terhadap D–T dan p–¹¹B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut reaktor D–³He 100% bebas neutron tanpa memperhitungkan reaksi samping D–D.</p>

  </details>

  <details>
  <summary><h3>D. Reaksi Proton–Boron-11 (p–¹¹B): Bahan Bakar Aneutronik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mengapa Z₂ = 5 pada boron memicu rugi radiasi Bremsstrahlung raksasa (∝ Z_eff²). Fokus subbab: Menelaah reaksi p + ¹¹B → 3 ⁴He (Q = 8,68 MeV) beserta kendala ekstrem radiasi Bremsstrahlung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Boron-11 sangat melimpah di Bumi dan tidak radioaktif.</li>
    <li>Produk akhirnya hanya tiga partikel alfa.</li>
    <li>Namun Z = 5 meningkatkan tolakan Coulomb 5× dan menaikkan rugi radiasi Bremsstrahlung drastis sehingga sangat sulit mencapai penyalaan termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p + ¹¹B → 3 ⁴He; Q = 8,68 MeV; Z₁ Z₂ = 5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan Z_eff² plasma boron terhadap plasma D–T (Z_eff = 1). 2. Evaluasi suhu ekstrem yang dibutuhkan (~150–300 keV). 3. Bandingkan daya fusi dengan rugi Bremsstrahlung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Faktor tolakan Coulomb sebanding dengan hasil kali muatan Z₁Z₂; untuk D–T (Z₁Z₂ = 1 × 1 = 1) sedangkan untuk p–¹¹B (Z₁Z₂ = 1 × 5 = 5), sehingga penghalang Coulomb p–¹¹B lima kali lebih tinggi dibanding D–T. Latihan: Hitung rasio hasil kali muatan Z₁Z₂ untuk reaksi D–³He (Z₁ = 1, Z₂ = 2) dibanding D–T (Z₁Z₂ = 1). (Kunci: 2 kali lebih tinggi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendekatan non-termal beam-target laser p–¹¹B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi nyata peran Z_eff pada Bab 6 (Bremsstrahlung).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa melimpahnya boron otomatis menjadikannya lebih mudah menyala dibanding D–T.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Komparasi Empat Reaksi Fusi Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih reaksi fusi terbaik untuk reaktor generasi pertama (ITER/DEMO). Fokus subbab: Menyajikan peta keputusan perbandingan Q-value, fraksi energi bermuatan, suhu optimal, dan ketersediaan bahan bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D–T unggul mutlak pada generasi pertama karena penampang lintang terbesar di suhu terendah (~15 keV).</li>
    <li>D–D bebas tritium awal namun butuh kondisi ~100× lebih sulit.</li>
    <li>D–³He dan p–¹¹B merupakan target jangka panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reaktivitas puncak: D–T ≫ D–³He lebih besar dari D–D lebih besar dari p–¹¹B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan suhu optimal T_opt, Q-value, dan fraksi bermuatan. 2. Tentukan ketersediaan sumber daya (D dari air laut, T dari Li-6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam rentang suhu 10–20 keV, reaktivitas ⟨σv⟩ reaksi D–T sekitar 100 kali lebih tinggi dibandingkan reaksi D–D dan lebih dari 1.000 kali lebih tinggi dari D–³He. Latihan: reaksi mana yang memiliki Q-value tunggal tertinggi di antara D–T, D–D, dan D–³He? (Kunci: D–³He dengan Q = 18,3 MeV). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai fusi astrofisika p–p atau siklus CNO di bintang (di cabang Astrofisika).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka pembiakan bahan bakar tritium di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa reaksi dengan Q-value tertinggi (D–³He) otomatis merupakan reaksi termudah untuk diwujudkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Ketersediaan Bahan Bakar Deuterium dan Pembiakan Tritium</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan kelimpahan deuterium di air laut, peluruhan radioaktif tritium (12,32 tahun), serta siklus tertutup pembiakan tritium dari selimut litium (TBR lebih dari 1).</p>

  <details>
  <summary><h3>A. Deuterium: Cadangan Energi Jutaan Tahun di Air Laut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa deuterium per liter air dan setara energi batu bara/minyaknya. Fokus subbab: Menghitung kandungan energi fusi deuterium yang terdapat di dalam satu liter air laut biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sekitar 1 dari 6.420 atom hidrogen di air laut adalah deuterium (~33 mg D per liter air).</li>
    <li>Mudah diekstraksi dengan biaya energi sangat kecil.</li>
    <li>Cukup memasok kebutuhan energi manusia jutaan tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelimpahan D ≈ 0,0156% atom H ≈ 33 mg D / L air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah atom D dalam 1 L air (≈ 1,0 × 10²² atom). 2. Kalikan setengah jumlah atom (pasang D–D) atau penuh (D–T) dengan energi reaksi. 3. Bandingkan dengan nilai kalor bensin (~34 MJ/L).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam 1,0 liter air laut terkandung ~33 mg deuterium (~1,0 × 10²² inti D). Jika seluruhnya direaksikan dalam D–T, dilepas energi sekitar 1,0 × 10²² × 17,6 MeV × 1,602 × 10⁻¹³ ≈ 2,8 × 10¹⁰ J (≈ 28 GJ — setara energi ~800 liter bensin!). Latihan: berapa liter air laut yang mengandung 1,0 kg deuterium? (Kunci: 1.000 / 0,033 ≈ 30.300 liter ≈ 30 m³). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses rekayasa pabrik pemisahan air berat Girdler–Sulfide.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber pasokan bahan bakar D tanpa batas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa deuterium bersifat radioaktif berbahaya (deuterium adalah isotop stabil!).</p>

  </details>

  <details>
  <summary><h3>B. Tritium: Sifat Radioaktif dan Kelangkaan Alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju peluruhan stok tritium per tahun akibat waktu paruh 12,32 tahun. Fokus subbab: Mengulas peluruhan beta lemah tritium (t_{1/2} = 12,32 tahun) dan mengapa persediaan alami di bumi sangat terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tritium meluruh menjadi ³He + e⁻ + ν̄_e dengan energi beta rata-rata hanya 5,7 keV (tak mampu menembus kulit mati manusia).</li>
    <li>Karena t_{1/2} pendek, tidak ada cadangan geologis tritium alami.</li>
    <li>Pasokan komersial saat ini hanya puluhan kg (terutama dari reaktor CANDU).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>³H → ³He + e⁻ + ν̄_e (t_{1/2} = 12,32 thn; E_max = 18,6 keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung konstanta peluruhan λ = ln(2)/12,32 ≈ 0,0563 thn⁻¹. 2. Evaluasi kehilangan alami ~5,5% per tahun dari stok awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stok tritium 10,0 kg yang disimpan selama 1 tahun akan berkurang menjadi 10,0 × e^{−0,0563} ≈ 9,45 kg (kehilangan 550 gram per tahun murni akibat peluruhan radioaktif!). Latihan: berapa kg tritium yang tersisa dari 10,0 kg setelah 24,64 tahun (dua waktu paruh)? (Kunci: 2,50 kg). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penanganan keselamatan biologis air tritiated (HTO).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kewajiban mutlak selimut pembiak litium pada Subbab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa tritium memiliki radiasi gamma keras seperti Cs-137 (tritium hanya pemancar beta sangat lemah!).</p>

  </details>

  <details>
  <summary><h3>C. Pembiakan Tritium dari Litium (⁶Li dan ⁷Li)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan reaksi eksotermik ⁶Li(n, α)T terhadap reaksi endotermik ⁷Li(n, n'α)T. Fokus subbab: Menuliskan dua reaksi nuklir pembiakan tritium menggunakan neutron 14,1 MeV hasil fusi D–T di dalam selimut (breeding blanket).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neutron 14,1 MeV diserap oleh selimut litium menghasilkan tritium baru.</li>
    <li>⁶Li bereaksi dengan neutron lambat secara eksotermik (+4,78 MeV).</li>
    <li>⁷Li bereaksi dengan neutron cepat secara endotermik (−2,47 MeV) sambil tetap menyisakan satu neutron!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⁶Li + n → T + ⁴He + 4,78 MeV; ⁷Li + n → T + ⁴He + n' − 2,47 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi energi neutron (cepat atau sudah diperlambat). 2. Evaluasi Q-value tiap reaksi litium. 3. Hitung tambahan energi termal di selimut (menambah daya total ~20–27%!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu reaksi D–T menghasilkan 17,6 MeV; bila neutronnya ditangkap ⁶Li (+4,78 MeV), total energi yang dipanen di pembangkit naik menjadi 22,4 MeV per reaksi (+27% ekstra energi!). Latihan: mengapa reaksi ⁷Li sangat berharga bagi neraca neutron di dalam selimut? (Kunci: menghasilkan 1 tritium sambil TETAP mempertahankan 1 neutron keluar n'!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kimia keramik litium ortosilikat (Li₄SiO₄) atau paduan cair Pb–Li.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar definisi Tritium Breeding Ratio (TBR) di Subbab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh litium alam adalah ⁶Li (⁶Li hanya ~7,6%; mayoritas 92,4% adalah ⁷Li!).</p>

  </details>

  <details>
  <summary><h3>D. Tritium Breeding Ratio (TBR) dan Pengali Neutron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung margin minimum TBR yang dibutuhkan untuk mengimbangi peluruhan, kebocoran, dan start-up reaktor baru. Fokus subbab: Menetapkan syarat swasembada bahan bakar TBR lebih dari 1 (~1,05–1,15) serta peran pengali neutron Be atau Pb.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>TBR = (laju tritium diproduksi) / (laju tritium dibakar).</li>
    <li>Untuk mengganti kehilangan peluruhan (5,5%/thn), kebocoran pipa, dan kerugian blanket, diperlukan TBR lokal lebih dari 1,10.</li>
    <li>Pengali neutron (n, 2n) dari Be/Pb sangat membantu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TBR_target ≥ 1,05–1,15; pengali: ⁹Be + n → 2n + 2α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah neutron per reaksi fusi (1,0). 2. Kurangkan fraksi hilang akibat bukaan port/divertor (~20%). 3. Kalikan sisa dengan faktor pengali neutron Be/Pb untuk memastikan TBR bersih lebih dari 1,05.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila 20% permukaan dinding plasma dipakai lubang diagnostik/divertor (hanya 80% tertutup selimut) tanpa pengali neutron, TBR maksimum hanya 0,80 (gagal swasembada!). Dengan pengali neutron Be/Pb efektif 1,45, TBR menjadi 0,80 × 1,45 = 1,16 lebih dari 1,05 (berhasil!). Latihan: berapa faktor pengali neutron minimum agar TBR = 1,10 jika cakupan selimut hanya 75%? (Kunci: 1,10 / 0,75 ≈ 1,47). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan transport neutron 3D Monte Carlo selimut DEMO.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan tantangan besar rekayasa siklus bahan bakar fusi di luar fisika plasma.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa nilai TBR tepat 1,00 sudah cukup bagi pembangkit komersial (tidak ada margin untuk peluruhan dan kebocoran!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Kelayakan Siklus Tertutup D–T–Li</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan massa litium per hari untuk pembangkit fusi 1.000 MWt. Fokus subbab: Menyimpulkan bagaimana siklus D–T dengan pembiakan litium menyediakan energi setara jutaan tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk tiap 1 atom T (~3 u) dibutuhkan 1 atom ⁶Li (~6 u).</li>
    <li>Pembakaran ~254 g D–T/hari hanya membutuhkan ~300 g ⁶Li murni per hari (atau beberapa kg litium alam/hari!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 kg T ↔ 2 kg ⁶Li (rasio massa 2 : 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung laju konsumsi tritium per hari (≈ 152 g/hari untuk 1.000 MWt). 2. Kalikan rasio massa 6/3 = 2 untuk mendapat kebutuhan ⁶Li murni (~304 g/hari).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu pembangkit fusi 1.000 MWt hanya membutuhkan sekitar 111 kg ⁶Li murni per tahun (setara kurang dari 1,5 ton litium alam per tahun, atau sekitar kandungan satu baterai mobil listrik kecil!). Latihan: berapa gram ⁶Li murni yang dibutuhkan untuk membakar 50 gram tritium? (Kunci: 100 gram ⁶Li). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persaingan pasar litium global untuk baterai kendaraan listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka fisika penampang lintang serta puncak Gamow di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa reaktor fusi membutuhkan jutaan ton litium setiap tahun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penampang Lintang Fusi σ(E) dan Puncak Gamow</h2></summary>

<p><strong>Catatan:</strong> Menganalisis ketergantungan drastis penampang lintang σ(E) terhadap energi tumbukan melalui faktor terobosan kuantum Gamow dan resonansi inti ⁵He*.</p>

  <details>
  <summary><h3>A. Definisi Penampang Lintang σ dan Faktor Astrofisika S(E)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan σ(E) = [S(E)/E] exp(−√(E_G / E)) dan memahami makna masing-masing suku. Fokus subbab: Memisahkan ketergantungan cepat eksponensial Coulomb dari dinamika inti kuat melalui faktor S(E).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi Gamow E_G = (πα Z₁Z₂)² (2μc²).</li>
    <li>Faktor 1/E berasal dari panjang gelombang de Broglie (λ²).</li>
    <li>Eksponensial exp(−√(E_G/E)) adalah probabilitas terobosan kuantum WKB penghalang Coulomb.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ(E) = (S(E) / E) exp(−√(E_G / E)); E_G = (π α Z₁ Z₂)² (2 μ c²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung massa tereduksi μ = m₁m₂/(m₁+m₂). 2. Evaluasi energi Gamow E_G memakai α ≈ 1/137,036. 3. Hitung eksponen −√(E_G/E) pada energi pusat massa E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk reaksi D–T (μ ≈ 1,20 u ≈ 1.118 MeV/c², Z₁ = Z₂ = 1), nilai E_G = (π/137,036)² × 2 × 1.118 ≈ 1,18 MeV (1.180 keV). Pada E = 10 keV, faktor terobosannya exp(−√118) ≈ exp(−10,86) ≈ 1,9 × 10⁻⁵! Latihan: hitung E_G untuk reaksi D–D (μ ≈ 0,938 GeV/c²). (Kunci: ≈ 0,986 MeV = 986 keV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan faktor pra-eksponensial terobosan Coulomb secara integral penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung laju reaksi terintegrasi Maxwellian di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa faktor terobosan bernilai 1 sebelum energi mencapai tinggi penghalang Coulomb klasik.</p>

  </details>

  <details>
  <summary><h3>B. Resonansi ⁵He* dan Mengapa σ(D–T) Mencapai 5 Barn</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan puncak σ(D–T) (~5 barn) terhadap σ(D–D) (~0,1 barn). Fokus subbab: Menjelaskan lonjakan luar biasa penampang lintang D–T (~5 barn di E ≈ 64 keV CM / 107 keV lab) akibat resonansi keadaan tereksitasi inti ⁵He*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi D–T kebetulan membentuk inti majemuk tak-stabil ⁵He* tepat di dekat energi reaksi, mendongkrak faktor S(E) sekitar 100× lebih besar dari D–D dan D–³He.</li>
    <li>Inilah anugerah fisika inti yang membuat fusi terestrial mungkin!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_max(D–T) ≈ 5,0 barn pada E_CM ≈ 64 keV (E_lab ≈ 107 keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi energi pusat massa ke kerangka lab dengan E_lab = E_CM × (m_D + m_T)/m_T. 2. Identifikasi nilai puncak σ = 5,0 × 10⁻²⁸ m².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada E_CM = 64 keV, jika inti deuterium menumbuk target tritium diam, energi lab deuteron adalah 64 × (2 + 3)/3 ≈ 107 keV, mencapai penampang lintang raksasa ~5,0 barn (dibanding D–D yang hanya ~0,01–0,09 barn!). Latihan: berapa meter persegi nilai 5,0 barn itu? (Kunci: 5,0 × 10⁻²⁸ m²). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameterisasi R-matrix Bosch–Hale secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa reaktor fusi generasi pertama seluruhnya memilih D–T.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur energi pusat massa (64 keV) dengan energi berkas lab (107 keV) saat membaca grafik penampang lintang.</p>

  </details>

  <details>
  <summary><h3>C. Perkalian Ekor Maxwell–Boltzmann dan Faktor Terobosan (Puncak Gamow)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi puncak Gamow E_0 = [(E_G (k_B T)²)/4]^{1/3} pada suhu plasma T. Fokus subbab: Menunjukkan bagaimana pertemuan kurva menurun e^{−E/kT} dan kurva menanjak e^{−√(E_G/E)} membentuk jendela energi sempit (Puncak Gamow).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian besar reaksi fusi TIDAK terjadi pada energi rata-rata k_B T, melainkan pada ekor berenergi lebih tinggi di sekitar E₀ (umumnya 3–5 × k_B T).</li>
    <li>Lebar jendela efektifnya Δ = 4 √(E₀ k_B T / 3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E₀ = ( E_G (k_B T)² / 4 )^{1/3}; Δ = 4 √(E₀ k_B T / 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan E_G (keV) dan suhu plasma k_B T (keV). 2. Evaluasi E₀ = (E_G (k_B T)² / 4)^{1/3}. 3. Hitung lebar jendela Gamow Δ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk plasma D–T (E_G = 1.180 keV) pada suhu T = 10 keV, diperoleh E₀ = (1.180 × 100 / 4)^{1/3} = (29.500)^{1/3} ≈ 30,9 keV (lebih dari 3× suhu rata-rata plasma!). Lebar jendelanya Δ ≈ 4√(30,9×10/3) ≈ 40,6 keV. Latihan: hitung E₀ untuk D–T pada suhu T = 20 keV. (Kunci: (118.000)^{1/3} ≈ 49,0 keV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpangan distribusi Maxwellian akibat ekor elektron cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci integrasi laju reaksi ⟨σv⟩ pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa seluruh reaksi fusi dalam plasma 15 keV terjadi oleh tumbukan ion tepat berenergi 15 keV.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Puncak Gamow D–T vs D–D vs D–³He</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi E₀ untuk D–³He (Z₁Z₂ = 2) pada suhu T = 15 keV. Fokus subbab: Menilai mengapa reaksi ber-Z lebih tinggi memiliki puncak Gamow di energi jauh lebih tinggi sehingga makin tertekan oleh e^{−E₀/kT}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena E_G ∝ (Z₁Z₂)², pada D–³He nilai E_G empat kali lebih besar dari D–T.</li>
    <li>Akibatnya jendela Gamow bergeser naik sebesar 4^{1/3} ≈ 1,59 kali lipat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E₀(D–³He) / E₀(D–T) ≈ 4^{1/3} ≈ 1,59.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio muatan kuadrat (Z₁Z₂)². 2. Perhitungkan sedikit beda massa tereduksi μ. 3. Ambil pangkat 1/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada suhu sama T = 15 keV, reaksi D–T memuncak di E₀ ≈ 40,5 keV sedangkan D–³He memuncak di sekitar ~64 keV (suhu jauh lebih panas diperlukan agar populasi ekor di 64 keV cukup padat!). Latihan: bila Z₁Z₂ = 5 (p–¹¹B), sekitar berapa kali lebih besar E_G-nya dibanding D–T (abaikan beda massa)? (Kunci: 5² = 25 kali). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi screening elektron bintang (plasma sangat padat).</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi hambatan eksponensial terhadap bahan bakar aneutronik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa E₀ berbanding lurus langsung dengan Z₁Z₂ (sebanding (Z₁Z₂)^{2/3}!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Implikasi Praktis Kurva σ(E)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa tumbukan elastis Coulomb (hamburan) ribuan kali lebih mungkin terjadi dibanding fusi. Fokus subbab: Merangkum mengapa reaktor fusi tidak dapat dioperasikan hanya dengan menembakkan berkas deuteron dingin ke target padat tritium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel berkas yang menembak target padat hampir seluruhnya kehilangan energi lewat tumbukan elektron (stopping power) sebelum sempat berfusi.</li>
    <li>Oleh sebab itu bahan bakar harus dipanaskan menjadi plasma termal!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_hamburan(Coulomb) ≈ 10³–10⁴ × σ_fusi(D–T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan peluang reaksi fusi sebelum ion berhenti di target padat (~10⁻⁵) terhadap energi panas yang disuntikkan. 2. Simpulkan mengapa konsep *beam-solid target* gagal mencapai Q lebih dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menembakkan berkas deuteron 100 keV ke target padat tritium memang menghasilkan neutron fusi (mesin generator neutron laboratorium!), tetapi efisiensi energinya kurang dari 10⁻³ — tidak pernah bisa menjadi pembangkit listrik netto! Latihan: berapa kali lipat energi keluar vs masuk pada generator neutron target padat tipikal (Q ≈ 10⁻⁴)? (Kunci: rugi energi 10.000× lipat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fusi berkas-plasma hangat (two-component torus).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka perhitungan reaktivitas ⟨σv⟩ di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menembakkan akselerator 100 keV ke es tritium sudah cukup menghasilkan listrik fusi netto.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Reaktivitas Termal ⟨σv⟩ dan Laju Reaksi Fusi</h2></summary>

<p><strong>Catatan:</strong> Mengintegralkan produk penampang lintang dan kecepatan relatif σ(v)·v di atas distribusi Maxwell–Boltzmann untuk memperoleh laju reaksi per volume f = n₁n₂⟨σv⟩.</p>

  <details>
  <summary><h3>A. Integral Reaktivitas ⟨σv⟩ atas Distribusi Maxwell–Boltzmann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan laju reaksi volumetrik f = n₁ n₂ ⟨σv⟩ dan kasus spesial bahan bakar sejenis (1/2)n²⟨σv⟩. Fokus subbab: Mendefinisikan parameter reaktivitas ⟨σv⟩ sebagai rata-rata termal pada suhu ion T_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk dua spesies berbeda (D dan T): f = n_D n_T ⟨σv⟩.</li>
    <li>Jika total kepadatan n = n_D + n_T dengan campuran optimum 50:50 (n_D = n_T = n/2), maka f = (1/4)n²⟨σv⟩.</li>
    <li>Untuk spesies identik (D–D) wajib faktor 1/2 agar tak menghitung ganda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_DT = n_D n_T ⟨σv⟩ = (1/4) n² ⟨σv⟩; f_DD = (1/2) n_D² ⟨σv⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah spesies reaktan berbeda (D–T) atau identik (D–D). 2. Evaluasi konsentrasi masing-masing (untuk 50:50, n_D = n_T = n/2). 3. Kalikan dengan nilai ⟨σv⟩ (m³/s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma D–T 50:50 dengan total kepadatan ion n = 1,0 × 10²⁰ m⁻³ dan suhu T = 15 keV (⟨σv⟩ ≈ 2,7 × 10⁻²² m³/s), laju reaksi volumetriknya adalah f = 0,25 × (10²⁰)² × 2,7 × 10⁻²² ≈ 6,75 × 10¹⁷ reaksi/(m³·s). Latihan: berapa kali lipat laju reaksi fusi naik jika kepadatan ion digandakan 2 kali pada suhu tetap? (Kunci: 2² = 4 kali lipat). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan integral numerik parameterisasi Bosch–Hale.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung menghitung densitas daya fusi di Subbab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/4 untuk campuran D–T 50:50 (menulis n²⟨σv⟩ saja → salah 4 kali lipat!).</p>

  </details>

  <details>
  <summary><h3>B. Rapat Daya Fusi P_f / V dan Optimasi Suhu via ⟨σv⟩ / T²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ketergantungan P_f/V ∝ (β B²)² [⟨σv⟩ / T²]. Fokus subbab: Membuktikan mengapa dalam reaktor bermedan magnet tetap (βB² konstan), daya fusi maksimum tercapai di sekitar T ≈ 14–15 keV, bukan di puncak ⟨σv⟩ (~65 keV)!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena tekanan plasma p = 2nk_B T dibatasi oleh tekanan magnetik B²/(2μ₀) (parameter β konstan), maka n ∝ B²/T.</li>
    <li>Substitusi ke f ∝ n²⟨σv⟩ menghasilkan daya fusi sebanding dengan ⟨σv⟩/T²!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_f / V = (1/4) n² ⟨σv⟩ E_f ∝ β² B⁴ ( ⟨σv⟩ / T² ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti n dengan p/(2k_B T) ∝ βB²/T. 2. Kuadratkan n menjadi ∝ β²B⁴/T². 3. Cari suhu yang memaksimalkan kurva ⟨σv⟩/T² (~14–15 keV untuk D–T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 15 keV, ⟨σv⟩ ≈ 2,7 × 10⁻²² m³/s dan rasio ⟨σv⟩/T² ≈ 1,2 × 10⁻²⁴ m³/(s·keV²). Di T = 65 keV meski ⟨σv⟩ puncak ~8,9 × 10⁻²² m³/s (3,3× lebih besar), rasio ⟨σv⟩/T² merosot drastis ke 0,21 × 10⁻²⁴ m³/(s·keV²) (turun ~5,7×!). Latihan: Bandingkan nilai relatif ⟨σv⟩/T² pada T = 20 keV (⟨σv⟩ ≈ 4,2×10⁻²²) terhadap T = 65 keV (⟨σv⟩ ≈ 8,9×10⁻²²). (Kunci: 1,05×10⁻²⁴ vs 0,21×10⁻²⁴ → 5,0× lebih tinggi pada 20 keV!). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas stabilitas MHD β (batas Troyon, di Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa ITER beroperasi di T ≈ 15 keV, bukan 65 keV.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu optimum reaktor tokamak sama dengan suhu puncak kurva ⟨σv⟩ (~65 keV).</p>

  </details>

  <details>
  <summary><h3>C. Nilai Numerik ⟨σv⟩ D–T pada T = 10, 15, 20, dan 50 keV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat daya fusi (MW/m³) pada kepadatan n = 1,0 × 10²⁰ m⁻³. Fokus subbab: Menyediakan acuan cepat angka reaktivitas D–T untuk taksiran perhitungan daya fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai tipikal D–T: 10 keV (~1,1 × 10⁻²² m³/s).</li>
    <li>15 keV (~2,7 × 10⁻²² m³/s).</li>
    <li>20 keV (~4,2 × 10⁻²² m³/s).</li>
    <li>50 keV (~8,5 × 10⁻²² m³/s).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_f/V = f × 17,6 MeV × 1,602 × 10⁻¹³ J/MeV = f × 2,82 × 10⁻¹² W/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil nilai ⟨σv⟩ sesuai suhu plasma. 2. Hitung f = (1/4)n²⟨σv⟩. 3. Kalikan dengan 2,82 × 10⁻¹² J per reaksi untuk memperoleh W/m³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 1,0 × 10²⁰ m⁻³ dan T = 15 keV (f = 6,75 × 10¹⁷ m⁻³s⁻¹), rapat daya fusi adalah P_f/V = 6,75 × 10¹⁷ × 2,82 × 10⁻¹² ≈ 1,90 × 10⁶ W/m³ = 1,90 MW/m³. Latihan: hitung total daya fusi pada volume plasma 800 m³ jika rapat daya rata-rata 0,625 MW/m³. (Kunci: 500 MW, sekelas ITER!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan faktor profil radial n(r) dan T(r) yang memuncak di pusat plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pokok evaluasi daya alfa di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa kepadatan dan suhu inti tokamak lebih tinggi dari nilai rata-rata volume.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan ⟨σv⟩ D–T vs D–D pada Suhu 15 keV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio daya fusi D–T terhadap D–D pada kepadatan dan suhu sama. Fokus subbab: Memperlihatkan jurang dua orde magnitudo antara reaktivitas D–T dan D–D di suhu operasi reaktor magnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada T = 15 keV, ⟨σv⟩_DD hanya sekitar ~2 × 10⁻²⁴ m³/s (sekitar 135× lebih kecil dari D–T!).</li>
    <li>Ditambah Q-value D–D ~5× lebih kecil, membuat densitas daya D–D ratusan kali lebih rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_f(D–T) / P_f(D–D) ≈ 300–500× pada T = 15 keV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai ⟨σv⟩ masing-masing. 2. Kalikan rasio faktor 1/4 vs 1/2 dan rasio energi 17,6 vs 3,65 MeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 15 keV dan kepadatan sama, D–D memiliki faktor 1/2 (dua kali D–T 1/4) namun ⟨σv⟩ ~135× lebih kecil dan Q ~4,8× lebih kecil. Rasio total daya D–T / D–D ≈ 135 × 4,8 / 2 ≈ 324 kali lipat! Latihan: berapa kali lebih rendah daya fusi D–D pada volume dan n yang sama dibanding 500 MW D–T? (Kunci: hanya sekitar ~1,5 MW!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema fusi D–D terkatalisis suhu sangat tinggi ( lebih dari 50 keV).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa seluruh fasilitas reaktor fusi dekat komersial memilih D–T.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa reaksi D–D hanya 2–3 kali lebih lambat daripada D–T.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Sensitivitas Laju Reaksi terhadap Perubahan Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi lonjakan daya fusi ketika suhu plasma dinaikkan dari 10 keV ke 15 keV. Fokus subbab: Menunjukkan bahwa di sekitar T = 10–15 keV, laju reaksi D–T tumbuh kira-kira sebanding T² hingga T³.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di antara 10 dan 15 keV, ⟨σv⟩ naik dari 1,1 ke 2,7 × 10⁻²² m³/s (faktor 2,45×).</li>
    <li>Sangat menguntungkan namun juga menuntut kontrol ketat terhadap lonjakan termal (thermal runaway).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨σv⟩(15 keV) / ⟨σv⟩(10 keV) ≈ 2,45.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca ⟨σv⟩ pada kedua suhu. 2. Hitung rasio. 3. Perhatikan kesesuaian dengan eksponen empiris ~T^{2,2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan suhu plasma D–T sebesar 50% (dari 10 ke 15 keV) pada kepadatan n tetap langsung melonjakkan daya fusi sebesar ~145% (hampir 2,5 kali lipat!). Latihan: bila suhu dinaikkan dari 15 ke 20 keV, berapa persen kenaikan ⟨σv⟩ (2,7 → 4,2 × 10⁻²²)? (Kunci: +55,6%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stabilitas umpan balik termal penuh (burn control).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka neraca energi, Bremsstrahlung, serta kriteria Lawson di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa daya fusi tetap konstan terhadap perubahan suhu di sekitar 10–15 keV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kerugian Radiasi Bremsstrahlung dan Kriteria Lawson</h2></summary>

<p><strong>Catatan:</strong> Menurunkan neraca daya plasma (pemanasan alfa vs konduksi vs Bremsstrahlung) untuk memperoleh kriteria Lawson nτ_E dan triple product nTτ_E.</p>

  <details>
  <summary><h3>A. Radiasi Bremsstrahlung dan Ketergantungannya pada Z_eff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi P_B/V = C_B n_e² Z_eff √T_e dan menjelaskan batas suhu penyalaan ideal. Fokus subbab: Menghitung kerugian daya radiasi akibat pengereman elektron saat melintas di dekat ion bermuatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bremsstrahlung tidak dapat diserap kembali oleh plasma tipis optis sehingga langsung hilang ke dinding.</li>
    <li>Sebanding dengan n_e², √T_e, dan muatan efektif pengotor Z_eff.</li>
    <li>Bahkan pengotor tungsten 0,01% sangat berbahaya!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_B / V ≈ 5,35 × 10⁻³⁷ n_e² Z_eff √(T_e[keV]) [W/m³].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Z_eff = Σ n_i Z_i² / n_e. 2. Substitusi n_e (m⁻³) dan √T_e (keV^{1/2}). 3. Bandingkan P_B/V terhadap daya pemanasan alfa P_α/V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma D–T murni (Z_eff = 1), n_e = 1,0 × 10²⁰ m⁻³, dan T = 15 keV, rugi Bremsstrahlung adalah P_B/V = 5,35 × 10⁻³⁷ × 10⁴⁰ × 1 × √15 ≈ 20,7 kW/m³ (hanya ~5,5% dari P_α/V = 380 kW/m³!). Bila Z_eff melonjak menjadi 10 akibat pengotor berat, rugi Bremsstrahlung menjadi 207 kW/m³ ( lebih dari 50% P_α!). Latihan: berapa kW/m³ rugi Bremsstrahlung bila T naik ke 25 keV pada Z_eff = 1 dan n_e = 10²⁰ m⁻³? (Kunci: 5,35 × 5 = 26,8 kW/m³). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas radiasi garis ikat pengotor (line radiation) dan radiasi siklotron elektron.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan suhu penyalaan minimum ideal (~4,3 keV untuk D–T) pada Subbab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dampak destruktif sedikit pengotor logam berat (Fe, W) terhadap nilai Z_eff plasma.</p>

  </details>

  <details>
  <summary><h3>B. Suhu Penyalaan Ideal (Ideal Ignition Temperature)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai T_ig,ideal ≈ 4,3 keV untuk D–T dan ~35–40 keV untuk D–D. Fokus subbab: Mencari suhu minimum di mana pemanasan diri partikel alfa P_α tepat mengimbangi rugi Bremsstrahlung P_B (bahkan jika waktu pengurungan τ_E = ∞!).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena P_α ∝ n²⟨σv⟩ dan P_B ∝ n²√T, faktor kepadatan n² saling menghapus.</li>
    <li>Menghasilkan syarat mutlak independen dari n.</li>
    <li>Untuk D–T tercapai di T ≈ 4,3 keV, sedangkan D–D butuh ~35 keV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_α(T_ig) = P_B(T_ig) ⇒ T_ig(D–T) ≈ 4,3 keV; T_ig(D–D) ≈ 36 keV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setarakan (1/4)n²⟨σv⟩E_α = C_B n² Z_eff √T. 2. Hapus n². 3. Selesaikan untuk T secara numerik atau grafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di bawah suhu 4,3 keV, plasma D–T TIDAK AKAN pernah bisa menyala sendiri (ignition) betapapun sempurna isolasi pengurungannya (τ_E → ∞), karena rugi radiasi Bremsstrahlung selalu mengalahkan pemanasan alfa! Latihan: mengapa adanya pengotor yang menaikkan Z_eff = 2 otomatis menaikkan suhu penyalaan ideal? (Kunci: karena garis P_B berlipat dua sehingga berpotongan dengan kurva curam P_α pada T lebih tinggi). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan rugi radiasi siklotron (relevan di T lebih dari 30 keV).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka neraca daya lengkap konduksi di Subbab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa menaikkan kepadatan plasma n akan membantu menembus suhu penyalaan ideal (n² saling menghapus!).</p>

  </details>

  <details>
  <summary><h3>C. Waktu Pengurungan Energi τ_E dan Kriteria Lawson (nτ_E)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung τ_E dari energi termal total plasma W = 3 n k_B T V dan daya hilang P_loss. Fokus subbab: Mendefinisikan τ_E = W / P_loss dan menurunkan batas minimum produk kepadatan–waktu pengurungan nτ_E.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk penyalaan murni (ignition), pemanasan alfa P_α harus menyamai rugi konduksi P_loss = 3nk_B T/τ_E (bila Bremsstrahlung kecil).</li>
    <li>Menghasilkan batas bawah Lawson nτ_E ≥ 12 k_B T / (⟨σv⟩ E_α).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_E = W / P_loss; Ignition (D–T): n τ_E ≥ 1,5 × 10²⁰ m⁻³·s (pada T ≈ 26 keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis energi termal plasma 3nk_B T (elektron 3/2 + ion 3/2). 2. Setarakan (1/4)n²⟨σv⟩E_α ≥ 3nk_B T / τ_E. 3. Pecahkan untuk nτ_E ≥ 12 k_B T / (⟨σv⟩ E_α).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma berkerapatan n = 1,0 × 10²⁰ m⁻³, agar memenuhi nτ_E ≥ 1,5 × 10²⁰ m⁻³·s, waktu pengurungan energi harus minimal τ_E ≥ 1,5 s. Pada kepadatan ITER (10²⁰ m⁻³), targetnya τ_E ≈ 3,0–3,7 s. Latihan: bila sebuah mesin fusi inersia memiliki waktu pengurungan sangat singkat τ_E = 10⁻¹⁰ s (0,1 ns), berapa kepadatan minimum n yang diperlukan? (Kunci: n ≥ 1,5 × 10³⁰ m⁻³ — sekitar seribu kali kerapatan padat!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum skala empiris IPB98(y,2) secara mendalam (dibahas pada Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi parameter triple product nTτ_E di Subbab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar antara waktu pengurungan energi τ_E dan lama durasi pulsa operasi reaktor (pulsa bisa ratusan detik sementara τ_E hanya ~3 detik!).</p>

  </details>

  <details>
  <summary><h3>D. Triple Product Lawson: n T τ_E ≥ 3 × 10²¹ keV·s·m⁻³</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai nTτ_E suatu mesin fusi dan membandingkannya dengan ambang ITER (Q = 10). Fokus subbab: Mengalikan kedua sisi kriteria Lawson dengan T untuk menghasilkan metrik universal kinerja reaktor fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan mengalikan T, sisi kanan menjadi ∝ T²/⟨σv⟩ yang memuncak minimum tepat di suhu operasi optimum T ≈ 14–15 keV.</li>
    <li>Untuk penyalaan D–T dibutuhkan ~3–5 × 10²¹ keV·s·m⁻³ (sekitar 3 × 10²¹ pada target ITER Q = 10!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n T τ_E ≥ 12 T² / (⟨σv⟩ E_α); Target ITER (Q=10): lebih dari 3 × 10²¹ keV·s·m⁻³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan kepadatan n (m⁻³), suhu T (keV), dan waktu pengurungan τ_E (s). 2. Bandingkan dengan ambang 3 × 10²¹ keV·s·m⁻³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada parameter referensi ITER: n = 1,0 × 10²⁰ m⁻³, T = 10 keV (atau 15 keV), dan τ_E = 3,0 s, diperoleh triple product nTτ_E = 10²⁰ × 10 × 3,0 = 3,0 × 10²¹ keV·s·m⁻³ — tepat di ambang target Q = 10! (Pada T = 15 keV, nilainya 4,5 × 10²¹!). Latihan: hitung triple product sebuah mesin eksperimen dengan n = 0,8 × 10²⁰ m⁻³, T = 12 keV, dan τ_E = 0,5 s. (Kunci: 4,8 × 10²⁰ keV·s·m⁻³ — sekitar 16% ambang ITER). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail profil radial tekanan n(r)T(r).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur utama membandingkan seluruh eksperimen tokamak dan laser dunia.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan T dalam Kelvin dengan ambang 3 × 10²¹ (wajib keV!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbedaan Scientific Breakeven (Q=1), ITER (Q=10), dan Ignition (Q=∞)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya alfa P_α dan daya pemanas eksternal P_heat dari nilai Q = P_fusion / P_heat. Fokus subbab: Membedakan ketiga tonggak pencapaian energi dalam sejarah penelitian fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Q = 1 (breakeven ilmiah): daya fusi sama dengan daya pemanas luar (P_α hanya 20%!).</li>
    <li>Q = 10 (ITER): 500 MW fusi dari 50 MW pemanas (P_α = 100 MW = 2× P_heat!).</li>
    <li>Q = ∞ (ignition): P_heat = 0, menyala sendiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q = P_fusion / P_heat = 5 P_α / P_heat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai target Q. 2. Hitung P_heat = P_fusion / Q. 3. Hitung P_α = 0,20 × P_fusion. 4. Hitung fraksi pemanasan diri f_α = P_α / (P_α + P_heat) = Q / (Q + 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ambang break-even ilmiah Q = 1 (P_fus = P_heat), daya pemanas eksternal masih memasok mayoritas pemanasan karena P_α = 0,2 P_heat; sedangkan pada Q = 25 (konsep pembangkit komersial), P_α = 5 P_heat sehingga api fusi hampir mandiri penuh (Q = ∞ saat ignition). Latihan: Jika suatu mesin uji hipotetis mencapai P_fus = 120 MW dengan P_heat = 60 MW, berapa nilai Q dan posisi rezimnya dibanding ambang break-even Q = 1? (Kunci: Q = 2,0; di atas break-even ilmiah namun belum burning plasma). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas engineering gain Q_eng yang memasukkan efisiensi turbin listrik (~35%).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka perbandingan Magnetic vs Inertial Confinement pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa pada Q = 1 plasma sudah menghasilkan listrik bersih ke jaringan (Q_eng masih jauh di bawah 1!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kurungan Magnetik dan Kurungan Inersia: Prinsip Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan dua paradigma utama kurungan plasma fusi secara fisis (tanpa mendalami arsitektur rinci tokamak yang dibahas di Buku 21 atau rekayasa driver laser di Buku 22).</p>

  <details>
  <summary><h3>A. Mengapa Plasma Fusi Tidak Dapat Disentuh Dinding Padat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keharusan fisis kurungan non-kontak bagi plasma termonuklir. Fokus subbab: Perhitungan gradien suhu dan laju pendinginan konduktif bila plasma 15 keV menyentuh dinding logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu plasma 10–20 keV setara lebih dari 100 juta K.</li>
    <li>Dinding padat meleleh di kisaran 1.500–3.700 K.</li>
    <li>Kontaminasi pengotor Z tinggi akibat erosi dinding meningkatkan Bremsstrahlung secara kuadratik.</li>
    <li>Dua solusi fisis ialah kurungan magnetik dan kurungan inersia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T (suhu plasma, keV; 1 keV ≈ 1,160 × 10⁷ K), Z (nomor atom pengotor), P_rad ∝ n_e² Z_eff √T_e (berpangkat satu terhadap Z_eff pada n_e tetap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio suhu plasma terhadap titik leleh tungsten (3.695 K) adalah (T / T_leleh). Efek pendinginan pengotor Z_eff = Σ n_i Z_i² / n_e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Plasma T = 20 keV memiliki suhu 20 × 1,160 × 10⁷ K = 2,32 × 10⁸ K, sekitar 62.800 kali lebih panas daripada titik leleh tungsten (3.695 K). Latihan: Hitung suhu dalam kelvin untuk plasma 12 keV dan rasionya terhadap titik leleh tungsten 3.695 K. (Kunci: 1,39 × 10⁸ K; ≈ 37.670×). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi plasma termal yang dalam kontak langsung tanpa lapisan batas divertor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas energi radiasi Bab 6 dengan pilihan konsep kurungan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dinding cukup dilapisi keramik tahan panas untuk menahan plasma 100 juta K secara kontak langsung.</p>

  </details>

  <details>
  <summary><h3>B. Spektrum Kepadatan dan Waktu Kurungan: MCF vs ICF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kedua pendekatan pada bidang n–τ produk triple Lawson yang sama. Fokus subbab: Perbandingan orde besaran n dan τ pada kurungan magnetik (MCF) versus kurungan inersia (ICF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MCF bekerja pada kepadatan rendah (~10²⁰ m⁻³) dan waktu kurungan detik.</li>
    <li>ICF bekerja pada kepadatan ekstrem (~10³¹ m⁻³) dan waktu kurungan nanodetik/pikodetik.</li>
    <li>Keduanya menarget produk nTτ_E ≈ 3 × 10²¹ keV·s·m⁻³.</li>
    <li>Faktor pembeda utama ialah mekanisme gaya penahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n (m⁻³), τ_E (detik), nτ_E (m⁻³·s), MCF (Magnetic Confinement Fusion), ICF (Inertial Confinement Fusion).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat Lawson D–T pada T ≈ 15 keV: n τ_E ≥ 2 × 10²⁰ m⁻³·s. Untuk MCF, τ_E ≈ 2 × 10²⁰ / n; untuk ICF, n ≈ 2 × 10²⁰ / τ_d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ITER (MCF), n ≈ 10²⁰ m⁻³ dan τ_E ≈ 3 s menghasilkan nτ_E = 3 × 10²⁰ m⁻³·s (nTτ_E ≈ 3 × 10²¹ keV·s·m⁻³). Latihan: Jika sebuah kapsul ICF memiliki waktu bongkar inersia τ_d = 10⁻¹⁰ s, berapa kepadatan minimum n yang dibutuhkan agar nτ_d mencapai 2 × 10²⁰ m⁻³·s? (Kunci: 2 × 10³⁰ m⁻³). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi orde besaran; profil suhu dan kepadatan spasial aktual membutuhkan faktor koreksi bentuk.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kriteria Lawson Bab 6 langsung ke parameter operasional MCF dan ICF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kerapatan plasma fusi selalu sama seperti gas atmosfer (2,5 × 10²⁵ m⁻³).</p>

  </details>

  <details>
  <summary><h3>C. Gaya Lorentz dan Tekanan Magnetik dalam Kurungan Magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan parameter efisiensi kurungan β dan batas tekanan magnetik dasar. Fokus subbab: Keseimbangan tekanan plasma p = nk_B T terhadap tekanan magnetik B²/(2μ₀) dan definisi parameter β.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya Lorentz F = q(v × B) melingkarkan ion dan elektron di sepanjang garis medan.</li>
    <li>Tekanan magnetik p_B = B² / (2μ₀).</li>
    <li>Parameter β = p / p_B mengukur efisiensi pemakaian medan magnet.</li>
    <li>Daya fusi berskala P_F ∝ β² B⁴ V_p.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B (medan magnet, T), μ₀ = 4π × 10⁻⁷ N/A², p = Σ n_j k_B T_j (Pa), β = 2μ₀p / B² (tanpa satuan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p_B = B² / (2μ₀). Dengan p = n_e k_B T_e + n_i k_B T_i ≈ 2 n k_B T (plasma D–T netral T_e = T_i), diperoleh β = 4μ₀ n k_B T / B².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan magnet B = 5,3 T memberi tekanan magnetik p_B = 5,3² / (2 × 4π × 10⁻⁷) ≈ 1,12 × 10⁷ Pa (11,2 MPa ≈ 110 atm). Jika tekanan plasma p = 0,3 MPa, maka β ≈ 0,027 (2,7%). Latihan: Hitung tekanan magnetik pada B = 10 T dan tekanan plasma bila β = 0,03. (Kunci: p_B ≈ 3,98 × 10⁷ Pa = 39,8 MPa; p ≈ 1,19 MPa). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Model MHD ideal; stabilitas nyata membatasi β maksimum di bawah nilai keseimbangan sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan fisika dasar menuju konsep tokamak di Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tekanan magnetik sebanding dengan B alih-alih B².</p>

  </details>

  <details>
  <summary><h3>D. Kompresi Inersia dan Kriteria Kepadatan–Jari-Jari (ρR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi bakar f_b dan parameter kurungan kerapatan–jari-jari ρR pada ICF. Fokus subbab: Konsep pembatasan inersia massa bahan bakar terhadap ekspansi termal selama waktu pembakaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam ICF tidak ada wadah magnet.</li>
    <li>Waktu kurungan dibatasi laju ekspansi suara c_s: τ_d ≈ R / (3c_s).</li>
    <li>Parameter kunci ialah areal density ρR (g/cm²).</li>
    <li>Fraksi bakar f_b ≈ ρR / (ρR + H_b) dengan H_b ≈ 6–7 g/cm² untuk D–T.</li>
    <li>Target khas ρR ≈ 3 g/cm² memberi f_b ≈ 30–33%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ (rapat massa, kg/m³ atau g/cm³), R (jari-jari bahan bakar terkompresi), f_b (fraksi bakar), H_b (konstanta bakar D–T ≈ 6 g/cm²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_b = ρR / (ρR + 6 g/cm²). Energi fusi dilepas E_fus = f_b × N_DT × 17,6 MeV, dengan 1 kg D–T mengandung sekitar 1,2 × 10²⁶ pasang reaksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika target D–T terkompresi mencapai ρR = 3 g/cm², fraksi bakar adalah f_b = 3 / (3 + 6) = 0,333 (33,3%). Latihan: Hitung fraksi bakar jika ρR ditingkatkan menjadi 6 g/cm² dan energi fusi yang dilepas dari 2 mg D–T (E_spesifik D–T penuh ≈ 338 MJ/mg). (Kunci: f_b = 0,50; E_fus ≈ 338 MJ). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus f_b sederhana mengabaikan efek self-heating gelombang pembakaran alfa dan asimetri implosi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran kurungan sebelum perbandingan energi bersih Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh 100% bahan bakar D–T habis terbakar dalam satu pulsa inersia.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Kelebihan, Tantangan, dan Indikator Kinerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai trade-off fisis antara operasi mendekati stasioner (MCF) dan operasi berpulsa (ICF). Fokus subbab: Sintesis kuantitatif perbedaan laju pulsa, efisiensi transfer energi, dan risiko teknologi antara MCF dan ICF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MCF unggul pada keberlanjutan pulsa panjang (lebih dari 300 s pada ITER) dan densitas energi dinding rendah.</li>
    <li>ICF menuntut frekuensi tembakan tinggi (5–15 Hz) untuk daya listrik komersial.</li>
    <li>Kedua paradigma tetap menghadapi tantangan fluks neutron 14,1 MeV.</li>
    <li>Perbandingan adil wajib memakai efisiensi dinding-ke-plasma.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_rep (frekuensi pulsa, Hz), E_target (energi fusi per pulsa, MJ), P_fus = f_rep × E_target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk daya termal fusi P_fus = 1.000 MW dengan energi per pulsa E_target = 200 MJ, frekuensi pulsa wajib adalah f_rep = P_fus / E_target = 5 Hz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reaktor ICF berdaya termal 2.000 MW yang menghasilkan 400 MJ per tembakan harus menembak f_rep = 2.000 / 400 = 5 kali per detik. Latihan: Jika E_target hanya 100 MJ per tembakan dan target P_fus = 1.500 MW, berapa frekuensi tembakan f_rep yang diperlukan? (Kunci: 15 Hz). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan daya termal fusi, belum memperhitungkan efisiensi driver laser atau pompa kriogenik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke analisis faktor penguatan energi Q pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan Q ilmiah kapsul ICF langsung dengan Q_eng pembangkit listrik tanpa faktor efisiensi driver.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Faktor Penguatan Energi Fusi Q, Penyalaan, dan Q Rekayasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara Q ilmiah (Q_sci), penyalaan mandiri (ignition), dan penguatan energi rekayasa (Q_eng).</p>

  <details>
  <summary><h3>A. Definisi Q Ilmiah (Q_sci) dan Break-Even Ilmiah (Q = 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Q_sci dan memaknai arti fisis ambang Q = 1. Fokus subbab: Hubungan antara daya fusi total P_fus dan daya pemanas eksternal P_heat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Q_sci = P_fus / P_heat.</li>
    <li>Pada Q = 1 daya fusi tepat sama dengan daya pemanas plasma (break-even ilmiah).</li>
    <li>Karena 80% energi D–T keluar sebagai neutron dan hanya 20% sebagai partikel alfa, P_α = 0,2 P_fus.</li>
    <li>Sehingga Q = 5 P_α / P_heat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_sci (tanpa satuan), P_fus (MW), P_heat (MW), P_α = 0,2 P_fus (MW untuk reaksi D–T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Q = P_fus / P_heat = 5 P_α / P_heat. Saat Q = 5, daya pemanas alfa P_α tepat menyamai daya pemanas eksternal P_heat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target ITER adalah P_fus = 500 MW dengan P_heat = 50 MW, sehingga Q = 500 / 50 = 10 dan P_α = 100 MW (dua kali lipat P_heat). Latihan: Pada mode steady-state ITER dengan Q = 5 dan P_heat = 70 MW, hitung P_fus dan P_α. (Kunci: P_fus = 350 MW; P_α = 70 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus P_α = 0,2 P_fus khusus untuk reaksi D–T (3,5 MeV / 17,6 MeV); berubah untuk D–D atau D–He-3.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan pembagian energi reaksi Bab 2 dengan metrik kinerja utama ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka Q = 1 berarti pembangkit sudah menghasilkan listrik bersih ke jaringan.</p>

  </details>

  <details>
  <summary><h3>B. Fraksi Pemanasan Alfa f_α dan Kondisi Burning Plasma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan plasma memasuki rezim plasma menyala (burning plasma). Fokus subbab: Definisi f_α sebagai rasio daya pemanas internal alfa terhadap total pemanasan plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total daya pemanas plasma P_tot = P_α + P_heat.</li>
    <li>Fraksi alfa f_α = P_α / (P_α + P_heat) = Q / (Q + 5).</li>
    <li>Burning plasma didefinisikan saat f_α ≥ 0,5 (Q ≥ 5).</li>
    <li>Pada Q = 10, f_α = 10 / 15 = 66,7% sehingga pemanasan internal mendominasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_α (fraksi pemanasan alfa), Q (faktor penguatan D–T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari P_α = (Q/5) P_heat, diperoleh f_α = (Q/5) / (1 + Q/5) = Q / (Q + 5). Saat Q → ∞, f_α → 1 (penyalaan penuh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ITER Q = 10, fraksi pemanasan alfa adalah f_α = 10 / (10 + 5) = 0,667 (66,7%). Pada Q = 1, f_α hanya 1 / 6 ≈ 16,7%. Latihan: Berapa nilai Q ilmiah agar 80% pemanasan plasma berasal dari partikel alfa sendiri? (Kunci: Q = 20). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh partikel alfa 3,5 MeV terkungkung dan mentransfer energinya sebelum keluar plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kendali stabilitas termal di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan burning plasma (Q = 5) dengan ignition penuh (Q = ∞).</p>

  </details>

  <details>
  <summary><h3>C. Neraca Daya Keseluruhan Pembangkit dan Q Rekayasa (Q_eng)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara Q_sci, efisiensi termal η_th, efisiensi pemanas η_h, dan Q_eng. Fokus subbab: Konversi daya termal menjadi listrik, fraksi daya resirkulasi, dan syarat listrik bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya termal kotor termasuk faktor perkalian selimut neutron M_blanket ≈ 1,15–1,20.</li>
    <li>Daya listrik kotor P_e,gross = η_th (M P_fus + P_heat).</li>
    <li>Daya listrik untuk pemanas P_in = P_heat / η_h.</li>
    <li>Q_eng = P_e,net / P_recirc harus lebih besar dari 1 untuk menjual listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_th (efisiensi siklus uap/Brayton ≈ 0,35–0,45), η_h (efisiensi wall-plug pemanas/driver), M (faktor pengali energi selimut), P_aux (beban magnet/pompa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika P_aux diabaikan, P_e,net = η_th (M Q + 1) P_heat − P_heat / η_h. Agar P_e,net lebih dari 0: η_th (M Q + 1) η_h lebih dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan η_th = 0,40, M = 1,15, dan η_h = 0,50, syarat break-even listrik (Q_eng = 0 bersih) menuntut 0,40(1,15Q + 1)(0,50) = 1 → Q ≈ 3,5. Untuk Q_eng ≥ 2 (hanya sebagian kecil daya terpakai ulang), dibutuhkan Q ≥ 12–15. Latihan: Hitung daya listrik bersih bila P_fus = 1.000 MW, P_heat = 50 MW, M = 1,15, η_th = 0,40, η_h = 0,50, dan P_aux = 80 MW. (Kunci: P_e,gross = 480 MW; P_in = 100 MW; P_e,net = 300 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Model linier sederhana belum memuat biaya modal atau kehilangan daya transien antar pulsa.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan antara keberhasilan eksperimen fisika dan kelayakan pembangkit listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung listrik bersih langsung dari nilai Q ilmiah tanpa mengalikan η_th dan η_h.</p>

  </details>

  <details>
  <summary><h3>D. Fraksi Daya Resirkulasi (Recirculating Power Fraction)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi daya resirkulasi f_recirc sebagai fungsi Q_sci dan efisiensi pemanas. Fokus subbab: Sensitivitas keekonomian pembangkit terhadap persentase listrik kotor yang dikonsumsi kembali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>F_recirc = P_recirc / P_e,gross.</li>
    <li>Pembangkit fusi komersial menarget f_recirc ≤ 15–20%.</li>
    <li>Jika f_recirc mendekati 50%, ukuran turbin dan biaya per kWh melonjak dua kali lipat.</li>
    <li>Peningkatan η_h dan M sangat menurunkan ambang Q yang dibutuhkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_recirc = (P_heat / η_h + P_aux) / [η_th (M P_fus + P_heat)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_e,net = P_e,gross (1 − f_recirc). Dengan target f_recirc = 0,20, maka P_e,net = 0,80 P_e,gross.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pembangkit menghasilkan P_e,gross = 1.200 MW listrik kotor dan mengonsumsi 180 MW untuk pemanas serta 60 MW untuk pompa/kriogenik, maka f_recirc = 240 / 1.200 = 0,20 (20%) dan listrik yang dijual 960 MW. Latihan: Apabila P_e,gross = 1.000 MW dan f_recirc = 35%, berapa daya listrik bersih yang dikirim ke jaringan? (Kunci: 650 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai P_aux bergantung besar pada apakah magnet menggunakan superkonduktor atau konduktor tembaga.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinerja fisika inti Bab 8 dengan arsitektur teknis sistem eksternal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan daya kriogenik dan sistem pemompaan saat menghitung f_recirc.</p>

  </details>

  <details>
  <summary><h3>E. Studi Perbandingan Target Q pada Berbagai Rezim Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa proyeksi ITER memisahkan target Q = 10 berpulsa dan Q = 5 stasioner. Fokus subbab: Membedakan Q target eksperimen fisika (pulsa pendek), mode stasioner, dan pembangkit komersial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ITER mode pulsa induktif, P_fus = 500 MW, P_heat = 50 MW, Q = 10 selama lebih dari 300 s.</li>
    <li>Pada mode steady-state non-induktif, daya penggerak arus menaikkan P_heat sehingga Q ≈ 5.</li>
    <li>Pembangkit demo (DEMO) membidik Q_sci ≥ 25–40 agar f_recirc rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_pulse (durasi pulsa, s), I_p (arus plasma), Q_pulse, Q_steady.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio P_heat pada mode Q = 5 versus Q = 10 untuk daya fusi tetap 500 MW adalah (500/5) / (500/10) = 2 kali lebih besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada daya fusi tetap 500 MW, turunnya Q dari 10 ke 5 menaikkan kebutuhan daya pemanas eksternal dari 50 MW menjadi 100 MW. Latihan: Jika suatu pembangkit DEMO membidik P_fus = 2.000 MW pada Q = 25, berapa daya pemanas eksternal maksimum yang diizinkan? (Kunci: 80 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup daya pemanas awal selama fase ramp-up arus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi profil suhu dan kepadatan pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ITER dirancang untuk menyalurkan listrik ke jaringan publik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keseimbangan Profil Termal, Kepadatan, dan Tekanan Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperdalam profil spasial 1D yang memodifikasi rumus Lawson rata-rata volume.</p>

  <details>
  <summary><h3>A. Profil Kepadatan n(r) dan Suhu T(r) Parabola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara nilai puncak (on-axis) dan nilai rata-rata volume. Fokus subbab: Fungsi distribusi spasial radial dari pusat plasma (r = 0) menuju tepi (r = a).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plasma fusi tidak seragam.</li>
    <li>Profil parabola standar dimodelkan n(r) = n₀ (1 − r²/a²)^α_n dan T(r) = T₀ (1 − r²/a²)^α_T.</li>
    <li>Nilai rata-rata luas/volume lebih kecil daripada puncak.</li>
    <li>Semakin runcing profil, semakin tinggi laju reaksi di pusat untuk energi termal yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a (jari-jari minor plasma), ρ = r/a (koordinat radial ternormalisasi), α_n dan α_T (eksponen keruncingan profil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rata-rata luas penampang silinder: ⟨n⟩ = n₀ / (1 + α_n) dan ⟨T⟩ = T₀ / (1 + α_T). Untuk α_n = 0,5 dan α_T = 1,0: ⟨n⟩ = n₀/1,5 dan ⟨T⟩ = T₀/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kepadatan puncak n₀ = 1,5 × 10²⁰ m⁻³ dengan α_n = 0,5, maka rata-rata luas ⟨n⟩ = 1,5 × 10²⁰ / 1,5 = 1,0 × 10²⁰ m⁻³. Latihan: Dengan suhu puncak T₀ = 24 keV dan profil parabola α_T = 1,0, berapa suhu rata-rata ⟨T⟩? (Kunci: 12 keV). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Profil tepi (pedestal) pada mode-H meningkatkan gradien di r/a ≈ 0,95 di luar bentuk parabola polos.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi asumsi plasma homogen yang digunakan pada Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai puncak n₀ dan T₀ langsung ke rumus energi total tanpa faktor profil.</p>

  </details>

  <details>
  <summary><h3>B. Faktor Keruncingan Profil pada Daya Fusi Total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa profil T dan n yang lebih runcing dapat menaikkan daya fusi total. Fokus subbab: Pengaruh eksponen profil terhadap integral daya fusi ∫ n² ⟨σv⟩ dV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di rentang 10–20 keV, ⟨σv⟩_DT ≈ C_0 T².</li>
    <li>Sehingga rapat daya fusi sebanding dengan n² T² = p².</li>
    <li>Untuk tekanan rata-rata tetap, profil tekanan yang lebih runcing menghasilkan integral p² lebih besar.</li>
    <li>Hal ini dikenal sebagai faktor peaking tekanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_fus = ∫ (1/4) n² ⟨σv⟩ E_fus dV, f_peak = ⟨p²⟩ / ⟨p⟩².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk profil tekanan p(r) = p₀ (1 − ρ²)^α_p: ⟨p⟩ = p₀/(1+α_p) dan ⟨p²⟩ = p₀²/(1+2α_p). Maka faktor peaking f_peak = (1+α_p)² / (1+2α_p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada profil datar (α_p = 0), f_peak = 1,0. Pada profil parabola α_p = 1,0, f_peak = 2² / 3 = 1,33 (+33% daya fusi pada energi termal yang sama). Latihan: Hitung faktor peaking f_peak untuk α_p = 2,0. (Kunci: 3² / 5 = 1,80). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya akurat bila T berada di jendela 10–20 keV tempat ⟨σv⟩ ∝ T² masih berlaku baik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan integral laju reaksi Bab 5 dengan hukum skala daya ITER P_F ∝ β² B⁴ V_p.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan keruncingan profil tidak mengubah daya fusi asalkan ⟨p⟩ tetap sama.</p>

  </details>

  <details>
  <summary><h3>C. Energi Termal Total Plasma (W_th) dan Definisi Waktu Kurungan Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi termal plasma W_th dan waktu kurungan energi τ_E dalam satuan SI. Fokus subbab: Hubungan integral tekanan terhadap volume dengan energi tersimpan dan daya hilang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat energi termal gas ideal terionisasi penuh adalah (3/2) p = (3/2)(n_e T_e + n_i T_i).</li>
    <li>Energi total plasma W_th = ∫ (3/2) p dV.</li>
    <li>Dalam keadaan tunak, τ_E = W_th / P_loss dengan P_loss = P_heat + P_α − P_rad.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W_th (energi termal plasma, MJ), V_p (volume plasma, m³), P_loss (daya hilang transport, MW), τ_E (detik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>W_th = (3/2) ⟨p⟩ V_p. Untuk ⟨n_e⟩ = ⟨n_i⟩ = 10²⁰ m⁻³ dan T = 10 keV: ⟨p⟩ = 2 × 10²⁰ × 10.000 × 1,602 × 10⁻¹⁹ Pa ≈ 3,20 × 10⁵ Pa (0,32 MPa).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada volume plasma ITER V_p ≈ 830 m³ dengan W_th ≈ 350 MJ dan P_loss ≈ 100 MW, maka waktu kurungan energi adalah τ_E = 350 / 100 = 3,5 s. Latihan: Jika ⟨p⟩ = 0,40 MPa pada V_p = 600 m³, berapa W_th? Bila P_loss = 90 MW, berapa τ_E? (Kunci: W_th = 360 MJ; τ_E = 4,0 s). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Energi termal berbeda dari energi magnetik poloidal atau energi kinetik ion cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan kebutuhan waktu pemanasan dan pendinginan plasma.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor 3/2 ketika mengonversi tekanan-volume menjadi energi dalam plasma.</p>

  </details>

  <details>
  <summary><h3>D. Pengenceran Bahan Bakar oleh Helium (Ash) dan Pengotor Z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan daya fusi akibat fraksi abu helium f_He. Fokus subbab: Dampak akumulasi abu helium-4 dan ion dinding terhadap konsentrasi D–T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena plasma netral listrik, setiap ion He²⁺ menggantikan dua muatan elektron sehingga mengurangi jumlah ion D dan T.</li>
    <li>Dengan fraksi abu f_He = n_He / n_e, rapat ion bahan bakar tersisa n_DT = n_e (1 − 2 f_He).</li>
    <li>Daya fusi turun secara kuadratik menurut (1 − 2 f_He)².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_He = n_He / n_e (fraksi abu helium), n_DT = n_D + n_T, rasio pengenceran D_DT = (1 − 2 f_He)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ada juga pengotor bermuatan Z dengan fraksi f_Z = n_Z / n_e, maka n_DT / n_e = 1 − 2 f_He − Z f_Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika abu helium menumpuk hingga f_He = 0,10 (10% dari n_e), maka n_DT / n_e = 1 − 0,20 = 0,80 sehingga daya fusi anjlok menjadi 0,80² = 0,64 (turun 36%!). Latihan: Hitung penurunan persen daya fusi bila terdapat f_He = 0,05 dan pengotor berilium (Z = 4) sebesar f_Be = 0,02. (Kunci: n_DT/n_e = 1 − 0,10 − 0,08 = 0,82; daya fusi 0,672 → turun 32,8%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan kenaikan kecil daya Bremsstrahlung akibat peningkatan Z_eff.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa pemompaan helium melalui divertor mutlak diperlukan dalam pembakaran tunak.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 10% abu helium hanya menurunkan daya fusi sebesar 10%.</p>

  </details>

  <details>
  <summary><h3>E. Hukum Skala Daya Fusi terhadap β, B, dan Volume</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai dampak penggandaan medan magnet B terhadap ukuran reaktor fusi. Fokus subbab: Penurunan aljabar hubungan P_F ∝ β² B⁴ V_p dari definisi β dan laju reaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena p = β B² / (2μ₀) dan rapat daya fusi pada 10–20 keV sebanding dengan p², maka rapat daya fusi berskala β² B⁴.</li>
    <li>Mengalikan dengan volume plasma V_p memberi P_F ∝ β² B⁴ V_p.</li>
    <li>Inilah alasan riset magnet superkonduktor medan tinggi mampu memperkecil volume reaktor secara drastis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β (tanpa satuan), B_{t,0} (medan toroidal di sumbu, T), V_p (m³), P_F (MW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_F / P_F0 = (β / β₀)² × (B / B₀)⁴ × (V_p / V_p0). Pada P_F dan β tetap, V_p ∝ B⁻⁴.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika medan magnet B dinaikkan dari 5,3 T ke 10,6 T (2× lipat) pada β tetap, rapat daya fusi melonjak 2⁴ = 16 kali lipat! Latihan: Jika B dinaikkan 1,5 kali lipat pada β tetap dan target daya fusi P_F tidak berubah, berapa kali volume plasma V_p dapat diperkecil? (Kunci: 1,5⁴ = 5,06× lebih kecil). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid di jendela suhu 10–20 keV di mana pendekatan ⟨σv⟩ ∝ T² akurat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pemahaman desain tokamak kompak dibanding ITER di Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan medan magnet hanya menggandakan daya fusi dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>F. Batas Kepadatan Greenwald dan Implikasi bagi Jendela Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas kepadatan Greenwald n_G dan memeriksa kelayakan titik operasi. Fokus subbab: Batas empiris kepadatan elektron maksimum sebagai fungsi arus plasma dan jari-jari minor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selain batas β, plasma toroidal dibatasi oleh gangguan radiasi tepi bila kepadatan melampaui batas empiris Greenwald n_G = I_p / (π a²).</li>
    <li>Satuan praktis: I_p dalam MA, a dalam m, n_G dalam 10²⁰ m⁻³.</li>
    <li>Operasi tipikal dijaga pada fraksi f_G = n / n_G ≈ 0,80–0,85.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_p (arus plasma, MA), a (jari-jari minor, m), n_G (batas kepadatan Greenwald, 10²⁰ m⁻³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>n_G [10²⁰ m⁻³] = I_p [MA] / (π a² [m²]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk parameter ITER khas I_p = 15 MA dan a = 2,0 m, batas Greenwald adalah n_G = 15 / (π × 4) ≈ 1,19 × 10²⁰ m⁻³. Operasi di 0,85 n_G memberi n ≈ 1,01 × 10²⁰ m⁻³. Latihan: Hitung n_G untuk tokamak menengah dengan I_p = 6 MA dan a = 1,0 m. (Kunci: 6 / π ≈ 1,91 × 10²⁰ m⁻³). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Greenwald bersifat empiris untuk plasma terkurung toroidal dan dapat dilampaui sementara di inti dengan peaking profil.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kendala parameter fisis sebelum masuk ke dinamika stabilitas termal Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kepadatan plasma dapat ditingkatkan tak terbatas untuk mempermudah pemenuhan kriteria Lawson.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Stabilitas Termal dan Kendali Pembakaran (Burn Control)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana keseimbangan dinamis P_α(T) vs P_loss(T) menentukan apakah suhu plasma tetap stabil atau lari termal.</p>

  <details>
  <summary><h3>A. Persamaan Dinamika Energi Termal 0-D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan dan mengevaluasi tanda dW/dt pada berbagai titik suhu plasma. Fokus subbab: Persamaan diferensial evolusi energi termal W terhadap daya masuk dan daya keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DW/dt = P_α(T) + P_heat − P_loss(T) − P_rad(T).</li>
    <li>Pada titik kesetimbangan T_eq, dW/dt = 0.</li>
    <li>Bila dW/dt positif, suhu plasma naik sendiri menuju lari termal.</li>
    <li>Bila negatif, pembakaran padam (quench).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W = 3 n k_B T V_p, dW/dt (MW), T_eq (suhu kesetimbangan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan n konstan: dT/dt = [P_α + P_heat − P_loss − P_rad] / (3 n k_B V_p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika plasma memiliki P_α = 100 MW, P_heat = 50 MW, P_loss = 120 MW, dan P_rad = 20 MW, maka dW/dt = 100 + 50 − 120 − 20 = +10 MW (plasma sedang memanas). Latihan: Pada suhu kesetimbangan dengan P_heat = 0, P_rad = 35 MW, dan P_loss = 165 MW, berapa P_α minimum agar api fusi tidak padam? (Kunci: 200 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Model 0-D mengabaikan propagasi gelombang suhu radial dan perubahan kepadatan spontan.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan analisis kesetimbangan statis Bab 6 ke dinamika waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik kesetimbangan dW/dt = 0 otomatis stabil terhadap gangguan suhu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Stabilitas Linier dan Lari Termal (Thermal Runaway)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan titik kesetimbangan tak stabil (bawah) dan stabil (atas) pada kurva D–T. Fokus subbab: Uji stabilitas dengan menghitung turunan fungsi daya bersih terhadap suhu T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Misalkan T = T_eq + δT.</li>
    <li>Titik stabil jika d(P_α − P_loss − P_rad)/dT bernilai negatif.</li>
    <li>Di kisaran 10–20 keV, P_α naik cepat (~T²) sementara P_loss naik lebih lambat (~T), sehingga titik nyala bawah biasanya tak stabil.</li>
    <li>Di atas ~30–40 keV, kenaikan ⟨σv⟩ melandai dan Bremsstrahlung tumbuh sehingga titik atas menjadi stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_th = (1 / 3n k_B V_p) × d(P_net)/dT (laju pertumbuhan gangguan termal, s⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu karakteristik lari termal τ_run = 1 / λ_th. Bila P_net = P_α − P_loss dengan P_α ∝ T^α dan P_loss ∝ T^β, stabilitas menuntut α kurang dari β pada titik potong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di T = 12 keV dengan P_α = P_loss = 100 MW, bila α = 2,2 dan β = 1,0, maka dP_net/dT = (2,2 − 1,0)(100/12) = +10 MW/keV (tak stabil!). Gangguan +1 keV memicu pemanasan tambahan +10 MW. Latihan: Tentukan apakah titik operasi dengan α = 0,6 dan β = 1,5 bersifat stabil atau tak stabil, serta hitung dP_net/dT bila P_α = P_loss = 150 MW dan T = 30 keV. (Kunci: stabil; −4,5 MW/keV). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada kenyataannya laju kehilangan energi di tokamak juga mengikuti skala P_loss yang bergantung pada daya sendiri (degradasi kurungan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa reaktor fusi membutuhkan kendali aktif di rentang 10–20 keV.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan lari termal plasma (yang terbatas batas β) dengan ledakan bom nuklir.</p>

  </details>

  <details>
  <summary><h3>C. Batas β sebagai Rem Alami dan Risiko Disrupsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan peran batas tekanan magnetik β dan kuantitas bahan bakar kecil. Fokus subbab: Mengapa lari termal di reaktor MCF tidak pernah menjadi ledakan, melainkan disrupsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa total bahan bakar D–T dalam bejana ITER hanya sekitar beberapa gram.</li>
    <li>Jika suhu melonjak melewati batas tekanan β, ketidakstabilan MHD menghamburkan plasma ke dinding dalam hitungan milidetik.</li>
    <li>Energi termal jatuh cepat dan reaksi fusi berhenti seketika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_DT (massa bahan bakar aktif, gram), W_th (MJ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 gram campuran D–T yang terbakar penuh menghasilkan sekitar 338 GJ, namun fraksi bakar sesaat jauh di bawah 1%; total energi termal plasma ITER hanya ~350 MJ (setara energi kinetik truk besar melaju kencang, bukan bom).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi termal W_th = 350 MJ setara dengan pembakaran hanya ≈ 8 kg bensin (nilai kalor ~44 MJ/kg). Latihan: Jika sebuah reaktor menyimpan W_th = 440 MJ energi termal plasma, setara berapa kilogram bensin energi termal tersebut? (Kunci: 10 kg bensin). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Disrupsi tetap berbahaya secara mekanis dan termal bagi komponen dinding dalam, sehingga wajib dimitigasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menangkal miskonsepsi keselamatan fusi yang dibahas lanjut di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira reaktor fusi dapat mengalami reaksi berantai tak terkendali seperti reaktor fisi.</p>

  </details>

  <details>
  <summary><h3>D. Metode Kendali Pembakaran Aktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan modulasi daya pemanas, injeksi pelet bahan bakar, dan penyuntikan pengotor radiatif. Fokus subbab: Tiga strategi utama menstabilkan suhu plasma di sekitar 15–20 keV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada rezim Q terbatas (sub-ignition), daya pemanas eksternal P_heat dapat diturunkan cepat bila suhu naik.</li>
    <li>Injeksi pelet D–T mengatur rasio isotop dan kepadatan.</li>
    <li>Penyuntikan gas mulia ringan (Ne, Ar) meningkatkan radiasi tepi untuk membuang kelebihan daya termal secara aman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_heat (modulasi daya pemanas), τ_ctrl (waktu respons kendali), f_imp (fraksi pengotor radiatif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem kendali harus memiliki waktu respons τ_ctrl jauh lebih kecil daripada waktu lari termal τ_run (biasanya τ_ctrl ≤ 0,1 τ_run).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila waktu karakteristik lari termal plasma adalah τ_run = 3,0 detik, maka waktu respons aktuator pemanas atau injeksi gas sebaiknya tidak melebihi 0,3 detik. Latihan: Jika sebuah reaktor beroperasi di Q = 10 (P_fus = 500 MW, P_heat = 50 MW) dan tiba-tiba P_α naik 10 MW, berapa besar pengurangan P_heat untuk menjaga suhu tetap stabil? (Kunci: 10 MW, dari 50 MW ke 40 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Injeksi pengotor berlebih berisiko memadamkan plasma atau melanggar batas radiasi tepi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis Q = 5–10 Bab 8 dengan kepraktisan kendali reaktor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Q = ∞ selalu lebih mudah dioperasikan daripada Q = 20–30.</p>

  </details>

  <details>
  <summary><h3>E. Waktu Termal Alfa dan Jeda Pembakaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh jeda termalisasi alfa terhadap kestabilan kendali. Fokus subbab: Pengaruh waktu perlambatan partikel alfa τ_s terhadap keterlambatan umpan balik daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel alfa lahir pada 3,5 MeV dan melambat lewat tumbukan Coulomb selama waktu τ_s (~0,1–0,5 s).</li>
    <li>Selama perlambatan, perubahan laju reaksi tidak langsung muncul sebagai pemanasan termal.</li>
    <li>Pengendali modern menggunakan perkiraan fluks neutron langsung sebagai sinyal dini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_s (waktu perlambatan/slowing-down alfa, s), E_α0 = 3,5 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio τ_s terhadap τ_E menentukan apakah respons alfa bersifat hampir seketika atau menimbulkan osilasi suhu (τ_s ≪ τ_E lebih mudah dikendalikan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika τ_s = 0,25 s dan τ_E = 3,5 s, rasio τ_s / τ_E ≈ 0,071 (sangat kecil dibanding waktu kurungan energi). Latihan: Bila sebuah plasma panas memiliki τ_s = 0,40 s dan τ_E = 2,0 s, berapa rasio τ_s / τ_E? (Kunci: 0,20). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Kehilangan partikel alfa cepat akibat riak medan magnet dapat memperkecil daya pemanas efektif.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi pembahasan diagnostik neutron dan alfa di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan energi alfa 3,5 MeV berpindah ke suhu ion secara instan tanpa tumbukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Fluks Neutron 14,1 MeV, Perisai Radiasi, dan Kerusakan Material</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas konsekuensi rekayasa paling berat dari reaksi D–T: neutron cepat 14,1 MeV yang tidak terkurung magnet.</p>

  <details>
  <summary><h3>A. Beban Dinding Neutron (Neutron Wall Loading)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung beban dinding neutron q_n dalam MW/m². Fokus subbab: Hubungan antara daya fusi total, luas permukaan dinding dalam, dan fluks daya neutron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neutron 14,1 MeV membawa 80% daya fusi D–T dan menembus dinding pertama tanpa dibelokkan magnet.</li>
    <li>Beban dinding neutron q_n = 0,80 P_fus / A_wall.</li>
    <li>Batas praktis material baja tahan karat/feritik-martensitik saat ini berkisar 1–3 MW/m².</li>
    <li>Beban panas radiatif dan divertor ditambahkan terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_n (MW/m²), A_wall (luas permukaan dinding pertama, m²), P_n = 0,80 P_fus (MW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_n = P_n / A_wall. Fluks partikel neutron Γ_n = q_n / E_n dengan E_n = 14,1 MeV = 2,259 × 10⁻¹² J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada reaktor P_fus = 500 MW (P_n = 400 MW) dengan luas dinding A_wall = 680 m², beban dinding neutron rata-rata adalah q_n = 400 / 680 ≈ 0,59 MW/m². Latihan: Hitung fluks partikel neutron Γ_n (dalam n·m⁻²·s⁻¹) untuk q_n = 1,0 MW/m². (Kunci: 10⁶ / 2,259×10⁻¹² ≈ 4,43 × 10¹⁷ n·m⁻²·s⁻¹). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai rata-rata lebih rendah daripada beban puncak di bidang ekuator luar torus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spektrum energi reaksi Bab 2 dengan batasan luas dinding reaktor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung q_n memakai 100% P_fus padahal 20% daya dibawa partikel alfa.</p>

  </details>

  <details>
  <summary><h3>B. Kerusakan Kisi Kristal (DPA) dan Produksi Helium di Material</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami satuan dpa (displacements per atom) dan kerapuhan akibat helium. Fokus subbab: Dampak tumbukan elastis dan reaksi (n,α) neutron 14,1 MeV terhadap baja struktural.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neutron 14,1 MeV jauh lebih merusak daripada neutron fisi (~2 MeV).</li>
    <li>Energi kisi yang terpental menggeser atom dan menciptakan vakansi (diukur dalam dpa).</li>
    <li>Reaksi nuklir (n,α) menghasilkan gas helium di dalam baja yang memicu pembengkakan (swelling) dan penggetasan batas butir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dpa (rata-rata berapa kali setiap atom logam terpental dari posisinya), appm He (bagian per juta atom helium).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baja struktural reaktor fusi umumnya membutuhkan masa pakai 50–100 dpa sebelum diganti berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada beban dinding 2 MW/m², baja mengalami sekitar 20 dpa per tahun operasi penuh (1 FPY); artinya batas 100 dpa tercapai dalam 5 FPY. Latihan: Jika laju kerusakan material adalah 12 dpa/tahun pada operasi 80% faktor kapasitas, berapa dpa yang terkumpul selama 6 tahun kalender? (Kunci: 12 × 0,80 × 6 = 57,6 dpa). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Laju dpa bergantung tajam pada komposisi paduan (misalnya baja RAFM vs tungsten) dan spektrum neutron lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ketahanan material menjadi penghalang utama komersialisasi D–T.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira data kerusakan material reaktor fisi langsung dapat disamakan dengan neutron fusi 14,1 MeV.</p>

  </details>

  <details>
  <summary><h3>C. Aktivasi Neutron dan Konsep Material Rendah Aktivasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan tidak adanya produk fisi berumur sangat panjang pada fusi D–T. Fokus subbab: Perbedaan radioaktivitas sisa fusi dibanding limbah fisi bahan bakar bekas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi D–T menghasilkan helium yang stabil.</li>
    <li>Namun neutron 14,1 MeV mengaktifkan atom dinding logam melalui reaksi (n,γ), (n,p), dan (n,2n).</li>
    <li>Pemilihan paduan rendah aktivasi (RAFM, SiC/SiC, V-4Cr-4Ti) memungkinkan limbah meluruh hingga aman didaur ulang dalam ~100 tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A(t) = A₀ exp(−λt) (aktivitas radioaktif), T_1/2 (waktu paruh radionuklida aktif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perbandingan: peluruhan radionuklida aktif berdosis tinggi berumur paruh T_1/2 = 10 tahun turun menjadi 1/1.024 (≈ 0,1%) setelah 100 tahun (10 waktu paruh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen logam yang teraktivasi isotop berumur paruh 10 tahun akan berkurang aktivitasnya menjadi (1/2)¹⁰ = 1/1.024 ≈ 0,098% setelah 100 tahun penyimpanan. Latihan: Berapa persen aktivitas awal yang tersisa setelah 50 tahun untuk isotop aktif dengan T_1/2 = 5 tahun? (Kunci: (1/2)¹⁰ ≈ 0,098%). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Kotoran unsur jejak (seperti Nb atau Mo dalam baja biasa) dapat memunculkan isotop berumur panjang bila tidak dimurnikan.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan profil limbah fusi dengan siklus bahan bakar fisi Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan reaktor fusi sama sekali bebas dari radioaktivitas.</p>

  </details>

  <details>
  <summary><h3>D. Perisai Neutron dan Perlindungan Magnet Superkonduktor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketebalan perisai eksponensial untuk melindungi magnet 4,5 K. Fokus subbab: Redaman fluks neutron melalui perisai tebal (selimut, baja, air) menuju kumparan kriogenik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnet superkonduktor Nb₃Sn harus dijaga pada suhu ~4,5 K.</li>
    <li>Setiap 1 W panas nuklir yang bocor ke sistem 4,5 K memerlukan ratusan watt daya pendinginan listrik di suhu ruang.</li>
    <li>Perisai harus meredam fluks neutron beberapa orde besaran menggunakan ketebalan efektif λ_att.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(x) = I₀ exp(−x / λ_att), λ_att (panjang redaman efektif, cm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Agar fluks turun sebesar faktor R = I₀ / I(x), ketebalan perisai minimum adalah x = λ_att × ln(R).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk meredam neutron cepat sebesar faktor R = 10⁶ dengan panjang redaman efektif baja-air λ_att = 8 cm, ketebalan perisai ialah x = 8 × ln(10⁶) = 8 × 13,82 ≈ 110,5 cm (1,1 m). Latihan: Berapa ketebalan perisai minimum agar fluks turun 10⁴ kali jika λ_att = 9 cm? (Kunci: 9 × 9,21 ≈ 82,9 cm). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan eksponensial 1-D mengabaikan kebocoran (streaming) melalui port diagnostik dan pemanas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani fisika neutron dengan arsitektur magnet kriogenik Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai panas 1 kW di magnet kriogenik 4,5 K sama murahnya dengan panas 1 kW di air radiator suhu ruang.</p>

  </details>

  <details>
  <summary><h3>E. Rekayasa Fluks Panas Divertor dan Pengelolaan Daya Tepi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung beban panas divertor bila fraksi daya radiasi f_rad ditingkatkan. Fokus subbab: Pembuangan energi alfa 20% dan abu helium yang keluar melalui lapisan batas scrape-off layer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh daya alfa dan pemanas eksternal (P_heat + P_α) harus dibuang keluar.</li>
    <li>Jika langsung mendarat di pelat divertor, beban panas melampaui 50 MW/m².</li>
    <li>Menyuntikkan gas radiatif memancarkan 70–85% daya secara merata ke seluruh dinding sehingga divertor hanya menerima ≤ 10 MW/m².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_div (beban panas puncak divertor, MW/m²), f_rad (fraksi radiasi dari daya keluar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_div = (1 − f_rad)(P_α + P_heat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P_α + P_heat = 150 MW dan f_rad = 0,80 (80% diradiasikan merata), maka daya tersisa menuju pelat divertor adalah P_div = 0,20 × 150 = 30 MW. Latihan: Bila P_α + P_heat = 200 MW dan batas daya divertor yang aman hanya 40 MW, berapa fraksi radiasi minimum f_rad yang harus dicapai? (Kunci: 0,80 atau 80%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Radiasi berlebih di inti plasma menurunkan suhu dan daya fusi; radiasi harus difokuskan di tepi/divertor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembuangan abu helium Bab 9 dengan batas desain komponen logam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 100% daya fusi keluar lewat dinding secara seragam tanpa konsentrasi lokal di divertor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Reaksi Fusi Lanjut (Aneutronik) dan Aplikasi Non-Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengevaluasi reaksi alternatif seperti D–He-3 dan p–B-11 secara objektif menggunakan kriteria Lawson dan Bremsstrahlung.</p>

  <details>
  <summary><h3>A. Reaksi D–He-3: Keunggulan Neutron Rendah dan Tantangan Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi reaksi D–He-3 dan membandingkan suhu optimumnya terhadap D–T. Fokus subbab: Energi reaksi 18,3 MeV bermuatan penuh serta masalah reaksi samping D–D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi D + ³He → ⁴He (3,6 MeV) + p (14,7 MeV) menghasilkan total 18,3 MeV seluruhnya pada partikel bermuatan.</li>
    <li>Secara teoretis bisa dikonversi listrik langsung.</li>
    <li>Namun muatan Z = 2 pada He-3 menggandakan tolakan Coulomb sehingga suhu optimum naik ke ~50–60 keV dan reaksi samping D–D tetap memicu neutron.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_DHe3 = 18,3 MeV, E_p = 14,7 MeV, E_α = 3,6 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagian energi non-relativistik: E_p / E_α = m_α / m_p ≈ 4 / 1 → 14,7 MeV dan 3,6 MeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi proton sebesar 14,7 MeV setara 14,7 / 18,3 = 80,3% dari total energi reaksi D–He-3. Latihan: Hitung energi fusi (dalam MJ) dari pembakaran 1 mol penuh D–He-3 (N_A = 6,022 × 10²³ pasang; 1 MeV = 1,602 × 10⁻¹³ J). (Kunci: ≈ 1,765 × 10⁶ MJ = 1,77 TJ). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>He-3 sangat langka di Bumi sehingga memerlukan produksi buatan atau penambangan jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan reaksi generasi kedua dengan profil D–T pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan reaksi D–He-3 sepenuhnya bebas neutron dalam plasma nyata (padahal ada reaksi samping D–D).</p>

  </details>

  <details>
  <summary><h3>B. Reaksi Proton–Boron-11 (p–¹¹B): Prospek Aneutronik dan Hambatan Radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa penyalaan termal p–¹¹B jauh lebih sulit daripada D–T. Fokus subbab: Tiga partikel alfa 8,7 MeV serta perbandingan daya fusi vs rugi Bremsstrahlung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi p + ¹¹B → 3 ⁴He + 8,7 MeV tidak menghasilkan neutron primer.</li>
    <li>Namun Z_B = 5 menyebabkan Z_eff meningkat sehingga P_brem ∝ n_e² Z_eff √T_e melonjak tajam.</li>
    <li>Pada kesetimbangan termal T_e = T_i, kerugian Bremsstrahlung melampaui daya fusi p–¹¹B.</li>
    <li>Konsep modern mengandalkan plasma non-termal (T_i ≫ T_e).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_B = 5, Q_pB11 = 8,7 MeV (2,9 MeV rata-rata per alfa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rasio kepadatan n_B / n_p = ε, Z_eff = (1 + 25ε) / (1 + 5ε).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada campuran stoikiometris ε = 0,2 (5 proton per 1 boron), Z_eff = (1 + 5) / (1 + 1) = 3,0, sehingga pada n_e dan T_e tetap, Bremsstrahlung naik 3 kali lipat dibanding plasma hidrogen murni (Z_eff = 1,0)! Latihan: Hitung Z_eff untuk campuran ramping boron ε = 0,1. (Kunci: (1 + 2,5) / (1 + 0,5) = 2,33). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan P_brem non-relativistik masih harus ditambah efek relativistik elektron dan radiasi siklotron pada T lebih dari 100 keV.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus Bremsstrahlung Bab 6 ke kasus bahan bakar lanjut.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahan bakar aneutronik mudah dinyalakan di tokamak termal generasi pertama.</p>

  </details>

  <details>
  <summary><h3>C. Konversi Energi Langsung Partikel Bermuatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi teoretis konverter langsung dan batas tegangannya. Fokus subbab: Prinsip penangkapan energi kinetik proton dan alfa secara elektrostatis tanpa turbin uap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika seluruh energi keluar sebagai partikel bermuatan (seperti D–He-3 atau p–¹¹B), partikel dapat diperlambat oleh medan listrik balik V_ret sehingga energi kinetiknya langsung berubah menjadi arus searah.</li>
    <li>Efisiensi konversi langsung dapat mencapai 60–80%, jauh di atas siklus uap ~35–40%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_ret (tegangan perlambatan, MV), E_p (energi partikel, MeV), q (muatan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proton 14,7 MeV secara ideal membutuhkan tegangan perlambatan mendekati 14,7 MV (praktis dibagi beberapa tahap kolektor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolektor elektrostatis satu tahap yang menghentikan proton 14,7 MeV pada tegangan 12 MV memiliki efisiensi penangkapan sekitar 12 / 14,7 = 81,6%. Latihan: Jika partikel alfa 3,6 MeV (q = 2e) hendak diperlambat hingga energi sisa nol oleh medan listrik, berapa tegangan V_ret maksimum yang dibutuhkan? (Kunci: 3,6 MV / 2 = 1,8 MV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Hamburan ruang-muatan dan sebaran energi partikel membatasi efisiensi nyata di bawah batas ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spektrum energi D–He-3 dengan arsitektur konversi daya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua reaksi D–T juga cocok memakai konversi elektrostatis untuk 80% dayanya.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi Fusi untuk Panas Industri dan Produksi Hidrogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas produksi hidrogen termal dari pembangkit fusi. Fokus subbab: Pemanfaatan panas suhu tinggi dari selimut fusi untuk elektrolisis uap atau proses kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktor fusi menyediakan sumber panas bebas karbon di suhu 500–800 °C pada selimut pendingin.</li>
    <li>Panas ini dapat dipakai langsung untuk industri berat atau elektrolisis suhu tinggi (SOEC).</li>
    <li>Mengurangi ketergantungan pada bahan bakar fosil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_H2 (efisiensi listrik-ke-hidrogen ≈ 0,70–0,80 pada SOEC), HHV_H2 ≈ 142 MJ/kg (atau LHV ≈ 120 MJ/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju massa hidrogen m_H2 = (η_H2 × P_e) / LHV_H2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembangkit fusi yang menyalurkan P_e = 500 MW listrik ke unit elektrolisis ber-efisiensi 75% (berdasarkan LHV 120 MJ/kg) memproduksi m_H2 = (0,75 × 500) / 120 = 3,125 kg/s (≈ 270 ton H₂/hari). Latihan: Hitung laju produksi hidrogen per jam bila P_e = 240 MW, η_H2 = 0,75, dan LHV = 120 MJ/kg. (Kunci: 1,5 kg/s = 5.400 kg/jam). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketersediaan faktor kapasitas (duty factor) pembangkit fusi berpulsa perlu disangga tangki penyimpanan hidrogen.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kegunaan reaktor fusi di luar jaringan listrik konvensional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung produksi hidrogen dengan menganggap 100% daya termal fusi berubah menjadi H₂.</p>

  </details>

  <details>
  <summary><h3>E. Reaktor Hibrida Fusi–Fisi dan Sumber Neutron Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan Q rendah pada hibrida fusi–fisi dan uji iradiasi. Fokus subbab: Konsep pemanfaatan neutron 14,1 MeV untuk menggerakkan selimut subkritis atau riset material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktor hibrida fusi–fisi mengelilingi plasma D–T (cukup Q ≈ 1–3) dengan selimut uranium/torium subkritis (k_eff ≈ 0,95).</li>
    <li>Faktor pengali energi selimut M_hibrida dapat mencapai 5–10 kali lipat sehingga mudah menghasilkan listrik bersih atau membakar limbah aktinida berumur panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_eff (faktor multiplikasi neutron subkritis), M_hibrida = 1 + (E_fisi / E_fusi) × [k_eff / (ν(1 − k_eff))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu neutron 14,1 MeV memicu rata-rata 5 fisi (~200 MeV/fisi), energi yang dilepas menjadi 1.000 MeV (faktor pengali lebih dari 55× energi fusi awal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu neutron fusi (14,1 MeV) yang rata-rata memicu hanya 2 fisi (2 × 200 MeV = 400 MeV) menaikkan total energi keluar dari 17,6 MeV menjadi ≈ 403,5 MeV (≈ 23× lipat!). Latihan: Bila sebuah plasma D–T hanya memiliki Q_sci = 2 (P_fus = 100 MW, P_heat = 50 MW) namun dikelilingi selimut hibrida bermultiplikasi M = 10, berapa total daya termal selimut? (Kunci: 1.000 MW termal). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep hibrida tetap membawa isu limbah produk fisi dan pengamanan nuklir (safeguards) sebagaimana dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan opsi energi nuklir fisi (Buku 18–19) dan fusi murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan selimut subkritis k_eff = 0,95 dengan reaktor fisi kritis yang dapat mengalami lonjakan reaktivitas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Diagnostik Plasma Termonuklir dan Pengukuran Laju Fusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum cara fisikawan mengukur suhu ion, kepadatan elektron, laju reaksi neutron, dan emisi radiasi tanpa menyentuh plasma.</p>

  <details>
  <summary><h3>A. Pengukuran Fluks Neutron dan Penentuan Daya Fusi Total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya fusi D–T langsung dari laju produksi neutron terukur. Fokus subbab: Detektor fisi, kamera neutron, dan kalibrasi laju reaksi R_DT dari neutron 14,1 MeV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap reaksi D–T melepas tepat 1 neutron 14,1 MeV dan energi total 17,6 MeV.</li>
    <li>Dengan mengukur laju neutron total S_n (n/s) lewat ruang fisi terkalibrasi dan detektor aktivasi foil, daya fusi dihitung eksak P_fus = S_n × 17,6 MeV.</li>
    <li>Kamera neutron juga memetakan profil sumber fusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_n (laju emisi neutron total, s⁻¹), E_fus = 17,6 MeV = 2,820 × 10⁻¹² J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_fus [W] = S_n × 2,820 × 10⁻¹² J. Pada P_fus = 500 MW, S_n = 500 × 10⁶ / 2,820 × 10⁻¹² ≈ 1,77 × 10²⁰ n/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pulsa eksperimen fusi memancarkan S_n = 3,55 × 10¹⁸ neutron/s; maka daya fusi sesaatnya adalah P_fus = 3,55 × 10¹⁸ × 2,820 × 10⁻¹² ≈ 10,0 MW. Latihan: Berapa laju emisi neutron total S_n yang menandai tercapainya daya fusi P_fus = 50 MW pada reaktor D–T? (Kunci: ≈ 1,77 × 10¹⁹ n/s). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Neutron 2,45 MeV dari reaksi samping D–D harus dipisahkan secara energi agar tidak mencemari perhitungan daya D–T.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konstanta reaksi Bab 2 dengan verifikasi target Q = 10 di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan energi 14,1 MeV (bukan 17,6 MeV) saat mengonversi S_n ke daya fusi total P_fus.</p>

  </details>

  <details>
  <summary><h3>B. Spektroskopi Pelebaran Doppler untuk Suhu Ion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu ion T_i dari lebar setengah puncak (FWHM) garis emisi. Fokus subbab: Pemanfaatan pergeseran frekuensi garis spektrum pengotor akibat gerak termal ion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ion bermuatan yang bergerak termal memancarkan foton dengan pelebaran Doppler Δλ_FWHM.</li>
    <li>Pengukuran ini tidak mengganggu plasma (non-invasif).</li>
    <li>Suhu ion T_i sebanding dengan kuadrat pelebaran relatif (Δλ / λ₀)² dikalikan massa ion.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ₀ (panjang gelombang diam), Δλ_FWHM (lebar penuh pada setengah maksimum), m_i (massa ion, kg), c = 2,998 × 10⁸ m/s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>k_B T_i = m_i c² (Δλ_FWHM / λ₀)² / (8 ln 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika lebar relatif garis emisi ion deuterium (m_D ≈ 3,344 × 10⁻²⁷ kg) adalah Δλ_FWHM / λ₀ = 4,0 × 10⁻³, maka k_B T_i ≈ 3,344×10⁻²⁷ × 8,988×10¹⁶ × 1,6×10⁻⁵ / 5,545 ≈ 8,67 × 10⁻¹⁶ J ≈ 5,41 keV. Latihan: Jika Δλ_FWHM / λ₀ berlipat ganda menjadi 8,0 × 10⁻³, berapa suhu ion T_i baru? (Kunci: 4 × 5,41 ≈ 21,6 keV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pelebaran oleh rotasi plasma atau efek Zeeman magnetik harus dikoreksi dari data spektrum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan data eksperimen T_i untuk mengevaluasi kriteria Lawson Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu elektron T_e dan suhu ion T_i selalu identik pada setiap rezim pemanasan.</p>

  </details>

  <details>
  <summary><h3>C. Hamburan Thomson untuk Profil Kepadatan dan Suhu Elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami prinsip pemisahan pengukuran n_e (intensitas) dan T_e (lebar spektrum). Fokus subbab: Interaksi pulsa laser kuat dengan elektron bebas untuk memetakan n_e(r) dan T_e(r).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pulsa laser Nd:YAG ditembakkan melintasi plasma.</li>
    <li>Foton dihamburkan oleh elektron bebas (hamburan Thomson).</li>
    <li>Intensitas cahaya terhambur berbanding lurus dengan n_e, sedangkan pelebaran spektrumnya menentukan T_e secara lokal dengan resolusi sentimeter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_T = 6,652 × 10⁻²⁹ m² (penampang lintang Thomson), n_e (m⁻³), T_e (keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya hamburan P_scat ∝ P_laser × n_e × σ_T × ΔL × ΔΩ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena σ_T sangat kecil (6,652 × 10⁻²⁹ m²), dari 10¹⁹ foton laser yang melintasi 1 cm plasma berkepadatan 10²⁰ m⁻³, fraksi yang dihamburkan hanya n_e σ_T ΔL = 10²⁰ × 6,652×10⁻²⁹ × 0,01 ≈ 6,65 × 10⁻¹¹! Latihan: Jika kepadatan plasma naik menjadi 2 × 10²⁰ m⁻³ dan panjang amatan menjadi 2 cm, berapa fraksi foton terhambur? (Kunci: 2,66 × 10⁻¹⁰). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Sinyal lemah menuntut pengurangan radiasi latar Bremsstrahlung secara elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi profil parabola n(r) dan T(r) yang dibahas pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hamburan Thomson mengukur suhu ion (padahal didominasi elektron yang jauh lebih ringan).</p>

  </details>

  <details>
  <summary><h3>D. Interferometri Laser untuk Kepadatan Terintegrasi Garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran fasa Δφ yang proporsional terhadap integral garis kepadatan ∫ n_e dl. Fokus subbab: Pergeseran fasa gelombang elektromagnetik akibat indeks bias plasma N = √(1 − ω_p²/ω²).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang laser/inframerah jauh melewati plasma dengan frekuensi ω ≫ ω_p.</li>
    <li>Perbedaan indeks bias dari vakum menggeser fasa gelombang sebanding dengan λ × ∫ n_e dl.</li>
    <li>Teknik ini memberi data kepadatan waktu nyata untuk umpan balik kendali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_p = √(n_e e² / ε₀ m_e) (frekuensi plasma), Δφ (rad), λ (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δφ ≈ 2,82 × 10⁻¹⁵ × λ [m] × ∫ n_e dl [m⁻²].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk laser inframerah λ = 10,6 μm (CO₂) melewati chord plasma panjang 4 m dengan rata-rata n_e = 10²⁰ m⁻³ (∫n_e dl = 4 × 10²⁰ m⁻²), Δφ ≈ 2,82×10⁻¹⁵ × 1,06×10⁻⁵ × 4×10²⁰ ≈ 12,0 rad (≈ 1,9 frinji). Latihan: Hitung pergeseran fasa jika panjang chord menjadi 2 m pada kepadatan yang sama. (Kunci: ≈ 6,0 rad ≈ 0,95 frinji). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Getaran mekanis cermin dapat meniru pergeseran fasa, sehingga sering dipakai interferometer dua warna.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas kepadatan Greenwald Bab 9 dengan sistem pengukuran real-time.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan efek getaran mekanis dari pergeseran fasa plasma murni.</p>

  </details>

  <details>
  <summary><h3>E. Diagnostik Radiasi Sinar-X Lunak dan Bolometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur daya radiasi total plasma dan mendeteksi akumulasi pengotor. Fokus subbab: Pemantauan total daya radiasi P_rad untuk menghitung neraca energi dan Z_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bolometer menyerap foton dari seluruh spektrum (UV hingga sinar-X) dan mengukur kenaikan suhunya.</li>
    <li>Peta radiasi memungkinkan evaluasi langsung P_loss = P_heat + P_α − P_rad serta fraksi radiasi divertor f_rad.</li>
    <li>Lonjakan sinar-X lunak menandakan masuknya pengotor Z tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_rad (MW), f_rad = P_rad / (P_α + P_heat), Z_eff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila P_tot = 150 MW dan bolometer merekam total P_rad = 105 MW, maka f_rad = 0,70 dan daya transport tersisa P_loss = 45 MW.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ITER dengan P_fus = 500 MW (P_α = 100 MW) dan P_heat = 50 MW, bila bolometer mencatat P_rad = 45 MW dari inti/tepi, maka P_loss = 105 MW. Jika W_th = 350 MJ, τ_E = 350 / 105 ≈ 3,33 s. Latihan: Bila bolometer mengukur kenaikan P_rad menjadi 75 MW (dengan P_α + P_heat = 150 MW tetap) dan W_th tetap 350 MJ, berapa P_loss tersisa? (Kunci: 75 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Radiasi lokal divertor harus dipisahkan dari radiasi inti agar estimasi τ_E tidak bias.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan masukan terukur bagi persamaan dinamika energi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung τ_E = W_th / (P_α + P_heat) tanpa mengurangi daya radiasi yang sudah hilang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terpadu Reaktor Fusi 500 MW dan 1.000 MW</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkai seluruh rumus Buku 20 dalam satu simulasi numerik menyeluruh dari reaksi mikro hingga listrik jaringan.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Reaktor Eksperimen 500 MW (Profil ITER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seluruh besaran makroskopik utama untuk titik operasi P_fus = 500 MW, Q = 10. Fokus subbab: Verifikasi konsisten antara daya fusi, Q, pemanasan alfa, laju neutron, dan konsumsi bahan bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter acuan ITER: P_fus = 500 MW, P_heat = 50 MW, Q = 10, t_pulse lebih dari 300 s.</li>
    <li>Energi terbagi 100 MW alfa dan 400 MW neutron.</li>
    <li>Laju reaksi 1,77 × 10²⁰ reaksi/s.</li>
    <li>Konsumsi D–T sangat kecil dalam satuan gram per pulsa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_fus = 500 MW, Q = 10, E_fus = 17,6 MeV, m_D = 2,014 u, m_T = 3,016 u, 1 u = 1,6605 × 10⁻²⁷ kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Massa per reaksi m_DT = 5,030 u = 8,35 × 10⁻²⁷ kg. Laju konsumsi bahan bakar = S_n × m_DT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 500 MW (S_n = 1,77 × 10²⁰ /s), laju konsumsi D–T ialah 1,77×10²⁰ × 8,35×10⁻²⁷ = 1,48 × 10⁻⁶ kg/s = 1,48 mg/s. Selama pulsa 400 detik, total D–T yang benar-benar terbakar hanya ≈ 0,59 gram! Latihan: Berapa gram tritium (m_T ≈ 3,016 u) murni yang terkonsumsi selama pulsa 400 detik pada 500 MW? (Kunci: ≈ 0,355 gram). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka 0,59 gram adalah massa yang bereaksi (terbakar), jauh lebih kecil daripada massa gas yang disirkulasikan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, 2, 8, dan 13 pada satu titik operasi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan massa gas D–T yang diinjeksikan per pulsa dengan massa yang benar-benar mengalami fusi.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Skala Pembangkit Komersial 1.000 MW Termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung neraca daya penuh dari 1.000 MW fusi menuju jaringan listrik. Fokus subbab: Evaluasi efisiensi siklus termal, faktor selimut M, daya resirkulasi, dan listrik bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktor komersial 1.000 MW D–T dengan Q = 25 (P_heat = 40 MW), faktor pengali selimut M = 1,15, η_th = 0,40, η_h = 0,50, dan P_aux = 60 MW.</li>
    <li>Menilai apakah keluaran listrik bersih layak secara rekayasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_th = M P_fus + P_heat, P_e,gross = η_th P_th, P_recirc = P_heat / η_h + P_aux.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_e,net = P_e,gross − P_recirc; Q_eng = P_e,gross / P_recirc (atau P_e,net / P_recirc).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P_th = 1,15(1.000) + 40 = 1.190 MW; P_e,gross = 0,40 × 1.190 = 476 MW; P_recirc = 40/0,50 + 60 = 140 MW; P_e,net = 476 − 140 = 336 MW (f_recirc = 29,4%). Latihan: Jika efisiensi termal ditingkatkan ke η_th = 0,45 pada parameter lain tetap, berapa P_e,net dan f_recirc baru? (Kunci: P_e,gross = 535,5 MW; P_e,net = 395,5 MW; f_recirc = 26,1%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan rugi daya transformator atau waktu henti penggantian dinding.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara kuantitatif mengapa pembangkit fusi umumnya menarget P_fus 1.500–3.000 MW.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira reaktor 1.000 MW termal menghasilkan 1.000 MW listrik bersih.</p>

  </details>

  <details>
  <summary><h3>C. Kebutuhan Pembiakan Tritium Tahunan untuk 1.000 MW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa tritium tahunan yang wajib diproduksi di selimut litium. Fokus subbab: Perhitungan konsumsi tritium per tahun penuh operasi (FPY) dan ambang TBR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 GW termal fusi D–T (1.000 MW) mengonsumsi sekitar 56,0 kg tritium per tahun penuh operasi (FPY).</li>
    <li>Mengingat waktu paruh tritium 12,3 tahun dan kehilangan pemrosesan, selimut wajib mencapai TBR lebih besar dari 1,05–1,10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_T/tahun = (P_fus × 3,154 × 10⁷ s / 2,820 × 10⁻¹² J) × (3,016 × 1,6605 × 10⁻²⁷ kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konsumsi spesifik tritium ≈ 56,0 kg per GW_th·tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P_fus = 1.000 MW (1 GW_th) dengan faktor kapasitas 80%, konsumsi tritium tahunan ialah 0,80 × 56,0 = 44,8 kg/tahun. Jika TBR = 1,10, produksi tritium kotor mencapai 49,3 kg/tahun. Latihan: Berapa kilogram tritium yang terkonsumsi per tahun oleh pembangkit 2.500 MW termal pada faktor kapasitas 85%? (Kunci: 2,5 × 0,85 × 56,0 = 119,0 kg/tahun). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>TBR dihitung termasuk cakupan bukaan port diagnostik dan pemanas yang tidak dilapisi selimut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan siklus bahan bakar Bab 3 dengan neraca daya komersial Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Meremehkan kelangkaan pasokan tritium dunia yang hanya berada di kisaran puluhan kilogram.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Energi dan Emisi: Fusi D–T vs Batu Bara vs Fisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kepadatan energi spesifik antar sumber tenaga secara faktual. Fokus subbab: Perbandingan massa bahan bakar untuk menghasilkan 1 GW·tahun energi termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 1 GW_th·tahun (3,15 × 10¹⁶ J): batu bara (~25 MJ/kg) memerlukan ≈ 1,26 juta ton.</li>
    <li>Fisi U-235 (~80 TJ/kg) memerlukan ≈ 394 kg fisi murni (sekitar ~20–30 ton bahan bakar diperkaya).</li>
    <li>Fusi D–T (~338 TJ/kg) hanya membutuhkan ≈ 93 kg campuran D–T (37 kg D + 56 kg T).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_th = 3,154 × 10¹⁶ J = 1 GW_th·tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>m_bb = E_th / E_spesifik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 1 GW_th·tahun, massa campuran D–T yang terbakar = 3,154×10¹⁶ / 3,38×10¹⁴ ≈ 93,3 kg (setara muatan satu mobil kecil dibanding belasan ribu gerbong batu bara). Latihan: Hitung massa batu bara (25 MJ/kg) yang setara dengan pembakaran 1 kg campuran D–T (338 TJ/kg). (Kunci: 3,38×10¹⁴ / 2,5×10⁷ ≈ 1,35 × 10⁷ kg = 13.520 ton). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini hanya meninjau massa bahan bakar inti, belum mencakup massa struktur reaktor atau selimut litium.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis kepadatan energi nuklir dibandingkan Buku 18 dan Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira litium tidak ikut terhitung sebagai bahan baku siklus fusi D–T.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Sensitivitas: Mengapa B Tinggi Mengubah Desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai dampak terobosan magnet superkonduktor suhu tinggi (HTS) terhadap ukuran reaktor. Fokus subbab: Perbandingan skala daya fusi antara reaktor medan sedang (5,3 T) dan medan tinggi (10,6 T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sesuai hukum skala P_F ∝ β² B⁴ V_p, menaikkan medan magnet B secara moderat memangkas volume plasma drastis.</li>
    <li>Tantangan beralih ke tegangan mekanis Lorentz pada kumparan dan beban dinding neutron q_n yang lebih padat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_n ∝ P_F / A_wall, tekanan magnetik p_B ∝ B².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika R dan a diperkecil faktor k (V_p ∝ k⁻³, A_wall ∝ k⁻²), daya tetap membutuhkan B naik k^(3/4) dan menyebabkan q_n naik k².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memperkecil ukuran linier tokamak setengah kali (k = 2) pada daya fusi dan β tetap membuat luas dinding turun 4× sehingga beban dinding neutron q_n melonjak 4× lebih berat! Latihan: Jika B dinaikkan dari 5 T ke 8 T pada β tetap, berapa rasio kenaikan tekanan magnetik p_B (beban gaya struktural kumparan)? (Kunci: (8/5)² = 2,56× lebih besar). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan batas kelengkungan minimum untuk perisai neutron di sisi dalam torus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke desain rekayasa tokamak di Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan memperkecil ukuran reaktor selalu menurunkan biaya tanpa memperberat beban dinding.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Katalog Miskonsepsi Populer tentang Fusi Nuklir</h2></summary>

<p><strong>Catatan:</strong> Bab ini membongkar lima salah kaprah umum mengenai fisika, keselamatan, dan energi fusi secara lugas.</p>

  <details>
  <summary><h3>A. Miskonsepsi: Reaktor Fusi Dapat Meledak Seperti Bom Hidrogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dengan angka mengapa ledakan nuklir mustahil terjadi pada reaktor fusi. Fokus subbab: Perbedaan fundamental antara kurungan gravitasi/implosi senjata dan plasma berkerapatan rendah reaktor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan plasma MCF sekitar 10⁻⁶ kali kepadatan udara.</li>
    <li>Massa bahan bakar aktif hanya hitungan gram.</li>
    <li>Setiap gangguan pendinginan atau kontaminasi dinding seketika mendinginkan plasma di bawah suhu nyala.</li>
    <li>Tidak ada mekanisme reaksi berantai eksponensial seperti fisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_MCF ≈ 10²⁰ m⁻³, n_udara ≈ 2,5 × 10²⁵ m⁻³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kepadatan plasma MCF terhadap udara ruang ≈ 10²⁰ / (2,5 × 10²⁵) = 4 × 10⁻⁶.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam volume plasma besar ITER (830 m³) pada n = 10²⁰ m⁻³, jumlah total partikel D+T adalah 8,3 × 10²² ion, bermassa hanya ≈ 0,35 gram! Latihan: Hitung massa total bahan bakar D–T dalam bejana 500 m³ pada kepadatan 1,2 × 10²⁰ m⁻³ (massa rata-rata ion ≈ 2,5 u = 4,15 × 10⁻²⁷ kg). (Kunci: ≈ 0,25 gram). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Bahaya nyata fusi ialah pelepasan tritium, disrupsi mekanis, atau kebakaran litium cair jika tidak ditangani baik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman keselamatan intrinsik dari Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahan bakar nuklir fusi berisiko mengalami kehancuran teras seperti Chernobyl atau Fukushima.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi: Fusi D–T Sepenuhnya Bebas Radiasi dan Limbah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan limbah aktivasi jangka menengah fusi dengan limbah aktinida fisi. Fokus subbab: Peran neutron 14,1 MeV dalam mengaktifkan dinding logam dan bahaya radiologis tritium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi D–T memang tidak menghasilkan produk fisi berumur jutaan tahun seperti Pu-239.</li>
    <li>Tetapi neutron 14,1 MeV mengaktifkan struktur baja.</li>
    <li>Selain itu tritium adalah gas radioaktif pemancar beta (T_1/2 = 12,3 tahun).</li>
    <li>Desain rendah aktivasi memangkas masa simpan limbah ke kisaran ~100 tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_1/2(T) = 12,32 tahun, energi beta rata-rata ≈ 5,7 keV (maksimum 18,6 keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peluruhan tritium 100 tahun (≈ 8,1 waktu paruh) menyisakan (1/2)^8,1 ≈ 0,36% aktivitas awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 61,6 tahun (5 waktu paruh tritium), 100 gram tritium meluruh menjadi tinggal 100 / 32 = 3,125 gram tritium (sisanya berubah menjadi ³He stabil). Latihan: Berapa gram tritium tersisa dari 64 gram setelah 37 tahun (≈ 3 waktu paruh)? (Kunci: ≈ 8 gram). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Aktivitas limbah logam sangat bergantung pada tingkat kemurnian paduan baja RAFM.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan klaim keselamatan fusi dengan fakta Bab 11 dan Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan pembangkit fusi D–T tidak memerlukan perisai beton tebal atau pengelolaan limbah.</p>

  </details>

  <details>
  <summary><h3>C. Miskonsepsi: Q = 1 Berarti Energi Listrik Gratis Siap Jual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesenjangan angka antara Q_sci = 1 dan Q_eng lebih dari 1. Fokus subbab: Perbedaan antara break-even ilmiah plasma dan break-even rekayasa seluruh fasilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporan berita sering merayakan Q_target lebih dari 1 (break-even target laser) tanpa menghitung efisiensi wall-plug driver (yang bisa hanya 0,5–10%).</li>
    <li>Untuk pembangkit listrik komersial dibutuhkan Q_sci minimal 15–30 dengan efisiensi driver/pemanas tinggi dan siklus termal ~40%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_tot = Q_sci × η_h × η_th × M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika efisiensi wall-plug driver laser η_h = 0,01 (1%) dan Q_target = 1,5, maka rasio energi termal keluar terhadap listrik masuk hanya 1,5 × 0,01 = 0,015 (1,5%!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Q_sci = 1,5 dengan efisiensi listrik-ke-laser 1% dan efisiensi uap 40%, listrik keluar hanya 0,6% dari listrik yang dipakai menyalakan laser. Latihan: Jika η_h = 0,10 dan η_th = 0,40 (abaikan M = 1 dan P_aux), berapa Q_sci minimum agar listrik kotor menyamai listrik masuk? (Kunci: 1 / (0,10 × 0,40) = 25). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menampik pentingnya Q_target lebih dari 1 sebagai tonggak ilmiah penting fisika plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan disiplin definisi Bab 8 dalam membaca publikasi berita ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan Q_target, Q_sci, dan Q_eng dalam satu kalimat perbandingan.</p>

  </details>

  <details>
  <summary><h3>D. Miskonsepsi: Fusi Dingin (Cold Fusion) Mudah Dicapai di Suhu Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor Gamow pada suhu ruang untuk membuktikan ketidakmungkinan fusi termal dingin. Fokus subbab: Tinjauan hambatan penerowongan kuantum Gamow pada energi termal suhu ruang 0,025 eV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada suhu ruang (300 K ≈ 0,025 eV), energi termal 600.000 kali lebih rendah dari suhu fusi D–T (15 keV).</li>
    <li>Peluang penerowongan Coulomb exp(−2π η) menjadi nol praktis secara matematis.</li>
    <li>Eksperimen fusi dingin 1989 gagal direproduksi karena artefak kalorimetri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_B T (300 K) ≈ 0,0259 eV, E_G(D–T) ≈ 1.183 keV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio √(E_G / E) pada E = 0,026 eV adalah √(1,183×10⁶ / 0,026) ≈ 6.745, sehingga eksponen penekan adalah exp(−6.745) ≈ 10⁻²⁹²⁹!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Faktor penerowongan Gamow D–T pada 15 keV bernilai exp(−√(1.183/15)) ≈ 1,4 × 10⁻⁴, sedangkan pada suhu ruang (0,026 eV) nilainya sekitar 10⁻²⁹²⁹ (nol praktis di alam semesta). Latihan: Hitung √(E_G / E) untuk energi menengah E = 1 keV dengan E_G = 1.183 keV. (Kunci: ≈ 34,4; exp(−34,4) ≈ 1,15 × 10⁻¹⁵). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fusi termal murni; fusi terkatalisasi muon merupakan fenomena kuantum nyata namun belum untung secara energi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rumus puncak Gamow Bab 4 untuk menguji klaim populer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penampang lintang fusi turun secara linier terhadap energi, bukan eksponensial.</p>

  </details>

  <details>
  <summary><h3>E. Miskonsepsi: Bahan Bakar Deuterium Berarti Sumber Daya Tidak Terbatas Secara Langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kelimpahan deuterium di laut dengan hambatan pembiakan tritium. Fokus subbab: Ketersediaan deuterium berlimpah dibanding kendala praktis litium-6 dan tritium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meskipun laut menyimpan cukup deuterium untuk jutaan tahun, reaksi generasi pertama D–T membutuhkan tritium yang harus dibiakkan dari litium-6.</li>
    <li>Cadangan litium darat memang cukup untuk ribuan tahun namun harus diproses, dimurnikan, dan bersaing dengan industri baterai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi D/H di air laut ≈ 1,5 × 10⁻⁴; kelimpahan alami ⁶Li di litium ≈ 7,5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 1 GW_th·tahun dibutuhkan ~56,0 kg tritium, yang secara stoikiometris menuntut pemrosesan lebih dari 111 kg ⁶Li murni (≈ 1,48 ton litium alami).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan kelimpahan ⁶Li 7,5%, mendapatkan 111 kg ⁶Li murni membutuhkan sekitar 111 / 0,075 = 1.480 kg (1,48 ton) logam litium alami. Latihan: Jika efisiensi penangkapan neutron ⁶Li hanya 50%, berapa ton litium alami yang perlu diputar per GW_th·tahun? (Kunci: ≈ 2,96 ton litium alami). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi litium dari air laut masih berada pada tahap riset biaya tinggi dibanding tambang darat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran keberlanjutan sumber daya dari Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan reaksi D–T hanya memerlukan air laut biasa tanpa litium.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Audit Satuan, Konversi Energi, dan Pemeriksaan Batas Fisis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca protokol verifikasi mandiri untuk mencegah salah orde besaran (10³ hingga 10⁶) dalam hitung-hitung fusi.</p>

  <details>
  <summary><h3>A. Konversi Wajib: keV, Kelvin, Joule, dan Massa Atom (u)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi secara presisi antar satuan baku fisika plasma dan nuklir. Fokus subbab: Tabel kerja cepat dan pemeriksaan dimensi agar tidak tertukar antara suhu energi dan kelvin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 eV = 1,602 176 634 × 10⁻¹⁹ J.</li>
    <li>1 keV / k_B = 1,160 45 × 10⁷ K.</li>
    <li>1 MeV = 1,602 18 × 10⁻¹³ J.</li>
    <li>1 u = 931,494 MeV/c² = 1,660 54 × 10⁻²⁷ kg.</li>
    <li>Kesalahan paling sering ialah lupa faktor 10³ antara eV dan keV atau antara J dan MJ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e = 1,602 176 634 × 10⁻¹⁹ C, k_B = 1,380 649 × 10⁻²³ J/K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T[K] = T[keV] × (1.000 × e / k_B) = T[keV] × 1,160 45 × 10⁷ K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi 14,1 MeV neutron D–T dalam Joule adalah 14,1 × 1,602 × 10⁻¹³ J = 2,259 × 10⁻¹² J. Latihan: Konversikan suhu plasma 20 keV ke satuan kelvin dan ke joule per partikel. (Kunci: 2,32 × 10⁸ K; 3,20 × 10⁻¹⁵ J). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada reaksi relativistik kecepatan neutron, konversi massa-energi wajib menggunakan faktor Lorentz γ.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan numerik seluruh perhitungan di Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan keV langsung dengan 1,38 × 10⁻²³ untuk mencari joule.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Dimensi Produk Triple Lawson (n T τ_E)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi produk triple antara satuan praktis (keV·s·m⁻³) dan tekanan-waktu (Pa·s atau atm·s). Fokus subbab: Pemeriksaan satuan m⁻³, keV, dan detik serta padanan SI Pa·s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di literatur fusi, n T τ_E sering ditulis dalam keV·s·m⁻³ atau 10²¹ keV·s·m⁻³, dan kadang dalam atm·s.</li>
    <li>Mengetahui faktor konversi mencegah salah baca syarat penyalaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 keV·m⁻³ = 1,602 × 10⁻¹⁶ J/m³ = 1,602 × 10⁻¹⁶ Pa; 1 atm = 1,013 25 × 10⁵ Pa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p τ_E = 2 n k_B T τ_E (untuk plasma D–T netral T_e = T_i). Nilai nTτ_E = 3 × 10²¹ keV·s·m⁻³ setara pτ_E ≈ 0,96 MPa·s ≈ 9,5 atm·s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nTτ_E = 3,0 × 10²¹ keV·s·m⁻³ → n k_B T τ_E = 3×10²¹ × 1,602×10⁻¹⁶ = 4,81 × 10⁵ Pa·s. Untuk plasma total (ion+elektron), kalikan 2 → 9,61 × 10⁵ Pa·s ≈ 9,5 atm·s. Latihan: Nyatakan nTτ_E = 1,5 × 10²¹ keV·s·m⁻³ ke dalam atm·s untuk plasma total. (Kunci: ≈ 4,74 atm·s). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai pτ_E mengasumsikan T_e = T_i dan mengabaikan pengenceran pengotor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi klasik Lawson Bab 6 dengan literatur desain tokamak modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan nTτ_E (tanpa faktor 2 elektron+ion) dari pτ_E.</p>

  </details>

  <details>
  <summary><h3>C. Audit Konservasi Energi dan Momentum pada Reaksi Dua-Benda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan pembagian energi reaksi fusi apa pun. Fokus subbab: Uji cepat rasio energi kinetik produk terhadap kebalikan rasio massanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada reaksi A + B → C + D dari keadaan mendekati diam, p_C = −p_D sehingga E_C / E_D = m_D / m_C dan E_C + E_D = Q.</li>
    <li>Uji cepat ini langsung menangkap salah ketik energi neutron atau partikel alfa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_C = Q × m_D / (m_C + m_D), E_D = Q × m_C / (m_C + m_D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip ini juga memverifikasi cabang reaksi selimut dan aneutronik ringan sebelum dihitung ke daya total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk reaksi pembiakan selimut ⁶Li(n,α)T (Q = 4,78 MeV), dengan m_α ≈ 4 u dan m_T ≈ 3 u, diperoleh E_T = 4,78 × (4/7) ≈ 2,73 MeV dan E_α = 4,78 × (3/7) ≈ 2,05 MeV. Latihan: Lakukan uji konservasi dua-benda untuk reaksi p + ⁶Li → ³He + ⁴He (Q = 4,02 MeV; m_He3 ≈ 3 u, m_α ≈ 4 u). (Kunci: E_He3 ≈ 2,30 MeV; E_α ≈ 1,72 MeV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi massa akurat (bukan bilangan bulat) mengubah angka di digit ketiga desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan tidak ada kekeliruan nilai Q dan energi produk dari Bab 2 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E_n dengan rumus m_n / (m_α + m_n) alih-alih m_α / (m_α + m_n).</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan Orde Besaran Laju Reaksi dan Rapat Daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat daya p_fus untuk mendeteksi hasil simulasi yang tidak realistis. Fokus subbab: Uji kelayakan cepat rapat daya fusi (MW/m³) pada parameter n dan T tipikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk plasma 50–50 D–T, rapat daya fusi p_fus = (1/4) n² ⟨σv⟩ E_fus.</li>
    <li>Di T = 15 keV, ⟨σv⟩ ≈ 2,8 × 10⁻²² m³/s.</li>
    <li>Pada n = 10²⁰ m⁻³, p_fus bernilai sekitar 2 MW/m³.</li>
    <li>Angka ratusan MW/m³ hanya mungkin di B sangat tinggi atau ICF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_fus (MW/m³), n (10²⁰ m⁻³), ⟨σv⟩ (m³/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p_fus = 0,25 × (10²⁰)² × (2,8×10⁻²²) × (2,82×10⁻¹²) ≈ 1,97 × 10⁶ W/m³ ≈ 2,0 MW/m³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu artikel mengklaim plasma MCF pada n = 10²⁰ m⁻³ dan T = 15 keV dalam volume 100 m³ menghasilkan 5.000 MW (50 MW/m³), uji cepat langsung mendeteksi kejanggalan faktor 25×! Latihan: Hitung rapat daya fusi p_fus pada n = 2 × 10²⁰ m⁻³ dan T = 15 keV (⟨σv⟩ = 2,8 × 10⁻²² m³/s). (Kunci: ≈ 7,9 MW/m³). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai puncak di sumbu bisa 2–3× lebih besar daripada rata-rata volume.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi filter skeptisisme ilmiah bagi pembaca saat membaca klaim startup fusi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/4 untuk campuran 50–50 D–T (n_D = n_T = n/2 → n_D n_T = n²/4).</p>

  </details>

  <details>
  <summary><h3>E. Daftar Pemeriksaan Angka Rujukan ITER dan NIST</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun acuan angka baku untuk menghindari kontradiksi antar bab. Fokus subbab: Ringkasan angka jangkar yang wajib konsisten di seluruh laporan fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi konsistensi nilai Q = 10 (500 MW / 50 MW, lebih dari 300 s), Q = 5 (steady-state), triple product lebih dari 3 × 10²¹ keV·s·m⁻³, energi D–T 17,6 MeV (3,5 + 14,1 MeV), serta konstanta fisik NIST CODATA 2022.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka jangkar ITER Handbook 2026 &amp; NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio P_α / P_fus = 3,52 / 17,59 = 0,200; rasio P_n / P_fus = 14,07 / 17,59 = 0,800.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Q = 10 dengan P_fus = 500 MW, maka P_α = 100 MW, P_n = 400 MW, dan P_heat = 50 MW; cek Q = 5 P_α / P_heat = 5(100)/50 = 10 (konsisten). Latihan: Lakukan cek silang yang sama untuk target hipotetis P_fus = 750 MW dan P_heat = 50 MW. (Kunci: Q = 15; P_α = 150 MW; P_n = 600 MW; cek 5×150/50 = 15). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Revisi spesifikasi rekayasa fasilitas di masa depan wajib merujuk dokumen teknis resmi terbaru.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas data antar Buku 20 dan Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin angka daya dari dokumen lama tanpa memeriksa tanggal terbit atau mode operasi (pulsa vs steady-state).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Pemecahan Masalah Berjenjang dan Sintesis Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan lima soal integratif lintas bab untuk menguji penguasaan kuantitatif pembaca dari dasar hingga analisis sistem.</p>

  <details>
  <summary><h3>A. Soal Integratif 1: Neraca Daya dan Q Ilmiah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan definisi Q, fraksi alfa, dan konservasi daya 0-D. Fokus subbab: Menghitung Q, f_α, dan laju neutron dari data pengukuran bolometer dan daya pemanas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diketahui P_heat = 60 MW, daya hilang transport P_loss = 100 MW, daya radiasi P_rad = 40 MW pada kondisi tunak (dW/dt = 0).</li>
    <li>Dicari P_α, P_fus, Q, dan f_α.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_α = P_loss + P_rad − P_heat; P_fus = 5 P_α; Q = P_fus / P_heat; f_α = Q / (Q + 5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi berurutan memastikan neraca daya tertutup tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan data di atas, P_α = 100 + 40 − 60 = 80 MW; P_fus = 5 × 80 = 400 MW; Q = 400 / 60 ≈ 6,67; f_α = 80 / 140 = 57,1% (burning plasma). Latihan: Ulangi jika P_heat = 40 MW, P_loss = 120 MW, dan P_rad = 40 MW pada kondisi tunak. (Kunci: P_α = 120 MW; P_fus = 600 MW; Q = 15; f_α = 75%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada partikel alfa yang hilang sebelum termalisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih penggunaan serempak konsep Bab 8, 9, dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan P_rad saat merekonstruksi P_α dari P_loss.</p>

  </details>

  <details>
  <summary><h3>B. Soal Integratif 2: Evaluasi Dampak Pengenceran Abu Helium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi penalti daya fusi akibat akumulasi helium 4–8%. Fokus subbab: Menghitung kenaikan kepadatan atau medan magnet yang diperlukan untuk menutup rugi abu helium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktor awal tanpa abu (f_He = 0) beroperasi di P_fus = 500 MW.</li>
    <li>Kemudian f_He naik ke 0,08 pada n_e dan T tetap.</li>
    <li>Dicari daya fusi baru dan kenaikan B yang diperlukan (pada β tetap) untuk mengembalikan daya ke 500 MW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_DT / n_e = 1 − 2 f_He; P_fus ∝ (1 − 2 f_He)²; B_baru / B_lama = (1 − 2 f_He)^(−1/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena P_F ∝ n_DT² dan β² B⁴ ∝ p² (jika T tetap, perlu menaikkan n total).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f_He = 0,08, n_DT / n_e = 0,84 sehingga daya fusi turun menjadi 500 × 0,84² = 352,8 MW (hilang 147,2 MW!). Untuk mengembalikan P_fus hanya lewat kenaikan B (dengan β tetap dan n naik sebanding B²), dibutuhkan B_baru/B_lama = 1 / √0,84 ≈ 1,091 (+9,1% medan magnet). Latihan: Hitung daya fusi tersisa jika f_He = 0,06 dari P_fus awal 600 MW. (Kunci: 600 × 0,88² = 464,6 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tekanan elektron tetap naik proporsional saat B ditingkatkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembersihan helium Bab 9 dengan desain magnet.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis koreksi daya fusi sebagai (1 − f_He)² alih-alih (1 − 2 f_He)².</p>

  </details>

  <details>
  <summary><h3>C. Soal Integratif 3: Perhitungan Areal Density ICF dan Energi Pulsa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan parameter ρR, massa kapsul, dan daya termal pembangkit. Fokus subbab: Menentukan energi fusi per pulsa dan frekuensi tembakan pembangkit ICF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebuah pembangkit ICF memakai kapsul D–T bermassa 3 mg yang terkompresi hingga ρR = 4 g/cm².</li>
    <li>Dicari fraksi bakar f_b, energi fusi per pulsa E_target, dan frekuensi tembakan untuk mencapai P_fus = 1.800 MW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_b = ρR / (ρR + 6); E_target = f_b × m_DT × 338 MJ/mg; f_rep = P_fus / E_target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan energi dalam MJ dan daya dalam MW (MJ/s) sebelum membagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_b = 4 / (4 + 6) = 0,40 (40%). E_target = 0,40 × 3 × 338 = 405,6 MJ per tembakan. Untuk 1.800 MW, f_rep = 1.800 / 405,6 ≈ 4,44 Hz. Latihan: Jika massa kapsul diturunkan ke 1,5 mg dengan ρR = 3 g/cm², berapa f_b, E_target, dan f_rep untuk P_fus = 1.000 MW? (Kunci: f_b = 0,333; E_target = 169 MJ; f_rep ≈ 5,92 Hz). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan energi laser yang hilang menjadi sinar-X atau pantulan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan konsep ICF Bab 7 ke skala pembangkit listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor fraksi bakar f_b saat menghitung energi per kapsul.</p>

  </details>

  <details>
  <summary><h3>D. Soal Integratif 4: Beban Dinding Neutron dan Ketebalan Perisai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan kalkulasi geometri dinding dengan redaman eksponensial neutron. Fokus subbab: Menghitung beban dinding neutron rata-rata dan ketebalan baja-air peredam menuju kumparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktor fusi D–T berbentuk torus memiliki luas dinding A_wall = 500 m² dan P_fus = 1.250 MW.</li>
    <li>Dicari beban dinding neutron q_n, fluks neutron, dan tebal perisai untuk menurunkan fluks sebesar faktor 10⁷ (λ_att = 8,5 cm).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_n = 0,80 P_fus / A_wall; x = λ_att × ln(R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ln(10⁷) = 7 × 2,3026 ≈ 16,12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P_n = 0,80 × 1.250 = 1.000 MW → q_n = 1.000 / 500 = 2,0 MW/m². Tebal perisai x = 8,5 × 16,12 ≈ 137 cm (1,37 m). Latihan: Jika P_fus = 1.500 MW dan A_wall = 800 m², hitung q_n dan tebal perisai untuk redaman 10⁵ dengan λ_att = 8,0 cm. (Kunci: q_n = 1,5 MW/m²; x ≈ 92,1 cm). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketebalan nyata pada port diagnostik dan selimut pembiak tritium lebih bervariasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kalkulasi Bab 11 pada satu studi geometri utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai logaritma basis 10 (log₁₀) alih-alih logaritma natural (ln) pada rumus eksponensial.</p>

  </details>

  <details>
  <summary><h3>E. Soal Integratif 5: Evaluasi Kelayakan Termal p–¹¹B vs D–T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar mengapa fusi termal aneutronik jauh lebih sulit. Fokus subbab: Membandingkan Z_eff dan penalti Bremsstrahlung antara plasma D–T dan p–¹¹B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kepadatan elektron yang sama dan suhu mendekati optimum masing-masing, bandingkan rasio Z_eff (pangkat satu!) antara D–T (Z_eff = 1,0) dan p–¹¹B stoikiometris (ε = 0,2, Z_eff = 3,0) serta faktor tambahan √T dari P_brem ∝ n_e² Z_eff √T_e.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_brem ∝ n_e² Z_eff √T_e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio P_brem(p–¹¹B) / P_brem(D–T) = (Z_eff2 / Z_eff1) × √(T_e2 / T_e1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T_DT = 15 keV dan T_pB = 150 keV (10× lebih panas), rasio Bremsstrahlung ialah (3/1) × √10 ≈ 9,49 kali lebih tinggi! Latihan: Hitung rasio kenaikan Bremsstrahlung bila T_pB = 240 keV terhadap T_DT = 15 keV dengan Z_eff = 2,5. (Kunci: 2,5 × √16 = 10,0×). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini belum mencakup keuntungan mode non-termal T_i ≫ T_e.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian latihan kuantitatif sebelum kesimpulan dan transisi buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan daya fusi p–¹¹B hanya dari ketiadaan neutron tanpa memperhitungkan penalti Z_eff dan √T_e.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Transisi menuju Tokamak dan ITER</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum kesiapan pembaca dan menjembatani seluruh fondasi fusi termonuklir ke Buku 21.</p>

  <details>
  <summary><h3>A. Ringkasan Lima Hukum Kunci Fusi Termonuklir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum benang merah fisika dari Bab 1 hingga Bab 17. Fokus subbab: Intisari konsep D–T, Gamow, Lawson, Q, dan keseimbangan radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima fondasi wajib: defek massa menghasilkan 17,6 MeV (20% alfa, 80% neutron).</li>
    <li>Puncak Gamow mengoptimalkan ⟨σv⟩.</li>
    <li>Kriteria Lawson nTτ_E lebih dari 3 × 10²¹ keV·s·m⁻³.</li>
    <li>Q = 5 P_α / P_heat memisahkan break-even ilmiah dari listrik bersih.</li>
    <li>Neutron 14,1 MeV mendikte batas rekayasa material dan perisai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_DT = 17,6 MeV, nTτ_E, Q_sci, Q_eng, q_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh desain reaktor wajib lolos verifikasi serempak: kesetimbangan daya, batas β, batas Greenwald, dan ketahanan dpa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah rancangan mencapai Q = 10 namun beban dinding q_n = 15 MW/m² dan τ_E tidak terpenuhi, rancangan itu belum layak rekayasa. Latihan: Sebutkan berapa pembagian energi dalam MeV untuk partikel alfa dan neutron pada reaksi D–T serta berapa rasio P_n/P_α-nya. (Kunci: 3,5 MeV alfa dan 14,1 MeV neutron; rasio 4:1). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum dasar ini berlaku bagi semua reaktor D–T termal tanpa memandang geometri kurungannya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup menuju desain perangkat spesifik di Buku 21 dan 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengingat salah satu indikator (misalnya T tinggi) saja tanpa memeriksa n, τ_E, dan Z_eff.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Kelayakan Fisis Sebelum Membaca Desain Tokamak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penguasaan syarat prasyarat untuk memasuki Buku 21. Fokus subbab: Tujuh pertanyaan verifikasi mandiri yang wajib dapat dijawab pembaca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan reaksi D–T dan D–D.</li>
    <li>Menjelaskan kebutuhan pembiakan tritium.</li>
    <li>Menghitung produk triple Lawson.</li>
    <li>Mengonversi Q_sci ke Q_eng.</li>
    <li>Memahami faktor peaking profil dan abu helium.</li>
    <li>Membedakan burning plasma dan ignition.</li>
    <li>Menghitung q_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan prasyarat Buku 21 (7/7 indikator).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap butir prasyarat wajib memiliki contoh numerik terverifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian cepat butir 4: bila P_fus = 500 MW dan P_heat = 50 MW, pembaca langsung menjawab Q_sci = 10 dan f_α = 66,7%. Latihan: Uji mandiri butir 6: berapa nilai Q_sci saat pemanasan alfa P_α tepat sama dengan pemanasan eksternal P_heat? (Kunci: Q_sci = 5; f_α = 50%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri ini berfokus pada fisika plasma 0-D/1-D, belum masuk ke geometri magnet 3-D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk arsitektur toroidal dan poloidal di Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke spesifikasi kumparan tokamak tanpa memahami target nTτ_E.</p>

  </details>

  <details>
  <summary><h3>C. Peta Jalan Energi Fusi: Dari Eksperimen ke Pembangkit DEMO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan tonggak yang harus dibuktikan sebelum fusi komersial beroperasi. Fokus subbab: Tahapan transisi ilmiah dan teknis dari ITER menuju pembangkit listrik percontohan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (eksperimen burning plasma seperti ITER): membuktikan Q = 10 berpulsa dan Q = 5 stasioner serta integrasi sistem.</li>
    <li>Tahap 2 (DEMO): membuktikan listrik bersih kontinu, pembiakan tritium mandiri TBR lebih dari 1,05, dan ketahanan material dpa tinggi.</li>
    <li>Tahap 3: skala ekonomi komersial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ITER (Q = 10, 500 MW), DEMO (listrik bersih, TBR lebih dari 1,05).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target Q naik bertahap dari 1 (JET) → 10 (ITER) → lebih dari 25 (DEMO).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio peningkatan Q dari capaian eksperimen lampau Q ≈ 0,67 menuju target ITER Q = 10 ialah sekitar 15 kali lipat. Latihan: Jika DEMO menarget Q = 30 dibanding target ITER Q = 10, berapa kali lipat penurunan relatif kebutuhan daya pemanas eksternal per megawatt daya fusi? (Kunci: 3× lebih kecil). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jadwal komersialisasi bergantung pada laju terobosan material, magnet HTS, dan pendanaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan peran historis Buku 20 dalam konteks riset fusi global.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selesainya ITER otomatis langsung menyediakan listrik fusi murah di tahun berikutnya.</p>

  </details>

  <details>
  <summary><h3>D. Jembatan Konseptual Menuju Buku 21 (Tokamak &amp; ITER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas akhir Buku 20 agar tidak tumpang tindih dengan buku berikutnya. Fokus subbab: Pertanyaan geometri magnetik 3-D yang sengaja ditunda dari Buku 20 ke Buku 21.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Buku 20 kita telah memperlakukan plasma sebagai volume dengan parameter n, T, τ_E, dan β.</li>
    <li>Di Buku 21 kita akan membuka bagaimana medan magnet toroidal dan poloidal dipilin menjadi permukaan fluks magnetik, apa itu faktor keselamatan q, bagaimana arus plasma diinduksi transformator solenoid, serta desain rinci ITER.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_t (medan toroidal), B_p (medan poloidal), q (faktor keselamatan magnetik), divertor X-point.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah lanjut: menghubungkan hukum skala P_F ∝ β² B⁴ V_p ke geometri torus R (jari-jari mayor) dan a (jari-jari minor) dengan V_p ≈ 2π² R a².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk torus jari-jari mayor R = 6,2 m dan jari-jari minor a = 2,0 m (tanpa elongasi), volume dasar ialah 2π² × 6,2 × 4 ≈ 490 m³ (dengan elongasi κ ≈ 1,7 menjadi ~830 m³ seperti ITER). Latihan: Hitung volume torus ideal tanpa elongasi untuk R = 5,0 m dan a = 1,5 m. (Kunci: 2π² × 5,0 × 2,25 ≈ 222 m³). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus volume torus eliptis menyertakan faktor elongasi κ dan triangularitas δ yang dibahas tuntas di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung batas cakupan Buku 20 dengan pembukaan Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira medan magnet toroidal murni saja sudah cukup untuk mengurung plasma tanpa komponen poloidal.</p>

  </details>

  <details>
  <summary><h3>E. Rujukan Primer dan Tindak Lanjut Riset Mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca memverifikasi data terbaru langsung dari sumber primer. Fokus subbab: Panduan menelusuri dokumentasi teknis resmi ITER dan konstanta baku NIST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh konstanta fisik dasar harus mengacu NIST CODATA 2022 (SP 961).</li>
    <li>Parameter desain, Q, burning plasma, dan misi teknis ITER merujuk pada ITER Engineering Basis Handbook (2026) Vol. 1 Ch. 4.</li>
    <li>Fisika fusi magnetik/inersia dan plasma umum merujuk IAEA (2012) Fusion Physics (STI/PUB/1562) serta J. Wesson (2011) Tokamaks edisi ke-4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NIST CODATA 2022 (SP 961), ITER Engineering Basis Handbook (2026).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit sumber: pastikan setiap angka daya, suhu, dan fluks neutron memiliki sumber primer dan tahun terbit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konstanta elementer e = 1,602 176 634 × 10⁻¹⁹ C bersifat eksak menurut redefinisi SI dan tercantum resmi pada NIST CODATA 2022. Latihan: Jika suatu publikasi mengutip nilai Q = 10 untuk ITER, informasi mode operasi apa yang wajib ikut dicatat agar sitasi akurat? (Kunci: durasi pulsa lebih dari 300 s, P_fus = 500 MW, P_heat = 50 MW, mode induktif). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Laporan teknis rekayasa ITER dapat mengalami pembaruan revisi desain seiring kemajuan konstruksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 20 dengan standar literasi sumber primer yang kokoh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip blog populer tanpa melacak kembali dokumen teknis resmi ITER atau NIST.</p>

  </details>

</details>
