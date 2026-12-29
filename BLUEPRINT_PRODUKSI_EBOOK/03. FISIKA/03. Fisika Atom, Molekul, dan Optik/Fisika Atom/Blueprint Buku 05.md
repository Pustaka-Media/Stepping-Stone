<h1>Atom Banyak Elektron: Konfigurasi Elektron dan Tabel Periodik</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Prinsip Pauli; aturan Aufbau dan Hund; konfigurasi elektron unsur Z=1..36; keteraturan tabel periodik dan energi ionisasi. TIDAK membahas model shell nuklir (di cabang Fisika Nuklir dan Partikel) dan tidak membahas ikatan kimia (dibahas di Fisika Molekul).</p>

<details>
<summary><h2>Bab 1: Dari Atom Hidrogen ke Hamiltonian Atom Banyak Elektron</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperluas persamaan Schrödinger satu elektron menjadi Hamiltonian N-elektron dengan suku tolak-menolak elektron–elektron yang menghilangkan separabilitas analitik eksak.</p>
  <details>
  <summary><h3>A. Hamiltonian Non-Relativistik N-Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menyusun suku kinetik, tarik inti, dan interaksi Coulomb antar-elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Hamiltonian atom berelektron Z dalam satuan SI dan satuan atom (Hartree).</p>
  <h4>Poin bahasan</h4><p>Perbandingan Hamiltonian hidrogenik terhadap atom banyak elektron; munculnya suku Σ 1/r_ij yang mengopling koordinat semua pasangan elektron; konversi satuan atom ℏ = m_e = e = 4πε_0 = 1 (Foot, 2005, Bab 3; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Z nomor atom, r_i jarak elektron ke inti, r_ij = |r_i - r_j|, energi Hartree E_h = 27,2114 eV, jari-jari Bohr a_0 = 5,2918×10⁻¹¹ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis H = Σ_{i=1}^N [-½∇_i² - Z/r_i] + Σ_{i &lt; j} 1/r_ij dalam satuan atom. Hitung jumlah pasangan interaksi elektron N(N-1)/2 untuk setiap Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk atom helium (Z = 2, N = 2) terdapat 1 pasangan interaksi 1/r_12; untuk karbon (Z = 6, N = 6) terdapat 15 pasangan. Latihan: Hitung jumlah suku 1/r_ij pada argon (Z = 18) dan kripton (Z = 36).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada inti diam (aproksimasi massa tak hingga) tanpa koreksi relativistik spin-orbit atau QED.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi metode aproksimasi medan pusat (Bab 2) dan model Hartree–Fock (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi dasar atom Z-elektron cukup dijumlahkan sebagai Z × (-Z² × 13,6 eV) sambil mengabaikan tolak-menolak elektron–elektron.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan Separabilitas Eksak dan Konsekuensi Energi Tolak-Menolak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa solusi analitik tertutup lenyap sejak Z = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan energi dasar helium tanpa interaksi terhadap nilai eksperimen NIST.</p>
  <h4>Poin bahasan</h4><p>Suku 1/r_12 menghancurkan pemisahan variabel fungsi gelombang; estimasi orde nol energi helium (-108,8 eV) dibandingkan nilai eksperimen (-79,0 eV) yang menyisakan koreksi ~29,8 eV akibat tolak-menolak elektron (Bransden &amp; Joachain, 2003, Bab 7; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi ionisasi pertama I_1, kedua I_2, dan energi ikat total E_tot = -(I_1 + I_2 + ... + I_N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_0^(0) = -2 Z² (13,6057 eV) untuk Z = 2, lalu bandingkan dengan E_eks = -(24,5874 + 54,4178) eV dari basis data NIST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi helium tanpa 1/r_12 adalah -108,85 eV, sedangkan nilai eksperimen -79,01 eV; selisih +29,84 eV merupakan energi tolak-menolak elektron–elektron efektif. Latihan: Ulangi perbandingan yang sama untuk ion Li⁺ (Z = 3, N = 2) bila I_1 = 75,64 eV dan I_2 = 122,45 eV.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji atom berelektron dua sebagai ilustrasi awal; analisis helium kuantitatif lengkap dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perlunya teori gangguan, metode variasional, dan medan pusat pada Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi ionisasi pertama helium (24,59 eV) dengan separuh energi ikat totalnya.</p>
  </details>
  <details>
  <summary><h3>C. Satuan Atom Hartree dan Penyederhanaan Persamaan</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan konversi antara eV, cm⁻¹, nm, dan satuan Hartree.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi energi atom dari satuan Hartree ke eV, Rydberg, dan bilangan gelombang spektroskopi (cm⁻¹).</p>
  <h4>Poin bahasan</h4><p>Definisi 1 E_h = 2 Ry = 27,2114 eV; faktor konversi 1 eV = 8.065,54 cm⁻¹; kemudahan menghapus konstanta fisik pada perhitungan struktur atom (Foot, 2005, Bab 1 &amp; 3).</p>
  <h4>Definisi &amp; notasi</h4><p>E_h (Hartree), Ry (Rydberg = 13,6057 eV), ν̃ (cm⁻¹), dan panjang gelombang λ = 1/ν̃.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan E(eV) = 27,2114 × E(E_h) dan ν̃(cm⁻¹) = 8.065,54 × E(eV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konstanta Rydberg massa tak hingga 0,5 E_h = 1 Ry = R_∞ = 13,6057 eV = 109.737 cm⁻¹; sedangkan energi ionisasi hidrogen nyata (dengan koreksi massa tereduksi) adalah 13,5984 eV = 109.678 cm⁻¹ (batas deret Lyman 91,18 nm). Latihan: Konversikan energi ionisasi pertama neon (21,5645 eV) ke satuan E_h dan cm⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan koreksi massa tereduksi elektron–inti yang kecil (orde m_e/M_inti).</p>
  <h4>Keterkaitan</h4><p>Dipakai konsisten dalam perbandingan data tabel periodik NIST (Bab 11–16).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan Hartree (27,21 eV) dengan Rydberg (13,61 eV) saat memasukkan nilai energi ke rumus transisi.</p>
  </details>
  <details>
  <summary><h3>D. Hierarki Koreksi: Elektrostatik, Spin-Orbit, dan Hiperhalus</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan skala energi interaksi dalam atom banyak elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan skala energi kinetik/Coulomb, residu tolak-menolak, spin-orbit, dan interaksi hiperhalus.</p>
  <h4>Poin bahasan</h4><p>Skala energi atom ringan: H_CF (eV–keV), H_res (1–10 eV), H_SO (~α² Z⁴, meV untuk Z kecil hingga eV untuk Z besar), dan H_HF (μeV); implikasi pada validitas kopling LS untuk Z = 1..36 (Bransden &amp; Joachain, 2003, Bab 8; Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta struktur halus α ≈ 1/137,036, Hamiltonian medan pusat H_CF, residu H_res, dan kopling spin-orbit H_SO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio H_SO / H_res terhadap α² Z² untuk menentukan kapan aproksimasi kopling LS mulai bergeser menuju kopling jj.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk karbon (Z = 6), α² Z² ≈ 0,0019 sehingga pemisahan struktur halus hanya puluhan cm⁻¹, jauh di bawah jarak antar-term elektrostatik (~10⁴ cm⁻¹). Latihan: Hitung α² Z² untuk kripton (Z = 36) dan jelaskan mengapa penyimpangan dari kopling LS mulai terasa.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada atom netral Z = 1..36; tidak membahas atom superberat (Z lebih dari 80) yang menuntut persamaan Dirac penuh.</p>
  <h4>Keterkaitan</h4><p>Memberikan peta skala energi yang membenarkan penggunaan konfigurasi elektron sebelum pemisahan halus (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi spin-orbit selalu dapat diabaikan pada semua unsur periode 4.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Keadaan Stasioner, Spektrum Energi, dan Basis Data NIST</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perhitungan teoretis dengan energi eksperimen kritis yang terkurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca konfigurasi keadaan dasar, term spektral, dan energi ionisasi dari tabel NIST ASD.</p>
  <h4>Poin bahasan</h4><p>Struktur keluaran Atomic Spectra Database (SRD 78): konfigurasi kulit terisi, simbol term ²ˢ⁺¹L_J, ketidakpastian pengukuran, dan perbedaan nilai ionisasi atom netral versus ion isoelektronik (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol term dasar ²ˢ⁺¹L_J, bilangan kuantum total J, dan energi ionisasi I_1 (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kolom konfigurasi, term, dan nilai ionisasi untuk setiap unsur Z = 1..36 dengan menyamakan satuan ke eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Natrium (Z = 11) tercatat memiliki konfigurasi [Ne] 3s, term dasar ²S_{1/2}, dan I_1 = 5,1391 eV pada NIST ASD. Latihan: Cari perbedaan simbol term dasar antara nitrogen ([He] 2s² 2p³, ⁴S°_{3/2}) dan oksigen ([He] 2s² 2p⁴, ³P_2).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup probabilitas transisi Einstein A_ki atau lebar garis spektral.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber rujukan data empiris utama pada seluruh Bab 11–18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai energi ionisasi perkiraan dari buku teks lama yang berbeda hingga puluhan meV untuk unsur transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aproksimasi Medan Pusat dan Perisai Muatan Inti</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ide penyaringan (screening) elektrostatik yang menggantikan gaya tolak antar-elektron dengan potensial efektif sferis V_eff(r).</p>
  <details>
  <summary><h3>A. Potensial Efektif Sferis dan Pengangkatan Degenerasi Momentum Sudut l</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tingkat energi 2s dan 2p terpisah pada atom banyak elektron meski degenerat di hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif dan kuantitatif mengapa E_{ns} berada di bawah E_{np} dan E_{nd} untuk n sama.</p>
  <h4>Poin bahasan</h4><p>Perbedaan perilaku potensial Coulomb murni -Z/r terhadap potensial efektif V_eff(r) yang mendekati -Z/r di dekat inti dan -1/r di jarak jauh; hilangnya simetri dinamis Laplace–Runge–Lenz; penurunan energi subkulit ber-l rendah (Foot, 2005, Bab 4; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial efektif V_eff(r), muatan inti efektif Z_eff(r), dan kerapatan probabilitas radial P_{nl}(r) = r² |R_{nl}(r)|².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas asimtotik Z_eff(r) → Z saat r → 0 dan Z_eff(r) → 1 saat r → ∞ bagi atom netral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada litium (Z = 3), elektron 2s merasakan penetrasi lebih dekat ke inti dibandingkan 2p sehingga selisih energi 2s → 2p mencapai 1,85 eV (garis resonansi 670,8 nm). Latihan: Jelaskan mengapa pada natrium garis kuning D (3p → 3s) berenergi 2,10 eV sementara tingkat 3d jauh lebih dekat ke energi hidrogenik.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengasumsikan potensial sferis rata-rata; suku non-sferis residual dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisis urutan pengisian kulit Aufbau pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemisahan energi 2s–2p disebabkan oleh efek spin elektron; penyebab utamanya adalah bentuk non-Coulombik potensial perisai sferis.</p>
  </details>
  <details>
  <summary><h3>B. Penetrasi Orbital dan Perbedaan Fungsi Radial l = 0, 1, 2</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk fungsi radial di dekat r = 0 dengan kekuatan ikatan elektron valensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perilaku pangkat r^l fungsi gelombang radial di dekat inti dan menafsirkannya untuk penetrasi.</p>
  <h4>Poin bahasan</h4><p>Suku penghalang sentrifugal l(l+1)/(2r²) pada persamaan radial; perilaku R_{nl}(r) ∝ r^l di dekat r = 0; kerapatan probabilitas tak nol elektron s di inti; perbandingan jumlah simpul radial n - l - 1 pada 3s, 3p, dan 3d (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah simpul radial n_r = n - l - 1, energi potensial sentrifugal V_cent = l(l+1)/(2r²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi V_cent(r) untuk l = 0, 1, 2 pada r = 0,5 a_0 dan hitung n_r untuk setiap orbital kulit ke-3 dan ke-4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Orbital 4s (n_r = 3, l = 0) memiliki tiga simpul radial dan puncak dalam yang menembus inti jauh lebih dalam daripada orbital 3d (n_r = 0, l = 2) yang tertahan penghalang sentrifugal. Latihan: Tentukan jumlah simpul radial dan simpul sudut masing-masing untuk orbital 4p dan 3d.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan penyelesaian numerik persamaan radial Numerov secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa orbital 4s diisi sebelum 3d pada kalium (Z = 19) dan kalsium (Z = 20).</p>
  <h4>Kesalahan umum</h4><p>Menilai ukuran orbital hanya dari bilangan kuantum utama n tanpa memperhatikan penetrasi maksimum dalam milik subkulit s dan p.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Perisai dan Aturan Empiris Slater</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metode hitung cepat muatan inti efektif Z_eff untuk unsur periode 1 hingga 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konstanta perisai σ dan Z_eff = Z - σ menggunakan aturan Slater untuk elektron valensi maupun inti.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan orbital Slater: (1s)(2s,2p)(3s,3p)(3d)(4s,4p); bobot perisai 0,35 (kelompok sama), 0,85 (n-1 untuk s/p), 1,00 (kulit lebih dalam atau seluruh kulit dalam bagi d); kekuatan dan keterbatasan aturan Slater untuk memprediksi tren jari-jari atom (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta perisai Slater σ, muatan inti efektif Z_eff = Z - σ, dan bilangan kuantum efektif n*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah: (1) tulis konfigurasi terurut kelompok Slater; (2) jumlahkan kontribusi elektron lain sesuai tabel bobot Slater; (3) hitung Z_eff = Z - σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk elektron 2p karbon (1s²)(2s² 2p²), σ = 3(0,35) + 2(0,85) = 2,75 sehingga Z_eff = 6 - 2,75 = 3,25. Latihan: Hitung Z_eff untuk elektron 3s natrium (Z = 11) dan elektron 4s vs 3d pada besi (Z = 26).</p>
  <h4>Batas Cakupan</h4><p>Aturan Slater bersifat semi-empiris dan tidak memisahkan energi orbital s dan p di dalam satu kulit utama n yang sama.</p>
  <h4>Keterkaitan</h4><p>Memberi taksiran analitis cepat untuk tren energi ionisasi (Bab 12) dan jari-jari atom (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Ikut menghitung elektron yang sedang ditinjau ke dalam jumlah elektron perisai; satu elektron tidak pernah memerisai dirinya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Defek Kuantum (Quantum Defect) pada Atom Alkali</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter spektroskopi yang mengukur seberapa kuat suatu orbital menembus inti ion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung defek kuantum δ_l dari data energi tingkat atom alkali dan memprediksi deret energi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Formula Rydberg termodifikasi E_{nl} = -R_∞ / (n - δ_l)²; keteraturan δ_l hampir konstan sepanjang deret n untuk nilai l tetap; penurunan tajam δ_s lebih besar dari δ_p lebih besar dari δ_d akibat penetrasi inti; data tipikal natrium (δ_s ≈ 1,35, δ_p ≈ 0,86, δ_d ≈ 0,01) (Foot, 2005, Bab 4; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Defek kuantum δ_l, bilangan kuantum efektif n* = n - δ_l, dan konstanta Rydberg R_∞ = 13,6057 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari energi ikat eksperimen |E_{nl}| (eV), hitung n* = √(13,6057 / |E_{nl}|) lalu peroleh δ_l = n - n*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron valensi 3s natrium memiliki I_1 = 5,1391 eV, memberi n* = √(13,6057 / 5,1391) = 1,627 sehingga δ_s = 3 - 1,627 = 1,373. Latihan: Hitung n* dan δ_p untuk tingkat 3p natrium bila energi ikatnya 3,035 eV.</p>
  <h4>Batas Cakupan</h4><p>Berlaku paling akurat untuk atom satu elektron valensi (alkali) dan keadaan Rydberg tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara kuantitatif antara penetrasi orbital (Bab 2B) dan spektroskopi eksperimen atom alkali (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap δ_l bergantung kuat pada n; justru δ_l hampir tidak berubah dari n = 3 ke n = 10 sehingga sangat berguna untuk mengekstrapolasi spektrum.</p>
  </details>
  <details>
  <summary><h3>E. Batas Validitas Model Medan Pusat dan Korelasi Elektron</h3></summary>
  <p><strong>Catatan:</strong> Mengenali apa yang hilang ketika interaksi pasangan 1/r_ij diganti potensial rata-rata sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan definisi energi korelasi E_corr dan membedakan bagian yang ditangani medan pusat dari bagian residual.</p>
  <h4>Poin bahasan</h4><p>Pengertian energi korelasi dinamis dan statis; pemisahan Hamiltonian H = H_CF + H_res di mana H_res = Σ 1/r_ij - Σ V_scr(r_i); mengapa medan pusat mampu menetapkan konfigurasi elektron tetapi gagal memisahkan term spektral seperti ¹D, ³P, dan ¹S dari konfigurasi 2p² (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi korelasi E_corr = E_eks - E_HF, Hamiltonian residual H_res.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah dua keadaan berbeda memiliki konfigurasi orbital sama: jika ya, pemisahan energinya berasal dari H_res dan wajib dianalisis lewat kopling momentum sudut (Bab 9).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi karbon 1s² 2s² 2p² degenerat di dalam model medan pusat, tetapi H_res membelahnya menjadi ³P (dasar), ¹D (+1,26 eV), dan ¹S (+2,68 eV). Latihan: Sebutkan mengapa korelasi elektron jauh lebih penting untuk ion negatif H⁻ daripada untuk atom He.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan metode coupled-cluster atau DFT modern.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju teori perturbasi helium (Bab 3) dan aturan Hund (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengira potensial medan pusat cukup untuk menjelaskan seluruh garis spektral emisi sebuah atom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Atom Helium: Simetri Spasial, Spin, dan Prinsip Pauli</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem dua elektron paling sederhana untuk memperlihatkan bagaimana sifat tak terbedakan partikel melahirkan keadaan singlet dan triplet serta energi tukar (exchange energy).</p>
  <details>
  <summary><h3>A. Partikel Tak Terbedakan dan Operator Pertukaran</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan keharusan simetri atau antisimetri fungsi gelombang dua fermion identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa nilai eigen operator pertukaran P_12 hanya +1 (boson) atau -1 (fermion).</p>
  <h4>Poin bahasan</h4><p>Komutasi [P_12, H] = 0 karena kedua elektron bermassa dan bermuatan identik; sifat involusi P_12² = 1; konsekuensi elektron sebagai fermion (spin 1/2) yang mewajibkan fungsi gelombang total bersifat antisimetris terhadap pertukaran label posisi sekaligus spin (Foot, 2005, Bab 3; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator pertukaran P_12, label koordinat penuh q_i = (r_i, s_i), fungsi gelombang total Ψ(q_1, q_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji syarat fermion: P_12 Ψ(q_1, q_2) = Ψ(q_2, q_1) = -Ψ(q_1, q_2). Pisahkan bagian spasial dan spin bila H tidak bergantung spin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua elektron dalam keadaan ruang sama (ψ_a(r_1) ψ_a(r_2), simetris) hanya diizinkan bila bagian spinnya antisimetris (singlet S = 0). Latihan: Periksa apakah keadaan ruang antisimetris dapat dipasangkan dengan keadaan spin singlet S = 0.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada dua partikel; generalisasi ke N elektron melalui determinan Slater dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Merupakan jembatan logis utama dari mekanika kuantum dasar ke Prinsip Larangan Pauli (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap antisimetri hanya berlaku pada bagian spasial saja; yang wajib antisimetris adalah hasil kali total bagian spasial dan spin.</p>
  </details>
  <details>
  <summary><h3>B. Keadaan Singlet (Parahelium) dan Triplet (Ortohelium)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fungsi gelombang spin dua elektron yang menjadi basis klasifikasi S = 0 dan S = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan keempat eigenfungsi spin total (1 singlet, 3 triplet) beserta nilai S dan M_S masing-masing.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan momentum sudut spin S = s_1 + s_2; sifat antisimetris singlet χ_0,0 = (|↑↓⟩ - |↓↑⟩)/√2 (S = 0, g = 1) dan simetris triplet (|↑↑⟩, (|↑↓⟩ + |↓↑⟩)/√2, |↓↓⟩) (S = 1, g = 3); larangan transisi dipol listrik antara sistem parahelium dan ortohelium (Foot, 2005, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Spin total S, proyeksi M_S, degenerasi spin 2S + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan operator kuadrat spin total S² = S_1² + S_2² + 2 S_1·S_2 dengan identitas S_1·S_2 = ½[S(S+1) - 3/2] untuk memverifikasi eigenfungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan singlet (S = 0), nilai harap ⟨S_1·S_2⟩ = -3/4; pada keadaan triplet (S = 1), ⟨S_1·S_2⟩ = +1/4. Latihan: Tunjukkan bahwa operator pertukaran spin P_12^(s) = ½ + 2 S_1·S_2 menghasilkan -1 untuk singlet dan +1 untuk triplet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung laju transisi terlarang magnetik-dipol (M1) dari keadaan metastabil 2 ³S_1 helium.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola dasar untuk memahami aturan Hund pertama tentang maksimasi spin total S (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan (|↑↓⟩ + |↓↑⟩)/√2 memiliki sifat simetri berbeda dari |↑↑⟩; keduanya termasuk dalam multiplet triplet yang simetris.</p>
  </details>
  <details>
  <summary><h3>C. Integral Langsung (Direct) dan Integral Tukar (Exchange)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selisih energi elektrostatik antara keadaan singlet dan triplet akibat korelasi posisi spasial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan integral langsung J dan integral tukar K serta menjelaskan secara fisis mengapa triplet selalu lebih rendah energinya.</p>
  <h4>Poin bahasan</h4><p>Perhitungan teori perturbasi orde pertama untuk konfigurasi tereksitasi 1s nl helium: E_± = E_0 + J ± K; makna fisik J sebagai interaksi Coulomb klasik dua awan muatan dan K sebagai energi interferensi pertukaran murni kuantum; kemunculan lubang Fermi (Fermi hole) pada r_1 = r_2 yang menjauhkan dua elektron triplet sehingga mengurangi tolak-menolak (Foot, 2005, Bab 3; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Integral langsung J = ∫∫ |ψ_a(1)|² (1/r_12) |ψ_b(2)|² dτ_1 dτ_2; integral tukar K = ∫∫ ψ_a*(1) ψ_b*(2) (1/r_12) ψ_b(1) ψ_a(2) dτ_1 dτ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi E_singlet = E_0 + J + K dan E_triplet = E_0 + J - K; selisih energi ΔE_ST = 2K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konfigurasi tereksitasi 1s 2s helium, keadaan triplet 2 ³S_1 (19,82 eV di atas dasar) berada ≈0,80 eV lebih rendah daripada keadaan singlet 2 ¹S_0 (20,62 eV) sehingga K ≈ 0,40 eV. Latihan: Tentukan nilai K (dalam eV) jika konfigurasi 1s 2p memiliki energi triplet 20,96 eV dan singlet 21,22 eV.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fungsi orbital ψ_a dan ψ_b saling ortogonal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara mikroskopis asal gaya 'tukar' non-klasik di balik aturan Hund pertama (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengira energi tukar K berasal dari interaksi magnetik antara dua momen spin elektron; seluruh selisih 2K berasal murni dari gaya elektrostatik Coulomb yang dipaksa oleh simetri fungsi gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Metode Variasional untuk Energi Keadaan Dasar Helium</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan ketangguhan prinsip variasional Rayleigh–Ritz dengan parameter perisai efektif ζ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan energi dasar variasi helium E(ζ) = ζ² - (27/8)ζ (dalam Hartree) dan menemukan nilai optimal ζ.</p>
  <h4>Poin bahasan</h4><p>Fungsi coba hidrogenik dengan muatan inti efektif ζ sebagai parameter variasi; perhitungan nilai harap kinetik, tarik inti, dan integral tolak-menolak ⟨1/r_12⟩ = (5/8)ζ; minimasi dE/dζ = 0 memberi ζ_opt = Z - 5/16 = 27/16 = 1,6875 dan E_var = -77,48 eV (selisih hanya 1,9% dari eksperimen) (Bransden &amp; Joachain, 2003, Bab 7; Foot, 2005, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter perisai variasi ζ, energi variasional E(ζ) dalam Hartree, dan batas atas energi dasar E_0 ≤ E(ζ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan E(ζ) = ζ² - 2Zζ + (5/8)ζ, tetapkan dE/dζ = 0 → ζ_opt = Z - 5/16, lalu substitusikan kembali untuk mendapatkan E_min = -(Z - 5/16)² (Hartree).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk He (Z = 2), ζ_opt = 1,6875 menghasilkan E_min = -2,8477 E_h = -77,49 eV dibandingkan nilai eksperimen -79,01 eV. Latihan: Hitung ζ_opt dan E_min (dalam eV) untuk ion isoelektronik Li⁺ (Z = 3) dan bandingkan dengan nilai eksperimen -198,09 eV.</p>
  <h4>Batas Cakupan</h4><p>Fungsi coba produk sederhana tidak menyertakan ketergantungan eksplisit pada jarak r_12 seperti fungsi coba Hylleraas.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju persamaan medan swakonsisten Hartree–Fock pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai energi perturbasi orde pertama (-74,8 eV) dan mengira lebih akurat daripada hasil variasi (-77,5 eV); parameter ζ yang fleksibel menangkap efek perisai nyata antar-elektron.</p>
  </details>
  <details>
  <summary><h3>E. Deret Isoelektronik Dua Elektron (He, Li⁺, Be²⁺, ...)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penskalaan energi ionisasi terhadap nomor atom Z pada jumlah elektron tetap N = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tren energi ionisasi kedua/terakhir serta menjelaskan mengapa koreksi elektron relatif mengecil pada Z besar.</p>
  <h4>Poin bahasan</h4><p>Penskalaan energi hidrogenik ∝ Z² versus energi tolak-menolak elektron ∝ Z; penurunan rasio (tolak-menolak)/(tarik inti) sebanding dengan 1/Z; konsistensi nilai eksperimen untuk He, Li⁺, Be²⁺, dan C⁴⁺ (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi ionisasi deret isoelektronik I(Z), konstanta perisai asimtotik σ_He = 5/16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus taksiran I_1(Z) ≈ (Z² - 2(5/8)Z + 2(5/16)²) × 13,606 eV untuk membandingkan tren terhadap data NIST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Z = 2 (He), suku tolak-menolak memotong ~27% energi ikat total; pada Z = 6 (C⁴⁺), potongan turun menjadi hanya ~10%. Latihan: Jelaskan secara aljabar mengapa energi ikat ion isoelektronik H⁻ (Z = 1) gagal diprediksi oleh fungsi coba ζ = 1 - 5/16 sederhana.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji unsur Z rendah; pada Z tinggi koreksi relativistik mulai menyaingi koreksi korelasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode perbandingan deret isoelektronik untuk N = 3 (Li) hingga N = 18 (Ar) pada Bab 11–16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih energi E_eks - E_var meningkat sama cepatnya dengan Z²; kenyataannya energi korelasi dua elektron mendekati konstanta ~1,1–1,3 eV pada Z tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Asal-Usul Fisik Keadaan Metastabil Ortohelium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana simetri spin memunculkan waktu hidup luar biasa panjang pada keadaan 2 ³S_1 helium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa peluruhan optik 2 ³S_1 → 1 ¹S_0 sangat terlarang dalam aproksimasi dipol listrik.</p>
  <h4>Poin bahasan</h4><p>Aturan seleksi dipol listrik ΔS = 0 (karena operator r tidak bekerja pada spin) dan ΔL = ±1; keadaan 2 ³S_1 melanggar keduanya sekaligus sehingga memiliki waktu hidup ~8.000 detik; perannya dalam laser He-Ne dan spektroskopi presisi (Foot, 2005, Bab 3 &amp; 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator dipol listrik d = -e Σ r_i, waktu hidup radiatif τ (s), aturan seleksi ΔS = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa perubahan (S, L, J, paritas) antara keadaan awal dan akhir untuk menilai apakah transisi diizinkan secara E1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keadaan 2 ¹P_1 meluruh ke 1 ¹S_0 dalam ~0,56 ns (diizinkan E1), sementara 2 ³S_1 bertahan ribuan detik hingga tumbukan atau transisi M1 relativistik terjadi. Latihan: Tentukan apakah transisi 2 ¹S_0 → 1 ¹S_0 diizinkan oleh aturan seleksi dipol listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan laju peluruhan dua-foton (2E1) atau mekanisme pompa tumbukan laser He-Ne.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak nyata prinsip simetri kuantum pada sifat radiatif atom.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua keadaan tereksitasi atom cepat meluruh dalam nanodetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Metode Medan Swakonsisten Hartree dan Hartree–Fock</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metode komputasi fundamental fisika atom untuk membangun orbital satu-elektron secara iteratif sambil menyertakan prinsip antisimetri fermion secara eksak.</p>
  <details>
  <summary><h3>A. Aproksimasi Produk Hartree dan Iterasi Swakonsisten</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan ide potensial muatan rata-rata dari N-1 elektron lain tanpa suku pertukaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan diagram alir iterasi medan swakonsisten (SCF) dari tebakan awal hingga konvergensi energi.</p>
  <h4>Poin bahasan</h4><p>Fungsi gelombang produk sederhana Ψ = φ_1(1)φ_2(2)...φ_N(N); potensial Coulomb langsung V_i(r) dari rapat muatan elektron lain; siklus SCF: tebak orbital → hitung potensial → pecahkan persamaan radial → perbarui orbital → cek konvergensi ΔE kurang dari ε (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial Coulomb langsung V_H(r_1) = Σ_{j≠i} ∫ |φ_j(r_2)|² / r_12 dτ_2, energi orbital ε_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah iterasi SCF secara konseptual dan perhatikan bahwa energi total E ≠ Σ ε_i karena penjumlahan langsung menghitung dua kali interaksi pasangan J_ij.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membetulkan hitung-ganda pada dua elektron, E_tot = ε_1 + ε_2 - J_12. Latihan: Tuliskan rumus koreksi E_tot terhadap Σ ε_i untuk atom N-elektron dalam model Hartree.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan prinsip larangan Pauli secara aljabar atau gaya tukar antar-elektron sejajar spin.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu pijakan sebelum peningkatan menuju determinan Slater pada Hartree–Fock (Subbab 4B).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh energi orbital ε_i untuk memperoleh energi total atom tanpa mengurangkan suku interaksi ganda Σ_{i &lt; j} J_ij.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Hartree–Fock dan Suku Tukar Non-Lokal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan operator tukar Fock yang otomatis muncul ketika fungsi gelombang berbentuk determinan Slater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan suku potensial langsung (lokal) dari suku potensial tukar (non-lokal) pada persamaan Fock.</p>
  <h4>Poin bahasan</h4><p>Penurunan persamaan Hartree–Fock dari prinsip variasi atas satu determinan Slater; sifat non-lokal operator tukar K_j yang hanya bekerja antara pasangan elektron berspin sejajar; penghapusan interaksi-diri (self-interaction) karena J_ii - K_ii = 0 secara eksak (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Fock F = h + Σ_j (J_j - K_j), energi total E_HF = Σ h_ii + ½ Σ_{i,j} (J_ij - K_ij).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi suku i = j dalam Σ_{i,j}(J_ij - K_ij) untuk membuktikan bahwa energi interaksi elektron terhadap dirinya sendiri saling meniadakan secara tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gas elektron dan atom kulit tertutup seperti Ne (Z = 10), suku tukar menurunkan energi total beberapa hartree dibandingkan model Hartree biasa sekaligus mengontraksikan jari-jari orbital. Latihan: Mengapa operator tukar K_j hanya muncul untuk pasangan elektron dengan bilangan kuantum spin m_s sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus matriks Roothaan–Hall pada basis Gaussian untuk perhitungan molekul.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis teoretis utama untuk memahami nilai energi orbital dalam tabel periodik (Bab 7 &amp; 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira suku tukar non-lokal dapat ditulis langsung sebagai fungsi potensial titik sederhana V_x(r) tanpa aproksimasi seperti Slater Xα atau DFT.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Koopmans dan Tafsiran Energi Ionisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai eigen energi orbital ε_i langsung dengan energi ionisasi vertikal atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan energi ionisasi dari nilai eigen Hartree–Fock dan menjelaskan mengapa nilainya berbeda sedikit dari eksperimen.</p>
  <h4>Poin bahasan</h4><p>Bukti teorema Koopmans: jika orbital sisa dianggap beku (frozen-orbital approximation) saat satu elektron dilepas, maka I_k ≈ -ε_k; persaingan dua sumber galat yang saling berlawanan arah: relaksasi orbital (cenderung memperbesar prediksi I_k) versus kehilangan korelasi elektron (cenderung memperkecil prediksi I_k) (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen orbital ε_k (negatif untuk keadaan terikat), energi ionisasi eksperimen I_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan I_k ≈ -ε_k sebagai estimasi awal; evaluasi galat ΔI = I_eks - (-ε_k) terhadap orde besar relaksasi dan korelasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atom argon (Z = 18), nilai eigen 3p Hartree–Fock sekitar -16,08 eV, sangat dekat dengan energi ionisasi eksperimen NIST 15,76 eV (selisih ≈0,32 eV karena pembatalan sebagian galat). Latihan: Mengapa teorema Koopmans memberi galat jauh lebih besar saat menaksir energi ionisasi elektron inti 1s (misal pada Ne) dibandingkan elektron valensi?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koreksi ΔSCF (selisih dua perhitungan HF terpisah untuk atom netral dan ion).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterkaitan antara diagram energi orbital dan kurva energi ionisasi Z = 1..36 (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan -ε_k secara eksak dengan energi ionisasi tanpa menyebutkan asumsi orbital beku dan pengabaian energi korelasi.</p>
  </details>
  <details>
  <summary><h3>D. Aproksimasi Thomas–Fermi sebagai Gambaran Statistik</h3></summary>
  <p><strong>Catatan:</strong> Melihat atom berelektron banyak sebagai gas Fermi terdegenerasi dalam sumur potensial nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penskalaan ukuran atom r ∝ Z⁻¹/³ dan energi ikat total E ∝ -Z⁷/³ pada model Thomas–Fermi.</p>
  <h4>Poin bahasan</h4><p>Asumsi banyak elektron yang menempati sel ruang fase dengan kerapatan seragam lokal; persamaan diferensial Thomas–Fermi nonlinier; keunggulan menjelaskan tren global energi ikat total; kegagalan total memprediksi struktur kulit periodik dan ikatan molekul (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan elektron n(r), momentum Fermi p_F(r), dan penskalaan jari-jari R_TF ∝ Z⁻¹/³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum penskalaan E_TF ≈ -0,7687 Z⁷/³ (Hartree) untuk memperkirakan orde besar energi ikat total atom sedang–berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Z = 36 (kripton), model Thomas–Fermi meramalkan energi total ≈ -3.290 E_h (orde besaran sesuai nilai HF ≈ -2.752 E_h meski overestimasi ~20%). Latihan: Jelaskan mengapa model Thomas–Fermi tidak dapat memunculkan lonjakan energi ionisasi pada gas mulia (Z = 2, 10, 18, 36).</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai gambaran tren kasar Z besar; tidak dipakai untuk analisis rinci Z = 1..36.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding konseptual terhadap munculnya struktur kulit diskrit pada Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan prediksi R ∝ Z⁻¹/³ untuk menyimpulkan jari-jari atom selalu mengecil mulus dari Z = 1 ke Z = 36 tanpa lonjakan di tiap periode baru.</p>
  </details>
  <details>
  <summary><h3>E. Sekilas Perluasan Pasca-Hartree–Fock: CI dan DFT</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana fisika atom modern menutup celah energi korelasi di luar satu determinan Slater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip Configuration Interaction (CI) dari Density Functional Theory (DFT).</p>
  <h4>Poin bahasan</h4><p>Superposisi banyak determinan Slater (CI) untuk menangkap korelasi statis dan dinamis; teorema Hohenberg–Kohn dan persamaan Kohn–Sham (DFT) yang memetakan energi sebagai fungsional rapat elektron n(r); akurasi sub-meV untuk spektrum atom ringan–menengah (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat elektron n(r), fungsional energi tukar-korelasi E_xc[n], dan kombinasi linier determinan Ψ_CI = Σ c_I Φ_I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pendekatan berdasarkan tujuan: gunakan HF untuk klasifikasi orbital dasar, CI untuk presisi energi term/transisi, dan DFT untuk atom banyak elektron atau sistem padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atom berilium (Z = 4, 1s² 2s²), pencampuran konfigurasi dekat 1s² 2p² (CI) menangkap sebagian besar korelasi statis karena jarak 2s–2p sangat dekat. Latihan: Mengapa satu determinan Slater murni tidak cukup memodelkan korelasi penuh pada Be?</p>
  <h4>Batas Cakupan</h4><p>Hanya gambaran konseptual tingkat pengantar; tidak menurunkan fungsional GGA/hybrid DFT.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teori medan pusat sebelum masuk ke Prinsip Pauli dan determinan Slater pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi korelasi selalu kecil dan tak relevan untuk urutan tingkat energi di unsur transisi 3d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prinsip Larangan Pauli dan Determinan Slater</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan fondasi kuantum struktur kulit atom melalui antisimetri N-fermion, aturan bilangan kuantum unik, serta kapasitas maksimum tiap subkulit dan kulit utama.</p>
  <details>
  <summary><h3>A. Pernyataan Prinsip Larangan Pauli dan Determinan Slater</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan prinsip larangan sebagai akibat langsung determinan yang memiliki dua baris/kolom identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan determinan Slater untuk N = 3 (litium) dan membuktikan sifat nol apabila dua elektron menempati keadaan kuantum identik.</p>
  <h4>Poin bahasan</h4><p>Konstruksi antisimetri untuk N elektron menggunakan determinan N×N; faktor normalisasi 1/√N!; hilangnya fungsi gelombang bila dua elektron memiliki empat bilangan kuantum (n, l, m_l, m_s) sama; kaitan langsung dengan stabilitas materi dan volume atom (Foot, 2005, Bab 4; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Spin-orbital χ_i(q_j) = φ_{nlm_l}(r_j) σ_{m_s}(s_j), determinan Slater Ψ = (1/√N!) det|χ_i(q_j)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis determinan 3×3 untuk konfigurasi dasar litium 1s² 2s dengan baris (1sα, 1sβ, 2sα). Tukar dua kolom dan periksa perubahan tanda determinan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika elektron ketiga litium dipaksa menempati keadaan 1sα kedua, kolom 1 dan 3 menjadi identik sehingga det = 0 (keadaan mustahil). Latihan: Hitung banyaknya faktor suku hasil ekspansi determinan Slater untuk atom karbon (N = 6) dan neon (N = 10).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi satu determinan untuk kulit tertutup dan keadaan dasar; kombinasi linear multi-determinan dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menentukan kapasitas eksak subkulit atom pada Subbab 5B–5C dan menjadi pilar seluruh tabel periodik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Prinsip Pauli adalah 'gaya tolak magnetik' klasik; ia adalah kendala topologi/simetri intrinsik fungsi gelombang fermion.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas Subkulit s, p, d, f dan Rumus 2(2l+1)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah elektron maksimum yang diizinkan pada setiap subkulit momentum sudut orbital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kapasitas maksimum subkulit (2, 6, 10, 14) dari rentang nilai m_l dan m_s.</p>
  <h4>Poin bahasan</h4><p>Aturan bilangan kuantum: l = 0, 1, ..., n-1; proyeksi m_l = -l, ..., +l (sebanyak 2l+1 nilai); proyeksi spin m_s = ±1/2 (sebanyak 2 nilai); perkalian keduanya menghasilkan kapasitas 2(2l+1) (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum utama n, azimutal l, magnetik m_l, spin m_s, kapasitas subkulit C_l = 2(2l+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan l = 0 (s), 1 (p), 2 (d), dan 3 (f) ke rumus 2(2l+1) untuk membangun tabel kapasitas subkulit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Subkulit d (l = 2) memiliki lima nilai m_l (-2, -1, 0, +1, +2) dikali dua nilai m_s sehingga menampung maksimum 10 elektron. Latihan: Tentukan berapa banyak elektron maksimum yang dapat menghuni subkulit hipotetis g (l = 4) dan h (l = 5).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengisian satu atom netral/ion; tidak membahas kapasitas model kulit nuklir (Wilayah Fisika Nuklir).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas penghitungan elektron pada pengisian tabel periodik Z = 1..36 (Bab 11–16).</p>
  <h4>Kesalahan umum</h4><p>Mengira subkulit 3d dapat menampung lebih dari 10 elektron pada ion transisi atau salah memasangkan m_l = +2 pada subkulit p.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitas Kulit Utama 2n² dan Konsekuensi Gas Mulia</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan kapasitas seluruh subkulit dalam satu bilangan kuantum utama n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa Σ_{l=0}^{n-1} 2(2l+1) = 2n² dan membandingkannya dengan panjang periode tabel periodik.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan deret bilangan ganjil 1 + 3 + 5 + ... + (2n-1) = n² menghasilkan kapasitas kulit 2, 8, 18, 32; penjelasan mengapa panjang periode tabel periodik aktual adalah 2, 8, 8, 18, 18, 32 (bukan 2, 8, 18, 32) akibat pergeseran urutan energi subkulit (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas kulit utama C_n = 2n², nomor kulit K (n=1), L (n=2), M (n=3), N (n=4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan dengan induksi matematika bahwa 2 Σ_{l=0}^{n-1} (2l+1) = 2n².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kulit M (n = 3) berkapasitas 2(3²) = 18 elektron (3s² 3p⁶ 3d¹⁰), tetapi periode 3 berhenti pada argon (Z = 18) setelah 3p⁶ karena 4s terisi lebih dulu dari 3d. Latihan: Hitung kapasitas total kulit N (n = 4) dan rincikan kontribusi keempat subkulitnya.</p>
  <h4>Batas Cakupan</h4><p>Menekankan perbedaan antara kulit utama n dan blok periode kimia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung struktur kulit dengan urutan Madelung/Aufbau pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap akhir periode tabel periodik selalu bertepatan dengan pengisian penuh seluruh subkulit kulit utama n (termasuk d dan f).</p>
  </details>
  <details>
  <summary><h3>D. Hitung Mikrokeadaan (Kombinasi Pauli) pada Subkulit Terisi Sebagian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyaknya susunan elektron yang sah secara Pauli untuk suatu konfigurasi subkulit p^k atau d^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah mikrokeadaan N_mikro = C(2(2l+1), k) sebagai dasar penurunan term spektral.</p>
  <h4>Poin bahasan</h4><p>Masalah kombinatorial menempatkan k fermion tak terbedakan ke dalam g = 2(2l+1) slot spin-orbital unik; simetri lubang-partikel C(g, k) = C(g, g-k) yang menjelaskan kesamaan multiplet antara p² dan p⁴, atau d³ dan d⁷ (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah mikrokeadaan N_mikro = g! / [k! (g-k)!] dengan g = 2(2l+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi faktorial kombinasi dan gunakan simetri lubang-partikel untuk memverifikasi pasangan konfigurasi ekivalen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi karbon 2p² memiliki g = 6, k = 2 sehingga N_mikro = 6×5/2 = 15 mikrokeadaan (yang terurai menjadi ³P [9] + ¹D [5] + ¹S [1] = 15). Latihan: Hitung jumlah mikrokeadaan untuk nitrogen 2p³, besi 3d⁶, dan tembaga 3d⁹.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung total mikrokeadaan sebelum penguraian ke dalam simbol term LS (dirinci pada Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat pemeriksaan wajib saat menurunkan seluruh term spektral yang diizinkan oleh Prinsip Pauli.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan permutasi berurutan g!/(g-k)! alih-alih kombinasi, yang melanggar sifat tak terbedakan elektron.</p>
  </details>
  <details>
  <summary><h3>E. Simetri Lubang–Partikel dan Subkulit Hampir Penuh</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kekosongan elektron (holes) untuk menyederhanakan analisis oksigen, fluor, dan tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesetaraan konfigurasi l^{g-k} dengan k buah lubang dan menuliskan konsekuensinya pada tanda spin-orbit.</p>
  <h4>Poin bahasan</h4><p>Subkulit tertutup memiliki L = 0 dan S = 0 sehingga bersifat isotropik; pengurangan k elektron dari subkulit penuh menghasilkan momentum sudut total identik dengan k elektron, namun konstanta spin-orbit efektif berbalik tanda (multiplet terbalik / inverted multiplet) (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan lubang h = 2(2l+1) - k, multiplet normal versus terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesetaraan term l^k ≡ l^{2(2l+1)-k}; tentukan tanda J dasar dengan aturan Hund ketiga (normal untuk kurang dari separuh, terbalik untuk lebih dari separuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fluor (2p⁵) setara dengan 1 lubang p sehingga hanya memiliki satu term ²P yang terbagi menjadi ²P_{3/2} (dasar) dan ²P_{1/2} (lebih tinggi). Latihan: Tentukan pasangan konfigurasi lubang untuk Mn (3d⁵), Co (3d⁷), dan Ni (3d⁸).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung elemen matriks spin-orbit secara eksplisit melalui koefisien Racah.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci langsung untuk aturan Hund ketiga di Bab 8 dan klasifikasi spektrum unsur p serta d di Bab 11–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom dengan satu elektron kurang dari penuh (seperti 2p⁵) memiliki nilai J terendah di keadaan dasar seperti boron (2p¹).</p>
  </details>
  <details>
  <summary><h3>F. Kestabilan Materi dan Tekanan Degenerasi Elektron (Konteks Fisika)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan Prinsip Larangan Pauli pada skala atom dengan ketegaran zat padat dan batas bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif mengapa Prinsip Pauli mencegah kolaps atom banyak elektron ke kulit 1s.</p>
  <h4>Poin bahasan</h4><p>Peran Pauli dalam menciptakan 'volume' atom yang mencegah semua Z elektron memadat ke keadaan dasar n = 1; lompatan jari-jari atom dari He ke Li dan dari Ne ke Na sebagai bukti makroskopis Prinsip Pauli; keterkaitannya dengan sifat logam dan isolator (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi Fermi E_F, volume atom efektif, energi ikat kulit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi total hipotesis bila semua 10 elektron neon masuk ke 1s (tanpa Pauli) terhadap konfigurasi Pauli 1s² 2s² 2p⁶.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jari-jari atom meningkat tajam ketika elektron ke-3 (Li) dan ke-11 (Na) dipaksa menempati kulit baru (n = 2 dan n = 3) meski muatan inti bertambah. Latihan: Jelaskan mengapa sifat periodik unsur kimia akan lenyap seluruhnya apabila elektron bersifat boson.</p>
  <h4>Batas Cakupan</h4><p>Menjaga fokus pada skala atom; aplikasi astrofisika katai putih hanya disinggung dalam satu kalimat pembanding.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan fondasi teoretis Bab 5 dengan manifestasi nyata tabel periodik Bab 11–18.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan volume atom semata-mata sebagai hasil tolak-menolak elektrostatik klasik antar-kulit elektron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aturan Aufbau dan Prinsip Madelung (n + l)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan urutan pengisian subkulit berdasarkan energi efektif n + l untuk membangun konfigurasi elektron keadaan dasar unsur Z = 1..36.</p>
  <details>
  <summary><h3>A. Aturan Madelung (n + l) dan Urutan Pengisian Subkulit</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis pengurutan energi relatif subkulit untuk atom netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan subkulit dari 1s hingga 4p secara tepat menggunakan aturan (n + l) dan pemecah seri n terkecil.</p>
  <h4>Poin bahasan</h4><p>Aturan Madelung/Klechkowski: (1) subkulit dengan nilai n + l terkecil diisi lebih dulu; (2) jika nilai n + l sama, subkulit dengan nilai n lebih kecil diisi lebih dulu; urutan 1s → 2s → 2p → 3s → 3p → 4s → 3d → 4p yang mencakup penuh unsur Z = 1..36 (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah bilangan kuantum n + l, urutan pengisian subkulit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel (n, l, n+l) untuk subkulit 1s, 2s, 2p, 3s, 3p, 3d, 4s, dan 4p, lalu urutkan secara menaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Subkulit 4s (n+l = 4+0 = 4) mendahului 3d (n+l = 3+2 = 5); sementara 3d (n=3) mendahului 4p (n=4) meski keduanya sama-sama n+l = 5. Latihan: Urutkan subkulit 4d, 5s, 5p, dan 4f menggunakan aturan Madelung untuk melampaui Z = 36.</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai aturan umum untuk atom netral keadaan dasar; memiliki pengecualian pada beberapa unsur transisi seperti Cr dan Cu (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma utama penulisan konfigurasi elektron pada Bab 11–16.</p>
  <h4>Kesalahan umum</h4><p>Mengisi subkulit semata-mata berdasarkan urutan menaik n (mengisi 3d sebelum 4s pada kalium Z = 19 dan kalsium Z = 20).</p>
  </details>
  <details>
  <summary><h3>B. Mengapa 4s Terisi Sebelum 3d pada K dan Ca, Tetapi Terionisasi Lebih Dulu</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan salah satu kesalahpahaman paling klasik dalam fisika atom dan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan urutan pengisian 4s sebelum 3d pada atom netral versus pelepasan elektron 4s lebih dulu pada kation transisi.</p>
  <h4>Poin bahasan</h4><p>Pada Z = 19 (K) dan Z = 20 (Ca), orbital 4s berenergi sedikit lebih rendah dari 3d berkat penetrasi inti; begitu muatan inti Z naik ke 21–30 dan elektron mengisi 3d, ukuran kompak 3d merasakan peningkatan Z_eff drastis sehingga ε_{3d} jatuh DI BAWAH ε_{4s}; akibatnya saat membentuk ion Sc⁺, Fe²⁺, atau Cu⁺, elektron 4s dilepaskan terlebih dahulu (NIST ASD, 2024; Foot, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi orbital ε_{3d} dan ε_{4s} sebagai fungsi Z, konfigurasi ion M⁺ dan M²⁺.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa data NIST energi konfigurasi 3d^{k} 4s² versus 3d^{k+1} 4s¹ untuk atom netral dan ion +1/+2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Besi netral (Fe, Z = 26) memiliki konfigurasi [Ar] 3d⁶ 4s², namun ion Fe²⁺ berkonfigurasi [Ar] 3d⁶ (bukan [Ar] 3d⁴ 4s²). Latihan: Tuliskan konfigurasi elektron keadaan dasar untuk ion Ti²⁺ (Z = 22), V³⁺ (Z = 23), dan Mn²⁺ (Z = 25).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung selisih energi total ΔSCF numerik antara konfigurasi 3d^k 4s² dan 3d^{k+1} 4s¹.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara tajam teori penetrasi (Bab 2B) dengan anomali unsur transisi (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi orbital 4s selalu berada di bawah 3d untuk semua unsur Z = 21..30 dan semua keadaan muatan ion.</p>
  </details>
  <details>
  <summary><h3>C. Notasi Inti Gas Mulia dan Struktur Blok s, p, d</h3></summary>
  <p><strong>Catatan:</strong> Merampingkan penulisan konfigurasi elektron atom sedang melalui simbol inti gas mulia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan konfigurasi lengkap maupun disingkat gas mulia ([He], [Ne], [Ar]) serta mengidentifikasi blok s, p, dan d unsur Z = 1..36.</p>
  <h4>Poin bahasan</h4><p>Daftar inti tertutup: [He] = 1s², [Ne] = [He] 2s² 2p⁶, [Ar] = [Ne] 3s² 3p⁶, [Kr] = [Ar] 3d¹⁰ 4s² 4p⁶; pengelompokan elektron diferensiasi ke blok s (kolom 1–2), blok p (kolom 13–18), dan blok d (kolom 3–12) (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol inti [He], [Ne], [Ar], [Kr]; indeks subkulit valensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan nomor atom inti gas mulia terdekat di bawah Z untuk menentukan jumlah elektron valensi yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silikon (Z = 14) = [Ne] 3s² 3p² (blok p); seng (Z = 30) = [Ar] 3d¹⁰ 4s² (batas blok d). Latihan: Tuliskan konfigurasi inti gas mulia dan blok untuk Z = 16 (S), Z = 23 (V), dan Z = 35 (Br).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada Z = 1..36; blok f (lantanida dan aktinida) hanya disinggung sebagai batas di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dipakai secara konsisten dalam tabel rangkuman Bab 11–16.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan inti [Ar] lalu lupa menghitung dua elektron 4s sebelum masuk ke 3d.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Energi Kompetisi 3d versus 4s di Periode 4</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis jarak energi tipis (~1 eV) antara orbital 3d dan 4s yang melahirkan anomali kromium dan tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa energi total atom—bukan energi satu orbital saja—menentukan konfigurasi pemenang pada Z = 21..30.</p>
  <h4>Poin bahasan</h4><p>Perhitungan energi tukar intra-kulit K(3d,3d) yang besar pada subkulit kompak 3d; persaingan biaya promosi elektron 4s → 3d terhadap keuntungan energi tukar 3d⁵ (Cr) dan 3d¹⁰ (Cu) (Bransden &amp; Joachain, 2003, Bab 7; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi promosi ΔE_prom, energi tukar total N_pair × K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan spin sejajar: pada 3d⁴ 4s² terdapat C(4,2) = 6 pasangan d–d dan 4 pasangan d–s (total 10 pasangan), sedangkan pada 3d⁵ 4s¹ terdapat C(5,2) = 10 pasangan d–d dan 5 pasangan d–s (total 15 pasangan) (Foot, 2005, Bab 4; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi Cr [Ar] 3d⁵ 4s¹ menambah jumlah pasangan spin sejajar secara signifikan sehingga memaksimalkan penurunan energi tukar dan menjadi keadaan dasar (⁷S_3). Latihan: Hitung selisih jumlah pasangan elektron 3d berspin sejajar antara d⁹s² dan d¹⁰s¹ (kasus tembaga).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung integral Slater F² dan F⁴ numerik untuk logam transisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi penjelasan kuantitatif bagi studi khusus Cr dan Cu di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan 'kulit setengah penuh selalu stabil secara ajaib' tanpa menjelaskan peran energi tukar K dan keseimbangan energi total.</p>
  </details>
  <details>
  <summary><h3>E. Batas Validitas Aturan Aufbau pada Keadaan Tereksitasi dan Ion</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan di mana aturan n+l berhenti berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi ketika aturan Madelung gagal memprediksi urutan energi keadaan.</p>
  <h4>Poin bahasan</h4><p>Pada ion bermuatan tinggi (misalnya Sc²⁺, Fe⁶⁺, atau ion hidrogenik), interaksi elektron–elektron melemah relatif terhadap tarik inti sehingga urutan energi kembali mengikuti bilangan kuantum utama n murni (3d jauh di bawah 4s); hal serupa terjadi pada keadaan tereksitasi Rydberg (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan ion bersih q = Z - N, urutan hidrogenik berdasarkan n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji urutan energi dengan membandingkan Z - N: makin tinggi ionisasi, makin dekat potensial efektif ke -Z/r murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atom netral Ca (Z = 20, N = 20) 4s lebih rendah dari 3d, tetapi pada ion Ca²⁺ yang ditambah 1 elektron (Ca⁺) atau seri isoelektronik K-like saat Z ≥ 21 (Sc²⁺), tingkat dasar langsung menjadi [Ar] 3d¹. Latihan: Prediksikan konfigurasi dasar ion Ti³⁺ (Z = 22, N = 19) dan V⁴⁺ (Z = 23, N = 19).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ion positif; tidak membahas resonansi autoinisasi Feshbach.</p>
  <h4>Keterkaitan</h4><p>Menjaga kehati-hatian pembaca agar tidak menerapkan aturan n+l secara membabi buta.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan Madelung untuk menentukan konfigurasi ion positif seperti Fe²⁺ atau Sc²⁺.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tiga Aturan Hund dan Term Spektral Keadaan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menentukan keadaan dasar unik dari satu konfigurasi atom terbuka melalui maksimasi spin S, maksimasi momentum sudut orbital L, dan aturan J.</p>
  <details>
  <summary><h3>A. Aturan Hund Pertama: Maksimasi Spin Total S</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan minimasi tolak-menolak elektrostatik dengan pengisian spin sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai spin total S maksimum yang diizinkan Pauli untuk sembarang konfigurasi p^k atau d^k.</p>
  <h4>Poin bahasan</h4><p>Mekanisme fisis: elektron dengan spin sejajar membentuk lubang Fermi sehingga cenderung saling menjauh (menurunkan energi tolak-menolak 1/r_12); pengisian kotak orbital satu per satu dengan spin paralel sebelum berpasangan; penerapan pada karbon (S = 1), nitrogen (S = 3/2), oksigen (S = 1), dan mangan (S = 5/2) (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Spin total maksimum S_max, multiplisitas 2S + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi g/2 = 2l+1 kotak orbital (m_l = +l ... -l) dengan elektron spin ↑ terlebih dahulu sebelum menempatkan spin ↓.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi oksigen 2p⁴ mengisi (↑↓)(↑)(↑) sehingga tersisa 2 elektron tak berpasangan → S = 1 (triplet, 2S+1 = 3). Latihan: Tentukan nilai S_max dan multiplisitas keadaan dasar untuk Si (3p²), P (3p³), dan Fe (3d⁶).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk menentukan term energi TERENDAH dari satu konfigurasi atom bebas; tidak menentukan urutan term tereksitasi.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep integral tukar K dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengira aturan Hund pertama berlaku untuk memilih urutan antar-konfigurasi berbeda atau selalu berlaku pada semua kompleks molekul medan kuat.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Hund Kedua: Maksimasi Momentum Sudut Orbital L</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai L maksimum yang konsisten dengan S_max dan Prinsip Pauli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai M_L maksimum dari kotak orbital dan menetapkannya sebagai L keadaan dasar.</p>
  <h4>Poin bahasan</h4><p>Secara kualitatif elektron yang mengorbit dalam arah sama (nilai |M_L| besar) cenderung lebih jarang saling bertabrakan secara melingkar sehingga memperkecil energi tolak-menolak; prosedur pengisian kotak dari nilai m_l paling positif (+l) ke negatif (-l) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi maksimum M_L,max = L, notasi huruf S (0), P (1), D (2), F (3), G (4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan nilai m_l seluruh elektron setelah menerapkan aturan pertama secara berurutan dari m_l = +l.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk karbon 2p² (m_l = +1, 0, -1), elektron spin ↑ ditempatkan di +1 dan 0 sehingga L = +1 + 0 = 1 (huruf P, term ³P). Latihan: Tentukan huruf L untuk konfigurasi dasar besi 3d⁶ dan vanadium 3d³.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid pada atom bebas dalam aproksimasi kopling LS.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dua bilangan kuantum utama (S dan L) sebelum penentuan J pada Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kedua elektron 2p² karbon di kotak m_l = +1 dengan spin ↑ lalu mengklaim L = 2 (melanggar Prinsip Pauli!).</p>
  </details>
  <details>
  <summary><h3>C. Aturan Hund Ketiga: Penentuan Momentum Sudut Total J</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat struktur halus terendah berdasarkan keterisian subkulit kurang atau lebih dari separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan J keadaan dasar menggunakan aturan |L - S| (kurang dari setengah penuh) dan L + S (lebih dari setengah penuh).</p>
  <h4>Poin bahasan</h4><p>Asal-usul dari interaksi spin-orbit H_SO = ξ(r) L·S yang positif untuk elektron dan berbalik tanda menjadi negatif untuk lubang pada subkulit lebih dari separuh; kasus subkulit tepat separuh penuh (L = 0) otomatis memberi J = S (Foot, 2005, Bab 5; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Momentum sudut total J (rentang |L-S| sampai L+S), simbol term lengkap ²ˢ⁺¹L_J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa k vs (2l+1): jika k kurang dari (2l+1) pilih J = |L - S|; jika k lebih dari (2l+1) pilih J = L + S; jika k = 2l+1 maka L = 0 dan J = S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karbon 2p² (kurang dari separuh, L=1, S=1) memberi J = |1-1| = 0 → ³P_0; oksigen 2p⁴ (lebih dari separuh, L=1, S=1) memberi J = 1+1 = 2 → ³P_2. Latihan: Tentukan term dasar ²ˢ⁺¹L_J lengkap untuk Ti (3d²), Co (3d⁷), dan Br (4p⁵).</p>
  <h4>Batas Cakupan</h4><p>Aturan ketiga dapat gagal jika terjadi pencampuran konfigurasi berat atau pergeseran ke kopling jj pada atom sangat berat (Z lebih dari 70).</p>
  <h4>Keterkaitan</h4><p>Melengkapi prediksi simbol term NIST bagi seluruh unsur Z = 1..36.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan J = |L - S| pada oksigen (2p⁴) atau fluor (2p⁵) karena lupa bahwa subkulit p yang berisi 4 atau 5 elektron sudah melewati separuh penuh.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Term Dasar Z = 1..18 Terhadap Data NIST</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan aturan teoretis Hund terhadap tabel tingkat energi eksperimen NIST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan mengonfirmasi simbol term dasar untuk unsur periode 1, 2, dan 3.</p>
  <h4>Poin bahasan</h4><p>Kecocokan eksak 100% aturan Hund untuk seluruh unsur periode 1–3; pengulangan pola simetri term di periode 2 (B→Ne) dan periode 3 (Al→Ar); kemunculan term ¹S_0 pada kulit tertutup Be, Mg, He, Ne, Ar (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Deret isostruktur periode 2 dan 3: ²P_{1/2}, ³P_0, ⁴S_{3/2}, ³P_2, ²P_{3/2}, ¹S_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel verifikasi berisi Z, simbol, konfigurasi, term Hund, dan nilai term NIST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Boron (Z = 5, 2p¹) dan aluminium (Z = 13, 3p¹) keduanya memiliki term dasar ²P_{1/2}; fosfor (Z = 15, 3p³) dan nitrogen (Z = 7, 2p³) keduanya ⁴S_{3/2}. Latihan: Verifikasi term dasar silikon (Z = 14) dan belerang (Z = 16) menggunakan aturan Hund.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada keadaan dasar; spektrum tereksitasi dianalisis terpisah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Meneguhkan pemahaman pola periodisitas sifat spektroskopi dan magnetik.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan simbol term gas mulia sebagai ¹S_1 alih-alih ¹S_0.</p>
  </details>
  <details>
  <summary><h3>E. Batas Validitas Aturan Hund pada Keadaan Tereksitasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penerapan berlebihan aturan Hund di luar keadaan dasar konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan contoh eksperimen di mana aturan Hund kedua/ketiga gagal pada tingkat tereksitasi.</p>
  <h4>Poin bahasan</h4><p>Mengapa konfigurasi tereksitasi (seperti 1s 2p helium atau tingkat d tereksitasi pada logam transisi) tidak selalu mematuhi aturan Hund kedua dan ketiga secara ketat; efek korelasi radial berbeda antara singlet dan triplet (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih energi antar-term dalam konfigurasi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan data spektroskopi NIST untuk memverifikasi urutan term tereksitasi alih-alih mengandalkan aturan Hund.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konfigurasi karbon 2p², urutan term sesuai aturan Hund (³P dasar, ¹D menengah, ¹S tertinggi); tetapi pada konfigurasi 3d⁶ 4s¹ atau beberapa konfigurasi tereksitasi Ti, urutan term antar-multiplisitas saling tumpang tindih. Latihan: Mengapa aturan Hund tidak dapat dipakai untuk membandingkan energi ¹S pada konfigurasi 2p² terhadap ³P pada konfigurasi 2p 3s?</p>
  <h4>Batas Cakupan</h4><p>Hanya memberikan kriteria batas kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kopling LS dan struktur halus lengkap pada Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan Hund untuk meranking energi seluruh level tereksitasi dari berbagai konfigurasi berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kopling Momentum Sudut LS (Russell–Saunders) dan Term Spektral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menyusun seluruh term spektral ²ˢ⁺¹L yang sah secara Pauli dari konfigurasi dua elektron non-ekivalen maupun ekivalen.</p>
  <details>
  <summary><h3>A. Elektron Non-Ekivalen versus Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aturan penggabungan L dan S ketika n berbeda versus n dan l sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan seluruh term LS yang diizinkan untuk konfigurasi non-ekivalen seperti np n'p dan membandingkannya dengan np².</p>
  <h4>Poin bahasan</h4><p>Pada elektron non-ekivalen (misal 2p 3p), Prinsip Pauli tidak melarang kombinasi mana pun sehingga semua hasil penjumlahan L = |l_1-l_2|..l_1+l_2 dan S = 0,1 muncul (¹S, ³S, ¹P, ³P, ¹D, ³D); pada elektron ekivalen (2p²), sebagian besar kombinasi gugur dan hanya tersisa ¹S, ³P, ¹D (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi non-ekivalen (n_1 l_1 n_2 l_2) vs ekivalen (nl)^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji kelengkapan daftar term, selalu hitung total degenerasi Σ (2S+1)(2L+1) dan cocokkan terhadap jumlah mikrokeadaan Pauli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi 2p 3p memiliki 6 × 6 = 36 mikrokeadaan yang terurai penuh menjadi ¹S(1)+³S(3)+¹P(3)+³P(9)+¹D(5)+³D(15) = 36. Latihan: Hitung jumlah mikrokeadaan total dan seluruh term yang sah untuk konfigurasi non-ekivalen 3p 3d.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan koefisien Clebsch–Gordan numerik lengkap.</p>
  <h4>Keterkaitan</h4><p>Meneruskan metode hitung mikrokeadaan Pauli dari Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan term ³S, ³D, dan ¹P pada konfigurasi elektron ekivalen 2p².</p>
  </details>
  <details>
  <summary><h3>B. Metode Tabel (M_L, M_S) untuk Elektron Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Prosedur sistematis bebas tebakan untuk memfaktorkan seluruh mikrokeadaan p^k dan d^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks frekuensi (M_L, M_S) bagi konfigurasi p² dan p³ lalu mengekstrak seluruh term LS yang sah.</p>
  <h4>Poin bahasan</h4><p>Langkah baku: (1) daftarkan seluruh mikrokeadaan unik (tanpa duplikasi pasangan Pauli); (2) buat tabel jumlah kemunculan tiap pasangan (M_L, M_S); (3) kupas term dari sudut (M_L, M_S) terbesar satu per satu hingga semua sel tabel bernilai nol (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks frekuensi n(M_L, M_S), rentang M_L = -L..+L dan M_S = -S..+S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kupas setiap term (L, S) dengan mengurangkan angka 1 dari seluruh blok persegi [-L..+L] × [-S..+S] pada tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konfigurasi 2p³ (nitrogen, 20 mikrokeadaan), sel maksimum adalah (M_L = 0, M_S = +3/2) → kupas ⁴S (4); sisa maksimum (2, +1/2) → kupas ²D (10); sisa (1, +1/2) → kupas ²P (6); total 4+10+6 = 20. Latihan: Terapkan metode tabel (M_L, M_S) untuk menurunkan seluruh term konfigurasi 3d² (45 mikrokeadaan: ¹S, ³P, ¹D, ³F, ¹G).</p>
  <h4>Batas Cakupan</h4><p>Praktis hingga konfigurasi p^k dan d²; untuk d³–d⁵ disarankan merujuk tabel standar spektroskopi.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat inti dalam memahami struktur tingkat energi karbon, nitrogen, oksigen, dan titanium.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa total sisa angka tabel menjadi tepat nol di akhir prosedur.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Slater F^k dan G^k dalam Pemisahan Term</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan integral radial elektrostatik yang menentukan jarak energi antar-term LS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan selisih energi antara term ³P, ¹D, dan ¹S dari konfigurasi p² dalam parameter Slater F_2.</p>
  <h4>Poin bahasan</h4><p>Ekspansi multipol 1/r_12 dalam polinomial Legendre P_k(cos θ_12); munculnya integral langsung F^k dan tukar G^k; hasil terkenal untuk p²: E(³P) = F_0 - 5F_2, E(¹D) = F_0 + F_2, E(¹S) = F_0 + 10F_2 sehingga rasio eksperimen [E(¹S)-E(¹D)] / [E(¹D)-E(³P)] bernilai 1,5 (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Slater F^0, F^2, dan versi ternormalisasi F_2 = F^2/25.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio empiris R_p2 = [E(¹S) - E(¹D)] / [E(¹D) - E(³P)] dari data spektrum NIST dan bandingkan dengan prediksi teori 9/6 = 1,50.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada karbon (2p²), NIST mencatat ³P (0 eV), ¹D (1,264 eV), dan ¹S (2,684 eV), sehingga rasio R = 1,420 / 1,264 = 1,12 (menyimpang dari 1,50 karena interaksi konfigurasi). Latihan: Hitung rasio R_p2 untuk atom silikon (3p²) bila E(³P) = 0, E(¹D) = 0,781 eV, dan E(¹S) = 1,909 eV.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji konfigurasi p² secara analitis; rumus d^k memerlukan tabel Racah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan secara kuantitatif ketepatan sekaligus keterbatasan aproksimasi satu-konfigurasi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan selisih ¹D–³P dengan selisih ¹S–¹D.</p>
  </details>
  <details>
  <summary><h3>D. Transisi dari Kopling LS ke Kopling jj pada Atom Berat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran hierarki interaksi seiring meningkatnya nomor atom Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan diagram tingkat energi atom ringan (kopling LS) dari atom berat (kopling jj).</p>
  <h4>Poin bahasan</h4><p>Skala pertumbuhan spin-orbit ∝ Z⁴ dibandingkan skala elektrostatik residu ∝ Z; bagaimana unsur karbon/silikon mematuhi kopling LS dengan baik sedangkan unsur periode 4 (terutama akhir Z ≈ 30–36 seperti Ga–Kr) menunjukkan kopling antara (intermediate coupling) menuju jj (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum individu j_i = l_i ± 1/2, momentum total J = |j_1-j_2|..j_1+j_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah jarak antar-term (misalnya ³P ke ¹D) masih jauh lebih besar daripada lebar pemisahan struktur halus (misalnya ³P_0 ke ³P_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada karbon (2p²), jarak ³P–¹D adalah 10.193 cm⁻¹ sementara lebar ³P_0–³P_2 hanya 43 cm⁻¹ (rasio ~240:1, LS sangat murni). Pada kripton (4p⁵ 5s) atau germanium (4p²), rasio menyempit drastis sehingga kopling mulai bergeser. Latihan: Tentukan pasangan nilai (j_1, j_2) dan total J yang sah untuk konfigurasi np n's dalam batas kopling jj.</p>
  <h4>Batas Cakupan</h4><p>Fokus konseptual pada batas transisi Z ≤ 36; studi lengkap kopling jj murni lazimnya dibahas pada atom Z lebih dari 50.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis term spektral dan menjembatani struktur halus pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aturan seleksi LS ΔS = 0 selalu mutlak tanpa memperhitungkan pencampuran spin-orbit pada atom lebih berat.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Grotrian Sederhana untuk Identifikasi Transisi</h3></summary>
  <p><strong>Catatan:</strong> Membaca struktur term dan garis emisi utama atom banyak elektron melalui diagram tingkat energi vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kolom multiplisitas pada diagram Grotrian dan memeriksa transisi E1 yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Penyusunan kolom tingkat energi berdasarkan (2S+1) dan huruf L; aturan seleksi dipol listrik kopling LS: ΔS = 0, ΔL = 0, ±1 (kecuali 0→0), ΔJ = 0, ±1 (kecuali 0→0), dan wajib berubah paritas (Σ l_i ganjil↔genap) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Paritas P = (-1)^{Σ l_i}, simbol derajat (°) pada term berparitas ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keempat syarat seleksi E1 pada setiap pasangan tingkat dalam diagram Grotrian sebelum menetapkan panjang gelombang transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi ³P_0 → ³S°_1 pada atom magnesium (3s 3p → 3s 4s) mematuhi ΔS = 0, ΔL = -1, ΔJ = +1, dan paritas ganjil→genap sehingga sangat kuat. Latihan: Periksa apakah transisi ⁴S°_{3/2} → ²D°_{3/2} pada nitrogen diizinkan oleh aturan seleksi E1.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kekuatan osilator f_ik atau profil pelebaran garis Doppler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara visual antara konfigurasi elektron dan spektroskopi laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan paritas saat memvalidasi transisi optik yang diizinkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Struktur Halus, Aturan Interval Landé, dan Efek Zeeman</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi gambaran tingkat energi atom banyak elektron dengan interaksi spin-orbit, pembelahan multiplet, dan respons atom dalam medan magnet eksternal.</p>
  <details>
  <summary><h3>A. Interaksi Spin-Orbit dalam Skema LS dan Aturan Interval Landé</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jarak energi antara sublevel J dan J-1 dalam satu multiplet LS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio jarak energi antar-sublevel multiplet dan mengujinya terhadap kemurnian kopling LS.</p>
  <h4>Poin bahasan</h4><p>Bentuk efektif H_SO = A(L,S) L·S; rumus pergeseran energi ΔE_SO(J) = ½ A [J(J+1) - L(L+1) - S(S+1)]; aturan interval Landé: E(J) - E(J-1) = A J; konstanta A positif (multiplet normal) dan negatif (terbalik) (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta spin-orbit multiplet A (cm⁻¹ atau meV), selisih energi sublevel ΔE_{J, J-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio [E(J_max) - E(J_max - 1)] / [E(J_max - 1) - E(J_max - 2)] terhadap nilai teoretis J_max / (J_max - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk term ³P (L = 1, S = 1) dengan J = 0, 1, 2, rasio jarak (E_2 - E_1) : (E_1 - E_0) seharusnya 2 : 1. Pada karbon ³P (0; 16,4; 43,4 cm⁻¹), selisihnya 27,0 : 16,4 = 1,65 (mendekati 2). Latihan: Uji aturan interval Landé pada term ³P magnesium (3s 3p) dengan nilai ³P_0 = 0, ³P_1 = 20,1, dan ³P_2 = 60,8 cm⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan interaksi spin–spin dan spin–orbit lain (Breit) yang kecil pada atom ringan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik langsung kualitas kopling LS (Bab 9D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak antar-sublevel J dalam satu multiplet selalu sama besar.</p>
  </details>
  <details>
  <summary><h3>B. Skala Z⁴ Struktur Halus dan Contoh Doblet Natrium D</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan ukuran pembelahan doublet resonansi dengan nomor atom Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pembelahan doublet resonansi D_1 dan D_2 pada deret logam alkali Li, Na, dan K.</p>
  <h4>Poin bahasan</h4><p>Energi spin-orbit pada elektron valensi alkali yang sebanding dengan Z_eff² Z_int² / (n*)³; perbandingan pemisahan doublet: Li (0,34 cm⁻¹), Na (17,2 cm⁻¹ = 0,597 nm), dan K (57,7 cm⁻¹); efek besar pemisahan pada sifat warna garis spektrum lampu natrium (Foot, 2005, Bab 4; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis doublet Na D_1 (589,592 nm, ²P_{1/2}→²S_{1/2}) dan D_2 (588,995 nm, ²P_{3/2}→²S_{1/2}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih energi doublet ΔE = hc |1/λ_2 - 1/λ_1| dalam cm⁻¹ dan eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih antara Na D_2 (588,995 nm) dan D_1 (589,592 nm) adalah 17,2 cm⁻¹ (2,13 meV). Latihan: Hitung pemisahan panjang gelombang (nm) antara garis doublet K D_2 (766,49 nm) dan D_1 (769,90 nm) dalam satuan cm⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kopling hiperhalus spin inti yang berskala jauh lebih kecil (~10⁻³ cm⁻¹).</p>
  <h4>Keterkaitan</h4><p>Memberi bukti spektroskopi nyata dari peningkatan muatan inti Z pada atom alkali.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai Z penuh untuk elektron valensi alkali tanpa mempertimbangkan perisai kuat oleh kulit dalam.</p>
  </details>
  <details>
  <summary><h3>C. Efek Zeeman Lemah dan Faktor-g Landé</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembelahan sublevel M_J di dalam medan magnet luar lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor-g Landé g_J untuk sembarang term ²ˢ⁺¹L_J dan energi pergeseran Zeeman ΔE_Z.</p>
  <h4>Poin bahasan</h4><p>Syarat medan lemah μ_B B lebih kecil dari pemisahan spin-orbit; faktor g_J = 1 + [J(J+1) + S(S+1) - L(L+1)] / [2J(J+1)]; pergeseran energi ΔE_Z = g_J μ_B B M_J; perbedaan efek Zeeman normal (S = 0, g_J = 1) versus anomali (S ≠ 0) (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Magneton Bohr μ_B = 9,274×10⁻²⁴ J/T = 57,884 μeV/T, faktor-g Landé g_J, proyeksi M_J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung g_J dari (L, S, J) lalu evaluasi ΔE_Z = g_J (57,88 μeV/T) B M_J. Cek sifat khusus g_J = 1 untuk singlet murni dan g_J ≈ 2 untuk keadaan S murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan dasar ²S_{1/2} natrium (L=0, S=1/2, J=1/2), g_J = 2 sehingga pemisahan antara M_J = ±1/2 dalam medan B = 1,0 T ialah 115,8 μeV. Latihan: Hitung nilai g_J untuk tingkat ²P_{1/2} dan ²P_{3/2} atom natrium serta ³P_2 atom karbon.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid dalam rezim medan lemah; pada medan kuat berlaku efek Paschen–Back.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode eksperimental klasik untuk memverifikasi nilai (L, S, J) keadaan dasar tabel periodik.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai faktor-g = 1 ke dalam semua transisi atom berelektron ganjil (efek Zeeman anomali).</p>
  </details>
  <details>
  <summary><h3>D. Efek Paschen–Back dan Rezim Medan Kuat</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji pelepasan kopling L dan S ketika energi magnetik melampaui interaksi spin-orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar medan magnet kritis B_c untuk memasuki rezim Paschen–Back pada atom ringan.</p>
  <h4>Poin bahasan</h4><p>Dalam medan magnet sangat kuat (μ_B B jauh lebih besar dari ΔE_SO), L dan S memprosesi secara independen di sekitar sumbu B sehingga J bukan lagi bilangan kuantum yang baik; formula energi ΔE_PB = μ_B B (M_L + 2 M_S) + A M_L M_S (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan magnet transisi B_c ≈ ΔE_SO / μ_B (T), proyeksi independen M_L dan M_S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir B_c = ΔE_SO(μeV) / 57,88 (T) untuk menentukan apakah medan laboratorium 1–10 T termasuk rezim Zeeman lemah atau Paschen–Back.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Doublet natrium 3p (ΔE_SO = 2,13 meV) memiliki medan kritis B_c ≈ 2.130 / 57,88 ≈ 37 T; sebaliknya untuk litium 2p (ΔE_SO = 42 μeV), B_c hanya ≈ 0,73 T. Latihan: Hitung medan kritis B_c untuk term ³P karbon (E_2 - E_1 = 27 cm⁻¹ ≈ 3,35 meV).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua rezim limit; diagonalisasi matriks penuh Zeeman–spin-orbit pada medan menengah hanya dijelaskan secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum interaksi magnetik atom Z = 1..36.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua atom memerlukan medan magnet ratusan tesla untuk mencapai Paschen–Back; atom ringan seperti helium dan litium sudah mencapainya di bawah 1 T.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Magnetik Dasar Atom: Paramagnetik versus Diamagnetik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan momen magnetik atom terisolasi dengan keterisian subkulitnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan atom netral Z = 1..36 sebagai diamagnetik atau paramagnetik dari konfigurasi keadaan dasarnya.</p>
  <h4>Poin bahasan</h4><p>Atom kulit tertutup (He, Be, Ne, Mg, Ar, Ca, Zn, Kr) memiliki L = 0, S = 0, J = 0 sehingga murni diamagnetik; atom dengan J ≠ 0 memiliki momen magnetik permanen μ = -g_J μ_B J sehingga bersifat paramagnetik; kasus khusus karbon (³P_0) memiliki J = 0 pada tingkat terendah meski S = 1 (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen magnetik efektif μ_eff = g_J √(J(J+1)) μ_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai J keadaan dasar: jika J = 0 tanpa sublevel terdekat → diamagnetik; jika J lebih dari 0 → paramagnetik dengan momen magnetik g_J √(J(J+1)) μ_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atom kromium (Cr, 3d⁵ 4s¹, ⁷S_3) memiliki L = 0, S = 3, g_J = 2, sehingga momen magnetik atom bebasnya mencapai μ_eff = 2√12 ≈ 6,93 μ_B (salah satu tertinggi di periode 4). Latihan: Hitung μ_eff atom bebas untuk nitrogen (⁴S_{3/2}) dan mangan (⁶S_{5/2}).</p>
  <h4>Batas Cakupan</h4><p>Berlaku bagi atom bebas fase gas; sifat feromagnetisme zat padat (Fe, Co, Ni) bergantung pada pita energi kristal di cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan antara konfigurasi elektron dan respons eksperimen Stern–Gerlach pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan atom dengan elektron tak berpasangan pasti memiliki J lebih dari 0 (lupa kasus J = |L - S| = 0 seperti karbon ³P_0 dan titanium ³F_2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Unsur Periode 1 dan 2 (Z = 1 hingga 10): Hidrogen hingga Neon</h2></summary>
<p><strong>Catatan:</strong> Menganalisis urutan pengisian orbital 1s, 2s, dan 2p beserta perubahan energi ionisasi dan term keadaan dasar sepuluh unsur pertama.</p>
  <details>
  <summary><h3>A. Hidrogen dan Helium: Pengisian Kulit K (n = 1)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dasar konfigurasi 1s¹ dan 1s² serta kestabilan kulit tertutup pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan konfigurasi, energi ionisasi pertama, dan simetri spin keadaan dasar H dan He.</p>
  <h4>Poin bahasan</h4><p>Hidrogen (Z=1): 1s¹, ²S_{1/2}, I₁ = 13,598 eV. Helium (Z=2): 1s², ¹S_0, I₁ = 24,587 eV — energi ionisasi tertinggi di seluruh tabel periodik akibat peningkatan muatan inti efektif tanpa perisai kulit dalam (NIST ASD, 2024; Foot, 2005, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Kulit K (n=1), konstanta perisai σ_He ≈ 0,31, muatan inti efektif Z_eff ≈ 1,69.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai I₁ eksperimental terhadap aproksimasi hidrogenik 13,60 × Z_eff² / n² eV untuk menaksir besar efek perisai antar-elektron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk He, Z_eff ≈ √(24,59/13,60) ≈ 1,34 (untuk satu elektron keluar dengan relaksasi ion He⁺) atau 1,69 dari metode variasional energi total. Latihan: Hitung energi pelepasan kedua elektron He sekaligus (I₁ + I₂ = 24,587 + 54,418 eV) dan bandingkan terhadap dua atom hidrogen terpisah.</p>
  <h4>Batas Cakupan</h4><p>Koreksi kuantum elektrodinamika (QED) dan pergeseran Lamb pada He dibahas terpisah pada studi spektroskopi presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik pangkal analisis kenaikan berkala energi ionisasi periode berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi ionisasi helium tepat empat kali energi ionisasi hidrogen (mengabaikan tolakan antar-elektron 1s²).</p>
  </details>
  <details>
  <summary><h3>B. Litium dan Berilium: Awal Blok s Periode 2 (Z = 3–4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perisai hampir sempurna oleh inti gas mulia [He] terhadap elektron valensi 2s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan energi ionisasi drastis dari He ke Li dan kenaikan moderat dari Li ke Be.</p>
  <h4>Poin bahasan</h4><p>Litium (Z=3): [He] 2s¹, ²S_{1/2}, I₁ = 5,392 eV. Berilium (Z=4): [He] 2s², ¹S_0, I₁ = 9,323 eV. Elektron 2s mengalami penetrasi mendekati inti sehingga Z_eff lebih besar daripada yang diprediksi model perisai sempurna Z-2 = 1 (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi inti mulia [He] = 1s², penetrasi orbital 2s, efek defek kuantum δ_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Rydberg termodifikasi I₁ = R_∞ / (n*)² dengan n* = n − δ_s untuk menghitung bilangan kuantum efektif elektron 2s Li dan Be.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Li, n* = √(13,606 / 5,392) = 1,588 sehingga δ_s = 2 − 1,588 = 0,412. Latihan: Hitung n* dan δ_s untuk elektron 2s pertama yang diionisasi dari atom Be (I₁ = 9,323 eV).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sifat kimia kovalen senyawa LiH atau BeCl₂ (dibahas di cabang Fisika Molekul).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana defek kuantum menjadi indikator kuantitatif penetrasi orbital pada atom alkali.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan elektron 1s² menyaring tepat dua satuan muatan sehingga Li diprediksi memiliki I₁ = 13,6/4 = 3,40 eV.</p>
  </details>
  <details>
  <summary><h3>C. Boron dan Karbon: Awal Pengisian Subkulit 2p (Z = 5–6)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji penurunan lokal energi ionisasi pada B serta aturan Hund pada pasangan elektron 2p² karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan anomali I₁(B) kurang dari I₁(Be) dan menentukan triplet keadaan dasar karbon.</p>
  <h4>Poin bahasan</h4><p>Boron (Z=5): [He] 2s² 2p¹, ²P_{1/2}, I₁ = 8,298 eV (turun terhadap Be akibat energi 2p lebih tinggi dan kurang menembus inti). Karbon (Z=6): [He] 2s² 2p², ³P_0, I₁ = 11,260 eV (dua elektron 2p menempati m_l berbeda dengan spin sejajar) (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Penetrasi radial r²|R_{2p}(r)|² di dekat inti, pemisahan orbital 2s–2p, multiplet ³P_0,₁,₂ karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai I₁ dari subkulit 2p¹ terhadap 2s² dengan meninjau suku sentrifugal l(l+1)/(2r²) pada potensial efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penghalang sentrifugal membuat densitas radial elektron 2p lenyap pada r = 0, menurunkan daya tarik inti dibandingkan 2s. Latihan: Daftar seluruh mikrokeadaan yang diizinkan untuk konfigurasi 2p² karbon (15 mikrokeadaan) dan identifikasi mana yang termasuk ³P, ¹D, dan ¹S.</p>
  <h4>Batas Cakupan</h4><p>Hibridisasi sp³ karbon untuk ikatan organik tidak dibahas dalam Fisika Atom.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung struktur kulit subkulit p dengan pengecualian pertama dalam kurva energi ionisasi periode 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan penurunan I₁ dari Be ke B disebabkan oleh tolakan antar-elektron 2p, padahal elektron 2p pada B masih tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Nitrogen dan Oksigen: Efek Subkulit Setengah Penuh 2p³ (Z = 7–8)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kestabilan ekstra pertukaran spin pada nitrogen dan penurunan lokal I₁ pada oksigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan energi pertukaran untuk membenarkan ketidakselarasan I₁(O) kurang dari I₁(N).</p>
  <h4>Poin bahasan</h4><p>Nitrogen (Z=7): [He] 2s² 2p³, ⁴S_{3/2}, I₁ = 14,534 eV — ketiga elektron 2p berjajar paralel sehingga menghasilkan jumlah pasangan pertukaran maksimum (3 pasangan). Oksigen (Z=8): [He] 2s² 2p⁴, ³P_2, I₁ = 13,618 eV — elektron keempat terpaksa berpasangan sehingga menambah tolakan Coulomb antar-elektron pada orbital ruang yang sama (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah pasangan spin paralel N_p = n_↑(n_↑−1)/2 + n_↓(n_↓−1)/2, suku pertukaran K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih jumlah pasangan spin paralel ΔN_p saat ionisasi N → N⁺ (p³ → p²) dibandingkan O → O⁺ (p⁴ → p³) untuk melihat kontribusi stabilisasi pertukaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada N (3↑), N_p = 3; pada N⁺ (2↑), N_p = 1 (hilang 2 pasangan). Pada O (3↑, 1↓), N_p = 3; pada O⁺ (3↑), N_p = 3 (hilang 0 pasangan!). Itulah sebabnya ionisasi O jauh lebih mudah. Latihan: Terapkan analisis ΔN_p yang sama untuk memprediksi tren relatif I₁ pada fosfor (P) dan belerang (S).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan struktur halus triplet oksigen ³P_2,₁,₀ dibahas pada tinjauan transisi spektral terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi model kuantitatif paling jelas untuk anomali periodik blok p pada periode 2 dan 3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut kestabilan setengah penuh semata-mata karena simetri bola abstrak tanpa menyebut energi pertukaran dan tolakan pasangan orbital.</p>
  </details>
  <details>
  <summary><h3>E. Fluorin dan Neon: Penutupan Kulit L (Z = 9–10)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan analisis periode 2 dari pengisian akhir 2p⁵ hingga konfigurasi gas mulia 2p⁶.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan energi ionisasi dan afinitas elektron pada batas kanan periode 2.</p>
  <h4>Poin bahasan</h4><p>Fluorin (Z=9): [He] 2s² 2p⁵, ²P_{3/2}, I₁ = 17,423 eV, EA = 3,401 eV. Neon (Z=10): [He] 2s² 2p⁶, ¹S_0, I₁ = 21,565 eV, EA kurang dari 0 (ion negatif tak stabil) (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekosongan tunggal (hole) 2p⁵, konjugasi partikel-lubang, kulit tertutup 2p⁶.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesetaraan lubang (hole equivalence) untuk menunjukkan bahwa konfigurasi p⁵ menghasilkan term spektral identik dengan p¹ (²P), hanya dengan urutan J terbalik (multiplet inverted).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada B (2p¹), keadaan dasar adalah ²P_{1/2}; pada F (2p⁵), konstanta spin-orbit efektif bertanda negatif sehingga ²P_{3/2} lebih rendah daripada ²P_{1/2}. Latihan: Verifikasi term keadaan dasar O (2p⁴) menggunakan aturan konjugasi lubang terhadap C (2p²).</p>
  <h4>Batas Cakupan</h4><p>Sifat eksimer gas mulia Ne₂* tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kulit L sekaligus menjadi pijakan inti [Ne] bagi unsur periode 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan urutan energi J antara konfigurasi p¹ dan p⁵ tanpa memperhitungkan pembalikan tanda kopling spin-orbit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Unsur Periode 3 (Z = 11 hingga 18): Natrium hingga Argon</h2></summary>
<p><strong>Catatan:</strong> Menelusuri pengulangan periodik pada orbital 3s dan 3p serta menelaah perbandingan kuantitatif terhadap periode 2.</p>
  <details>
  <summary><h3>A. Natrium dan Magnesium: Blok s Periode 3 (Z = 11–12)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku elektron valensi 3s terhadap 2s pada Li dan Be.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung defek kuantum dan energi ionisasi Na dan Mg serta menjelaskan penurunan nilai terhadap periode 2.</p>
  <h4>Poin bahasan</h4><p>Natrium (Z=11): [Ne] 3s¹, ²S_{1/2}, I₁ = 5,139 eV (hanya sedikit lebih rendah dari Li 5,392 eV karena Z_eff naik bersama n). Magnesium (Z=12): [Ne] 3s², ¹S_0, I₁ = 7,646 eV (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Inti gas mulia [Ne] = 1s² 2s² 2p⁶, bilangan kuantum efektif n* = n − δ_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai δ_s untuk Na (n=3) terhadap Li (n=2) menggunakan data I₁ dari NIST ASD untuk melihat pengaruh jumlah elektron inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Na, n* = √(13,606 / 5,139) = 1,627 sehingga δ_s = 3 − 1,627 = 1,373 (meningkat pesat dibanding Li 0,412 akibat perisai inti [Ne] yang jauh lebih tebal). Latihan: Hitung n* dan δ_s untuk Mg (I₁ = 7,646 eV).</p>
  <h4>Batas Cakupan</h4><p>Garis D natrium sebagai standar kalibrasi interferometer dibahas lebih dalam di cabang Optika.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi sifat logam alkali dan alkali tanah dari mekanika kuantum atomik.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan defek kuantum sama untuk semua atom alkali tanpa membedakan ukuran inti [He] dan [Ne].</p>
  </details>
  <details>
  <summary><h3>B. Aluminium dan Silikon: Pengisian Awal Subkulit 3p (Z = 13–14)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kemunculan ulang penurunan energi ionisasi pada transisi s² ke s²p¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan selisih energi ionisasi Al–Mg dan membandingkannya terhadap B–Be.</p>
  <h4>Poin bahasan</h4><p>Aluminium (Z=13): [Ne] 3s² 3p¹, ²P_{1/2}, I₁ = 5,986 eV (turun 1,66 eV dari Mg). Silikon (Z=14): [Ne] 3s² 3p², ³P_0, I₁ = 8,152 eV (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Celah energi 3s–3p, rasio penurunan relatif ΔI₁/I₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih persentase penurunan I₁ pada pasangan (Be → B) dibandingkan (Mg → Al) untuk menguji konsistensi efek penetrasi radial antarperiode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan Be → B sebesar 11,0%, sedangkan Mg → Al mencapai 21,7% akibat radius orbital 3p yang lebih luas dan perisai lebih efektif dari 3s². Latihan: Tuliskan tiga nilai J untuk multiplet ³P silikon dan tentukan keadaan dasarnya.</p>
  <h4>Batas Cakupan</h4><p>Struktur pita semikonduktor kristal silikon berada di cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pola periodik blok p lintas periode.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi subkulit 3d mulai diisi sebelum 3p selesai pada silikon.</p>
  </details>
  <details>
  <summary><h3>C. Fosfor dan Belerang: Anomali Setengah Penuh 3p³ (Z = 15–16)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keberlakuan kembali efek pertukaran spin pada subkulit 3p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa I₁(S) kurang dari I₁(P) dengan besar selisih yang lebih kecil dibanding pasangan N–O.</p>
  <h4>Poin bahasan</h4><p>Fosfor (Z=15): [Ne] 3s² 3p³, ⁴S_{3/2}, I₁ = 10,487 eV. Belerang (Z=16): [Ne] 3s² 3p⁴, ³P_2, I₁ = 10,360 eV. Karena orbital 3p lebih difus dibandingkan 2p, tolakan pasangan Coulomb berkurang sehingga selisih P–S hanya 0,127 eV dibandingkan N–O sebesar 0,916 eV (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tolakan pasangan Coulomb U_{pair} ∝ 1/⟨r⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih ΔI₁ = I₁(p³) − I₁(p⁴) periode 2 (0,916 eV) dan periode 3 (0,127 eV) sebagai fungsi jarak rata-rata ⟨r⟩ orbital p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyusutan drastis selisih anomali membuktikan bahwa energi tolakan antar-elektron menurun kuat seiring pelebaran fungsi gelombang 3p. Latihan: Prediksi apakah selisih As–Se pada periode 4 akan lebih kecil atau lebih besar dibanding P–S.</p>
  <h4>Batas Cakupan</h4><p>Sifat alotropi molekul P₄ dan S₈ tidak termasuk cakupan fisika atom terisolasi.</p>
  <h4>Keterkaitan</h4><p>Menguji kemampuan analisis kuantitatif lintas periode, bukan sekadar menghafal aturan kualitatif.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan anomali setengah penuh selalu bernilai sekitar 1 eV di setiap periode tabel periodik.</p>
  </details>
  <details>
  <summary><h3>D. Klorin dan Argon: Penutupan Subkulit 3p (Z = 17–18)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pencapaian konfigurasi oktet [Ar] dan paradoks afinitas elektron klorin versus fluorin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis I₁, afinitas elektron, dan keteraturan subkulit 3p⁵–3p⁶ pada Cl dan Ar.</p>
  <h4>Poin bahasan</h4><p>Klorin (Z=17): [Ne] 3s² 3p⁵, ²P_{3/2}, I₁ = 12,968 eV, EA = 3,613 eV (tertinggi di seluruh tabel periodik, melampaui F 3,401 eV karena ukuran orbital 3p mengurangi tolakan antar-elektron tambahan). Argon (Z=18): [Ne] 3s² 3p⁶, ¹S_0, I₁ = 15,760 eV (Foot, 2005, Bab 4; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Afinitas elektron (EA), anomali EA(Cl) lebih besar dari EA(F), inti tertutup [Ar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua suku bersaing dalam EA: tarik inti tambahan vs tolakan elektron-elektron pada kulit terluar 2p (padat) dibanding 3p (lebih longgar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meski I₁(F) lebih tinggi 4,45 eV dibanding Cl, tolakan ekstra dalam awan 2p yang sangat rapat menekan EA(F) di bawah EA(Cl) sebesar 0,212 eV. Latihan: Jelaskan mengapa atom Ar stabil dengan konfigurasi 3s² 3p⁶ padahal subkulit 3d (n = 3) belum terisi.</p>
  <h4>Batas Cakupan</h4><p>Keteraturan reaktivitas asam halida HF vs HCl dibahas dalam Fisika Molekul dan Kimia.</p>
  <h4>Keterkaitan</h4><p>Menutup blok utama periode 3 serta menyiapkan jembatan menuju inversi energi 4s–3d pada periode 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi ionisasi dan afinitas elektron selalu naik dan turun serempak tanpa pengecualian F vs Cl.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kuantitatif Periode 2 dan Periode 3</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis pola variasi radial, energi ionisasi, dan celah subkulit s–p antara n = 2 dan n = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pergeseran nilai Z_eff dan skala energi antara dua periode utama pertama.</p>
  <h4>Poin bahasan</h4><p>Kenaikan nilai n dari 2 ke 3 menambah satu simpul radial pada orbital valensi sehingga memperbesar ukuran atomik, menurunkan energi ionisasi rata-rata sebesar 25–35%, serta mengecilkan selisih anomali p³–p⁴ (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio periodik I₁(Z+8)/I₁(Z), jumlah simpul radial (n−l−1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabulasikan rasio I₁(periode 3) / I₁(periode 2) untuk tiap golongan (IA–VIIIA) guna mengidentifikasi golongan dengan penurunan paling tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Golongan IA (Li→Na) hanya turun 4,7%, sedangkan golongan VIIIA (Ne→Ar) turun 26,9% akibat efektivitas penetrasi 3s jauh lebih besar daripada 3p. Latihan: Buat plot sketsa I₁ terhadap Z untuk Z = 1..18 dan tandai keempat puncak/lembah anomali.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup anomali blok d yang belum muncul hingga Z = 21.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan pemahaman periodisitas sebelum memasuki kompleksitas logam transisi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua golongan mengalami laju penurunan energi ionisasi yang seragam saat nomor periode bertambah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Energi Ionisasi, Afinitas Elektron, dan Skala Keteraturan Periodik</h2></summary>
<p><strong>Catatan:</strong> Membangun kerangka analitis tren periodik utama—energi ionisasi bertingkat, afinitas elektron, dan jari-jari atomik—berbasis data NIST.</p>
  <details>
  <summary><h3>A. Energi Ionisasi Pertama (I₁) dan Lonjakan Antar-Kulit</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji definisi spektroskopik energi ionisasi pertama beserta lompatan energi saat memasuki kulit inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan profil kurva I₁(Z) dan memprediksi jumlah elektron valensi dari data ionisasi bertingkat I₁, I₂, I₃, dst.</p>
  <h4>Poin bahasan</h4><p>Energi ionisasi pertama adalah energi minimum untuk melepaskan satu elektron dari atom netral dalam keadaan dasar gas: A → A⁺ + e⁻. Lonjakan tajam terjadi ketika elektron harus dilepas dari kulit n−1 yang lebih dalam dengan perisai sangat kecil (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi ionisasi ke-k (I_k), rasio lonjakan I_{k+1}/I_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis tabel energi ionisasi berurutan I₁..I₅ untuk menentukan lokasi batas antara elektron valensi dan elektron inti mulia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk magnesium (Mg), I₁ = 7,65 eV, I₂ = 15,04 eV, lalu melonjak tajam ke I₃ = 80,14 eV (lebih dari lima kali lipat I₂), menegaskan tepat 2 elektron valensi 3s². Latihan: Identifikasi unsur periode 3 dari data I₁ = 5,99 eV, I₂ = 18,83 eV, I₃ = 28,45 eV, I₄ = 119,99 eV.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran energi ionisasi molekul via fotoelektron UPS berada di luar cakupan Fisika Atom.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat diagnostik eksperimental langsung bagi struktur kulit elektron.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi ionisasi kedua selalu tepat dua kali energi ionisasi pertama karena muatan ion menjadi +1.</p>
  </details>
  <details>
  <summary><h3>B. Energi Ionisasi Bertingkat dan Efek Korelasi Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva kenaikan non-linier I_k akibat berkurangnya tolakan antar-elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi kenaikan I_k menggunakan aturan perisai Slater dan mengevaluasi penyimpangan terhadap nilai eksperimen.</p>
  <h4>Poin bahasan</h4><p>Saat elektron dilepas satu per satu dari atom netral yang sama, jumlah pasangan tolak-menolak menurun sehingga Z_eff bertambah untuk elektron tersisa; kenaikan tajam terjadi lagi pada batas subkulit s/p/d atau saat merusak konfigurasi tertutup (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Deret ion isoelektronik (contoh: Ne, Na⁺, Mg²⁺, Al³⁺).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot √I_k terhadap muatan inti Z pada satu deret isoelektronik untuk menguji keteraturan linier gaya tarik Coulomb efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada deret 1s² 2s² 2p⁶, energi ionisasi naik teratur: Ne (21,56 eV), Na⁺ (47,29 eV), Mg²⁺ (80,14 eV), Al³⁺ (119,99 eV). Latihan: Ekstrapolasi nilai √I₁ secara linier untuk memperkirakan energi ionisasi kelima Si⁴⁺ dan bandingkan dengan literatur.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan koreksi relativistik signifikan untuk ion bermuatan sangat tinggi (Z lebih dari 36).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data spektroskopi ion bermuatan tinggi dengan hukum Moseley dan model perisai.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan energi pelepasan elektron dari atom netral berbeda dengan energi ionisasi berurutan pada satu atom.</p>
  </details>
  <details>
  <summary><h3>C. Afinitas Elektron (EA) dan Kestabilan Anion Gas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis besaran energi yang dilepas ketika atom netral menangkap satu elektron membentuk anion negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa gas mulia, Be, Mg, dan N memiliki afinitas elektron negatif atau sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Afinitas elektron EA = E(A) − E(A⁻) bernilai positif bila anion A⁻ stabil. Pada Be (2s²) dan Mg (3s²), elektron baru terpaksa menempati subkulit p yang lebih tinggi energinya; pada N (2p³), elektron baru merusak kestabilan pertukaran spin setengah penuh sehingga anion N⁻ tidak terikat (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Afinitas elektron EA (eV), energi ikat elektron ekstra, status anion metastabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konfigurasi A⁻ yang terbentuk menggunakan aturan Hund dan selisih energi subkulit untuk memprediksi tanda (positif/negatif) EA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karbon (2p²) menerima elektron menjadi 2p³ yang stabil secara pertukaran sehingga EA(C) = 1,262 eV; nitrogen (2p³) menolak menjadi 2p⁴ sehingga EA(N) negatif. Latihan: Bandingkan EA fosfor (0,747 eV) terhadap nitrogen dan jelaskan peran pelebaran orbital 3p.</p>
  <h4>Batas Cakupan</h4><p>Energi solvasi anion dalam larutan berair termasuk lingkup Termodinamika Kimia.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan gambaran kestabilan elektronik atom di sekitar konfigurasi penuh dan setengah penuh.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan definisi tanda EA dalam fisika (positif = melepas energi / anion stabil) dengan konvensi ΔH afinitas termokimia yang sering bertanda negatif.</p>
  </details>
  <details>
  <summary><h3>D. Jari-Jari Atomik, Kontraksi Baris, dan Efek Perisai d</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji definisi jari-jari radial orbital terluar dan tren penyusutan di sepanjang periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penurunan jari-jari sepanjang periode dan pelambatan penyusutan akibat perisai tidak sempurna subkulit 3d.</p>
  <h4>Poin bahasan</h4><p>Dalam satu periode, penambahan elektron pada kulit yang sama tidak sepenuhnya menyaring kenaikan muatan inti (+1), sehingga Z_eff naik dan awan elektron tertarik lebih dekat. Pada periode 4, munculnya sepuluh elektron 3d yang berpenetrasi lemah menyebabkan kontraksi transisi-d sehingga ukuran Ga sangat dekat dengan Al (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan radial ⟨r⟩_{nl}, jari-jari puncak radial maksimum r_{max}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai ⟨r⟩ = (n²/Z_eff)[1 + ½(1 − l(l+1)/n²)] a₀ untuk memodelkan kontraksi ukuran atom dari K ke Kr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jari-jari atomik kovalen Al ≈ 121 pm dan Ga ≈ 122 pm (hampir identik meski Ga berada satu periode lebih bawah!) karena tambahan muatan inti 10 proton dari Sc–Zn tidak disaring penuh oleh 3d¹⁰. Latihan: Jelaskan mengapa energi ionisasi Ga (5,999 eV) sedikit lebih tinggi dari Al (5,986 eV).</p>
  <h4>Batas Cakupan</h4><p>Jari-jari van der Waals dan jari-jari ionik kisi kristal bergantung pada lingkungan padat dan bukan besaran atom tunggal terisolasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar penting bagi anomali transisi blok d pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran atom selalu naik drastis setiap kali nomor periode bertambah satu di semua golongan.</p>
  </details>
  <details>
  <summary><h3>E. Elektronegativitas Pauling–Mulliken dan Hubungan dengan Besaran Atomik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran atomik dasar (I₁ dan EA) ke skala kecenderungan menarik elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung elektronegativitas Mulliken langsung dari data atomik NIST tanpa melibatkan energi ikatan molekuler.</p>
  <h4>Poin bahasan</h4><p>Skala Mulliken mendefinisikan elektronegativitas absolut atom bebas sebagai rata-rata energi ionisasi pertama dan afinitas elektron: χ_M = (I₁ + EA) / 2, yang sebanding linier dengan skala Pauling empiris (χ_P ≈ 0,336 χ_M − 0,206 untuk eV) (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Elektronegativitas Mulliken χ_M (eV), faktor konversi empiris ke skala Pauling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai I₁ dan EA (dalam eV) dari NIST ASD ke persamaan χ_M = (I₁ + EA) / 2 lalu bandingkan urutan tren terhadap tabel Pauling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk fluorin, χ_M = (17,423 + 3,401)/2 = 10,41 eV; dengan konversi linier χ_P ≈ 0,336 χ_M − 0,206 diperoleh χ_P ≈ 3,29 (sedangkan skala Pauling standar fluorin adalah 3,98; selisih mencerminkan sifat aproksimatif regresi linier antar-skala). Latihan: Hitung χ_M untuk natrium (I₁ = 5,139 eV, EA = 0,548 eV) dan klorin (I₁ = 12,968 eV, EA = 3,613 eV).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan elektronegativitas untuk menghitung persentase karakter ionik ikatan dibahas di Fisika Molekul.</p>
  <h4>Keterkaitan</h4><p>Menjembatani besaran atom murni dengan klasifikasi kimia periodik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai EA negatif dalam rumus rata-rata Mulliken tanpa verifikasi kestabilan anion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Unsur Periode 4 Blok s (Z = 19–20): Kalium dan Kalsium</h2></summary>
<p><strong>Catatan:</strong> Mengkaji pembalikan urutan energi 4s di bawah 3d yang mengawali transisi besar pada periode keempat tabel periodik.</p>
  <details>
  <summary><h3>A. Kalium (Z = 19): Mengapa 4s Terisi Sebelum 3d?</h3></summary>
  <p><strong>Catatan:</strong> Membedah secara kuantitatif kompetisi energi antara orbital 4s dan 3d di luar inti argon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan menggunakan penetrasi radial dan defek kuantum mengapa konfigurasi dasar K adalah [Ar] 4s¹ bukan [Ar] 3d¹.</p>
  <h4>Poin bahasan</h4><p>Pada atom netral K, orbital 4s memiliki tiga simpul radial dan menembus dekat inti atom, sehingga mengalami perisai lebih kecil (Z_eff lebih tinggi) dibanding orbital 3d yang tidak memiliki simpul radial namun terlempar keluar oleh penghalang sentrifugal l(l+1)/(2r²) dengan l=2. Akibatnya I₁(K) = 4,341 eV (4s¹) lebih rendah energinya dibanding tingkat eksitasi 3d¹ sebesar 2,67 eV di atas keadaan dasar (NIST ASD, 2024; Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pengikatan E_{4s} = −4,341 eV, E_{3d} = −1,671 eV pada K netral, defek kuantum δ_{4s} ≈ 2,23.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi tingkat 4s dan 3d pada deret isoelektronik K, Ca⁺, Sc²⁺ untuk menunjukkan bahwa seiring naiknya muatan bersih, orbital 3d segera turun jauh di bawah 4s (kembali ke urutan hidrogenik n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada K netral, 4s lebih stabil 2,67 eV di bawah 3d; pada Ca⁺, selisihnya menyempit menjadi 1,70 eV; pada Sc²⁺, 3d sudah lebih rendah 3,17 eV di bawah 4s! Latihan: Hitung defek kuantum δ_{4s} dan δ_{3d} untuk atom kalium dari nilai energinya.</p>
  <h4>Batas Cakupan</h4><p>Sifat optik uap kalium untuk pendinginan laser tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penjelasan fisik paling mendasar sebelum menelaah pengecualian Cr, Cu, dan urutan ionisasi logam transisi.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan energi orbital E_{4s} kurang dari E_{3d} berlaku mutlak untuk semua atom dan ion tanpa memandang muatan inti efektif.</p>
  </details>
  <details>
  <summary><h3>B. Kalsium (Z = 20): Pengisian Penuh 4s² dan Energi Eksitasi 3d</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji konfigurasi tertutup valensi 4s² pada Ca serta kedekatan tingkat energi eksitasi 4s3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis peningkatan energi ionisasi dari K ke Ca dan peran tolakan antar-elektron 4s².</p>
  <h4>Poin bahasan</h4><p>Kalsium (Z=20): [Ar] 4s², ¹S_0, I₁ = 6,113 eV, I₂ = 11,872 eV. Energi eksitasi terendah menuju 4s3d (³D) berada pada 2,52 eV, memperlihatkan bahwa jarak energi 4s–3d semakin menipis menjelang masuk ke blok d (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi dasar [Ar] 4s², konfigurasi tereksitasi terendah 4s3d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pergeseran Z_eff dari K ke Ca dan bandingkan rasio I₁(Ca)/I₁(K) terhadap rasio I₁(Mg)/I₁(Na).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: I₁(Ca)/I₁(K) = 6,113/4,341 = 1,41; bandingkan dengan Mg/Na = 1,49 dan Be/Li = 1,73. Latihan: Tentukan semua term spektral LS yang muncul dari konfigurasi tereksitasi [Ar] 4s¹ 3d¹ atom kalsium.</p>
  <h4>Batas Cakupan</h4><p>Garis interkombinasi Ca untuk jam optik dibahas pada spektroskopi atom tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Membuka pintu masuk ke kelompok sepuluh logam transisi 3d (Sc–Zn).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan orbital 3d tidak berpengaruh pada struktur tingkat energi rendah atom kalsium.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Energi Relatif 4s versus 3d Sepanjang Deret Isoelektronik</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana penambahan muatan inti mengembalikan urutan hidrogenik n = 3 di bawah n = 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fundamental antara urutan pengisian orbital atom netral dan urutan pelepasan elektron pada ion.</p>
  <h4>Poin bahasan</h4><p>Saat Z bertambah dalam deret isoelektronik [Ar]1e⁻, potensial mendekati potensial Coulomb murni −Z/r sehingga suku hidrogenik −Z²/(2n²) mendominasi atas perisai penetrasi; akibatnya orbital 3d (n=3) runtuh jauh lebih cepat dibandingkan 4s (n=4) (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Asimtot hidrogenik E_{nl} → −Z² R_∞ / n² saat Z → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi E_{3d}/E_{4s} secara analitis untuk Z=19 (K), Z=20 (Ca⁺), Z=21 (Sc²⁺), dan Z=22 (Ti³⁺) menggunakan data tingkat energi NIST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Sc²⁺ (19 elektron), keadaan dasarnya adalah [Ar] 3d¹, bukan [Ar] 4s¹, sehingga ionisasi selalu dimulai dari 4s terlebih dahulu pada logam transisi netral. Latihan: Prediksi konfigurasi keadaan dasar ion V³⁺ dan Fe²⁺ berdasarkan prinsip runtuhnya orbital 3d.</p>
  <h4>Batas Cakupan</h4><p>Efek korelasi konfigurasi multireferensi penuh dibahas dalam kimia kuantum komputasional.</p>
  <h4>Keterkaitan</h4><p>Memecahkan kebingungan klasik mengapa logam transisi melepas elektron 4s sebelum 3d saat membentuk kation.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan elektron terakhir yang masuk menurut aturan Aufbau adalah elektron pertama yang keluar saat ionisasi logam transisi.</p>
  </details>
  <details>
  <summary><h3>D. Defek Kuantum Orbital s, p, d pada Atom Alkali Berat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan besar penetrasi inti untuk l = 0, 1, 2 pada periode 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan tren defek kuantum δ_s lebih besar dari δ_p lebih besar dari δ_d untuk memprediksi struktur spektral kalium.</p>
  <h4>Poin bahasan</h4><p>Pada atom alkali K, defek kuantum terbesar dialami orbital s (δ_s ≈ 2,23) karena tidak ada penghalang sentrifugal; orbital p mengalami perisai sedang (δ_p ≈ 1,77 untuk K 4p); sedangkan orbital d dan f hampir hidrogenik (δ_d ≈ 0,25, δ_f ≈ 0,01) (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum utama efektif n* = n − δ_l.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang gelombang prediksi transisi resonansi 4s → 4p dan 4s → 3d kalium dari nilai δ_l lalu bandingkan dengan tabel NIST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan δ_{4s} = 2,23 (n* = 1,77) dan δ_{4p} = 1,77 (n* = 2,23), diperoleh ΔE = 13,6057 × (1/1,77² − 1/2,23²) = 1,61 eV (λ ≈ 772 nm, dekat garis doublet D kalium 766,5 nm dan 769,9 nm). Latihan: Hitung energi transisi 4s → 5s pada kalium dengan asumsi δ_s hampir konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek pergeseran isotop ³⁹K/⁴¹K.</p>
  <h4>Keterkaitan</h4><p>Menegaskan sifat umum perisai orbital terhadap bilangan kuantum sudut l.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai δ_l yang konstan tanpa menghiraukan ketergantungan lemah δ_l terhadap bilangan kuantum n.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan dari Blok s ke Blok d pada Periode 4</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prasyarat teoretis sebelum menganalisis sepuluh unsur transisi 3d (Z = 21–30).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan peranan bersaing energi orbital 4s/3d dan energi tolakan Coulomb/pertukaran dalam blok d.</p>
  <h4>Poin bahasan</h4><p>Karena selisih energi orbital 4s dan 3d pada Z = 21–30 hanya berkisar beberapa eV—sebanding dengan energi tolakan pasangan (U) dan energi pertukaran (K)—sedikit perubahan muatan inti atau pengisian subkulit mampu membalik konfigurasi terendah antara 3dⁿ4s², 3dⁿ⁺¹4s¹, dan 3dⁿ⁺² (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Persaingan ΔE_{orb} = ε_{3d} − ε_{4s} versus ΔE_{ee} (tolakan + pertukaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram energi skematis untuk mengidentifikasi tiga suku yang menentukan pemenang konfigurasi dasar atom blok d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika selisih ε_{3d} − ε_{4s} turun di bawah biaya tolakan pasangan di dalam orbital 4s², satu elektron 4s melompat ke 3d untuk menghemat energi tolakan sekaligus memperoleh energi pertukaran. Latihan: Sebutkan dua unsur periode 4 yang mengalami lompatan elektron 4s → 3d pada keadaan dasar.</p>
  <h4>Batas Cakupan</h4><p>Pembelahan medan kristal kompleks logam transisi dibahas di cabang Kimia Anorganik dan Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan secara mulus analisis sepuluh unsur transisi pada Bab 14 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan seluruh konfigurasi blok d hanya dengan mengurutkan energi orbital satu-elektron ε_{nl}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Logam Transisi 3d Pertama (Z = 21–25): Skandium hingga Mangan</h2></summary>
<p><strong>Catatan:</strong> Mengkaji pengisian awal orbital 3d dari satu hingga lima elektron, termasuk anomali kromium (Z = 24).</p>
  <details>
  <summary><h3>A. Skandium dan Titanium (Z = 21–22): Awal Blok d</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konfigurasi dan term keadaan dasar dua logam transisi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan tiga aturan Hund pada konfigurasi 3d¹ dan 3d² untuk mendapatkan ²D_{3/2} dan ³F_2.</p>
  <h4>Poin bahasan</h4><p>Skandium (Z=21): [Ar] 3d¹ 4s², ²D_{3/2}, I₁ = 6,561 eV. Titanium (Z=22): [Ar] 3d² 4s², ³F_2, I₁ = 6,828 eV. Subkulit 4s² bersifat kulit tertutup (L=0, S=0, J=0) sehingga tidak mengubah term LS yang ditentukan murni oleh elektron 3d (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Term ²D_{3/2} (Sc), ³F_2 (Ti), aturan kurang dari setengah penuh J = |L − S|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan nilai m_l maksimum yang diizinkan untuk konfigurasi 3d² guna menemukan L = 2+1 = 3 (F), S = 1 (triplet), lalu J = |3−1| = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Ti (3d²), L=3, S=1 sehingga J dapat bernilai 2, 3, 4; karena kurang dari setengah penuh, ³F_2 adalah keadaan dasar. Latihan: Daftar semua lima term LS yang diizinkan oleh prinsip Pauli untuk konfigurasi d² (³F, ³P, ¹G, ¹D, ¹S) dan hitung total mikrokeadaannya (harus 45).</p>
  <h4>Batas Cakupan</h4><p>Struktur kristal heksagonal rapat (hcp) Ti murni tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesetaraan formal penentuan term d² terhadap p² namun dalam ruang 5 orbital.</p>
  <h4>Kesalahan umum</h4><p>Mengira L maksimum untuk d² adalah 2+2 = 4 (melupakan prinsip Pauli yang melarang dua elektron spin sejajar mengisi m_l = +2).</p>
  </details>
  <details>
  <summary><h3>B. Vanadium (Z = 23): Konfigurasi 3d³ 4s² dan Kompetisi Term</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kestabilan spin kuartet (S = 3/2) pada tiga elektron 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan keadaan dasar vanadium dan menganalisis energi ionisasinya terhadap Ti dan Cr.</p>
  <h4>Poin bahasan</h4><p>Vanadium (Z=23): [Ar] 3d³ 4s², ⁴F_{3/2}, I₁ = 6,746 eV. Tiga elektron 3d menempati m_l = +2, +1, 0 sehingga L = 3 (F), S = 3/2 (kuartet), J = |3 − 3/2| = 3/2 (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuartet ⁴F_{3/2}, total 120 mikrokeadaan untuk d³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah kombinasi C(10, 3) = 120 mikrokeadaan dan gunakan tiga aturan Hund untuk menyaring keadaan dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meski term dengan S = 3/2 juga mencakup ⁴P (L=1), aturan Hund kedua memilih ⁴F (L=3) sebagai yang terendah. Latihan: Verifikasi jumlah kombinasi mikrokeadaan untuk konfigurasi d⁴ dan d⁵.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bilangan oksidasi V²⁺ hingga V⁵⁺ dalam kimia larutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi progresi L dan S pada separuh awal subkulit 3d.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai J = L + S = 9/2 pada vanadium yang sebenarnya kurang dari setengah penuh.</p>
  </details>
  <details>
  <summary><h3>C. Kromium (Z = 24): Anomali 3d⁵ 4s¹ dan Energi Pertukaran</h3></summary>
  <p><strong>Catatan:</strong> Membedah secara ketat penyebab fisis konfigurasi kromium menyimpang dari prediksi sederhana Aufbau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara kuantitatif bagaimana energi pertukaran 6 elektron sejajar melampaui biaya promosi 4s → 3d.</p>
  <h4>Poin bahasan</h4><p>Kromium (Z=24): [Ar] 3d⁵ 4s¹, ⁷S_3, I₁ = 6,767 eV — bukan [Ar] 3d⁴ 4s² (⁵D_0). Konfigurasi 3d⁵ 4s¹ memiliki lima elektron 3d sejajar (10 pasangan pertukaran) ditambah satu elektron 4s sejajar sehingga menghilangkan tolakan pasangan Coulomb dalam orbital 4s² sekaligus memaksimalkan energi pertukaran total (Foot, 2005, Bab 4; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Term septet ⁷S_3 (L=0, S=3, J=3), tingkat eksitasi 3d⁴ 4s² (⁵D_0) berada 0,96 eV lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah pasangan pertukaran spin paralel N_p pada 3d⁴ 4s² (C(4,2) = 6 pasangan intrakulit d–d) dibandingkan 3d⁵ 4s¹ (C(5,2) = 10 pasangan intrakulit d–d ditambah 5 pasangan antarkulit d–s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih energi total antara keadaan dasar 3d⁵ 4s¹ (⁷S_3) dan konfigurasi Aufbau 3d⁴ 4s² (⁵D_0) pada Cr terukur secara spektroskopi sebesar 0,96 eV. Latihan: Mengapa tungsten (W, periode 6) justru tetap berkonfigurasi 5d⁴ 6s² sementara molibdenum (Mo, periode 5) mengikuti kromium dengan 4d⁵ 5s¹?</p>
  <h4>Batas Cakupan</h4><p>Anomali unsur Z lebih dari 36 hanya disinggung sebagai pembanding konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus utama kegagalan aturan Aufbau naif dan kemenangan analisis interaksi banyak elektron.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan kromium 3d⁵ 4s¹ hanya disebabkan 'simetri bola subkulit setengah penuh' tanpa menghitung pengurangan tolakan pasangan 4s².</p>
  </details>
  <details>
  <summary><h3>D. Mangan (Z = 25): Konfigurasi 3d⁵ 4s² dan Puncak Energi Ionisasi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kestabilan ekstra elektron 4s² di atas subkulit setengah penuh 3d⁵.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan energi ionisasi Cr, Mn, dan Fe serta menurunkan term ⁶S_{5/2} mangan.</p>
  <h4>Poin bahasan</h4><p>Mangan (Z=25): [Ar] 3d⁵ 4s², ⁶S_{5/2}, I₁ = 7,434 eV — lonjakan lokal yang nyata dibandingkan Cr (6,767 eV) karena pelepasan elektron 4s dari kulit tertutup 4s² jauh lebih sukar dibanding pelepasan 4s¹ pada Cr (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Term sektet ⁶S_{5/2} (L=0, S=5/2, J=5/2), simetri bola murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai I₁ dari Sc (6,56 eV) ke Mn (7,43 eV) dan jelaskan mengapa kenaikan rata-rata sepanjang blok d begitu landai dibandingkan periode 2–3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan elektron ke subkulit 3d yang berada di dalam 4s memberikan perisai yang cukup baik (σ ≈ 0,85), sehingga Z_eff bagi elektron 4s naik perlahan. Latihan: Hitung faktor-g Landé g_J dan momen magnetik efektif μ_eff atom mangan bebas.</p>
  <h4>Batas Cakupan</h4><p>Struktur kristal kompleks α-Mn tidak termasuk lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggambarkan transisi tepat di titik tengah (setengah penuh) subkulit 3d.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi ionisasi mangan naik tajam hanya karena kehilangan satu elektron dari 3d⁵, padahal elektron pertama yang keluar adalah 4s.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Magnetik Atom Bebas Skandium hingga Mangan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai J dan faktor-g Landé dengan besar momen magnetik paramagnetik atom fase gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan μ_eff atom bebas Sc, Ti, V, Cr, dan Mn.</p>
  <h4>Poin bahasan</h4><p>Seluruh unsur Sc–Mn memiliki keadaan dasar dengan J lebih dari 0 sehingga bersifat paramagnetik. Kromium menonjol dengan μ_eff = 2√12 ≈ 6,93 μ_B akibat enam spin sejajar (L=0, S=3) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen magnetik efektif μ_eff = g_J √(J(J+1)) μ_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai g_J lalu μ_eff untuk tiap unsur Z = 21..25 dan identifikasi nilai tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ti (³F_2) memiliki g_J = 2/3, sehingga μ_eff = (2/3)√6 ≈ 1,63 μ_B (jauh lebih kecil dari momen spin murni 2√2 ≈ 2,83 μ_B akibat pembatalan L dan S). Latihan: Hitung μ_eff untuk Sc (²D_{3/2}) dan V (⁴F_{3/2}).</p>
  <h4>Batas Cakupan</h4><p>Sifat magnetik padatan logam Ti atau Cr (antiferomagnetik) dibahas di Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4><p>Menyajikan prediktabilitas kuantitatif sebelum eksperimen Stern–Gerlach pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus spin-saja √(n(n+2)) μ_B untuk atom bebas di mana momentum sudut orbital L tidak teredam (unquenched).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Logam Transisi 3d Kedua (Z = 26–30): Besi hingga Seng</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pembalikan urutan multiplet pada paruh kedua subkulit 3d, anomali tembaga (Z = 29), serta penutupan blok d pada seng.</p>
  <details>
  <summary><h3>A. Besi, Kobalt, dan Nikel (Z = 26–28): Paruh Kedua Subkulit 3d</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konfigurasi dan term keadaan dasar terbalik (J = L + S) pada trio unsur besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan Hund ketiga (lebih dari setengah penuh) untuk menghasilkan ⁵D_4, ⁴F_{9/2}, dan ³F_4.</p>
  <h4>Poin bahasan</h4><p>Besi (Z=26): [Ar] 3d⁶ 4s², ⁵D_4, I₁ = 7,902 eV. Kobalt (Z=27): [Ar] 3d⁷ 4s², ⁴F_{9/2}, I₁ = 7,881 eV. Nikel (Z=28): [Ar] 3d⁸ 4s², ³F_4, I₁ = 7,640 eV — pada atom bebas Ni, tingkat 3d⁹ 4s¹ (³D_3) terletak sangat dekat, hanya 0,025 eV di atas keadaan dasar! (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan konjugasi lubang d⁶ ≡ d⁴, d⁷ ≡ d³, d⁸ ≡ d² dengan urutan J terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan lubang d^{10−k} untuk memperoleh (L, S) langsung dari hasil Z=21..24 lalu pilih J = L + S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nikel d⁸ setara 2 lubang d² sehingga menghasilkan term ³F, lalu karena lebih dari setengah penuh J = 3+1 = 4 → ³F_4. Latihan: Tunjukkan kesetaraan energi dekat antara 3d⁸ 4s² (³F_4) dan 3d⁹ 4s¹ (³D_3) pada nikel (hanya 205 cm⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Feromagnetisme kristal padat Fe, Co, Ni ditentukan oleh interaksi pertukaran pita energi di cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa bahkan energi total konfigurasi dasar nikel berada di ambang perpindahan 4s → 3d.</p>
  <h4>Kesalahan umum</h4><p>Memilih J = |L − S| pada Fe, Co, atau Ni karena lupa bahwa d⁶, d⁷, d⁸ sudah lebih dari setengah penuh.</p>
  </details>
  <details>
  <summary><h3>B. Tembaga (Z = 29): Anomali 3d¹⁰ 4s¹ dan Kulit d Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membedah stabilitas pengisian penuh 3d¹⁰ yang melampaui biaya pengosongan satu elektron 4s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis struktur tingkat energi atom tembaga dan menjelaskan mengapa I₁(Cu) = 7,726 eV jauh melampaui alkali K.</p>
  <h4>Poin bahasan</h4><p>Tembaga (Z=29): [Ar] 3d¹⁰ 4s¹, ²S_{1/2}, I₁ = 7,726 eV — konfigurasi 3d⁹ 4s² (²D_{5/2}) berada 1,39 eV lebih tinggi. Elektron 4s¹ tembaga terasa jauh lebih terikat daripada 4s¹ kalium (4,341 eV) karena sepuluh elektron 3d hanya menyaring sebagian tambahan +10 proton inti (Bransden &amp; Joachain, 2003, Bab 7; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Kulit d tertutup penuh 3d¹⁰, term ²S_{1/2}, efek perisai tak sempurna subkulit d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan muatan inti efektif Z_eff elektron 4s¹ antara K (I₁=4,34 eV) dan Cu (I₁=7,73 eV) menggunakan rumus Rydberg termodifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan 10 elektron 3d meningkatkan Z_eff bagi elektron 4s secara drastis sehingga Cu hampir 3,4 eV lebih sulit diionisasi dibandingkan K. Latihan: Mengapa energi ionisasi kedua tembaga (I₂ = 20,29 eV) melonjak tajam dibandingkan seng (I₂ = 17,96 eV)?</p>
  <h4>Batas Cakupan</h4><p>Sifat konduktivitas listrik dan warna kemerahan logam Cu dibahas dalam Fisika Zat Padat dan Optika.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan simetris terhadap anomali kromium (3d⁵ 4s¹) dan menjelaskan perilaku ion Cu⁺ vs Cu²⁺.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tembaga punya konfigurasi sama dengan kalium berarti kedua unsur memiliki energi ionisasi yang serupa.</p>
  </details>
  <details>
  <summary><h3>C. Seng (Z = 30): Penutupan Blok d dan Kenaikan Energi Ionisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji penyelesaian konfigurasi 3d¹⁰ 4s² dan kemiripannya dengan atom gas mulia pada sifat magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan lonjakan I₁(Zn) = 9,394 eV dan sifat diamagnetik murni atom seng.</p>
  <h4>Poin bahasan</h4><p>Seng (Z=30): [Ar] 3d¹⁰ 4s², ¹S_0, I₁ = 9,394 eV. Baik subkulit 3d maupun 4s terisi penuh sehingga L = 0, S = 0, J = 0; eksitasi terendah menuju 3d¹⁰ 4s 4p membutuhkan energi tinggi sebesar 4,01 eV (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi tertutup ganda 3d¹⁰ 4s², term ¹S_0, diamagnetik murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan I₁(Zn) = 9,394 eV terhadap I₁(Ca) = 6,113 eV untuk mengukur besar kontraksi perisai blok d secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lonjakan +3,28 eV dari Ca ke Zn sepenuhnya disebabkan perisai sepuluh elektron 3d yang tidak sempurna (setara ΔZ_eff ≈ +0,5 satuan terhadap 4s). Latihan: Verifikasi urutan term eksitasi terendah Zn (³P_0,₁,₂ dan ¹P_1) dari konfigurasi 4s4p.</p>
  <h4>Batas Cakupan</h4><p>Sifat optik uap seng untuk lampu ultraviolet dibahas pada materi spektroskopi terapan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok transisi 3d dan menyiapkan landasan bagi blok p periode 4 (Ga–Kr).</p>
  <h4>Kesalahan umum</h4><p>Mengklasifikasikan seng sebagai logam transisi aktif dengan orbital d tak penuh.</p>
  </details>
  <details>
  <summary><h3>D. Tren Energi Ionisasi Sepanjang Deret Transisi 3d (Sc–Zn)</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis pola kenaikan landai energi ionisasi pertama serta pengecualian Cr, Ni, dan Cu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan dan menjelaskan kurva I₁(Z) Z = 21..30 beserta anomali energi ionisasi kedua I₂(Z).</p>
  <h4>Poin bahasan</h4><p>Sepanjang Z=21..30, I₁ hanya naik sekitar 2,8 eV (dari 6,56 eV ke 9,39 eV) karena elektron tambahan masuk ke subkulit 3d dalam. Namun, pada energi ionisasi kedua I₂(Z), terlihat dua puncak mencolok di Cr⁺ (16,49 eV, melepas dari 3d⁵) dan Cu⁺ (20,29 eV, melepas dari 3d¹⁰) (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva I₁(Z) dan I₂(Z) blok 3d, stabilitas relatif konfigurasi d⁵ dan d¹⁰.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabulasikan nilai I₁ dan I₂ seluruh unsur Z=21..30 dari NIST dan tandai kedua puncak stabilitas pada kation Cr⁺ dan Cu⁺.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ionisasi kedua Mn (Mn⁺: 3d⁵ 4s¹ → Mn²⁺: 3d⁵) hanya 15,64 eV, lebih rendah dari Cr⁺ (16,49 eV) yang harus memecah 3d⁵ setengah penuh. Latihan: Jelaskan mengapa I₃(Fe) = 30,65 eV lebih kecil daripada I₃(Mn) = 33,67 eV.</p>
  <h4>Batas Cakupan</h4><p>Data energi ionisasi ketiga dan keempat di luar analisis kestabilan d⁵/d¹⁰ hanya dicantumkan sebagai rujukan.</p>
  <h4>Keterkaitan</h4><p>Menyajikan gambaran komprehensif energetika atom blok d sebelum berpindah ke blok p.</p>
  <h4>Kesalahan umum</h4><p>Mencari puncak kestabilan d⁵ dan d¹⁰ pada kurva I₁ saja padahal puncaknya jauh lebih jelas terlihat pada kurva I₂.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Interaksi Konfigurasi (CI) Dekat Ambang Blok d</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batasan pendekatan satu konfigurasi ketika dua susunan elektron memiliki energi hampir sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa keadaan dasar atom berat seperti Ni dan Cr memerlukan pencampuran konfigurasi untuk akurasi spektroskopik.</p>
  <h4>Poin bahasan</h4><p>Bila dua konfigurasi berbeda (seperti 3d⁸ 4s² dan 3d⁹ 4s¹ pada Ni) memiliki paritas sama dan selisih energi kecil, interaksi Coulomb residual mencampurkan keduanya sehingga fungsi gelombang aktual berbentuk |Ψ⟩ = c₁|Φ₁⟩ + c₂|Φ₂⟩ (Foot, 2005, Bab 4; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pencampuran konfigurasi c₁, c₂, syarat paritas sama P = (−1)^{Σl_i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa paritas dari 3d⁸ 4s² (genap) dan 3d⁹ 4s¹ (genap) untuk membuktikan keduanya diizinkan bercampur oleh Hamiltonian Coulomb.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi 3d⁹ 4s¹ dan 3d⁸ 4s² sama-sama memiliki paritas genap karena Σl untuk 3d adalah genap dan s memiliki l=0. Latihan: Periksa apakah konfigurasi 3d⁹ 4p¹ memiliki paritas yang sama untuk bercampur dengan 3d⁸ 4s².</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik CI skala besar menggunakan superkomputer berada di luar cakupan buku teks dasar.</p>
  <h4>Keterkaitan</h4><p>Memberikan apresiasi jujur terhadap batas validitas tabel konfigurasi elektron tunggal.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua konfigurasi berparitas berlawanan dapat saling bercampur oleh gaya tolak Coulomb antar-elektron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Unsur Periode 4 Blok p (Z = 31–36): Galium hingga Kripton</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan pemetaan Z = 1..36 dari dimulainya pengisian orbital 4p pada galium hingga penutupan kulit valensi pada gas mulia kripton.</p>
  <details>
  <summary><h3>A. Galium dan Germanium (Z = 31–32): Awal Blok 4p Setelah Kontraksi d</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kembalinya penurunan energi ionisasi s²→p¹ dan efek sisa kontraksi transisi 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa I₁(Ga) = 5,999 eV sedikit lebih tinggi dari I₁(Al) = 5,986 eV meski berada satu periode di bawahnya.</p>
  <h4>Poin bahasan</h4><p>Galium (Z=31): [Ar] 3d¹⁰ 4s² 4p¹, ²P_{1/2}, I₁ = 5,999 eV. Germanium (Z=32): [Ar] 3d¹⁰ 4s² 4p², ³P_0, I₁ = 7,899 eV. Penurunan tajam dari Zn (9,394 eV) ke Ga (5,999 eV) sebesar 3,395 eV merupakan lompatan energi subkulit s–p terbesar di sepanjang Z=1..36 (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Inti kuasi-mulia [Ar] 3d¹⁰, anomali periode 4 I₁(Ga) lebih besar dari I₁(Al).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren I₁ dari atas ke bawah pada golongan IIIA (B: 8,30, Al: 5,99, Ga: 6,00 eV) untuk mengisolasi dampak perisai lemah 3d¹⁰.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Efek peningkatan n (seharusnya menurunkan I₁) terimbangi habis oleh tambahan muatan inti 10 proton transisi d yang disaring tak sempurna oleh 3d¹⁰. Latihan: Prediksi sifat tren yang sama pada pasangan Si vs Ge.</p>
  <h4>Batas Cakupan</h4><p>Sifat semikonduktor GaAs dan Ge tidak dibahas di luar kerangka atom terisolasi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan bahwa sejarah pengisian subkulit dalam (3d) meninggalkan jejak permanen pada sifat blok p di atasnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi ionisasi selalu turun mulus dari atas ke bawah di semua golongan blok p.</p>
  </details>
  <details>
  <summary><h3>B. Arsenik dan Selenium (Z = 33–34): Pengulangan Anomali p³–p⁴ di Periode 4</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsistensi kestabilan setengah penuh 4p³ pada arsenik dan penurunan lokal pada selenium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur selisih I₁(As) − I₁(Se) dan membandingkannya terhadap pasangan N–O serta P–S.</p>
  <h4>Poin bahasan</h4><p>Arsenik (Z=33): [Ar] 3d¹⁰ 4s² 4p³, ⁴S_{3/2}, I₁ = 9,789 eV. Selenium (Z=34): [Ar] 3d¹⁰ 4s² 4p⁴, ³P_2, I₁ = 9,752 eV. Selisih anomali menyusut tajam menjadi hanya 0,037 eV (dibanding 0,127 eV pada P–S dan 0,916 eV pada N–O) akibat ekspansi radial orbital 4p (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan selisih anomali setengah penuh: 0,916 → 0,127 → 0,037 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot ketiga nilai ΔI₁ terhadap nomor periode n = 2, 3, 4 untuk memperlihatkan tren pelemahan tolakan pasangan Coulomb antar-elektron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan energi tolakan pasangan berbanding terbalik dengan radius orbital p yang makin melebar dari 2p ke 4p. Latihan: Verifikasi term keadaan dasar As dan Se menggunakan aturan Hund.</p>
  <h4>Batas Cakupan</h4><p>Alotropi dan toksisitas biologis senyawa arsenik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan bukti empiris tren kuantitatif efek pertukaran spin pada seluruh blok p Z=1..36.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran pelebaran fungsi gelombang dalam mengecilnya selisih energi ionisasi As–Se.</p>
  </details>
  <details>
  <summary><h3>C. Bromin dan Kripton (Z = 35–36): Penutupan Periode 4</h3></summary>
  <p><strong>Catatan:</strong> Menutup deret Z = 1..36 dengan konfigurasi halogen Br dan gas mulia Kr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau konfigurasi, energi ionisasi, afinitas elektron, dan pemisahan spin-orbit pada batas akhir Z = 36.</p>
  <h4>Poin bahasan</h4><p>Bromin (Z=35): [Ar] 3d¹⁰ 4s² 4p⁵, ²P_{3/2}, I₁ = 11,814 eV, EA = 3,364 eV. Kripton (Z=36): [Ar] 3d¹⁰ 4s² 4p⁶, ¹S_0, I₁ = 14,000 eV. Pada Z=36, struktur halus multiplet 4p⁵ bromin sudah sangat lebar (3.685 cm⁻¹ ≈ 0,457 eV), jauh melampaui fluorin (404 cm⁻¹) akibat penskalaan Z⁴ (Foot, 2005, Bab 5; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Penskalaan spin-orbit ΔE_{SO} ∝ Z_eff⁴, konfigurasi tertutup akhir [Kr].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio pemisahan spin-orbit Br (3.685 cm⁻¹) terhadap Cl (882 cm⁻¹) dan F (404 cm⁻¹) untuk menunjukkan transisi bertahap menuju kopling jj pada unsur lebih berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Besarnya pemisahan 0,457 eV pada Br menandakan interaksi spin-orbit bukan lagi koreksi kecil yang terabaikan dibandingkan struktur energi elektronik kasar. Latihan: Hitung perkiraan Z_eff relatif menggunakan hukum penskalaan Z_eff⁴ / n³ antara Cl dan Br.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup unsur Z ≥ 37 (rubidium ke atas) yang memerlukan pertimbangan relativistik makin dominan.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan cakupan utama seluruh 36 unsur pertama yang diamanatkan buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kopling LS tetap sempurna dengan ketelitian sama dari Z=5 (boron) hingga Z=35 (bromin).</p>
  </details>
  <details>
  <summary><h3>D. Keteraturan Energi Ionisasi Sepanjang Golongan Utama (IA–VIIIA)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh data periode 1–4 menjadi tren vertikal per golongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan laju perubahan energi ionisasi vertikal antar-golongan utama hingga Z = 36.</p>
  <h4>Poin bahasan</h4><p>Secara umum I₁ menurun saat Z meningkat dalam satu golongan karena bertambahnya n dan perisai inti; namun di blok p (terutama golongan IIIA dan IVA), efek kontraksi transisi 3d menyebabkan deviasi kecil atau dataran rata antara periode 3 dan periode 4 (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien vertikal ΔI₁/Δperiode pada masing-masing golongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perbedaan I₁(periode 4) − I₁(periode 3) untuk IA (K−Na = −0,80 eV), IIA (Ca−Mg = −1,53 eV), IIIA (Ga−Al = +0,01 eV!), dan VIIIA (Kr−Ar = −1,76 eV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hanya golongan IIIA yang justru mengalami kenaikan positif +0,013 eV dari Al ke Ga di antara seluruh golongan utama periode 3→4. Latihan: Cari selisih I₁(periode 4) − I₁(periode 3) untuk golongan VA (As−P) dan VIA (Se−S).</p>
  <h4>Batas Cakupan</h4><p>Tren vertikal hingga periode 6 (kontraksi lantanida pada Tl, Pb, Bi) hanya disebutkan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh temuan Bab 10–16 menjadi satu peta kuantitatif utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan seluruh golongan IIIA–VIIIA selalu memiliki penurunan tajam yang seragam dari periode 3 ke periode 4.</p>
  </details>
  <details>
  <summary><h3>E. Peta Lengkap Tabel Konfigurasi Elektron Z = 1 hingga 36</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rujukan ringkas seluruh 36 konfigurasi, term keadaan dasar, dan energi ionisasi pertama terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit silang konfigurasi, term LS, serta energi ionisasi untuk setiap unsur Z = 1..36 secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Merangkum ke-36 unsur pertama berdasarkan data NIST ASD (2024): 2 unsur periode 1, 8 unsur periode 2, 8 unsur periode 3, dan 18 unsur periode 4 (termasuk dua anomali blok d: Cr dan Cu).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel sintesis Z, simbol, konfigurasi keadaan dasar, term ²ˢ⁺¹L_J, I₁ (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi silang tiga syarat: (1) jumlah elektron = Z, (2) paritas dan nilai J cocok dengan aturan Hund (kecuali anomali Cr, Cu yang dijelaskan), (3) seluruh I₁ cocok dengan NIST ASD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi atom #24 (Cr): 18 + 5 + 1 = 24 elektron, term ⁷S_3, I₁ = 6,767 eV; atom #29 (Cu): 18 + 10 + 1 = 29 elektron, term ²S_{1/2}, I₁ = 7,726 eV. Latihan: Temukan seluruh unsur Z = 1..36 yang memiliki keadaan dasar singlet murni ¹S_0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi keadaan tereksitasi ataupun ion bermuatan lebih dari +1.</p>
  <h4>Keterkaitan</h4><p>Menjadi lembar rujukan induk (master reference) sebelum menguji validasi eksperimental pada Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai energi ionisasi dari tabel lama yang belum dikoreksi ke data NIST ASD terbaru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Verifikasi Eksperimental: Eksperimen Stern–Gerlach dan Spektroskopi Atom</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori konfigurasi elektron dan bilangan kuantum dengan bukti eksperimen langsung laboratorium.</p>
  <details>
  <summary><h3>A. Eksperimen Stern–Gerlach dan Kuantisasi Ruang Spin</h3></summary>
  <p><strong>Catatan:</strong> Membedah bagaimana berkas atom perak dan atom blok s membuktikan spin elektron s = 1/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya defleksi berkas atom netral dalam medan magnet tak seragam dan memprediksi jumlah garis pemisahan.</p>
  <h4>Poin bahasan</h4><p>Dalam medan magnet tak seragam dengan gradien ∂B_z/∂z, atom netral bermomen magnetik μ mengalami gaya F_z = μ_z (∂B_z/∂z) = −g_J μ_B M_J (∂B_z/∂z). Karena M_J terkuantisasi menjadi 2J+1 nilai, berkas atom terbelah menjadi tepat 2J+1 puncak diskret (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya Stern–Gerlach F_z, pemisahan spasial Δz = ½ a_z t², jumlah garis = 2J + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi kecepatan termal atom v ≈ √(3k_B T / m) dan panjang magnet L untuk menurunkan simpangan vertikal layar detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atom H, Li, Na, K, dan Cu (semuanya ²S_{1/2}, J=1/2) terbelah menjadi tepat 2 berkas; atom Mg, Ca, Zn (¹S_0, J=0) tidak terbelah sama sekali. Latihan: Prediksi jumlah berkas Stern–Gerlach yang dihasilkan atom nitrogen (⁴S_{3/2}) dan karbon (³P_0).</p>
  <h4>Batas Cakupan</h4><p>Analisis dekoherensi kuantum dan teleportasi spin berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep teoritis (S, J, g_J) dengan instrumen laboratorium klasik fisika atom.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom dengan elektron ganjil selalu terbelah menjadi 2 garis tanpa memeriksa kontribusi momentum sudut orbital L.</p>
  </details>
  <details>
  <summary><h3>B. Spektroskopi Fotoelektron Sinar-X (XPS) dan Bukti Langsung Kulit Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana energi ikat tiap subkulit atomik terukur secara langsung dari spektrum fotoelektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan puncak spektrum energi ikat 1s, 2s, 2p, 3s, 3p untuk membuktikan keberadaan struktur kulit.</p>
  <h4>Poin bahasan</h4><p>Pada eksperimen fotoemisi dengan foton berenergi hν, elektron dilepas dari subkulit nl dengan energi kinetik E_k = hν − E_b(nl). Rasio intensitas puncak sebanding dengan jumlah elektron di subkulit terkait (misalnya 2p tiga kali lipat 2s) serta memperlihatkan pembelahan spin-orbit 2p_{1/2}/2p_{3/2} (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi ikat orbital E_b(nl), energi kinetik fotoelektron E_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan kekekalan energi hν = E_k + E_b untuk memetakan puncak spektrum ke konfigurasi kulit elektron yang teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gas neon (1s² 2s² 2p⁶), terlihat tepat tiga puncak energi ikat terpisah: 1s (870,2 eV), 2s (48,5 eV), dan 2p (21,6 eV) yang mendukung model kulit diskret! Latihan: Hitung energi kinetik fotoelektron 2s neon jika disinari foton sinar-X Al Kα (hν = 1.486,6 eV).</p>
  <h4>Batas Cakupan</h4><p>Pergeseran kimia XPS pada ikatan padatan dipelajari pada ilmu material permukaan.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi teorema Koopmans (E_b ≈ −ε_i) secara langsung terhadap eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi ikat 1s atom banyak elektron sama dengan energi hidrogenik −13,6 Z² eV tanpa koreksi perisai.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum Sinar-X Karakteristik dan Hukum Moseley</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan emisi elektron kulit dalam (1s, 2p) dengan penomoran atom Z yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan hukum Moseley untuk menghitung energi garis Kα dan mengonfirmasi nomor atom unsur.</p>
  <h4>Poin bahasan</h4><p>Saat kekosongan di kulit K (n=1) diisi elektron dari kulit L (n=2), energi foton sinar-X yang dipancarkan memenuhi √E_{Kα} ∝ (Z − σ_K) dengan konstanta perisai σ_K ≈ 1 (karena satu elektron 1s masih tersisa di kulit K) (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi garis Kα: E_{Kα} ≈ (3/4) R_∞ (Z − 1)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan Moseley untuk menghitung Z dari frekuensi atau panjang gelombang garis Kα yang teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga (Z=29), rumus Moseley memperkirakan E_{Kα} = 0,75 × 13,606 × 28² ≈ 8.000 eV (eksperimen: 8.048 eV, galat kurang dari 1%!). Latihan: Taksir energi garis Kα atom besi (Z=26) dan titanium (Z=22).</p>
  <h4>Batas Cakupan</h4><p>Transisi kompleks Lα dan efek Auger hanya dibahas secara pengantar.</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara historis bahwa urutan tabel periodik ditentukan oleh nomor atom Z (muatan inti), bukan massa atom.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku perisai σ_K = 1 pada atom netral sehingga melebih-lebihkan energi Kα.</p>
  </details>
  <details>
  <summary><h3>D. Spektroskopi Atomik NIST dan Penentuan Energi Ionisasi Presisi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara ekstraksi dan verifikasi batas deret Rydberg pada pangkalan data resmi NIST ASD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas konvergensi deret spektral 1/λ = I₁/hc − R_∞/(n − δ)² untuk memvalidasi energi ionisasi.</p>
  <h4>Poin bahasan</h4><p>Energi ionisasi pertama ditentukan secara presisi tinggi dengan mengekstrapolasi seri Rydberg tingkat tinggi yang terukur secara spektroskopi menuju batas n → ∞ (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Limit deret Rydberg T_∞ (cm⁻¹), faktor konversi 1 eV = 8.065,544 cm⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan nilai energi ionisasi dari satuan cm⁻¹ (standar spektroskopi NIST) ke eV dan kJ/mol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Limit deret atom hidrogen 109.678,77 cm⁻¹ / 8.065,544 cm⁻¹/eV = 13,5984 eV. Latihan: Konversikan limit deret atom neon (173.929,75 cm⁻¹) ke satuan eV dan verifikasi terhadap nilai tabel 21,565 eV.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran pergeseran Stark autoionisasi pada tingkat Rydberg sangat tinggi tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Memberikan keterampilan literasi data primer resmi untuk seluruh tugas riset Fisika Atom.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai konversi kasar 8.000 cm⁻¹/eV yang menghasilkan galat hampir 1% pada energi ionisasi atom berat.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Ketidakpastian Eksperimen dan Konflik Teori–Data</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketelitian model aproksimasi (Slater, Hartree–Fock, CI) dibandingkan nilai NIST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat relatif tiap tingkat aproksimasi dan mengidentifikasi penyebab fisis penyimpangan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara model non-relativistik Hartree–Fock dan nilai eksperimen NIST terbagi menjadi dua sumber utama: energi korelasi elektron (menurunkan energi total sekitar 0,5–1% pada Z=1..36) dan koreksi relativistik (bertambah cepat seperti Z⁴) (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif ε_r = |E_{teori} − E_{eks}| / E_{eks} × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan galat prediksi aturan Slater, Hartree–Fock murni, dan koreksi korelasi terhadap data eksperimen He, Ne, Ar, dan Kr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk He, energi Hartree–Fock adalah −77,87 eV sedangkan eksperimen −79,00 eV (energi korelasi ≈ −1,13 eV atau 1,4%). Latihan: Hitung persentase energi korelasi pada atom neon jika E_HF = −3.501,5 eV dan E_eks ≈ −3.512 eV.</p>
  <h4>Batas Cakupan</h4><p>Koreksi kuantum elektrodinamika (QED) ordo tinggi berada di luar lingkup analisis atom banyak elektron pengantar.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas akurasi masing-masing metode perhitungan yang dipelajari pada Bab 2 dan 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketidaksesuaian kecil beberapa eV pada energi total sebagai kesalahan komputasi alih-alih energi korelasi yang terdefinisi jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pendekatan Komputasi Sederhana untuk Konfigurasi dan Energi Atom</h2></summary>
<p><strong>Catatan:</strong> Memaparkan alur komputasi numerik modern untuk memodelkan orbital, perisai radial, dan pengisian subkulit atom Z = 1..36.</p>
  <details>
  <summary><h3>A. Diskretisasi Persamaan Schrödinger Radial pada Grid Logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka pemetaan grid radial yang padat di dekat inti dan renggang di jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan transformasi koordinat u = ln(r) untuk menyelesaikan persamaan radial atom secara efisien.</p>
  <h4>Poin bahasan</h4><p>Karena fungsi gelombang inti (1s, 2s) berosilasi cepat di dekat r → 0 sedangkan orbital valensi meluruh lambat di r besar, grid logaritmik x = ln(Zr) memberikan resolusi konstan per dekade jarak (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat transformasi x = ln(r), fungsi tereduksi y(x) = r^{−1/2} P(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi turunan r d/dr = d/dx ke persamaan Schrödinger radial untuk memperoleh persamaan diferensial orde dua tanpa suku turunan pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada grid 500 titik dari r = 10⁻⁴ a₀ hingga 40 a₀, jarak antar titik naik eksponensial sehingga menangkap puncak 1s maupun ekor 4s dengan akurasi seragam. Latihan: Hitung rasio jarak titik grid Δr antara r = 0,01 a₀ dan r = 10 a₀ pada grid logaritmik seragam.</p>
  <h4>Batas Cakupan</h4><p>Algoritma paralel MPI untuk simulasi DFT padatan berada di luar cakupan Fisika Atom.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan metode Hartree–Fock Bab 4 menjadi algoritma yang benar-benar dapat diprogram.</p>
  <h4>Kesalahan umum</h4><p>Memakai grid linier seragam untuk atom banyak elektron sehingga gagal menangkap lonjakan densitas orbital 1s di dekat inti.</p>
  </details>
  <details>
  <summary><h3>B. Metode Numerik Numerov dan Pencarian Nilai Eigen Energi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode Numerov orde keempat untuk mengintegrasikan persamaan radial dan menemukan nilai eigen ε_{nl}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan strategi shooting dua arah (inward–outward matching) untuk menghindari ledakan numerik.</p>
  <h4>Poin bahasan</h4><p>Persamaan y''(x) + k²(x) y(x) = 0 diselesaikan dengan metode Numerov (akurasi O(h⁴)). Nilai eigen energi dicari dengan metode biseksi/Newton pada titik temu r_m (turning point klasik) sehingga fungsi gelombang dan turunannya kontinu (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah diskret h, residu diskontinuitas turunan logaritmik Δ(y'/y) di r_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan dari r_min ke r_m dan dari r_max ke r_m, lalu sesuaikan energi tebakan ε hingga selisih turunan logaritmik mencapai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencari eigen energi 2s litium dengan syarat batas P(0)=0 dan P(∞)=0 menghasilkan 1 simpul radial di dalam rentang integrasi. Latihan: Jelaskan cara menghitung jumlah simpul radial pada y_out(x) untuk memastikan solusi benar-benar milik n tertentu dan bukan tingkat eksitasi di atasnya.</p>
  <h4>Batas Cakupan</h4><p>Optimisasi pustaka Fortran/C++ tingkat rendah tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan pengalaman praktis menghitung energi atom dari prinsip pertama.</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan satu arah dari r = 0 hingga r_max sehingga solusi yang seharusnya meluruh justru meledak secara eksponensial.</p>
  </details>
  <details>
  <summary><h3>C. Iterasi Siklus Hartree–Fock Swakonsisten (SCF) Berbasis Skrip</h3></summary>
  <p><strong>Catatan:</strong> Merancang diagram alir algoritma iterasi potensial rata-rata dan uji konvergensi energi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pseudocode lengkap siklus SCF termasuk faktor pencampuran (linear mixing) untuk mencegah osilasi.</p>
  <h4>Poin bahasan</h4><p>Pada tiap iterasi t, densitas elektron baru ρ_{baru} dihitung dari orbital eigen hasil potensial V^{(t)}; potensial iterasi berikutnya diperbarui menggunakan pencampuran linier V^{(t+1)} = (1 − α) V^{(t)} + α V_{baru} (α ≈ 0,1–0,5) hingga |E^{(t+1)} − E^{(t)}| kurang dari toleransi (10⁻⁶ Ha) (Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pencampuran α, ambang konvergensi energi ΔE_tol, jumlah iterasi N_iter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Implementasikan loop SCF sederhana pada atom He (satu orbital 1s²) dan catat penurunan selisih energi total tiap iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk atom He dengan α = 0,5, energi Hartree–Fock biasanya konvergen hingga 6 angka penting dalam 12–18 iterasi. Latihan: Jelaskan apa yang terjadi jika α = 1,0 digunakan pada atom transisi dengan celah HOMO–LUMO kecil.</p>
  <h4>Batas Cakupan</h4><p>Metode akselerasi DIIS tingkat lanjut hanya disinggung secara singkat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konkret formulasi teoretis Bab 4 dengan praktik komputasi fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi densitas selalu dicapai dalam satu kali evaluasi ulang potensial tanpa pencampuran.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Aturan Aufbau Empiris terhadap Minimisasi Energi Total</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kerangka komputasi untuk menguji mengapa sistem atomik terkadang menolak pengisian berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan energi total E_tot dua kandidat konfigurasi (misal Cr: 3d⁵ 4s¹ vs 3d⁴ 4s²) secara langsung.</p>
  <h4>Poin bahasan</h4><p>Prinsip variasional mengharuskan konfigurasi keadaan dasar adalah yang meminimalkan energi total E_tot, bukan yang meminimalkan jumlah nilai eigen orbital Σ ε_i (karena jumlah nilai eigen menghitung tolakan antar-elektron dua kali!) (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi penghitungan ganda: E_tot = Σ ε_i − ½ Σ (J_{ij} − K_{ij}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua suku dalam E_tot untuk kandidat konfigurasi A dan B agar kesalahan akibat penghitungan ganda tolakan terhindar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kromium, nilai eigen ε_{4s} tetap dapat sedikit lebih rendah dari ε_{3d}, namun setelah dikurangi suku tolakan penghitungan ganda, konfigurasi 3d⁵ 4s¹ tetap lebih rendah E_tot-nya. Latihan: Tunjukkan secara aljabar mengapa Σ ε_i melebih-lebihkan energi total atom He.</p>
  <h4>Batas Cakupan</h4><p>Koreksi fungsional kerapatan DFT (LDA/GGA) dibahas secara khusus pada studi Fisika Komputasional.</p>
  <h4>Keterkaitan</h4><p>Meluruskan salah paham terbesar dalam penafsiran konfigurasi elektron atom banyak elektron.</p>
  <h4>Kesalahan umum</h4><p>Menentukan konfigurasi paling stabil hanya dengan membandingkan jumlah energi orbital satu-elektron Σ ε_i.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Kode terhadap Data Acuan Atomik NIST</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol pengujian silang numerik terhadap tolok ukur resmi NIST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks verifikasi galat sistematis kode atomik terhadap data eksperimen dan Hartree–Fock standar.</p>
  <h4>Poin bahasan</h4><p>Setiap implementasi solver atomik wajib diuji bertahap: (1) atom hidrogen Z=1 (akurasi kurang dari 10⁻⁶ Ha terhadap −0,5 Ha), (2) helium Z=2 (akurasi terhadap E_HF = −2,86168 Ha), (3) neon dan argon kulit tertutup, lalu (4) tren energi ionisasi sepanjang periode (NIST ASD, 2024; Bransden &amp; Joachain, 2003, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eksak E_H = −0,5 Ha, tolok ukur E_HF(He) = −2,86168 Ha.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan protokol uji empat tahap dan laporkan galat absolut (Ha) dan relatif (%) terhadap referensi NIST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila kode menghasilkan E_HF(He) = −2,8617 Ha, solver Coulomb dan iterasi SCF telah bebas dari galat faktor 2. Latihan: Susun kriteria batas lulus untuk menghitung energi orbital 2p neon.</p>
  <h4>Batas Cakupan</h4><p>Pengujian efek korelasi pasca-HF (CCSD(T)) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menanamkan disiplin verifikasi dan reproduksibilitas ilmiah.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kode atom banyak elektron akurat hanya karena berhasil mereproduksi spektrum hidrogen tanpa interaksi antar-elektron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Menyeluruh: Arsitektur Kuantum Tabel Periodik dan Batas Model</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh bangunan konseptual buku—dari Hamiltonian hingga tabel periodik Z = 1..36—serta memetakan batas transisi menuju disiplin terkait.</p>
  <details>
  <summary><h3>A. Hierarki Energi Interaksi pada Atom Banyak Elektron Z = 1..36</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan skala besaran seluruh suku Hamiltonian dari kinetik hingga interaksi magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan skala energi utama atomik untuk menentukan urutan aproksimasi perturbasi yang benar.</p>
  <h4>Poin bahasan</h4><p>Pada Z=1..36 berlaku hierarki energi: energi Coulomb pusat (10¹–10⁴ eV) lebih besar dari tolakan antar-elektron residual (10⁰–10¹ eV) lebih besar dari struktur halus spin-orbit (10⁻³–10⁻¹ eV) lebih besar dari interaksi hiperhalus inti (10⁻⁶ eV) (Foot, 2005, Bab 1–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala energi E_0 ≫ E_{ee} ≫ E_{SO} ≫ E_{HF}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai numerik keempat skala energi tersebut pada atom karbon (Z=6), natrium (Z=11), dan bromin (Z=35).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Na, energi transisi valensi ≈ 2,1 eV, pemisahan spin-orbit 3p ≈ 2,1 meV (seribu kali lebih kecil), dan struktur hiperhalus keadaan dasar ≈ 7,3 μeV. Latihan: Perkirakan pada nilai Z berapa energi spin-orbit mulai menyaingi tolakan antar-elektron residual.</p>
  <h4>Batas Cakupan</h4><p>Efek QED dan pergeseran isotop inti tidak dibahas pada ringkasan hierarki dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta konseptual puncak seluruh bab yang telah dipelajari.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan suku hiperhalus dan spin-orbit tanpa memperhatikan perbedaan skala tiga orde magnitudo.</p>
  </details>
  <details>
  <summary><h3>B. Peta Pengecualian dan Alasan Fisis di Balik Keteraturan Periodik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh pengecualian utama aturan Aufbau dan tren energi ionisasi beserta mekanisme fisisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan menjelaskan enam anomali utama dalam Z = 1..36 tanpa menghafal buta.</p>
  <h4>Poin bahasan</h4><p>Keenam anomali kunci meliputi: (1) Be→B dan Mg→Al (celah energi s–p), (2) N→O, P→S, As→Se (tolakan pasangan orbital vs energi pertukaran setengah penuh), (3) pengisian 4s sebelum 3d (penetrasi radial s vs penghalang sentrifugal d), (4) kromium 3d⁵ 4s¹, (5) tembaga 3d¹⁰ 4s¹, dan (6) EA(Cl) lebih besar dari EA(F) serta I₁(Ga) lebih besar dari I₁(Al) (NIST ASD, 2024; Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Enam mekanisme anomali periodik Z = 1..36.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan setiap anomali ke dalam salah satu dari tiga akar fisis: penetrasi radial, tolakan pasangan Coulomb, atau energi pertukaran spin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Anomali N→O dan Cr keduanya dimotori oleh persaingan energi pertukaran spin dan tolakan pasangan Coulomb. Latihan: Susun diagram konsep yang menghubungkan ketiga akar fisis ke keenam anomali tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup anomali periode 5–7 (Pd, Pt, Au, serta efek relativistik emas).</p>
  <h4>Keterkaitan</h4><p>Mengubah tabel periodik dari daftar hafalan menjadi konsekuensi logis mekanika kuantum.</p>
  <h4>Kesalahan umum</h4><p>Menganggap anomali dalam tabel periodik sebagai kekacauan empiris yang tidak memiliki penjelasan kuantitatif.</p>
  </details>
  <details>
  <summary><h3>C. Batas Cakupan menuju Fisika Molekul dan Kimia Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas transisi ketika dua atau lebih atom saling mendekat dan membentuk ikatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan besaran milik atom tunggal terisolasi terhadap sifat kolektif molekul atau kristal.</p>
  <h4>Poin bahasan</h4><p>Seluruh pembahasan buku ini berlaku bagi atom netral terisolasi (dan ion tunggal sederhana) fase gas. Saat jarak antar-inti mendekati skala beberapa bohr, tumpang tindih fungsi gelombang memecah simetri bola sehingga konsep hibridisasi, orbital molekul (MO), serta energi ikatan kimia mulai mengambil alih pada cabang Fisika Molekul (Bransden &amp; Joachain, 2003, Bab 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas jarak interaksi antar-atom R ≫ a₀ vs R ≈ a₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah suatu pertanyaan menguji sifat atom bebas (I₁, EA, term LS, Stern–Gerlach) atau sifat ikatan (panjang ikatan, momen dipol permanen, sudut ikatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi keadaan dasar karbon adalah 1s² 2s² 2p² (³P_0); hibridisasi sp³ baru bermakna ketika karbon terikat dengan empat atom hidrogen pada molekul metana CH₄. Latihan: Klasifikasikan lima besaran fisis ke dalam ranah Fisika Atom versus Fisika Molekul.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat penurunan metode LCAO atau ikatan kovalen molekul poliatomik.</p>
  <h4>Keterkaitan</h4><p>Memastikan tidak ada tumpang tindih cakupan dengan buku Fisika Molekul.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah hibridisasi sp³ untuk menggambarkan konfigurasi elektron atom karbon terisolasi di ruang hampa.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan menuju Fisika Nuklir dan Partikel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan model kulit elektron (gaya elektromagnetik) dari model kulit nuklir (gaya inti kuat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan bilangan ajaib atom (2, 10, 18, 36) dengan bilangan ajaib nuklir (2, 8, 20, 28, 50, 82, 126).</p>
  <h4>Poin bahasan</h4><p>Meskipun kedua model memakai prinsip larangan Pauli dan sumur potensial simetri bola, potensial atomik berupa potensial Coulomb (−Z/r) dengan spin-orbit lemah sehingga menghasilkan penutupan kulit 2, 10, 18, 36; sebaliknya potensial inti berupa sumur pendek dengan kopling spin-orbit sangat kuat sehingga menghasilkan urutan penutupan kulit yang berbeda jauh (Foot, 2005, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala energi atom (eV) vs inti (MeV); gaya elektromagnetik vs gaya nuklir kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan interaksi penyebab pemisahan kulit antara kedua sistem: tanda kopling spin-orbit positif pada atom versus negatif pada nukleus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada inti atom, tingkat 1f_{7/2} turun jauh melampaui batas sehingga angka 28 menjadi bilangan ajaib nuklir, berbeda sama sekali dengan penutupan gas mulia argon (18) dan kripton (36). Latihan: Sebutkan dua persamaan matematis dan tiga perbedaan fisis utama antara model kulit elektron dan model kulit nuklir.</p>
  <h4>Batas Cakupan</h4><p>Persamaan potensial Woods–Saxon dan bilangan ajaib inti dibahas secara mendalam di cabang Fisika Nuklir dan Partikel.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas cakupan buku agar pembaca tidak mencampuradukkan dua fenomena skala energi berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan gas mulia elektron (2, 10, 18, 36) identik dengan bilangan ajaib stabilitas inti atom.</p>
  </details>
  <details>
  <summary><h3>E. Transisi ke Buku Berikutnya: Klasifikasi Term, Medan Luar, dan Atom Berat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kesinambungan seri buku Fisika Atom dari struktur konfigurasi ke spektroskopi terapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan langkah belajar lanjutan menuju simbol term, diagram Grotrian, efek medan magnet/listrik, dan atom berelektron berat.</p>
  <h4>Poin bahasan</h4><p>Setelah menguasai konfigurasi elektron, prinsip Pauli, Aufbau, Hund, dan tabel periodik Z=1..36, pembaca siap memasuki pendalaman klasifikasi keadaan melalui diagram Grotrian (Buku 06), respons atom dalam medan magnet dan listrik (Buku 07), serta transisi dipol dan metode spektroskopi presisi (Foot, 2005, Bab 5–7; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan belajar seri Fisika Atom (Buku 05 → Buku 06 → Buku 07).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi prasyarat mana dari Buku 05 yang paling krusial untuk membaca diagram Grotrian Na dan Hg (Buku 06) serta analisis Zeeman–Stark (Buku 07).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kemampuan menurunkan term ²S_{1/2}, ²P_{1/2,3/2}, dan faktor-g Landé di Bab 7–9 menjadi kunci langsung dalam memetakan garis spektrum natrium di Buku 06. Latihan: Tentukan tiga kompetensi utama yang harus dievaluasi mandiri sebelum beralih ke Buku 06.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberikan orientasi kelanjutan seri tanpa mengulang pembahasan teknis Buku 06 atau 07.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 05 secara tuntas dan menyambungkan benang merah seluruh seri Fisika Atom.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke analisis efek Paschen–Back atau spektroskopi presisi tanpa menguasai penentuan term LS dasar.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Foot, C. J. (2005). <em>Atomic Physics</em> (Oxford Master Series in Physics). Oxford University Press. ISBN 978-0-19-850696-6. <a href="https://global.oup.com/academic/product/atomic-physics-9780198506966">https://global.oup.com/academic/product/atomic-physics-9780198506966</a></li>
<li>Bransden, B. H., &amp; Joachain, C. J. (2003). <em>Physics of Atoms and Molecules</em> (2nd ed.). Harlow: Prentice Hall / Pearson Education. ISBN 978-0-582-35692-4. <a href="https://discovered.ed.ac.uk/discovery/fulldisplay/alma9912472163502466/44UOE_INST:44UOE_VU2">https://discovered.ed.ac.uk/discovery/fulldisplay/alma9912472163502466/44UOE_INST:44UOE_VU2</a></li>
<li>NIST Atomic Spectra Database (SRD 78). <em>Ionization Energies Form</em> (pembaruan terakhir November 2024). National Institute of Standards and Technology. <a href="https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html">https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html</a></li>
<li>NIST Atomic Spectra Database (SRD 78). <em>Portal Utama Basis Data Spektra Atomik</em>. National Institute of Standards and Technology. <a href="https://www.nist.gov/pml/atomic-spectra-database">https://www.nist.gov/pml/atomic-spectra-database</a></li>
</ul>
