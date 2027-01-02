<h1>Diamagnetisme dan Paramagnetisme: Langevin dan Curie</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Membahas besaran magnetik SI (B, H, M, χ), diamagnetisme orbital (presesi Larmor dan Langevin), teorema Bohr–van Leeuwen, paramagnetisme Van Vleck, aturan Hund dan magneton Bohr efektif p<sub>eff</sub>, pemadaman orbital (orbital quenching) ion 3d vs pelindungan 4f, paramagnetisme klasik Langevin, fungsi Brillouin dan hukum Curie kuantum, interaksi dipol–dipol dan hukum Curie–Weiss, medan kristal (ZFS, Jahn–Teller), paramagnetisme Pauli dan diamagnetisme Landau pada logam, termodinamika magnetokalorik (ADR), serta metode ukur (Gouy, VSM, SQUID, EPR, neutron). <strong>Tidak</strong> membahas feromagnetisme dan domain magnetik (dibahas pada Buku 32).</p>

<p><strong>Rujukan Primer Utama:</strong> J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press (<a href="https://www.cambridge.org/core/books/magnetism-and-magnetic-materials/AD48BA551DAB58073C508F2613DB88C2">cambridge.org</a>); S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press (<a href="https://global.oup.com/academic/product/magnetism-in-condensed-matter-9780198505914">oup.com</a>); C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley (<a href="https://www.wiley.com/en-us/shop/general-physics/introduction-to-solid-state-physics-8th-edition-p-9780471415268">wiley.com</a>); NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">physics.nist.gov PDF</a>).</p>

<details>
<summary><h2>Bab 1: Besaran Dasar Magnetisme Materi dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menyepakati konvensi SI (B, H, M, χ) dan menegaskan bahwa feromagnetisme ditunda ke Buku 32.</p>

  <details>
  <summary><h3>A. Hubungan Dasar B, H, dan Magnetisasi M dalam Satuan SI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ketiga vektor medan magnet dasar agar tidak tertukar dengan sistem CGS. Fokus subbab: Definisi vektor rapat fluks magnetik B, kuat medan H, dan magnetisasi volumetrik M.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>B = μ₀(H + M) dalam satuan SI.</li>
    <li>H bersatuan A/m dan dihasilkan oleh arus bebas.</li>
    <li>M bersatuan A/m menyatakan momen dipol magnetik per satuan volume.</li>
    <li>B bersatuan tesla (T) merupakan medan total di dalam bahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ₀ = 4π × 10⁻⁷ N/A², B (T), H (A/m), M (A/m), m (momen magnetik, A·m² = J/T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medium linier isotropis: M = χ H sehingga B = μ₀(1 + χ) H = μ₀ μ_r H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah solenoida menghasilkan H = 1,0 × 10⁵ A/m pada bahan paramagnetik dengan χ = 2,0 × 10⁻⁴; maka M = 20 A/m dan μ₀M = 2,51 × 10⁻⁵ T, sehingga B ≈ 0,1257 T. Latihan: Hitung M dan μ₀M jika H = 5,0 × 10⁴ A/m dan χ = 3,0 × 10⁻⁴. (Kunci: M = 15 A/m; μ₀M ≈ 1,88 × 10⁻⁵ T). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya berlaku untuk bahan linier, homogen, dan isotropis tanpa histeresis.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi fondasi notasi SI bagi seluruh bab Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan B dengan μ₀H di dalam bahan atau mencampur konstanta 4π dari satuan CGS ke SI.</p>
  </details>

  <details>
  <summary><h3>B. Suseptibilitas Magnetik χ: Volumetrik, Massa, dan Molar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi data eksperimen suseptibilitas antar konvensi laboratorium. Fokus subbab: Konversi antara χ (tanpa satuan), χ_mass (m³/kg), dan χ_mol (m³/mol).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>suseptibilitas volumetrik χ = M/H bersifat tanpa satuan.</li>
    <li>literatur kimia/fisika sering melaporkan χ_mass = χ / ρ atau χ_mol = χ × V_m = χ × (M_r / ρ).</li>
    <li>perbedaan faktor 4π muncul saat membandingkan SI vs emu CGS (χ_SI = 4π χ_CGS).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ (rapat massa, kg/m³), V_m (volume molar, m³/mol), M_r (massa molar, kg/mol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>χ_mol = χ × (M_r / ρ); konversi CGS-emu ke SI: χ_SI = 4π χ_emu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air murni memiliki χ_SI = −9,04 × 10⁻⁶ dan ρ = 1.000 kg/m³, sehingga χ_mass = −9,04 × 10⁻⁹ m³/kg dan χ_mol = −9,04 × 10⁻⁶ × 1,8×10⁻⁵ ≈ −1,63 × 10⁻¹⁰ m³/mol. Latihan: Konversikan suseptibilitas CGS χ_CGS = 2,5 × 10⁻⁵ menjadi χ_SI. (Kunci: 4π × 2,5×10⁻⁵ ≈ 3,14 × 10⁻⁴). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Perlu ketelitian membaca satuan cm³/mol vs m³/mol dalam tabel buku teks lama.</p>

  <h4>Kaitan antarbab</h4>
  <p>Memungkinkan perbandingan langsung nilai χ teori Curie/Langevin dengan tabel NIST.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip nilai χ_CGS tanpa mengalikannya dengan 4π ketika dimasukkan ke rumus SI.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi Bahan: Diamagnetik vs Paramagnetik vs Orde Jangka Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi jenis respons magnetik dari grafik χ(T) dan M(H). Fokus subbab: Tanda dan orde besaran χ serta ketergantungannya terhadap suhu T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>diamagnetik memiliki χ negatif kecil (~−10⁻⁶ hingga −10⁻⁴) dan hampir bebas suhu.</li>
    <li>paramagnetik memiliki χ positif kecil (~10⁻⁵ hingga 10⁻³) yang umumnya mengikuti hukum Curie χ ∝ 1/T.</li>
    <li>feromagnetik (dibahas di Buku 32) memiliki magnetisasi spontan tanpa medan luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ kurang dari 0 (diamagnetik), χ lebih dari 0 (paramagnetik), μ_r = 1 + χ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: jika bahan ditolak ringan dari gradien medan magnet tinggi, bahan bersifat diamagnetik (χ negatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bismut (Bi) memiliki χ ≈ −1,66 × 10⁻⁴ (diamagnetik terkuat di antara unsur biasa), sedangkan oksigen cair memiliki χ ≈ +3,4 × 10⁻³ (paramagnetik). Latihan: Jika suatu garam pada 300 K memiliki χ = 1,2 × 10⁻⁴ dan pada 100 K menjadi 3,6 × 10⁻⁴, klasifikasikan sifat magnetiknya. (Kunci: paramagnetik hukum Curie, karena χ·T konstan = 0,036 K). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Logam sederhana memiliki paramagnetisme Pauli yang hampir bebas suhu (dibahas di Bab 11).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menegaskan batas cakupan Buku 31 terhadap Buku 32 (Feromagnetisme) dan Buku 33 (Antiferomagnetisme).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua logam bersifat feromagnetik atau bahwa bahan diamagnetik tidak berinteraksi dengan magnet.</p>
  </details>

  <details>
  <summary><h3>D. Momen Magnetik Atom dan Magneton Bohr μ_B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung μ_B dari konstanta dasar SI dan mengaitkannya dengan momentum sudut. Fokus subbab: Satuan alami momen dipol magnetik elektron dari mekanika kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>momentum sudut orbital L dan spin S elektron menghasilkan momen magnetik μ_L = −(e / 2m_e) L dan μ_S = −g_e (e / 2m_e) S.</li>
    <li>satuan kuantum alaminya ialah magneton Bohr μ_B = eħ / (2m_e) ≈ 9,274 × 10⁻²⁴ J/T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ = 1,054 572 × 10⁻³⁴ J·s, e = 1,602 177 × 10⁻¹⁹ C, m_e = 9,109 384 × 10⁻³¹ kg, g_e ≈ 2,002 319.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>μ_B = eħ / (2m_e). Energi Zeeman dipol magnetik dalam medan B: U = −m · B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai μ_B / k_B = 9,274×10⁻²⁴ / 1,381×10⁻²³ ≈ 0,6717 K/T; artinya medan 1 T membelah energi spin-½ (ΔU = 2μ_B B) setara suhu ≈ 1,34 K. Latihan: Hitung pemisahan energi Zeeman ΔU = 2μ_B B (dalam eV) untuk elektron bebas di dalam medan B = 5,0 T. (Kunci: ≈ 5,79 × 10⁻⁴ eV = 0,579 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Momen magnetik inti atom (~μ_N) sekitar 1.836 kali lebih kecil daripada μ_B karena massa proton.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi satuan dasar seluruh perhitungan paramagnetisme di Bab 5–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor g_e ≈ 2 pada momen spin elektron dibanding faktor g_L = 1 pada momen orbital.</p>
  </details>

  <details>
  <summary><h3>E. Energi Magnetik dan Gaya pada Dipol dalam Gradien Medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gaya Faraday/Gouy F_z = V χ (B / μ₀) dB/dz. Fokus subbab: Mengapa medan seragam hanya memutar dipol sedangkan gradien medan menarik atau menolak bahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam medan seragam B, dipol mengalami torsi τ = m × B namun gaya bersih nol.</li>
    <li>gaya F = ∇(m · B) hanya muncul jika terdapat gradien medan ∇B.</li>
    <li>bahan paramagnetik tertarik ke medan kuat, diamagnetik terdorong menjauh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U = −∫ M · dB, F_z = (χ V / μ₀) B (dB/dz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gaya levitasi diamagnetik di atas magnet vertikal: F_z melawan mg → B (dB/dz) ≥ μ₀ ρ g / |χ|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air (ρ = 1.000 kg/m³, χ = −9,04×10⁻⁶) dapat dilevitasi bila B (dB/dz) = (4π×10⁻⁷ × 1.000 × 9,81) / 9,04×10⁻⁶ ≈ 1.364 T²/m! Latihan: Hitung nilai B (dB/dz) minimum untuk melevitasi bismut (ρ = 9.780 kg/m³, χ = −1,66 × 10⁻⁴). (Kunci: ≈ 726 T²/m). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Keseimbangan levitasi juga menuntut stabilitas lateral (cekungan medan sesuai pengecualian teorema Earnshaw).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjelaskan prinsip kerja neraca magnetik Gouy dan Faraday yang dibahas pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahan diamagnetik terangkat oleh medan magnet yang sangat kuat namun seragam (gradien nol).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Teori Klasik Diamagnetisme: Presesi Larmor dan Langevin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan hukum diamagnetisme Langevin dari perubahan frekuensi orbit elektron oleh induksi Faraday.</p>

  <details>
  <summary><h3>A. Presesi Larmor Elektron dalam Medan Magnet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi sudut Larmor ω_L = eB / (2m_e). Fokus subbab: Asal munculnya momentum sudut tambahan akibat gaya Lorentz saat medan B dinyalakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>menurut hukum induksi Faraday, saat medan B dinaikkan dari 0 ke nilai akhir secara adiabatik, muncul medan listrik melingkar yang mempercepat atau memperlambat elektron orbital.</li>
    <li>perubahan kecepatan sudut orbit tepat sebesar frekuensi Larmor ω_L = eB / (2m_e), searah untuk menciptakan medan lawan (hukum Lenz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_L = eB / (2m_e) (rad/s), ΔI = −e ω_L / (2π) (perubahan arus loop).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Momen dipol induksi per elektron: Δm = ΔI × π ⟨ρ²⟩ = −(e² B / 4m_e) ⟨ρ²⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada medan B = 1,0 T, frekuensi sudut Larmor elektron adalah ω_L = 1,602×10⁻¹⁹ / (2 × 9,109×10⁻³¹) ≈ 8,79 × 10¹⁰ rad/s (≈ 14,0 GHz). Latihan: Hitung ω_L elektron pada medan B = 4,0 T. (Kunci: ≈ 3,52 × 10¹¹ rad/s ≈ 56,0 GHz). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya berlaku jika ω_L jauh lebih kecil daripada frekuensi orbit asli elektron ω₀ (~10¹⁶ rad/s).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi langkah awal penurunan rumus suseptibilitas diamagnetik Langevin pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan frekuensi Larmor ω_L = eB/(2m_e) dengan frekuensi siklotron ω_c = eB/m_e (beda faktor 2!).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Suseptibilitas Diamagnetik Langevin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus Langevin χ_dia = −(μ₀ N Z e² / 6 m_e) ⟨r²⟩. Fokus subbab: Hubungan antara rata-rata kuadrat jari-jari bola elektron ⟨r²⟩ dan χ_dia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>untuk distribusi muatan atom yang simetris bola, proyeksi kuadrat jarak terhadap sumbu z memenuhi ⟨ρ²⟩ = ⟨x² + y²⟩ = (2/3) ⟨r²⟩.</li>
    <li>menjumlahkan seluruh Z elektron dalam N atom per satuan volume menghasilkan suseptibilitas diamagnetik negatif yang tidak bergantung pada suhu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N (kerapatan jumlah atom, m⁻³), Z (jumlah elektron per atom), ⟨r²⟩ (m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>χ_dia = −(μ₀ N Z e² / 6 m_e) ⟨r²⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gas helium pada STP (N = 2,69×10²⁵ m⁻³, Z = 2, ⟨r²⟩ ≈ 3,6×10⁻²¹ m²), rumus Langevin memberi χ_dia = −(4π×10⁻⁷ × 2,69×10²⁵ × 2 × (1,602×10⁻¹⁹)² × 3,6×10⁻²¹) / (6 × 9,109×10⁻³¹) ≈ −1,14 × 10⁻⁹. Latihan: Jika ⟨r²⟩ sebuah atom kulit luar 2× lebih besar pada N dan Z sama, berapa kali lebih besar |χ_dia|-nya? (Kunci: 2× lebih besar). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Akurat untuk atom/ion kulit tertutup (gas mulia, ion alkali-halida); kurang tepat untuk molekul non-simetris.</p>

  <h4>Kaitan antarbab</h4>
  <p>Memperlihatkan mengapa semua materi memiliki kontribusi diamagnetik dasar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahan diamagnetik memiliki momen magnetik permanen saat medan luar nol.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Lenz Kuantum dan Teorema Bohr–van Leeuwen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan inti pembuktian teorema Bohr–van Leeuwen tentang tidak adanya magnetisasi klasik. Fokus subbab: Mengapa magnetisme dalam kesetimbangan termal mustahil dijelaskan secara klasik murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam fisika statistik klasik murni, pergeseran momentum kanonik p → p − qA di dalam integral fungsi partisi dapat diserap melalui substitusi variabel.</li>
    <li>akibatnya energi bebas Helmholtz tidak bergantung pada B sehingga M = 0 secara identik! Magnetisme materi (termasuk diamagnetisme dan paramagnetisme) pada hakikatnya adalah fenomena kuantum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_cl = ∫∫ exp(−H(q, p−qA) / k_B T) dq dp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena batas integral momentum dari −∞ ke +∞, perubahan variabel p' = p − qA menghilangkan B dari Z_cl.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Akibat teorema Bohr–van Leeuwen, diamagnetisme Langevin hanya bertahan dalam mekanika kuantum karena orbit elektron terkuantisasi (tidak bebas mengambil energi kontinu). Latihan: Sebutkan dua sifat kuantum yang mematahkan teorema Bohr–van Leeuwen di zat padat. (Kunci: kuantisasi tingkat energi/orbit dan keberadaan spin intrinsik elektron). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya berlaku pada kesetimbangan termal tanpa efek mekanika kuantum atau batas kinetik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Memberi landasan teoretis bagi peralihan ke formulasi kuantum di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap model loop arus klasik Langevin sudah lengkap secara termodinamika tanpa kuantisasi.</p>
  </details>

  <details>
  <summary><h3>D. Kontribusi Ion Kulit Tertutup dan Aturan Aditivitas Pascal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan konstanta Pascal untuk memprediksi χ_mol senyawa kulit tertutup. Fokus subbab: Menaksir suseptibilitas diamagnetik molekul organik dan garam ionik secara kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada banyak molekul kovalen dan garam ionik, suseptibilitas diamagnetik molar total hampir sama dengan penjumlahan kontribusi tiap atom/ion ditambah koreksi ikatan rangkap/cincin (konstanta Pascal).</li>
    <li>hal ini sering dipakai dalam koreksi latar belakang eksperimen paramagnetisme.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_mol,dia ≈ Σ χ_atom + Σ λ_ikatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi sinyal paramagnetik murni: χ_para = χ_terukur − χ_dia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada senyawa ionik garam kompleks besar (M_r ≈ 500 g/mol), koreksi diamagnetik tipikal berada di kisaran χ_dia ≈ −0,5 × M_r × 10⁻⁶ emu/mol ≈ −2,5 × 10⁻⁴ emu/mol (≈ −3,1 × 10⁻⁹ m³/mol SI). Latihan: Jika χ_mol terukur suatu garam adalah +1,5 × 10⁻⁸ m³/mol dan koreksi diamagnetik Pascal adalah −2,0 × 10⁻⁹ m³/mol, berapa χ_mol,para murninya? (Kunci: 1,7 × 10⁻⁸ m³/mol). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Kurang akurat untuk senyawa aromatik terkonjugasi dengan arus cincin delokalisasi besar (seperti grafit/benzena).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi teknik wajib saat mengolah data eksperimen magnetometri SQUID di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koreksi diamagnetik pada sampel paramagnetik suhu tinggi saat sinyal 1/T melemah.</p>
  </details>

  <details>
  <summary><h3>E. Diamagnetisme Kuat pada Grafena, Grafit, dan Bismut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan ukuran orbit siklotron elektron pita energi dengan diamagnetisme raksasa. Fokus subbab: Penyebab elektron efektif bermassa kecil m* menghasilkan |χ_dia| ratusan kali lipat lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada semilogam seperti bismut dan grafit pirolitik, elektron konduksi dekat titik Dirac atau tepi pita memiliki massa efektif m* sangat kecil.</li>
    <li>berdasarkan teori Landau, |χ_Landau| berbanding terbalik dengan m*², sehingga diamagnetisme anisotropiknya jauh melampaui prediksi Langevin atomik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m* (massa efektif elektron), χ_dia(Bi) ≈ −1,66 × 10⁻⁴, χ_dia,⊥(grafit) ≈ −4,5 × 10⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk grafit, suseptibilitas tegak lurus bidang karbon puluhan kali lebih negatif daripada sejajar bidang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio suseptibilitas diamagnetik bismut (−1,66×10⁻⁴) dibanding air (−9,04×10⁻⁶) ialah ≈ 18,4 kali lebih kuat! Latihan: Jika suatu bahan semilogam anisotropik memiliki χ_∥ = −2,0 × 10⁻⁵ dan χ_⊥ = −3,0 × 10⁻⁴, berapa rasio anisotropi diamagnetiknya? (Kunci: 15×). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Belum mencakup fenomena diamagnetisme sempurna (χ = −1, efek Meissner) pada superkonduktor yang dibahas di Buku 34.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi jembatan menuju diamagnetisme Landau pada elektron bebas Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua bahan diamagnetik selalu bersifat isotropik dan berorde 10⁻⁶.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Formulasi Kuantum Diamagnetisme dan Paramagnetisme Van Vleck</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori perturbasi orde kedua pada Hamiltonian elektron dalam medan magnet B.</p>

  <details>
  <summary><h3>A. Hamiltonian Elektron dalam Potensial Vektor A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi suku Zeeman dan suku Larmor dari ekspansi Hamiltonian. Fokus subbab: Substitusi minimal p → p + eA menghasilkan suku paramagnetik (linier B) dan diamagnetik (B²).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dengan memilih gauge simetris A = (1/2)(B × r) untuk medan seragam B = B ẑ, ekspansi (p + eA)² / (2m_e) memunculkan dua suku magnetik: suku linier μ_B (L_z + g_e S_z) B (paramagnetisme Zeeman) dan suku kuadratik (e² B² / 8m_e)(x² + y²) (diamagnetisme Larmor).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A = (1/2)(B × r), H_mag = μ_B (L + g_e S)·B + (e² / 8m_e)(B × r)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suku kuadratik menghasilkan pergeseran energi ΔE_dia = (e² B² / 8m_e) ⟨x² + y²⟩ positif (menolak medan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena χ = −(μ₀ / V) ∂²E / ∂B², turunan kedua dari suku positif ΔE_dia langsung menghasilkan suseptibilitas negatif χ_dia = −(μ₀ e² / 4m_e) ⟨x² + y²⟩ / V. Latihan: Untuk satu mol atom dengan ⟨x²+y²⟩ = (2/3)⟨r²⟩, verifikasi faktor 1/4 × 2/3 sama dengan berapa? (Kunci: 1/6, persis sama dengan rumus Langevin!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pemilihan gauge lain hanya menggeser fasa fungsi gelombang tanpa mengubah besaran fisis χ.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengonfirmasi rumus klasik Bab 2 secara eksak dari mekanika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suku (e²/8m_e)(B × r)² selalu dapat diabaikan pada atom kulit tertutup (padahal justru itu satu-satunya suku aktif!).</p>
  </details>

  <details>
  <summary><h3>B. Teori Perturbasi Orde Kedua dan Rumus Van Vleck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi terjadinya paramagnetisme Van Vleck pada ion ber-J = 0. Fokus subbab: Munculnya kontribusi paramagnetik bebas suhu akibat pencampuran keadaan dasar dan eksitasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada perturbasi orde kedua, energi keadaan dasar |0⟩ bergeser sebesar ΔE_VV = −Σ_n |⟨n| μ_B(L + g_e S)·B |0⟩|² / (E_n − E_0).</li>
    <li>karena pembilangnya B² dan tandanya selalu negatif, suku ini menghasilkan suseptibilitas paramagnetik positif χ_VV yang tidak bergantung pada suhu selama k_B T ≪ E_n − E_0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_n = E_n − E_0 (celah energi keadaan eksitasi), χ_VV lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>χ_VV ≈ 2 N μ₀ μ_B² Σ_n |⟨n| L_z + g_e S_z |0⟩|² / (E_n − E_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila celah energi keadaan eksitasi pertama Δ = 0,1 eV dibandingkan Δ = 1,0 eV (10× lebih kecil), maka kontribusi paramagnetik Van Vleck melonjak 10 kali lebih besar! Latihan: Hitung orde besaran χ_mol,VV jika |⟨n|L_z|0⟩|² = 1 dan Δ = 1,0 eV (1,602×10⁻¹⁹ J; N_A = 6,022×10²³). (Kunci: ≈ 8,1 × 10⁻¹⁰ m³/mol). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Jika celah energi Δ sebanding k_B T (seperti pada ion Eu³⁺ dan Sm³⁺), populasi termal keadaan eksitasi mulai aktif dan χ menjadi bergantung suhu.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjelaskan penyimpangan paramagnetisme lemah pada logam transisi tertentu dan kompleks kulit tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion dengan keadaan dasar J = 0 (seperti Eu³⁺ atau Co³⁺ spin-rendah) selalu bersifat diamagnetik murni.</p>
  </details>

  <details>
  <summary><h3>C. Persaingan Diamagnetisme Larmor vs Van Vleck pada Ion Kulit Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tanda total χ berdasarkan selisih |χ_dia| dan χ_VV. Fokus subbab: Mengapa ion seperti MnO₄⁻ menunjukkan paramagnetisme lemah bebas suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada molekul atau ion kompleks tak simetris (tidak bola), momentum sudut orbital L_z tidak ber-komutasi dengan potensial kristal sehingga elemen matriks luar diagonal ⟨n|L_z|0⟩ tidak nol.</li>
    <li>jika celah HOMO–LUMO relatif kecil, χ_VV positif dapat mengalahkan |χ_dia| negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_tot = χ_dia + χ_VV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada atom gas mulia simetris bola (He, Ne, Ar), ⟨n|L_z|0⟩ = 0 sehingga χ_VV = 0 murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ion MnO₄⁻ (d⁰, tanpa elektron tak berpasangan) justru bersifat paramagnetik lemah karena transisi transfer muatan berenergi relatif rendah membuat χ_VV lebih besar daripada |χ_dia|. Latihan: Jika suatu ion memiliki χ_dia = −1,2 × 10⁻⁸ m³/mol dan χ_VV = +1,8 × 10⁻⁸ m³/mol, berapa χ_tot dan sifat magnetiknya? (Kunci: +0,6 × 10⁻⁸ m³/mol; paramagnetik lemah bebas suhu). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pemisahan eksperimental χ_dia dan χ_VV pada satu suhu sulit dilakukan tanpa data suhu atau perhitungan ab-initio.</p>

  <h4>Kaitan antarbab</h4>
  <p>Melengkapi gambaran koreksi latar belakang Pascal dari Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap senyawa dengan nol elektron tak berpasangan pasti memiliki χ negatif.</p>
  </details>

  <details>
  <summary><h3>D. Tingkat Landau dan Kuantisasi Orbit Elektron Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak energi antar tingkat Landau ħω_c. Fokus subbab: Pengantar singkat perubahan rapat keadaan elektron dalam medan magnet B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam medan magnet seragam B ẑ, gerak elektron bebas pada bidang x–y terkuantisasi menjadi tingkat-tingkat Landau berenergi E_n = (n + 1/2) ħω_c dengan ω_c = eB / m_e.</li>
    <li>perubahan distribusi energi inilah yang mendasari diamagnetisme Landau elektron konduksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_n = (n + 1/2) ħω_c + ħ² k_z² / (2m_e), ħω_c = 2 μ_B B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pengamatan osilasi kuantum (de Haas–van Alphen): ħω_c ≫ k_B T dan ω_c τ ≫ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B = 10 T, jarak energi tingkat Landau elektron bebas ialah ħω_c = 2 μ_B B = 2 × 9,274×10⁻²⁴ × 10 ≈ 1,85 × 10⁻²² J ≈ 1,16 meV (setara suhu ~13,4 K). Latihan: Hitung ħω_c (dalam meV) pada medan B = 5,0 T. (Kunci: ≈ 0,58 meV). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada suhu ruang (k_B T ≈ 25 meV), efek osilasi Landau terhapus oleh pelebaran termal dan hanya menyisakan rata-rata χ_Landau.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyiapkan perbandingan χ_Landau = −(1/3) χ_Pauli pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak tingkat Landau adalah μ_B B (padahal 2 μ_B B untuk m* = m_e).</p>
  </details>

  <details>
  <summary><h3>E. Contoh Perbandingan Orde Besaran Semua Suku Suseptibilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kontribusi dominan pada isolator, logam sederhana, dan garam paramagnetik. Fokus subbab: Ringkasan skala numerik χ_dia, χ_VV, χ_Pauli, dan χ_Curie pada 300 K.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada 300 K: diamagnetisme inti ≈ −10⁻⁶ hingga −10⁻⁵.</li>
    <li>Van Vleck ≈ +10⁻⁶ hingga +10⁻⁵.</li>
    <li>paramagnetisme Pauli logam ≈ +10⁻⁵ (bebas suhu).</li>
    <li>paramagnetisme Curie garam ≈ +10⁻⁴ hingga +10⁻³ (dan naik 100× pada 3 K!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kelas utama: χ bebas suhu (dia, VV, Pauli) vs χ ∝ 1/T (Curie).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara eksperimen terbaik memisahkan keempat suku ialah mengukur kurva χ(T) dari 2 K hingga 300 K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah sampel pada 300 K tampak sedikit diamagnetik (χ = −2×10⁻⁶) namun mengandung sedikit pengotor paramagnetik Curie, saat didinginkan ke 3 K suku Curie naik 100× sehingga total χ berubah menjadi positif kuat! Latihan: Jika χ_tot(T) = χ₀ + C/T dengan χ₀ = −1,0 × 10⁻⁵ dan C = 3,0 × 10⁻³ K, pada suhu T berapa χ_tot tepat bernilai nol? (Kunci: T = 300 K). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pendekatan C/T mulai meleset pada suhu sangat rendah (μ_B B ~ k_B T) ketika saturasi Brillouin muncul.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjembatani pembahasan diamagnetisme (Bab 2–3) ke paramagnetisme Curie (Bab 4–6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan kemurnian bahan diamagnetik hanya dari satu titik ukur di suhu ruang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Struktur Elektronik Atom, Aturan Hund, dan Momen Efektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali cara menentukan bilangan kuantum S, L, dan J keadaan dasar ion paramagnetik.</p>

  <details>
  <summary><h3>A. Pengisian Orbital dan Ketiga Aturan Hund</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan S, L, dan J bagi ion logam transisi 3d dan lantanida 4f. Fokus subbab: Prosedur baku menentukan simbol suku spektroskopi ²ˢ⁺¹L_J untuk ion bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Hund 1: maksimalkan spin total S (untuk mengurangi tolakan Coulomb lewat efek pertukaran).</li>
    <li>Aturan Hund 2: maksimalkan momentum sudut orbital L yang konsisten dengan S.</li>
    <li>Aturan Hund 3: J = |L − S| untuk kulit kurang dari setengah penuh, J = L + S untuk kulit lebih dari setengah penuh (setengah penuh: L = 0, J = S).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol suku: ²ˢ⁺¹L_J dengan L = 0,1,2,3,4,5,6 ↔ S,P,D,F,G,H,I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misal ion dengan 7 elektron pada kulit d (kapasitas 10): 5 spin ↑ (+½) dan 2 spin ↓ (−½) → S = 3/2; L = (2+1+0−1−2) + (2+1) = 3 (F); lebih dari setengah penuh → J = 3 + 3/2 = 9/2 → ⁴F_9/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ion Mn²⁺ / Fe³⁺ (3d⁵, setengah penuh) memiliki S = 5/2, L = 0, J = 5/2 → ⁶S_5/2. Latihan: Tentukan S, L, J, dan simbol suku keadaan dasar untuk ion Nd³⁺ (4f³, 3 elektron pada 7 orbital m_l = +3..−3). (Kunci: S = 3/2, L = 3+2+1 = 6 (I), kurang dari setengah penuh → J = |6 − 3/2| = 9/2 → ⁴I_9/2). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Aturan Hund berlaku bagi ion bebas; pada kristal 3d, medan kristal dapat memecah degenerasi orbital dan meredam L.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi input utama perhitungan faktor g Landé pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan J = L + S untuk kulit yang kurang dari setengah penuh.</p>
  </details>

  <details>
  <summary><h3>B. Faktor g Landé dan Proyeksi Momen Magnetik Total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor g Landé g_J untuk sembarang suku ²ˢ⁺¹L_J. Fokus subbab: Penurunan nilai g_J dari penjumlahan vektor J = L + S.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>karena rasio giromagnetik spin (g_s ≈ 2) dua kali lipat orbital (g_L = 1), vektor momen magnetik tidak tepat sejajar dengan J.</li>
    <li>proyeksi efektifnya sepanjang J ditentukan faktor g Landé: g_J = 1 + [J(J+1) + S(S+1) − L(L+1)] / [2J(J+1)].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_J (tanpa satuan), μ_eff = g_J √[J(J+1)] μ_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek khusus: bila L = 0 (murni spin), J = S → g_J = 2; bila S = 0 (murni orbital), J = L → g_J = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Nd³⁺ (⁴I_9/2: S=3/2, L=6, J=9/2), J(J+1)=99/4, S(S+1)=15/4, L(L+1)=42 → g_J = 1 + (24,75 + 3,75 − 42) / 49,5 = 1 − 13,5/49,5 = 8/11 ≈ 0,727. Latihan: Hitung g_J untuk ion Gd³⁺ (4f⁷, ⁸S_7/2: S = 7/2, L = 0, J = 7/2). (Kunci: g_J = 2,000). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Rumus memakai pendekatan g_s = 2 persis; koreksi QED g_e = 2,0023 hanya mengubah digit keempat.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan aturan Hund Bab 4A dengan besar momen magnetik efektif Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai g_J = 2 untuk semua ion tanah jarang (4f) yang memiliki momen orbital L besar.</p>
  </details>

  <details>
  <summary><h3>C. Momen Magneton Bohr Efektif (p_eff)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung μ_eff untuk ion lantanida (4f) dan membandingkannya dengan data eksperimen. Fokus subbab: Perbandingan p_eff = g_J √[J(J+1)] antara teori dan pengukuran hukum Curie.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dari hukum Curie, konstanta C berbanding lurus dengan kuadrat momen magnetik efektif μ_eff² = p_eff² μ_B² dengan p_eff = g_J √[J(J+1)].</li>
    <li>untuk sebagian besar ion lantanida 4f, kulit 4f terlindung rapi oleh kulit 5s/5p sehingga kesesuaian teori–eksperimen luar biasa akurat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_eff = g_J √[J(J+1)] (satuan magneton Bohr μ_B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh cepat: Gd³⁺ (⁸S_7/2): g_J = 2, J = 7/2 → p_eff = 2 × √(3,5 × 4,5) = √63 ≈ 7,94 μ_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Nd³⁺ (g_J = 8/11, J = 9/2), p_eff = (8/11) × √(4,5 × 5,5) = 0,727 × 4,975 ≈ 3,62 μ_B (sangat cocok dengan eksperimen ~3,5–3,6 μ_B!). Latihan: Hitung p_eff teoretis untuk ion Dy³⁺ (4f⁹, ⁶H_15/2: S = 5/2, L = 5, J = 15/2, g_J = 4/3). (Kunci: (4/3)√(7,5×8,5) ≈ 10,65 μ_B). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pengecualian utama pada 4f ialah Sm³⁺ dan Eu³⁺ karena celah multiplet spin-orbit rendah yang mendekati k_B T di 300 K.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi jembatan numerik menuju konstanta Curie pada Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan momen magnetik jenuh g_J × J dengan momen efektif g_J √[J(J+1)].</p>
  </details>

  <details>
  <summary><h3>D. Pemadaman Momentum Orbital (Orbital Quenching) pada Ion 3d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran medan kristal pada ion 3d yang terekspos di permukaan atom. Fokus subbab: Mengapa suseptibilitas garam logam transisi 3d mengikuti rumus spin-only μ_eff = 2√[S(S+1)].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>berbeda dari elektron 4f yang tersembunyi di dalam, elektron 3d berada di kulit terluar dan merasakan medan listrik kristal ligan sangat kuat.</li>
    <li>medan kristal memecah degenerasi orbital dan mengunci sumbu orbital sehingga rata-rata ⟨L_z⟩ = 0 (orbital quenching).</li>
    <li>akibatnya eksperimen mendekati nilai spin-only p_eff = √[n(n+2)].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = 2S (jumlah elektron tak berpasangan), p_spin-only = 2√[S(S+1)] = √[n(n+2)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai cepat: n=1 → 1,73 μ_B; n=2 → 2,83 μ_B; n=3 → 3,87 μ_B; n=4 → 4,90 μ_B; n=5 → 5,92 μ_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ion Cr³⁺ (3d³, ⁴F_3/2) memiliki nilai bebas p_eff = 0,77 μ_B (g_J = 2/5), namun hasil eksperimen garam menunjukkan 3,8 μ_B — tepat sesuai prediksi spin-only √[3(5)] = √15 ≈ 3,87 μ_B! Latihan: Hitung prediksi spin-only untuk ion Ni²⁺ (3d⁸, n = 2 elektron tak berpasangan). (Kunci: √[2(4)] = √8 ≈ 2,83 μ_B). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada ion 3d lebih dari setengah penuh (seperti Co²⁺ dan Ni²⁺), kopling spin-orbit memulihkan sebagian kecil L sehingga p_eff sedikit di atas spin-only.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengontraskan sifat ion 3d (terekspos) vs 4f (terlindung) pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai p_eff ion bebas untuk garam Cr³⁺ atau Cu²⁺ sehingga selisih besar terhadap data laboratorium.</p>
  </details>

  <details>
  <summary><h3>E. Kompleks Spin Tinggi vs Spin Rendah pada Medan Ligan Oktahedral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi keadaan paramagnetik atau diamagnetik ion d⁶ berdasarkan kekuatan ligan. Fokus subbab: Pembelahan energi orbital d menjadi t₂g dan e_g sebesar Δ_oct terhadap energi pemasangan P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam geometri oktahedral, lima orbital d terbelah menjadi tiga orbital bawah (t₂g) dan dua orbital atas (e_g) dengan celah Δ_oct.</li>
    <li>bila ligan lemah (Δ_oct kurang dari P), elektron mengisi e_g terlebih dahulu (spin tinggi, paramagnetik kuat).</li>
    <li>bila ligan kuat (Δ_oct lebih dari P), elektron berpasangan di t₂g (spin rendah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_oct (pemisahan medan kristal), P (energi pemasangan elektron).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ion d⁶ (misal Fe²⁺ atau Co³⁺): spin tinggi t₂g⁴ e_g² (n = 4, μ_eff ≈ 4,90 μ_B) vs spin rendah t₂g⁶ e_g⁰ (n = 0, diamagnetik!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompleks [Fe(H₂O)₆]²⁺ (ligan lemah) bersifat spin tinggi dengan n = 4 (μ_eff ≈ 4,90 μ_B), sedangkan [Fe(CN)₆]⁴⁻ (ligan kuat) bersifat spin rendah t₂g⁶ (n = 0, diamagnetik). Latihan: Tentukan nilai n dan μ_eff spin-only untuk ion Co²⁺ (3d⁷) dalam keadaan spin tinggi vs spin rendah. (Kunci: tinggi n=3 → 3,87 μ_B; rendah n=1 → 1,73 μ_B). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Beberapa senyawa transisi berada tepat di batas Δ_oct ≈ P sehingga mengalami fenomena spin-crossover terhadap suhu.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan kimia koordinasi dengan magnetisme eksperimental Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan ion Fe²⁺ selalu memiliki momen 4,9 μ_B tanpa memeriksa kekuatan ligan di sekitarnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Paramagnetisme Klasik Langevin dan Ambang Kejenuhan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan fungsi Langevin L(x) untuk dipol magnetik klasik bebas orientasi dalam suhu T dan medan B.</p>

  <details>
  <summary><h3>A. Fungsi Partisi Klasik dan Penurunan Fungsi Langevin L(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus magnetisasi M(x) = N m L(x) dengan x = mB / (k_B T). Fokus subbab: Integral orientasi ruang bola θ dari 0 sampai π untuk energi U = −m B cos θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>secara klasik, dipol magnetik m bebas mengambil sembarang sudut θ terhadap medan B dengan bobot Boltzmann exp(x cos θ).</li>
    <li>merata-ratakan ⟨cos θ⟩ di atas bola satuan menghasilkan fungsi Langevin L(x) = coth(x) − 1/x.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x = mB / (k_B T) (tanpa satuan), M_s = N m (magnetisasi jenuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L(x) = coth(x) − 1/x. Batas x → 0: L(x) ≈ x/3 − x³/45; batas x → ∞: L(x) → 1 − 1/x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x = 1,0, coth(1) ≈ 1,3130 sehingga L(1) = 1,3130 − 1 = 0,3130 (31,3% dari magnetisasi jenuh!). Latihan: Hitung nilai pendekatan linier x/3 untuk x = 0,30 dan bandingkan dengan nilai eksak coth(0,30) − 1/0,30 ≈ 0,0994. (Kunci: x/3 = 0,1000; selisih hanya ~0,6%). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Mengasumsikan dipol tidak saling berinteraksi satu sama lain dan orientasi sudut bersifat kontinu (batas J → ∞).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menurunkan hukum Curie klasik sebagai limit medan lemah / suhu tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pendekatan linier M ∝ B/T tetap akurat ketika mB ≈ k_B T.</p>
  </details>

  <details>
  <summary><h3>B. Limit Medan Lemah: Hukum Curie Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta Curie C dari kerapatan N dan momen dipol m. Fokus subbab: Substitusi L(x) ≈ x/3 menghasilkan suseptibilitas χ = μ₀ N m² / (3 k_B T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada suhu kamar dan medan laboratorium biasa (B ≈ 1 T), x = mB/(k_B T) jauh lebih kecil dari 1.</li>
    <li>ekspansi Taylor L(x) ≈ x/3 langsung melahirkan hukum Curie χ = C / T dengan C = μ₀ N m² / (3 k_B).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C (konstanta Curie, satuan K), χ = M / H ≈ μ₀ M / B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>χ = C / T, dengan C = μ₀ N m² / (3 k_B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 1 μ_B (9,274×10⁻²⁴ J/T), B = 1 T, dan T = 300 K, parameter x = 9,274×10⁻²⁴ / (1,381×10⁻²³ × 300) = 2,24 × 10⁻³ (sangat kecil dibanding 1, sehingga hukum Curie sangat akurat!). Latihan: Hitung nilai x untuk m = 5 μ_B, B = 2 T, dan T = 300 K. (Kunci: ≈ 0,0224). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada bahan nyata dengan interaksi kecil antar dipol, hukum Curie berubah menjadi hukum Curie–Weiss χ = C / (T − θ_CW).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi bentuk klasik pembanding bagi hukum Curie kuantum (Brillouin) pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/3 dari rata-rata sudut tiga dimensi ⟨cos²θ⟩ = 1/3.</p>
  </details>

  <details>
  <summary><h3>C. Limit Medan Kuat dan Kejenuhan Magnetisasi (Saturation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase kejenuhan magnetik pada suhu kriogenik 2–4 K. Fokus subbab: Perilaku asimtotik L(x) → 1 saat B/T sangat besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>saat suhu diturunkan ke beberapa kelvin di medan magnet tinggi (5–10 T), energi Zeeman mB melampaui energi acak termal k_B T sehingga sebagian besar dipol sejajar dengan medan luar.</li>
    <li>magnetisasi mendekati nilai jenuh M_s = N m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_s = N m (A/m), x = mB / (k_B T) ≫ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan kejenuhan klasik: M / M_s ≈ 1 − 1/x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 2 K dan B = 10 T dengan m = 5 μ_B, diperoleh x = (5 × 0,6717 × 10) / 2 ≈ 16,8; maka fungsi Langevin memberi M/M_s ≈ 1 − 1/16,8 ≈ 94,0%. Latihan: Berapa nilai rasio B/T (dalam T/K) yang diperlukan agar dipol m = 4 μ_B mencapai x = 10? (Kunci: 10 / (4 × 0,6717) ≈ 3,72 T/K). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada ion kuantum ber-J kecil, kejenuhan berlangsung lebih cepat daripada prediksi kurva Langevin klasik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan batas tinggi x pada Bab 5 dengan pengukuran magnetometri VSM/SQUID suhu rendah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka magnetisasi bahan paramagnetik dapat melampaui batas N·m jika medan B diperbesar terus.</p>
  </details>

  <details>
  <summary><h3>D. Energi Termal, Kapasitas Panas, dan Efek Magnetokalorik Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip pendinginan demagnetisasi adiabatik (ADR) dengan garam paramagnetik. Fokus subbab: Peubahan entropi spin saat medan magnet dinyalakan atau dimatikan secara adiabatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>saat medan magnet dinaikkan secara isotermal, dipol menjadi teratur sehingga entropi magnetik S_m turun (panas dilepas).</li>
    <li>jika kemudian medan diturunkan secara adiabatik, suhu garam paramagnetik anjlok tajam untuk menjaga entropi total tetap konstan.</li>
    <li>metode ini dipakai untuk mencapai suhu milikelvin!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_m(B/T), kapasitas panas Schottky, pendinginan ADR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan B kecil dan suhu T: penurunan entropi sebanding dengan (B / T)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena entropi hanya bergantung pada rasio B / T, menurunkan medan magnet secara adiabatik dari B_i = 4,0 T ke B_f = 0,1 T dari suhu awal T_i = 1,0 K secara ideal mendinginkan sampel ke T_f = T_i × (B_f / B_i) = 1,0 × (0,1/4,0) = 0,025 K (25 mK)! Latihan: Jika B_i = 5,0 T, T_i = 2,0 K, dan B_f = 0,25 T, berapa suhu akhir ideal T_f? (Kunci: 0,10 K = 100 mK). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Interaksi dipol-dipol internal membentuk medan efektif lokal B_loc yang membatasi suhu minimum T_f = T_i √(B_f² + B_loc²) / B_i.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menunjukkan aplikasi termodinamika nyata dari paramagnetisme Curie tanpa menyentuh feromagnetisme.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira demagnetisasi adiabatik dapat mendinginkan garam hingga tepat 0 K mutlak.</p>
  </details>

  <details>
  <summary><h3>E. Superparamagnetisme Nanopartikel (Analogi Klasik Langevin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kurva M(H) nanopartikel superparamagnetik sangat cocok dengan L(x). Fokus subbab: Nanopartikel feromagnetik tunggal ber-domain yang bertindak seperti satu dipol raksasa bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>bila ukuran partikel magnetik sangat kecil (~5–15 nm), seluruh ribuan spin atomik terkunci menjadi satu momen raksasa m_p ~ 10³–10⁴ μ_B.</li>
    <li>karena energi anisotropi K·V kurang dari ~25 k_B T, arah momen raksasa berfluktuasi acak seperti paramagnet klasik Langevin dengan x sangat besar di suhu ruang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_p = M_s × V_p (~10³–10⁴ μ_B), T_B (suhu pemblokiran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Medan kecil sudah cukup menjenuhkan nanopartikel karena m_p ribuan kali lebih besar daripada μ_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah nanopartikel bermomen raksasa m_p = 5.000 μ_B pada 300 K sudah memiliki x = 1 pada medan hanya B = 300 / (5.000 × 0,6717) ≈ 0,089 T (89 mT!). Latihan: Hitung nilai medan B yang memberi x = 1 pada 300 K untuk nanopartikel bermomen m_p = 10.000 μ_B. (Kunci: ≈ 0,045 T = 45 mT). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Superparamagnetisme bukan paramagnetisme atomik sejati melainkan fenomena kolektif berbatas suhu blok T_B.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan batas klasik Langevin (J → ∞) ke aplikasi biomedis MRI dan ferrofluida.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai momen nanopartikel (m_p ~ 10⁴ μ_B) dengan momen satu atom ion tunggal (~5 μ_B).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Paramagnetisme Kuantum: Fungsi Brillouin dan Hukum Curie</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan fungsi Brillouin B_J(y) untuk spin terkuantisasi J dan menguji kasus khusus spin-½.</p>

  <details>
  <summary><h3>A. Kuantisasi Arah Spasial dan Proyeksi m_J</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan spektrum energi Zeeman diskret E(m_J) = −m_J g_J μ_B B. Fokus subbab: Hanya 2J + 1 orientasi diskret yang diizinkan mekanika kuantum di dalam medan B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam mekanika kuantum, komponen momen sudut sepanjang medan B hanya dapat bernilai m_J = −J, −J+1, ..., +J.</li>
    <li>energi setiap tingkat Zeeman ialah E(m_J) = −m_J g_J μ_B B.</li>
    <li>batas y = g_J μ_B J B / (k_B T) menentukan perbandingan energi Zeeman maksimum terhadap suhu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>y = g_J μ_B J B / (k_B T), Z_J = Σ_{m_J=−J}^{J} exp(y m_J / J).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah keadaan mikro diskret adalah 2J + 1 (untuk spin-½ ada 2 tingkat; untuk J = 7/2 ada 8 tingkat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sistem spin-½ (J = 1/2, g = 2), terdapat tepat 2 tingkat: m_s = +½ (E = −μ_B B) dan m_s = −½ (E = +μ_B B); fungsi partisinya Z = 2 cosh(μ_B B / k_B T). Latihan: Berapa banyak tingkat energi Zeeman yang muncul untuk ion Gd³⁺ (J = 7/2) di dalam medan magnet luar? (Kunci: 2(7/2) + 1 = 8 tingkat). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pendekatan ini mengabaikan interaksi pertukaran antar ion serta pemisahan medan kristal tingkat dasar.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi dasar penurunan fungsi Brillouin B_J(y) pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan integral kontinu untuk sistem ber-J kecil seperti spin-½.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan dan Sifat Fungsi Brillouin B_J(y)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi nilai B_J(y) untuk ion paramagnetik kuantum. Fokus subbab: Rumus tertutup B_J(y) dan dua batas ekstremnya (J = ½ dan J → ∞).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>penjumlahan deret geometri fungsi partisi Z_J dan penurunan terhadap y menghasilkan M = N g_J μ_B J B_J(y), dengan B_J(y) = [(2J+1)/2J] coth[(2J+1)y/(2J)] − [1/(2J)] coth[y/(2J)].</li>
    <li>ketika J = ½ diperoleh B_1/2(y) = tanh(y), sedangkan ketika J → ∞ pulih menjadi fungsi Langevin L(y).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_J(y) (tanpa satuan), y = g_J μ_B J B / (k_B T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi suhu tinggi / medan lemah (y ≪ 1): B_J(y) ≈ [(J + 1) / (3J)] × y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk J = ½, faktor (J+1)/(3J) = (1,5)/(1,5) = 1,0 → B_1/2(y) ≈ y; sedangkan pada batas klasik J → ∞, (J+1)/(3J) → 1/3 → L(y) ≈ y/3! Latihan: Hitung koefisien linier (J+1)/(3J) untuk ion Gd³⁺ (J = 7/2) dan bandingkan dengan nilai klasik 1/3. (Kunci: 4,5 / 10,5 = 3/7 ≈ 0,429 vs 0,333). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada kurva M/M_s vs B/T, data eksperimen garam Cr³⁺, Fe³⁺, dan Gd³⁺ menumpuk persis di atas kurva Brillouin masing-masing.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyempurnakan rumus klasik Bab 5 menjadi bentuk kuantum eksak.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kurva B_J(y) untuk J = 1/2 dan Langevin L(y) memiliki kemiringan awal yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Curie Kuantum dan Hubungan ke Momen Efektif p_eff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai konstanta Curie molar C_mol dalam satuan m³·K/mol. Fokus subbab: Penurunan χ = μ₀ N g_J² μ_B² J(J+1) / (3 k_B T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>menggabungkan M = N g_J μ_B J B_J(y) dengan ekspansi linier B_J(y) ≈ [(J+1)/(3J)] y menghasilkan hukum Curie kuantum χ = μ₀ N μ_eff² / (3 k_B T), di mana μ_eff = g_J √[J(J+1)] μ_B = p_eff μ_B tepat sama dengan definisi Bab 4C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_mol = μ₀ N_A μ_B² p_eff² / (3 k_B) (m³·K/mol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstanta praktis SI: μ₀ N_A μ_B² / (3 k_B) ≈ 1,571 × 10⁻⁶ m³·K/mol (sehingga C_mol ≈ 1,571 × 10⁻⁶ × p_eff²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk garam Gd³⁺ (p_eff ≈ 7,94 μ_B, p_eff² = 63), konstanta Curie molar ialah C_mol = 1,571×10⁻⁶ × 63 ≈ 9,90 × 10⁻⁵ m³·K/mol; pada 300 K, χ_mol = 9,90×10⁻⁵ / 300 = 3,30 × 10⁻⁷ m³/mol. Latihan: Hitung C_mol (dalam m³·K/mol) dan χ_mol pada T = 100 K untuk garam Mn²⁺ (p_eff = 5,92 μ_B, p_eff² = 35). (Kunci: C_mol ≈ 5,50 × 10⁻⁵ m³·K/mol; χ_mol ≈ 5,50 × 10⁻⁷ m³/mol). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Konversi praktis ke satuan lama cm³·K/mol (emu): C_emu ≈ 0,125 × p_eff² (karena 1,571×10⁻⁶ × 10⁶ / 4π = 0,125).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyatukan mekanika kuantum Bab 4 dengan termodinamika hukum Curie Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 1,571×10⁻⁶ (SI) bersamaan dengan tabel C_emu (CGS) yang bersatuan 0,125 p_eff².</p>
  </details>

  <details>
  <summary><h3>D. Kasus Khusus Spin-½: Kurva tanh(μ_B B / k_B T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio populasi spin-↑ dan spin-↓ dari distribusi Boltzmann. Fokus subbab: Analisis populasi tingkat bawah N₊ dan tingkat atas N₋ pada sistem dua-level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>untuk spin-½ (g = 2), y = μ_B B / (k_B T).</li>
    <li>magnetisasi M = N μ_B tanh(y).</li>
    <li>rasio populasi spin sejajar terhadap berlawanan medan adalah N₊ / N₋ = exp(2y).</li>
    <li>pendekatan linier baik hingga y ≈ 0,2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>y = μ_B B / (k_B T), ΔE = 2 μ_B B, M = N μ_B tanh(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi selisih populasi: (N₊ − N₋) / (N₊ + N₋) = tanh(y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 1,0 K dan B = 2,0 T, y = 0,6717 × 2 / 1 = 1,343; maka tanh(1,343) ≈ 0,872 (87,2% polarisasi bersih!), dan N₊/N₋ = exp(2,687) ≈ 14,7. Latihan: Hitung persentase polarisasi tanh(y) sistem spin-½ pada T = 4,0 K dan B = 6,0 T. (Kunci: y ≈ 1,008; tanh(1,008) ≈ 0,765 = 76,5%). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya berlaku untuk doublet spin murni tanpa efek medan kristal atau interaksi pertukaran.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi model paling sederhana untuk eksperimen EPR/ESR pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 di dalam eksponen exp(2y) ketika menghitung rasio populasi Boltzmann N₊ / N₋.</p>
  </details>

  <details>
  <summary><h3>E. Penentuan Momen Efektif Eksperimental dari Plot 1/χ terhadap T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung p_eff langsung dari kemiringan garis lurus grafik 1/χ vs T. Fokus subbab: Teknik regresi linier 1/χ = T/C − θ_CW/C untuk mengekstrak p_eff dan interaksi lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>jika bahan paramagnetik mematuhi hukum Curie–Weiss χ = C / (T − θ_CW), grafik 1/χ terhadap T berbentuk garis lurus dengan kemiringan m = 1 / C dan perpotongan sumbu-T tepat pada θ_CW.</li>
    <li>dari nilai C yang didapat, momen efektif p_eff dihitung balik untuk mengidentifikasi bilangan spin ion.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1/χ = (1/C) T − (θ_CW / C), p_eff = √(C_mol / 1,571 × 10⁻⁶).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda θ_CW positif menandakan interaksi feromagnetik lemah; negatif menandakan interaksi antiferomagnetik lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari regresi grafik 1/χ_mol vs T diperoleh kemiringan 2,04 × 10⁴ mol/(m³·K), sehingga C_mol = 1 / 2,04×10⁴ ≈ 4,90 × 10⁻⁵ m³·K/mol; maka p_eff = √(4,90×10⁻⁵ / 1,571×10⁻⁶) ≈ 5,58 μ_B. Latihan: Jika perpotongan sumbu-T grafik 1/χ vs T berada di T = −12 K, apa jenis interaksi lemah antar dipolnya? (Kunci: interaksi antiferomagnetik lemah, θ_CW = −12 K). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Plot 1/χ vs T wajib dilakukan setelah koreksi diamagnetik χ_dia; jika tidak, kurva akan melengkung di suhu tinggi.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi penghubung alami menuju interaksi kolektif pada Buku 32 (θ_CW lebih dari 0) dan Buku 33 (θ_CW kurang dari 0).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung p_eff dari satu titik ukur χ(T) pada suhu rendah dengan mengasumsikan θ_CW = 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Interaksi Dipol–Dipol dan Penyimpangan Hukum Curie–Weiss</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa suhu rendah menyingkap interaksi lemah antar dipol magnetik (θ_CW) sebelum transisi fase.</p>

  <details>
  <summary><h3>A. Energi Interaksi Dipol–Dipol Magnetik Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa interaksi dipol terlalu lemah untuk memicu feromagnetisme suhu ruang. Fokus subbab: Taksiran orde besaran interaksi dipol magnetik pada jarak kisi kristal r ≈ 0,3 nm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dua dipol magnetik m₁ dan m₂ pada jarak r saling berinteraksi dengan energi U_dd ≈ μ₀ m₁ m₂ / (4π r³).</li>
    <li>pada jarak kisi atomik ~0,3 nm dengan m ≈ 1 μ_B, energinya hanya ~10⁻²⁴ J (setara suhu kurang dari 0,1 K!), jauh terlalu kecil dibanding interaksi pertukaran kuantum (Buku 32).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U_dd = (μ₀ / 4π r³) [m₁·m₂ − 3(m₁·r̂)(m₂·r̂)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam satuan suhu ekivalen: T_dd ≈ U_dd / k_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua dipol m = 1 μ_B terpisah r = 0,30 nm (3 Å): U_dd ≈ (10⁻⁷ × (9,274×10⁻²⁴)²) / (2,7×10⁻²⁹) ≈ 3,19 × 10⁻²⁵ J → T_dd ≈ 0,023 K! Latihan: Hitung T_dd bila momen ion naik menjadi m = 5 μ_B pada jarak r = 0,30 nm. (Kunci: 25 × 0,023 ≈ 0,58 K). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada garam paramagnetik terhidrasi (jarak r lebih dari 0,6 nm), interaksi dipol bahkan jatuh ke orde milikelvin.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjelaskan penyebab suhu dasar pendinginan ADR Bab 5D tertahan di kisaran milikelvin.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tarikan dua magnet batang berasal dari interaksi dipol–dipol atomik langsung (padahal dari pertukaran elektrostatis kuantum).</p>
  </details>

  <details>
  <summary><h3>B. Medan Lokal Lorentz dan Faktor Demagnetisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung medan demagnetisasi H_d = −N_d M pada berbagai bentuk sampel. Fokus subbab: Perbedaan antara medan terapan eksternal H_ext dan medan magnet lokal H_loc yang dirasakan atom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>bentuk geometri sampel menimbulkan kutub magnetik di permukaan yang menciptakan medan demagnetisasi H_d = −N_d M.</li>
    <li>medan internal efektif ialah H_int = H_ext − N_d M.</li>
    <li>untuk bahan paramagnetik (χ kecil), koreksi N_d biasanya sangat kecil, namun tetap wajib dipahami untuk sampel berbentuk pelat tipis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_d (faktor demagnetisasi; 1/3 bola, 1 pelat tegak lurus, 0 silinder panjang sejajar medan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suseptibilitas terukur terhadap H_ext: χ_app = χ / (1 + N_d χ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk bola paramagnetik (N_d = 1/3) dengan χ = 3,0 × 10⁻³, koreksi demagnetisasi hanyalah 1 / (1 + 0,001) ≈ 0,999 (selisih hanya 0,1%!). Latihan: Jika suatu bahan ber-suseptibilitas tinggi χ = 10 berbentuk pelat tipis tegak lurus medan (N_d = 1), berapa χ_app yang terukur? (Kunci: 10 / 11 ≈ 0,909). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Rumus H_d = −N_d M eksak hanya untuk benda berbentuk elipsoida (bola, pelat tak hingga, silinder tak hingga).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyiapkan konsep koreksi demagnetisasi untuk pengukuran bahan feromagnetik di Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada medan demagnetisasi H_d = −N_d M.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Curie–Weiss dan Makna Parameter θ_CW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan suhu Curie–Weiss θ_CW sebagai ukuran kekuatan interaksi rata-rata. Fokus subbab: Generalisasi hukum Curie menjadi χ = C / (T − θ_CW) akibat medan molekuler lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>jika tiap momen merasakan medan rata-rata tambahan proporsional terhadap magnetisasi M (B_mol = λ M), maka χ = C / (T − θ_CW) dengan θ_CW = C λ / μ₀.</li>
    <li>nilai θ_CW positif berarti interaksi cenderung mensejajarkan spin, negatif berarti berlawanan arah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ = C / (T − θ_CW), θ_CW (suhu Curie–Weiss, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu tinggi T ≫ |θ_CW|, hukum Curie–Weiss mereduksi kembali ke hukum Curie χ ≈ C / T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu bahan paramagnetik memiliki C = 0,020 K dan θ_CW = −25 K; pada T = 75 K, suseptibilitasnya ialah χ = 0,020 / (75 − (−25)) = 2,0 × 10⁻⁴ (bukan 2,67 × 10⁻⁴!). Latihan: Hitung χ bahan tersebut pada suhu T = 175 K. (Kunci: 0,020 / 200 = 1,0 × 10⁻⁴). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pendekatan medan rata-rata ini gagal di dekat titik transisi fase magnetik sebenarnya (T_C atau T_N).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi jembatan konseptual langsung menuju Buku 32 (Weiss feromagnet) dan Buku 33 (Néel antiferomagnet).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira θ_CW selalu sama persis dengan suhu transisi T_C atau T_N terukur.</p>
  </details>

  <details>
  <summary><h3>D. Frustrasi Magnetik dan Rasio |θ_CW| / T_N</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung indeks frustrasi f = |θ_CW| / T_N. Fokus subbab: Pengukuran derajat frustrasi geometri pada kisi segitiga dan piroklor paramagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada bahan paramagnetik dengan interaksi antiferomagnetik kuat namun geometri kisi menghambat keseimbangan spin (misal segitiga), bahan tetap berada dalam keadaan paramagnetik terkorrelasi jauh di bawah |θ_CW|.</li>
    <li>rasio f = |θ_CW| / T_N lebih dari 10 menandakan frustrasi tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f = |θ_CW| / T_N (indeks frustrasi Ramirez).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin besar nilai f, semakin kuat penekanan tatanan magnetik oleh geometri kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu oksida lantanida memiliki θ_CW = −50 K namun belum menunjukkan tatanan hingga suhu 1,0 K, maka indeks frustrasinya f lebih dari 50 (frustrasi ekstrem!). Latihan: Hitung indeks frustrasi untuk senyawa dengan θ_CW = −120 K dan T_N = 10 K. (Kunci: f = 12). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Cacat kisi dan gangguan kimiawi dapat melepaskan frustrasi dan memicu pembekuan spin-glass.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menunjukkan batas validitas hukum Curie–Weiss pada bahan modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan |θ_CW| besar pasti berarti suhu tatanan T_N juga sama tingginya.</p>
  </details>

  <details>
  <summary><h3>E. Koreksi Termal pada Bahan Paramagnetik Terkompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi interaksi fero/antiferomagnetik atau depopulasi tingkat kristal dari kurva χ·T. Fokus subbab: Plot produk χ_mol · T terhadap T sebagai uji sensitif interaksi lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada paramagnetisme Curie murni, grafik χ_mol · T terhadap T berupa garis datar horizontal tepat di nilai C_mol.</li>
    <li>jika kurva menukik turun saat didinginkan, terdapat interaksi antiferomagnetik atau pemisahan medan kristal.</li>
    <li>jika naik tajam, terdapat interaksi feromagnetik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_mol · T = C_mol (Curie ideal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi Curie–Weiss: χ_mol · T = C_mol × T / (T − θ_CW).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C_mol = 5,0 × 10⁻⁵ m³·K/mol dan θ_CW = −10 K, pada 300 K nilai χ_mol·T = 4,84 × 10⁻⁵ (turun 3%), sedangkan pada 10 K turun separuh menjadi 2,50 × 10⁻⁵! Latihan: Jika χ_mol·T naik dari 4,0×10⁻⁵ di 300 K menjadi 6,0×10⁻⁵ di 30 K, apakah θ_CW positif atau negatif? (Kunci: positif, interaksi feromagnetik lemah). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Plot χ·T sangat peka terhadap kesalahan koreksi diamagnetik Pascal pada suhu tinggi.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi teknik standar kimia magnetik untuk mendiagnosis kurva eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kelurusan kurva χ·T hanya dari 2 titik suhu ekstrem.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Diamagnetisme &amp; Paramagnetisme pada Gas Mulia, Oksigen, dan Molekul</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sifat magnetik zat molekuler sederhana yang mudah diamati secara visual di laboratorium.</p>

  <details>
  <summary><h3>A. Oksigen Molekuler (O₂): Paradoks Orbital Molekul Paramagnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen efektif spin-only O₂ (2,83 μ_B) dan menjelaskan ketertarikannya ke kutub magnet. Fokus subbab: Mengapa teori ikatan valensi gagal namun teori orbital molekul memprediksi 2 elektron tak berpasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>menurut teori orbital molekul (MO), dua elektron terakhir pada molekul O₂ menempati dua orbital π* terdegenerasi secara paralel (aturan Hund) sehingga S = 1 (keadaan dasar triplet ³Σ_g⁻).</li>
    <li>hal ini membuat gas dan cairan O₂ bersifat paramagnetik kuat (tergantung di antara kutub magnet tapal kuda!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>O₂: n = 2 elektron tak berpasangan, S = 1, p_eff = 2√[1(2)] ≈ 2,83 μ_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dengan O₂, molekul N₂ (semua elektron berpasangan) bersifat diamagnetik lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu cair O₂ (90 K, ρ = 1.141 kg/m³), hukum Curie memprediksi χ ≈ 3,5 × 10⁻³ (paramagnetik kuat, lebih dari 300 kali lebih kuat daripada air diamagnetik!). Latihan: Hitung μ_eff spin-only untuk molekul radikal bebas NO yang memiliki tepat 1 elektron tak berpasangan pada orbital π*. (Kunci: √[1(3)] = 1,73 μ_B). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada tekanan sangat tinggi atau fase padat suhu rendah, oksigen dapat berpasangan menjadi fasa antiferomagnetik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengilustrasikan aturan Hund Bab 4 pada skala molekul diatomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua molekul gas ringan di udara bersifat diamagnetik karena gambar struktur Lewis O=O.</p>
  </details>

  <details>
  <summary><h3>B. Gas Mulia (He, Ne, Ar, Kr, Xe): Uji Murni Diamagnetisme Langevin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tren χ_mol,dia di sepanjang golongan gas mulia. Fokus subbab: Perbandingan korelasi kenaikan |χ_dia| terhadap bertambahnya nomor atom Z dan ukuran awan elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>gas mulia memiliki kulit elektron tertutup penuh (S = 0, L = 0, J = 0) dan simetri bola sempurna, sehingga χ_VV = 0 dan χ_para = 0.</li>
    <li>seluruh responsnya adalah diamagnetisme Langevin murni yang membesar tajam dari He menuju Xe karena kenaikan Z dan ⟨r²⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_dia ∝ −Z ⟨r²⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin banyak kulit elektron terisi, semakin besar rata-rata radius kuadrat ⟨r²⟩ sehingga |χ_mol,dia| naik drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data suseptibilitas molar gas mulia kira-kira naik dari He (−2,4×10⁻¹¹ m³/mol) → Ne (−8,5×10⁻¹¹) → Ar (−2,5×10⁻¹⁰) → Kr (−3,6×10⁻¹⁰) → Xe (−5,5×10⁻¹⁰ m³/mol SI). Latihan: Hitung rasio |χ_mol,dia(Xe)| terhadap |χ_mol,dia(He)| dari data di atas. (Kunci: ≈ 22,9× lebih kuat!). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada kepadatan gas normal, χ volumetrik sangat kecil (~10⁻⁹) sehingga sulit diukur tanpa neraca sangat peka.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi benchmark utama pengujian fungsi gelombang atomik Hartree–Fock.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gas mulia tidak memiliki respons magnetik sama sekali.</p>
  </details>

  <details>
  <summary><h3>C. Aromatisitas dan Arus Cincin Diamagnetik (Benzena &amp; Fuleren)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa medan tegak lurus cincin benzena memicu diamagnetisme lebih kuat. Fokus subbab: Anisotropi diamagnetik molekul planar terkonjugasi π.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam cincin aromatik seperti benzena (C₆H₆), 6 elektron π terdelokalisasi bebas mengalir mengelilingi seluruh cincin saat medan magnet tegak lurus diterapkan.</li>
    <li>jari-jari orbit efektif jauh lebih besar daripada jari-jari atom karbon sehingga |χ_⊥| jauh lebih besar daripada |χ_∥|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δχ = χ_⊥ − χ_∥ (anisotropi magnetik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arus cincin ini pula yang menggeser sinyal NMR proton aromatik jauh ke medan bawah (deshielded, δ ≈ 7–8 ppm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena jari-jari cincin benzena (~0,14 nm) lebih besar daripada jari-jari orbital atom tunggal (~0,07 nm), kuadrat jari-jari ⟨ρ²⟩ bertambah sekitar 4× lipat, memperbesar komponen χ_⊥ secara mencolok. Latihan: Jika suatu molekul planar memiliki χ_∥ = −4,0 × 10⁻¹⁰ dan χ_⊥ = −10,0 × 10⁻¹⁰ m³/mol, berapa nilai rata-rata isotropiknya χ_avg = (2χ_∥ + χ_⊥) / 3? (Kunci: −6,0 × 10⁻¹⁰ m³/mol). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pendekatan elektron bebas cincin mengabaikan efek korugasi potensial karbon.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan konsep arus induksi Larmor Bab 2 dengan spektroskopi NMR kimia organik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap anisotropi magnetik molekul aromatik dapat diprediksi dari penjumlahan aditif Pascal polos.</p>
  </details>

  <details>
  <summary><h3>D. Paramagnetisme Udara dan Pengukuran Kandungan Oksigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi oksigen dari perbedaan gaya magnetik campuran gas. Fokus subbab: Penerapan praktis sensor oksigen paramagnetik industri berbasis sifat O₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>di antara gas atmosfer utama (N₂, O₂, Ar, CO₂), hanya O₂ yang bersifat paramagnetik kuat.</li>
    <li>sensor oksigen paramagnetik (dumbel kaca dalam medan magnet tak seragam) mengukur gaya tolak-tarik sebanding dengan tekanan parsial O₂ secara langsung dan cepat tanpa bereaksi kimia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_udara ≈ 0,21 × χ_O2 (pada STP ≈ +3,6 × 10⁻⁷).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya torsi pada dumbel proporsional terhadap (χ_sampel − χ_gas_ref) ∝ konsentasi O₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada STP, oksigen murni memiliki χ_O2 ≈ +1,7 × 10⁻⁶ sehingga udara kering (21% O₂) memiliki χ ≈ 0,21 × 1,7×10⁻⁶ ≈ +3,6 × 10⁻⁷. Latihan: Jika konsentrasi O₂ dinaikkan ke 50% (campuran medis) pada tekanan dan suhu yang sama, berapa taksiran χ campurannya? (Kunci: ≈ +8,5 × 10⁻⁷). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Uap air dan gas NO/NO₂ (paramagnetik) dapat memengaruhi pembacaan jika tidak disaring.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menunjukkan aplikasi komersial langsung hukum Curie pada instrumen analisis gas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira udara memiliki suseptibilitas negatif seperti air.</p>
  </details>

  <details>
  <summary><h3>E. Air dan Levitasi Diamagnetik Makhluk Hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kesetimbangan gaya levitasi untuk jaringan biologis berbasis air. Fokus subbab: Penjelasan fisis mengapa katak atau stroberi dapat melayang di dalam solenoid Bitter 16 T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>tubuh makhluk hidup mayoritas tersusun dari air (χ ≈ −9,04 × 10⁻⁶).</li>
    <li>di dalam magnet solenoid medan tinggi (~16 T), produk B (dB/dz) mencapai sekitar 1.400 T²/m sehingga gaya tolak diamagnetik per satuan volume tepat menyeimbangkan gaya berat gravitasi ρg pada seluruh sel secara seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ ≈ 1.000 kg/m³, χ ≈ −9,04 × 10⁻⁶, g = 9,81 m/s².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat levitasi: B (dB/dz) = μ₀ ρ g / |χ| ≈ 1.364 T²/m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sebuah solenoid Bitter 16 T dengan gradien medan dB/dz = 90 T/m, produk B (dB/dz) = 1.440 T²/m sudah melampaui syarat levitasi air 1.364 T²/m! Latihan: Jika suatu magnet hanya mampu menghasilkan B = 10 T, berapa gradien minimum dB/dz yang dibutuhkan agar air dapat melayang? (Kunci: 136,4 T/m). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Karena gaya bekerja pada setiap molekul air secara merata, tidak ada tekanan mekanis berbahaya seperti penyangga padat.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengaplikasikan rumus gaya Bab 1E pada demonstrasi fisika terkenal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira levitasi katak disebabkan oleh listrik statis atau sifat feromagnetik darah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Medan Kristal, Pemisahan Tingkat Energi, dan Anisotropi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperdalam bagaimana lingkungan ligan memodifikasi paramagnetisme ion bebas.</p>

  <details>
  <summary><h3>A. Asal Fisis Medan Kristal dan Pembelahan Orbital d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan energi orbital e_g (d_x²−y², d_z²) dan t₂g (d_xy, d_xz, d_yz) dalam medan oktahedral. Fokus subbab: Tolakan elektrostatis antara ligan bermuatan negatif dan cuping orbital d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada kompleks oktahedral dengan 6 ligan sepanjang sumbu ±x, ±y, ±z, orbital e_g yang mengarah langsung ke ligan mengalami tolakan lebih besar (energi +0,6 Δ_oct) daripada orbital t₂g yang mengarah di antara sumbu (−0,4 Δ_oct).</li>
    <li>selisih totalnya ialah Δ_oct = 10 Dq.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_oct = 10 Dq (biasanya 1–3 eV pada ion 3d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baricenter energi tetap terjaga: 2(+0,6) + 3(−0,4) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ion d³ (t₂g³ e_g⁰), energi stabilisasi medan kristal (CFSE) ialah 3 × (−0,4 Δ_oct) = −1,2 Δ_oct. Latihan: Hitung CFSE (dalam satuan Δ_oct) untuk ion d⁸ (t₂g⁶ e_g²). (Kunci: 6(−0,4) + 2(+0,6) = −1,2 Δ_oct). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Model elektrostatis titik sederhana disempurnakan oleh teori medan ligan (MO) yang memuat kovalensi.</p>

  <h4>Kaitan antarbab</h4>
  <p>Memperdalam dasar mekanisme spin-tinggi vs spin-rendah Bab 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka ketiga orbital t₂g yang naik energinya pada kompleks oktahedral.</p>
  </details>

  <details>
  <summary><h3>B. Medan Tetrahedral dan Aturan 4/9</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Δ_tet ≈ (4/9) Δ_oct dan implikasinya terhadap kecenderungan spin tinggi. Fokus subbab: Pembalikan urutan orbital e (bawah) dan t₂ (atas) dengan pemisahan lebih kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam geometri tetrahedral (4 ligan), tidak ada orbital d yang mengarah tepat ke ligan sehingga pemisahan energi jauh lebih lemah: Δ_tet ≈ (4/9) Δ_oct.</li>
    <li>karena Δ_tet hampir selalu lebih kecil dari energi pemasangan P, kompleks tetrahedral hampir selalu bersifat spin tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_tet ≈ (4/9) Δ_oct.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan terbalik: e di −0,6 Δ_tet dan t₂ di +0,4 Δ_tet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Δ_oct untuk ion Co²⁺ dengan ligan tertentu ialah 1,2 eV, maka taksiran Δ_tet sekitar (4/9) × 1,2 ≈ 0,53 eV (jauh di bawah energi pemasangan P ~2 eV). Latihan: Jika Δ_oct = 18.000 cm⁻¹, berapa taksiran Δ_tet dalam cm⁻¹? (Kunci: 8.000 cm⁻¹). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Distorsi geometri ke arah bujur sangkar planar mengubah skema pemisahan menjadi empat tingkat terpisah.</p>

  <h4>Kaitan antarbab</h4>
  <p>Melengkapi gambaran geometri koordinasi dari Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan urutan energi oktahedral (t₂g di bawah) pada ion tetrahedral.</p>
  </details>

  <details>
  <summary><h3>C. Pemadaman Momentum Sudut Orbital (Bukti Matematis ⟨L_z⟩ = 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa fungsi gelombang real non-degenerat memiliki ⟨L_z⟩ = 0. Fokus subbab: Mengapa kombinasi linier fungsi gelombang real menghilangkan ekspektasi L_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>operator L_z = −iħ ∂/∂φ bersifat imajiner murni (Hermitian dan antisimetris terhadap inversi waktu).</li>
    <li>untuk setiap keadaan non-degenerat ber-fungsi gelombang real ψ*, ψ* L_z ψ murni imajiner sehingga nilai ekspektasi realnya wajib tepat nol: ⟨L_z⟩ = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_z = −iħ ∂/∂φ, ⟨ψ| L_z |ψ⟩ = 0 untuk ψ real non-degenerat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Medan kristal memisahkan orbital m_l = ±2 menjadi bentuk real d_x²−y² ∝ (|+2⟩+|−2⟩) dan d_xy ∝ (|+2⟩−|−2⟩)/i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ψ = (|+2⟩ + |−2⟩)/√2, ⟨ψ| L_z |ψ⟩ = ½(⟨+2|L_z|+2⟩ + ⟨−2|L_z|−2⟩) = ½(2ħ − 2ħ) = 0! Latihan: Hitung nilai ekspektasi ⟨L_z⟩ untuk keadaan real d_yz = (|+1⟩ + |−1⟩)/(i√2). (Kunci: ½(ħ − ħ) = 0). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Bila degenerasi masih tersisa pada t₂g (seperti ion Co²⁺ oktahedral 3d⁷), sebagian kecil momentum orbital tetap hidup.</p>

  <h4>Kaitan antarbab</h4>
  <p>Memberi bukti teoretis ketat di balik fakta empiris spin-only pada Bab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemadaman L berarti kopling spin-orbit λ L·S langsung hilang sama sekali.</p>
  </details>

  <details>
  <summary><h3>D. Kopling Spin-Orbit dan Faktor g Anisotropik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran Δg = g_eff − g_e dari konstanta λ dan celah Δ. Fokus subbab: Pergeseran g_eff dari 2,0023 akibat pencampuran perturbasi λ L·S.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>meskipun ⟨L_z⟩ = 0 pada orde pertama, kopling spin-orbit H_SO = λ L·S mencampur keadaan eksitasi ke keadaan dasar sehingga faktor g menjadi sedikit berbeda dari 2: g ≈ 2(1 − α λ / Δ).</li>
    <li>untuk kulit kurang dari setengah penuh (λ positif), g kurang dari 2.</li>
    <li>lebih dari setengah penuh (λ negatif), g lebih dari 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ (konstanta kopling spin-orbit, positif kurang setengah penuh, negatif lebih setengah penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ion d³ (Cr³⁺): g sedikit di bawah 2 (~1,98); ion d⁹ (Cu²⁺): g di atas 2 (~2,1–2,4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ion Cu²⁺ (3d⁹, λ ≈ −830 cm⁻¹, Δ ≈ 12.000 cm⁻¹) dengan α = 4 (arah z): g_∥ ≈ 2(1 − 4×(−830)/12.000) ≈ 2,28! Latihan: Perkirakan g_eff untuk ion Cr³⁺ (λ = +90 cm⁻¹, Δ = 17.000 cm⁻¹, α = 4). (Kunci: ≈ 2(1 − 0,021) ≈ 1,958). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Nilai g bergantung pada arah kristal (tensor g dengan komponen g_∥ dan g_⊥).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi dasar pembacaan spektrum resonansi paramagnetik elektron (EPR) Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor g eksperimental ion 3d selalu bernilai persis 2,000.</p>
  </details>

  <details>
  <summary><h3>E. Pemisahan Medan Nol (Zero-Field Splitting, D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan Hamiltonian spin H = D [S_z² − S(S+1)/3] pada suhu sangat rendah. Fokus subbab: Pecahnya degenerasi spin S ≥ 1 bahkan ketika medan magnet luar B = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada ion dengan S ≥ 1 dalam lingkungan kristal aksial (non-kubik), kombinasi medan kristal dan kopling spin-orbit memisahkan tingkat-tingkat m_S meski tanpa medan luar (ZFS).</li>
    <li>jika D negatif, keadaan ±S berada paling bawah (anisotropi sumbu mudah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D (parameter ZFS aksial, satuan meV atau K atau cm⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk S = 1: E(m_S = 0) = 0 dan E(m_S = ±1) = D (jika konvensi D S_z²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu kompleks Ni²⁺ (S = 1) dengan D = +5 K, pada suhu di bawah 5 K populasi jatuh ke keadaan non-magnetik m_S = 0 sehingga suseptibilitas χ(T) mendatar (tidak lagi naik 1/T!). Latihan: Jika S = 1 memiliki D = +10 K, pada energi berapa tingkat m_S = ±1 berada di atas m_S = 0? (Kunci: 10 K ≈ 0,86 meV). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>ZFS juga muncul dalam bentuk ortorombik dengan parameter tambahan E(S_x² − S_y²).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjelaskan mengapa kurva χ·T beberapa garam turun di suhu sangat rendah meski tanpa interaksi antar ion.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menafsirkan penurunan χ·T di suhu di bawah 10 K sebagai bukti interaksi antiferomagnetik.</p>
  </details>

  <details>
  <summary><h3>F. Efek Jahn–Teller pada Ion d⁹ (Cu²⁺) dan d⁴</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan ketidakstabilan orbit terdegenerasi e_g dengan anisotropi magnetik kristal. Fokus subbab: Distorsi spontan kisi oktahedral untuk menurunkan simetri dan energi total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>teorema Jahn–Teller menyatakan setiap molekul non-linier yang memiliki keadaan dasar elektronik terdegenerasi secara spasial akan terdistorsi spontan untuk menghilangkan degenerasi tersebut dan menurunkan energi.</li>
    <li>ion Cu²⁺ (t₂g⁶ e_g³) hampir selalu memanjangkan sumbu z oktahedron.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distorsi tetragonal (memanjang sepanjang sumbu z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan baru pada orbital e_g memisahkan d_z² (turun) dari d_x²−y² (naik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ion Cu²⁺, lubang tunggal menempati orbital d_x²−y² pada bidang x–y sehingga menghasilkan anisotropi faktor g besar (g_∥ ≈ 2,25 vs g_⊥ ≈ 2,05). Latihan: Sebutkan 1 ion 3d spin-tinggi lain selain Cu²⁺ (d⁹) yang mengalami distorsi Jahn–Teller kuat karena e_g ganjil. (Kunci: Mn³⁺ atau Cr²⁺, konfigurasi d⁴: t₂g³ e_g¹). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada suhu tinggi, distorsi dapat berosilasi cepat di antara sumbu x, y, z (efek Jahn–Teller dinamik).</p>

  <h4>Kaitan antarbab</h4>
  <p>Melengkapi gambaran struktur lokal ion paramagnetik sebelum perbandingan 3d vs 4f.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua kompleks oktahedral Cu²⁺ memiliki enam panjang ikatan yang identik sempurna.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Perbandingan Paramagnetisme Transisi 3d vs Lantanida 4f</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif dua keluarga ion paramagnetik terpenting dalam sains material.</p>

  <details>
  <summary><h3>A. Pelindungan Kulit 4f oleh Subkulit 5s dan 5p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ion tanah jarang tetap mempertahankan bilangan kuantum J atom bebas. Fokus subbab: Alasan radius rata-rata orbital 4f lebih kecil daripada jari-jari ion total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>elektron 4f terletak jauh di dalam terbungkus penuh oleh kulit 5s² dan 5p⁶ sehingga hampir tidak merasakan medan listrik ligan sekitar.</li>
    <li>akibatnya pemisahan medan kristal hanya ~0,01 eV (seperatus dari ion 3d ~1–2 eV), sementara kopling spin-orbit jauh lebih kuat (~0,1–0,3 eV).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki energi 3d: Δ_CF more than λ_SO; hierarki 4f: λ_SO more than Δ_CF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Momen efektif 4f dihitung dari g_J √[J(J+1)], bukan rumus spin-only.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ion Gd³⁺ (4f⁷), baik rumus J penuh maupun spin-only kebetulan memberi hasil sama yaitu 7,94 μ_B karena L = 0; tetapi untuk Dy³⁺ (4f⁹), spin-only hanya 5,92 μ_B sedangkan nilai eksperimennya 10,6 μ_B (sesuai penuh g_J√[J(J+1)] = 10,65 μ_B!). Latihan: Bandingkan p_eff bebas vs spin-only untuk ion Tb³⁺ (4f⁸, S=3, L=3, J=6, g_J=3/2). (Kunci: penuh = 9,72 μ_B; spin-only = 6,93 μ_B). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada suhu sangat rendah (di bawah ~50–100 K), pemisahan medan kristal 4f mulai menyebabkan anisotropi magnetik kuat.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengontraskan perilaku Bab 4C (4f) vs Bab 4D (3d).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus spin-only √[n(n+2)] pada ion lantanida 4f seperti Nd³⁺, Tb³⁺, atau Dy³⁺.</p>
  </details>

  <details>
  <summary><h3>B. Kasus Pengecualian Sm³⁺ dan Eu³⁺ (Multiplet Eksitasi Dekat)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran populasi termal tingkat J+1 dan pencampuran Van Vleck. Fokus subbab: Mengapa teori Curie J keadaan dasar meleset untuk Eu³⁺ (⁷F₀) dan Sm³⁺ (⁶H_5/2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ion Eu³⁺ memiliki keadaan dasar ⁷F₀ (J = 0) sehingga teori J polos memprediksi p_eff = 0 μ_B.</li>
    <li>namun tingkat eksitasi ⁷F₁ hanya berjarak Δ ≈ 0,04 eV (~480 K), sehingga pada 300 K populasi termal dan suku Van Vleck menghasilkan p_eff ≈ 3,4 μ_B!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eu³⁺: ⁷F₀ (dasar), ⁷F₁ (~480 K); Sm³⁺: ⁶H_5/2 (dasar), ⁶H_7/2 (~1.500 K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di suhu mendekati 0 K, momen Eu³⁺ memang turun menuju nol namun menyisakan χ_VV konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 300 K, fraksi populasi Boltzmann tingkat ⁷F₁ (degenerasi 3) terhadap ⁷F₀ (degenerasi 1) kira-kira 3 × exp(−480/300) ≈ 0,606 (sangat signifikan!). Latihan: Hitung faktor Boltzmann exp(−Δ / k_B T) untuk tingkat ⁶H_7/2 Sm³⁺ (Δ/k_B = 1.500 K) pada T = 300 K. (Kunci: exp(−5) ≈ 0,0067). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Untuk Eu³⁺, celah multiplet kecil juga memerlukan penjumlahan eksplisit atas seluruh tingkat ⁷F_J.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi contoh nyata paling terkenal dari paramagnetisme Van Vleck Bab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua senyawa Eu³⁺ bersifat diamagnetik di suhu ruang karena J = 0.</p>
  </details>

  <details>
  <summary><h3>C. Momen Magnetik Tinggi pada Aplikasi Kontras MRI (Gadolinium)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan momen besar p_eff = 7,94 μ_B dan waktu relaksasi spin lambat dengan sinyal proton air. Fokus subbab: Mengapa kompleks Gd³⁺ (S = 7/2) dipilih sebagai agen kontras klinis MRI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ion Gd³⁺ memiliki 7 elektron tak berpasangan dengan L = 0 sehingga bersifat isotropik (waktu relaksasi elektron panjang) dan momen efektif sangat besar (7,94 μ_B).</li>
    <li>hal ini mempercepat relaksasi spin-kisi T₁ proton air di sekitarnya secara efisien (peningkatan kontras gambar T₁-weighted MRI).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju relaksasi 1/T₁ ∝ μ_eff² ∝ S(S+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena logam bebas Gd³⁺ bersifat toksik, ia selalu dikelat rapat oleh ligan makrosiklik stabil (seperti DOTA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio μ_eff² ion Gd³⁺ (S=7/2 → p_eff² = 63) terhadap ion Cu²⁺ (S=1/2 → p_eff² = 3) ialah 63 / 3 = 21 kali lebih kuat mempercepat relaksasi magnetik! Latihan: Bandingkan rasio μ_eff² ion Mn²⁺ (S = 5/2, p_eff² = 35) terhadap Gd³⁺ (p_eff² = 63). (Kunci: 35 / 63 ≈ 0,556 atau 55,6%). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Efisiensi kontras MRI nyata juga bergantung pada laju pertukaran molekul air dan waktu rotasi molekul kelat.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan konsep paramagnetisme isotropik Gd³⁺ ke aplikasi medis nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MRI mendeteksi sinyal magnetik langsung dari atom gadolinium (padahal yang dibaca ialah relaksasi proton air).</p>
  </details>

  <details>
  <summary><h3>D. Ion 3d dengan Momen Besar dan Bahan Magnet Permanen Masa Depan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas peran masing-masing dalam rezim paramagnetik sebelum transisi. Fokus subbab: Peran sinergis ion 3d (suhu tatanan tinggi) dan 4f (anisotropi besar) pada aloi modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam sifat paramagnetik terisolasi, ion 4f unggul karena momen besar dan anisotropi kuat (misal Nd³⁺, Sm³⁺, Dy³⁺), sementara ion 3d unggul karena interaksi pertukaran kuat (tumpang tindih orbital luar).</li>
    <li>kombinasi keduanya melahirkan magnet permanen terkuat seperti Nd₂Fe₁₄B yang dibahas di Buku 32.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orbital 3d (luar, pertukaran kuat) vs 4f (dalam, anisotropi kuat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di atas suhu Curie, magnet permanen pun kembali berperilaku paramagnetik Curie–Weiss.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aloi berbahan dasar Fe (3d), jarak atomik pendek memungkinkan pertukaran kuat, sedangkan tambahan atom Nd/Dy (4f) mengunci arah momen melalui anisotropi kristal 4f. Latihan: Mengapa ion 4f saja umumnya memiliki suhu tatanan magnetik lebih rendah daripada logam 3d? (Kunci: karena kulit 4f tersembunyi di dalam sehingga tumpang tindih pertukaran langsung antar ion tetangga sangat lemah). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pembahasan mendalam mekanisme pertukaran dan magnet permanen disajikan pada Buku 32.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyiapkan transisi konseptual dari Buku 31 ke Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira momen magnetik besar atom tunggal otomatis menjamin suhu Curie tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Tabel Prediksi p_eff Lintas Deret Transisi 3d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi ion mana yang paling dekat vs paling menyimpang dari prediksi spin-only. Fokus subbab: Verifikasi langsung teori spin-only terhadap kisaran data eksperimen Ti³⁺ hingga Cu²⁺.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>deret 3d (d¹ hingga d⁹) menunjukkan kesesuaian sangat baik dengan rumus spin-only √[n(n+2)], kecuali sedikit kenaikan pada Co²⁺ (d⁷: 3,87 spin-only vs ~4,3–5,2 eksperimen) dan Ni²⁺ (d⁸: 2,83 vs ~2,9–3,3) akibat kontribusi orbital tak padam penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d¹(1,73), d²(2,83), d³(3,87), d⁴(4,90), d⁵(5,92), d⁶(4,90), d⁷(3,87), d⁸(2,83), d⁹(1,73).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simetri jumlah elektron tak berpasangan: d^n dan d^(10−n) memiliki nilai spin-only identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baik Ti³⁺ (d¹) maupun Cu²⁺ (d⁹) memiliki tepat 1 elektron/lubang tak berpasangan (spin-only 1,73 μ_B), namun eksperimen Cu²⁺ sedikit lebih tinggi (~1,8–2,0 μ_B) karena g lebih dari 2 (λ negatif). Latihan: Sebutkan pasangan ion d^n dan d^(10−n) yang sama-sama memiliki nilai spin-only 4,90 μ_B. (Kunci: d⁴ dan d⁶ spin-tinggi, misalnya Cr²⁺/Mn³⁺ dan Fe²⁺). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya berlaku bagi kompleks spin tinggi; kompleks spin rendah memiliki n berbeda.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi rujukan cepat saat menganalisis sampel garam logam transisi di laboratorium.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai eksperimen Co²⁺ (4,8 μ_B) berarti ion tersebut memiliki 4 elektron tak berpasangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Paramagnetisme Pauli dan Diamagnetisme Landau pada Logam</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa gas elektron bebas di dalam logam menunjukkan suseptibilitas positif kecil yang hampir bebas suhu.</p>

  <details>
  <summary><h3>A. Mengapa Elektron Konduksi Tidak Mengikuti Hukum Curie</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisik mengapa hanya fraksi kecil ~T/T_F elektron dekat permukaan Fermi yang dapat membalik spin. Fokus subbab: Peran prinsip larangan Pauli dan suhu Fermi T_F ~ 50.000 K dalam menekan χ logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>jika seluruh elektron konduksi logam mengikuti hukum Curie, suseptibilitas tembaga atau natrium pada 300 K akan ratusan kali lebih besar dari nilai sebenarnya.</li>
    <li>karena elektron adalah fermion, prinsip Pauli melarang elektron di dalam bola Fermi membalik spin.</li>
    <li>hanya elektron dalam pita selebar k_B T di sekitar E_F yang responsif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_F (energi Fermi, ~2–10 eV), T_F = E_F / k_B (~10⁴–10⁵ K), g(E_F) (rapat keadaan di E_F).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi elektron aktif ≈ T / T_F, sehingga χ_Pauli ≈ χ_Curie × (T / T_F) — faktor T saling menghilangkan!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tembaga dengan E_F = 7,0 eV (T_F ≈ 81.200 K), pada suhu ruang 300 K hanya fraksi 300 / 81.200 ≈ 0,37% elektron konduksi yang dapat berpartisipasi membalik spin! Latihan: Berapa persen elektron aktif pada suhu ruang 300 K untuk logam natrium dengan E_F = 3,24 eV (T_F ≈ 37.600 K)? (Kunci: ≈ 0,80%). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Sifat bebas suhu ini berlaku selama T ≪ T_F (semua suhu padat biasa hingga titik leleh logam).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi dasar fisika magnetisme logam sebelum kriteria Stoner di Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hukum Curie 1/T untuk memprediksi sifat magnetik elektron konduksi logam sederhana.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Rumus Suseptibilitas Pauli χ_Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung χ_Pauli langsung dari rapat keadaan energi Fermi g(E_F). Fokus subbab: Pergeseran pita spin-↑ dan spin-↓ sebesar ±μ_B B menghasilkan magnetisasi M = μ_B² g(E_F) B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam medan B, pita energi spin-↑ turun sebesar μ_B B dan spin-↓ naik sebesar μ_B B.</li>
    <li>selisih jumlah spin per volume adalah Δn = (1/2) g(E_F) × (2 μ_B B) = g(E_F) μ_B B.</li>
    <li>sehingga M = μ_B Δn = μ_B² g(E_F) B dan χ_Pauli = μ₀ μ_B² g(E_F).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g(E_F) = 3 n / (2 E_F) (rapat keadaan total kedua spin per satuan volume, J⁻¹·m⁻³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi gas elektron bebas: χ_Pauli = 3 μ₀ n μ_B² / (2 E_F).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk natrium (n = 2,65×10²⁸ m⁻³, E_F = 3,24 eV = 5,19×10⁻¹⁹ J), diperoleh χ_Pauli = 3 × 4π×10⁻⁷ × 2,65×10²⁸ × (9,274×10⁻²⁴)² / (2 × 5,19×10⁻¹⁹) ≈ +8,28 × 10⁻⁶ (bebas suhu!). Latihan: Hitung χ_Pauli untuk kalium (n = 1,40×10²⁸ m⁻³, E_F = 2,12 eV = 3,40×10⁻¹⁹ J). (Kunci: ≈ +6,68 × 10⁻⁶). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada logam nyata, interaksi elektron-elektron (faktor penguatan Stoner) dan efek massa efektif m* menggeser nilai χ_Pauli.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi pintu masuk langsung menuju kriteria feromagnetisme pita Stoner di Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2 pada g(E_F) untuk tiap sub-pita spin saat menghitung Δn.</p>
  </details>

  <details>
  <summary><h3>C. Diamagnetisme Landau dan Hubungan χ_Landau = −(1/3) χ_Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suseptibilitas bersih logam sederhana χ_logam = (2/3) χ_Pauli + χ_core. Fokus subbab: Gabungan respons spin (Pauli) dan orbital (Landau) pada gas elektron bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>kuantisasi orbital elektron konduksi menjadi tingkat Landau (Bab 3D) menghasilkan diamagnetisme orbital berorde χ_Landau = −(1/3) (m_e / m*)² χ_Pauli.</li>
    <li>untuk elektron bebas (m* = m_e), total elektron konduksi ialah χ_Pauli − (1/3)χ_Pauli = +(2/3)χ_Pauli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_total = χ_Pauli + χ_Landau + χ_core = χ_Pauli [1 − (1/3)(m_e/m*)²] + χ_core.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika massa efektif m* sangat kecil (misal bismut), faktor (m_e/m*)² membuat χ_Landau mendominasi sehingga logam menjadi diamagnetik kuat!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tembaga (m* ≈ m_e), kontribusi elektron konduksi bersih +(2/3)χ_Pauli ≈ +1,0×10⁻⁵ dikalahkan oleh diamagnetisme ion inti Cu⁺ (χ_core ≈ −2,0×10⁻⁵) sehingga tembaga secara total bersifat diamagnetik (χ ≈ −1,0×10⁻⁵)! Latihan: Hitung rasio χ_Landau / χ_Pauli untuk semikonduktor bermassa efektif m* = 0,2 m_e. (Kunci: −(1/3)(5)² ≈ −8,33 — diamagnetik kuat!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Nilai χ_Pauli lebih dari |χ_Landau| hanya bila m* lebih besar dari m_e / √3 ≈ 0,58 m_e.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyatukan teori Landau Bab 3D dengan diamagnetisme kuat bismut Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua logam alkali/mulia pasti memiliki χ positif total tanpa memperhitungkan χ_core.</p>
  </details>

  <details>
  <summary><h3>D. Faktor Penguatan Stoner pada Logam Transisi (Pd dan Pt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor penguatan Stoner S = 1 / [1 − I g(E_F)] pada paladium. Fokus subbab: Bagaimana interaksi pertukaran memperbesar χ_Pauli hingga mendekati instabilitas feromagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada logam transisi seperti Pd dan Pt, pita d yang sempit menghasilkan g(E_F) sangat tinggi.</li>
    <li>interaksi pertukaran elektron-elektron (parameter I) memperkuat respons spin menurut χ = χ_Pauli / [1 − U g(E_F)].</li>
    <li>paladium memiliki U g(E_F) ≈ 0,90 sehingga χ-nya diperkuat ~10× lipat — hampir saja feromagnetik!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Stoner S = [1 − U g(E_F)]⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika U g(E_F) ≥ 1 (kriteria Stoner), logam mengalami transisi menjadi feromagnetik spontan (Fe, Co, Ni — dibahas di Buku 32).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Logam paladium memiliki U g(E_F) ≈ 0,90 sehingga faktor Stoner S = 1 / (1 − 0,90) = 10× (paramagnetik diperkuat!). Latihan: Jika suatu aloi Pd–Ni dinaikkan kadar Ni-nya hingga U g(E_F) = 0,96, berapa kali lipat penguatan Stonernya? (Kunci: 1 / 0,04 = 25×). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Menjelaskan pula mengapa sedikit pengotor Fe/Co di dalam Pd membentuk momen raksasa terpolarisasi.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi jembatan paling mulus dari paramagnetisme logam Buku 31 ke feromagnetisme pita Stoner Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan logam Pd dan Pt mengikuti hukum Curie tinggi karena nilai χ-nya besar.</p>
  </details>

  <details>
  <summary><h3>E. Efek de Haas–van Alphen sebagai Pemeta Permukaan Fermi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung luas penampang ekstrem permukaan Fermi S_F dari periode Δ(1/B). Fokus subbab: Osilasi periodik magnetisasi M terhadap 1/B akibat melintasnya tingkat Landau melewati E_F.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada suhu sangat rendah dan logam murni dalam medan tinggi, setiap kali tingkat Landau melintasi energi Fermi E_F, energi dan magnetisasi berosilasi periodik terhadap 1/B.</li>
    <li>periode Δ(1/B) = 2π e / (ħ S_F) memberi pengukuran langsung luas penampang permukaan Fermi logam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ(1/B) = 2π e / (ħ S_F) (T⁻¹), S_F (luas penampang k-space, m⁻²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran ini merupakan salah satu bukti kuantitatif terkuat realitas permukaan Fermi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika periode osilasi suatu logam adalah Δ(1/B) = 2,0 × 10⁻⁴ T⁻¹, maka luas penampang permukaan Ferminya ialah S_F = (2π × 1,602×10⁻¹⁹) / (1,055×10⁻³⁴ × 2,0×10⁻⁴) ≈ 4,77 × 10¹⁹ m⁻². Latihan: Hitung periode Δ(1/B) bila luas penampang ekstrem S_F = 1,0 × 10²⁰ m⁻². (Kunci: ≈ 9,54 × 10⁻⁵ T⁻¹). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya teramati bila ω_c τ ≫ 1 (sampel kristal tunggal sangat murni pada suhu ~1–4 K).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menutup bab magnetisme elektron bebas secara eksperimental.</p>

  <h4>Kesalahan umum</h4>
  <p>Memplot osilasi de Haas–van Alphen terhadap B (bukan 1/B) saat mencari periode konstan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Termodinamika dan Kerja Magnetik pada Bahan Linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum energi bebas Helmholtz/Gibbs, perubahan suhu adiabatik, dan hukum termodinamika sistem magnetik.</p>

  <details>
  <summary><h3>A. Kerja Magnetik dW = μ₀ H dM dan Energi Bebas Gibbs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi magnetisasi per satuan volume saat medan dinaikkan dari 0 ke H. Fokus subbab: Perumusan diferensial energi dalam dU = T dS + μ₀ H dM (per satuan volume).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>kerja reversibel untuk memagnetisasi bahan paramagnetik/diamagnetik persatuan volume adalah δW = μ₀ H dM.</li>
    <li>untuk bahan linier (M = χ H), integrasi memberi densitas energi tersimpan u_m = (1/2) μ₀ χ H².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dU = T dS + μ₀ H dM, dG = −S dT − μ₀ M dH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan Maxwell magnetik: (∂S / ∂H)_T = μ₀ (∂M / ∂T)_H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk garam paramagnetik Curie (M = C H / T), diperoleh (∂M/∂T)_H = −C H / T² negatif, sehingga (∂S/∂H)_T = −μ₀ C H / T² negatif — membuktikan menaikkan medan magnet secara isotermal menurunkan entropi spin! Latihan: Hitung densitas energi magnetisasi u_m = ½ μ₀ χ H² (dalam J/m³) untuk bahan dengan χ = 2,0 × 10⁻³ pada H = 1,0 × 10⁵ A/m. (Kunci: ≈ 12,6 J/m³). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Tanda kerja μ₀ H dM mengecualikan energi medan hampa ½ μ₀ H².</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi dasar penurunan ketat efek magnetokalorik pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahan diamagnetik (χ negatif) menerima panas saat medan dinaikkan secara isotermal (tanda ∂S/∂H ≈ 0).</p>
  </details>

  <details>
  <summary><h3>B. Kapasitas Panas Magnetik dan Anomali Schottky</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi suhu puncak kapasitas panas Schottky untuk doublet spin-½. Fokus subbab: Puncak kapasitas panas khas sistem dua-level Zeeman di sekitar k_B T ≈ 0,42 Δ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada sistem spin-½ ber-celah Δ = 2 μ_B B, kapasitas panas magnetik per spin bernilai C_m = k_B (Δ / k_B T)² exp(Δ/k_B T) / [1 + exp(Δ/k_B T)]².</li>
    <li>C_m bernilai nol di T → 0 (keadaan dasar beku), memuncak di k_B T ≈ 0,417 Δ, lalu meluruh sebagai T⁻² di suhu tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ = 2 μ_B B, T_peak ≈ 0,417 × (Δ / k_B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Puncak tinggi C_m,max ≈ 0,439 k_B per spin (atau ~3,65 J·mol⁻¹·K⁻¹).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada medan B = 5,0 T, Δ/k_B = 2 × 0,6717 × 5 = 6,72 K; maka puncak kapasitas panas Schottky terjadi pada suhu T_peak ≈ 0,417 × 6,72 ≈ 2,80 K. Latihan: Pada medan B berapa puncak Schottky spin-½ muncul tepat di suhu helium cair T = 4,2 K? (Kunci: Δ/k_B = 10,07 K → B ≈ 7,50 T). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Di suhu di atas puncak, ekor T⁻² sering dipakai untuk mengukur besar celah Δ tanpa EPR.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan sistem dua-level Bab 6D dengan pengukuran kalorimetri suhu rendah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitas panas spin-½ terus naik tak terbatas saat suhu dinaikkan.</p>
  </details>

  <details>
  <summary><h3>C. Entropi Spin Maksimum R ln(2J + 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi nilai bilangan kuantum J dari eksperimen kapasitas panas. Fokus subbab: Konservasi integral ∫ (C_m / T) dT terhadap jumlah tingkat kuantum 2J + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>seluruh entropi magnetik dari pengacakan 2J+1 tingkat spin ialah ΔS_m = R ln(2J + 1) per mol.</li>
    <li>dengan mengintegrasikan kurva C_m(T) / T dari T = 0 hingga suhu tinggi, eksperimen dapat menghitung langsung nilai J efektif ion magnetik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = 8,314 J/(mol·K), ΔS_m = R ln(2J + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk S = 1/2: R ln 2 ≈ 5,76 J/(mol·K); untuk S = 5/2 (Mn²⁺/Fe³⁺): R ln 6 ≈ 14,9 J/(mol·K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garam gadolinium Gd³⁺ (J = 7/2, 8 tingkat) menyimpan entropi magnetik maksimum ΔS_m = 8,314 × ln 8 ≈ 17,3 J/(mol·K). Latihan: Hitung entropi magnetik maksimum per mol untuk ion spin-tinggi Co²⁺ (S = 3/2, jika dianggap spin-only 4 tingkat). (Kunci: 8,314 × ln 4 ≈ 11,53 J/(mol·K)). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Kontribusi getaran kisi fonon (∝ T³) harus dikurangkan terlebih dahulu sebelum mengintegrasikan C_m / T.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyediakan alat verifikasi independen terhadap nilai J dari plot Curie–Weiss.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ln(J) bukannya ln(2J + 1) saat menghitung entropi spin.</p>
  </details>

  <details>
  <summary><h3>D. Perubahan Suhu Adiabatik pada Efek Magnetokalorik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ΔT_ad untuk garam paramagnetik Curie ideal pada medan sedang. Fokus subbab: Hubungan Maxwell dT = −(T / C_H) (∂M / ∂T)_H μ₀ dH.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada kondisi adiabatik (dS = 0), menaikkan medan magnet memanaskan bahan paramagnetik sebesar ΔT_ad = ∫ −(T/C_H) μ₀ (∂M/∂T)_H dH.</li>
    <li>memaksimalkan efek magnetokalorik menuntut kapasitas panas kisi C_H kecil (suhu rendah) dan kemiringan |∂M/∂T| besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔT_ad (K), C_H (kapasitas panas total pada medan tetap, J/(m³·K)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bahan Curie murni, (∂M/∂T)_H = −C H / T² sehingga tanda ΔT_ad positif saat dH positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena C_kisi ∝ T³ turun sangat cepat di suhu kriogenik, pendinginan ADR sangat efektif di bawah ~4 K namun kurang efektif di suhu ruang menggunakan garam paramagnetik biasa. Latihan: Jika suatu bahan memiliki −(T/C_H)μ₀(∂M/∂T)_H = 0,25 K/T, berapa perkiraan ΔT_ad untuk perubahan medan ΔB = 2,0 T? (Kunci: +0,50 K). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pendinginan magnetik suhu ruang umumnya memakai transisi fase magnetik orde pertama di sekitar suhu Curie (Buku 32).</p>

  <h4>Kaitan antarbab</h4>
  <p>Melengkapi analisis mekanisme ADR kualitatif dari Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua bahan paramagnetik mengalami pendinginan besar saat didemagnetisasi di suhu ruang.</p>
  </details>

  <details>
  <summary><h3>E. Hukum Ketiga Termodinamika dan Batas Nol Mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan resolusi fisik divergensi χ(T) → ∞ melalui interaksi lemah atau efek kuantum. Fokus subbab: Mengapa suseptibilitas Curie χ = C/T tak mungkin divergen hingga T = 0 nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>hukum Curie ideal memprediksi χ → ∞ dan S_m tetap R ln(2J+1) sampai T = 0, yang bertentangan dengan Hukum Ketiga Termodinamika (entropi menuju satu nilai konstan saat T → 0).</li>
    <li>pada dunia nyata, interaksi dipol kecil, ZFS, atau efek Kondo pasti mengangkat degenerasi spin sebelum T = 0 tercapai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>lim_{T→0} S(T) = 0 (keadaan dasar tunggal non-degenerat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Transisi ke keadaan teratur (T_N / T_C) atau pemisahan ZFS memaksa (∂M/∂T) → 0 saat T → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada garam CMN (cerium magnesium nitrate) yang paling mendekati paramagnet ideal, deviasi dari hukum Curie dan tatanan magnetik lemah tetap muncul di sekitar T ≈ 1,9 mK sehingga entropi runtuh menuju nol. Latihan: Apa konsekuensi hukum ketiga terhadap nilai turunan (∂M/∂T)_H saat T → 0? (Kunci: menuju nol karena (∂S/∂H)_T = μ₀(∂M/∂T)_H → 0). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Sistem spin-glass menunjukkan entropi sisa non-kesetimbangan akibat pembekuan kinetik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menutup landasan termodinamika Buku 31 secara konseptual utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan rumus χ = C/T sebagai hukum eksak hingga suhu 0 K mutlak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Metode Eksperimental Pengukuran Suseptibilitas dan Resonansi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas instrumen kunci laboratorium untuk mengukur sinyal lemah diamagnetik dan paramagnetik.</p>

  <details>
  <summary><h3>A. Neraca Magnetik Gouy dan Evans</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung χ volumetrik langsung dari perubahan massa semu Δm pada neraca analitik. Fokus subbab: Pengukuran gaya tarik/tolak sampel silinder panjang yang ujungnya berada di medan maksimum dan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada neraca Gouy, satu ujung tabung silinder sampel (luas penampang A) ditempatkan di celah magnet seragam B dan ujung lainnya di daerah medan nol.</li>
    <li>gaya vertikal F_z = Δm g = (1/2 μ₀) χ A B².</li>
    <li>metode Evans membalik susunan sehingga sampel tetap diam sementara magnet bergerak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δm (perubahan berat semu, kg), A (m²), B (T), χ = 2 μ₀ Δm g / (A B²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi tabung kosong wajib dikurangkan terlebih dahulu karena kaca/kuarsa bersifat diamagnetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tabung sampel berluas penampang A = 1,0 × 10⁻⁵ m² dalam medan B = 0,80 T mengalami kenaikan berat semu Δm = 2,0 mg (1,96 × 10⁻⁵ N), maka χ = (2 × 4π×10⁻⁷ × 1,96×10⁻⁵) / (10⁻⁵ × 0,64) ≈ +7,70 × 10⁻⁶ (paramagnetik). Latihan: Berapa perubahan gaya (dalam mN) bila sampel diamagnetik dengan χ = −1,0 × 10⁻⁴, A = 2,0 × 10⁻⁵ m², dan B = 1,0 T? (Kunci: ≈ −0,80 mN). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Metode Gouy membutuhkan sampel seragam yang cukup banyak (~100–500 mg) dan tidak cocok untuk kristal tunggal mikroskopis.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengaplikasikan rumus gaya gradien medan Bab 1E pada alat ukur laboratorium nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan sinyal diamagnetik tabung kaca pembawa sampel.</p>
  </details>

  <details>
  <summary><h3>B. Magnetometer Sampel Bergetar (VSM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan amplitudo sinyal tegangan dengan momen magnetik total m. Fokus subbab: Deteksi tegangan induksi Faraday dari sampel yang digetarkan secara periodik di dalam kumparan pickup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam VSM, sampel digetarkan secara mekanik (frekuensi ~40–80 Hz) di tengah medan magnet DC.</li>
    <li>fluks magnetik yang berosilasi menginduksi tegangan AC pada kumparan pickup sesuai hukum Faraday.</li>
    <li>detektor lock-in mengekstrak momen magnetik total m (A·m²) dengan kepekaan ~10⁻⁹ A·m².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m (momen magnetik total, A·m²), M = m / V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal kalibrasi biasanya memakai bola nikel standar bersertifikat pada suhu ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu sampel serbuk bermassa 50 mg (ρ = 2.500 kg/m³, V = 2,0×10⁻⁸ m³) memberikan momen m = 4,0 × 10⁻⁷ A·m² pada B = 1,0 T (H = 7,96×10⁵ A/m), maka M = 20 A/m dan χ = 2,51 × 10⁻⁵. Latihan: Hitung magnetisasi M (A/m) jika sampel bervolume 1,0 × 10⁻⁸ m³ menghasilkan momen m = 5,0 × 10⁻⁷ A·m². (Kunci: 50 A/m). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Kepekaan VSM bisa kalah oleh derau getaran mekanis saat mengukur sinyal diamagnetik sangat lemah.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi jembatan karakterisasi antara paramagnetisme Buku 31 dan histeresis feromagnetik Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira VSM dapat langsung mengukur kerapatan fluks B tanpa mengetahui volume atau massa sampel.</p>
  </details>

  <details>
  <summary><h3>C. Magnetometri SQUID untuk Sinyal Ultra-Lemah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa SQUID mampu mengukur perubahan momen hingga ~10⁻¹¹ A·m². Fokus subbab: Pemanfaatan kuantisasi fluks magnetik Φ₀ = h/(2e) dan sambungan Josephson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Superconducting Quantum Interference Device (SQUID) merupakan detektor fluks magnetik paling peka di fisika eksperimental.</li>
    <li>satu kuantum fluks Φ₀ = h / (2e) ≈ 2,068 × 10⁻¹⁵ Wb.</li>
    <li>SQUID dapat memantau sinyal paramagnetik sangat kecil, kristal tunggal nano, maupun transisi suhu milikelvin hingga 400 K.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ₀ = h / (2e) ≈ 2,068 × 10⁻¹⁵ Wb (V·s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal sampel dipindai sepanjang sumbu kumparan gradiometer superkonduktor orde kedua untuk meniadakan derau medan luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kumparan pickup SQUID berluas 1,0 cm² (10⁻⁴ m²), perubahan medan hanya sebesar 1 Φ₀ setara dengan ΔB = 2,068×10⁻¹⁵ / 10⁻⁴ ≈ 2,07 × 10⁻¹¹ T (20,7 pikotesla!). Latihan: Hitung perubahan medan magnet ΔB (dalam pT) yang menghasilkan 1 Φ₀ melalui kumparan seluas 4,0 cm². (Kunci: ≈ 5,17 pT). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pengotor besi jejak seukuran debu mikroskopis dapat mendominasi sinyal sampel diamagnetik di SQUID.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi instrumen standar pengukuran kurva χ(T) presisi tinggi di seluruh fisika zat padat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal magnetisasi latar belakang tempat sampel (straw/kapsul gelatin) saat mengukur sinyal ~10⁻¹⁰ A·m².</p>
  </details>

  <details>
  <summary><h3>D. Resonansi Paramagnetik Elektron (EPR / ESR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi resonansi X-band (~9,5 GHz) dan medan magnet resonansinya. Fokus subbab: Penyerapan gelombang mikro pada frekuensi hν = g μ_B B untuk menentukan faktor g lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ketika sampel paramagnetik ditempatkan dalam medan statis B dan disinari gelombang mikro berfrekuensi ν, transisi spin Δm_S = ±1 terjadi tepat saat hν = g μ_B B.</li>
    <li>posisi puncak memberi nilai faktor g (mendeteksi orbital quenching dan kopling spin-orbit), sedangkan struktur hiperhalus menyingkap interaksi dengan inti atom sekitar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>hν = g μ_B B → B_res [T] ≈ 0,0714 × ν [GHz] / g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk elektron bebas (g ≈ 2,0023) pada pita X (ν = 9,5 GHz): B_res ≈ 0,339 T (339 mT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu kompleks Cu²⁺ menunjukkan resonansi EPR X-band (ν = 9,50 GHz) pada medan B_res = 0,305 T, maka faktor g lokalnya ialah g = 0,0714 × 9,50 / 0,305 ≈ 2,22 (mengonfirmasi kontribusi spin-orbit λ negatif!). Latihan: Hitung medan resonansi B_res untuk sampel radikal bebas g = 2,00 pada spektrometer Q-band (ν = 35,0 GHz). (Kunci: ≈ 1,25 T). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Ion dengan relaksasi spin sangat cepat hanya menunjukkan garis EPR tajam pada suhu kriogenik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengukur langsung faktor g yang diturunkan secara teoretis di Bab 4B dan Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan resonansi EPR elektron (GHz) dengan NMR proton (MHz) pada medan magnet yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Hamburan Neutron dan Bentuk Faktor Magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan hamburan neutron magnetik dari difraksi sinar-X biasa. Fokus subbab: Pengukuran distribusi spasial rapat spin di sekitar ion paramagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>neutron memiliki momen magnetik sehingga terhambur oleh elektron tak berpasangan di dalam atom.</li>
    <li>pada bahan paramagnetik, hamburan bersifat tidak koheren (menyebar seragam) namun tetap mengikuti faktor bentuk magnetik f(Q) yang meluruh cepat saat Q besar akibat ukuran awan orbital 3d atau 4f.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q (vektor transfer momentum, Å⁻¹), f(Q) (transformasi Fourier rapat spin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peluruhan f(Q) lebih lambat untuk ion 4f (orbital kecil) dibanding ion 3d (orbital lebih lebar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena radius orbital 4f lebih rapat di sekitar inti dibanding 3d, sinyal hamburan neutron magnetik ion lantanida masih terukur jelas pada sudut hamburan Q yang lebih besar. Latihan: Mengapa sinar-X konvensional sulit membedakan arah spin elektron dibanding neutron? (Kunci: karena hamburan sinar-X didominasi muatan seluruh elektron inti, bukan momen spin tak berpasangan). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Untuk menentukan struktur tatanan spin periodik, materi harus berada di bawah T_C atau T_N (Buku 32–33).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyiapkan metode eksperimen difraksi neutron yang penting bagi antiferomagnet Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira neutron hanya berinteraksi dengan inti atom melalui gaya nuklir kuat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terpadu: Identifikasi Ion dari Data χ(T)</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih alur analisis data laboratorium nyata langkah demi langkah dari nilai mentah menuju identitas bilangan kuantum ion.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Garam Logam Transisi 3d Tak Dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keadaan oksidasi dan konfigurasi d dari kemiringan 1/χ_para terhadap T. Fokus subbab: Menghitung χ_mol, melakukan koreksi Pascal, dan mengekstrak p_eff untuk mengidentifikasi kation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>suatu garam paramagnetik ber-M_r = 280 g/mol menunjukkan regresi linier 1/χ_mol,para vs T dengan kemiringan 3,66 × 10⁴ mol/(m³·K) dan perpotongan θ_CW = −4 K.</li>
    <li>langkah: hitung C_mol, lalu p_eff, lalu cocokkan ke deret spin-only d¹–d⁹.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_mol = 1 / kemiringan; p_eff = √(C_mol / 1,571×10⁻⁶).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan nilai spin-only √[n(n+2)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_mol = 1 / 3,66×10⁴ ≈ 2,73 × 10⁻⁵ m³·K/mol → p_eff = √(2,73×10⁻⁵ / 1,571×10⁻⁶) = √17,4 ≈ 4,17 μ_B. Nilai ini berada tepat di kisaran d³ spin-only 3,87 (sedikit naik? tidak, Cr³⁺ biasa ~3,8) atau lebih khas bagi d⁷ spin-tinggi Co²⁺ (spin-only 3,87 + kontribusi orbital). Latihan: Bila suatu sampel lain memiliki C_mol = 5,50 × 10⁻⁵ m³·K/mol, berapa p_eff-nya dan ion 3d mana yang cocok? (Kunci: 5,92 μ_B; d⁵ spin-tinggi Mn²⁺ atau Fe³⁺). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Uji tambahan (seperti EPR atau spektroskopi UV-Vis) dianjurkan untuk membedakan konfigurasi yang memiliki n sama (misal d⁴ vs d⁶).</p>

  <h4>Kaitan antarbab</h4>
  <p>Merangkai prosedur Bab 1B, 2D, 4D, dan 6E menjadi satu alur kerja laboratorium.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencocokkan p_eff dengan rumus J ion bebas pada kompleks 3d.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Oksida Tanah Jarang (Gd₂O₃ vs Nd₂O₃)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kontribusi dua ion magnetik per satuan rumus senyawa M₂O₃. Fokus subbab: Membandingkan kurva χ(T) dua oksida lantanida berdasarkan jumlah atom magnetik per rumus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam satu mol senyawa M₂O₃ terdapat tepat 2 mol ion M³⁺.</li>
    <li>maka konstanta Curie molar senyawa ialah C_mol(M₂O₃) = 2 × C_mol(M³⁺).</li>
    <li>pengabaian faktor stoikiometri 2 ini membuat momen efektif tampak √2 kali lebih besar!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_mol(senyawa) = z × C_mol(ion), dengan z jumlah ion magnetik per rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p_eff(per ion) = √[C_mol(senyawa) / (z × 1,571×10⁻⁶)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Gd₂O₃ (z = 2, p_eff Gd³⁺ = 7,94 μ_B, p_eff² = 63), diperoleh C_mol = 2 × 1,571×10⁻⁶ × 63 ≈ 1,98 × 10⁻⁴ m³·K/mol! Sedangkan untuk Nd₂O₃ (z = 2, p_eff ≈ 3,62 μ_B, p_eff² = 13,1), C_mol ≈ 4,12 × 10⁻⁵ m³·K/mol (4,8× lebih kecil). Latihan: Jika suatu senyawa Dy₂O₃ (z = 2) memiliki p_eff per ion Dy³⁺ = 10,65 μ_B, berapa C_mol per mol rumus Dy₂O₃? (Kunci: ≈ 3,56 × 10⁻⁴ m³·K/mol). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada suhu rendah, interaksi super-exchange antar ion M³⁺ menghasilkan nilai θ_CW negatif kecil.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengaplikasikan perhitungan 4f Bab 10A pada kimia stoikiometri oksida nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi C_mol senyawa dengan jumlah atom magnetik per rumus kimia z.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Memisahkan Kontribusi Pauli dan Pengotor Curie</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konsentrasi pengotor paramagnetik (dalam ppm) dari ekor Curie suhu rendah. Fokus subbab: Pemodelan χ(T) = χ₀ + C_imp / T pada logam normal yang tercemar sedikit besi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sampel logam mulia ideal (misal tembaga atau aluminium) seharusnya menunjukkan χ konstan terhadap suhu.</li>
    <li>adanya pengotor ion paramagnetik jejak menimbulkan ekor 1/T di bawah 20 K.</li>
    <li>dengan mengeplot χ terhadap 1/T, intersep sumbu vertikal memberi χ₀ murni dan kemiringan memberi kadar pengotor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(T) = χ₀ + C_imp / T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi atom pengotor f_imp = C_imp / C_100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sampel tembaga menunjukkan χ = −1,0 × 10⁻⁵ pada suhu ruang, namun naik ke +1,0 × 10⁻⁵ pada T = 4 K; maka C_imp ≈ (2,0×10⁻⁵) × 4 = 8,0 × 10⁻⁵ K! Dibanding C murni Fe (~0,05–0,5 K tergantung momen), sampel tersebut mengandung pengotor ratusan ppm. Latihan: Jika suatu plot χ vs 1/T memiliki intersep χ₀ = +1,5 × 10⁻⁵ dan kemiringan 3,0 × 10⁻⁴ K, berapa nilai χ pada T = 300 K dan T = 10 K? (Kunci: 300 K: +1,6 × 10⁻⁵; 10 K: +4,5 × 10⁻⁵). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pengotor feromagnetik (klaster besi) menimbulkan kontribusi konstan bergantung medan H (kurva Honda–Owen).</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengintegrasikan Bab 3E dan Bab 11 pada evaluasi kemurnian sampel logam.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan χ di bawah 10 K pada logam tembaga berasal dari sifat intrinsik elektron konduksinya.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Pemetaan Kurva Brillouin pada Garam CMN &amp; Gd₂(SO₄)₃</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai y = g_J μ_B J B / (k_B T) dan membandingkan posisi saturasi. Fokus subbab: Verifikasi penuh kejenuhan magnetisasi M(B, T) pada medan hingga 7 T dan T = 2 K.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pengukuran M(B) pada beberapa suhu (2 K, 4 K, 10 K) akan runtuh (collapse) ke satu kurva universal jika diplot terhadap sumbu B / T.</li>
    <li>kecocokan kurva universal dengan B_J(y) membuktikan tidak adanya interaksi kuat antar ion dan mengonfirmasi nilai J.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>y = g_J μ_B J B / (k_B T), M_s = N g_J μ_B J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kurva M vs B/T dari suhu 2 K dan 4 K tidak berimpit, artinya ada ZFS atau interaksi antar ion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk garam Gd³⁺ (g_J = 2, J = 7/2 → g_J J = 7), pada B = 2 T dan T = 2 K (B/T = 1 T/K), y = 7 × 0,6717 × 1 ≈ 4,70 (sudah mendekati saturasi!). Latihan: Hitung nilai y untuk ion spin-½ (g_J J = 1) pada rasio B/T yang sama (1 T/K). (Kunci: y = 0,672 — masih jauh dari saturasi!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Metode collapse plot M vs B/T adalah uji standar cepat keidealan paramagnet di laboratorium.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyatukan teori Brillouin Bab 6B dengan analisis data VSM/SQUID Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeplot M hanya terhadap B tanpa membagi dengan suhu T saat membandingkan berbagai kurva.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus 5: Desain Magnet Levitasi Diamagnetik Grafit Pirolitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah gradien medan magnet meja cukup untuk melayangkan keping grafit tipis. Fokus subbab: Menghitung gaya angkat magnet permanen NdFeB pada pelat tipis grafit pirolitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>berbeda dengan air yang membutuhkan magnet Bitter 16 T, grafit pirolitik memiliki χ_⊥ ≈ −4,5 × 10⁻⁴ dengan kerapatan hanya ρ ≈ 2.200 kg/m³.</li>
    <li>syarat levitasi B (dB/dz) = μ₀ ρ g / |χ| hanya ≈ 60 T²/m sehingga dapat dicapai dengan susunan magnet neodymium biasa!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ_grafit ≈ 2.200 kg/m³, χ_⊥ ≈ −4,5 × 10⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B (dB/dz) = (4π×10⁻⁷ × 2.200 × 9,81) / 4,5×10⁻⁴ ≈ 60,3 T²/m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet neodymium yang menghasilkan B = 0,50 T dengan gradien lokal 150 T/m menghasilkan produk B (dB/dz) = 75 T²/m (melebihi syarat 60,3 T²/m → grafit langsung melayang!). Latihan: Hitung rasio syarat B(dB/dz) levitasi air (1.364 T²/m) terhadap grafit pirolitik (60,3 T²/m). (Kunci: ≈ 22,6× lebih mudah melayangkan grafit!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Posisi pelat harus ditempatkan mendatar agar komponen χ_⊥ yang dominan sejajar medan vertikal.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengkontraskan skala laboratorium ekstrem (air, Bab 8E) dengan eksperimen meja sederhana (grafit).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira grafit pirolitik melayang karena adanya arus eddy kontinu (padahal statis murni akibat diamagnetisme!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Katalog Miskonsepsi Populer tentang Dia- dan Paramagnetisme</h2></summary>

<p><strong>Catatan:</strong> Bab ini membongkar lima salah kaprah umum yang sering muncul pada buku pengantar dan komunikasi sains.</p>

  <details>
  <summary><h3>A. Miskonsepsi: Bahan Non-Feromagnetik Tidak Merespons Medan Magnet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa efek χ ~ 10⁻⁵ sulit terasa oleh tangan namun mudah diukur neraca. Fokus subbab: Koreksi bahwa seluruh materi di alam semesta memiliki respons diamagnetik atau paramagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>hanya karena besi/nikel tertarik sangat kuat (χ ~ 10³–10⁵), banyak orang mengira kayu, air, kaca, dan tembaga tidak magnetik sama sekali.</li>
    <li>kenyataannya semua materi mengalami gaya pada gradien medan magnet sesuai tanda dan besar nilai χ masing-masing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan orde χ: dia (~−10⁻⁵), para (~+10⁻⁴), fero (~+10³ hingga +10⁵).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya magnet berbanding lurus dengan χ × B × (dB/dz).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air menolak medan ~10⁹ kali lebih lemah daripada daya tarik besi biasa, tetapi pada gradien 1.400 T²/m gaya tolak tersebut tetap tepat menyamai berat gravitasi air itu sendiri. Latihan: Jika suatu bahan ber-χ = 1,0 × 10⁻⁴ dan besi ber-χ = 1,0 × 10³ berada di gradien medan yang sama, berapa rasio gayanya? (Kunci: 10⁷ kali lebih kecil pada paramagnet). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada magnet rumah tangga biasa (gradien kecil), gaya pada air tidak terasa oleh tangan manusia.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mempertegas klasifikasi dasar Bab 1C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'non-magnetik' padahal maksud fisisnya ialah 'non-feromagnetik'.</p>
  </details>

  <details>
  <summary><h3>B. Miskonsepsi: Diamagnetisme Hanya Terjadi pada Bahan Tanpa Elektron Tak Berpasangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa χ_dia sering tertutup oleh χ_para yang jauh lebih besar. Fokus subbab: Penegasan bahwa respons diamagnetik Larmor hadir di SEMUA atom, termasuk bahan paramagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>semua elektron orbital (berpasangan maupun tidak) mengalami presesi Larmor saat medan B diterapkan.</li>
    <li>jadi setiap bahan paramagnetik sesungguhnya tetap memiliki kontribusi negatif χ_dia, hanya saja nilainya tertutupi oleh sinyal positif χ_para (kecuali pada suhu sangat tinggi atau sampel ber-massa molar besar).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_total = χ_dia + χ_para.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila χ_para = C/T kecil (misal atom bebas ber-momen rendah), tanda total dapat berbalik negatif di atas suhu tertentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada logam tembaga, kontribusi elektron konduksi Pauli (+1,0×10⁻⁵) justru lebih kecil dari diamagnetisme inti Cu⁺ (−2,0×10⁻⁵) sehingga tembaga tampil diamagnetik bersih (−1,0×10⁻⁵). Latihan: Jika χ_dia = −1,5 × 10⁻⁵ dan C = 3,0 × 10⁻³ K, di atas suhu T berapa bahan tersebut akan tampak diamagnetik bersih? (Kunci: T lebih dari 200 K). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Dalam perhitungan akurat sifat paramagnetik, koreksi χ_dia Pascal tetap selalu ditambahkan.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan Bab 2D dan Bab 3E dengan ketelitian analisis data.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus koreksi diamagnetik pada ion paramagnetik karena menganggapnya tidak ada.</p>
  </details>

  <details>
  <summary><h3>C. Miskonsepsi: Hukum Curie Berlaku pada Semua Suhu dan Semua Medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan secara spesifik rentang validitas pendekatan linier χ = C/T. Fokus subbab: Dua batas kegagalan hukum Curie: batas medan tinggi/suhu rendah (saturasi) dan interaksi antar dipol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>hukum Curie χ = C/T hanya merupakan pendekatan linier untuk sistem tak berinteraksi pada syarat mB ≪ k_B T (biasanya T lebih dari 10 K untuk B ~ 1 T).</li>
    <li>di suhu sangat rendah atau medan tinggi muncul saturasi Brillouin dan deviasi interaksi θ_CW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat linier: y = g_J μ_B J B / (k_B T) ≪ 1 dan T ≫ |θ_CW|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika y lebih dari 0,3, deviasi linier sudah mencapai beberapa persen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ion Gd³⁺ (g_J J = 7) pada B = 5 T dan T = 10 K, parameter y = 7 × 0,6717 × 5 / 10 ≈ 2,35 (sudah jauh di zona melengkung Brillouin, bukan zona linier Curie!). Latihan: Berapa suhu minimum T agar y kurang dari 0,2 untuk ion Gd³⁺ (g_J J = 7) di dalam medan B = 2,0 T? (Kunci: T lebih dari 47,0 K). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Dalam eksperimen, grafik χ(T) wajib diukur pada medan kecil (B ≤ 0,1 T) saat mencari nilai C di suhu rendah.</p>

  <h4>Kaitan antarbab</h4>
  <p>Melengkapi batas kevalidan Bab 5B dan Bab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur magnetisasi garam pada 2 K dan 5 T lalu langsung membagi M/H sebagai nilai χ Curie.</p>
  </details>

  <details>
  <summary><h3>D. Miskonsepsi: Suseptibilitas Logam Alkali Berubah Seperti 1/T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku elektron terlokalisasi (Curie) dari elektron terdelokalisasi (Pauli). Fokus subbab: Mengingat bahwa prinsip larangan Pauli mengunci mayoritas elektron di dalam bola Fermi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>banyak mahasiswa baru mengira karena atom Na memiliki 1 elektron valensi tak berpasangan, logam Na padat pasti paramagnetik kuat mengikuti hukum Curie.</li>
    <li>nyatanya elektron valensi membentuk pita konduksi terdelokalisasi yang tunduk pada statistik Fermi–Dirac sehingga hanya ~T/T_F elektron aktif dan χ bebas suhu!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uap atom Na (Curie 1/T) vs Logam Na padat (Pauli bebas suhu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbedaan orde besar pada 300 K: ~T_F / T ≈ 125× lebih kecil pada logam padat!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 300 K, jika logam Na berperilaku seperti uap atom Na berkerapatan sama (2,65×10²⁸ m⁻³), suseptibilitasnya akan menjadi ~1,0 × 10⁻³, padahal nilai terukurnya hanya ~+8 × 10⁻⁶! Latihan: Mengapa uap natrium encer tetap mengikuti hukum Curie sedangkan logam natrium mengikuti Pauli? (Kunci: pada uap, elektron terlokalisasi di tiap atom tanpa pita Fermi bersama). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Saat atom logam terpisah cukup jauh (transisi Mott), perilaku berubah kembali dari Pauli ke Curie.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mempertegas kontras fundamental Bab 6 vs Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan pengisian orbital atom bebas dengan gas elektron bebas logam.</p>
  </details>

  <details>
  <summary><h3>E. Miskonsepsi: Efek Levitasi Diamagnetik adalah Superkonduktivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan besar gaya tolak dan kestabilan kedua fenomena. Fokus subbab: Membedakan diamagnetisme normal (χ ≈ −10⁻⁴) dari efek Meissner superkonduktor (χ = −1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>grafit pirolitik dan air dapat melayang di medan magnet tinggi karena diamagnetisme normal (χ ≈ −10⁻⁵ hingga −4×10⁻⁴).</li>
    <li>superkonduktor di bawah T_c menolak seluruh fluks magnetik dari volumenya (efek Meissner, χ = −1) sehingga ribuan kali lebih kuat dan dikunci fluks (flux pinning) — dibahas lengkap di Buku 34.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_dia ≈ −10⁻⁵ hingga −4×10⁻⁴ vs χ_SC = −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kekuatan tolak: 1 / (4×10⁻⁴) = 2.500× lebih kuat pada superkonduktor ideal!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah keping grafit pirolitik membutuhkan magnet neodymium sangat dekat dan gradien tajam untuk melayang tipis ~1 mm; sebaliknya superkonduktor YBCO berpendingin nitrogen cair dapat melayang tinggi di atas magnet lemah dan tetap terkunci terbalik. Latihan: Berapa rasio |χ_Meissner| (1,0) terhadap |χ_air| (9,04 × 10⁻⁶)? (Kunci: ≈ 1,11 × 10⁵ kali lebih kuat!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Tidak ada aliran arus permanen makroskopis tanpa hambatan pada diamagnetisme atomik biasa.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjaga batas tegas antara Buku 31 (diamagnetisme atomik) dan Buku 34 (superkonduktor).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut grafit pirolitik sebagai superkonduktor suhu ruang karena mampu melayang di atas magnet.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Audit Satuan SI vs CGS-emu dan Konstanta Magnetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjadi panduan cepat anti-error konversi faktor 4π, cm³/mol, dan emu yang sangat sering menjebak dalam literatur magnetisme.</p>

  <details>
  <summary><h3>A. Tabel Konversi Wajib SI ↔ CGS-emu (B, H, M, χ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi data eksperimen dari makalah lama (CGS) ke standar buku ini (SI). Fokus subbab: Konversi presisi tesla/gauss, A/m/oersted, dan suseptibilitas volumetrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam magnetisme, banyak jurnal masih mencampur satuan CGS-emu.</li>
    <li>kunci bebas salah: 1 T = 10⁴ G.</li>
    <li>1 A/m = 4π × 10⁻³ Oe.</li>
    <li>1 A/m (M) = 10⁻³ emu/cm³.</li>
    <li>χ_SI = 4π χ_CGS (volumetrik tanpa satuan!).</li>
    <li>χ_mol,SI [m³/mol] = 4π × 10⁻⁶ χ_mol,CGS [cm³/mol].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_SI = 4π χ_CGS; χ_mol,SI = 4π × 10⁻⁶ χ_mol,emu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat C_mol: p_eff = 2,828 √(C_mol,emu) = 797,8 √(C_mol,SI).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah jurnal melaporkan χ_mol,emu = 1,0 × 10⁻³ cm³/mol, konversi SI ialah χ_mol,SI = 4π × 10⁻⁶ × 10⁻³ = 1,257 × 10⁻⁸ m³/mol. Cek rumus p_eff pada 300 K (C_emu = 0,300): 2,828√0,3 = 1,55 μ_B; versi SI (C_SI = 3,77×10⁻⁶): 797,8√(3,77×10⁻⁶) = 1,55 μ_B (identik!). Latihan: Konversikan medan magnet H = 1.000 Oe ke satuan SI (A/m). (Kunci: ≈ 7,96 × 10⁴ A/m). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Faktor 4π kerap hilang saat menyalin angka χ dari buku teks kimia anorganik lama.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjamin konsistensi angka di seluruh Buku 31, 32, dan 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus p_eff = 2,828 √(χ_mol T) langsung pada data bersatuan SI m³/mol.</p>
  </details>

  <details>
  <summary><h3>B. Konversi Satuan Energi Zeeman (J, eV, cm⁻¹, K, GHz)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi celah pemisahan Δ_CF dan pemisahan Zeeman antar kelima satuan. Fokus subbab: Lima satuan energi yang sering berdampingan pada makalah EPR dan medan kristal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 eV ≈ 1,602×10⁻¹⁹ J ≈ 8.065,5 cm⁻¹ ≈ 11.604,5 K ≈ 2,418×10⁵ GHz.</li>
    <li>sedangkan untuk momen spin elektron (g ≈ 2), 1 T ≈ 0,6717 K/μ_B → ΔE(2μ_B B) ≈ 1,343 K ≈ 28,0 GHz ≈ 0,934 cm⁻¹.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta konversi baku NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu satuan kerja (misal K atau meV) sebelum memasukkan ke eksponen Boltzmann exp(−ΔE / k_B T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemisahan medan kristal oktahedral Δ_oct = 15.000 cm⁻¹ setara energi 15.000 / 8.065,5 ≈ 1,86 eV (≈ 21.600 K — jauh di atas k_B T suhu ruang!). Latihan: Konversikan pemisahan medan nol D = 10 cm⁻¹ ke satuan kelvin dan meV. (Kunci: ≈ 14,4 K ≈ 1,24 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Untuk konversi cepat di laboratorium: 1 cm⁻¹ ≈ 1,439 K ≈ 29,98 GHz.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyelesaikan hambatan pembacaan data lintas bab (Bab 4, 9, dan 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka Δ_oct dalam cm⁻¹ langsung ke dalam rumus exp(−Δ/T) tanpa faktor 1,439.</p>
  </details>

  <details>
  <summary><h3>C. Uji Konsistensi Faktor g dan Bilangan Kuantum J</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi batas nilai g_J yang mungkin secara fisis. Fokus subbab: Daftar cek aljabar agar tidak salah menghitung g_J atau J pada ion d dan f.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>untuk setiap keadaan atom bebas (S, L, J), nilai g_J selalu berada di antara g_L = 1 (murni orbital) dan g_S = 2 (murni spin) kecuali ketika L lebih dari 2S dan J = |L − S| (yang bisa membuat g_J kurang dari 1, seperti Nd³⁺ 8/11 atau Cr³⁺ 2/5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_J = 1 + [J(J+1) + S(S+1) − L(L+1)] / [2J(J+1)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: jika L = 0 → g_J = 2; jika S = 0 → g_J = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ion bebas Fe²⁺ (3d⁶, ⁵D₄: S=2, L=2, J=4), S(S+1)=6, L(L+1)=6 sehingga keduanya saling meniadakan dan g_J = 1 + 20/40 = 1,50 tepat! Latihan: Verifikasi nilai g_J untuk ion Eu³⁺ (⁷F₁: S = 3, L = 3, J = 1). (Kunci: 1 + [2 + 12 − 12]/4 = 1,50). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada J = 0 (seperti ⁷F₀), g_J tidak terdefinisi karena pembagi 2J(J+1) bernilai nol.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjaga akurasi tabel perhitungan Bab 4 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai g_J selalu tidak boleh di bawah 1,0.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan Orde Besaran Suseptibilitas (Uji Kewajaran Data)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil hitung terhadap rentang fisik wajar masing-masing kelas. Fokus subbab: Filter cepat mendeteksi salah pangkat 10³ atau 10⁶ saat mengolah output simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>rentang normal volumetrik SI pada 300 K: gas mulia (−10⁻⁹), air/organik (−10⁻⁵), logam alkali/Pauli (+10⁻⁵), garam paramagnetik Curie (+10⁻⁴ hingga +10⁻³).</li>
    <li>hasil χ_dia = −50 atau χ_para = +0,5 pada 300 K hampir pasti salah konversi satuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas fisik diamagnetisme ideal (superkonduktor): χ = −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap hasil χ volumetrik kurang dari −1 secara termodinamika mustahil untuk bahan isotropik seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah perhitungan diamagnetisme Langevin memberi χ_dia = −1,2 × 10⁻³, langsung periksa apakah Anda lupa faktor satuan meter pada ⟨r²⟩ (~10⁻²⁰ m², bukan Å²!). Latihan: Jika suatu bahan dilaporkan memiliki χ_dia = −2,5 pada suhu ruang tanpa pendinginan superkonduktor, indikasi kesalahan apa yang paling mungkin? (Kunci: salah faktor satuan, karena batas ekstrem diamagnetisme sempurna adalah −1). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pada bahan feromagnetik (Buku 32), nilai χ bisa melampaui 10³–10⁵ karena tatanan kolektif.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjadi kebiasaan kendali mutu numerik bagi setiap pembaca.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima angka mentah kalkulator tanpa memeriksa kelayakan orde besarannya.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Konstanta Rujukan Utama NIST CODATA 2022</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin keseragaman digit pembulatan di seluruh buku. Fokus subbab: Kumpulan satu halaman konstanta magnetik eksak dan presisi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>μ_B = 9,274 010 0657 × 10⁻²⁴ J/T.</li>
    <li>μ₀ = 4π × 10⁻⁷ N/A².</li>
    <li>k_B = 1,380 649 × 10⁻²³ J/K.</li>
    <li>h = 6,626 070 15 × 10⁻³⁴ J·s.</li>
    <li>e = 1,602 176 634 × 10⁻¹⁹ C.</li>
    <li>N_A = 6,022 140 76 × 10²³ mol⁻¹.</li>
    <li>g_e = 2,002 319 304.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumber tunggal: NIST CODATA 2022 (SP 961, Mei 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Produk praktis: μ_B / k_B = 0,671 714 K/T; μ₀ N_A μ_B² / (3 k_B) = 1,571 × 10⁻⁶ m³·K/mol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memverifikasi faktor 1,571 × 10⁻⁶ = (4π×10⁻⁷ × 6,022×10²³ × (9,274×10⁻²⁴)²) / (3 × 1,381×10⁻²³) ≈ 1,571 × 10⁻⁶ m³·K/mol. Latihan: Hitung nilai numerik μ_B / h dalam satuan GHz/T. (Kunci: 9,274×10⁻²⁴ / 6,626×10⁻³⁴ ≈ 13,996 GHz/T). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Untuk hitungan fisika zat padat standar, pembulatan 3–4 angka penting sudah sangat memadai.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menjaga presisi lintas seluruh bab Buku 31 hingga Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai μ_B = 9,27 × 10⁻²¹ (satuan erg/G CGS) di dalam persamaan SI.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Pemecahan Masalah Berjenjang dan Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan lima soal integratif lintas bab untuk menguji penguasaan analitis dan numerik secara utuh.</p>

  <details>
  <summary><h3>A. Soal Integratif 1: Koreksi Langevin dan Kurva Curie pada Garam Fe³⁺</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan hukum Curie kuantum dengan koreksi diamagnetik Pascal. Fokus subbab: Menghitung χ_mol,total pada 300 K dan 50 K beserta fraksi koreksi diamagnetiknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>garam Fe³⁺ (3d⁵ spin-tinggi, n = 5, p_eff = 5,92 μ_B) memiliki koreksi diamagnetik χ_dia = −3,0 × 10⁻⁹ m³/mol.</li>
    <li>hitung χ_mol,para dan χ_mol,total pada T = 300 K dan T = 50 K.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_mol = 1,571 × 10⁻⁶ × 35 ≈ 5,50 × 10⁻⁵ m³·K/mol; χ_total = C_mol/T + χ_dia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan persentase kesalahan jika koreksi diamagnetik diabaikan pada kedua suhu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 300 K: χ_para = 1,833 × 10⁻⁷ m³/mol; χ_tot = 1,803 × 10⁻⁷ (koreksi ~1,6%). Pada 50 K: χ_para = 1,100 × 10⁻⁶ m³/mol; χ_tot = 1,097 × 10⁻⁶ (koreksi tinggal ~0,27%). Latihan: Ulangi hitungan pada T = 1.000 K (jika stabil) dan cari persen pengaruh χ_dia terhadap χ_para. (Kunci: χ_para = 5,50 × 10⁻⁸; koreksi ≈ 5,5%). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pengabaian koreksi diamagnetik paling merusak data pada suhu tinggi saat χ_para mengecil.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengintegrasikan Bab 2D, 4D, dan 6C dalam satu hitungan penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan |χ_dia| positif ke χ_para alih-alih mengurangkannya.</p>
  </details>

  <details>
  <summary><h3>B. Soal Integratif 2: Penurunan Aturan Hund hingga C_mol Tanah Jarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kelancaran rantai perhitungan lengkap dari konfigurasi elektron ke suseptibilitas. Fokus subbab: Menyusun S, L, J, g_J, p_eff, dan C_mol lengkap untuk ion Ho³⁺ (4f¹⁰).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ion holmium Ho³⁺ memiliki konfigurasi 4f¹⁰ (lebih dari setengah penuh: 7 spin ↑ dan 3 spin ↓).</li>
    <li>tentukan S, L, J, g_J, p_eff, dan C_mol dalam satuan SI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kulit lebih dari setengah penuh → J = L + S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>m_l tersedia: (+3, +2, +1, 0, −1, −2, −3); 3 elektron ekstra menempati +3, +2, +1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S = (7−3)/2 = 2; L = 3+2+1 = 6 (I); J = 6+2 = 8 (⁵I₈). g_J = 1 + [72 + 6 − 42]/144 = 1 + 36/144 = 1,25 tepat! p_eff = 1,25 × √72 ≈ 10,61 μ_B; C_mol = 1,571×10⁻⁶ × 112,5 ≈ 1,77 × 10⁻⁴ m³·K/mol. Latihan: Kerjakan langkah identik untuk ion Er³⁺ (4f¹¹, S = 3/2, L = 6, J = 15/2). (Kunci: g_J = 6/5 = 1,20; p_eff ≈ 9,58 μ_B; C_mol ≈ 1,44 × 10⁻⁴ m³·K/mol). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Ion Ho³⁺ dan Dy³⁺ memiliki momen atomik efektif terbesar di antara semua unsur stabil tabel periodik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Mengintegrasikan Bab 4A–C dengan Bab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menjumlahkan kembali S + L (malah memakai |L − S|) pada ion 4f¹⁰ yang lebih dari setengah penuh.</p>
  </details>

  <details>
  <summary><h3>C. Soal Integratif 3: Perbandingan Demagnetisasi Adiabatik Ideal vs Real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa interaksi internal membatasi suhu minimum kriostat magnetik. Fokus subbab: Menghitung suhu akhir pendinginan ADR dengan memperhitungkan medan lokal dipol B_loc.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>garam paramagnetik dimulai pada T_i = 1,5 K dan B_i = 4,0 T lalu medan diturunkan adiabatik ke B_f = 0.</li>
    <li>jika medan lokal dipol efektif B_loc = 0,04 T, hitung suhu akhir T_f dan bandingkan dengan kasus ideal B_loc = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_f = T_i × √(B_f² + B_loc²) / B_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk B_f = 0: T_f = T_i × (B_loc / B_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B_f = 0, rumus memberi T_f = 1,5 × (0,04 / 4,0) = 0,015 K (15 mK), bukan 0 K! Latihan: Jika digunakan garam encer CMN dengan B_loc lebih kecil yaitu 0,004 T pada T_i = 1,2 K dan B_i = 3,0 T, berapa suhu akhir teoretisnya? (Kunci: 1,6 mK). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Hanya valid di atas suhu transisi tatanan magnetik internal garam tersebut.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menghubungkan Bab 5D, Bab 7A, dan Hukum Ketiga Termodinamika Bab 12E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan medan lokal internal B_loc saat memprediksi batas suhu akhir ADR.</p>
  </details>

  <details>
  <summary><h3>D. Soal Integratif 4: Analisis Resonansi EPR dan Faktor g Kristal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan data spektrometer langsung ke parameter medan kristal. Fokus subbab: Menghitung λ/Δ dari posisi resonansi EPR X-band kompleks ion d⁹.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>kompleks Cu²⁺ (3d⁹, λ = −830 cm⁻¹) diukur pada spektrometer EPR ν = 9,40 GHz dan menampilkan puncak pada B_∥ = 0,295 T dan B_⊥ = 0,328 T.</li>
    <li>hitung g_∥, g_⊥, dan taksir celah energi Δ dengan rumus g_∥ ≈ 2(1 − 4λ/Δ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g = 0,0714 × ν[GHz] / B_res[T].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan Δ = −8λ / (g_∥ − 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: g_∥ = 0,0714 × 9,40 / 0,295 ≈ 2,275; g_⊥ = 0,0714 × 9,40 / 0,328 ≈ 2,046. Dari g_∥: Δ = −8×(−830) / 0,275 ≈ 24.145 cm⁻¹ (≈ 3,0 eV, masuk akal!). Latihan: Bila sebuah ion Cr³⁺ (λ = +90 cm⁻¹) menunjukkan g = 1,978, berapa taksiran celah Δ = −8λ / (g − 2)? (Kunci: ≈ 32.700 cm⁻¹ — lebih besar? cek tanda: g−2 = −0,022 → +720/0,022 ≈ 32.700 cm⁻¹ atau 16.360 cm⁻¹ jika α=2). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Nilai koefisien α bergantung pada orbital eksitasi spesifik (α = 4 untuk d_x²−y² → d_xy, α = 1 untuk d_xz/d_yz).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyatukan teori perturbasi Bab 9D dengan instrumen EPR Bab 13D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda λ positif untuk ion Cu²⁺ (d⁹ lebih dari setengah penuh).</p>
  </details>

  <details>
  <summary><h3>E. Soal Integratif 5: Menghitung χ_total Logam Alkali (Pauli + Landau + Inti)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketelitian penggabungan ketiga kontribusi elektron dan ion inti. Fokus subbab: Membandingkan χ_Pauli, χ_Landau, dan χ_core untuk memprediksi sifat akhir logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah logam monovalent memiliki n = 4,7 × 10²⁸ m⁻³, E_F = 5,5 eV (8,81 × 10⁻¹⁹ J), massa efektif m* = m_e, dan kontribusi diamagnetik ion inti χ_core = −1,2 × 10⁻⁵.</li>
    <li>hitung χ_Pauli, χ_Landau, dan χ_total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_Pauli = 3 μ₀ n μ_B² / (2 E_F); χ_Landau = −(1/3) χ_Pauli; χ_tot = (2/3)χ_Pauli + χ_core.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda hasil akhir untuk menentukan apakah logam bersifat para- atau diamagnetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: χ_Pauli = (3 × 4π×10⁻⁷ × 4,7×10²⁸ × 8,60×10⁻⁴⁷) / (2 × 8,81×10⁻¹⁹) ≈ +8,65 × 10⁻⁶; χ_Landau ≈ −2,88 × 10⁻⁶; bersih konduksi = +5,77 × 10⁻⁶. Maka χ_tot = +5,77×10⁻⁶ − 1,20×10⁻⁵ = −6,23 × 10⁻⁶ (diamagnetik lemah!). Latihan: Jika χ_core hanya −2,0 × 10⁻⁶ pada logam lain dengan χ_Pauli = +9,0 × 10⁻⁶ (m* = m_e), berapa χ_tot? (Kunci: +6,0×10⁻⁶ − 2,0×10⁻⁶ = +4,0 × 10⁻⁶, paramagnetik). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Koreksi interaksi elektron-elektron (Stoner) belum dimasukkan dalam rumus gas bebas ini.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menutup seluruh rangkaian latihan dengan sintesis magnetisme logam Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan χ_Pauli penuh dengan χ_core tanpa mengurangi diamagnetisme Landau −(1/3)χ_Pauli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Rangkuman Akhir dan Transisi menuju Feromagnetisme (Buku 32)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum inti diamagnetisme dan paramagnetisme serta menyiapkan jembatan mulus menuju tatanan feromagnetik.</p>

  <details>
  <summary><h3>A. Peta Konsep Terpadu Dia- dan Paramagnetisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan kelima mekanisme berdasarkan tanda χ dan ketergantungan suhunya. Fokus subbab: Ringkasan satu pandangan atas 5 mekanisme: Larmor, Van Vleck, Curie–Brillouin, Pauli, dan Landau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dua mekanisme negatif bebas suhu: Larmor (atom/ion tertutup) dan Landau (orbit elektron bebas logam).</li>
    <li>dua mekanisme positif bebas suhu: Van Vleck (pencampuran eksitasi) dan Pauli (spin dekat E_F).</li>
    <li>satu mekanisme positif ∝ 1/T: Curie–Langevin/Brillouin (momen permanen terlokalisasi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima suku utama suseptibilitas magnetik linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap eksperimen χ(T) adalah superposisi kelima suku ini sesuai struktur elektronik material.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu isolator oksida transisi menunjukkan χ positif naik tajam saat didinginkan menuju 4 K, mekanisme dominannya adalah Curie–Brillouin dengan koreksi latar belakang Larmor kecil. Latihan: Sebutkan 2 mekanisme paramagnetik yang hampir tidak bergantung pada suhu T. (Kunci: paramagnetisme Pauli dan paramagnetisme Van Vleck). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Bila interaksi pertukaran antar spin menjadi dominan, sistem keluar dari lingkup Buku 31 menuju Buku 32–33.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menyimpulkan benang merah konseptual dari Bab 1 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal daftar bahan tanpa menghubungkannya dengan mekanisme kuantum dan ketergantungan suhunya.</p>
  </details>

  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Pembaca Sebelum Membaca Buku 32</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penguasaan notasi SI, momen efektif, Curie–Weiss, dan faktor Stoner. Fokus subbab: Tujuh pertanyaan verifikasi mandiri atas konsep prasyarat feromagnetisme.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>menguasai B = μ₀(H + M).</li>
    <li>mengonversi CGS-emu ke SI.</li>
    <li>menghitung p_eff untuk ion 3d (spin-only) dan 4f (aturan Hund).</li>
    <li>membaca kemiringan dan intersep θ_CW pada grafik 1/χ vs T.</li>
    <li>memahami mengapa energi dipol–dipol kurang dari 1 K gagal menjelaskan feromagnetisme.</li>
    <li>memahami arti kriteria Stoner U g(E_F) → 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan prasyarat Buku 32 (7/7 butir).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masing-masing butir wajib dapat dikerjakan dengan satu contoh hitungan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian butir 6: logam paladium memiliki U g(E_F) ≈ 0,90 sehingga χ_Pauli diperkuat 10× lipat dan tepat berada di ambang feromagnetisme. Latihan: Uji mandiri: bila plot 1/χ vs T memotong sumbu T pada nilai positif θ_CW = +1.043 K (misal besi), apa implikasi interaksinya? (Kunci: interaksi feromagnetik sangat kuat antar spin). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Persyaratan utama untuk Buku 32 adalah kesadaran bahwa interaksi pertukaran berasal dari energi elektrostatis Pauli, bukan gaya dipol magnetik.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menutup proses belajar Buku 31 dengan tolok ukur objektif.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempelajari domain magnetik dan histeresis tanpa menguasai hukum Curie–Weiss.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Medan Molekuler Weiss Lebih Besar Ribuan Kali dari Medan Dipol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung medan molekuler efektif B_mol ≈ k_B T_C / μ_B pada besi (T_C ≈ 1.043 K). Fokus subbab: Pengantar singkat menuju interaksi pertukaran kuantum (exchange interaction) di Buku 32.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada suhu Curie besi T_C = 1.043 K, energi acak termal k_B T_C ≈ 0,09 eV.</li>
    <li>untuk melawannya diperlukan medan magnet internal efektif B_mol ≈ k_B T_C / μ_B ≈ 1.550 T! Angka fantastis ini ribuan kali melampaui medan dipol magnetik (~0,1 T) dan membuktikan asal feromagnetisme adalah interaksi pertukaran kuantum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_mol ≈ k_B T_C / μ_B (orde 10³ T pada feromagnet suhu ruang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan B_dipol = μ₀ μ_B / (4π r³) ≈ 0,034 T pada r = 0,3 nm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio medan molekuler besi (~1.550 T) terhadap medan dipol klasik (~0,034 T) adalah sekitar 45.000 kali lebih kuat! Latihan: Taksir medan molekuler efektif B_mol = k_B T_C / μ_B untuk kobalt (T_C ≈ 1.394 K). (Kunci: 1.394 / 0,6717 ≈ 2.075 T). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Pembahasan formal integral pertukaran Heisenberg J_ex S₁·S₂ dan kriteria Stoner disajikan lengkap pada Buku 32.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menciptakan rasa ingin tahu langsung yang menghubungkan akhir Buku 31 ke awal Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjelaskan medan internal besi 1.500 T sebagai hasil tumpukan garis medan magnet dipol atomik.</p>
  </details>

  <details>
  <summary><h3>D. Peran Bahan Dia- dan Paramagnetik dalam Ekosistem Teknologi Modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat aplikasi utama Buku 31 beserta mekanisme fisik dasarnya. Fokus subbab: Peta pemanfaatan praktis di luar magnet permanen: MRI, ADR, sensor O₂, dan levitasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>kompleks Gd³⁺ (paramagnetisme isotropik S = 7/2) sebagai agen kontras MRI.</li>
    <li>garam CMN/GGG (demagnetisasi adiabatik) untuk pendinginan milikelvin.</li>
    <li>sensor oksigen industri (paramagnetisme triplet O₂).</li>
    <li>levitasi diamagnetik grafit/bismut dan pemetaan permukaan Fermi via de Haas–van Alphen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat klaster aplikasi teknologi non-feromagnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masing-masing memanfaatkan properti spesifik yang telah diturunkan secara kuantitatif di bab sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keberadaan agen kontras Gd³⁺ meningkatkan ketajaman pemindaian tumor MRI berkat nilai p_eff² = 63 yang sangat besar dibanding ion biologis lain. Latihan: Pasangkan sensor gas O₂ industri dengan sifat kuantum yang mendasarinya. (Kunci: dua elektron tak berpasangan paralel pada orbital π* menghasilkan keadaan dasar triplet paramagnetik S = 1). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Tidak mencakup perangkat spintronika atau rekaman magnetik (dibahas pada Buku 32, 33, dan 36).</p>

  <h4>Kaitan antarbab</h4>
  <p>Menguatkan relevansi terapan seluruh teori Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya bahan feromagnetik saja yang memiliki nilai ekonomi dan industri.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Rujukan Utama dan Standar Pembacaan Data Magnetisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca dapat melacak verifikasi setiap rumus dan konstanta ke sumber primer. Fokus subbab: Ringkasan empat buku dan dokumen rujukan standar Buku 31.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>teori mikroskopis, aturan Hund, dan model kuantum merujuk S. Blundell (2001) Magnetism in Condensed Matter dan C. Kittel (2004) Introduction to Solid State Physics edisi ke-8.</li>
    <li>data material, satuan SI/CGS, dan instrumen eksperimen merujuk J. M. D. Coey (2026) Magnetism and Magnetic Materials.</li>
    <li>seluruh konstanta fundamental merujuk NIST CODATA 2022 (SP 961, Mei 2024).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blundell (2001), Kittel (2004), Coey (2026), NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah tabel suseptibilitas sumber lain menggunakan SI (m³/mol) atau CGS-emu (cm³/mol).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai magneton Bohr eksak berbasis definisi SI baru terdapat pada NIST CODATA 2022 yaitu 9,274 010 0657 × 10⁻²⁴ J/T. Latihan: Langkah pertama apa yang wajib dilakukan ketika menemukan nilai suseptibilitas tertulis 'cm³/mol' pada makalah kimia lama? (Kunci: kalikan dengan 4π × 10⁻⁶ untuk mengubahnya ke m³/mol SI). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Syarat batas &amp; asumsi</h4>
  <p>Edisi buku teks baru tetap konsisten dengan nilai fundamental SI 2019/CODATA 2022.</p>

  <h4>Kaitan antarbab</h4>
  <p>Menutup Buku 31 secara tuntas dan akademik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai χ dari berbagai sumber jurnal tanpa menyamakan konvensi SI vs CGS.</p>
  </details>

</details>

