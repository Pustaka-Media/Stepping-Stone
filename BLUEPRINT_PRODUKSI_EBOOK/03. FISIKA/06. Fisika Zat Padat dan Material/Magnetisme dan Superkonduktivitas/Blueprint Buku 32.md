<h1>Feromagnetisme dan Domain Magnetik: Weiss dan Stoner</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Membahas feromagnetisme sejajar spontan dan suhu Curie T<sub>C</sub>, model medan molekuler Weiss, teori transisi fase Landau dan plot Arrott, interaksi pertukaran kuantum (Heisenberg, Bethe–Slater, superexchange, RKKY), model pita Stoner dan kurva Slater–Pauling, gelombang spin (magnon) dan hukum Bloch T<sup>3/2</sup>, anisotropi magnetokristalin/bentuk/permukaan serta magnetostriksi, domain magnetik dan dinding Bloch/Néel, loop histeresis M–H vs B–H, rugi arus eddy, koersivitas H<sub>c</sub> dan (BH)<sub>max</sub>, magnet lunak vs keras, persamaan dinamika LLG, serta metode karakterisasi (MOKE, FMR, MFM, Lorentz TEM, hysteresisgraph). <strong>Tidak</strong> membahas superkonduktor (dibahas pada Buku 34).</p>

<p><strong>Rujukan Primer Utama:</strong> J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press (<a href="https://www.cambridge.org/core/books/magnetism-and-magnetic-materials/AD48BA551DAB58073C508F2613DB88C2">cambridge.org</a>); S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press (<a href="https://global.oup.com/academic/product/magnetism-in-condensed-matter-9780198505914">oup.com</a>); C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley (<a href="https://www.wiley.com/en-us/shop/general-physics/introduction-to-solid-state-physics-8th-edition-p-9780471415268">wiley.com</a>); NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">physics.nist.gov PDF</a>).</p>

<details>
<summary><h2>Bab 1: Ciri Utama Feromagnetisme dan Batas Cakupan Buku 32</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan tatanan spin sejajar spontan, suhu Curie T_C, dan batas cakupan (tanpa membahas superkonduktor yang ada di Buku 34).</p>

  <details>
  <summary><h3>A. Magnetisasi Spontan dan Transisi Fase Suhu Curie T_C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rezim feromagnetik (T kurang dari T_C) dari paramagnetik (T lebih dari T_C). Fokus subbab: Munculnya magnetisasi permanen M_s tanpa medan magnet luar di bawah suhu kritis T_C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>feromagnetisme ditandai oleh kesejajaran spontan momen magnetik atom pada daerah lokal (domain) bahkan saat H = 0.</li>
    <li>di atas suhu Curie T_C, agitasi termal merusak tatanan jangka panjang sehingga bahan berubah menjadi paramagnetik Curie–Weiss.</li>
    <li>besi memiliki T_C ≈ 1.043 K, kobalt 1.394 K, dan nikel 627 K.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_C (suhu Curie, K), M_s(T) (magnetisasi spontan, A/m), M_0 = M_s(0 K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu mendekati T_C dari bawah: M_s(T) ∝ (T_C − T)^β dengan eksponen kritis 3D Heisenberg β ≈ 0,365 (teori medan rata-rata memberi β = 0,50).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Besi murni memiliki magnetisasi jenuh suhu ruang μ₀M_s ≈ 2,15 T (M_s ≈ 1,71 × 10⁶ A/m) dan T_C = 1.043 K (770 °C). Latihan: Pada suhu ruang 300 K, berapa rasio suhu tereduksi T / T_C untuk besi (1.043 K) dan nikel (627 K)? (Kunci: Fe ≈ 0,288; Ni ≈ 0,478). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Sampel feromagnetik besar mungkin menunjukkan magnetisasi neto nol bila terpecah menjadi banyak domain acak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan bahan linier Buku 31 ke sistem interaksi kolektif kuat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua magnet permanen kehilangan sifat magnetnya pada 100 °C.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan Fe, Co, Ni, dan Aloi Feromagnetik Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan M_s dan T_C ketiga unsur feromagnetik klasik pada suhu ruang. Fokus subbab: Momen magnetik per atom (μ_B/atom) dan nilai suhu Curie logam transisi 3d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam satuan magneton Bohr per atom pada 0 K: Fe memiliki ≈ 2,22 μ_B, Co ≈ 1,72 μ_B, dan Ni ≈ 0,60 μ_B.</li>
    <li>angka pecahan non-bulat ini menjadi bukti kuat sifat elektron 3d terdelokalisasi (itinerant/band ferromagnetism) yang dijelaskan model Stoner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_B (momen jenuh dalam μ_B per atom), M_s = N × n_B × μ_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerapatan atom Fe bcc (a = 0,2866 nm, 2 atom/sel): N = 2 / (0,2866×10⁻⁹)³ ≈ 8,49 × 10²⁸ m⁻³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Fe pada 0 K: M_0 = 8,49×10²⁸ × 2,22 × 9,274×10⁻²⁴ ≈ 1,75 × 10⁶ A/m (μ₀M_0 ≈ 2,20 T!). Latihan: Hitung M_0 (A/m) untuk nikel fcc (N = 9,14 × 10²⁸ m⁻³, n_B = 0,606 μ_B). (Kunci: ≈ 5,14 × 10⁵ A/m; μ₀M_0 ≈ 0,646 T). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Paduan Fe–Co (Permendur, ~35–50% Co) mencapai magnetisasi jenuh tertinggi di antara bahan lunak (~2,4 T).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan satuan μ_B Buku 31 dengan skala magnetisasi makroskopik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan momen atom besi dalam logam padat bernilai bulat tepat 4 μ_B seperti ion Fe²⁺ bebas.</p>
  </details>

  <details>
  <summary><h3>C. Parameter Orde, Simetri Pecah Spontan, dan Kurva M(T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsep spontaneous symmetry breaking pada Hamiltonian isotropik. Fokus subbab: Transisi orde kedua pada T_C tanpa panas laten, namun kapasitas panas C_p melonjak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hamiltonian pertukaran Heisenberg bersifat simetris rotasi penuh.</li>
    <li>namun di bawah T_C, sistem memilih satu arah magnetisasi spontan tertentu sehingga simetri rotasi pecah secara spontan.</li>
    <li>hal ini melahirkan mode eksitasi berenergi rendah (gelombang spin/magnon).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M(T) (parameter orde vektor), C_m(T) (anomali puncak lambda di T_C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Transisi feromagnetik murni pada H = 0 umumnya berorde kedua: energi bebas dan entropi kontinu, tetapi χ(T) divergen di T_C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dekat T_C, suseptibilitas paramagnetik mengikuti hukum daya χ ∝ (T − T_C)⁻γ dengan eksponen 3D Heisenberg γ ≈ 1,39 (medan rata-rata γ = 1,00). Latihan: Sebutkan perbedaan transisi fase orde pertama vs orde kedua pada perilaku entropi di titik kritis. (Kunci: orde pertama memiliki loncatan entropi/panas laten; orde kedua entropinya kontinu). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Medan magnet luar H ≠ 0 menghapus transisi fase tajam dan menghaluskan kurva M(T) di sekitar T_C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar termodinamika Landau pada Bab 3 dan eksitasi magnon pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemanasan melewati T_C langsung melelehkan besi (padahal hanya menghancurkan tatanan spin magnetik).</p>
  </details>

  <details>
  <summary><h3>D. Batas Cakupan terhadap Antiferomagnetisme dan Superkonduktor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas akhir pembahasan Buku 32. Fokus subbab: Pemisahan tegas ruang lingkup Buku 32 vs Buku 33 dan Buku 34.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 32 membahas feromagnetisme sejajar (model Weiss, pertukaran Heisenberg, pita Stoner, anisotropi, domain Bloch/Néel, loop histeresis, H_c, B_r, magnet keras vs lunak).</li>
    <li>tatanan antiparalel/ferrimagnetik dibahas di Buku 33, dan superkonduktor dibahas di Buku 34.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kelas utama: feromagnet (Buku 32), antiferro/ferri (Buku 33), superkonduktor (Buku 34).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Momen neto per sel satuan: M_s ≠ 0 dengan spin paralel (feromagnet) vs spin berlawanan (antiferro/ferri).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnetit (Fe₃O₄) sering disangka feromagnetik murni karena ditarik kuat magnet, padahal sebenarnya ferrimagnetik (dua subkisi antiparalel tak seimbang) yang dikaji khusus di Buku 33. Latihan: Mengapa buku ini memisahkan feromagnetisme dari superkonduktivitas? (Kunci: superkonduktivitas adalah fase kondensasi pasangan Cooper tanpa hambatan listrik dengan efek Meissner χ = −1, bukan tatanan momen spin paralel). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada antarmuka tipis feromagnet/antiferomagnet muncul fenomena exchange bias yang diulas ringkas sebagai transisi di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin struktur kurikulum Fisika Zat Padat dan Material.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap oksida hitam yang menempel pada magnet kulkas sebagai logam feromagnetik.</p>
  </details>

  <details>
  <summary><h3>E. Peta Besaran Kunci Loop Histeresis (M_s, B_r, H_c, BH_max)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca nilai saturasi, remanensi, dan koersivitas dari kurva M–H dan B–H. Fokus subbab: Pengenalan cepat empat indikator rekayasa utama yang membedakan magnet lunak vs keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>magnetisasi jenuh M_s adalah batas atas momen saat semua domain searah.</li>
    <li>remanensi B_r adalah rapat fluks sisa saat H dikembalikan ke nol.</li>
    <li>koersivitas H_c adalah medan balik untuk mengembalikan M atau B ke nol.</li>
    <li>produk energi maksimum (BH)_max mengukur daya simpan energi magnet permanen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_s (A/m), B_r (T), H_c (A/m atau kA/m), (BH)_max (kJ/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas atas teoretis mutlak produk energi magnet ideal: (BH)_max,ideal = μ₀ M_s² / 4 = B_r² / (4 μ₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk magnet Nd₂Fe₁₄B terbaik dengan B_r = 1,40 T, batas atas teoretis (BH)_max = 1,40² / (4 × 4π×10⁻⁷) ≈ 390 kJ/m³ (nilai komersial puncak mencapai ~400–450 kJ/m³ dengan B_r sedikit lebih tinggi!). Latihan: Hitung batas atas teoretis (BH)_max (dalam kJ/m³) untuk magnet ferit keras dengan B_r = 0,40 T. (Kunci: ≈ 31,8 kJ/m³). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada bahan lunak (baja transformator), (BH)_max tidak diincar; justru H_c sekecil mungkin yang diinginkan agar rugi histeresis minimal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan mendalam kurva histeresis dan domain di Bab 8–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan H_c (koersivitas intrinsik M = 0) dengan H_cB (koersivitas induksi B = 0) pada magnet keras.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Teori Medan Molekuler Weiss</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan solusi swakonsisten Weiss M(T), suhu Curie T_C, dan hukum Curie–Weiss di atas T_C.</p>

  <details>
  <summary><h3>A. Hipotesis Medan Molekuler B_mol = λ μ₀ M</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan medan efektif total B_eff = B_ext + λ μ₀ M dan menghitung konstanta Weiss λ. Fokus subbab: Mengganti interaksi kompleks banyak-benda dengan satu medan rata-rata proporsional terhadap M.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pierre Weiss (1907) mengusulkan bahwa tiap spin merasakan medan internal raksasa sebanding dengan magnetisasi rata-rata M di sekitarnya: B_eff = μ₀(H + λ M).</li>
    <li>nilai konstanta Weiss λ tak berdimensi berada di orde 10²–10³ untuk feromagnet suhu ruang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ (konstanta medan molekuler Weiss tanpa satuan), B_mol = μ₀ λ M (T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan ke suhu Curie: T_C = λ C, dengan C konstanta Curie bahan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika besi memiliki T_C = 1.043 K dan μ₀M_0 ≈ 2,15 T dengan B_mol ≈ 1.550 T (taksiran k_B T_C/μ_B), maka konstanta Weiss λ ≈ 1.550 / 2,15 ≈ 720 (jauh di atas faktor demagnetisasi N_d ≤ 1!). Latihan: Hitung konstanta Weiss λ untuk bahan dengan T_C = 627 K dan C = 0,40 K. (Kunci: λ ≈ 1.568). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Model Weiss tidak menjelaskan asal kuantum nilai λ yang sangat besar (dijelaskan oleh Heisenberg di Bab 4).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari hipotesis medan lokal Buku 31 Bab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira λ = 1/3 (faktor Lorentz dipol klasik) sudah cukup untuk menjelaskan nilai T_C besi.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan Swakonsisten dan Solusi Grafis M(T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi munculnya solusi non-nol M_s lebih dari 0 saat T kurang dari T_C. Fokus subbab: Perpotongan kurva m = M/M_0 dengan fungsi Brillouin B_J(y) pada H_ext = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>untuk H = 0, masukkan B_eff = λ μ₀ M ke fungsi Brillouin: m = B_J( [3J/(J+1)] × (T_C/T) × m ).</li>
    <li>solusi m = 0 selalu ada, tetapi ketika kemiringan awal B_J di titik asal melampaui 1 (yakni saat T kurang dari T_C), muncul solusi stabil non-nol ±m_s(T) yang membesar menuju 1 saat T → 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m = M_s(T) / M_0 (magnetisasi tereduksi, 0 ≤ m ≤ 1), t = T / T_C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kasus sederhana spin-½ (J = ½): m = tanh(m / t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada spin-½ dengan T/T_C = 0,50 (t = 0,5), kita mencari m = tanh(2m); uji m = 0,958 → tanh(1,916) = 0,958 (cocok eksak!). Pada suhu setengah T_C, magnetisasi spontan sudah mencapai 95,8% nilai jenuh! Latihan: Uji apakah m = 0,80 adalah solusi dekat untuk m = tanh(m / 0,78). (Kunci: tanh(0,80/0,78) = tanh(1,026) ≈ 0,772, cukup dekat!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Untuk J lebih besar (misal J = 7/2 pada Gd), kurva m(T) turun sedikit lebih curam dibanding J = ½.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa feromagnetisme langsung stabil pada suhu ruang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai M_s turun secara linier dari T = 0 menuju T_C.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Curie–Weiss di Atas T_C dan Nilai T_C Eksperimental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung χ paramagnetik feromagnet di atas suhu Curie. Fokus subbab: Penurunan χ = C / (T − T_C) untuk T lebih dari T_C beserta alasan selisih θ_CW vs T_C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ketika T lebih dari T_C dan medan H kecil, ekspansi linier fungsi Brillouin menghasilkan M = (C/T)(H + λ M).</li>
    <li>menyusun ulang memberi χ = M/H = C / (T − λC) = C / (T − T_C).</li>
    <li>pada eksperimen nyata, fluktuasi jarak pendek membuat θ_CW sedikit lebih tinggi (biasanya 10–30 K) dibanding T_C tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ = C / (T − θ_CW) (satuan tanpa dimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di dekat T_C, 1/χ melengkung cekung ke atas menuju T_C sejati karena efek fluktuasi kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nikel memiliki T_C ≈ 627 K dan suhu Curie–Weiss paramagnetik θ_CW ≈ 650 K (selisih ~23 K akibat fluktuasi spin yang diabaikan teori medan rata-rata). Latihan: Bila suatu bahan feromagnetik memiliki C = 0,50 K dan θ_CW = 650 K, hitung χ pada T = 700 K dan T = 850 K. (Kunci: 700 K → 0,010; 850 K → 0,0025). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Hukum Curie–Weiss hanya valid jauh di atas T_C di mana korelasi antar spin mulai melemah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan uji eksperimen langsung plot 1/χ vs T dari Buku 31 Bab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka prediksi teori medan rata-rata θ_CW tepat sama dengan T_C terukur pada semua kristal.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan Konstanta Weiss λ dengan Parameter Pertukaran J_ex</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung taksiran integral pertukaran J_ex (dalam meV) dari suhu Curie T_C. Fokus subbab: Mengaitkan besaran makroskopik λ dan T_C dengan jumlah tetangga terdekat z dan integral J_ex.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam model Heisenberg dengan z tetangga terdekat berinteraksi pertukaran J_ex, penyamaan medan efektif menghasilkan λ = 2 z J_ex / (N g² μ₀ μ_B²).</li>
    <li>substitusi ke T_C = λ C memberi rumus kunci T_C = [2 z J_ex S(S+1)] / (3 k_B).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z (bilangan koordinasi; 8 untuk bcc, 12 untuk fcc), J_ex (meV), S (bilangan spin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J_ex / k_B = 3 T_C / [2 z S(S+1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk model besi bcc kasar (z = 8, S = 1, T_C = 1.043 K), J_ex / k_B = (3 × 1.043) / (2 × 8 × 2) ≈ 97,8 K → J_ex ≈ 8,4 meV! Latihan: Taksir J_ex (dalam meV) untuk europium oksida EuO (fcc z = 12, S = 7/2, T_C = 69 K). (Kunci: J_ex/k_B = 207 / 378 ≈ 0,55 K → J_ex ≈ 0,047 meV). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Teori medan rata-rata menaksir T_C terlalu tinggi ~20–35% dibanding simulasi Monte Carlo 3D eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter fenomenologis Weiss langsung ke fisika kuantum mikroskopis Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan konvensi faktor 2 pada Hamiltonian Heisenberg (−2 J_ex S_i·S_j vs −J_ex S_i·S_j).</p>
  </details>

  <details>
  <summary><h3>E. Kelebihan dan Keterbatasan Model Medan Rata-Rata Weiss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kegagalan hukum T^(3/2) Bloch dan eksponen kritis pada model Weiss. Fokus subbab: Di mana teori Weiss berhasil gemilang dan di mana ia gagal secara kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>model Weiss berhasil menjelaskan munculnya M_s spontan, bentuk umum kurva M(T), dan hukum Curie–Weiss.</li>
    <li>namun karena mengabaikan korelasi spasial lokal dan gelombang spin (magnon), ia gagal pada suhu rendah (memprediksi peluruhan eksponensial, bukan T^(3/2) Bloch) dan gagal pada eksponen kritis dekat T_C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksponen Weiss: β = 1/2, γ = 1 vs Eksperimen 3D: β ≈ 0,365, γ ≈ 1,39.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selain itu, model Weiss gagal menjelaskan asal momen non-bulat pada logam 3d (Fe 2,22 μ_B, Ni 0,60 μ_B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 0,1 T_C, model Weiss memprediksi penurunan 1 − m ∝ exp(−T_C/T) (sangat kecil), sedangkan eksperimen mengikuti hukum daya Bloch ΔM/M_0 ∝ (T/T_C)^(3/2) yang jauh lebih besar. Latihan: Sebutkan 2 kekurangan utama teori Weiss pada logam transisi 3d. (Kunci: tidak memprediksi momen pecahan μ_B dan mengabaikan eksitasi gelombang spin magnon). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Meski sederhana, model Weiss tetap menjadi titik awal terbaik sebelum analisis Stoner dan Heisenberg penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi teori Landau (Bab 3), Heisenberg (Bab 4), dan Stoner (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan model Weiss untuk menghitung eksponen kritis eksperimental di sekitar T_C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Teori Fenomenologis Landau untuk Transisi Feromagnetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan energi bebas F(M, T) berbasis simetri untuk memetakan perilaku kritis di sekitar T_C.</p>

  <details>
  <summary><h3>A. Ekspansi Energi Bebas Landau dalam Pangkat Genap M</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi koefisien a(T) = a₀(T − T_C) dan b lebih dari 0. Fokus subbab: Syarat simetri inversi waktu memaksa F(M) hanya memuat suku M², M⁴, dan seterusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>karena energi bebas F(M) harus tetap sama saat seluruh spin dibalik (M → −M), hanya pangkat genap yang muncul: F(M, T) = F₀ + a(T) M² + b M⁴ − μ₀ H M.</li>
    <li>dengan b positif untuk menjamin kestabilan, tanda a(T) menentukan fase: a positif (T lebih dari T_C) memiliki satu minimum di M = 0.</li>
    <li>a negatif (T kurang dari T_C) membentuk sumur ganda di ±M_s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a(T) = a₀(T − T_C), a₀ lebih dari 0, b lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat minimum ∂F/∂M = 0 → 2 a₀(T − T_C) M + 4 b M³ = μ₀ H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada H = 0 dan T kurang dari T_C, solusi bukan nol ialah M_s(T) = √[a₀(T_C − T) / (2b)] ∝ (T_C − T)^(1/2)! Latihan: Jika suatu bahan memiliki a₀/(2b) = 1,0 × 10⁹ A²/(m²·K), berapa M_s pada 10 K di bawah T_C? (Kunci: 1,0 × 10⁵ A/m). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Ekspansi Landau hanya akurat di dekat T_C saat nilai M relatif kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi eksponen kritis β = 1/2 dari teori Weiss tanpa memandang detail atomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan suku ganjil M³ pada energi bebas feromagnet isotropik tanpa medan luar.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Eksponen Kritis Landau (β, γ, δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung keempat eksponen kritis medan rata-rata dari F(M, T). Fokus subbab: Ekstraksi sifat singularitas M_s, χ, dan isoterm kritis M(H) pada T = T_C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dari persamaan keadaan 2 a₀(T − T_C) M + 4 b M³ = μ₀ H diperoleh empat eksponen klasik: β = 1/2 (M_s ∝ |t|^β), γ = 1 (χ ∝ |t|⁻γ), δ = 3 (di T = T_C, H ∝ M^δ), dan loncatan kapasitas panas C_m berhingga (α = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (T − T_C) / T_C (suhu tereduksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat identitas skala Rushbrooke: α + 2β + γ = 0 + 2(0,5) + 1 = 2 (terpenuhi eksak!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tepat pada T = T_C, persamaan keadaan menjadi 4 b M³ = μ₀ H sehingga M = (μ₀ H / 4b)^(1/3) (eksponen δ = 3). Latihan: Verifikasi apakah nilai 3D Heisenberg (β = 0,365, γ = 1,386, α = −0,116) memenuhi hukum skala Rushbrooke α + 2β + γ = 2. (Kunci: −0,116 + 0,730 + 1,386 = 2,000, tepat!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada dimensi spasial d lebih dari 4, eksponen Landau menjadi eksak (batas dimensi kritis atas).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka analisis grafik Arrott plot di subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan panas laten di T_C berarti tidak ada loncatan kapasitas panas C_p.</p>
  </details>

  <details>
  <summary><h3>C. Plot Arrott untuk Menentukan T_C Eksperimental secara Presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak T_C dan M_s tanpa bias medan magnet luar H. Fokus subbab: Grafik M² terhadap H/M menghasilkan garis lurus yang melewati titik asal tepat di T = T_C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>mengatur ulang persamaan keadaan Landau memberi M² = [μ₀ / (4b)] (H/M) − [a₀/(2b)](T − T_C).</li>
    <li>ketika data isoterm diplot sebagai M² vs H/M (plot Arrott), garis-garis sejajar muncul: garis yang tepat melewati (0, 0) adalah suhu Curie T_C sejati!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu-x: H/M (tanpa satuan); Sumbu-y: M² (A²/m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T kurang dari T_C, perpotongan sumbu-y positif memberi nilai M_s² secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah isoterm pada T = 625 K memotong sumbu M² pada +4,0 × 10⁹ A²/m², maka M_s = √(4,0×10⁹) ≈ 6,32 × 10⁴ A/m; sedangkan isoterm di 630 K memotong sumbu M² di negatif sehingga 625 kurang dari T_C kurang dari 630 K. Latihan: Jika garis isoterm T = 300 K tepat melalui titik asal (0, 0) pada plot Arrott, apa kesimpulan mengenai T_C bahan tersebut? (Kunci: T_C = 300 K). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Untuk bahan dengan eksponen kritis non-Landau, digunakan modified Arrott plot (M^(1/β) vs (H/M)^(1/γ)).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik laboratorium paling standar untuk menentukan T_C bahan feromagnetik baru.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan T_C hanya dengan mencari titik infleksi kurva M(T) yang diukur di medan besar H = 1 T.</p>
  </details>

  <details>
  <summary><h3>D. Loncatan Kapasitas Panas Magnetik ΔC_p di T_C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar loncatan kapasitas panas ΔC_m dari parameter Landau a₀ dan b. Fokus subbab: Turunan kedua energi bebas −T ∂²F/∂T² di titik kritis transisi orde kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada T lebih dari T_C, M = 0 sehingga F = F₀ dan kontribusi magnetik C_m = 0.</li>
    <li>pada T kurang dari T_C, substitusi M_s² memberi F = F₀ − a₀²(T − T_C)² / (4b).</li>
    <li>menurunkan dua kali menghasilkan loncatan terbatas ΔC_m = a₀² T_C / (2b) tepat saat melewati T_C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔC_m = a₀² T_C / (2b) (J/(m³·K)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk grafik C_m(T) menyerupai gigi gergaji di Landau (atau puncak tajam lambda pada data nyata).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nikel murni, kapasitas panas total melonjak tajam membentuk puncak tajam di sekitar 627 K (suhu Curie) akibat runtuhnya energi pertukaran spin. Latihan: Jika konstanta a₀ digandakan (2×) dengan b dan T_C tetap, berapa kali lebih besar loncatan ΔC_m? (Kunci: 4× lebih besar). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada bahan nyata, fluktuasi spin pendek menyisakan ekor kapasitas panas kecil di atas T_C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan sinyal kalorimetri DSC untuk mendeteksi T_C paduan magnetik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira puncak tajam C_p di T_C disebabkan oleh perubahan struktur kristal (misal bcc → fcc).</p>
  </details>

  <details>
  <summary><h3>E. Transisi Orde Pertama dengan Suku M⁶ (b Negatif)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan potensial sumur ganda (orde kedua) dari sumur tiga (orde pertama). Fokus subbab: Ekstensi Landau untuk menjelaskan magnetokalorik raksasa suhu ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>bila koefisien b bernilai negatif (akibat kopling kuat antara spin dan regangan kisi magnetostriksi), stabilitas menuntut suku c M⁶ (c positif).</li>
    <li>transisi menjadi orde pertama dengan loncatan diskontinu M_s, histeresis termal, serta panas laten besar — dimanfaatkan pada pendingin magnetokalorik suhu ruang!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(M) = F₀ + a M² − |b| M⁴ + c M⁶.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menjelang T_C, dua fase (M = 0 dan M = M_s besar) dapat hidup berdampingan secara metastabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paduan Gd₅Si₂Ge₂ atau La(Fe,Si)₁₃ menunjukkan transisi magneto-struktural orde pertama yang menghasilkan perubahan entropi ΔS_m raksasa di sekitar suhu ruang. Latihan: Sebutkan 1 kelemahan praktis transisi orde pertama dibanding orde kedua untuk aplikasi pendinginan magnetik siklik. (Kunci: adanya histeresis termal dan magnetik yang membuang energi). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Perlu kelelahan mekanis rendah karena perubahan volume kisi terjadi pada tiap siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab termodinamika fenomenologis sebelum masuk ke mekanika kuantum pertukaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua transisi magnetik dari paramagnet ke feromagnet selalu bersifat orde kedua.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Interaksi Pertukaran Kuantum dan Model Heisenberg</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengungkap asal elektrostatis–Pauli dari feromagnetisme dan membahas kurva Bethe–Slater serta jenis pertukaran.</p>

  <details>
  <summary><h3>A. Asal Kuantum Interaksi Pertukaran (Model Dua Elektron)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan selisih energi E_S − E_T = 2 J_ex. Fokus subbab: Mengapa kombinasi prinsip Pauli dan tolakan Coulomb memisahkan energi singlet vs triplet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>prinsip larangan Pauli memaksa fungsi gelombang total dua elektron bersifat antisimetris.</li>
    <li>keadaan triplet (spin paralel, S = 1) wajib memiliki bagian spasial antisimetris sehingga kedua elektron saling menjauh (tolakan Coulomb kecil).</li>
    <li>keadaan singlet (S = 0) bersifat spasial simetris (elektron lebih dekat).</li>
    <li>selisih energi elektrostatis inilah energi pertukaran J_ex!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_ex = (E_S − E_T) / 2; J_ex lebih dari 0 → feromagnetik (triplet di bawah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hamiltonian Heisenberg efektif: H_ex = −2 J_ex S₁ · S₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada molekul H₂, keadaan singlet (ikatan kovalen) lebih rendah energi (J_ex negatif, antiferomagnetik); sebaliknya pada elektron dalam orbital ortogonal (aturan Hund), triplet lebih rendah (J_ex positif, feromagnetik). Latihan: Jika E_S = −10,0 eV dan E_T = −10,2 eV, berapa J_ex (meV) dan jenis interaksinya? (Kunci: J_ex = +100 meV; feromagnetik). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Interaksi pertukaran bekerja sangat pendek (meluruh eksponensial terhadap jarak antar atom).</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab misteri besar nilai λ ~ 10³ pada teori Weiss Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gaya pertukaran adalah gaya magnetik baru di luar gaya elektrostatis Coulomb.</p>
  </details>

  <details>
  <summary><h3>B. Hamiltonian Heisenberg pada Kisi Kristal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi pertukaran keadaan dasar feromagnetik sempurna. Fokus subbab: Penjumlahan interaksi antar pasangan spin tetangga terdekat ∑ −2 J_ij S_i · S_j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada seluruh kristal, Hamiltonian Heisenberg ditulis H = −∑_{i,j} J_ij S_i · S_j (atau dengan faktor 2 pada pasangan unik).</li>
    <li>untuk kisi berkoordinasi z dengan semua spin paralel (S_i·S_j = S²), energi pertukaran per spin ialah E_0 / N = −z J_ex S².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H = −2 ∑_{⟨i,j⟩} J_ij S_i · S_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi untuk membalik satu spin tunggal di antara tetangga paralel adalah ΔE = 4 z J_ex S².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada besi bcc kasar (z = 8, S = 1, J_ex = 8,4 meV), energi pertukaran kohesif per spin adalah −8 × 8,4 × 1 = −67,2 meV (jauh lebih besar dari energi dipol ~0,002 meV!). Latihan: Hitung energi untuk membalik tepat satu spin tunggal pada kisi kubus sederhana (z = 6, S = 1/2, J_ex = 5 meV). (Kunci: 4 × 6 × 5 × 0,25 = 30 meV). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Model Heisenberg paling tepat untuk isolator magnetik ber-elektron terlokalisasi (misal EuO, YIG).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penurunan gelombang spin (magnon) pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung setiap pasangan (i,j) dua kali tanpa menyesuaikan faktor 1/2 atau 2.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Bethe–Slater dan Pertukaran Langsung Logam 3d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa Fe, Co, Ni feromagnetik sedangkan Mn dan Cr antiferomagnetik. Fokus subbab: Hubungan tanda J_ex terhadap rasio jarak antar atom d dibagi jari-jari orbital 3d (r_3d).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>kurva empiris Bethe–Slater memetakan integral pertukaran J_ex terhadap rasio d / r_3d.</li>
    <li>bila atom terlalu berdekatan (d/r_3d kecil seperti Cr dan Mn), tumpang tindih membentuk ikatan kovalen (J_ex kurang dari 0, antiferomagnetik).</li>
    <li>di rasio menengah (~1,5–2,0 seperti Fe, Co, Ni), J_ex memuncak positif (feromagnetik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kritis d / r_3d ≈ 1,5 (batas ganti tanda J_ex).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di jarak terlalu besar (tanah jarang 4f), tumpang tindih hilang sehingga J_ex → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nikel dan kobalt berada di sisi kanan puncak Bethe–Slater (J_ex positif besar), sementara mangan (Mn) tepat di bawah nol (antiferomagnetik); tetapi jika Mn dijauhkan dalam paduan Heusler (misal Cu₂MnAl), rasio d/r_3d naik melewati ambang sehingga menjadi feromagnetik! Latihan: Apa yang terjadi secara kualitatif pada J_ex jika suatu kristal besi ditekan ekstrem hingga jarak atom d menyusut jauh? (Kunci: bergeser ke kiri melewati batas nol menjadi non-feromagnetik/antiferomagnetik). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Kurva Bethe–Slater merupakan panduan kualitatif klasik; perhitungan akurat logam 3d memakai teori pita DFT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan posisi unik unsur Fe, Co, dan Ni di antara seluruh logam transisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak atom semakin dekat selalu memperkuat feromagnetisme.</p>
  </details>

  <details>
  <summary><h3>D. Superexchange, Double Exchange, dan Interaksi RKKY</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pengantar: anion oksigen (isolator) vs elektron konduksi (logam). Fokus subbab: Tiga mekanisme pertukaran tak langsung saat orbital magnetik tidak saling bersentuhan langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam oksida magnetik, ion logam dipisahkan atom O²⁻.</li>
    <li>interaksi terjadi melalui tumpang tindih p–d (superexchange, biasanya antiferomagnetik menurut aturan Goodenough–Kanamori, kecuali sudut 90°).</li>
    <li>double exchange (ion valensi campuran seperti Mn³⁺/Mn⁴⁺) selalu feromagnetik.</li>
    <li>pada logam tanah jarang 4f, spin berinteraksi jarak jauh lewat polarisasi elektron konduksi (RKKY).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_RKKY(r) ∝ cos(2 k_F r) / r³ (berosilasi positif/negatif terhadap jarak r!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan Goodenough–Kanamori: sudut M–O–M 180° → kuat AFM; 90° → lemah FM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interaksi RKKY memungkinkan lapisan feromagnetik tipis yang dipisahkan tembaga setebal ~1 nm berkopling bergantian FM/AFM (dasar efek GMR pada head hard disk!). Latihan: Sebutkan mekanisme pertukaran dominan yang menyebabkan logam gadolinium (4f) menjadi feromagnetik di T_C = 293 K. (Kunci: interaksi RKKY tidak langsung melalui elektron konduksi 5d/6s). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pembahasan mendalam superexchange antiferomagnetik pada MnO disajikan pada Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori pertukaran lokal ke fisika oksida dan spintronika multilayer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua atom Gd dalam kristal logam saling bertumpang tindih langsung orbital 4f-nya.</p>
  </details>

  <details>
  <summary><h3>E. Model Ising vs Model Heisenberg (Dimensi dan Anisotropi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami teorema Mermin–Wagner tentang larangan tatanan kontinu di 2D/1D. Fokus subbab: Pengaruh jumlah komponen spin (1 vs 2 vs 3) terhadap eksistensi tatanan fase di 1D, 2D, dan 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>model Ising hanya mengizinkan spin naik/turun (S_z = ±1, diskret) sehingga memiliki transisi fase bahkan di 2D (T_C Onsager).</li>
    <li>model Heisenberg membolehkan rotasi penuh 3 komponen sehingga menurut teorema Mermin–Wagner tidak memiliki tatanan magnetik di 1D atau 2D murni pada T lebih dari 0 tanpa anisotropi magnetokristalin!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ising (n=1), XY (n=2), Heisenberg (n=3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Anisotropi magnetokristalin mematahkan simetri kontinu sehingga memungkinkan magnet 2D modern (misal CrI₃ monolayer).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lapisan tunggal CrI₃ (tebal hanya beberapa atom) tetap bersifat feromagnetik pada suhu ~45 K karena anisotropi magnetik sumbu-z mengunci arah spin layaknya model Ising. Latihan: Mengapa rantai 1D spin Heisenberg isotropik tidak memiliki T_C lebih dari 0 K? (Kunci: fluktuasi termal gelombang spin menghancurkan tatanan jangka panjang pada setiap suhu T lebih dari 0). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada kristal 3D nyata, baik Ising maupun Heisenberg sama-sama memiliki transisi fase berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka kesadaran pentingnya anisotropi magnetokristalin pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan mustahil ada bahan magnetik setebal satu lapisan atom (padahal bisa berkat anisotropi Ising).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Feromagnetisme Pita (Model Stoner) pada Logam 3d</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan secara elegan mengapa besi memiliki momen 2,22 μ_B, kobalt 1,72 μ_B, dan nikel 0,60 μ_B.</p>

  <details>
  <summary><h3>A. Kriteria Stoner dan Ketidakstabilan Pita Paramagnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan syarat kritis I g(E_F) lebih dari 1 untuk munculnya feromagnetisme spontan. Fokus subbab: Keseimbangan antara kenaikan energi kinetik Fermi vs penurunan energi pertukaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>memindahkan δn elektron dari sub-pita spin-↓ ke spin-↑ menaikkan energi kinetik sebesar δn² / g(E_F) tetapi menurunkan energi pertukaran sebesar −I δn².</li>
    <li>total perubahan energi menjadi negatif (terjadi feromagnetisme spontan!) tepat ketika I g(E_F) lebih dari 1 (kriteria Stoner).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I (parameter pertukaran Stoner, ~0,4–0,5 eV untuk logam 3d), g(E_F) (rapat keadaan per spin per atom).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suseptibilitas Stoner di atas T_C: χ = χ_Pauli / [1 − I g(E_F)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Logam Fe, Co, dan Ni semuanya memenuhi I g(E_F) lebih dari 1 karena puncak rapat keadaan pita 3d sangat sempit dan tinggi di E_F; sebaliknya Cu (3d penuh, E_F jatuh di pita 4s datar) memiliki I g(E_F) ≈ 0,1 sehingga tetap diamagnetik/non-feromagnetik. Latihan: Jika suatu aloi memiliki I = 0,45 eV dan g(E_F) = 2,5 eV⁻¹, apakah ia memenuhi kriteria Stoner? (Kunci: 0,45 × 2,5 = 1,125 lebih dari 1 → ya, feromagnetik!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Model Stoner sederhana mengasumsikan pita energi kaku (rigid band) tanpa perubahan bentuk pita saat T naik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung faktor penguatan Stoner paladium dari Buku 31 Bab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua logam transisi dengan orbital d tak penuh pasti memenuhi kriteria Stoner.</p>
  </details>

  <details>
  <summary><h3>B. Asal Momen Magnetik Non-Bulat (Nikel, Kobalt, dan Besi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen atom dari selisih pengisian elektron n_↑ − n_↓. Fokus subbab: Pembelahan pertukaran Δ_ex = I (n_↑ − n_↓) antara pita 3d spin-↑ dan spin-↓.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada feromagnet kuat seperti nikel dan kobalt, seluruh sub-pita 3d spin-↑ terisi penuh (5 elektron/atom), sementara sebagian elektron 3d spin-↓ mengisi hingga E_F dan sisanya melimpah ke pita 4s (sekitar ~0,6 elektron 4s pada Ni).</li>
    <li>karena pita 3d dan 4s tumpang tindih, selisih n_↑ − n_↓ bernilai pecahan (Ni ≈ 0,60 μ_B/atom).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m = (n_↑ − n_↓) μ_B (ditambah koreksi orbital kecil g ≈ 2,1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk Ni (10 elektron valensi): misal 0,6 elektron di 4s, sisa 9,4 di 3d → 5,0 ↑ dan 4,4 ↓ → m ≈ 0,60 μ_B!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nikel (10 valensi), pembelahan pita memisahkan pita 3d↑ penuh (5,0) dan 3d↓ (4,4), sehingga sisa lubang 0,6 menghasilkan momen magnetik terukur ≈ 0,606 μ_B/atom. Latihan: Taksir momen magnetik feromagnet kuat kobalt (9 valensi) bila sekitar 0,7 elektron menempati pita 4s dan pita 3d↑ terisi penuh 5,0 elektron. (Kunci: 3d↓ = 3,3 → m = 5,0 − 3,3 = 1,7 μ_B/atom, cocok persis!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada besi bcc, kedua sub-pita spin-↑ dan spin-↓ sama-sama belum penuh (feromagnet lemah dalam klasifikasi pita).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan misteri angka pecahan Bab 1B yang tidak bisa dijawab model Weiss.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai 0,60 μ_B pada Ni berarti 60% atom bermomen 1 μ_B dan 40% atom diam.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Slater–Pauling untuk Paduan Logam 3d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi momen magnetik aloi Fe–Co, Co–Ni, dan Fe–Ni. Fokus subbab: Grafik ikonik momen magnetik rata-rata vs jumlah elektron valensi rata-rata Z_v.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>kurva Slater–Pauling menunjukkan tren linier menurun di sisi kanan puncak (Co→Ni→Cu dengan kemiringan −1 μ_B/elektron karena sub-pita 3d↑ sudah penuh dan elektron tambahan mengisi 3d↓) dan puncak maksimum sekitar Z_v ≈ 8,3 (paduan Fe₆₅Co₃₅ dengan m ≈ 2,4 μ_B/atom!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_v (rata-rata elektron valensi 3d + 4s per atom).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sisi kanan (feromagnet kuat): m ≈ 10,6 − Z_v (dalam μ_B/atom).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk paduan Co₅₀Ni₅₀, Z_v = 0,5(9) + 0,5(10) = 9,5; rumus kanan Slater–Pauling memberi m ≈ 10,6 − 9,5 = 1,1 μ_B/atom (sangat sesuai eksperimen!). Latihan: Taksir momen atom rata-rata untuk paduan Ni₇₀Cu₃₀ (Z_v = 0,7×10 + 0,3×11 = 10,3). (Kunci: 10,6 − 10,3 = 0,3 μ_B/atom). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Saat Z_v mencapai ~10,6 (sekitar 60% Cu dalam Ni–Cu), feromagnetisme lenyap total.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta desain utama insinyur metalurgi saat meracik baja magnetik baru.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan sisi kiri kurva (Fe murni) dengan garis lurus sisi kanan (Co–Ni–Cu).</p>
  </details>

  <details>
  <summary><h3>D. Kegagalan Teori Stoner Suhu Tinggi dan Fluktuasi Spin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran eksitasi kolektif (fluktuasi spin) dalam menurunkan T_C. Fokus subbab: Mengapa suhu Curie teoretis Stoner jauh lebih tinggi (3×–5×) dari suhu Curie nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>teori Stoner murni menganggap momen menghilang lewat eksitasi partikel tunggal (Stoner excitations) yang membutuhkan energi besar (~0,5–1 eV), sehingga memprediksi T_C besi ~5.000 K (salah besar terhadap 1.043 K!).</li>
    <li>dalam kenyataannya, tatanan rusak jauh lebih dini oleh rotasi kolektif arah momen (fluktuasi spin &amp; magnon).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_ex (pembelahan pita Stoner ~1 eV) vs k_B T_C (~0,09 eV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu di atas T_C, momen magnetik lokal tetap hidup tetapi orientasinya acak antar atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nikel, pembelahan pita pertukaran Δ_ex ≈ 0,3 eV setara suhu 3.500 K, namun suhu Curie nyatanya hanya 627 K (lebih dari 5× lebih rendah!). Latihan: Mengapa T_C aktual besi (1.043 K) jauh lebih rendah daripada prediksi eksitasi tunggal Stoner (~5.000 K)? (Kunci: karena eksitasi kolektif magnon dan fluktuasi spin membutuhkan energi jauh lebih kecil untuk mengacak arah momen). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Teori modern Moriya (SCR) dan DFT-DMFT menggabungkan elektron pita dengan fluktuasi spin lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar alami ke fisika gelombang spin (magnon) pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua momen magnetik lokal pada logam besi lenyap ke nol begitu suhu melewati 1.043 K.</p>
  </details>

  <details>
  <summary><h3>E. Setengah Logam (Half-Metals) dan Polarisasi Spin 100%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung polarisasi spin P = (g_↑ − g_↓) / (g_↑ + g_↓) di energi Fermi. Fokus subbab: Keadaan unik ketika satu sub-pita spin bersifat logam dan sub-pita lainnya isolator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>beberapa oksida dan paduan Heusler (misal CrO₂, Co₂MnSi, La₀.₇Sr₀.₃MnO₃) memiliki celah pita pada sub-pita spin minoritas tepat di E_F sementara sub-pita mayoritas melintasi E_F.</li>
    <li>akibatnya arus listrik yang mengalir membawa polarisasi spin mendekati 100% — bahan idaman spintronika!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P = [g_↑(E_F) − g_↓(E_F)] / [g_↑(E_F) + g_↓(E_F)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada logam normal P = 0; pada Fe/Co/Ni P ≈ 40–50%; pada half-metal ideal P = 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu logam feromagnetik memiliki rapat keadaan spin mayoritas g_↑ = 0,72 dan minoritas g_↓ = 0,28 di E_F, maka polarisasi spinnya ialah P = (0,72 − 0,28) / 1,00 = 0,44 (44%). Latihan: Hitung polarisasi spin P bila g_↑ = 0,85 dan g_↓ = 0,15. (Kunci: 0,70 atau 70%). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Efek suhu dan cacat permukaan umumnya menurunkan polarisasi spin efektif half-metal di suhu ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi termutakhir feromagnetisme pita menuju Buku 36 (Spintronika).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua feromagnet logam otomatis memiliki arus listrik 100% terpolarisasi spin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Gelombang Spin (Magnon) dan Hukum Bloch T^(3/2)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas eksitasi kolektif berenergi rendah di dalam feromagnet yang menjelaskan peluruhan M_s pada suhu rendah.</p>

  <details>
  <summary><h3>A. Relasi Dispersi Magnon Feromagnetik ℏω = D k²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kekakuan gelombang spin (spin stiffness) D dari parameter Heisenberg J_ex. Fokus subbab: Mengapa memiringkan banyak spin secara bertahap jauh lebih hemat energi daripada membalik satu spin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam feromagnet 3D, eksitasi terendah bukanlah membalik satu spin penuh (energi ~4zJ_ex S²), melainkan menyebarkan sudut miring kecil secara gelombang (spin wave/magnon).</li>
    <li>pada panjang gelombang panjang (k kecil), dispersinya kuadratik: ℏω(k) = 2 J_ex S a² k² = D k².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D = 2 J_ex S a² (kekakuan gelombang spin, meV·Å²), k (vektor gelombang, Å⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dengan fonon akustik (ω ∝ k linier), magnon feromagnetik bersifat kuadratik (ω ∝ k²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika besi memiliki kekakuan gelombang spin D ≈ 280 meV·Å², maka pada k = 0,10 Å⁻¹ energi satu magnon ialah ℏω = 280 × 0,01 = 2,8 meV (jauh lebih kecil dari pembalikan spin tunggal ~67 meV!). Latihan: Hitung energi magnon (dalam meV) pada k = 0,20 Å⁻¹ untuk bahan dengan D = 150 meV·Å². (Kunci: 6,0 meV). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Rumus kuadratik D k² hanya berlaku di dekat pusat zona Brillouin (ka ≪ 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan hukum Bloch T^(3/2) pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dispersi magnon feromagnetik bersifat linier seperti fonon atau magnon antiferomagnetik.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Hukum Bloch T^(3/2) untuk M_s(T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase penurunan magnetisasi spontan pada suhu rendah. Fokus subbab: Statistik Bose–Einstein magnon menghasilkan penurunan ΔM / M_0 ∝ T^(3/2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>magnon adalah boson dengan potensial kimia nol.</li>
    <li>setiap satu magnon yang tereksitasi mengurangi magnetisasi total sebesar g μ_B.</li>
    <li>integrasi distribusi Bose–Einstein dengan dispersi ω ∝ k² dalam 3D memberi hukum Bloch: [M_0 − M_s(T)] / M_0 = B_Bloch T^(3/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔM / M_0 = B_Bloch × T^(3/2) (dengan B_Bloch ≈ 0,0587 / (S Q) × (k_B / 2J_ex S)^(3/2)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perbandingan suhu: menaikkan suhu 4× lipat menaikkan ΔM sebesar 4^(3/2) = 8× lipat!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu kristal feromagnetik mengalami penurunan magnetisasi 0,5% pada T = 30 K, maka hukum Bloch memprediksi penurunan pada T = 120 K (4× lebih panas) ialah 8 × 0,5% = 4,0%! Latihan: Bila ΔM/M_0 = 0,20% pada T = 20 K, taksir ΔM/M_0 pada T = 80 K. (Kunci: 1,60%). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Hukum Bloch berlaku sangat akurat hingga sekitar T ≈ 0,3–0,4 T_C; di atas itu interaksi antar magnon mulai aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbaiki kelemahan eksponensial teori Weiss yang dicatat pada Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan eksponen T³ fonon untuk penurunan magnetisasi spontan feromagnet.</p>
  </details>

  <details>
  <summary><h3>C. Kapasitas Panas Magnon C_mag ∝ T^(3/2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan suku T (elektron), T^(3/2) (magnon), dan T³ (fonon). Fokus subbab: Kontribusi boson magnon terhadap kapasitas panas total logam di suhu kriogenik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada suhu sangat rendah, energi total gas magnon 3D sebanding dengan T^(5/2) sehingga kapasitas panas magnon C_mag = dU/dT ∝ T^(3/2).</li>
    <li>dalam pengukuran kalorimetri, ini dapat dipisahkan dari elektron (γ T) dan fonon (β T³).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_total = γ T + α_m T^(3/2) + β T³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada isolator feromagnetik (γ = 0), suku T^(3/2) magnon mendominasi terhadap fonon T³ saat T → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat suhu diturunkan setengah kali (0,5×), kapasitas panas fonon turun 8× (0,5³) sedangkan kapasitas panas magnon hanya turun 2,83× (0,5^1,5) sehingga sinyal magnon semakin menonjol! Latihan: Jika suatu isolator feromagnetik memiliki C_mag = 0,040 J/(mol·K) dan C_fonon = 0,040 J/(mol·K) pada 10 K, bandingkan keduanya pada T = 2,5 K (seperempat suhu). (Kunci: C_mag = 0,0050 vs C_fonon = 0,000625 → magnon 8× lebih dominan!). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Celah energi anisotropi magnetik membuka eksponen penekan di suhu sangat rendah (T di bawah gap).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan termodinamika suhu rendah dari Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kapasitas panas total feromagnet pada suhu rendah hanya berasal dari fonon dan elektron.</p>
  </details>

  <details>
  <summary><h3>D. Celah Energi Magnon akibat Anisotropi dan Medan Luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi resonansi feromagnetik (FMR) pada batas k = 0. Fokus subbab: Pergeseran dispersi menjadi ℏω(k) = g μ_B (B_ext + B_A) + D k².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>adanya medan luar B_ext dan medan anisotropi kristal B_A memberi biaya energi minimum untuk membangkitkan magnon seragam (k = 0).</li>
    <li>batas ℏω(0) = g μ_B B_eff tepat sesuai dengan frekuensi resonansi feromagnetik (FMR) pada rentang gelombang mikro GHz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_0 = γ (B_ext + B_A) untuk k = 0, γ ≈ 28 GHz/T × 2π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di suhu di bawah ℏω(0) / k_B, eksitasi magnon tertekan secara eksponensial sehingga M_s hampir datar sempurna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika medan anisotropi efektif suatu bahan B_A = 0,50 T dan B_ext = 0,20 T, maka frekuensi FMR seragamnya ialah f_0 ≈ 28 × 0,70 = 19,6 GHz. Latihan: Hitung celah energi magnon Δ_gap = ℏω(0) dalam satuan kelvin untuk medan total 1,0 T (g = 2). (Kunci: ≈ 1,34 K). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Bentuk geometri sampel turut menggeser frekuensi FMR melalui faktor demagnetisasi (rumus Kittel).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori gelombang spin ke metode karakterisasi FMR pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi FMR selalu nol saat medan luar B_ext dimatikan pada bahan ber-anisotropi tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran Kurva Dispersi Magnon via Hamburan Neutron Inelastis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hukum kekekalan energi–momentum pada penciptaan satu magnon. Fokus subbab: Metode langsung memetakan D dan J_ex dari selisih energi dan momentum neutron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ketika berkas neutron monokromatik menumbuk kristal feromagnetik, ia dapat menciptakan atau menyerap satu magnon.</li>
    <li>dari perubahan energi neutron ΔE = ℏω dan vektor gelombang Δk = q, seluruh kurva dispersi ω(k) dapat diplot langsung sehingga nilai D dan J_ex terukur presisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_i − E_f = ℏω(q), k_i − k_f = G + q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hamburan neutron inelastis merupakan satu-satunya teknik yang memetakan seluruh zona Brillouin magnon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran neutron inelastis pada Fe, Co, dan Ni mengonfirmasi secara langsung hubungan kuadratik D k² pada q kecil serta batas celah Stoner pada energi tinggi. Latihan: Jika neutron awal berenergi 25,0 meV menciptakan satu magnon berenergi 6,5 meV, berapa energi akhir neutron yang terdeteksi? (Kunci: 18,5 meV). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Memerlukan sampel kristal tunggal cukup besar dan fasilitas reaktor/sumber spallation neutron.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab eksitasi kuantum sebelum masuk ke anisotropi makroskopis dan domain magnetik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira difraksi neutron elastis (Bragg) sudah cukup untuk mengukur konstanta kekakuan D.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Anisotropi Magnetokristalin, Anisotropi Bentuk, dan Magnetostriksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas gaya yang menentukan sumbu mudah (easy axis) magnetisasi serta batas teoretis koersivitas.</p>

  <details>
  <summary><h3>A. Anisotropi Magnetokristalin Uniaksial (K₁, K₂)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung medan anisotropi H_A = 2 K₁ / (μ₀ M_s) pada kobalt dan Nd₂Fe₁₄B. Fokus subbab: Asal kopling spin-orbit dan energi anisotropi E_A = K₁ sin²θ + K₂ sin⁴θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>walaupun interaksi pertukaran bersifat isotropik, kopling spin-orbit λ L·S mengikat spin pada awan muatan orbital yang sudah terkunci simetri kristal.</li>
    <li>akibatnya muncul arah sumbu mudah (easy axis).</li>
    <li>pada kristal heksagonal/tetragonal, energi anisotropi dinyatakan E_A = K₁ sin²θ + K₂ sin⁴θ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K₁ (J/m³ atau MJ/m³), H_A = 2 K₁ / (μ₀ M_s) (A/m), μ₀H_A (T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>K₁ positif → sumbu mudah sepanjang sumbu c; K₁ negatif → bidang mudah x–y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada magnet Nd₂Fe₁₄B (K₁ ≈ 4,9 MJ/m³, μ₀M_s ≈ 1,61 T), medan anisotropinya ialah μ₀H_A = 2 × 4,9×10⁶ / 1,61 ≈ 6,1 T (luar biasa tinggi — kunci koersivitasnya!). Latihan: Hitung medan anisotropi μ₀H_A (dalam T) untuk logam kobalt hcp (K₁ ≈ 0,41 MJ/m³, μ₀M_s ≈ 1,79 T). (Kunci: ≈ 0,46 T). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada kristal kubik (Fe dan Ni), energi anisotropi mengikuti K₁(α₁²α₂² + α₂²α₃² + α₃²α₁²) dengan sumbu mudah [100] (Fe) dan [111] (Ni).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan ketebalan dinding Bloch Bab 8 dan koersivitas Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira interaksi pertukaran Heisenberg sendirian sudah menentukan sumbu mudah kristal.</p>
  </details>

  <details>
  <summary><h3>B. Anisotropi Bentuk (Shape Anisotropy) dan Energi Demagnetisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta anisotropi bentuk efektif K_sh untuk silinder panjang dan film tipis. Fokus subbab: Mengapa jarum atau film tipis besi lebih suka bermagnetisasi sepanjang sumbu terpanjangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>energi magnetostatik demagnetisasi E_d = (1/2) μ₀ N_d M_s² sangat mahal apabila magnetisasi memotong permukaan pendek (N_d besar).</li>
    <li>pada film tipis (N_d,⊥ = 1, N_d,∥ = 0), anisotropi bentuk mengunci M di dalam bidang film dengan K_sh = (1/2) μ₀ M_s².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K_sh = (1/2) μ₀ (N_⊥ − N_∥) M_s² (J/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk jarum panjang (N_⊥ = 1/2, N_∥ = 0): K_sh = (1/4) μ₀ M_s².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk film tipis besi (μ₀M_s = 2,15 T), energi anisotropi bentuk ialah K_sh = 2,15² / (2 × 4π×10⁻⁷) ≈ 1,84 MJ/m³ (ratusan kali lebih besar daripada K₁ besi kubik 0,048 MJ/m³!). Latihan: Hitung K_sh (dalam MJ/m³) untuk jarum panjang besi (μ₀M_s = 2,15 T, ΔN = 1/2). (Kunci: ≈ 0,92 MJ/m³). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Untuk menjaga magnetisasi tegak lurus bidang film (perpendicular magnetic recording), K₁ intrinsik wajib melampaui K_sh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep faktor demagnetisasi N_d dari Buku 31 Bab 7B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira anisotropi magnetik kawat/film tipis hanya berasal dari struktur kristal.</p>
  </details>

  <details>
  <summary><h3>C. Magnetostriksi (λ_s) dan Energi Magnetoelastis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung regangan mekanis dan pengaruh tegangan terhadap sumbu mudah. Fokus subbab: Perubahan kecil dimensi fisik (ΔL/L ~ 10⁻⁶–10⁻³) saat bahan feromagnetik dimagnetisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>karena orientasi orbital berubah saat spin berputar (kopling spin-orbit), jarak antar atom dalam kisi sedikit memanjang atau memendek (magnetostriksi, λ_s = ΔL/L).</li>
    <li>dengungan trafo listrik (hum 50/60 Hz) berasal dari getaran magnetostriksi inti besi silikon!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_s = (ΔL / L)_jenuh (tanpa satuan; Fe ≈ −7×10⁻⁶, Ni ≈ −34×10⁻⁶, Terfenol-D ≈ +1.500×10⁻⁶).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi magnetoelastis di bawah tegangan mekanis σ: E_me = −(3/2) λ_s σ cos²θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada inti transformator sepanjang 1,0 m dari paduan bermagnetostriksi λ_s = 2 × 10⁻⁵, perubahan panjang tiap siklus AC ialah ΔL = 20 μm. Sebaliknya, pada paduan lunak Permalloy (80% Ni–Fe), komposisi diatur agar λ_s ≈ 0 untuk menghindari penguncian tegangan. Latihan: Jika suatu batang Terfenol-D (λ_s = 1,2 × 10⁻³) memiliki panjang 10 cm, berapa pemanjangan maksimumnya saat jenuh? (Kunci: 0,12 mm = 120 μm). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Magnetostriksi raksasa dimanfaatkan pada aktuator sonar dan sensor torsi presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa bahan magnet lunak terbaik selalu dirancang dengan K₁ ≈ 0 dan λ_s ≈ 0.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suara dengungan transformator berasal dari loncatan bunga api listrik.</p>
  </details>

  <details>
  <summary><h3>D. Model Stoner–Wohlfarth untuk Partikel Domain Tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kurva histeresis ideal dan koersivitas maksimum saat medan sejajar sumbu mudah. Fokus subbab: Energi total partikel elipsoidal tunggal: E(θ) = K sin²θ − μ₀ M_s H cos(θ − φ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>jika partikel feromagnetik cukup kecil sehingga hanya terdiri dari satu domain, pembalikan magnetisasi terjadi lewat rotasi seragam (coherent rotation).</li>
    <li>saat medan balik diterapkan sejajar sumbu mudah (φ = 0), magnetisasi melompat seketika tepat di medan koersivitas H_c = H_A = 2K / (μ₀ M_s).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_A = 2K / (μ₀ M_s), H_c(φ = 0) = H_A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kumpulan partikel berorientasi acak 3D: remanensi M_r = 0,50 M_s dan koersivitas H_c ≈ 0,48 H_A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel serbuk acak magnet permanen dengan M_s = 1,2 MA/m dan medan anisotropi H_A = 4,0 MA/m, model Stoner–Wohlfarth memprediksi M_r = 0,60 MA/m dan H_c ≈ 1,92 MA/m. Latihan: Untuk partikel domain tunggal yang berputar seragam tegak lurus sumbu mudah (φ = 90°), berapa nilai koersivitas H_c dan remanensi M_r? (Kunci: keduanya nol; kurva M(H) linier reversibel hingga H = H_A!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada bahan masif nyata, koersivitas terukur biasanya jauh di bawah batas H_A (paradoks Brown) akibat nukleasi domain di cacat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisika perekaman magnetik dan batas atas magnet permanen Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kurva histeresis persegi hanya mungkin jika ada pergerakan dinding domain.</p>
  </details>

  <details>
  <summary><h3>E. Anisotropi Permukaan pada Film Tipis Nanometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketebalan kritis transisi orientasi magnetisasi dari in-plane ke perpendicular. Fokus subbab: Kontribusi permukaan K_s / t yang menyaingi anisotropi volume K_v saat tebal t ≈ 1 nm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>di antarmuka/permukaan film tipis, pemutusan simetri kristal memunculkan anisotropi permukaan K_s.</li>
    <li>energi efektif menjadi K_eff = K_v − (1/2)μ₀M_s² + 2 K_s / t.</li>
    <li>bila t sangat tipis (~1 nm), suku 2 K_s / t mengalahkan anisotropi bentuk sehingga M berdiri tegak lurus bidang (PMA)!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K_eff = K_v − K_sh + 2 K_s / t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tebal kritis reorientasi (K_eff = 0): t_c = 2 K_s / (K_sh − K_v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila K_s = 1,0 mJ/m² dan K_sh − K_v = 1,2 MJ/m³, maka tebal kritisnya ialah t_c = 2×10⁻³ / 1,2×10⁶ ≈ 1,67 nm (di bawah ~1,7 nm, film berdiri tegak lurus!). Latihan: Hitung t_c jika K_s = 0,8 mJ/m² dan K_sh − K_v = 1,6 MJ/m³. (Kunci: 1,0 nm). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Fenomena Perpendicular Magnetic Anisotropy (PMA) menjadi fondasi hard disk modern dan MRAM (STT-MRAM).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep anisotropi bentuk Bab 7B dengan nanoteknologi modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku K_s / t ketika merancang film tipis feromagnetik di bawah 3 nm.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Domain Magnetik dan Dinding Domain (Bloch &amp; Néel)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa besi masif tidak bermagnetisasi sebagai satu magnet tunggal melainkan terpecah menjadi domain-domain.</p>

  <details>
  <summary><h3>A. Alasan Energetik Pembentukan Domain Magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa memecah sampel menjadi domain menutup garis fluks magnetik di dalam bahan. Fokus subbab: Pertarungan antara pengurangan energi magnetostatik demagnetisasi vs biaya energi dinding domain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah kristal tunggal besar ber-domain tunggal menciptakan kutub N dan S luas di permukaannya sehingga menyimpan energi medan luar (demagnetisasi) yang sangat mahal.</li>
    <li>memecahnya menjadi domain antiparalel dan domain penutup (closure domains) memangkas energi magnetostatik drastis hingga sebanding dengan biaya pembuatan dinding domain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_total = E_ex + E_A + E_d + E_wall.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Domain terus membelah hingga energi yang dihemat dari E_d tepat menyamai energi tambahan pembuatan dinding baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kubus besi berdimensi L = 1 cm (volume 10⁻⁶ m³) dengan K_sh ~ 1 MJ/m³, energi magnetostatik domain tunggal sekitar ~1 J; sebaliknya energi satu dinding domain seluas 1 cm² hanya ~0,3 μJ (seperjuta lebih kecil!). Latihan: Sebutkan 3 suku energi utama yang dihemat atau dikorbankan saat domain penutup terbentuk. (Kunci: energi demagnetisasi dihemat; energi dinding/pertukaran dan anisotropi dikorbankan). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Penurunan energi magnetoelastis pada domain penutup yang berarah 90° juga ikut membatasi ukuran domain akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman struktur mikroskopik sebelum kurva histeresis Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira domain magnetik sama dengan butiran kristal (grain) — satu butir bisa berisi banyak domain.</p>
  </details>

  <details>
  <summary><h3>B. Struktur Dinding Bloch: Keseimbangan Pertukaran vs Anisotropi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketebalan δ_W = π √(A_ex / K) dan energi γ_W = 4 √(A_ex K). Fokus subbab: Penurunan ketebalan dinding δ_W dan energi permukaan dinding γ_W.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>di dalam dinding Bloch 180°, spin berputar perlahan melintasi N bidang atom sambil tetap sejajar bidang dinding (menghindari kutub magnetik lokal).</li>
    <li>interaksi pertukaran (konstanta A_ex) ingin dinding setebal mungkin agar sudut antar spin kecil, sementara anisotropi K ingin dinding setipis mungkin agar spin segera sejajar sumbu mudah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_ex (kekakuan pertukaran, J/m; ~10–20 pJ/m), K (J/m³), δ_W (nm), γ_W (mJ/m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi ∂(E_ex + E_A)/∂δ = 0 menghasilkan δ_W = π √(A_ex / K) dan γ_W = 4 √(A_ex K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada besi (A_ex ≈ 21 pJ/m, K₁ ≈ 0,048 MJ/m³): δ_W = π √(21×10⁻¹² / 4,8×10⁴) ≈ 66 nm (~230 jarak atom!), dan γ_W = 4 √(21×10⁻¹² × 4,8×10⁴) ≈ 4,0 mJ/m². Latihan: Hitung δ_W dan γ_W untuk magnet keras Nd₂Fe₁₄B (A_ex ≈ 8 pJ/m, K₁ ≈ 4,9 MJ/m³). (Kunci: δ_W ≈ 4,0 nm; γ_W ≈ 25,0 mJ/m²). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Perhatikan kontras besar: dinding pada magnet lunak tebal (~60–150 nm), sedangkan pada magnet keras sangat tipis (~4 nm)!</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi besaran kunci untuk memahami interaksi dinding dengan cacat kristal pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peralihan arah spin di batas domain selalu melompat mendadak 180° dari satu atom ke atom berikutnya.</p>
  </details>

  <details>
  <summary><h3>C. Dinding Bloch vs Dinding Néel pada Film Tipis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan dinding Néel (rotasi dalam bidang) lebih menguntungkan daripada dinding Bloch. Fokus subbab: Mengapa rotasi spin keluar bidang di dalam dinding Bloch menjadi mahal di film sangat tipis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>di bahan masif, dinding Bloch memutar spin keluar bidang dinding tanpa memunculkan muatan magnetik.</li>
    <li>tetapi pada film tipis (tebal t kurang dari δ_W), ujung spin yang menunjuk keluar permukaan atas-bawah menciptakan kutub magnetik tinggi.</li>
    <li>maka spin memilih berputar di dalam bidang film membentuk dinding Néel!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_transisi (biasanya ~30–50 nm pada Permalloy).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di bawah tebal kritis (~35 nm untuk Ni₈₀Fe₂₀), dinding Néel memiliki energi total lebih rendah daripada Bloch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada film tipis Permalloy setebal 20 nm, dinding domain dominan berjenis Néel, sedangkan pada tebal 200 nm berjenis Bloch (dan di zona transisi muncul pola cross-tie wall). Latihan: Sebutkan perbedaan utama arah rotasi vektor magnetisasi relatif terhadap permukaan film pada dinding Bloch vs Néel. (Kunci: Bloch berputar keluar bidang film / tegak lurus permukaan dinding; Néel berputar sejajar bidang film). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Dinding domain pada kawat nano juga dapat membentuk struktur vortex atau transverse wall.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran struktur domain 3D ke aplikasi tipis spintronika.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya dinding Bloch yang ada di semua ketebalan bahan feromagnetik.</p>
  </details>

  <details>
  <summary><h3>D. Batas Kritis Partikel Domain Tunggal (r_SD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jari-jari kritis partikel domain tunggal r_SD untuk bola magnetik. Fokus subbab: Ukuran di bawah mana pembentukan dinding domain justru lebih mahal daripada energi demagnetisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>energi demagnetisasi bola domain tunggal berskala V ∝ r³ (sebesar (1/6) μ₀ M_s² V), sedangkan energi dinding berskala luas A ∝ r².</li>
    <li>ketika jari-jari turun di bawah r_SD ≈ 9 γ_W / (μ₀ M_s²), membelah partikel menjadi dua domain menjadi tidak menguntungkan secara energi!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_SD ≈ 9 γ_W / (μ₀ M_s²) (pendekatan Kittel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di bawah r_SD, partikel tidak memiliki dinding domain sehingga pembalikan hanya lewat rotasi (koersivitas melonjak!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kobalt (γ_W ≈ 8 mJ/m², μ₀M_s ≈ 1,79 T), r_SD ≈ 9 × 0,008 / (1,79 × 1,42×10⁶) ≈ 28 nm (diameter ~56 nm). Latihan: Hitung r_SD untuk magnet keras SmCo₅ (γ_W ≈ 85 mJ/m², μ₀M_s ≈ 1,05 T → M_s ≈ 8,36×10⁵ A/m). (Kunci: ≈ 870 nm ≈ 0,9 μm!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Jika partikel diperkecil lagi jauh di bawah r_SD (~5–15 nm), energi K·V jatuh di bawah ~25 k_B T sehingga berubah menjadi superparamagnetik (Buku 31 Bab 5E).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan hubungan antara ukuran butir dan puncak maksimum koersivitas pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira partikel feromagnetik sekecil mungkin selalu menjadi magnet permanen paling kuat.</p>
  </details>

  <details>
  <summary><h3>E. Panjang Pertukaran (Exchange Length, l_ex)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung l_ex = √(2 A_ex / (μ₀ M_s²)) sebagai patokan ukuran mesh simulasi mikromagnetik. Fokus subbab: Skala panjang dasar tempat energi pertukaran seimbang dengan energi magnetostatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>panjang pertukaran l_ex menentukan skala ruang minimum di mana vektor magnetisasi masih dapat melengkung mulus melawan medan demagnetisasi sendiri.</li>
    <li>nilai l_ex biasanya ~3–8 nm pada logam transisi dan wajib menjadi batas atas ukuran sel kisi simulasi mikromagnetik (LLG).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>l_ex = √[2 A_ex / (μ₀ M_s²)] (nm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bahan tanpa anisotropi kuat (Permalloy), l_ex berperan seperti ketebalan dinding domain efektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk besi (A_ex = 21 pJ/m, μ₀M_s = 2,15 T), diperoleh l_ex = √[42×10⁻¹² / (2,15 × 1,71×10⁶)] ≈ 3,38 nm. Latihan: Hitung l_ex (dalam nm) untuk Permalloy (A_ex = 13 pJ/m, μ₀M_s = 1,0 T → M_s = 7,96×10⁵ A/m). (Kunci: ≈ 5,72 nm). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Untuk bahan keras dengan K₁ lebih dari ½ μ₀ M_s², skala panjang dikontrol oleh parameter dinding δ₀ = √(A_ex/K₁).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konstanta material dasar ke pemodelan mikromagnetik modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ukuran kisi 100 nm pada simulasi mikromagnetik besi (melewati l_ex = 3,4 nm!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kurva Histeresis, Energi Rugi, dan Reversibilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan perjalanan penuh loop M–H dari keadaan awal belum termagnetisasi hingga saturasi dan pembalikan.</p>

  <details>
  <summary><h3>A. Tahapan Kurva Magnetisasi Awal (Initial Magnetization Curve)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi lereng kurva magnetisasi awal terhadap mekanisme domain. Fokus subbab: Tiga rezim: pergeseran dinding reversibel, lompatan Barkhausen ireversibel, dan rotasi akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>saat medan H dinaikkan dari 0 pada sampel demagnetisasi: (1) medan sangat kecil menggeser dinding domain secara lentur/reversibel (permeabilitas awal μ_i).</li>
    <li>(2) medan menengah melepaskan dinding dari pin cacat (lompatan ireversibel, permeabilitas maksimum μ_max).</li>
    <li>(3) medan tinggi memutar vektor M dari sumbu mudah menuju arah H hingga saturasi M_s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_i = (1/μ₀) (dB/dH)|_{H→0}, μ_max = (1/μ₀) max(B/H).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi pergeseran dinding selalu jauh lebih kecil daripada energi rotasi penuh melawan H_A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon transformator mencapai μ_max ~ 30.000 pada medan kecil (~0,1 mT) berkat gerak dinding mudah, lalu melandai menuju saturasi ~2,0 T saat rotasi akhir dimulai. Latihan: Urutkan dari medan terendah ke tertinggi: (a) rotasi domain, (b) gerak dinding reversibel, (c) lompatan Barkhausen. (Kunci: b → c → a). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Kurva awal berada di dalam loop histeresis utama dan tidak terulang setelah sampel mengalami saturasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik bentuk huruf S pada kurva B–H.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh kenaikan M menuju saturasi disebabkan hanya oleh perputaran seragam atom.</p>
  </details>

  <details>
  <summary><h3>B. Efek Barkhausen dan Bukti Eksperimen Lompatan Domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan derau Barkhausen dengan ketidakhomogenan mikrostruktur logam. Fokus subbab: Sinyal pulsa tegangan diskret di kumparan pickup saat dinding domain lepas dari cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>bila sinyal induksi Faraday dΦ/dt dari sampel besi diperkuat ke pengeras suara saat medan H disapu lambat, terdengar bunyi gemerisik (Barkhausen noise).</li>
    <li>ini berasal dari ribuan lompatan tiba-tiba dinding domain yang lepas dari pengotor, dislokasi, atau batas butir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔΦ (lonjakan fluks diskret per lompatan dinding).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin banyak tegangan sisa atau cacat mekanis dalam baja, semakin kuat amplitudo derau Barkhausen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknik inspeksi non-destruktif (NDE) berbasis derau Barkhausen dipakai industri untuk mendeteksi tegangan sisa dan kelelahan mikro pada pipa baja atau roda gigi tanpa merusak benda. Latihan: Apa yang terjadi pada derau Barkhausen jika sampel berupa kristal tunggal sangat murni tanpa cacat? (Kunci: menurun drastis karena dinding bergerak mulus hampir tanpa lonjakan terjepit). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Derau Barkhausen hanya muncul pada bagian curam loop histeresis tempat pergerakan dinding dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti eksperimental langsung dari keberadaan dinding domain Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira derau Barkhausen disebabkan oleh getaran termal acak atau gangguan jala-jala listrik.</p>
  </details>

  <details>
  <summary><h3>C. Luas Loop Histeresis sebagai Energi Rugi per Siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya rugi histeresis P_h = f × V × ∮ B dH dalam inti transformator. Fokus subbab: Bukti termodinamika bahwa ∮ μ₀ H dM tepat sama dengan panas yang hilang per m³ per siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>selama satu siklus penuh magnetisasi bolak-balik, energi yang diserap per satuan volume adalah luas loop histeresis w_h = ∮ μ₀ H dM = ∮ B dH (J/m³).</li>
    <li>energi ini terdisipasi menjadi panas akibat gerak ireversibel dinding domain.</li>
    <li>pada frekuensi AC f, daya rugi total ialah P_h = f × V × w_h.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>w_h (J/m³ per siklus), f (Hz), V (volume inti, m³), P_h (W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan praktis magnet lunak (persegi kasar): w_h ≈ 4 B_s H_c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja silikon transformator (V = 0,01 m³, w_h = 200 J/m³ pada 1,5 T) yang bekerja di f = 50 Hz menghasilkan daya rugi histeresis P_h = 50 × 0,01 × 200 = 100 W terus-menerus! Latihan: Jika luas loop suatu inti ferit lunak adalah 120 J/m³ pada volume 5 × 10⁻⁴ m³ dan frekuensi 10 kHz, berapa daya rugi histeresisnya? (Kunci: 600 W!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada frekuensi tinggi, rugi arus eddy (∝ f²) ditambahkan di atas rugi histeresis (∝ f).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi ekonomi utama pengembangan baja silikon dan ferit lunak pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi luas loop histeresis tetap dikembalikan ke jaringan listrik pada setengah siklus balik.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Kurva M–H (Intrinsik) vs B–H (Induksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan H_cJ (saat M = 0) dan H_cB (saat B = 0) pada magnet keras. Fokus subbab: Konversi langsung B = μ₀(H + M) dan akibatnya pada nilai koersivitas H_c vs H_cB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada magnet lunak (M ≫ H), bentuk kurva M–H dan B–H nyaris identik.</li>
    <li>namun pada magnet keras (H besar di kuadran kedua!), suku linier μ₀H menjadi negatif besar sehingga kurva B–H memotong sumbu H jauh lebih awal (H_cB) daripada kurva intrinsik M–H (H_cJ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B = μ₀(H + M), H_cB ≤ H_cJ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di kuadran kedua: B = 0 terjadi tepat saat M = −H (yaitu nilai H_cB).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet Nd₂Fe₁₄B modern bisa memiliki H_cJ = 2,0 MA/m (kurva M–H tetap tinggi!), namun karena μ₀M_s ≈ 1,4 T (M_s ≈ 1,11 MA/m), batas atas H_cB maksimal adalah sekitar 1,11 MA/m. Latihan: Mengapa pada magnet permanen nilai H_cB tidak mungkin melampaui nilai remanensi B_r / μ₀ (bila kurva M–H persegi sempurna)? (Kunci: karena saat B = 0, M = −H sehingga H_cB = M_r = B_r / μ₀). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Kurva kuadran kedua B–H dipakai untuk menghitung titik kerja dan (BH)_max dalam desain motor listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan definisi Bab 1E dengan grafik teknis lembar data magnet komersial.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca koersivitas intrinsik H_cJ dari grafik B–H atau memakainya langsung untuk menghitung (BH)_max.</p>
  </details>

  <details>
  <summary><h3>E. Rugi Arus Eddy dan Laminasi Inti Transformator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan ketergantungan daya rugi arus eddy P_e ∝ (f B_m d)² / ρ. Fokus subbab: Mengapa inti besi AC dilapis tipis-tipis atau diganti ferit isolator pada frekuensi kHz–MHz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>medan AC yang berubah di dalam inti konduktif memicu tegangan induksi Faraday dan arus pusar (eddy current) yang membuang panas Joule.</li>
    <li>daya rugi arus eddy berbanding lurus kuadrat ketebalan pelat d² dan berbanding terbalik terhadap hambatan jenis ρ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_e / V = (π² / 6) × (f² B_m² d²) / ρ (untuk lembaran tebal d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Memotong inti menjadi N lembaran tipis berisolasi menurunkan rugi arus eddy sebesar faktor N²!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti blok baja solid tebal 10 mm dengan tumpukan laminasi baja silikon tebal 0,5 mm (20× lebih tipis) menurunkan rugi arus eddy hingga 20² = 400 kali lipat! Latihan: Jika frekuensi operasi dinaikkan dari 50 Hz ke 500 Hz (10×), berapa kali lebih besar rugi arus eddy pada pelat yang sama? (Kunci: 100× lebih besar). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada frekuensi di atas puluhan kHz, laminasi logam pun tidak praktis sehingga wajib memakai ferit isolator (Buku 33).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi total rugi inti AC bersama rugi histeresis Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan silikon 3% pada baja listrik terutama untuk menaikkan M_s (padahal utamanya untuk menaikkan resistivitas ρ!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Koersivitas, Mekanisme Penguncian Domain, dan Paradoks Brown</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas mengapa koersivitas magnet nyata jauh di bawah batas H_A serta dua mekanisme utama memperkuat H_c.</p>

  <details>
  <summary><h3>A. Paradoks Brown: Mengapa H_c Nyata ≪ H_A Ideal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran nukleasi domain terbalik di sudut tajam, tepi, dan cacat kristal. Fokus subbab: Selisih satu hingga dua orde besaran antara prediksi Stoner–Wohlfarth dan data kristal nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>teori rotasi seragam memprediksi koersivitas H_c = H_A = 2K/(μ₀ M_s).</li>
    <li>namun pada besi kristal tunggal murni, H_c hanya ~100 A/m (~0,1 mT) padahal μ₀H_A ≈ 56 mT (500× lebih kecil!).</li>
    <li>paradoks ini terpecahkan karena pembalikan tidak terjadi serempak melainkan dimulai dari nukleasi domain di cacat mikroskopik lalu menyapu cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_c = α_K × H_A − N_eff × M_s (persamaan Kronmüller).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor pengurang α_K (biasanya 0,1–0,4 pada magnet keras komersial) mencerminkan kerusakan mikrostruktur di batas butir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet Nd₂Fe₁₄B memiliki μ₀H_A ≈ 6,1 T tetapi koersivitas praktis μ₀H_cJ umumnya ~1,2–2,0 T (sekitar 20–33% dari batas ideal H_A!). Latihan: Hitung μ₀H_cJ bila α_K = 0,30, μ₀H_A = 6,0 T, dan N_eff μ₀M_s = 0,5 T. (Kunci: 1,8 − 0,5 = 1,3 T). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada kawat nano halus dan partikel murni terisolasi, H_c dapat mendekati H_A ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 7D (Stoner–Wohlfarth) dengan realitas metalurgi magnet.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai H_A teoretis sebagai koersivitas nyata magnet komersial.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Nukleasi vs Pinning Dinding Domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kurva magnetisasi awal magnet tipe nukleasi (NdFeB) vs tipe pinning (Sm₂Co₁₇). Fokus subbab: Dua strategi rekayasa mikrostruktur yang berbeda untuk memaksimalkan H_c.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada magnet tipe nukleasi, di dalam butir bersih tanpa cacat dinding bebas bergerak cepat sehingga kurva awal langsung menanjak curam (μ_i tinggi), tetapi begitu jenuh, sulit memunculkan domain terbalik baru.</li>
    <li>pada magnet tipe pinning, presipitat halus menjepit dinding sejak awal sehingga kurva awal naik lambat hingga medan H_pin tercapai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva awal curam → nukleasi; kurva awal datar lalu melompat → pinning.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada magnet tipe pinning, nilai H_c mendekati medan pelepasan jepitan H_pin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet komersial Nd₂Fe₁₄B ber-butir halus (~3–5 μm) dilapisi fase kaya-Nd non-magnetik bekerja dengan mekanisme nukleasi untuk mengisolasi tiap butir agar tidak menularkan pembalikan magnetik. Latihan: Jika suatu magnet baru menunjukkan kurva awal tetap mendekati nol sampai medan 1,0 T lalu melonjak cepat ke saturasi, mekanisme koersivitas apa yang dominan? (Kunci: mekanisme pinning dinding domain). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Banyak magnet modern memadukan kedua mekanisme sekaligus pada skala nanometer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa mikrostruktur butir menentukan H_c.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua cacat kristal selalu meningkatkan koersivitas pada magnet tipe nukleasi.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan Koersivitas terhadap Ukuran Butir D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan rezim magnet keras (D ~ D_SD) vs magnet lunak nanokristalin (D ≪ l_ex). Fokus subbab: Puncak koersivitas di sekitar batas domain tunggal D_SD dan hukum 1/D vs D⁶.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>saat ukuran butir D diperkecil dari masif menuju batas domain tunggal D_SD, koersivitas naik tajam sebagai H_c ∝ 1/D hingga memuncak di D_SD.</li>
    <li>tetapi jika D diperkecil lagi jauh di bawah panjang pertukaran l_ex (~10 nm), interaksi pertukaran merata-ratakan anisotropi acak sehingga H_c jatuh drastis sebagai D⁶ (dasar magnet lunak nanokristalin Finemet!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D lebih dari D_SD: H_c ∝ 1/D; D kurang dari l_ex: H_c ∝ D⁶ (model anisotropi acak Herzer).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Puncak koersivitas tercapai tepat ketika ukuran butir sedikit di bawah ukuran domain tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam magnet lunak nanokristalin Finemet (D ≈ 10 nm, lebih kecil dari l_ex ≈ 35 nm), pengecilan butir 2× lipat memangkas anisotropi efektif dan H_c hingga 2⁶ = 64 kali lebih lunak! Latihan: Berapa kali lebih tinggi H_c magnet multidomain jika ukuran butir diperkecil dari 100 μm ke 10 μm (hukum 1/D)? (Kunci: 10× lebih besar). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Hukum D⁶ berlaku hanya jika fase batas butir tetap meneruskan interaksi pertukaran magnetik antar butir.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran kritis Bab 8D ke rekayasa magnet lunak dan keras modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mengecilkan ukuran butir selalu menghasilkan magnet keras yang lebih kuat.</p>
  </details>

  <details>
  <summary><h3>D. Energi Kritis Termal dan Stabilitas Retensi Data (K V / k_B T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ambang rasio stabilitas Δ = K V / (k_B T) ≥ 40–60 untuk retensi 10 tahun. Fokus subbab: Hukum Arrhenius–Néel tentang peluruhan termal magnetisasi pada bit penyimpanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>walaupun berada di bawah suhu Curie, fluktuasi energi termal dapat membalikkan arah magnetisasi butir kecil dengan waktu rata-rata τ = τ₀ exp(K V / k_B T) (τ₀ ≈ 10⁻⁹ s).</li>
    <li>untuk menjamin bit data hard disk atau MRAM bertahan 10 tahun (~3×10⁸ s) tanpa terhapus sendiri, wajib dipenuhi K V / (k_B T) ≥ 40–60.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ = τ₀ exp(Δ), dengan τ₀ ≈ 10⁻⁹ s dan Δ = K V / (k_B T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ln(τ / τ₀) = Δ; untuk τ = 10 tahun (3,15×10⁸ s): ln(3,15×10¹⁷) ≈ 40,3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar sebuah butir silinder media rekaman (tinggi h = 10 nm, T = 300 K) bertahan 10 tahun (Δ = 60, K·V = 60 × 4,14×10⁻²¹ ≈ 2,48×10⁻¹⁹ J), jika K = 1,0 MJ/m³, volume minimum butir ialah 248 nm³ (diameter ~5,6 nm!). Latihan: Hitung waktu paruh τ (dalam detik) jika Δ = 23 dengan τ₀ = 10⁻⁹ s. (Kunci: 10⁻⁹ × exp(23) ≈ 9,7 s — langsung terhapus!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Inilah batas superparamagnetik yang mendorong industri mengembangkan material ber-K sangat tinggi (FePt, CoCrPt) dan pemanasan HAMR.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan stabilitas termal Buku 31 Bab 5E dengan tantangan densitas penyimpanan data.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengecilan ukuran bit hard disk hanya dibatasi oleh ketajaman lensa atau head baca.</p>
  </details>

  <details>
  <summary><h3>E. Penambahan Disprosium (Dy) untuk Koersivitas Suhu Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan H_c terhadap suhu dan menjelaskan peran substitusi ion 4f berat. Fokus subbab: Cara mempertahankan H_c magnet motor kendaraan listrik (EV) di suhu kerja 150–180 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>motor traksi listrik bekerja di suhu 150–180 °C.</li>
    <li>pada Nd₂Fe₁₄B murni, anisotropi K₁ dan H_c turun tajam di suhu tinggi sehingga rentan terdemagnetisasi.</li>
    <li>mengganti sebagian Nd dengan disprosium (Dy) menaikkan K₁ dan mempertahankan H_c lebih besar di suhu kerja (meski sedikit mengorbankan B_r).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien suhu koersivitas β_Hc ≈ −0,5% hingga −0,6% per °C pada NdFeB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Demagnetisasi irreversibel terjadi jika medan balik di celah udara melampaui H_c(T_kerja).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu magnet NdFeB memiliki μ₀H_cJ = 1,5 T pada 20 °C dan koefisien suhu −0,55%/°C, pada suhu motor 170 °C (ΔT = +150 °C) koersivitasnya merosot tajam (model eksponensial: 1,5 × (1−0,0055)¹⁵⁰ ≈ 0,66 T — turun lebih dari separuh!). Latihan: Mengapa substitusi Dy menurunkan sedikit magnetisasi jenuh M_s Nd₂Fe₁₄B? (Kunci: karena momen ion 4f berat Dy berpasangan antiparalel/ferrimagnetik terhadap momen 3d Fe). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Risiko pasokan dan biaya Dy mendorong teknik difusi batas butir (grain boundary diffusion) agar pemakaian Dy minimal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat dasar Buku 31 Bab 10A (ion 4f) dengan aplikasi rekayasa kendaraan listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang motor listrik bersuhu 160 °C hanya memakai kurva B–H lembar data suhu ruang 20 °C.</p>
  </details>

  <details>
  <summary><h3>F. Fenomena Aftereffect Magnetik (Magnetic Viscosity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan konstanta viskositas S terhadap volume aktivasi termal V_act. Fokus subbab: Peluruhan logaritmik lambat magnetisasi M(t) = M₀ − S ln(t) di dekat medan koersivitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ketika medan balik mendekati H_c ditahan konstan, dinding domain atau nukleasi terus lepas perlahan akibat bantuan energi termal acak.</li>
    <li>magnetisasi meluruh menurut M(t) = M₀ − S ln(t).</li>
    <li>hal ini penting bagi stabilitas jangka panjang magnet permanen dan pita arsip.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S (koefisien viskositas magnetik), H_f = S / χ_irr (medan fluktuasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari H_f = k_B T / (μ₀ M_s V_act) diperoleh volume aktivasi pembalikan V_act.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah sampel mengalami peluruhan M sebesar 1,0% antara t = 10 s dan t = 100 s (1 dekade logaritma), maka antara 100 s dan 10.000 s (2 dekade) peluruhan tambahannya ialah 2,0%. Latihan: Berapa nilai perubahan M pada interval t = 10² s hingga t = 10⁶ s bila S = 0,4% per dekade ln (basis 10: 0,4 × 4 = 1,6%)? (Kunci: 1,6%). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Hukum logaritmik berlaku baik selama rentang distribusi penghalang energi cukup lebar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep stabilitas termal Arrhenius–Néel dari Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai M pada medan konstan tidak berubah seiring waktu setelah pulsa medan dihentikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Magnet Lunak vs Magnet Keras dan Aplikasi Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan parameter rekayasa dan mikrostruktur baja silikon, Permalloy, Alnico, ferit, SmCo, dan NdFeB.</p>

  <details>
  <summary><h3>A. Magnet Lunak: Baja Silikon, Permalloy, dan Nanokristalin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih bahan magnet lunak yang tepat berdasarkan frekuensi kerja (50 Hz vs 100 kHz). Fokus subbab: Kriteria desain μ tinggi, H_c sangat rendah, rugi inti kecil, dan resistivitas ρ besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>magnet lunak dirancang agar dinding domain meluncur bebas dengan H_c kurang dari 100 A/m.</li>
    <li>baja silikon berorientasi butir (GOES) menguasai transformator 50/60 Hz (B_s ≈ 2,0 T).</li>
    <li>Permalloy (Ni₈₀Fe₂₀, K₁ ≈ 0, λ_s ≈ 0) unggul pada perisai medan ultra-sensitif.</li>
    <li>nanokristalin Finemet &amp; ferit dipakai di frekuensi switching tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_c rendah, μ_r tinggi (10³–10⁵), ρ tinggi (menekan arus eddy).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: logam/baja untuk 50–400 Hz; nanokristalin/amorf untuk 1–50 kHz; ferit untuk lebih dari 50 kHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon 3% Si memiliki resistivitas ρ ≈ 4,8 × 10⁻⁷ Ω·m (~4,8× lebih besar dibanding besi murni 1,0×10⁻⁷ Ω·m), langsung memangkas rugi arus eddy hampir 5 kali lipat! Latihan: Mengapa Permalloy memiliki permeabilitas awal sangat tinggi (μ_i lebih dari 10⁴)? (Kunci: karena komposisi Ni₈₀Fe₂₀ meminimalkan baik anisotropi kristal K₁ ≈ 0 maupun magnetostriksi λ_s ≈ 0). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pengepresan mekanis atau pembengkokan baja lunak memperkenalkan dislokasi yang langsung menaikkan H_c dan merusak sifat lunaknya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan prinsip Bab 7C, 9C, 9E, dan 10C pada pemilihan material.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai baja transformator biasa 50 Hz untuk inti catu daya switching 100 kHz.</p>
  </details>

  <details>
  <summary><h3>B. Magnet Keras Generasi Pertama: Alnico dan Ferit Keras</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan B_r, H_c, dan (BH)_max antara Alnico dan ferit keramik. Fokus subbab: Mekanisme anisotropi bentuk Alnico vs harga murah dan stabilitas kimia ferit Sr/Ba.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alnico (Al–Ni–Co–Fe) mengandalkan anisotropi bentuk jarum besi-kobalt halus dalam matriks non-magnetik sehingga memiliki B_r tinggi (~1,2 T) dan stabilitas suhu prima (T_C ≈ 850 °C), namun H_c rendah (~50 kA/m).</li>
    <li>ferit keras (SrFe₁₂O₁₉ / BaFe₁₂O₁₉) adalah isolator oksida berharga sangat murah dengan H_c lebih baik (~250–300 kA/m) meski B_r rendah (~0,4 T).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alnico: (BH)_max ≈ 40–60 kJ/m³; Ferit keras: (BH)_max ≈ 25–35 kJ/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena H_c Alnico rendah, ia harus berbentuk batang panjang (rasio L/D besar) agar tidak terdemagnetisasi dirinya sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Akibat H_c ferit yang lebih tinggi dari Alnico, ferit tidak mudah hilang sifat magnetnya meski dicetak menjadi cakram tipis datar (seperti magnet speaker dan kulkas). Latihan: Sebutkan keunggulan utama magnet ferit keras dibanding magnet logam untuk aplikasi arus frekuensi tinggi atau lingkungan lembap. (Kunci: isolator listrik bebas arus eddy, tahan karat/korosi, dan sangat murah). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Secara massa produksi global, ferit keras tetap menjadi magnet permanen dengan tonase terbesar di dunia.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembanding menuju revolusi magnet tanah jarang Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Alnico memiliki koersivitas tinggi karena suhu Curie-nya paling tinggi (~850 °C).</p>
  </details>

  <details>
  <summary><h3>C. Magnet Tanah Jarang: SmCo₅, Sm₂Co₁₇, dan Nd₂Fe₁₄B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara SmCo (tahan suhu ekstrem) dan NdFeB (densitas energi tertinggi). Fokus subbab: Lompatan energi magnetik (BH)_max hingga 400–450 kJ/m³ melalui sinergi 3d–4f.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>magnet tanah jarang memadukan momen/T_C tinggi logam 3d (Fe, Co) dengan anisotropi magnetokristalin 4f raksasa (Sm, Nd).</li>
    <li>SmCo (T_C ≈ 720–820 °C) bertahan di lingkungan ekstrem hingga 300–500 °C tanpa korosi.</li>
    <li>Nd₂Fe₁₄B (T_C ≈ 312 °C) memegang rekor dunia (BH)_max ≈ 400–450 kJ/m³ namun rentan oksidasi sehingga wajib dilapisi Ni–Cu–Ni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nd₂Fe₁₄B: B_r ≈ 1,2–1,45 T, (BH)_max ≈ 300–450 kJ/m³; Sm₂Co₁₇: (BH)_max ≈ 200–250 kJ/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Volume magnet yang dibutuhkan untuk menghasilkan fluks udara yang sama berbanding terbalik dengan (BH)_max!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengganti magnet ferit (BH)_max = 32 kJ/m³ dengan NdFeB (BH)_max = 384 kJ/m³, volume magnet dapat diperkecil hingga 384 / 32 = 12 kali lebih kompak! Latihan: Jika sebuah motor dirgantara bekerja pada suhu 250 °C, magnet tanah jarang mana yang lebih tepat (SmCo atau NdFeB standar)? (Kunci: SmCo, karena T_C ≈ 720–820 °C jauh di atas NdFeB ~312 °C). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Ketahanan korosi dan pasokan unsur tanah jarang memotivasi riset magnet bebas tanah jarang (FeNi, MnAl).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan gambaran sinergi 3d–4f dari Buku 31 Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Nd₂Fe₁₄B dapat digunakan pada suhu 400 °C hanya karena (BH)_max-nya terbesar.</p>
  </details>

  <details>
  <summary><h3>D. Titik Kerja Sirkuit Magnet Permanen dan Garis Beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung volume minimum magnet permanen untuk menghasilkan medan B_g pada celah udara. Fokus subbab: Keseimbangan energi medan celah udara V_g B_g² / (2 μ₀) = (1/2) V_m |B_m H_m|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ketika magnet permanen membentuk sirkuit dengan celah udara bervolume V_g dan medan target B_g, hukum Ampère (H_m L_m + H_g L_g = 0) dan fluks (B_m A_m = B_g A_g) menetapkan titik kerja (B_m, H_m) di kuadran kedua.</li>
    <li>volume magnet V_m mencapai nilai paling kecil jika titik kerja tepat di (BH)_max!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_m,min = (B_g² V_g) / [μ₀ (BH)_max].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk efisiensi optimal, rasio panjang L_m / A_m dipilih sesuai garis beban (load line) titik (BH)_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menciptakan medan B_g = 0,50 T dalam celah udara V_g = 1,0 × 10⁻⁵ m³ (10 cm³) memakai NdFeB dengan (BH)_max = 350 kJ/m³, volume minimum magnet ialah V_m,min = (0,25 × 10⁻⁵) / (4π×10⁻⁷ × 3,5×10⁵) ≈ 5,68 × 10⁻⁶ m³ (5,7 cm³!). Latihan: Berapa volume minimum magnet (dalam cm³) jika diganti ferit keras ber-(BH)_max = 32 kJ/m³? (Kunci: ≈ 62,2 cm³ — 11× lebih besar!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Kebocoran fluks magnetik di luar celah udara umumnya menambah kebutuhan volume 20–50% di desain nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan besaran (BH)_max Bab 1E pada perancangan perangkat keras nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih magnet sembarang ukuran tanpa menyesuaikan garis beban terhadap titik (BH)_max.</p>
  </details>

  <details>
  <summary><h3>E. Perekaman Magnetik dan Transisi Menuju Spintronika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan langsung antara koersivitas, stabilitas K·V, dan ukuran bit. Fokus subbab: Prinsip penulisan/pembacaan bit magnetik domain tunggal dan batas densitas data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>media hard disk modern terdiri atas butiran nano magnetik tegak lurus (PMA) ber-koersivitas tinggi.</li>
    <li>head tulis membalikkan arah M butiran tertentu untuk menyimpan 0 atau 1.</li>
    <li>head baca magnetoresistif (GMR/TMR) mendeteksi medan nyasar di atas batas domain.</li>
    <li>seluruh teknologi ini bergantung pada kendali H_c dan anisotropi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Densitas areal penyimpanan (~1 Tbit/in²), energi stabilitas Δ = K V / (k_B T) ≥ 60.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Heat-Assisted Magnetic Recording (HAMR) memanaskan bit sebentar mendekati T_C saat menulis agar H_c turun sementara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada densitas 1 Tbit/in² (~1,55 × 10¹⁵ bit/m²), luas satu bit magnetik hanya ~645 nm² (sekitar 25 nm × 25 nm) yang berisi puluhan butiran nano feromagnetik! Latihan: Mengapa media HAMR dipanaskan sementara saat proses penulisan bit data? (Kunci: karena media FePt ber-K tinggi memiliki H_c di atas kemampuan head tulis di suhu ruang, sehingga pemanasan sesaat menurunkan H_c sementara). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Detail transport elektron tergantung-spin (GMR/TMR/STT) dibahas tuntas pada Buku 36 (Spintronika).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan aplikasi dari feromagnetisme ke penyimpanan data digital.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu bit hard disk modern disimpan oleh tepat satu atom besi tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Dinamika Magnetisasi: Persamaan Landau–Lifshitz–Gilbert (LLG)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan persamaan gerak presesi dan redaman spin yang mendasari FMR dan simulasi mikromagnetik.</p>

  <details>
  <summary><h3>A. Presesi Larmor Tanpa Redaman dalam Medan Efektif H_eff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi sudut presesi dan periode pembalikan magnetisasi. Fokus subbab: Persamaan torsi dM/dt = −γ μ₀ (M × H_eff) menjaga panjang vektor |M| tetap konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>momen magnetik yang tidak sejajar medan efektif H_eff tidak langsung jatuh sejajar melainkan berpresesi mengelilingi H_eff pada frekuensi sudut ω₀ = γ μ₀ H_eff.</li>
    <li>karena (M × H_eff) selalu tegak lurus M, maka d(|M|²)/dt = 0 (besar magnetisasi lestari!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ = g e / (2 m_e) ≈ 1,761 × 10¹¹ rad/(s·T) (untuk g = 2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>γ μ₀ ≈ 2,21 × 10⁵ m/(A·s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam medan efektif B_eff = 1,0 T, elektron berpresesi dengan frekuensi ω₀ = 1,761 × 10¹¹ rad/s atau f₀ = ω₀/(2π) ≈ 28,0 GHz (periode hanya ~35,7 pikodetik!). Latihan: Hitung periode presesi (dalam ps) jika medan efektif lokal ialah B_eff = 0,50 T. (Kunci: ≈ 71,4 ps). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas cakupan</h4>
  <p>Medan efektif total H_eff merupakan turunan fungsional energi bebas: H_eff = −(1/μ₀) δE / δM (mencakup H_ext, H_A, H_d, H_ex).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani presesi Larmor atom tunggal (Buku 31) ke vektor magnetisasi kolektif M.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira vektor M jatuh lurus menuju medan H tanpa berputar melingkar (presesi).</p>
  </details>

  <details>
  <summary><h3>B. Suku Redaman Gilbert dan Waktu Pembalikan Magnetisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh konstanta redaman Gilbert α terhadap waktu relaksasi τ_rel. Fokus subbab: Penambahan suku disipasi (α / M_s) M × dM/dt agar M akhirnya sejajar H_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>untuk memungkinkan magnetisasi benar-benar berpindah ke arah energi terendah H_eff, Gilbert menambahkan torsi redaman viskos proporsional terhadap α: dM/dt = −γ μ₀ (M × H_eff) + (α / M_s) (M × dM/dt).</li>
    <li>parameter α tak berdimensi berkisar ~10⁻⁴ (YIG) hingga ~10⁻² (Permalloy/Fe).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α (parameter redaman Gilbert tanpa satuan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu relaksasi amplitudo sudut kecil: τ_rel ≈ 1 / (α ω₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada film Permalloy (α ≈ 0,01) dengan frekuensi presesi f₀ = 10 GHz (ω₀ ≈ 6,28×10¹⁰ rad/s), waktu relaksasinya ialah τ_rel ≈ 1 / (0,01 × 6,28×10¹⁰) ≈ 1,6 ns! Latihan: Jika digunakan isolator YIG ber-redaman ultra-rendah (α = 10⁻⁴) pada ω₀ yang sama, berapa lama τ_rel-nya? (Kunci: ≈ 160 ns — 100× lebih lama!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada logam transisi, sumber utama α ialah hamburan elektron konduksi dengan kopling spin-orbit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan lebar garis penyerapan resonansi FMR pada Bab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai redaman α besar selalu bagus (padahal untuk osilator spin-torque dan transmisi magnon justru dibutuhkan α sekecil mungkin).</p>
  </details>

  <details>
  <summary><h3>C. Medan Efektif Total dan Torsi Spin-Transfer (Konsep Ringkas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan suku-suku dalam persamaan energi total yang menggerakkan simulasi domain. Fokus subbab: Empat komponen H_eff standar mikromagnetik ditambah pendorong arus terpolarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dalam kode mikromagnetik standar (seperti MuMax3 atau OOMMF), medan efektif ialah jumlah H_ext + H_d (demagnetisasi) + H_A (anisotropi) + H_ex (pertukaran (2A_ex / μ₀M_s) ∇²m).</li>
    <li>menambahkan torsi dari arus listrik terpolarisasi spin memungkinkan pembalikan bit tanpa medan magnet luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_ex = [2 A_ex / (μ₀ M_s²)] ∇²M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah waktu integrasi numerik LLG umumnya di kisaran femtodetik hingga pikodetik agar stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gradien kelengkungan magnetisasi ∇²m = 1 / (10 nm)² = 10¹⁶ m⁻² pada besi (2A_ex / μ₀M_s ≈ 2,46×10⁻¹⁷ T·m²), maka medan efektif pertukaran lokal mencapai μ₀H_ex ≈ 0,246 T! Latihan: Hitung μ₀H_ex jika jari-jari kelengkungan diperkecil menjadi 5 nm (∇²m = 4×10¹⁶ m⁻²). (Kunci: ≈ 0,984 T). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Rincian perangkat STT-MRAM dan spin-orbit torque (SOT) dibahas lebih lanjut pada Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan panjang pertukaran Bab 8E langsung ke persamaan gerak dinamis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku medan demagnetisasi H_d yang bersifat non-lokal dan paling berat dihitung di komputer.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan Dinding Domain dan Batas Walker Breakdown</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung mobilitas dinding domain dan menjelaskan fenomena Walker breakdown. Fokus subbab: Hubungan kecepatan v_DW = μ_DW H hingga kecepatan puncak sebelum gerak berosilasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>saat medan magnet kecil diterapkan sepanjang sumbu mudah, dinding domain meluncur dengan kecepatan linier v_DW = (γ Δ / α) μ₀ H.</li>
    <li>tetapi jika medan melewati medan kritis Walker H_W, magnetisasi di dalam dinding mulai berpresesi sehingga dinding tersendat-sendat dan kecepatan rata-ratanya anjlok (Walker breakdown)!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_DW = γ Δ / α (mobilitas), H_W (medan Walker breakdown).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di bawah H_W, redaman α kecil justru membuat dinding melaju jauh lebih cepat!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan parameter dinding Δ = 10 nm dan redaman α = 0,02, mobilitas dinding ialah μ_DW ≈ (1,76×10¹¹ × 10⁻⁸) / 0,02 = 8,8 × 10⁴ m/(s·T); pada medan 1 mT, kecepatan mencapai ≈ 88 m/s! Latihan: Bila medan dinaikkan menjadi 2 mT (masih di bawah H_W), berapa kecepatan dinding domainnya? (Kunci: ≈ 176 m/s). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada kawat antiferomagnetik (Buku 33), tidak ada Walker breakdown klasik sehingga dinding dapat melaju hingga ribuan m/s.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dinamika LLG dengan kecepatan operasi memori racetrack.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan dinding domain selalu naik lurus tanpa batas saat medan H terus diperbesar.</p>
  </details>

  <details>
  <summary><h3>E. Demagnetisasi Ultra-Cepat Femtodetik oleh Pulsa Laser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rezim dinamika GHz (LLG) dari dinamika laser THz/femtodetik. Fokus subbab: Penemuan Beaurepaire (1996): runtuhnya magnetisasi nikel dalam waktu kurang dari 1 ps.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>penembakan pulsa laser femtodetik (energi optik ke elektron) pada film tipis nikel menyebabkan magnetisasi anjlok lebih dari 50% hanya dalam ~200–500 fs — jauh lebih cepat dari waktu relaksasi spin-kisi tradisional.</li>
    <li>fenomena ini menjadi dasar riset switching magnetik ultra-cepat berbasis cahaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_demag ≈ 100–500 fs (1 fs = 10⁻¹⁵ s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model tiga-suhu (3TM) memisahkan suhu elektron (T_e), kisi fonon (T_l), dan sistem spin (T_s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waktu demagnetisasi 200 fs sekitar 8.000 kali lebih cepat daripada waktu relaksasi Gilbert nanodetik (~1,6 ns) pada film tipis logam! Latihan: Berapa perbandingan 1,0 ns terhadap 250 fs? (Kunci: 4.000× lebih cepat). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Mekanisme mikroskopik pasti transfer momentum sudut dalam sub-pikodetik masih menjadi topik riset aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab dinamika magnetisasi dengan batas terdepan fisika eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas kecepatan pembalikan spin selalu dikunci oleh waktu presesi GHz (~100 ps).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Metode Pencitraan Domain dan Karakterisasi Feromagnetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik laboratorium untuk memvisualisasikan domain Bloch/Néel serta mengukur M_s, H_c, dan FMR.</p>

  <details>
  <summary><h3>A. Mikroskopi Efek Kerr Magneto-Optik (MOKE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan konfigurasi MOKE polar, longitudinal, dan transversal. Fokus subbab: Rotasi polarisasi cahaya terpantul akibat magnetisasi permukaan untuk melihat domain real-time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ketika cahaya terpolarisasi linier memantul dari permukaan feromagnetik, bidang polarisasinya berputar sedikit (sudut Kerr θ_K ~ 0,01°–1°) sebanding dengan magnetisasi permukaan.</li>
    <li>konfigurasi polar peka pada M_z (tegak lurus), sedangkan longitudinal peka pada M_∥ (dalam bidang).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ_K (sudut rotasi Kerr), resolusi spasial terbatas difraksi cahaya (~0,3–0,5 μm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MOKE juga dapat mengukur loop histeresis lokal film tipis nanometer dengan sangat cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eksperimen pembalikan domain dengan pulsa medan, kamera MOKE kecepatan tinggi merekam laju gerak dinding domain secara langsung hingga ratusan m/s. Latihan: Jika suatu film tipis bermagnetisasi tegak lurus bidang (PMA), konfigurasi MOKE mana yang paling tepat dipakai? (Kunci: MOKE polar). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Kedalaman penetrasi cahaya di logam hanya ~10–30 nm sehingga MOKE peka permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan secara langsung pergerakan dinding domain Bab 8 dan efek Barkhausen Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mikroskop optik biasa tanpa polarisator dapat melihat batas domain magnetik.</p>
  </details>

  <details>
  <summary><h3>B. Resonansi Feromagnetik (FMR) dan Persamaan Kittel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi FMR film tipis in-plane menggunakan rumus Kittel. Fokus subbab: Penentuan akurat M_s, anisotropi K_eff, dan redaman Gilbert α dari serapan gelombang mikro.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada resonansi feromagnetik (FMR), medan efektif internal menggeser frekuensi resonansi menurut persamaan Kittel.</li>
    <li>untuk film tipis bermagnetisasi sejajar bidang (N_⊥ = 1, N_∥ = 0), berlaku ω_0 = γ √[μ₀ H (μ₀ H + μ₀ M_eff)].</li>
    <li>lebar garis ΔH terhadap frekuensi ω memberi langsung parameter redaman Gilbert α!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_0 = γ √[μ₀ H (μ₀ H + μ₀ M_eff)], ΔH(ω) = ΔH₀ + 2 α ω / (γ μ₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kemiringan garis lurus grafik ΔH vs frekuensi memberi nilai α secara bebas dari efek ketidakseragaman sampel (ΔH₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk film tipis Permalloy (μ₀M_eff = 1,0 T) dalam medan luar sejajar bidang μ₀H = 0,10 T, diperoleh √(0,10 × 1,10) ≈ 0,332 T → frekuensi FMR f_0 ≈ 28 × 0,332 ≈ 9,3 GHz! Latihan: Hitung f_0 (dalam GHz) untuk film tipis tersebut bila medan dinaikkan menjadi μ₀H = 0,30 T. (Kunci: √(0,30×1,30) ≈ 0,624 T → ≈ 17,5 GHz). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Bentuk elipsoida lain menggunakan faktor demagnetisasi N_x, N_y, N_z penuh di dalam akar kuadrat Kittel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukur langsung parameter α persamaan LLG Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus EPR sederhana ω = γ B untuk film tipis feromagnetik tanpa suku demagnetisasi M_eff.</p>
  </details>

  <details>
  <summary><h3>C. Mikroskopi Gaya Magnetik (MFM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan citra topografi (tapak dekat) dari citra gaya magnetik (lift mode). Fokus subbab: Pemindaian ujung cantilever AFM berlapis logam magnetik di atas sampel untuk resolusi puluhan nm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MFM bekerja dalam dua lintasan: lintasan pertama merekam topografi permukaan, lalu lintasan kedua mengangkat ujung magnetik setinggi ~20–100 nm di atas permukaan (lift mode) sehingga gaya van der Waals lenyap dan pergeseran fasa osilasi hanya memetakan gradien medan nyasar d²B_z/dz² dari dinding domain dan bit magnetik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi lateral ≈ 20–50 nm, lift height ≈ 30–100 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran fasa Δφ ∝ −Q/k × ∂F_z/∂z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemetaan bit hard disk modern berjarak 40 nm, MFM dapat langsung membedakan jalur bit 0 dan 1 berwarna terang-gelap dari tanda gradien gaya tarik-tolak kutubnya. Latihan: Mengapa ujung MFM harus diangkat pada lintasan kedua (lift mode)? (Kunci: untuk memisahkan gaya magnetik jarak jauh dari gaya atomik van der Waals jarak pendek topografi). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Medan nyasar dari ujung MFM sendiri dapat mengganggu atau membalik dinding domain pada sampel sangat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi MOKE untuk resolusi nanometer di bawah batas difraksi optik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MFM mengukur langsung besar vektor M di dalam sampel (padahal mengukur gradien gaya kutub permukaan).</p>
  </details>

  <details>
  <summary><h3>D. Mikroskopi Elektron Lorentz dan Holografi Elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kemampuan resolusi ~1–10 nm untuk membedakan dinding Bloch vs Néel. Fokus subbab: Pembelokan berkas elektron transmisi (TEM) oleh gaya Lorentz v × B di dalam film tipis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>berkas elektron berenergi tinggi yang menembus film tipis magnetik mengalami gaya Lorentz tegak lurus terhadap induksi magnetik B di dalam sampel.</li>
    <li>mode Fresnel memperlihatkan garis terang-gelap tepat di posisi dinding domain, memungkinkan pemetaan arah spin di dalam dinding Bloch, Néel, dan skyrmion.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δθ_L = (e λ / h) × ∫ B_⊥ dz (sudut pembelokan Lorentz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya dapat digunakan pada sampel sangat tipis (≤ 100 nm) agar transparan terhadap elektron TEM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk film besi setebal 50 nm (μ₀M_s = 2,15 T), sudut defleksi elektron 200 keV (~2,5 pm) hanya sekitar Δθ_L ≈ (1,602×10⁻¹⁹ × 2,5×10⁻¹² / 6,626×10⁻³⁴) × (2,15 × 5×10⁻⁸) ≈ 65 μrad (kecil namun sangat jelas pada lensa TEM defokus!). Latihan: Bila tebal film digandakan dari 50 nm ke 100 nm pada B yang sama, bagaimana besar sudut defleksi Δθ_L? (Kunci: 2× lebih besar, ≈ 130 μrad). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Medan lensa objektif TEM biasa (~2 T) harus dimatikan (mode Lorentz) agar tidak menghapus domain asli sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara visual struktur dinding domain Bab 8B–8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mematikan medan objektif standar TEM saat hendak melihat domain magnetik asli.</p>
  </details>

  <details>
  <summary><h3>E. Metode Magnetisasi Loop Tertutup (Hysteresisgraph / B–H Tracer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa magnet keras masif diukur tanpa celah udara. Fokus subbab: Pengukuran presisi loop B–H magnet permanen masif menggunakan elektromagnet yokes tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>bila magnet keras diukur dalam ruang terbuka, medan demagnetisasi sendiri (H_d = −N_d M) merusak bentuk kurva B–H kuadran kedua.</li>
    <li>hysteresisgraph menjepit balok magnet rapat di antara dua kutub baja lunak (sirkuit tertutup, N_d ≈ 0) sehingga kumparan B dan probe Hall mengukur langsung H_internal dan B intrinsik untuk sertifikasi (BH)_max.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_d ≈ 0 dalam sirkuit tertutup; pengukuran simultan B(t) dan H(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan sapuan medan dijaga lambat agar arus eddy tidak menggelembungkan luas loop semu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran balok NdFeB di udara terbuka tanpa koreksi N_d akan memberi remanensi semu jauh di bawah 1,3 T, padahal nilai intrinsik di hysteresisgraph adalah 1,35 T. Latihan: Mengapa laju sapuan dH/dt harus lambat saat menguji balok baja magnet lunak pada B–H tracer? (Kunci: untuk mencegah rugi arus eddy yang memperlebar loop histeresis semu). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada magnet berkoersivitas sangat tinggi (lebih dari 2 T), kutub besi hysteresisgraph ikut jenuh sehingga pengukuran berpindah ke pulse-field magnetometer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kurva kuadran kedua Bab 9D ke sertifikasi industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur magnet batang pendek langsung di VSM tanpa mengoreksi faktor demagnetisasi N_d.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terpadu Rekayasa Magnet Keras dan Lunak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan seluruh rumus Buku 32 dalam lima skenario rekayasa nyata dari transformator hingga motor listrik EV.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Analisis Rugi Inti Transformator Distribusi 50 Hz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan rumus P_h dan P_e untuk mengoptimalkan desain inti transformator. Fokus subbab: Menghitung total rugi daya inti (histeresis + arus eddy) untuk baja silikon 0,30 mm vs 0,50 mm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah transformator distribusi memiliki volume inti V = 0,04 m³, massa 306 kg (ρ_m = 7.650 kg/m³), B_m = 1,5 T, f = 50 Hz, luas loop w_h = 150 J/m³, dan resistivitas ρ = 4,8×10⁻⁷ Ω·m.</li>
    <li>bandingkan rugi arus eddy antara laminasi d = 0,50 mm dan d = 0,30 mm.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_h = f V w_h; P_e = (π² / 6) V f² B_m² d² / ρ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total rugi inti P_core = P_h + P_e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P_h = 50 × 0,04 × 150 = 300 W. Untuk d = 0,50 mm (5×10⁻⁴ m): P_e = 1,645 × 0,04 × 2.500 × 2,25 × 2,5×10⁻⁷ / 4,8×10⁻⁷ ≈ 193 W → total 493 W. Pada d = 0,30 mm, P_e turun (0,3/0,5)² = 0,36× menjadi ≈ 69 W → total turun ke 369 W (hemat 124 W terus-menerus!). Latihan: Berapa energi listrik (kWh) yang dihemat per tahun (8.760 jam) oleh penurunan rugi 124 W tersebut? (Kunci: 0,124 × 8.760 ≈ 1.086 kWh/tahun per trafo!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada baja berorientasi butir nyata, faktor anomali rugi berlebih (excess loss) menambah ~20–30% akibat gerak cepat dinding domain.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 9C, 9E, dan 11A ke kasus teknik kelistrikan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menipiskan laminasi akan memangkas rugi histeresis P_h sebesar d² (hanya P_e yang turun!).</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Dimensi Dinding Bloch dan Kritis Domain Tunggal SmCo₅</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan seluruh skala panjang mikromagnetik bahan keras ekstrem vs bahan lunak. Fokus subbab: Menghitung δ_W, γ_W, r_SD, dan l_ex untuk magnet tahan suhu tinggi SmCo₅.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SmCo₅ memiliki A_ex ≈ 12 pJ/m, K₁ ≈ 17 MJ/m³, dan μ₀M_s ≈ 1,05 T (M_s ≈ 8,36×10⁵ A/m).</li>
    <li>hitung ketebalan dinding δ_W, energi dinding γ_W, panjang pertukaran l_ex, dan jari-jari domain tunggal r_SD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_W = π √(A_ex / K₁); γ_W = 4 √(A_ex K₁); l_ex = √(2 A_ex / μ₀ M_s²); r_SD ≈ 9 γ_W / (μ₀ M_s²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua konstanta dalam SI (J/m, J/m³, T, A/m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: δ_W = π √(12×10⁻¹² / 1,7×10⁷) ≈ 2,64 nm (~5 jarak sel satuan — sangat tipis!). γ_W = 4 √(12×10⁻¹² × 1,7×10⁷) ≈ 57 mJ/m². l_ex = √(24×10⁻¹² / 8,78×10⁵) ≈ 5,2 nm. Latihan: Hitung perkiraan r_SD (dalam nm) untuk SmCo₅ menggunakan γ_W = 57 mJ/m² dan μ₀M_s² = 8,78 × 10⁵ J/m³. (Kunci: ≈ 584 nm ≈ 0,58 μm). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada kenyataannya, energi dinding kristal SmCo₅ begitu besar sehingga cacat setebal 2 nm saja sanggup menjepit dinding.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh skala panjang Bab 8B, 8D, dan 8E pada satu material konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan satuan pJ/m (10⁻¹²) dan MJ/m³ (10⁶) saat menarik akar kuadrat.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Perancangan Sirkuit Magnet Celah Udara Motor Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara kuantitatif mengapa EV memakai NdFeB meski harganya jauh lebih mahal. Fokus subbab: Membandingkan massa dan volume magnet antara NdFeB dan ferit keras untuk fluks udara identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah rotor motor membutuhkan celah udara bervolume V_g = 2,0 × 10⁻⁵ m³ (20 cm³) pada rapat fluks B_g = 0,80 T.</li>
    <li>bandingkan volume minimum magnet jika memakai NdFeB ((BH)_max = 360 kJ/m³) vs ferit keras ((BH)_max = 32 kJ/m³).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_m,min = (B_g² V_g) / [μ₀ (BH)_max].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan faktor kebocoran fluks 1,35 untuk estimasi realistis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi celah udara adalah (0,64 × 2×10⁻⁵) / (4π×10⁻⁷) ≈ 10,19 J (kali 2 = 20,4 J untuk μ₀(BH)_max); untuk NdFeB (360 kJ/m³), V_m,min = 10,19 / 360.000 ≈ 28,3 cm³ (×1,35 ≈ 38 cm³, ~290 gram!). Sebaliknya ferit (32 kJ/m³) membutuhkan 318 cm³ (×1,35 ≈ 430 cm³, ~2,15 kg!). Latihan: Hitung volume minimum ideal (tanpa faktor bocor) untuk Sm₂Co₁₇ dengan (BH)_max = 220 kJ/m³. (Kunci: ≈ 46,3 cm³). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada motor berkecepatan tinggi, volume magnet besar seperti ferit menaikkan inersia rotor dan ukuran stator.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter (BH)_max Bab 11C–D ke desain efisiensi mobil listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor kebocoran fluks (leakage) di luar celah udara saat menentukan ukuran akhir magnet.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Menaksir Parameter Pertukaran dari Kurva Bloch &amp; T_C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan konsistensi nilai J_ex yang diekstrak dari model Weiss vs neutron inelastis. Fokus subbab: Uji silang nilai integral pertukaran J_ex dari dua metode berbeda: suhu Curie vs dispersi magnon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>untuk kristal kubus sederhana S = 1, a = 3,0 Å, z = 6: dari eksperimen neutron didapat kekakuan magnon D = 200 meV·Å².</li>
    <li>dari teori Weiss didapat T_C = 300 K.</li>
    <li>hitung J_ex dari kedua rumus lalu jelaskan mengapa hasilnya berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari magnon: J_ex = D / (2 S a²); dari Weiss: J_ex = 3 k_B T_C / [2 z S(S+1)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan k_B T_C = 300 × 0,08617 ≈ 25,85 meV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari dispersi magnon: J_ex = 200 / (2 × 1 × 9) ≈ 11,1 meV. Dari model Weiss: J_ex = 3 × 25,85 / (2 × 6 × 2) ≈ 3,23 meV! Perbedaan besar ini menegaskan taksiran T_C Weiss kasar selalu menaksir terlalu tinggi sehingga menghasilkan J_ex yang tampak jauh lebih kecil untuk T_C tertentu. Latihan: Hitung nilai J_ex (meV) dari dispersi magnon jika D = 280 meV·Å², S = 1, dan a = 2,87 Å. (Kunci: 280 / (2 × 8,24) ≈ 17,0 meV). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Dalam struktur bcc/fcc nyata, interaksi tetangga kedua (J₂) juga ikut berkontribusi pada D dan T_C.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan secara langsung Bab 2D (Weiss) dengan Bab 6A (Magnon).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharuskan nilai J_ex dari taksiran medan rata-rata tepat sama dengan J_ex neutron inelastis.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus 5: Uji Stabilitas Retensi Suhu 85 °C pada Sel MRAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai dampak kenaikan suhu operasi dari 25 °C (300 K) ke 85 °C (358 K) terhadap waktu retensi. Fokus subbab: Menghitung ambang Δ = K_eff V / (k_B T) agar chip memori tidak kehilangan data di suhu kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah sel bit STT-MRAM dirancang memiliki faktor stabilitas Δ = 60 pada suhu ruang 300 K (retensi sangat aman).</li>
    <li>hitung penurunan Δ ketika chip memanas ke suhu industri 85 °C (358 K) dan perkiraan waktu retensi barunya (τ₀ = 10⁻⁹ s).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ(T) = Δ(300 K) × (300 / T) (jika K_eff dianggap tetap); τ = τ₀ exp(Δ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ln(τ) = ln(10⁻⁹) + Δ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 358 K, Δ turun menjadi 60 × (300 / 358) ≈ 50,3; waktu retensinya turun dari 10⁻⁹ exp(60) ≈ 3,6 × 10⁹ tahun menjadi 10⁻⁹ exp(50,3) ≈ 2,2 × 10⁵ tahun (masih sangat aman, jauh lebih dari 10 tahun!). Latihan: Bila Δ pada 300 K hanya 45 (batas marginal), berapa Δ baru pada 358 K dan berapa tahun retensinya? (Kunci: Δ ≈ 37,7; τ ≈ 10⁻⁹ exp(37,7) ≈ 2,4 × 10⁷ s ≈ 0,76 tahun — gagal spesifikasi 10 tahun!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada kenyataannya K_eff juga ikut menurun terhadap suhu sehingga penurunan Δ lebih tajam daripada rasio 300/T saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas termal Arrhenius–Néel Bab 10D dengan spesifikasi chip semikonduktor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji retensi memori hanya pada suhu ruang 25 °C tanpa memperhitungkan panas kerja prosesor 85 °C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Katalog Miskonsepsi Populer tentang Feromagnetisme</h2></summary>

<p><strong>Catatan:</strong> Bab ini membongkar lima salah kaprah umum yang sering dijumpai pada buku dasar maupun klaim rekayasa.</p>

  <details>
  <summary><h3>A. Miskonsepsi: Feromagnetisme Disebabkan Gaya Dipol Magnetik Antar Atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan peran eksklusif interaksi pertukaran kuantum (prinsip Pauli + Coulomb). Fokus subbab: Pembuktian ulang bahwa gaya dipol terlalu lemah ~10.000 kali dibanding T_C besi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>gaya dipol–dipol klasik antar dua atom besi hanya setara suhu kurang dari 0,1 K, sehingga tidak mungkin menahan spin tetap sejajar di suhu ruang 300 K apalagi 1.043 K.</li>
    <li>feromagnetisme murni disebabkan interaksi pertukaran elektrostatis kuantum yang mematuhi prinsip larangan Pauli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi dipol (~10⁻⁵ eV) vs energi pertukaran (~10⁻²–10⁻¹ eV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Medan molekuler Weiss B_mol ≈ 1.550 T hanya mungkin berasal dari mekanika kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan 1.043 K (energi T_C besi) dengan 0,023 K (energi dipol dua atom 1 μ_B berjarak 0,3 nm) memperlihatkan kesenjangan 45.000 kali lipat! Latihan: Jika suatu bahan memiliki suhu Curie T_C = 300 K, berapa energi termal karakteristik k_B T_C dalam meV? (Kunci: ≈ 25,9 meV). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Meski lemah pada skala atom, interaksi dipol jarak jauh tetap berperan penting pada skala makroskopik untuk membentuk domain magnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi konseptual dari Buku 31 Bab 18C hingga Bab 4 Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis di laporan bahwa elektron-elektron tetangga besi saling tarik-menarik seperti magnet batang kecil.</p>
  </details>

  <details>
  <summary><h3>B. Miskonsepsi: Semua Besi atau Baja Selalu Bersifat Magnet Permanen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa paku besi tertarik magnet namun tidak bisa menjadi magnet permanen kuat. Fokus subbab: Perbedaan tajam antara besi lunak (banyak domain acak, H_c rendah) dan magnet keras (H_c tinggi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>paku besi biasa memiliki μ_r sangat besar sehingga mudah dimagnetisasi di dekat magnet.</li>
    <li>tetapi karena koersivitas H_c sangat rendah (~50–100 A/m), begitu magnet luar dijauhkan, medan demagnetisasi sendiri langsung mengembalikan domain menjadi acak sehingga remanensinya jatuh hampir nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besi lunak: H_c ~ 0,1 kA/m; NdFeB keras: H_c ~ 1.500 kA/m (15.000× lebih tinggi!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Yang membedakan besi lunak dari magnet keras bukanlah nilai M_s, melainkan besar H_c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Besi murni justru memiliki M_s lebih tinggi (2,15 T) dibandingkan magnet NdFeB terkuat (1,61 T), tetapi besi murni mustahil dijadikan magnet permanen tipis karena koersivitasnya sangat kecil. Latihan: Mengapa magnet neodymium dapat dibuat setipis koin namun tetap bermagnetisasi kuat tanpa kehilangan sifatnya? (Kunci: karena koersivitas H_cJ-nya jauh melampaui medan demagnetisasi N_d M_s sendiri). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Baja karbon tinggi yang dikeraskan (diquench) memiliki tegangan sisa yang menaikkan H_c menjadi magnet permanen lemah.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan Bab 11A vs 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahan dengan M_s paling tinggi otomatis menghasilkan magnet permanen terkuat.</p>
  </details>

  <details>
  <summary><h3>C. Miskonsepsi: Magnet Permanen Kehilangan Energinya Setelah Dipakai Lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan asal energi listrik yang keluar dari generator listrik bermagnet permanen. Fokus subbab: Klarifikasi hukum kekekalan energi: magnet bekerja sebagai pegas medan, bukan baterai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>medan magnet statis dari magnet permanen tidak melakukan usaha dan tidak habis terpakai saat menempel di kulkas.</li>
    <li>pada generator listrik, energi yang diubah menjadi arus listrik berasal dari energi mekanik putaran rotor (air/angin/mesin), sementara magnet hanya menjadi perantara medan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya statis F menahan kulkas tanpa transfer daya (P = F · v = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penurunan kekuatan magnet seiring waktu hanya terjadi akibat suhu melewati batas, medan balik melebihi H_c, korosi, atau benturan mekanis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah magnet NdFeB yang disimpan rapi pada suhu ruang tanpa korosi dan jauh dari medan balik hanya meluruh sangat kecil (~0,1–0,5% per dekade lewat viskositas termal Bab 10F). Latihan: Dari mana asal energi listrik dalam dinamo sepeda bermagnet permanen? (Kunci: dari usaha mekanik kayuhan kaki pengendara melawan gaya Lorentz). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada suhu sangat tinggi mendekati T_C, tatanan spin rusak namun sebagian sifat dapat dipulihkan jika dimagnetisasi ulang setelah dingin.</p>

  <h4>Keterkaitan</h4>
  <p>Meluruskan salah kaprah sehari-hari tentang mesin gerak abadi bermagnet.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira magnet kulkas menempel karena membakar energi magnetik internalnya perlahan.</p>
  </details>

  <details>
  <summary><h3>D. Miskonsepsi: Satu Domain Magnetik Sama dengan Satu Butir Kristal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa satu kristal tunggal besar tetap mengandung ribuan domain magnetik. Fokus subbab: Membedakan struktur kristalografis (grain/butir) dari struktur magnetik (domain).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>butir kristal (grain) ditentukan oleh orientasi kisi atom saat pembekuan logam.</li>
    <li>domain magnetik ditentukan oleh minimisasi energi magnetostatik dan dinding domain.</li>
    <li>satu butir berukuran 100 μm memuat ratusan domain, sedangkan pada nanokristalin 10 nm satu domain justru meliputi banyak butir sekaligus (efek Herzer).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grain (kristalografi) vs Domain (magnetik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya ketika ukuran butir mendekati diameter kritis domain tunggal (D ~ D_SD) satu butir bertepatan berisi tepat satu domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada magnet NdFeB komersial berbutir ~3 μm, ukuran ini mendekati skala domain tunggal efektif sehingga satu butir idealnya bekerja sebagai satu domain terisolasi. Latihan: Di bawah panjang pertukaran l_ex (~10 nm pada Finemet), apakah satu domain lebih besar atau lebih kecil daripada satu butir kristal? (Kunci: jauh lebih besar, merangkul banyak butir sekaligus). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Batas butir sering berperan sebagai titik pinning yang membatasi gerak dinding domain.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan definisi Bab 8A dan Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut batas domain magnetik sebagai batas butir kristal di bawah mikroskop logam.</p>
  </details>

  <details>
  <summary><h3>E. Miskonsepsi: Feromagnetisme Terbatas pada Besi, Kobalt, dan Nikel Saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan contoh feromagnet non-Fe/Co/Ni beserta keunikan fisiknya. Fokus subbab: Daftar feromagnet lain: gadolinium (293 K), paduan Heusler, EuO, CrO₂, dan magnet 2D CrI₃.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>selain Fe, Co, dan Ni, unsur gadolinium bersifat feromagnetik di bawah 293 K.</li>
    <li>ada juga isolator feromagnetik murni (EuO, T_C = 69 K), oksida half-metal (CrO₂, T_C = 387 K), paduan Heusler berbasis Mn (Cu₂MnAl) tanpa Fe/Co/Ni, serta lapisan atomik 2D (CrI₃, Fe₃GeTe₂).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas material: logam 3d, tanah jarang 4f, isolator oksida/kalkogenida, paduan Heusler, magnet 2D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat feromagnetik ditentukan oleh tanda J_ex dan kriteria Stoner, bukan sekadar kehadiran atom besi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paduan Heusler Cu₂MnAl tersusun dari tiga unsur non-feromagnetik (tembaga, mangan, aluminium), tetapi karena jarak antar atom Mn tepat jatuh di puncak positif kurva Bethe–Slater, paduan ini menjadi feromagnet kuat dengan T_C ≈ 603 K! Latihan: Mengapa gadolinium tidak tampak feromagnetik saat diletakkan di suhu ruang panas 30 °C (303 K)? (Kunci: karena suhu Curie Gd adalah 293 K = 20 °C, sehingga di 30 °C ia sudah menjadi paramagnetik!). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Banyak senyawa feromagnetik eksotik hanya aktif di bawah suhu ruang namun vital bagi riset fisika dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan material di luar tiga logam transisi klasik Bab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan unsur Fe/Co/Ni otomatis menjamin suatu aloi tidak mungkin bersifat feromagnetik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Audit Satuan Rekayasa Magnetik (SI vs CGS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum konversi wajib kurva B–H, energi (BH)_max (MGOe ↔ kJ/m³), dan koersivitas (Oe ↔ kA/m).</p>

  <details>
  <summary><h3>A. Konversi Wajib (BH)_max: MGOe ↔ kJ/m³</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung (BH)_max dalam kJ/m³ dari angka grade magnet neodymium. Fokus subbab: Mengubah rating komersial magnet N42/N52 (MGOe) ke satuan SI (kJ/m³).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>industri magnet masih memakai satuan CGS Mega-Gauss-Oersted (MGOe).</li>
    <li>faktor konversi eksak ialah 1 MGOe = 7,958 kJ/m³ (mudah diingat: ~8 kJ/m³).</li>
    <li>jadi magnet N52 memiliki (BH)_max ≈ 52 MGOe ≈ 414 kJ/m³!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 MGOe = 100 / (4π) kJ/m³ ≈ 7,958 kJ/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 kJ/m³ ≈ 0,1257 MGOe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet ferit keras grade 4 MGOe setara dengan 4 × 7,958 ≈ 31,8 kJ/m³; magnet NdFeB grade N40 setara dengan 40 × 7,958 ≈ 318 kJ/m³. Latihan: Konversikan produk energi magnet N48 (48 MGOe) ke dalam satuan SI kJ/m³. (Kunci: 48 × 7,958 ≈ 382 kJ/m³). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Angka rating N52 merujuk pada (BH)_max pada suhu ruang 20 °C, bukan koersivitas suhunya (huruf H, M, SH, UH, EH).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin pembacaan lembar data produsen magnet komersial bebas salah satuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 50 (MGOe) langsung ke rumus volume V_m,min yang menuntut satuan J/m³.</p>
  </details>

  <details>
  <summary><h3>B. Konversi Koersivitas dan Anisotropi (Oe/erg·cm⁻³ ↔ A·m⁻¹/J·m⁻³)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung K₁ dalam MJ/m³ dari satuan erg/cm³ dan H_c dalam kA/m dari oersted. Fokus subbab: Konversi presisi besaran energi dan medan pada makalah magnet permanen klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 Oe = 1000 / (4π) A/m ≈ 79,58 A/m (1 kOe ≈ 79,6 kA/m).</li>
    <li>dalam induksi ekivalen μ₀H, 10 kOe = 1 T tepat!.</li>
    <li>untuk energi anisotropi K₁: 1 erg/cm³ = 0,1 J/m³ (10⁷ erg/cm³ = 1 MJ/m³).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 kOe = 79,58 kA/m; μ₀ × (10 kOe) = 1 T; 10⁷ erg/cm³ = 1 MJ/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 G = 10⁻⁴ T (10 kG = 1 T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lembar data SmCo₅, nilai anisotropi K₁ = 1,7 × 10⁸ erg/cm³ setara dengan 17 MJ/m³; remanensi B_r = 10,5 kG setara dengan 1,05 T. Latihan: Konversikan koersivitas H_cJ = 15 kOe ke satuan kA/m dan ke μ₀H_cJ dalam tesla. (Kunci: ≈ 1.194 kA/m; μ₀H_cJ = 1,50 T). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Hanya di ruang hampa μ₀H (dalam T) tepat setara 10⁻⁴ × H (dalam Oe).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan konversi satuan di seluruh Bab 7 hingga Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1 kOe sama dengan 1 kA/m (padahal beda faktor 79,6!).</p>
  </details>

  <details>
  <summary><h3>C. Uji Batas Atas Termodinamika (BH)_max ≤ B_r² / (4 μ₀)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi salah ketik B_r atau (BH)_max pada katalog magnet. Fokus subbab: Memverifikasi apakah angka klaim produk energi suatu magnet masuk akal secara fisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada kuadran kedua kurva B–H ideal persegi sempurna (B = B_r + μ₀H), produk maksimum |BH| dicapai tepat di titik tengah (B = B_r/2, μ₀H = −B_r/2) dengan nilai (BH)_max,ideal = B_r² / (4 μ₀).</li>
    <li>tidak ada magnet nyata yang dapat melampaui batas ini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas praktis SI: (BH)_max [kJ/m³] ≤ 198,9 × (B_r [T])².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam satuan CGS: (BH)_max [MGOe] ≤ (B_r [kG])² / 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu klaim menyatakan magnet memiliki B_r = 1,0 T dan (BH)_max = 250 kJ/m³, uji cepat langsung menunjukkan itu mustahil karena batas atasnya adalah 198,9 × 1,0² = 198,9 kJ/m³! Latihan: Hitung batas atas mutlak (BH)_max (dalam kJ/m³) untuk magnet ber-remanensi B_r = 1,50 T. (Kunci: 198,9 × 2,25 ≈ 448 kJ/m³). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Batas ini juga mengasumsikan H_cB ≥ B_r / (2 μ₀) agar kurva tidak membelok jatuh sebelum titik tengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi filter skeptisisme ilmiah bagi pembaca saat membaca klaim material magnet baru.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan H_c terus-menerus akan menaikkan (BH)_max melampaui batas B_r² / (4μ₀).</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan Orde Besaran Konstanta Dinding dan A_ex</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kelayakan angka hasil perhitungan skala panjang mikromagnetik. Fokus subbab: Rentang wajar A_ex, K₁, δ_W, γ_W, dan l_ex untuk mencegah salah akar kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada hampir semua logam feromagnetik suhu ruang, konstanta kekakuan pertukaran A_ex berada di rentang 5–25 pJ/m (5–25 × 10⁻¹² J/m), panjang pertukaran l_ex di 3–8 nm, ketebalan dinding δ_W antara ~2 nm (magnet keras ekstrem) hingga ~150 nm (magnet sangat lunak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_ex ≈ k_B T_C / a (estimasi dimensi kasar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: Fe (a ≈ 0,287 nm, T_C = 1.043 K) → k_B T_C / a ≈ 1,44×10⁻²⁰ / 2,87×10⁻¹⁰ ≈ 50 pJ/m (orde tepat ~20 pJ/m!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hitungan ketebalan dinding δ_W besi memberi hasil 66 μm (bukannya 66 nm), pasti ada kesalahan faktor 10⁶ pada satuan A_ex atau K₁! Latihan: Gunakan estimasi kasar A_ex ≈ k_B T_C / (2a) untuk menaksir orde besaran A_ex kobalt (T_C = 1.394 K, a = 0,25 nm). (Kunci: ≈ 38 pJ/m, satu orde dengan eksperimen ~30 pJ/m!). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Estimasi dimensi kasar hanya valid untuk mengecek orde pangkat sepuluh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat verifikasi mandiri perhitungan Bab 8 dan Bab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan pJ/m dengan mJ/m³ tanpa mengonversi keduanya ke joule dan meter.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Angka Jangkar Fe, Co, Ni, dan Nd₂Fe₁₄B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi nilai T_C, M_s, K₁, dan n_B di seluruh bab. Fokus subbab: Satu halaman tabel nilai rujukan baku Buku 32.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fe: T_C = 1.043 K, μ₀M_s = 2,15 T, n_B = 2,22 μ_B, K₁ = 0,048 MJ/m³.</li>
    <li>Co: T_C = 1.394 K, μ₀M_s = 1,79 T, n_B = 1,72 μ_B, K₁ = 0,41 MJ/m³.</li>
    <li>Ni: T_C = 627 K, μ₀M_s = 0,61 T, n_B = 0,606 μ_B.</li>
    <li>Nd₂Fe₁₄B: T_C = 585 K, μ₀M_s = 1,61 T, K₁ = 4,9 MJ/m³.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan utama: J. M. D. Coey (2026) &amp; C. Kittel (2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua nilai M_s dan K₁ mengacu pada suhu ruang (~293–300 K) kecuali n_B pada 0 K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan suhu Curie: Co (1.394 K) lebih tinggi dari Fe (1.043 K) lebih tinggi dari Ni (627 K) lebih tinggi dari Nd₂Fe₁₄B (585 K). Latihan: Sebutkan berapa nilai μ₀M_s suhu ruang besi dan berapa μ₀H_A kira-kira Nd₂Fe₁₄B. (Kunci: Fe 2,15 T; Nd₂Fe₁₄B ≈ 6,1 T). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Data spesifik paduan komersial bervariasi beberapa persen tergantung proses sinter dan aditif Dy/Tb.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan verifikasi akhir di seluruh Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai M_0 (0 K) dengan nilai suhu ruang (300 K) tanpa memberi keterangan suhu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Pemecahan Masalah Berjenjang Feromagnetisme</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan lima soal sintesis lintas bab untuk menguji pemahaman kuantitatif dari teori Weiss hingga magnet permanen.</p>

  <details>
  <summary><h3>A. Soal Integratif 1: Medan Molekuler Weiss &amp; Integral Pertukaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai teori Weiss Bab 2 dengan Hamiltonian Heisenberg Bab 4. Fokus subbab: Menghitung konstanta Weiss λ, medan B_mol, dan J_ex dari nilai T_C dan n_B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah feromagnet isolator kubus sederhana (z = 6, S = 7/2, g = 2, N = 2,0×10²⁸ m⁻³) memiliki suhu Curie T_C = 60 K.</li>
    <li>hitung konstanta Curie C, konstanta Weiss λ, dan integral pertukaran J_ex (dalam meV).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C = μ₀ N g² μ_B² S(S+1) / (3 k_B); λ = T_C / C; J_ex = 3 k_B T_C / [2 z S(S+1)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan g² S(S+1) = 4 × 15,75 = 63.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C = (4π×10⁻⁷ × 2×10²⁸ × 63 × (9,274×10⁻²⁴)²) / (3 × 1,381×10⁻²³) ≈ 3,29 K. Maka λ = 60 / 3,29 ≈ 18,2. Integral pertukaran J_ex = 3 × (60 × 0,08617) / (2 × 6 × 15,75) ≈ 0,082 meV! Latihan: Hitung T_C baru jika kekuatan J_ex pada kristal tersebut naik menjadi 0,12 meV. (Kunci: ≈ 87,8 K). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Hasil T_C nyata biasanya ~20–30% lebih rendah dari prediksi medan rata-rata akibat fluktuasi spin.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kelancaran transisi dari parameter makroskopis ke mikroskopis.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor z = 6 pada penyebut rumus J_ex.</p>
  </details>

  <details>
  <summary><h3>B. Soal Integratif 2: Plot Arrott dan Penentuan Eksponen Kritis Landau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter a₀ dan b dari data perpotongan sumbu M². Fokus subbab: Mengekstrak T_C dan nilai M_s dari dua garis isoterm persamaan keadaan Landau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada plot Arrott (M² vs H/M) suatu bahan feromagnetik, isoterm T = 400 K memotong sumbu M² pada +2,0 × 10¹⁰ A²/m² sedangkan isoterm T = 420 K memotong sumbu M² pada 0 (titik asal).</li>
    <li>hitung T_C, M_s pada 400 K, serta prediksi M_s pada 340 K menurut teori Landau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_s²(T) = [a₀/(2b)] (T_C − T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio M_s(T₁) / M_s(T₂) = √[(T_C − T₁) / (T_C − T₂)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T_C = 420 K tepat! Pada 400 K (ΔT = 20 K): M_s = √(2,0×10¹⁰) ≈ 1,41 × 10⁵ A/m. Pada 340 K (ΔT = 80 K = 4 × 20 K): M_s² = 8,0 × 10¹⁰ → M_s ≈ 2,83 × 10⁵ A/m (2× lipat!). Latihan: Hitung prediksi M_s pada T = 415 K (ΔT = 5 K). (Kunci: √(0,5×10¹⁰) ≈ 7,07 × 10⁴ A/m). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Ekstrapolasi jauh di bawah T_C mulai menyimpang dari β = 0,5 menuju eksponen 3D Heisenberg β ≈ 0,365.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan teori Landau Bab 3A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira M_s berubah linier (4× lipat) saat ΔT naik 4× lipat.</p>
  </details>

  <details>
  <summary><h3>C. Soal Integratif 3: Ketebalan Film Kritis PMA dan Dinding Néel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan anisotropi bentuk K_sh dengan anisotropi antarmuka K_s. Fokus subbab: Menghitung t_c reorientasi spin tegak lurus bidang serta medan anisotropi efektifnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>film tipis CoFeB memiliki μ₀M_s = 1,40 T (M_s = 1,11 × 10⁶ A/m), anisotropi volume K_v ≈ 0, dan anisotropi antarmuka K_s = 1,1 mJ/m² pada satu antarmuka dengan MgO (gunakan faktor 1 K_s/t untuk satu antarmuka).</li>
    <li>hitung tebal kritis t_c agar film bermagnetisasi tegak lurus bidang (PMA).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K_sh = ½ μ₀ M_s²; K_eff = K_s / t − K_sh = 0 → t_c = K_s / K_sh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah antarmuka aktif ada di 1 sisi (K_s/t) atau 2 sisi (2K_s/t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_sh = 1,40² / (2 × 4π×10⁻⁷) ≈ 0,780 MJ/m³. Dengan satu antarmuka MgO: t_c = 1,1×10⁻³ / 7,80×10⁵ ≈ 1,41 nm (angka klasik STT-MRAM nyata!). Latihan: Jika diberi lapisan MgO di kedua sisi film (faktor 2 K_s/t), berapa tebal kritis t_c barunya? (Kunci: 2,82 nm). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pada ketebalan di bawah ~0,7 nm, film mulai kehilangan kontinuitas dan suhu Curie jatuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7B dan 7E ke rekayasa memori STT-MRAM.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2 atau salah hitung jumlah antarmuka K_s yang aktif.</p>
  </details>

  <details>
  <summary><h3>D. Soal Integratif 4: Gelombang Spin Bloch dan Kapasitas Panas Magnon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju pertumbuhan ΔM/M_0 terhadap suhu dengan hukum T^(3/2). Fokus subbab: Menghitung persentase penurunan M_s pada 100 K jika penurunan pada 25 K diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>sebuah kristal tunggal isolator feromagnetik mengalami penurunan magnetisasi spontan ΔM/M_0 = 0,15% pada T = 25 K akibat eksitasi magnon.</li>
    <li>hitung ΔM/M_0 pada T = 100 K serta rasio kapasitas panas magnon C_mag(100 K) / C_mag(25 K).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔM/M_0 ∝ T^(3/2); C_mag ∝ T^(3/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio suhu = 100 / 25 = 4 → 4^(3/2) = 8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ΔM/M_0 pada 100 K = 8 × 0,15% = 1,20%. Rasio kapasitas panas magnon C_mag(100 K) / C_mag(25 K) juga bernilai 8,0× lebih besar! Latihan: Jika pada 25 K kapasitas panas fonon dan magnon sama besar, mana yang lebih besar pada 100 K dan berapa rasionya? (Kunci: fonon ∝ T³ naik 64× sedangkan magnon naik 8× → fonon 8× lebih besar pada 100 K!). (Sumber: C. Kittel (2004), Introduction to Solid State Physics, 8th ed., Wiley).</p>

  <h4>Batas cakupan</h4>
  <p>Berlaku akurat selama 100 K masih jauh di bawah T_C bahan (≤ 0,35 T_C).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan simultan Bab 6B dan Bab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio fonon dengan T^(3/2) atau magnon dengan T³.</p>
  </details>

  <details>
  <summary><h3>E. Soal Integratif 5: Perhitungan Resonan FMR dan Lebar Garis Gilbert α</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan persamaan Kittel dengan dinamika redaman Gilbert LLG. Fokus subbab: Menghitung α dari dua titik lebar garis resonansi ΔH pada frekuensi berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>pada eksperimen FMR film tipis Permalloy, lebar garis resonansi ΔH (setelah dikali μ₀) terukur 4,0 mT pada f = 10 GHz dan 7,0 mT pada f = 20 GHz.</li>
    <li>tentukan komponen tak homogen μ₀ΔH₀ dan konstanta redaman Gilbert α (γ = 1,76 × 10¹¹ rad/(s·T)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ₀ΔH = μ₀ΔH₀ + 2 α ω / γ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kemiringan d(μ₀ΔH) / df = 4π α / γ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih Δ(μ₀ΔH) = 3,0 mT untuk Δf = 10 GHz → kemiringan 3,0×10⁻¹³ T/Hz. Maka α = (3,0×10⁻¹³ × 1,76×10¹¹) / (4π) ≈ 0,0042. Intersep di f = 0 memberi μ₀ΔH₀ = 1,0 mT! Latihan: Hitung perkiraan lebar garis μ₀ΔH pada frekuensi f = 30 GHz untuk sampel yang sama. (Kunci: 10,0 mT). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Perhatikan konversi FWHM vs puncak-ke-puncak (ΔH_pp = ΔH_FWHM / √3) saat membaca data spektrometer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori LLG Bab 12B langsung ke analisis grafik eksperimen Bab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung α = (γ μ₀ ΔH)/(2ω) dari satu titik frekuensi saja dengan menganggap ΔH₀ = 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Rangkuman Akhir dan Transisi menuju Antiferomagnetisme (Buku 33)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum inti seluruh kajian feromagnetisme dan membuka jembatan menuju tatanan antiparalel di Buku 33.</p>

  <details>
  <summary><h3>A. Sintesis Lima Fondasi Utama Feromagnetisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum benang merah fisika dari Bab 1 hingga Bab 17. Fokus subbab: Intisari dari interaksi pertukaran hingga domain dan dinamika LLG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>lima fondasi wajib: (1) asal feromagnetisme adalah interaksi pertukaran kuantum (J_ex lebih dari 0) dan kriteria Stoner I g(E_F) lebih dari 1.</li>
    <li>(2) T_C dipetakan melalui Weiss/Landau dan dirusak eksitasi magnon D k².</li>
    <li>(3) kopling spin-orbit melahirkan anisotropi K₁ dan magnetostriksi.</li>
    <li>(4) energi demagnetisasi memecah kristal menjadi domain Bloch/Néel.</li>
    <li>(5) mikrostruktur mengontrol H_c dan (BH)_max.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pilar fisika dan rekayasa bahan feromagnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keberhasilan magnet lunak maupun keras ditentukan oleh rekayasa sadar atas kelima pilar tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk merancang magnet permanen NdFeB, kita memaksimalkan M_s (pilar 1), T_C (pilar 2), K₁ (pilar 3), dan isolasi butir tunggal ~3 μm (pilar 4–5). Latihan: Sebutkan 2 besaran yang justru harus diminimalkan saat merancang magnet lunak transformator. (Kunci: koersivitas H_c dan ketebalan laminasi d, serta anisotropi K₁ dan magnetostriksi λ_s). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Seluruh perangkat kelistrikan modern dari trafo hingga motor EV berdiri di atas kendali kelima pilar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan benang merah Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari persamaan Weiss atau kurva B–H secara terpisah tanpa mengaitkan peran mikrostruktur domain.</p>
  </details>

  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Pembaca Sebelum Membaca Buku 33</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kesiapan menganalisis sistem dua subkisi (A dan B) pada Buku 33. Fokus subbab: Tujuh pertanyaan verifikasi mandiri atas konsep prasyarat antiferomagnetisme.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>menguasai hukum Curie–Weiss dan tanda θ_CW.</li>
    <li>memahami Hamiltonian Heisenberg dan tanda J_ex (positif FM vs negatif AFM).</li>
    <li>memahami mekanisme superexchange M–O–M.</li>
    <li>mampu membedakan H_A, H_c, dan B_r.</li>
    <li>memahami definisi gelombang spin magnon.</li>
    <li>mampu membaca satuan SI vs CGS-emu.</li>
    <li>memahami batas cakupan terhadap superkonduktor (Buku 34).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan prasyarat Buku 33 (7/7 butir).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah transisi utama ialah memperluas model Weiss satu subkisi menjadi dua subkisi A dan B yang saling antiparalel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji mandiri: bila tanda konstanta pertukaran J_ex berubah dari positif menjadi negatif, bagaimana bentuk tatanan spin pada T = 0 K dan tanda θ_CW di atas T_N? (Kunci: spin bertetangga berorientasi antiparalel sehingga M_s = 0; θ_CW bernilai negatif). (Sumber: S. Blundell (2001), Magnetism in Condensed Matter, Oxford Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Persyaratan ini penting agar transisi ke model Néel pada Buku 33 berjalan mulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup proses belajar Buku 32 secara terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua tatanan magnetik kuat selalu menghasilkan magnetisasi bersih makroskopik.</p>
  </details>

  <details>
  <summary><h3>C. Dari Satu Subkisi (Weiss) ke Dua Subkisi (Néel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan M_net = M_A + M_B pada tiga kasus utama. Fokus subbab: Pratinjau langsung pergeseran dari feromagnet (Buku 32) ke antiferro- dan ferrimagnet (Buku 33).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>jika seluruh spin dibagi menjadi dua subkisi A dan B yang saling berinteraksi negatif (antiferomagnetik): saat |M_A| = |M_B|, magnetisasi bersih tepat nol (antiferomagnetisme, misal MnO dan Cr₂O₃).</li>
    <li>saat |M_A| ≠ |M_B|, tersisa magnetisasi bersih makroskopik (ferrimagnetisme, misal magnetit Fe₃O₄ dan YIG).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_net = M_A − M_B (dalam besar vektor antiparalel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu tinggi T lebih dari T_N, kedua jenis tetap menunjukkan perilaku Curie–Weiss dengan θ_CW negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada magnetit Fe₃O₄, satu ion Fe³⁺ (5 μ_B) di situs tetrahedral tepat meniadakan satu ion Fe³⁺ (5 μ_B) di situs oktahedral, sehingga sisa momen hanya berasal dari ion Fe²⁺ (4 μ_B) per rumus! Latihan: Jika suatu ferrimagnet memiliki M_A = 5 μ_B dan M_B = 3 μ_B antiparalel per rumus, berapa momen bersihnya? (Kunci: 2 μ_B). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Pembahasan mendalam suhu Néel T_N, spin-flop, superexchange, dan ferit suhu tinggi disajikan tuntas pada Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan akhir Buku 32 tepat ke awal Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ferrimagnetisme (Fe₃O₄) dengan feromagnetisme murni (Fe).</p>
  </details>

  <details>
  <summary><h3>D. Keunggulan Masa Depan dan Tantangan Daur Ulang Magnet Tanah Jarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai peran riset magnet bebas tanah jarang (L1₀-FeNi, MnBi, nitrida besi α''-Fe₁₆N₂). Fokus subbab: Konteks keberlanjutan energi: ketergantungan motor EV/turbin angin pada NdFeB dan riset magnet alternatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ledakan permintaan kendaraan listrik dan turbin angin mendorong daur ulang magnet NdFeB serta pencarian material baru bebas unsur langka.</li>
    <li>konsep dasar (BH)_max, H_A, dan koersivitas yang telah dipelajari di Buku 32 menjadi tolok ukur utama evaluasi seluruh kandidat magnet masa depan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target industri: (BH)_max ≥ 150–250 kJ/m³ tanpa Dy/Nd.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kandidat wajib lolos uji stabilitas termal di suhu 150–200 °C dan ketahanan korosi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fase nitrida besi α''-Fe₁₆N₂ memiliki magnetisasi jenuh luar biasa tinggi (bahkan melampaui besi murni!), namun tantangan utamanya masih pada stabilitas fasa suhu tinggi dan pencapaian H_c masif. Latihan: Sebutkan 2 alasan utama industri mencari pengganti sebagian unsur Dy/Nd pada magnet motor EV. (Kunci: keterbatasan/risiko rantai pasokan dan biaya tinggi unsur tanah jarang). (Sumber: J. M. D. Coey (2026), Magnetism and Magnetic Materials, Cambridge Univ. Press).</p>

  <h4>Batas cakupan</h4>
  <p>Untuk aplikasi berdaya sedang dan murah, ferit keras ditingkatkan terus lewat substitusi ion lantanum-kobalt.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian aplikasi Buku 32 dengan konteks teknologi mutakhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua magnet baru hanya diuji dari besar M_s tanpa memperhatikan H_c dan T_C.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Rujukan Utama Buku 32</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh rumus, angka material, dan konstanta dapat dilacak ke sumber primer. Fokus subbab: Ringkasan empat buku teks dan dokumen standar internasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>model Weiss, Landau, Heisenberg, Stoner, dan magnon merujuk S. Blundell (2001) Magnetism in Condensed Matter dan C. Kittel (2004) Introduction to Solid State Physics edisi ke-8.</li>
    <li>anisotropi, domain Bloch/Néel, loop B–H, magnet lunak/keras, LLG, dan metode ukur merujuk J. M. D. Coey (2026) Magnetism and Magnetic Materials.</li>
    <li>konstanta dasar merujuk NIST CODATA 2022 (SP 961, Mei 2024).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blundell (2001), Kittel (2004), Coey (2026), NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan konversi CGS ↔ SI selalu diverifikasi sebelum mengolah data katalog industri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konstanta rasio giromagnetik elektron bebas γ_e = g_e e / (2 m_e) = 1,760 859 6 × 10¹¹ rad/(s·T) diambil langsung dari NIST CODATA 2022. Latihan: Apa konversi satuan yang tepat untuk mengubah 10 MGOe ke kJ/m³? (Kunci: 10 × 7,958 ≈ 79,6 kJ/m³). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas cakupan</h4>
  <p>Seluruh nilai material mengacu pada data suhu ruang standar kecuali disebutkan lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 32 secara tuntas dan akademik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai satuan erg/cm³ dan J/m³ dalam satu tabel perbandingan material.</p>
  </details>

</details>

