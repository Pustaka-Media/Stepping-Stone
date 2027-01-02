<h1>Sifat Inti: Massa, Radius, dan Energi Ikat</h1>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Batas Cakupan:</strong> Massa defek; energi ikat per nukleon (~8 MeV); puncak besi (serta pembuktian 62Ni sebagai inti dengan B/A tertinggi menurut Fewell 1995 dan AME2020); kurva Bethe; radius R = r0 × A^(1/3) dan distribusi muatan Fermi dua-parameter (Hofstadter). TIDAK membahas model shell inti, potensial osilator harmonik dengan kopling spin-orbit, maupun asal-usul bilangan ajaib (dibahas di Buku 43, Fisika Nuklir dan Partikel).</p>

<details>
<summary><h2>Bab 1: Konvensi Massa Atom, Satuan Massa Terpadu, dan Konstanta Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan sistem satuan atom dan nuklir beserta perbedaan tegas antara massa atom netral dan massa inti telanjang sesuai rekomendasi CODATA 2022 dan AME2020. Seluruh perhitungan energi ikat pada bab-bab selanjutnya bertumpu pada konvensi tanda dan ketidakpastian yang dikunci di sini.</p>
  <details>
  <summary><h3>A. Definisi satuan massa atom terpadu (u) dan konversi ke MeV/c^2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan basis karbon-12 bagi satuan massa atom terpadu serta faktor konversi energi-massa mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konversi massa dalam satuan u ke kilogram dan MeV/c^2 menggunakan faktor CODATA 2022 dengan angka penting yang tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi 1 u = m(12C)/12 pada keadaan dasar elektronik dan nuklir.</li><li>Hubungan konstanta Avogadro N_A dengan satuan massa atom setelah redefinisi SI 2019.</li><li>Faktor konversi energi 1 u c^2 = 931,494 103 72(29) MeV (CODATA 2022) dibanding AME2020 931,494 102 42 MeV.</li><li>Perbedaan satuan energi nuklir keV, MeV, dan GeV terhadap joule.</li><li>Aturan pembulatan dan pelaporan ketidakpastian standar satu sigma.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u = satuan massa atom terpadu (dalton, Da); c = 299 792 458 m/s (eksak); e = 1,602 176 634 × 10^-19 C (eksak); 1 MeV/c^2 = 1,782 661 92 × 10^-30 kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = m c^2; faktor konversi k_u = (1 u)·c^2 / e = 931,494 102 42 MeV/u (AME2020) atau 931,494 103 72 MeV/u (CODATA 2022). Langkah: (1) pastikan massa dinyatakan dalam u dengan minimal 6 desimal untuk nuklida ringan; (2) kalikan dengan k_u; (3) konversi MeV ke keV dengan faktor 10^3 bila presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konversi m = 0,000 548 579 909 u (massa elektron) ke MeV/c^2. Langkah: E_e = 0,000 548 579 909 × 931,494 102 42 MeV = 0,510 998 95 MeV (cocok dengan m_e c^2 = 510,999 keV). Latihan: Konversikan 1,007 825 032 u (atom 1H) ke MeV/c^2 hingga 6 desimal.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konvensi massa dan konversi satuan; penurunan kesetaraan energi relativistik dibahas pada Bab 2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: mekanika dasar dan notasi ilmiah. Lanjut ke: Bab 1B (massa nukleon bebas dan massa atom netral). Rujukan: Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002; Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 931,5 MeV/u pada perhitungan selisih massa orde keV menyebabkan galat puluhan keV pada energi separasi.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan massa atom netral M_A dan massa inti telanjang M_N</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sumbangan massa elektron dan energi ikat elektronik dari massa atom yang dilaporkan tabel massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa inti telanjang M_N(A,Z) dari massa atom netral M_A(A,Z) dengan mengoreksi massa Z elektron dan energi ikat elektronik B_e(Z).</p>
  <h4>Poin bahasan</h4><ul><li>Alasan tabel eksperimen AME2020 melaporkan massa atom netral M_A, bukan M_N.</li><li>Rumus hubungan M_N(A,Z) = M_A(A,Z) - Z m_e + B_e(Z)/c^2.</li><li>Skala empiris energi ikat elektronik total B_e(Z) ≈ 14,4381 Z^2,39 + 1,554 68 × 10^-6 Z^5,35 eV.</li><li>Saling meniadakan massa elektron pada reaksi peluruhan β^- dan β^+.</li><li>Kapan koreksi B_e(Z) dapat diabaikan vs wajib dipertahankan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M_A(A,Z) = massa atom netral; M_N(A,Z) = massa inti; m_e = 0,510 999 MeV/c^2; B_e(Z) = energi ikat total seluruh Z elektron dalam eV (positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>M_N(A,Z) c^2 = M_A(A,Z) c^2 - Z m_e c^2 + B_e(Z). Prosedur: (1) ambil M_A dari tabel massa; (2) kurangi Z·m_e c^2; (3) tambahkan B_e(Z) dalam satuan MeV (dibagi 10^6).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 12C (Z=6, M_A = 12,000 000 u), B_e(6) ≈ 14,4381×6^2,39 ≈ 1 046 eV ≈ 0,001 05 MeV. Massa inti M_N c^2 = 12×931,494 102 - 6×0,510 999 + 0,001 05 = 11 174,864 MeV. Latihan: Hitung estimasi B_e(26) untuk besi (Fe) dan nyatakan dalam keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi QED tingkat tinggi pada energi ikat elektron dalam ion mirip-hidrogen berat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A. Lanjut ke: Bab 1C (ekses massa Δ). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Lupa meniadakan 2 m_e pada selisih massa atom untuk peluruhan β^+ menghasilkan galat 1,022 MeV.</p>
  </details>
  <details>
  <summary><h3>C. Ekses massa (mass excess) Δ sebagai parameter praktis tabel nuklida</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penulisan dan pengurangan selisih massa kecil menggunakan definisi ekses massa Δ = (M_A - A u) c^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah massa atom ke ekses massa dan menghitung selisih energi reaksi menggunakan nilai Δ langsung dari AME2020.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi Δ(A,Z) = [M_A(A,Z) - A] × 931,494 102 MeV.</li><li>Alasan nilai Δ untuk 12C tepat 0 keV sesuai definisi skala massa.</li><li>Keunggulan Δ dalam menjaga presisi numerik saat mengurangkan dua massa besar.</li><li>Tanda positif pada inti sangat ringan/sangat berat dan tanda negatif di sekitar A ≈ 60.</li><li>Pembacaan kolom mass excess dalam keV pada tabel AME2020.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δ = ekses massa (keV atau MeV); A = nomor massa (bilangan bulat, jumlah proton + neutron); M_A dalam u.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δ = (M_A - A) c^2. Untuk reaksi a + b → c + d dengan kekekalan jumlah nukleon (A_a+A_b = A_c+A_d), nilai Q = Δ_a + Δ_b - Δ_c - Δ_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 1H (M_A = 1,007 825 032 u), Δ(1H) = 0,007 825 032 × 931 494,102 keV = +7 288,97 keV. Untuk neutron (M_n = 1,008 664 916 u), Δ(n) = +8 071,32 keV. Latihan: Hitung Δ(4He) bila M_A(4He) = 4,002 603 254 u.</p>
  <h4>Batas Cakupan</h4><p>Hanya memfokuskan definisi dan aritmetika Δ; evaluasi statistik data AME2020 dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Lanjut ke: Bab 1D (bilangan nukleon, isotop, isobar, isoton). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Q reaksi dengan Δ tidak boleh dilakukan bila salah satu reaktan memakai M_N sementara yang lain memakai M_A.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi nuklida: isotop, isobar, isoton, dan notasi standar</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan penulisan simbol nuklida serta membedakan keluarga nuklida yang relevan bagi peta energi ikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi Z, N, dan A serta mengelompokkan pasangan nuklida ke dalam isotop, isobar, isoton, atau inti cermin.</p>
  <h4>Poin bahasan</h4><ul><li>Notasi ^A_Z X_N beserta aturan penulisan Z dan N yang konsisten.</li><li>Isotop (Z sama), isobar (A sama), dan isoton (N sama) serta perannya pada grafik massa.</li><li>Inti cermin (mirror nuclei) dengan pertukaran Z ↔ N.</li><li>Isomer nuklir (^Am X) sebagai keadaan tereksitasi berumur panjang.</li><li>Distribusi stabilitas nuklida ganjil-genap pada bagan Segre.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Z = nomor atom (jumlah proton); N = jumlah neutron; A = Z + N = nomor massa; X = simbol unsur kimia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi identitas: cek A = Z + N. Untuk inti cermin, Z_1 = N_2 dan N_1 = Z_2 sehingga A_1 = A_2 dan |Z_1 - Z_2| = |N_1 - N_2|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan 14_6 C_8, 14_7 N_7, dan 13_6 C_7. Pasangan (14C, 14N) adalah isobar (A=14); (14C, 13C) adalah isotop (Z=6); (14N, 13C) adalah isoton (N=7). Latihan: Tentukan pasangan inti cermin untuk 11_6 C_5 dan hitung nilai Z, N, A pasangannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi bilangan ajaib (magic numbers) model shell yang menjadi materi Buku 43.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1C. Lanjut ke: Bab 1E (ketidakpastian dan kovarians konstanta massa). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara istilah isobar dan isoton saat membaca penampang energi ikat konstan A vs konstan N.</p>
  </details>
  <details>
  <summary><h3>E. Massa proton, neutron, dan elektron beserta ketidakpastian CODATA 2022</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan nilai acuan nukleon bebas dan elektron yang konsisten lintas seluruh bab perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel kerja konstanta dasar nuklir dan menghitung selisih massa neutron–proton dalam keV.</p>
  <h4>Poin bahasan</h4><ul><li>Massa diam proton m_p = 938,272 088 MeV/c^2 (1,007 276 467 u).</li><li>Massa diam neutron m_n = 939,565 421 MeV/c^2 (1,008 664 916 u).</li><li>Massa atom hidrogen m(1H) = 938,783 073 MeV/c^2 (1,007 825 032 u).</li><li>Selisih massa neutron–proton Δm_np = m_n - m_p ≈ 1,293 33 MeV/c^2.</li><li>Implikasi selisih massa neutron–proton terhadap peluruhan β^- neutron bebas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>m_p, m_n, m_e = massa diam partikel; Δm_np = m_n - m_p; Q_β(n) = (m_n - m_p - m_e) c^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Q_β(n) = [m(n) - m(1H)] c^2 = Δ(n) - Δ(1H). Prosedur: kurangkan ekses massa neutron dan hidrogen-1 untuk meniadakan massa elektron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Q_β(n) = 8 071,32 keV - 7 288,97 keV = 782,35 keV = 0,782 MeV (energi kinetik maksimum elektron dan antineutrino). Latihan: Hitung selisih (m_n - m_p) c^2 langsung dari nilai u dan bandingkan dengan Q_β(n) + m_e c^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas asal-usul QCD dari massa kuark penyusun proton dan neutron.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1D. Lanjut ke: Bab 2A (defek massa nuklir). Rujukan: Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa proton bebas m_p ketika seharusnya memakai massa atom 1H dalam rumus energi ikat berbasis M_A.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Defek Massa dan Kesetaraan Massa–Energi Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah konsep fisik defek massa Δm sebagai ukuran energi yang dilepaskan ketika nukleon bebas berikatan membentuk inti stabil. Uraian menekankan konsistensi relativistik E = mc^2 tanpa mencampuradukkan konsep energi kinetik klasik.</p>
  <details>
  <summary><h3>A. Pengertian fisik defek massa pada sistem terikat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pengurangan massa total sistem terikat dengan energi ikat yang dilepaskan saat pembentukan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defek massa Δm dari jumlah massa konstituen dikurangi massa aktual inti/atom.</p>
  <h4>Poin bahasan</h4><ul><li>Arti fisis Δm > 0: sistem terikat selalu lebih ringan dari jumlah bagian bebasnya.</li><li>Mengapa defek massa kimia (orde eV) tidak terukur sedangkan defek massa nuklir (orde MeV) mencapai ~0,8%.</li><li>Perbandingan rasio Δm/M antara atom hidrogen (13,6 eV) dan inti 4He (28,3 MeV).</li><li>Kekekalan energi-massa total saat foton γ atau energi kinetik meninggalkan sistem.</li><li>Visualisasi neraca massa untuk sistem dua-nukleon (deuteron).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δm = defek massa (u atau kg); Z m(1H) + N m_n = jumlah massa penyusun atom netral; M_A = massa atom terikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δm = Z m(1H) + N m_n - M_A(A,Z). Untuk pendekatan inti telanjang: Δm = Z m_p + N m_n - M_N(A,Z). Selalu periksa Δm > 0 untuk inti terikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Deuteron (2H, Z=1, N=1, M_A = 2,014 101 778 u). Δm = 1,007 825 032 + 1,008 664 916 - 2,014 101 778 = 0,002 388 170 u = 2,224 57 MeV/c^2. Latihan: Hitung Δm untuk 3H (M_A = 3,016 049 282 u) dalam u dan MeV/c^2.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas defek massa relativistik sistem nuklir; tidak membahas mekanisme hamburan pembentuk deuteron.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1E. Lanjut ke: Bab 2B (energi-massa diam dan pembebasan energi). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap massa 'musnah menjadi energi'; yang terjadi adalah energi potensial/ikat berubah bentuk sambil mempertahankan energi total sistem tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Kesetaraan massa–energi Einstein E = mc^2 pada skala inti</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan makna kovarians energi-massa pada kerangka pusat massa inti diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hubungan energi relativistik E^2 = (pc)^2 + (mc^2)^2 untuk menentukan massa efektif sistem terikat.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan ringkas hubungan E = γmc^2 → E_0 = mc^2 saat p = 0.</li><li>Mengapa sistem terikat dua partikel memiliki massa invarian lebih kecil dari m_1 + m_2.</li><li>Peran energi potensial tarik-menarik gaya nuklir kuat dan energi kinetik Fermi di dalam inti.</li><li>Konservasi energi-momentum total saat reaksi fusi p + n → d + γ.</li><li>Skala pental (recoil) inti deuteron pada penangkapan neutron termal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E = energi total; p = momentum total; m = massa invarian sistem; E_0 = m c^2 = energi diam; E_γ = energi foton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kerangka diam awal (p_awal = 0): m_p c^2 + m_n c^2 = sqrt((m_d c^2)^2 + E_γ^2) + E_γ. Karena E_γ ≪ m_d c^2, energi pental E_R ≈ E_γ^2 / (2 m_d c^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada p + n → d + γ dengan B_d ≈ 2,225 MeV, energi pental deuteron E_R ≈ (2,225)^2 / (2 × 1875,6) ≈ 0,001 32 MeV = 1,32 keV, sehingga E_γ ≈ 2,223 MeV. Latihan: Hitung energi pental untuk pembentukan 4He bila foton 20 MeV dipancarkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transformasi Lorentz penuh; fokus pada neraca energi-massa nuklir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Lanjut ke: Bab 2C (fraksi pengepakan Aston). Rujukan: Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi pental pada pengukuran presisi tinggi sinar-γ penangkapan neutron menyebabkan galat keV.</p>
  </details>
  <details>
  <summary><h3>C. Fraksi pengepakan (packing fraction) historis Aston</h3></summary>
  <p><strong>Catatan:</strong> Mengenal indikator historis pertama yang memetakan variasi energi ikat terhadap nomor massa A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi pengepakan f = (M_A - A)/A dan menafsirkan hubungannya dengan ekses massa modern.</p>
  <h4>Poin bahasan</h4><ul><li>Sejarah spektrograf massa F. W. Aston (1920-an) dengan acuan oksigen-16.</li><li>Definisi f = (M_A - A)/A = Δ / (A × 931,494 MeV).</li><li>Alasan grafik f terhadap A berbentuk cekungan minimum di sekitar A ≈ 60.</li><li>Mengapa fisika nuklir modern lebih memilih Δ dan B/A daripada f.</li><li>Kesalahan interpretasi historis awal yang mengira Cr atau Fe terendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f = fraksi pengepakan (tak berdimensi, sering dalam 10^-4); M_A dalam u; A = nomor massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>f = (M_A - A) / A. Hubungan langsung dengan energi ikat per nukleon: B/A = (Z/A)Δ(1H) + (N/A)Δ(n) - f·(u c^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 56Fe (M_A = 55,934 936 u), f = (55,934 936 - 56)/56 = -0,001 162 = -11,62 × 10^-4. Untuk 4He (M_A = 4,002 603 u), f = +6,51 × 10^-4. Latihan: Hitung f untuk 16O (M_A = 15,994 915 u) dan bandingkan dengan 12C (f = 0).</p>
  <h4>Batas Cakupan</h4><p>Membahas metrik historis sebagai jembatan konseptual menuju kurva energi ikat modern di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B. Lanjut ke: Bab 2D (tanda defek massa dan kestabilan). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai f negatif terkecil secara langsung dengan nilai B/A tertinggi tanpa memperhitungkan rasio Z/A dan N/A.</p>
  </details>
  <details>
  <summary><h3>D. Defek massa per nukleon vs ekses massa dalam analisis stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua besaran yang sama-sama negatif atau positif tetapi memiliki makna fisika berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Δm/A dan Δ/A pada serangkaian isobar dan isotop untuk memprediksi arah kestabilan.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan matematis antara Δm = Z m(1H) + N m_n - M_A dan Δ = (M_A - A) c^2.</li><li>Kapan Δm/A bertambah sementara Δ/A juga berubah tanda.</li><li>Pengaruh perbedaan massa neutron–proton (0,782 MeV) saat membandingkan isobar.</li><li>Syarat energetik agar peluruhan nuklir spontan menjadi mungkin (Q > 0).</li><li>Contoh kontras antara 4He (Δ > 0, Δm sangat besar) dan 6Li.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δm/A = defek massa per nukleon (u atau MeV/c^2); Δ/A = ekses massa per nukleon (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δm/A = (Z/A)Δ(1H) + (N/A)Δ(n) - Δ/A (dalam satuan energi). Untuk isobar A tetap, perubahan B mengikuti -ΔM_A + (m(1H)-m_n)ΔZ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 4He (Z=2, N=2), Δ = +2,425 MeV (+0,606 MeV/nukleon), namun Δm c^2 = 2×7,289 + 2×8,071 - 2,425 = 28,295 MeV (7,074 MeV/nukleon). Ekses massa positif tidak berarti tak terikat! Latihan: Tunjukkan bahwa 12C (Δ=0) tetap memiliki Δm c^2 = 92,16 MeV.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas parabola massa penuh untuk peluruhan β (dibahas di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2C. Lanjut ke: Bab 2E (perambatan galat defek massa). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inti dengan ekses massa positif pasti tidak stabil; faktanya 4He sangat stabil.</p>
  </details>
  <details>
  <summary><h3>E. Perambatan ketidakpastian dalam perhitungan defek massa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ralat gabungan δ(Δm) secara benar dari ketidakpastian massa atom AME2020 dan konstanta dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus perambatan galat kuadratur dan mempertimbangkan korelasi antar-nuklida rujukan.</p>
  <h4>Poin bahasan</h4><ul><li>Sumber galat utama: ketidakpastian M_A, m(1H), m_n, dan faktor konversi u→MeV.</li><li>Rumus galat tak berkorelasi δ(Δm) = sqrt((Z δm_H)^2 + (N δm_n)^2 + δM_A^2).</li><li>Kapan kovarians antar-pengukuran menjadi signifikan pada selisih massa sangat kecil.</li><li>Dominasi ketidakpastian eksperimental M_A pada nuklida jauh dari lembah stabilitas.</li><li>Pelaporan digit angka signifikan sesuai standar IAEA/AMDC.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δ(X) = ketidakpastian standar satu sigma; ρ_ij = koefisien korelasi antara besaran i dan j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Q = c_1 M_1 + c_2 M_2: δQ^2 = c_1^2 δM_1^2 + c_2^2 δM_2^2 + 2 c_1 c_2 ρ_12 δM_1 δM_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misal δM_A(56Fe) ≈ 0,000 3 keV, δm_n ≈ 0,000 5 keV, δm_H ≈ 0,000 003 keV. Kontribusi dominan untuk nuklida stabil berat berasal dari Z, N pengali atau konversi u→MeV (0,000 3 ppm). Untuk 56Fe (B ≈ 492 MeV), galat konversi ~0,15 eV. Latihan: Hitung galat pada Δm bila suatu isotop eksotik memiliki δM_A = 120 keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kuadrat terkecil global matriks informasi AME (dibahas ringkas di Bab 5).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2D. Lanjut ke: Bab 3A (definisi energi ikat total B). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan ketidakpastian secara linear tanpa kuadratur melebih-lebihkan galat statistik gabungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Definisi Energi Ikat Total dan Energi Ikat per Nukleon</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan energi ikat total B(A,Z) dan energi ikat rata-rata per nukleon B/A sebagai besaran sentral struktur nuklir. Penekanan diletakkan pada perbedaan tanda B antara fisika nuklir (positif) dan beberapa literatur fisika partikel (negatif).</p>
  <details>
  <summary><h3>A. Rumus energi ikat total B(A,Z) dalam satuan massa atom</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk baku B(A,Z) dari massa atom netral sehingga dapat langsung memakai tabel AME2020.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung B(A,Z) untuk berbagai inti ringan, sedang, dan berat dengan galat kurang dari 1 keV.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi energi yang dibutuhkan untuk memisahkan inti menjadi Z proton dan N neutron bebas.</li><li>Rumus kerja B(A,Z) = [Z M(1H) + N m_n - M_A(A,Z)] c^2.</li><li>Kompensasi otomatis massa elektron Z m_e antara Z M(1H) dan M_A(A,Z).</li><li>Pengabaian selisih kecil energi ikat elektronik [Z B_e(1) - B_e(Z)] pada skala MeV.</li><li>Bentuk setara menggunakan ekses massa: B(A,Z) = Z Δ(1H) + N Δ(n) - Δ(A,Z).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>B(A,Z) = energi ikat total (MeV, positif untuk inti terikat); Δ(1H) = 7,288 97 MeV; Δ(n) = 8,071 32 MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>B(A,Z) = Z·7,288 97 MeV + N·8,071 32 MeV - Δ(A,Z). Verifikasi satuan pastikan Δ(A,Z) dalam MeV (bukan keV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 12C (Z=6, N=6, Δ=0): B(12C) = 6×7,288 97 + 6×8,071 32 - 0 = 43,733 82 + 48,427 92 = 92,161 74 MeV. B/A = 92,161 74 / 12 = 7,680 15 MeV/nukleon. Latihan: Hitung B(16O) bila Δ(16O) = -4,737 00 MeV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada energi ikat keadaan dasar (ground state); energi eksitasi dibahas terpisah pada fisika reaksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2E. Lanjut ke: Bab 3B (energi ikat per nukleon B/A). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan Δ dalam keV langsung ke rumus yang memakai Δ(1H) dan Δ(n) dalam MeV menyebabkan kesalahan tiga orde besaran.</p>
  </details>
  <details>
  <summary><h3>B. Makna fisis energi ikat per nukleon B/A</h3></summary>
  <p><strong>Catatan:</strong> Mengapa B/A (bukan B total) yang menentukan kestabilan relatif antar-unsur dan kelayakan fusi atau fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung B/A dan mengurutkan kestabilan termodinamika nuklir antar-inti dengan nomor massa berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan pertumbuhan linear B ≈ 8A dengan kejenuhan nilai B/A.</li><li>Analog energi kohesi per molekul pada tetesan cairan.</li><li>Kaitan B/A dengan saturasi gaya nuklir kuat berjangkauan pendek (~1–2 fm).</li><li>Mengapa fusi terjadi di kiri puncak B/A dan fisi terjadi di kanan puncak B/A.</li><li>Mengapa B/A rata-rata berada di kisaran 7–8,8 MeV untuk sebagian besar inti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>B/A = energi ikat rata-rata per nukleon (MeV/nukleon); A = jumlah total nukleon.</p>
  <h4>Rumus &amp; prosedur</h4><p>B/A = B(A,Z) / A. Untuk reaksi 1 + 2 → 3 + 4, Q = B_3 + B_4 - B_1 - B_2 = Σ(A·B/A)_akhir - Σ(A·B/A)_awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan 4He (B=28,296 MeV, B/A=7,074 MeV) dengan 235U (B≈1 783,9 MeV, B/A≈7,591 MeV). Meskipun B(235U) jauh lebih besar, rata-rata ikatan per nukleon 56Fe (8,790 MeV) jauh lebih kuat. Latihan: Taksir energi yang dilepas saat 235U membelah menjadi dua inti A≈117 (B/A≈8,5 MeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontribusi potensial Yukawa secara kuantitatif di tingkat medan meson.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A. Lanjut ke: Bab 3C (konvensi tanda positif vs negatif). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inti dengan B total terbesar adalah yang paling stabil; padahal kestabilan per nukleon ditentukan oleh B/A.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi tanda energi ikat: B > 0 vs E_ikat < 0</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah tanda saat berpindah antara buku teks fisika nuklir, basis data IAEA, dan naskah kimia fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan rumus Q-value dan energi separasi antar-konvensi tanda secara konsisten.</p>
  <h4>Poin bahasan</h4><ul><li>Konvensi fisika nuklir baku: B(A,Z) > 0 untuk inti terikat.</li><li>Konvensi energi potensial/total kimia fisika: E_bind = -B < 0.</li><li>Pengaruh pembalikan tanda terhadap rumus Q reaksi: Q = ΣB_produk - ΣB_reaktan vs ΣE_reaktan - ΣE_produk.</li><li>Tanda B/A pada kurva Bethe yang digambar naik (puncak di atas) vs terbalik (lembah di bawah).</li><li>Daftar periksa tanda sebelum menafsirkan grafik dari publikasi berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>B = energi ikat positif; E_b = -B = energi keadaan terikat negatif; Q = energi reaksi (eksotermik jika Q > 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan verifikasi cepat: selalu uji pada deuteron (2H). Jika hasil memberi +2,225 MeV maka konvensi positif aktif; jika -2,225 MeV maka konvensi negatif aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada reaksi d + t → 4He + n, gunakan B > 0: B_d=2,225 MeV, B_t=8,482 MeV, B_4He=28,296 MeV, B_n=0. Maka Q = 28,296 - (2,225 + 8,482) = +17,589 MeV (eksotermik). Latihan: Ulangi perhitungan Q menggunakan konvensi E_b = -B dan buktikan hasilnya tetap +17,589 MeV.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsistensi konvensi tanda; derivasi termodinamika entalpi nuklir tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3B. Lanjut ke: Bab 3D (energi ikat total vs energi massa total). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menulis Q = ΣB_reaktan - ΣB_produk sehingga reaksi fusi D-T tampak endotermik.</p>
  </details>
  <details>
  <summary><h3>D. Energi ikat sebagai koreksi kecil terhadap energi massa diam</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan skala energi ikat nuklir (MeV) secara proporsional terhadap energi diam nukleon (~939 MeV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi ikatan f_B = B / (A m_N c^2) untuk menilai batas non-relativistik nukleon di dalam inti.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan B/A ≈ 8 MeV terhadap energi diam nukleon ≈ 939 MeV (< 1%).</li><li>Mengapa nukleon di dalam inti dapat dimodelkan sebagai partikel non-relativistik pada orde pertama.</li><li>Kontras tajam dengan sistem hadronik (kuark terikat di dalam proton) yang sangat relativistik.</li><li>Taksiran energi kinetik Fermi (~30–35 MeV) dan energi potensial rata-rata (~-40 hingga -50 MeV).</li><li>Keseimbangan virial antara energi kinetik dan potensial dalam materi nuklir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f_B = (B/A) / (m_u c^2) = rasio ikatan terhadap energi diam rata-rata; E_F = energi Fermi.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_B = B / (A · 931,494 MeV). Taksiran kedalaman sumur potensial V_0 ≈ -(B/A + <T>) dengan <T> = (3/5) E_F.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 56Fe (B/A = 8,790 MeV), f_B = 8,790 / 931,494 = 0,009 44 (0,94%). Untuk proton sebagai sistem 3 kuark, massa terukur (~938 MeV) jauh lebih besar dari jumlah massa kuark valensi (~9 MeV). Latihan: Hitung f_B untuk 2H dan 208Pb (B/A ≈ 7,867 MeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Dirac dalam inti atau dinamika kuark-gluon.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3C. Lanjut ke: Bab 3E (ringkasan tabel B dan B/A nuklida acuan). Rujukan: Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan gerak nukleon sangat ultrarelativistik semata-mata karena energi ikatnya dalam satuan MeV.</p>
  </details>
  <details>
  <summary><h3>E. Tabel kerja energi ikat nuklida acuan (2H hingga 238U)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun himpunan titik data acuan AME2020 untuk digunakan ulang pada verifikasi Bab 7–10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi nilai B dan B/A dari 8 nuklida patokan menggunakan Δ ekses massa resmi.</p>
  <h4>Poin bahasan</h4><ul><li>Nuklida acuan ringan: 2H, 3H, 3He, 4He, 12C, 16O.</li><li>Nuklida acuan puncak besi–nikel: 56Fe, 58Fe, 62Ni.</li><li>Nuklida acuan sedang dan berat: 90Zr, 120Sn, 208Pb, 235U, 238U.</li><li>Pemeriksaan konsistensi nilai B/A terhadap kurva Bethe.</li><li>Format tabel kerja standar siap dipakai untuk regresi di Bab 11 dan 16.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar data AME2020 terverifikasi: A, Z, N, Δ (MeV), B (MeV), B/A (MeV/nukleon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi setiap baris menggunakan B = Z·7,288 97 + N·8,071 32 - Δ dan bagi dengan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 208Pb (Z=82, N=126, Δ=-21,748 MeV): B = 82×7,288 97 + 126×8,071 32 - (-21,748) = 597,696 + 1 016,986 + 21,748 = 1 636,430 MeV; B/A = 7,867 5 MeV/nukleon. Latihan: Hitung B dan B/A untuk 238U (Z=92, N=146, Δ=+47,309 MeV).</p>
  <h4>Batas Cakupan</h4><p>Hanya menampilkan nuklida patokan utama; tabel lengkap ribuan isotop merujuk ke lampiran AME2020.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D. Lanjut ke: Bab 4A (pengukuran spektrometri massa). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai B/A dari sumber lama (pra-AME) yang memiliki deviasi keV pada nuklida berat eksotik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengukuran Massa Inti: Spektrometri Massa dan Perangkap Penning</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan instrumen eksperimental primer yang menghasilkan data massa atom dan energi ikat presisi tinggi, mulai dari spektrometri massa klasik hingga perangkap Penning modern dan cincin simpan ion.</p>
  <details>
  <summary><h3>A. Prinsip spektrometri massa magnetik dan pemilih kecepatan Wien</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kombinasi medan listrik dan magnet memisahkan ion berdasarkan rasio massa terhadap muatan m/q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan jari-jari lintasan magnetik R terhadap massa ion dan menghitung resolusi massa Δm/m.</p>
  <h4>Poin bahasan</h4><ul><li>Gaya Lorentz pada ion bermuatan q dalam medan listrik E dan magnet B.</li><li>Filter kecepatan Wien: v = E / B sehingga semua ion yang lolos memiliki laju sama.</li><li>Pembelokan magnetik melingkar: R = m v / (q B).</li><li>Konsep pemfokusan ganda (double-focusing) arah dan energi pada spektrometer presisi.</li><li>Keterbatasan resolusi spektrometer klasik (~10^-6 hingga 10^-7).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>q = muatan ion; E = medan listrik (V/m); B = medan magnet (T); R = jari-jari kurvatura lintasan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari q v B = m v^2 / R diperoleh m/q = B R / v = B^2 R / E. Resolusi massa R_m = m / Δm = D / s, dengan D dispersi dan s lebar celah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion 12C^+ (m ≈ 12 u = 1,9926×10^-26 kg, q = 1,602×10^-19 C) memasuki medan B = 0,5 T dengan v = 2×10^5 m/s. Jari-jari R = (1,9926×10^-26 × 2×10^5)/(1,602×10^-19 × 0,5) = 0,04975 m = 4,98 cm. Latihan: Tentukan selisih jarak Δ(2R) di bidang detektor antara 56Fe^+ dan 56Co^+.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan vakum ultra-tinggi atau optika ion berbasis simulasi SIMION.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3E. Lanjut ke: Bab 4B (perangkap Penning). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002.</p>
  <h4>Kesalahan umum</h4><p>Menganggap spektrometer massa mampu membedakan dua isobar hanya dengan satu tahap pembelokan magnet tanpa filter energi.</p>
  </details>
  <details>
  <summary><h3>B. Spektrometri massa perangkap Penning (PTMS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode paling presisi saat ini untuk mengukur massa inti stabil maupun radioaktif berumur pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa atom dari rasio frekuensi siklotron ω_c ion target terhadap ion rujukan 12C^q+.</p>
  <h4>Poin bahasan</h4><ul><li>Konfigurasi medan magnet homogen kuat (3–10 T) dan potensial kuadrupol listrik hiperbolik.</li><li>Tiga gerak eigen ion di dalam perangkap: magnetron (ω_-), aksial (ω_z), dan siklotron tereduksi (ω_+).</li><li>Teorema invariansi Brown–Gabrielse: ω_c^2 = ω_+^2 + ω_z^2 + ω_-^2.</li><li>Metode deteksi waktu terbang (TOF-ICR) dan pencitraan fase (PI-ICR).</li><li>Presisi relatif δm/m mencapai 10^-8 (eksotik) hingga 10^-11 (ion stabil).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ω_c = q B / m = frekuensi siklotron bebas; r = ω_c,ref / ω_c,target = rasio frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>m_ion = (q_ion / q_ref) · r · m_ref. Massa atom netral diperoleh dengan menambahkan kembali q_ion·m_e dan mengoreksi energi ikat elektron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion 56Fe^2+ dibandingkan dengan rujukan 12C^2+ dalam medan magnet sama; jika r = ω_c(12C^2+)/ω_c(56Fe^2+) = 4,661 580, maka m(56Fe^2+) = 4,661 580 × m(12C^2+) ≈ 55,933 8 u (ditambah 2 m_e ≈ 55,934 9 u). Latihan: Jelaskan mengapa medan B tidak perlu diketahui secara absolut bila diukur lewat rasio r.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan elektronika kriogenik SQUID atau pendinginan buffer gas helium.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A. Lanjut ke: Bab 4C (metode cincin simpan ion). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pergeseran frekuensi siklotron akibat ketidakstabilan medan magnet linier antar-waktu pengukuran ref dan target.</p>
  </details>
  <details>
  <summary><h3>C. Metode cincin simpan ion: SMS dan IMS untuk nuklida berumur sangat pendek</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran massa isotop eksotik dengan waktu paruh sub-milidetik di fasilitas berkas radioaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan relatif selisih frekuensi revolusi Δf/f terhadap Δ(m/q) pada mode isokronous.</p>
  <h4>Poin bahasan</h4><ul><li>Mode Schottky Mass Spectrometry (SMS) dengan pendinginan elektron (~detik).</li><li>Mode Isochronous Mass Spectrometry (IMS) tanpa pendinginan elektron (orde sub-ms).</li><li>Parameter faktor slip η = 1/γ^2 - 1/γ_t^2 dan kondisi isokronous γ = γ_t.</li><li>Keunggulan kombinasi penyimpanan multi-putaran dibanding waktu terbang satu lintasan.</li><li>Aplikasi pada pemetaan massa inti di sekitar lintasan proses-r nukleosintesis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f = frekuensi revolusi ion; γ = faktor Lorentz; γ_t = energi transisi cincin simpan; α_p = momentum compaction factor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan dasar: Δf/f = -(1/γ_t^2) Δ(m/q)/(m/q) + η Δv/v. Ketika γ = γ_t, suku η Δv/v lenyap sehingga sebaran kecepatan tidak melebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada cincin dengan γ_t = 1,40, dua isobar dengan selisih massa relatif Δ(m/q)/(m/q) = 2×10^-4 menghasilkan selisih frekuensi Δf/f = -(1/1,96)×2×10^-4 = -1,02×10^-4. Latihan: Jika f = 1,5 MHz, hitung Δf dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisika pengukuran; detail magnet kuadrupol cincin penyimpanan GSI/HIRFL tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4B. Lanjut ke: Bab 4D (penentuan massa dari nilai Q reaksi). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002.</p>
  <h4>Kesalahan umum</h4><p>Mengira mode IMS membutuhkan pendinginan elektron; justru pendinginan terlalu lambat untuk nuklida berumur milidetik.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan massa tidak langsung dari nilai Q reaksi dan peluruhan</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi data spektrometri langsung melalui neraca energi reaksi nuklir, penangkapan neutron (n,γ), dan peluruhan α/β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan massa isotop tak diketahui dari energi partikel hasil peluruhan atau foton γ terukur.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan Q_α = [M_A(A,Z) - M_A(A-4,Z-2) - M_A(4,2)] c^2.</li><li>Penentuan massa neutron presisi tinggi dari reaksi tangkapan p(n,γ)d.</li><li>Jaringan rantai peluruhan α sebagai penghubung massa inti superberat.</li><li>Peran Q_β dalam mengaitkan massa antar-isobar sepanjang rantai peluruhan.</li><li>Verifikasi silang antara metode kinematik reaksi dan pengukuran frekuensi Penning.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_α, Q_β, Q_(n,γ) = energi total yang dilepaskan dalam reaksi/peluruhan (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>M_A(induk) = M_A(anak) + M_A(partikel_emisi) + Q/c^2. Pada (n,γ), m_n = M(d) - M(1H) + E_γ/c^2 + E_R/c^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 238U memancarkan partikel α dengan E_α = 4,198 MeV menuju 234Th. Koreksi pental inti anak: Q_α = E_α [A_induk / (A_induk - 4)] = 4,198 × (238/234) = 4,270 MeV. Maka M(238U) - M(234Th) = M(4He) + 4,270 MeV/c^2. Latihan: Hitung Q_α jika E_α = 5,486 MeV pada peluruhan 241Am.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika hamburan sudut besar atau mekanisme penerowongan alpha (dibahas di Buku 33).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4C. Lanjut ke: Bab 4E (metode pengukuran titik akhir β dan kalorimetri). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi kinetik partikel α langsung dengan Q_α tanpa memasukkan faktor pental A/(A-4).</p>
  </details>
  <details>
  <summary><h3>E. Metode batas energi spektrum dan perbandingan presisi antar-instrumen</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi, jangkauan waktu paruh, dan sumber galat sistematis dari seluruh teknik penentuan massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penentuan massa paling sesuai untuk sebuah nuklida berdasarkan umur paruh dan target presisi.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan resolusi: Penning trap (~10^-9), cincin simpan (~10^-7), reaksi/peluruhan (~10^-6).</li><li>Sensitivitas waktu paruh: Penning (~10 ms ke atas), IMS (~µs), reaksi (tidak bergantung T_1/2).</li><li>Bahaya galat sistematis kontaminasi isobarik dan isomer nuklir berenergi rendah.</li><li>Kriteria validasi konsistensi menggunakan data berlebih (overdetermined network).</li><li>Matriks keputusan pemilihan instrumen pengukuran massa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T_1/2 = waktu paruh nuklida; δm/m = presisi relatif massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemilihan: jika T_1/2 > 50 ms dan laju produksi memadai, utamakan PTMS; jika T_1/2 < 5 ms, gunakan IMS; untuk kalibrasi massa absolut ringan, kombinasikan (n,γ) dan PTMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 11Li (T_1/2 = 8,75 ms), PTMS cepat (TITAN) mampu mengukur massanya hingga δM ≈ 4 keV, melengkapi data TOF sebelumnya yang berketidakpastian ~100 keV. Latihan: Tentukan instrumen terbaik untuk mengukur massa 208Pb stabil vs 100Sn eksotik (T_1/2 ≈ 1,1 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sistem akuisisi sinyal digital atau kontrol vakum fasilitas akselerator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D. Lanjut ke: Bab 5A (struktur evaluasi AME2020). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai massa dari satu percobaan tunggal tanpa memeriksa kesesuaian dengan rantai Q reaksi di sekitarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Evaluasi Massa Atom Global (AME2020) dan Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana ribuan pengukuran massa independen digabungkan ke dalam satu tabel konsisten secara global melalui penyesuaian kuadrat terkecil AME2020 beserta pembedaan tegas antara nilai terukur dan ekstrapolasi.</p>
  <details>
  <summary><h3>A. Arsitektur jaringan data berlebih pada evaluasi AME2020</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa evaluasi massa modern mengolah seluruh persamaan massa sebagai satu sistem linear simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan nuklida primer (memiliki multi-rute penentuan) dan sekunder pada grafik jaringan AME2020.</p>
  <h4>Poin bahasan</h4><ul><li>Evolusi sejarah seri AME dari 1950-an hingga AME2020 (Huang & Wang, 2021).</li><li>Konsep overdetermined system: jumlah data input eksperimental jauh melampaui jumlah nuklida.</li><li>Pengertian nuklida primer, sekunder, dan fluks informasi (flow-of-information matrix F).</li><li>Keterkaitan evaluasi AME2020 dengan NUBASE2020 (energi eksitasi isomer).</li><li>Standar penandaan nilai terukur vs ekstrapolasi (#) dalam tabel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>N_data = jumlah observasi; N_param = jumlah massa tak diketahui; ν = N_data - N_param = derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model linear A·x = b + ε diselesaikan dengan meminimalkan χ^2 = (b - A x)^T W (b - A x), dengan W matriks bobot invers kovarians.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 3 nuklida (A, B, C) terhubung oleh 2 pengukuran langsung (M_A, M_B) dan 2 selisih Q (M_A-M_B, M_B-M_C), maka N_data=4, N_param=3, ν=1. Derajat kebebasan positif memungkinkan uji konsistensi internal. Latihan: Tentukan nilai ν bila 5 nuklida dihubungkan oleh 8 persamaan independen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan implementasi numerik dekomposisi matriks jarang pada kode komputer AMDC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4E. Lanjut ke: Bab 5B (uji konsistensi χ^2 dan data pencilan). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai bertanda # (ekstrapolasi permukaan massa) seolah-olah merupakan hasil pengukuran laboratorium langsung.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian kuadrat terkecil, nilai χ^2 tereduksi, dan faktor skala</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara evaluator mendeteksi ketidaksesuaian antar-eksperimen dan memperbesar ketidakpastian bila diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi χ^2 suatu pengukuran terhadap rata-rata berbobot dan mengevaluasi faktor konsistensi Birge.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi rata-rata berbobot μ = (Σ w_i x_i) / (Σ w_i) dengan w_i = 1/σ_i^2.</li><li>Statistik χ^2_red = χ^2 / ν sebagai indikator kesesuaian global (ideal ≈ 1).</li><li>Kriteria identifikasi pencilan (outlier) berdasarkan residual terstandarisasi |r_i|/σ_i.</li><li>Prosedur ekspansi galat (faktor Birge R = sqrt(χ^2_red)) saat terdapat konflik data.</li><li>Alasan beberapa data historis diberi label R (replaced) atau F (flag) dalam AME2020.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>x_i = hasil ukur ke-i; σ_i = ketidakpastian standar; w_i = 1/σ_i^2; ν = derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_μ = 1 / sqrt(Σ w_i); bila χ^2_red > 1, ketidakpastian disesuaikan menjadi σ_adj = σ_μ × sqrt(χ^2_red).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua pengukuran Δ(X) memberi 1 000 ± 2 keV dan 1 008 ± 2 keV. Bobot sama → rata-rata μ = 1 004 keV, σ_μ = 2/√2 = 1,41 keV. Nilai χ^2 = [(4/2)^2 + (-4/2)^2] = 8 dengan ν=1 (χ^2_red=8). Faktor Birge = √8 = 2,83 → σ_adj = 4,0 keV. Latihan: Ulangi jika kedua hasil adalah 1 000 ± 2 keV dan 1 002 ± 2 keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode statistik Bayesian untuk evaluasi massa modern.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A. Lanjut ke: Bab 5C (ekstrapolasi permukaan massa). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002.</p>
  <h4>Kesalahan umum</h4><p>Menghapus data yang tidak disukai semata-mata untuk menurunkan χ^2 tanpa dasar evaluasi sistematis eksperimen.</p>
  </details>
  <details>
  <summary><h3>C. Keteraturan permukaan massa dan ekstrapolasi wilayah eksotik (#)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tren mulus energi separasi S_2n, S_2p, dan Q_α digunakan untuk memprediksi massa inti yang belum terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keandalan ekstrapolasi linear lokal berdasarkan jarak dari nuklida terukur terdekat.</p>
  <h4>Poin bahasan</h4><ul><li>Visualisasi empat permukaan massa terpisah (ee, eo, oe, oo) akibat efek pasangan.</li><li>Mengapa selisih massa dua nukleon (S_2n, S_2p) jauh lebih mulus dibanding S_1n, S_1p.</li><li>Batas validitas ekstrapolasi di dekat perbatasan drip-line atau daerah perubahan bentuk inti.</li><li>Cara AME2020 melaporkan ketidakpastian ekstrapolasi yang lebih konservatif.</li><li>Risiko munculnya lompatan tak terduga akibat perubahan struktur internal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_2n = energi separasi dua neutron; S_2p = energi separasi dua proton; simbol # = nilai hasil sistematika tren.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk isoton/isotop mulus, perkiraan awal M(N+2) ditaksir dari kelanjutan tren S_2n(N) = S_2n(N-2) + ΔS_2n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tiga isotop berurutan memiliki S_2n = 12,4 MeV, 11,6 MeV, dan 10,8 MeV, ekstrapolasi linear memprediksi S_2n berikutnya ≈ 10,0 MeV. Jika tiba-tiba data baru menunjukkan 8,5 MeV, itu menandakan anomali struktur. Latihan: Hitung estimasi ketidakpastian yang harus ditambahkan bila lompatan lokal mencapai ±0,5 MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjelaskan asal mikroskopis perubahan bentuk atau penutupan kulit (materi Buku 43).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5B. Lanjut ke: Bab 5D (matriks korelasi dan energi reaksi). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan kurva ekstrapolasi sebagai bukti definitif lokasi garis tetes (drip-line) neutron.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh koefisien korelasi dalam menghitung ketidakpastian Q-value</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua massa yang tampak berketidakpastian besar tetap dapat menghasilkan nilai Q reaksi yang sangat presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat Q-value dengan menyertakan suku kovarians sesuai petunjuk Tabel III AME2020.</p>
  <h4>Poin bahasan</h4><ul><li>Alasan massa nuklida tetangga sering berkorelasi positif kuat (ρ ≈ +0,9).</li><li>Efek peniadaan galat bersama pada selisih massa M_A(1) - M_A(2).</li><li>Perbandingan galat Q naif (tanpa ρ) vs galat aktual AME2020.</li><li>Cara membaca tabel kombinasi energi reaksi dan peluruhan di AME2020 Bagian II.</li><li>Dampak korelasi pada reaksi inti ringan presisi tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ρ_12 = koefisien korelasi antara massa M_1 dan M_2 (-1 ≤ ρ_12 ≤ +1).</p>
  <h4>Rumus &amp; prosedur</h4><p>δ(M_1 - M_2) = sqrt(δM_1^2 + δM_2^2 - 2 ρ_12 δM_1 δM_2). Jika δM_1 = δM_2 = σ dan ρ_12 = 0,99, maka δ(ΔM) = σ √(0,02) ≈ 0,141 σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua isotop memiliki δM_1 = δM_2 = 10 keV dengan korelasi positif ρ = 0,96. Galat naif: √(100+100) = 14,1 keV. Galat aktual: √(200 - 2×0,96×100) = √8 = 2,83 keV (lima kali lebih kecil!). Latihan: Hitung galat aktual jika ρ = 0,50.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan rumus korelasi dua-variabel; matriks kovarians umum N×N merujuk langsung ke arsip digital AMDC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5C. Lanjut ke: Bab 5E (perbandingan AME2016 vs AME2020 dan verifikasi sumber). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus galat independen untuk menghitung energi reaksi antara nuklida yang terhubung dalam satu rantai pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi antar-versi evaluasi massa (AME2012, AME2016, AME2020)</h3></summary>
  <p><strong>Catatan:</strong> Membangun disiplin pelacakan versi data agar reproduksibilitas perhitungan buku tetap terjamin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun metadata rujukan tabel massa dan memeriksa pergeseran nilai pada nuklida sensitif.</p>
  <h4>Poin bahasan</h4><ul><li>Alasan pembaruan evaluasi massa dilakukan setiap 4–5 tahun.</li><li>Perubahan signifikan nilai konversi energi: AME2016 vs AME2020.</li><li>Kapan perubahan orde keV pada massa memengaruhi prediksi astrofisika atau standar metrologi.</li><li>Prosedur pencatatan versi evaluasi dan tanggal akses berkas IAEA/AMDC.</li><li>Daftar periksa audit konsistensi versi data dalam satu proyek buku.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Versi evaluasi: AME2020 (Wang dkk., 2021) berbasis konstanta SI 2019.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: catat (1) edisi AME, (2) konstanta u→MeV yang cocok, dan (3) bedakan angka terukur (tanpa #) dari angka estimasi (#).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada evaluasi AME2016, 1 u = 931,494 095 4 MeV/c^2; pada AME2020 menjadi 931,494 102 42 MeV/c^2 (bergeser +7,0 eV/u). Untuk 238U, perbedaan konversi massa total saja mencapai ~1,67 keV. Latihan: Tentukan selisih energi konversi untuk massa 100 u antara AME2016 dan AME2020.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan data massa setelah 2020 yang belum terbit resmi dalam seri AME.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D. Lanjut ke: Bab 6A (energi separasi satu neutron dan proton). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai massa dari AME2003 dan AME2020 dalam satu perhitungan selisih energi tanpa menyamakan konstanta konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Energi Separasi Nukleon dan Turunan Permukaan Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan energi separasi satu dan dua nukleon (S_n, S_p, S_2n, S_2p) sebagai turunan diskret energi ikat total. Besaran ini menjadi alat diagnostik paling tajam untuk mendeteksi anomali lokal dan batas eksistensi inti.</p>
  <details>
  <summary><h3>A. Definisi energi separasi satu neutron S_n dan satu proton S_p</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan energi minimum yang diperlukan untuk melepaskan satu nukleon dari inti dalam keadaan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung S_n dan S_p dari energi ikat total B maupun dari ekses massa Δ AME2020.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi fisik S_n(A,Z) = B(A,Z) - B(A-1,Z).</li><li>Definisi fisik S_p(A,Z) = B(A,Z) - B(A-1,Z-1).</li><li>Rumus kerja menggunakan massa atom dan ekses massa Δ.</li><li>Mengapa S_n ≈ S_p ≈ 8 MeV pada banyak inti stabil.</li><li>Kaitan S_n dengan ambang energi reaksi fotonuklir (γ,n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_n = energi separasi neutron (MeV); S_p = energi separasi proton (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_n = [M_A(A-1,Z) + m_n - M_A(A,Z)] c^2 = Δ(A-1,Z) + Δ(n) - Δ(A,Z). S_p = Δ(A-1,Z-1) + Δ(1H) - Δ(A,Z).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 16O (Z=8, N=8, B=127,619 MeV), diketahui B(15O)=111,955 MeV dan B(15N)=115,492 MeV. Maka S_n(16O) = 127,619 - 111,955 = 15,664 MeV dan S_p(16O) = 127,619 - 115,492 = 12,127 MeV. Latihan: Jelaskan mengapa S_n(16O) > S_p(16O) sebesar ~3,54 MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan orbit partikel tunggal yang dilepas (materi Buku 43).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5E. Lanjut ke: Bab 6B (efek pasangan ganjil-genap pada S_n dan S_p). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan massa inti induk dari massa inti anak tanpa menambahkan massa neutron atau atom hidrogen-1.</p>
  </details>
  <details>
  <summary><h3>B. Efek osilasi ganjil–genap (pairing) pada energi separasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pola zig-zag tajam S_n dan S_p antara inti ber-N genap dan ber-N ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak energi celah pasangan empiris Δ_n dan Δ_p dari tiga titik energi separasi berurutan.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa S_n inti N-genap jauh lebih besar daripada S_n isotop N-ganjil di sebelahnya.</li><li>Pengertian fisik pasangan nukleon identik yang saling menstabilkan.</li><li>Rumus beda-tengah tiga-titik untuk menaksir amplitudo pasangan Δ_n.</li><li>Perbandingan pola zig-zag S_n dengan kelancaran S_2n.</li><li>Dampak efek pasangan pada stabilitas inti genap-genap di alam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δ_n = parameter pasangan neutron empiris (MeV); tiga titik berurutan N-1, N, N+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus tiga-titik: Δ_n^(3)(N) = [(-1)^(N+1) / 2] · [S_n(N+1) - S_n(N)]. Nilai ini biasanya berada pada orde 1–2 MeV untuk inti sedang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada isotop karbon: S_n(12C, N=6) = 18,722 MeV, S_n(13C, N=7) = 4,946 MeV, S_n(14C, N=8) = 8,176 MeV. Beda-tengah di N=7: Δ_n^(3)(7) = (+0,5) × (8,176 - 4,946) = +1,615 MeV. Latihan: Tentukan apakah S_n(13C) lebih rendah atau lebih tinggi dari S_n(12C) dan beri alasan kualitatif.</p>
  <h4>Batas Cakupan</h4><p>Hanya membedah gejala empiris energi separasi; teori mikroskopis BCS tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A. Lanjut ke: Bab 6C (energi separasi dua nukleon S_2n dan S_2p). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inti dengan S_n sangat tinggi selalu merupakan inti ber-A terbesar di alam.</p>
  </details>
  <details>
  <summary><h3>C. Energi separasi dua neutron S_2n dan dua proton S_2p</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan osilasi zig-zag ganjil–genap untuk melihat tren makroskopis permukaan massa secara jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung S_2n dan S_2p serta menafsirkan penurunan mulus maupun patahan tajamnya.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi S_2n(A,Z) = B(A,Z) - B(A-2,Z) = S_n(A,Z) + S_n(A-1,Z).</li><li>Definisi S_2p(A,Z) = B(A,Z) - B(A-2,Z-2) = S_p(A,Z) + S_p(A-1,Z-1).</li><li>Keunggulan S_2n dalam mendeteksi tren makroskopis tanpa gangguan efek pasangan.</li><li>Identifikasi patahan tajam (kink) sebagai jejak empiris stabilitas ekstra pada grafik AME2020.</li><li>Visualisasi kontur S_2n dan S_2p sepanjang rantai isotop panjang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_2n, S_2p = energi pelepasan sepasang neutron atau proton sekaligus (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_2n(A,Z) = B(A,Z) - B(A-2,Z). Penjumlahan dua S_n berurutan dapat dipakai untuk verifikasi silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 14C (N=8): S_2n(14C) = S_n(14C) + S_n(13C) = 8,176 + 4,946 = 13,122 MeV. Untuk 12C (N=6): S_n(12C)=18,722, S_n(11C)=13,120 → S_2n(12C) = 31,842 MeV. Latihan: Hitung S_2p(16O) dari nilai S_p yang relevan.</p>
  <h4>Batas Cakupan</h4><p>Gejala patahan hanya dianalisis sebagai fenomena data massa; interpretasi model shell dirujuk ke Buku 43.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B. Lanjut ke: Bab 6D (garis tetes neutron dan proton). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menghitung S_2n sebagai 2 × S_n(A,Z) alih-alih menjumlahkan S_n(A,Z) + S_n(A-1,Z).</p>
  </details>
  <details>
  <summary><h3>D. Garis tetes (drip line) neutron dan proton sebagai batas ikatan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas eksistensi inti terikat terhadap emisi spontan neutron atau proton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kriteria S_n < 0, S_2n < 0, dan S_p < 0 untuk memetakan tepi stabilitas nuklir.</p>
  <h4>Poin bahasan</h4><ul><li>Arti fisis drip-line: titik tempat energi separasi berubah menjadi negatif.</li><li>Mengapa garis tetes proton jauh lebih dekat ke lembah stabilitas (tolakan Coulomb).</li><li>Fenomena inti terikat Borromean (seperti 11Li: S_n < 0 tetapi S_2n > 0).</li><li>Peran efek penghalang Coulomb dalam menunda peluruhan proton sesaat di luar garis tetes.</li><li>Status eksperimental pemetaan garis tetes neutron hingga sekitar neon/magnesium.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Drip-line neutron: S_n = 0 atau S_2n = 0; drip-line proton: S_p = 0 atau S_2p = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian batas: inti stabil terhadap emisi 1n bila S_n > 0; stabil terhadap emisi 2n bila S_2n > 0. Pada inti Borromean, sistem 3-benda terikat walau subsistem 2-benda tak terikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 11Li (Z=3, N=8), diketahui S_2n(11Li) ≈ +0,37 MeV sedangkan subsistem 10Li tidak terikat (S_n < 0). Oleh karena itu 11Li bertahan sebagai inti halo dua-neutron sebelum meluruh β^-. Latihan: Tentukan apakah suatu isotop hipotetis dengan S_n = -0,2 MeV dan S_2n = +0,5 MeV masih terikat secara energetik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi gelombang halo kuantum atau peluruhan proton terhambat terowongan secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C. Lanjut ke: Bab 6E (selisih energi separasi dan energi simetri). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti dengan S_n negatif pasti tidak dapat diamati sama sekali; beberapa resonansi berumur sangat pendek masih dapat terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Energi separasi partikel α (S_α) dan hubungannya dengan Q_α</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep energi separasi dengan pelepasan gugus empat nukleon (4He).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesetaraan S_α = -Q_α dan menghitungnya langsung dari selisih energi ikat.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi S_α(A,Z) = B(A,Z) - B(A-4,Z-2) - B(4He).</li><li>Alasan Q_α = -S_α sehingga peluruhan α spontan terjadi saat S_α < 0.</li><li>Perbandingan S_α (~ negatif untuk A > 140) terhadap S_n (~ positif ~6–8 MeV).</li><li>Peran besarnya energi ikat 4He (28,296 MeV) dalam memungkinkan peluruhan α.</li><li>Hubungan S_α dengan batas stabilitas inti berat di bagian kanan kurva Bethe.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_α = energi yang dibutuhkan untuk melepas satu inti 4He; Q_α = -S_α = energi yang dilepaskan.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_α = B(A,Z) - B(A-4,Z-2) - 28,295 66 MeV. Inti rentan meluruh α secara energetik bila S_α < 0 (Q_α > 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan 238U (B=1 801,69 MeV) dan 234Th (B=1 777,67 MeV). S_α(238U) = 1 801,69 - 1 777,67 - 28,30 = -4,28 MeV → Q_α = +4,28 MeV (cocok dengan hasil eksperimen 4,270 MeV). Latihan: Jelaskan mengapa 238U tidak langsung memancarkan satu proton bebas meskipun Q_α > 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau aspek energetik; laju peluruhan dan usia paruh α (teori Gamow) dibahas di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6D. Lanjut ke: Bab 7A (peta kurva energi ikat Bethe). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua inti dengan Q_α > 0 pasti cepat meluruh; penghalang Coulomb membuat usia paruh beberapa inti melampaui usia alam semesta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peta Kurva Energi Ikat per Nukleon (Kurva Bethe)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah anatomi global kurva B/A terhadap A yang secara historis dikenal sebagai kurva Bethe. Pembahasan meliputi tren kenaikan curam, dataran tinggi sekitar 8 MeV, puncak di wilayah A ≈ 60, hingga penurunan landai menuju uranium.</p>
  <details>
  <summary><h3>A. Anatomi global kurva B/A terhadap nomor massa A</h3></summary>
  <p><strong>Catatan:</strong> Membaca empat rezim fisis utama pada kurva energi ikat per nukleon dari A = 2 hingga A = 238.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas domain setiap rezim dan menafsirkan kemiringan d(B/A)/dA secara kualitatif dan kuantitatif.</p>
  <h4>Poin bahasan</h4><ul><li>Rezim kenaikan curam (A < 16) dengan lonjakan lokal tajam pada inti α-kelipatan.</li><li>Rezim transisi dan pendakian landai (16 ≤ A < 56) dari ~8,0 ke ~8,79 MeV/nukleon.</li><li>Rezim puncak besi–nikel (56 ≤ A ≤ 62) dengan nilai maksimum ~8,795 MeV/nukleon.</li><li>Rezim penurunan landai (A > 62) dari ~8,79 menuju ~7,57 MeV/nukleon pada 238U.</li><li>Implikasi tanda kemiringan d(B/A)/dA bagi pelepasan energi fusi vs fisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d(B/A)/dA = gradien kurva Bethe (MeV/nukleon^2); B/A_max ≈ 8,795 MeV/nukleon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis gradien: jika d(B/A)/dA > 0 maka penggabungan dua inti ringan (fusi) menaikkan B/A total (Q > 0); jika d(B/A)/dA < 0 maka pembelahan inti berat (fisi) menaikkan B/A total (Q > 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan kemiringan rata-rata antara 4He (A=4, 7,074 MeV) ke 16O (A=16, 7,976 MeV): Δ(B/A)/ΔA = +0,902/12 = +0,075 MeV/nukleon per satuan A. Di sisi berat, dari 62Ni (A=62, 8,795 MeV) ke 238U (A=238, 7,570 MeV): Δ(B/A)/ΔA = -1,225/176 = -0,0070 MeV/nukleon per satuan A. Latihan: Hitung gradien rata-rata antara 16O dan 56Fe (8,790 MeV).</p>
  <h4>Batas Cakupan</h4><p>Hanya membaca kurva B/A untuk nuklida paling stabil di setiap A (lembah stabilitas β).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6E. Lanjut ke: Bab 7B (sejarah dan kontribusi Bethe–Weizsäcker). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva Bethe datar sempurna pada A > 20 sehingga melewatkan pelepasan energi fisi ~200 MeV.</p>
  </details>
  <details>
  <summary><h3>B. Jejak historis kurva Bethe dan formulasi tetes cairan makroskopis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterkaitan kurva empiris B/A dengan lima suku makroskopis formula massa semiempiris (SEMF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan sumbangan kualitatif suku volume, permukaan, Coulomb, asimetri, dan pasangan pada bentuk kurva Bethe.</p>
  <h4>Poin bahasan</h4><ul><li>Suku volume (+a_V): menghasilkan plateau dasar konstan akibat saturasi gaya kuat.</li><li>Suku permukaan (-a_S A^-1/3): menjelaskan mengapa inti ringan memiliki B/A rendah.</li><li>Suku Coulomb (-a_C Z(Z-1) A^-4/3): penyebab utama penurunan B/A di wilayah A > 62.</li><li>Suku asimetri (-a_A (N-Z)^2 A^-2): penalti kelebihan neutron pada inti berat.</li><li>Suku pasangan (±δ): pemisahan kecil kurva inti genap-genap vs ganjil-ganjil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>B(A,Z)/A ≈ a_V - a_S A^-1/3 - a_C Z(Z-1) A^-4/3 - a_A (A-2Z)^2 A^-2 + δ/A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi parametrik baku (mis. a_V ≈ 15,75, a_S ≈ 17,8, a_C ≈ 0,711, a_A ≈ 23,7 MeV): substitusi nilai A dan Z stabil untuk memetakan tiap suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 56Fe (A=56, Z=26, N-Z=4), suku volume=+15,75; permukaan=-17,8/56^(1/3)=-4,65; Coulomb=-0,711×26×25/56^(4/3)=-2,16; asimetri=-23,7×16/3136=-0,12 → total ≈ 8,82 MeV/nukleon (sangat dekat dengan data AME2020 8,790 MeV). Latihan: Hitung kontribusi tiap suku untuk 208Pb (A=208, Z=82).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh variasi parameter SEMF dan koreksi shell dikembalikan ke literatur model inti (Buku 42–43).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A. Lanjut ke: Bab 7C (saturasi gaya nuklir kuat). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan koefisien SEMF dari dua himpunan fit berbeda tanpa menjaga keseimbangan a_V dan a_S.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa kurva B/A mendatar (~8 MeV) alih-alih tumbuh seperti A</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kejenuhan energi ikat per nukleon dengan sifat jangkauan pendek dan inti tolak (hard core) gaya nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penskalaan B ∝ A(A-1) untuk gaya jangkauan panjang dengan B ∝ A untuk gaya jenuh.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan jumlah pasangan interaksi N_pair = A(A-1)/2 ≈ A^2/2.</li><li>Mengapa jika gaya kuat berjangkauan panjang, B/A akan meningkat linear tanpa batas terhadap A.</li><li>Pembuktian empiris saturasi gaya kuat: tiap nukleon hanya berinteraksi kuat dengan tetangga terdekatnya.</li><li>Peran bagian tolak jarak sangat pendek (~0,4 fm) dan sifat pertukaran gaya nukleon–nukleon.</li><li>Konsekuensi ganda saturasi: B/A ≈ konstan dan kerapatan ρ_0 ≈ konstan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>N_pair = jumlah pasangan nukleon; ρ_0 ≈ 0,16 nukleon/fm^3 = kerapatan saturasi nuklir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap nukleon hanya berinteraksi dengan k tetangga efektif, maka B ≈ (k/2) A ε_pair sehingga B/A ≈ konstan = (k/2) ε_pair.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada A=100, jumlah pasangan total adalah 100×99/2 = 4 950. Bila gaya kuat tak jenuh dengan ikatan 1 MeV/pasangan, maka B/A = 49,5 MeV. Kenyataannya B/A ≈ 8,6 MeV karena rata-rata jumlah tetangga efektif yang terikat k tetap ~12 (seperti kristal padat). Latihan: Hitung jumlah pasangan untuk 208Pb dan bandingkan B/A teramati dengan prediksi tak jenuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas potensi efektif Chiral EFT atau deret diagram Feynman NN.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7B. Lanjut ke: Bab 7D (efek rasio luas permukaan terhadap volume). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan B/A datar akibat keseimbangan antara gravitasi dan gaya elektromagnetik.</p>
  </details>
  <details>
  <summary><h3>D. Efek permukaan pada inti ringan dan transisi menuju plateau 8 MeV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa defisit ikatan tetangga di permukaan menekan B/A secara drastis pada A kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi nukleon permukaan sebagai fungsi A dan mengaitkannya dengan suku -a_S A^-1/3.</p>
  <h4>Poin bahasan</h4><ul><li>Nukleon permukaan memiliki lebih sedikit tetangga terikat dibanding nukleon interior.</li><li>Luas permukaan bola 4πR^2 ∝ A^2/3, sehingga fraksi permukaan ∝ A^2/3 / A = A^-1/3.</li><li>Perhitungan numerik cepat penurunan A^-1/3 dari A=4 ke A=208.</li><li>Kapan aproksimasi bola kontinu (tetes cairan) mulai gagal pada inti sangat ringan (A < 12).</li><li>Mengapa penambahan satu nukleon pada inti kecil mengubah rasio permukaan secara dramatis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f_perm = fraksi nukleon pada kulit permukaan ≈ c_s A^-1/3; δB_S = -a_S A^2/3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio relatif defisit permukaan pada A_1 dibanding A_2 diberikan oleh (A_1 / A_2)^(-1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suku permukaan -a_S A^-1/3 (dengan a_S=17,8 MeV) bernilai -17,8/4^(1/3) = -11,2 MeV/nukleon untuk A=4 (terlalu kasar bagi 4He), turun ke -4,65 MeV pada A=56, dan -3,00 MeV pada A=208. Latihan: Hitung penurunan suku permukaan (dalam MeV/nukleon) ketika A bertambah dari 27 menjadi 125.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deformasi non-sferis inti (elipsoid kuadrupol atau oktupol).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C. Lanjut ke: Bab 7E (cara memplot kurva Bethe presisi tinggi). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus permukaan -17,8 A^-1/3 secara harfiah pada deuteron (A=2) yang seluruh nukleonnya adalah permukaan.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur visualisasi kurva Bethe tanpa menyamarkan puncak A ≈ 60</h3></summary>
  <p><strong>Catatan:</strong> Merancang grafik B/A terhadap A yang secara jujur menampilkan lonjakan inti ringan sekaligus perbedaan halus 4 keV/nukleon di puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan skema plot dua-panel (skala penuh + perbesaran wilayah A = 45–70) dari data AME2020.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa plot linier penuh 0–240 membuat 56Fe, 58Fe, dan 62Ni tampak menyatu.</li><li>Penggunaan sumbu logaritmik atau sumbu-x terpotong untuk menampilkan rezim ringan.</li><li>Inlay zoom (perbesaran) pada rentang A = 48–68 dan B/A = 8,65–8,82 MeV/nukleon.</li><li>Pemilihan hanya satu isobar paling stabil (terikat paling kuat) pada setiap nilai A.</li><li>Pencantuman error bar atau pernyataan ketidakpastian sub-keV pada label grafik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Plot skala penuh: A ∈ [2, 240], B/A ∈ [1, 9] MeV; panel zoom: A ∈ [48, 68], B/A ∈ [8,68, 8,82] MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah plot: (1) kelompokkan data AME2020 berdasarkan A; (2) pilih max(B/A) untuk tiap A; (3) gambar grafik utama dan panel sisipan untuk membedakan 56Fe vs 62Ni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel penuh berdimensi tinggi 10 cm untuk rentang 0–9 MeV, selisih 4 keV/nukleon antara 62Ni (8,7945 MeV) dan 56Fe (8,7904 MeV) hanya selebar 0,044 mm—tidak terlihat oleh mata telanjang. Pada panel zoom 8,70–8,82 MeV, selisih tersebut menjadi 3,4 mm yang sangat jelas. Latihan: Tentukan skala vertikal minimum agar selisih 1 keV/nukleon tampil minimal 1 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur tata cara representasi data kurva; tidak membahas perangkat lunak plotting tertentu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7D. Lanjut ke: Bab 8A (wilayah inti ringan dan puncak 4He). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Memplot semua isotop sekaligus tanpa penyaringan menghasilkan pita tebal kabur yang mengaburkan puncak stabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Wilayah Inti Ringan dan Puncak Lokal 4He, 12C, 16O</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan rezim A = 2 hingga A = 28 tempat efek granular dan pengelompokan nukleon menyebabkan lonjakan tajam B/A yang menyimpang jauh dari kurva tetes cairan mulus.</p>
  <details>
  <summary><h3>A. Deuteron (2H), triton (3H), dan helion (3He) sebagai fondasi ringan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tiga inti paling ringan yang menjadi titik awal terendah kurva Bethe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung B, B/A, serta menjelaskan penyebab selisih energi ikat antara pasangan inti cermin 3H dan 3He.</p>
  <h4>Poin bahasan</h4><ul><li>Deuteron (2H): satu-satunya sistem dua-nukleon terikat dengan B = 2,225 MeV (B/A = 1,112 MeV).</li><li>Mengapa sistem diproton (2He) dan dineutron (2n) tidak membentuk keadaan terikat.</li><li>Triton (3H: B = 8,482 MeV, B/A = 2,827 MeV) dan helion (3He: B = 7,718 MeV, B/A = 2,573 MeV).</li><li>Selisih ikatan B(3H) - B(3He) = 0,764 MeV sebagai ukuran murni tolakan Coulomb antar-2 proton.</li><li>Taksiran jarak rata-rata proton–proton di dalam 3He dari energi Coulomb 0,764 MeV.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_C = B(3H) - B(3He) ≈ 0,764 MeV; k_e e^2 = 1,440 MeV·fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan ΔE_C ≈ e^2 / (4πε_0 r_eff), diperoleh estimasi jarak efektif dua proton: r_eff ≈ 1,440 MeV·fm / 0,764 MeV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r_eff(p-p dalam 3He) = 1,440 / 0,764 = 1,88 fm (konsisten dengan skala ukuran inti ringan ~1,9 fm). Kesimpulan fisis: gaya nuklir kuat bersifat simetris terhadap muatan (charge symmetric). Latihan: Hitung persentase energi ikat 3He yang 'hilang' akibat tolakan Coulomb dibanding 3H.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gelombang D deuteron atau momen kuadrupol listrik deuteron secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7E. Lanjut ke: Bab 8B (anomali ekstrem partikel α / 4He). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan selisih B(3H) dan B(3He) dengan perbedaan massa neutron–proton; selisih massa nukleon sudah terkompensasi dalam definisi B.</p>
  </details>
  <details>
  <summary><h3>B. Anomali luar biasa helium-4 (4He) pada kurva Bethe</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa 4He melonjak ke 7,074 MeV/nukleon—jauh melampaui tetangganya (3H, 3He, 6Li, 7Li).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan energi ikat 4He terhadap 3H/3He dan menguji kestabilan 5He, 5Li, serta 8Be.</p>
  <h4>Poin bahasan</h4><ul><li>B(4He) = 28,296 MeV → B/A = 7,074 MeV/nukleon (lonjakan ~4,2 MeV/nukleon dari A=3).</li><li>Ketidakstabilan ekstrem inti bermassa A=5 (5He dan 5Li tidak terikat terhadap emisi nukleon).</li><li>Keterikatan lemah/ketakstabilan 8Be yang meluruh seketika menjadi dua 4He (~10^-16 s).</li><li>Mengapa celah massa A=5 dan A=8 menjadi hambatan utama nukleosintesis Big Bang.</li><li>Peran 4He sebagai satuan bangun energi tinggi dalam fusi bintang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>B(4He) = 28,295 66 MeV; Q(8Be → 2 α) ≈ +0,092 MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan terhadap disosiasi menjadi 2 α: Q = 2·B(4He) - B(8Be). Karena B(8Be) ≈ 56,500 MeV < 56,591 MeV, 8Be tidak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Q(8Be → 2 α) = 2×28,2957 - 56,4995 = +0,0919 MeV ≈ 92 keV. Energi lepas positif kecil ini cukup membuat 8Be terurai dalam ~8×10^-17 detik. Latihan: Hitung energi yang diperlukan untuk memutus 4He menjadi dua deuteron (2H + 2H).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan ajaib Z=N=2 dalam terminologi model shell (Buku 43).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8A. Lanjut ke: Bab 8C (inti α-kelipatan 12C, 16O, 20Ne, 24Mg, 28Si). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva B/A naik secara monoton dari A=2 ke A=12 tanpa menyertakan puncak tajam di A=4 dan lembah di A=6.</p>
  </details>
  <details>
  <summary><h3>C. Inti genap–genap α-kelipatan: 12C, 16O, 20Ne, 24Mg, dan 28Si</h3></summary>
  <p><strong>Catatan:</strong> Memetakan puncak-puncak lokal berulang pada setiap kelipatan A = 4n (Z = N = 2n) di wilayah ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung B/A deret A = 4n dan energi yang dibutuhkan untuk memisahkan satu unit α dari inti tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>Puncak lokal menonjol pada 12C (7,680 MeV/nukleon) dan 16O (7,976 MeV/nukleon).</li><li>Penguatan energi ikat relatif dibanding inti ganjil-ganjil tetangga (seperti 10B, 14N).</li><li>Energi separasi α pada 12C (~7,37 MeV) dan 16O (~7,16 MeV).</li><li>Pengaruh struktur klaster α yang masih menonjol pada keadaan tereksitasi (mis. keadaan Hoyle 12C).</li><li>Menghilangnya dominasi lonjakan lokal seiring bertambahnya A melewati 28Si.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deret A = 4n (n = 1, 2, 3, 4, 5, 6, 7); B_cluster = B(4n) - n·B(4He).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kelebihan energi ikat di atas kumpulan n partikel α bebas: ΔB_α = B(A) - (A/4)·B(4He).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 12C (3α), B(12C) = 92,162 MeV dan 3·B(4He) = 84,887 MeV → ΔB_α = +7,275 MeV. Untuk 16O (4α), B(16O) = 127,619 MeV dan 4·B(4He) = 113,183 MeV → ΔB_α = +14,436 MeV (lebih dari dua kali lipat energi ekstra per tambahan satu α!). Latihan: Hitung B/A dan ΔB_α untuk 20Ne (B = 160,645 MeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat resonansi nuklir astrofisika dari keadaan Hoyle 7,65 MeV pada 12C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8B. Lanjut ke: Bab 8D (inti ringan ganjil-ganjil 6Li, 10B, 14N). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan inti 12C benar-benar tersusun dari 3 bola α kaku yang tidak saling tumpang tindih pada keadaan dasar.</p>
  </details>
  <details>
  <summary><h3>D. Depresi energi ikat pada inti ringan Z = N ganjil–ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi relatif rendah 6Li, 10B, dan 14N di antara puncak-puncak kelipatan α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan B/A inti ganjil–ganjil dengan rata-rata linear dua inti genap–genap tetangganya.</p>
  <h4>Poin bahasan</h4><ul><li>Daftar inti ganjil–ganjil stabil di alam hanya empat: 2H, 6Li, 10B, dan 14N.</li><li>Mengapa 6Li (5,332 MeV/nukleon) jauh lebih rendah daripada 4He (7,074 MeV/nukleon).</li><li>Defisit energi pasangan pada inti dengan proton ganjil dan neutron ganjil sekaligus.</li><li>Kelangkaan unsur Li, Be, dan B (LiBeB) di alam semesta akibat rendahnya B/A.</li><li>Alasan tidak adanya inti ganjil–ganjil stabil dengan Z > 7 (di atas 14N).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δ_oo = defisit energi pasangan pada inti ganjil-ganjil (A tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir defisit pasangan: D = 0,5·[B(A-2) + B(A+2)] - B(A) (untuk inti ganjil-ganjil diapit dua genap-genap pada isobar/rantai N=Z).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada A=6 (6Li, B=31,995 MeV, B/A=5,332 MeV) dibandingkan 4He (7,074 MeV) dan 12C (7,680 MeV), 6Li membentuk lembah dalam pada kurva Bethe. Pada 14N (B=104,659 MeV, B/A=7,476 MeV), nilainya berada tepat di bawah garis sambung 12C (7,680) dan 16O (7,976). Latihan: Bandingkan B/A dari 10B (B = 64,751 MeV) terhadap rata-rata B/A dari 8Be (~7,06 MeV) dan 12C (7,680 MeV).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pola stabilitas energi ikat; proses spallasi sinar kosmik pembentuk LiBeB dibahas sekilas saja.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8C. Lanjut ke: Bab 8E (transisi wilayah ringan ke sedang A=28–40). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan seluruh inti ganjil–ganjil bersifat radioaktif; 2H, 6Li, 10B, dan 14N adalah pengecualian stabil.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari efek klaster ringan menuju perilaku kontinu A = 28–48</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana fluktuasi tajam Δ(B/A) mereda saat jumlah nukleon melewati ~30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur deviasi absolut |B/A_eksperimen - B/A_SEMF| sebagai fungsi A dari A=4 hingga A=48.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan tajam rasio permukaan/volume menuju nilai ~0,3 pada A=36.</li><li>Munculnya kelebihan neutron ringan (N > Z) mulai di sekitar A ≈ 40 akibat tolakan Coulomb.</li><li>Contoh transisi dari 40Ca (Z=N=20) menuju 44Ca dan 48Ca.</li><li>Semakin akuratnya pendekatan tetes cairan mulus untuk A > 30.</li><li>Jembatan menuju analisis puncak besi–nikel pada Bab 9.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_dev = |B/A_exp - B/A_SEMF| (MeV/nukleon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung residual antara data AME2020 dan prediksi halus SEMF (a_V=15,75, a_S=17,8, a_C=0,711, a_A=23,7 MeV) untuk setiap A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 4He, prediksi SEMF tanpa koreksi menyimpang >2 MeV/nukleon dari data AME2020 (7,074 MeV). Sebaliknya pada 40Ca (B/A = 8,551 MeV) dan 48Ti (B/A = 8,723 MeV), deviasi mulusnya turun ke kisaran ~0,1–0,2 MeV/nukleon. Latihan: Jelaskan mengapa 40Ca adalah inti stabil terberat dengan Z = N.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan energi ikat akibat penutupan kulit Z=20 atau N=20 (Buku 43).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8D. Lanjut ke: Bab 9A (puncak besi–nikel: Fe-56 vs Ni-62). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Memperkirakan bahwa inti terberat dengan Z=N yang stabil adalah 56Ni; kenyataannya 56Ni radioaktif (T_1/2 ≈ 6 hari).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Puncak Besi–Nikel: Perbandingan 56Fe, 58Fe, dan 62Ni</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar salah kaprah klasik paling terkenal dalam fisika nuklir dan astrofisika dengan merujuk langsung analisis M. P. Fewell (1995) dan data AME2020: bukan 56Fe, melainkan 62Ni yang memiliki energi ikat rata-rata per nukleon tertinggi.</p>
  <details>
  <summary><h3>A. Pembuktian numerik AME2020: 62Ni sebagai inti paling terikat per nukleon</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara eksak B/A dari empat nuklida teratas di puncak kurva Bethe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung B/A hingga 5 angka desimal (presisi keV/nukleon) untuk 56Fe, 58Fe, 60Ni, dan 62Ni.</p>
  <h4>Poin bahasan</h4><ul><li>Peringkat teratas B/A menurut data massa modern: 62Ni > 58Fe > 56Fe > 60Ni.</li><li>Nilai akurat: 62Ni (8,794 5 MeV/nukleon), 58Fe (8,792 2 MeV/nukleon), 56Fe (8,790 3 MeV/nukleon).</li><li>Selisih sangat tipis ~4,2 keV/nukleon antara 62Ni dan 56Fe.</li><li>Mengapa ketidakpastian eksperimental AME2020 (~0,000 01 MeV/nukleon) membuat peringkat ini pasti.</li><li>Koreksi terhadap pernyataan buku teks populer yang menyebut 56Fe tertinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δ(B/A) = B/A(62Ni) - B/A(56Fe) ≈ +0,004 2 MeV/nukleon (+4,2 keV/nukleon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung B(A,Z) = Z Δ(1H) + N Δ(n) - Δ(A,Z) dengan presisi 6 angka penting lalu bagi dengan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan Δ(62Ni) = -66,746 MeV (Z=28, N=34): B = 28×7,28897 + 34×8,07132 + 66,746 = 545,262 MeV → B/A = 8,794 55 MeV. Untuk 56Fe (Δ=-60,606 MeV, Z=26, N=30): B = 26×7,28897 + 30×8,07132 + 60,606 = 492,259 MeV → B/A = 8,790 34 MeV. Selisih = +4,21 keV/nukleon. Latihan: Verifikasi nilai B/A untuk 58Fe (Z=26, N=32, Δ=-62,154 MeV).</p>
  <h4>Batas Cakupan</h4><p>Hanya membedah besaran energi ikat rata-rata; penjelasan energi per nukleon termasuk massa neutron–proton dibahas pada subbab 9B.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8E. Lanjut ke: Bab 9B (massa per nukleon vs B/A: peran 56Fe). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Tetap mengklaim 56Fe memiliki B/A tertinggi di seluruh tabel nuklida.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan krusial antara B/A tertinggi dan massa atom per nukleon M_A/A terendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa 56Fe tetap memegang rekor massa atom rata-rata per nukleon terendah—tetapi berbeda alasannya dengan B/A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan M_A/A (dalam satuan u) untuk 56Fe, 58Fe, dan 62Ni.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan M_A/A = (Z/A) m(1H) + (N/A) m_n - (B/A)/c^2.</li><li>Alasan 62Ni memiliki rasio N/A lebih tinggi (34/62 = 0,5484) dibanding 56Fe (30/56 = 0,5357).</li><li>Pengaruh neutron yang lebih berat dari atom hidrogen sebesar +0,782 35 MeV/c^2.</li><li>Pembuktian bahwa tambahan fraksi neutron menggeser minimum M_A/A dari 62Ni ke 56Fe.</li><li>Relevansi M_A/A bagi keseimbangan reaksi yang melibatkan konversi β proton ↔ neutron.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M_A/A = massa per nukleon (u atau MeV/c^2); δ(N/A) = selisih fraksi neutron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δ(M_A/A) = Δ(N/A)·[m_n - m(1H)] - Δ(B/A)/c^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 56Fe ke 62Ni, Δ(N/A) = 0,54839 - 0,53571 = +0,01268. Suku massa neutron menaikkan M_A/A sebesar +0,01268 × 782,35 keV = +9,92 keV/nukleon, sedangkan ekstra ikatan menurunkan M_A/A hanya -4,21 keV/nukleon. Hasil bersih: M_A/A(62Ni) lebih berat +5,71 keV/nukleon dari 56Fe! Latihan: Cek langsung M_A/A = 1 + Δ/(A·931,494) untuk kedua nuklida.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan kimiawi unsur besi dan nikel dalam inti planet.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9A. Lanjut ke: Bab 9C (mengapa buku teks astrofisika menonjolkan 56Fe). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nuklida dengan M_A/A minimum (56Fe) sebagai nuklida dengan energi ikat B/A maksimum (62Ni).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa bintang menghasilkan kelimpahan 56Fe, bukan 62Ni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan astrofisika di balik melimpahnya 56Fe di alam semesta berdasarkan rantai pembakaran silikon bintang masif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri rantai reaksi tangkapan α (proses-α) dari 28Si menuju 56Ni lalu peluruhan β^+ ke 56Fe.</p>
  <h4>Poin bahasan</h4><ul><li>Reaksi fusi berurutan kelipatan α di inti bintang masif: 28Si → 32S → ... → 52Fe → 56Ni.</li><li>Mengapa 56Ni menjadi titik berhenti utama pada pembakaran silikon (waktu singkat sebelum supernova).</li><li>Rantai peluruhan 56Ni (T_1/2 ≈ 6,1 hari) → 56Co (T_1/2 ≈ 77,3 hari) → 56Fe (stabil).</li><li>Peran energi peluruhan 56Ni/56Co dalam menerangi kurva cahaya supernova Tipe Ia.</li><li>Kesimpulan Fewell (1995): kelimpahan kosmik 56Fe sering disalahartikan sebagai rekor B/A.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai peluruhan: 56Ni →(ε/β^+) 56Co →(ε/β^+) 56Fe.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesetimbangan nomor massa pada proses tangkapan α: 28Si + 7·4He → 56Ni (Z=28, N=28, A=56).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah satu α lagi ke 56Ni membentuk 60Zn, yang bersifat sedikit endotermik (Q < 0) pada suhu fotodisintegrasi tinggi di inti bintang. Akibatnya material terakumulasi di 56Ni, yang kemudian meluruh β^+ menjadi 56Fe. Latihan: Hitung jumlah total positron/neutrino yang dilepas saat 1 mol 56Ni berubah seluruhnya menjadi 56Fe.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan hidrodinamika ledakan supernova atau detail penampang tangkapan neutron proses-s.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9B. Lanjut ke: Bab 9D (puncak teoretis model tetes cairan mulus). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim 62Ni langka karena tidak stabil; 62Ni sepenuhnya stabil tetapi jalur pembakaran α bintang tidak berakhir langsung di sana.</p>
  </details>
  <details>
  <summary><h3>D. Lokasi puncak B/A menurut formula tetes cairan tanpa efek lokal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung di mana puncak B/A akan berada jika tidak ada osilasi efek pasangan atau struktur internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari nilai ekstremum d(B/A)/dA = 0 dari suku volume, permukaan, dan Coulomb.</p>
  <h4>Poin bahasan</h4><ul><li>Pencarian analitik puncak B/A dengan meminimalkan -(a_S A^-1/3 + a_C Z^2 A^-4/3).</li><li>Aproksimasi sederhana Z ≈ A/2 menghasilkan A_puncak ≈ 2 a_S / a_C.</li><li>Dengan a_S ≈ 17,8 MeV dan a_C ≈ 0,711 MeV diperoleh A_puncak ≈ 50–58.</li><li>Hasil analisis Fewell (1995) tanpa efek kulit: puncak mulus berada di sekitar A ≈ 58,3 dan Z ≈ 26,6.</li><li>Kesimpulan bahwa puncak besi–nikel bersifat universal akibat kompetisi permukaan vs Coulomb.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d(B/A)/dA = 0 dengan pendekatan Z = A/2 (menghilangkan suku asimetri dan pasangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan B/A = a_V - a_S A^-1/3 - (a_C/4) A^2/3 terhadap A: (1/3) a_S A^-4/3 - (2/12) a_C A^-1/3 = 0 → A_max = 2 a_S / a_C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan a_S = 17,8 MeV dan a_C = 0,711 MeV: A_max = (2 × 17,8) / 0,711 = 50,07. Ketika koreksi asimetri Z < A/2 dimasukkan, titik puncak bergeser ke A ≈ 58,3, Z ≈ 26,6 (sangat dekat dengan 58Fe!). Latihan: Hitung A_max bila a_S = 18,3 MeV dan a_C = 0,72 MeV.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan analisis kalkulus orde pertama; perbaikan koreksi kulit dibahas di Buku 43.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9C. Lanjut ke: Bab 9E (sejarah pengukuran massa A ≈ 60). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak di A ≈ 60 semata-mata karena bilangan ajaib Z=28.</p>
  </details>
  <details>
  <summary><h3>E. Sejarah pengukuran massa di wilayah A ≈ 60 sejak 1927</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri bagaimana evaluasi massa berubah dari spekulasi awal A ≈ 80, ke 52Cr, hingga kepastian 62Ni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketidakpastian evaluasi pra-1955 dengan presisi modern AME2020 pada wilayah A = 52–64.</p>
  <h4>Poin bahasan</h4><ul><li>Spekulasi Aston (1927) tentang puncak di sekitar A ≈ 80 sebelum data massa A=60 tersedia.</li><li>Periode 1930-an–1940-an ketika 52Cr sempat diduga tertinggi.</li><li>Evaluasi massa 1955 yang mulai menempatkan 62Ni di atas 56Fe dengan selisih ~1,6σ.</li><li>Konfirmasi mutlak sejak 1960-an hingga AME2020 dengan tingkat kepercayaan puluhan sigma.</li><li>Pelajaran metodologis tentang bahaya mewarisi angka lama tanpa verifikasi tabel primer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Signifikansi statistik perbedaan: z = [B/A(62Ni) - B/A(56Fe)] / sqrt(σ_62^2 + σ_56^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio sinyal terhadap derau (z-score) pemisahan dua puncak menggunakan ralat standar tabel historis vs modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada evaluasi 1955, selisih 4 keV/nukleon dengan galat gabungan ~2,5 keV/nukleon hanya memberi z ≈ 1,6σ (masih meragukan). Pada AME2020, galat gabungan di bawah 0,02 keV/nukleon → z > 200σ! Latihan: Hitung nilai z bila suatu pengukuran baru memiliki σ_56 = σ_62 = 1 keV/nukleon.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan historis ringkas merujuk pada kompilasi Tabel III dalam makalah Fewell (1995).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9D. Lanjut ke: Bab 10A (penurunan B/A pada wilayah inti berat). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kesalahan pemilihan 56Fe terjadi karena data spektrometri massa kuno pernah mengukur 56Fe jauh di atas 62Ni.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi tabel pergeseran energi ikat pada rantai isobar A = 56 hingga A = 62</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi pembuktian puncak 62Ni dengan membandingkan seluruh isobar paling stabil untuk setiap A dari 56 sampai 62.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan berurutan nilai B/A maksimum pada A = 56, 57, 58, 59, 60, 61, dan 62 untuk melihat bentuk datar puncak kurva Bethe.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai B/A isobar paling stabil: 56Fe (8,7903 MeV), 57Fe (8,7703 MeV), 58Fe (8,7922 MeV).</li><li>Pola zig-zag halus akibat perbedaan inti genap–genap vs genap–ganjil: 59Co (8,7680 MeV), 60Ni (8,7808 MeV).</li><li>Penurunan kecil pada 61Ni (8,7650 MeV) diikuti lonjakan puncak absolut di 62Ni (8,7945 MeV).</li><li>Mengapa hanya inti genap–genap (56Fe, 58Fe, 60Ni, 62Ni) yang menempati puncak lokal di rentang ini.</li><li>Kesimpulan numerik: pita puncak besi–nikel memiliki lebar ~30 keV/nukleon.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deret genap–genap puncak: 56Fe, 58Fe, 60Ni, 62Ni (MeV/nukleon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan nilai B/A dan hitung selisih relatif terhadap 62Ni: δ_i = B/A(i) - B/A(62Ni) (dalam keV/nukleon).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: δ(58Fe) = 8 792,2 - 8 794,5 = -2,3 keV/nukleon; δ(56Fe) = 8 790,3 - 8 794,5 = -4,2 keV/nukleon; δ(60Ni) = 8 780,8 - 8 794,5 = -13,7 keV/nukleon. Seluruh isobar ganjil berada > 24 keV/nukleon di bawah 62Ni. Latihan: Tentukan berapa selisih energi total B antara 58Fe dan 56Fe ditambah dua neutron bebas.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau isobar paling stabil pada A = 56–62; tidak membahas mekanisme penangkapan neutron proses-s pada isotop Fe dan Ni.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9E. Lanjut ke: Bab 10A (penurunan B/A pada wilayah inti berat). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak kurva Bethe berupa satu titik lancip tunggal alih-alih dataran tinggi bergerigi genap–ganjil selebar A = 56–62.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Wilayah Inti Berat dan Penurunan Energi Ikat Akibat Tolakan Coulomb</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa B/A turun perlahan dari ~8,79 MeV (62Ni) menjadi ~7,57 MeV (238U), mengapa rasio N/Z harus naik menuju ~1,58, dan bagaimana energi Coulomb menjadi batas makroskopis stabilitas nuklida berat.</p>
  <details>
  <summary><h3>A. Penskalaan energi Coulomb Z(Z-1)/A^(1/3) untuk bola bermuatan seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi potensial elektrostatik bola muatan homogen sebagai model utama penurunan B/A di inti berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung E_C total dan E_C/A untuk inti ringan, sedang, dan berat serta membandingkannya dengan konstanta a_C.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan integral elektrostatik klasik U_C = (3/5) (Z^2 e^2) / (4πε_0 R).</li><li>Koreksi energi diri (self-energy) proton kuantum mengganti Z^2 dengan Z(Z-1).</li><li>Substitusi R = r_0 A^1/3 menghasilkan koefisien a_C = (3/5) e^2 / (4πε_0 r_0).</li><li>Evaluasi numerik: dengan r_0 ≈ 1,21 fm diperoleh a_C ≈ 0,711 MeV.</li><li>Mengapa kontribusi Coulomb per nukleon meningkat cepat (~Z^2/A^4/3 ∝ A^2/3).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>a_C ≈ 0,711 MeV; e^2/(4πε_0) = 1,440 MeV·fm; r_0 ≈ 1,21 fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_C = a_C · Z(Z-1) / A^(1/3); E_C/A = a_C · Z(Z-1) / A^(4/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 238U (Z=92, A=238): Z(Z-1)=8 372, A^(1/3)=6,197 → E_C = 0,711 × 8 372 / 6,197 = 960,5 MeV total! Itu setara E_C/A = 4,04 MeV/nukleon yang melawan gaya kuat. Bandingkan dengan 12C (Z=6, A=12): E_C/A = 0,711×30/27,49 = 0,78 MeV/nukleon. Latihan: Hitung E_C dan E_C/A untuk 208Pb (Z=82, A=208).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi pertukaran Coulomb (exchange term) atau difusitas permukaan muatan pada subbab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9E. Lanjut ke: Bab 10B (pertumbuhan rasio N/Z di inti berat). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi Coulomb tumbuh linear terhadap Z; ia tumbuh hampir kuadratik (Z^2/A^(1/3)).</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran lembah stabilitas dan pertumbuhan rasio N/Z > 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara energetik mengapa inti berat memerlukan kelebihan neutron besar untuk menyeimbangkan tolakan Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan formula aproksimasi Z_stabil(A) dari syarat minimum massa pada isobar A tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Kompetisi suku Coulomb (-a_C Z^2 A^-1/3) terhadap suku asimetri (-a_A (A-2Z)^2 / A).</li><li>Pengurangan tolakan proton saat Z diperkecil dengan mengorbankan energi simetri.</li><li>Penurunan turunan parsial ∂M/∂Z|_A = 0 menghasilkan Z_stab ≈ (A/2) / [1 + (a_C / 4 a_A) A^2/3].</li><li>Evolusi rasio N/Z dari 1,00 (16O) → 1,15 (56Fe) → 1,54 (208Pb) → 1,59 (238U).</li><li>Mengapa tidak ada inti stabil dengan N < Z di atas 3He.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>a_C / (4 a_A) ≈ 0,711 / (4 × 23,7) ≈ 0,007 5 (sering dibulatkan 0,0077 dalam fit empiris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_stab(A) ≈ A / [2 + 0,015 A^(2/3)]. Evaluasi rasio N/Z = (A - Z_stab) / Z_stab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk A = 208 (timbal): A^(2/3) = 35,10 → Z_stab = 208 / [2 + 0,015×35,10] = 208 / 2,5265 = 82,3 (tepat di dekat 82Pb!). Rasio N/Z = 126/82 = 1,537. Latihan: Prediksi Z_stab untuk A = 120 dan bandingkan dengan timah stabil (Z=50).</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai optimasi kontinu isobar; koreksi selisih massa neutron–proton (0,782 MeV) dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A. Lanjut ke: Bab 10C (batas stabilitas fisibilitas Bohr–Wheeler). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan neutron tambahan berfungsi sebagai 'lem' murni; sebenarnya neutron memperbesar radius R sekaligus menjaga keseimbangan energi simetri.</p>
  </details>
  <details>
  <summary><h3>C. Parameter fisibilitas Z^2/A dan ketidakstabilan terhadap fisi spontan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio energi Coulomb terhadap energi permukaan dengan batas akhir tabel periodik nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter fisibilitas x = E_C / (2 E_S) dan menentukan ambang kritis Z^2/A ≈ 49–50.</p>
  <h4>Poin bahasan</h4><ul><li>Persaingan gaya pengikat permukaan E_S = a_S A^2/3 dengan gaya perobek Coulomb E_C = a_C Z^2 A^-1/3.</li><li>Kriteria Bohr–Wheeler: bola menjadi tak stabil terhadap deformasi kuadrupol jika E_C ≥ 2 E_S.</li><li>Rasio kritis (Z^2/A)_crit = 2 a_S / a_C ≈ 2(17,8)/0,711 ≈ 50.</li><li>Nilai Z^2/A untuk 238U (~35,6) masih di bawah ambang namun memungkinkan fisi terowongan.</li><li>Peran efek penghalang mikroskopis dalam memungkinkan keberadaan unsur superberat (Z > 104).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>x = (Z^2/A) / (Z^2/A)_crit = parameter fisibilitas Bohr–Wheeler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Z^2/A dan bagi dengan nilai kritis ~50,1 (bergantung himpunan parameter SEMF).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 235U (Z=92, A=235): Z^2/A = 8 464 / 235 = 36,02 (x ≈ 0,72). Untuk 252Cf (Z=98, A=252): Z^2/A = 9 604 / 252 = 38,11 (x ≈ 0,76). Tidak heran 252Cf memiliki laju fisi spontan jauh lebih tinggi dari 235U! Latihan: Hitung nilai Z^2/A untuk 294Og (Z=118, A=294).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi energi penghalang fisi multi-dimensi Strutinsky.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10B. Lanjut ke: Bab 10D (keseimbangan pelepasan energi pada fisi uranium). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inti dengan Z^2/A > 50 tidak mungkin pernah disintesis sekejap pun; efek stabilisasi mikroskopis masih memberi penghalang kecil.</p>
  </details>
  <details>
  <summary><h3>D. Neraca energi ~200 MeV dari penurunan B/A antara 235U dan fragmen A ≈ 117</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara transparan mengapa satu reaksi fisi 235U menghasilkan ~200 MeV energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan selisih B/A antara 235U (~7,59 MeV) dan rata-rata fragmen fisi (~8,45–8,50 MeV).</p>
  <h4>Poin bahasan</h4><ul><li>Perkiraan cepat Q_fisi ≈ A × [B/A(fragmen) - B/A(induk)].</li><li>Mengapa distribusi energi kinetik fragmen fisi (~168 MeV) menyumbang bagian terbesar.</li><li>Sumbangan foton γ prompt (~7 MeV), neutron prompt (~5 MeV), serta peluruhan β/γ tertunda (~20 MeV).</li><li>Perbandingan energi per massa bahan bakar: fisi 235U (~0,85 MeV/nukleon) vs fusi D–T (~3,52 MeV/nukleon).</li><li>Mengapa fusi lebih kaya energi per kilogram dibanding fisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_fisi = ΣB_produk - B_induk; energi per nukleon reaksi = Q / A_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi: Q ≈ 236 × (8,46 - 7,59) ≈ 205 MeV (data aktual fisi termal 235U + n ≈ 200 MeV energi terpulihkan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada fisi 235U → 141Ba + 92Kr + 3n, selisih Δ(B/A) rata-rata sekitar +0,85 MeV/nukleon. Dikalikan 236 nukleon diperoleh ~200,6 MeV. Bandingkan dengan pembakaran kimia karbon (~4 eV/atom): fisi ~50 juta kali lebih padat energi per atom! Latihan: Hitung energi per nukleon untuk reaksi fusi D + T → 4He + n (Q = 17,59 MeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan reaktor nuklir, moderator neutron, atau penampang lintang fisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10C. Lanjut ke: Bab 10E (batas akhir stabilitas α di atas 208Pb). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi ~200 MeV seluruhnya keluar sebagai radiasi γ; sekitar 84% berupa energi kinetik fragmen berat.</p>
  </details>
  <details>
  <summary><h3>E. Akhir nuklida stabil di 208Pb / 209Bi dan pulau nuklida berumur panjang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa tidak ada inti yang benar-benar stabil permanen di atas timbal (Z = 82).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q_α positif pada 209Bi, 232Th, 235U, dan 238U untuk memverifikasi ketidakstabilan energetiknya.</p>
  <h4>Poin bahasan</h4><ul><li>Status 208Pb sebagai inti benar-benar stabil terberat yang diketahui secara eksperimental.</li><li>Penemuan radioaktivitas α sangat lambat pada 209Bi (T_1/2 ≈ 2×10^19 tahun).</li><li>Tiga rantai peluruhan alami primordial: 238U, 235U, dan 232Th.</li><li>Hubungan langsung penurunan B/A di atas A=208 dengan Q_α > 0.</li><li>Ringkasan akhir tren kurva energi ikat sebelum beralih ke dimensi fisik (radius) pada Bab 11.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_α > 0 untuk hampir seluruh nuklida di wilayah Z > 82.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi Q_α(209Bi) = [M(209Bi) - M(205Tl) - M(4He)] c^2 = Δ(209Bi) - Δ(205Tl) - Δ(4He).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan Δ(209Bi)=-18,259 MeV, Δ(205Tl)=-23,821 MeV, dan Δ(4He)=+2,425 MeV: Q_α(209Bi) = -18,259 - (-23,821) - 2,425 = +3,137 MeV (> 0). Secara energetik 209Bi meluruh α, walau usia paruhnya milyaran kali usia alam semesta! Latihan: Hitung Q_α untuk 210Po (Δ=-15,953 MeV) menuju 206Pb (Δ=-23,785 MeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencarian eksperimental Pulau Stabilitas superberat (Z=114–126) berbasis model shell.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10D. Lanjut ke: Bab 11A (hukum skala radius inti R = r_0 A^(1/3)). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan 209Bi stabil absolut karena dulu terdaftar stabil sebelum deteksi peluruhan α tahun 2003.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hukum Skala Radius Inti R = r0 A^(1/3) dan Saturasi Kerapatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari energi menuju geometri ruang inti. Hukum skala empiris R = r_0 A^(1/3) diturunkan dari volume konstan per nukleon dan dikaitkan langsung dengan nilai numerik r_0 dari berbagai jenis eksperimen.</p>
  <details>
  <summary><h3>A. Penurunan hukum skala R = r_0 A^(1/3) dari asumsi volume sebanding A</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ekuivalensi matematis antara saturasi kerapatan materi nuklir ρ_0 dan hukum pangkat sepertiga radius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius inti, volume inti, dan kerapatan massa/jumlah nukleon untuk berbagai A.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi bola seragam bervolume V = (4/3)πR^3 sebanding dengan jumlah nukleon A.</li><li>Identifikasi konstanta r_0 sebagai radius efektif per satu nukleon.</li><li>Nilai tipikal r_0 ≈ 1,2 fm (muatan/hamburan elektron) vs 1,25–1,4 fm (interaksi kuat).</li><li>Bukti empiris bahwa kerapatan pusat inti ρ_0 ≈ 0,16–0,17 nukleon/fm^3 hampir sama untuk semua inti sedang dan berat.</li><li>Kaitan langsung kerapatan massa nuklir ρ_m ≈ 2,3×10^17 kg/m^3 dengan bintang neutron.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R = r_0 A^(1/3) (fm); 1 fm = 10^-15 m; ρ_0 = 3 / (4π r_0^3) (nukleon/fm^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi R dalam fm untuk menghitung volume V = (4/3)πR^3 dan kerapatan jumlah ρ_0 = A / V = 3 / (4π r_0^3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan r_0 = 1,20 fm, diperoleh ρ_0 = 3 / (4π × 1,20^3) = 3 / 21,715 = 0,138 nukleon/fm^3. Dengan r_0 = 1,14 fm (kerapatan pusat dalam eksperimen Hofstadter), ρ_0 = 0,161 nukleon/fm^3. Untuk 208Pb (A=208, r_0=1,20 fm): R = 1,20 × 208^(1/3) = 1,20 × 5,925 = 7,11 fm. Latihan: Hitung radius dan volume inti 56Fe dan 12C menggunakan r_0 = 1,20 fm.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas aproksimasi bola seragam; profil difusi kulit dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10E. Lanjut ke: Bab 11B (kerapatan massa nuklir yang independen A). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap radius inti berbanding lurus dengan A sehingga menyalahi sifat saturasi kerapatan materi nuklir.</p>
  </details>
  <details>
  <summary><h3>B. Independensi kerapatan massa nuklir terhadap nomor massa A</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerapatan massa dalam satuan SI (kg/m^3) dan membandingkannya dengan kerapatan benda padat biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa ρ_m bebas dari A dan mengevaluasi perubahannya akibat perbedaan r_0.</p>
  <h4>Poin bahasan</h4><ul><li>ρ_m = (A · u) / [(4/3)π r_0^3 A] = u / [(4/3)π r_0^3].</li><li>Perbandingan ekstrem terhadap atom hidrogen/emas (~10^4 kg/m^3): beda 13 orde besaran.</li><li>Mengapa inti lebih tepat dimodelkan sebagai cairan tak termampatkan (incompressible fluid).</li><li>Sensitivitas besar ρ_m terhadap pilihan r_0 karena bergantung pada r_0^-3.</li><li>Estimasi kasar kerapatan bintang neutron dengan menyamakan skalanya ke ρ_0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u = 1,660 539 × 10^-27 kg; 1 fm^3 = 10^-45 m^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ_m = 1,6605×10^-27 kg / [(4/3)π (r_0 × 10^-15 m)^3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk r_0 = 1,20 fm: V_1 = (4/3)π (1,20)^3 × 10^-45 m^3 = 7,238×10^-45 m^3 → ρ_m = 1,6605×10^-27 / 7,238×10^-45 = 2,29×10^17 kg/m^3. Jika r_0 diubah sedikit ke 1,25 fm, ρ_m turun ke 2,03×10^17 kg/m^3 (-11,5%). Latihan: Hitung massa sepotong materi nuklir berukuran 1 cm^3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan keadaan (EoS) materi nuklir padat atau transisi fase kuark-gluon.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11A. Lanjut ke: Bab 11C (perbedaan r_0 muatan vs r_0 nuklir/materi). Rujukan: Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Mengira r_0 = 1,2 fm berlaku presisi identik bagi inti 4He dan 208Pb padahal efek permukaan membuat inti ringan lebih renggang.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa nilai r_0 berbeda antar-metode: muatan vs interaksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebingungan saat satu sumber memakai r_0 = 1,12 fm, sumber lain 1,20 fm, dan lainnya 1,35 fm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan radius muatan ekuivalen bola seragam R_eq, radius setengah-kerapatan c, dan radius interaksi R_int.</p>
  <h4>Poin bahasan</h4><ul><li>Radius muatan ekuivalen R_eq = sqrt(5/3) R_rms (diperoleh dari elektron/muon).</li><li>Radius setengah-kerapatan c pada distribusi Fermi (c ≈ 1,07–1,12 A^1/3 fm).</li><li>Radius interaksi efektif R_int dari hamburan neutron atau partikel α (r_0 ≈ 1,3–1,4 fm).</li><li>Mengapa jangkauan gaya kuat (~1,4 fm) memperbesar radius efektif hamburan hadron.</li><li>Daftar periksa pencantuman jenis radius setiap kali mengutip nilai r_0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R_rms = radius akar-rata-kuadrat; R_eq = sqrt(5/3) R_rms; c = radius pada ρ(c) = ρ_0/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola seragam berjari-jari R_eq: R_rms^2 = (3/5) R_eq^2. Selalu periksa apakah nilai r_0 dalam buku merujuk pada R_rms, R_eq, atau c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 208Pb, radius muatan eksperimental R_rms ≈ 5,501 fm (Angeli & Marinova, 2013). Nilai R_eq = sqrt(5/3) × 5,501 = 7,102 fm → r_0,eq = 7,102 / 208^(1/3) = 1,199 fm. Sebaliknya jika seseorang salah memakai R_rms langsung, ia akan memperoleh r_0 = 0,928 fm! Latihan: Hitung R_eq dari R_rms(56Fe) ≈ 3,738 fm dan tentukan r_0,eq-nya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi polarisasi vakum atau ukuran berhingga proton dalam perhitungan R_rms di subbab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B. Lanjut ke: Bab 11D (penyimpangan A^(1/3) pada inti ringan dan isotop). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95; Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan R_rms suatu inti dengan R_eq inti lain secara langsung seolah-olah keduanya besaran yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpangan dari hukum A^(1/3) di inti ringan dan efek isotop</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi di mana kurva sederhana R = r_0 A^(1/3) gagal mencocokkan data eksperimental presisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung residual R_exp - r_0 A^(1/3) untuk deret A ringan (4He–40Ca) dan deret isotop stabil.</p>
  <h4>Poin bahasan</h4><ul><li>Pada A < 20, fraksi permukaan sangat besar sehingga R_exp / A^(1/3) lebih tinggi daripada inti berat.</li><li>Efek isotop: saat neutron ditambahkan pada Z tetap, R_ch tumbuh lebih lambat daripada A^(1/3).</li><li>Pendekatan empiris modifikasi dua-suku: R_eq ≈ (r_0 + r_1 A^(-2/3)) A^(1/3).</li><li>Pengecualian mencolok pada inti halo ringan seperti 11Li.</li><li>Kesimpulan bahwa A^(1/3) adalah tren makroskopis orde pertama, bukan identitas eksak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_0, r_1 = parameter fit empiris terhadap basis data Angeli & Marinova (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio empiris R_rms / A^(1/3) untuk 12C, 40Ca, 120Sn, dan 208Pb untuk memantau konvergensi menuju ~0,93 fm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan data muatan: 12C (R_rms=2,470 fm → 2,470/12^(1/3)=1,079 fm), 40Ca (3,478/40^(1/3)=1,017 fm), 208Pb (5,501/208^(1/3)=0,928 fm). Terlihat jelas nilai rasio turun monoton dari inti ringan ke inti berat! Latihan: Hitung R_rms / A^(1/3) untuk 16O (R_rms = 2,699 fm).</p>
  <h4>Batas Cakupan</h4><p>Hanya mendokumentasikan tren data radius muatan; penjelasan anomali isotop akibat deformasi/kulit neutron diulas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C. Lanjut ke: Bab 11E (hubungan radius dengan energi Coulomb). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim hukum R = 1,2 A^(1/3) fm memiliki akurasi lebih baik dari 1% untuk seluruh tabel nuklida termasuk 4He.</p>
  </details>
  <details>
  <summary><h3>E. Konsistensi silang antara radius muatan dan parameter Coulomb a_C</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data geometri (Bab 11) dengan data massa/energi (Bab 10) melalui satu konstanta r_0 bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak r_0 dari energi Coulomb antar-inti cermin dan membandingkannya dengan r_0 hamburan elektron.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan energi ikat pasangan inti cermin (Z, N) dan (Z-1, N+1) hanya berasal dari Coulomb.</li><li>Rumus energi Coulomb bola seragam: ΔE_C = (3/5)(e^2 / 4πε_0 R) [2Z - 1] (untuk ΔZ=1).</li><li>Pengujian silang menggunakan pasangan 11B–11C, 13C–13N, 15N–15O, dan 41Ca–41Sc.</li><li>Kesesuaian menakjubkan r_0 ≈ 1,20–1,25 fm dari dua eksperimen sama sekali berbeda.</li><li>Makna mendalam: bukti kesimetrian muatan gaya nuklir kuat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_C = [M_A(Z) - M_A(Z-1)] c^2 + (m_n - m_H) c^2 (dengan m_n - m_H = 0,782 35 MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari ΔE_C ≈ (3/5) (1,440 MeV·fm / r_0 A^(1/3)) (2Z - 1), pecahkan r_0 = 0,864 (2Z - 1) / (ΔE_C A^(1/3)) fm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pasangan inti cermin 15N (Z=7) dan 15O (Z=8), diketahui selisih energi Coulomb ΔE_C ≈ 3,54 MeV. Dengan A^(1/3) = 15^(1/3) = 2,466 dan 2Z-1 = 15: r_0 = (0,864 × 15) / (3,54 × 2,466) = 12,96 / 8,73 = 1,48 fm (turun ke ~1,26 fm setelah koreksi pertukaran Coulomb!). Latihan: Hitung estimasi ΔE_C untuk pasangan 27Al–27Si (Z_atas=14) dengan r_0 = 1,25 fm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas anomali Nolen–Schiffer secara kuantitatif tingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11D. Lanjut ke: Bab 12A (hamburan elektron elastis Hofstadter). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan selisih massa (m_n - m_H) = 0,782 MeV saat menghitung ΔE_C dari selisih massa atom inti cermin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Hamburan Elektron Elastis dan Faktor Bentuk Muatan Hofstadter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode eksperimental paling bersih untuk mengukur distribusi muatan inti—hamburan elektron berenergi tinggi yang dirintis Robert Hofstadter (1956, Nobel 1961)—tanpa gangguan interaksi nuklir kuat.</p>
  <details>
  <summary><h3>A. Mengapa elektron berenergi tinggi menjadi probe muatan inti ideal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan berkas elektron ratusan MeV dibanding partikel α atau neutron dalam memetakan profil muatan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang de Broglie λ elektron untuk memastikan syarat resolusi λ ≲ R inti.</p>
  <h4>Poin bahasan</h4><ul><li>Elektron adalah lepton titik tanpa interaksi nuklir kuat—hanya interaksi elektromagnetik (QED).</li><li>Kebutuhan energi kinetik E ~ 100–500 MeV agar λ = ħc/E sebanding dengan ukuran inti (1–5 fm).</li><li>Perbandingan resolusi: elektron 200 MeV (λ ≈ 0,99 fm) vs sinar-X 100 keV (λ ≈ 12 400 fm).</li><li>Mengapa penampang lintang Rutherford titik harus diganti dengan penampang lintang Mott (efek spin).</li><li>Sejarah fasilitas akselerator linear Stanford (HEPL) oleh tim Hofstadter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ħc = 197,327 MeV·fm; λ_bar = λ / (2π) = ħc / p c ≈ ħc / E (limit ultrarelativistik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang gelombang tereduksi λ_bar = 197,327 / E(MeV) fm. Untuk membedakan detail tepi kulit (~1 fm), syarat minimal E ≳ 200 MeV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada eksperimen Hofstadter E = 183 MeV pada inti emas (Au), λ_bar = 197,327 / 183 = 1,078 fm (λ = 6,77 fm), sangat memadai untuk melihat minimum difraksi muatan inti emas (R ≈ 6,5 fm). Latihan: Berapa energi elektron minimum agar λ_bar = 0,40 fm?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hamburan inelastis dalam (DIS) pembuktian struktur kuark proton.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11E. Lanjut ke: Bab 12B (penampang lintang Mott dan transfer momentum q). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus non-relativistik λ = h/√(2mE) untuk elektron 200 MeV; pada energi ini E ≫ m_e c^2 = 0,511 MeV.</p>
  </details>
  <details>
  <summary><h3>B. Penampang lintang Mott dan transfer momentum q</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hamburan elektron relativistik dari inti titik bermuatan Ze sebelum memasukkan ukuran berhingga inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar transfer momentum q = |p_f - p_i| sebagai fungsi energi E dan sudut hamburan θ.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus penampang lintang Mott (limit M_inti → ∞): (dσ/dΩ)_Mott = [Z α ħc / (2 E sin^2(θ/2))]^2 cos^2(θ/2).</li><li>Peran faktor cos^2(θ/2) akibat kekekalan helisitas elektron ultrarelativistik (hamburan balik 180° tertekan).</li><li>Definisi transfer momentum elastis ħq = 2(E/c) sin(θ/2).</li><li>Koreksi pental inti (recoil) pada sudut besar melalui faktor E'/E.</li><li>Mengapa data hamburan selalu diplot sebagai fungsi q (bukan sudut θ mentah).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>α ≈ 1/137,036 (konstanta struktur halus); θ = sudut hamburan; q = bilangan gelombang transfer (fm^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = (2 E / ħc) sin(θ/2) [fm^-1]. Pada inti bermassa M, energi elektron akhir E' = E / [1 + (2E/Mc^2) sin^2(θ/2)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron E = 300 MeV dihamburkan elastis pada θ = 60° oleh inti berat (abaikan recoil). sin(30°) = 0,5 → q = (2 × 300 / 197,327) × 0,5 = 1,520 fm^-1. Untuk 12C (Mc^2 ≈ 11 175 MeV), koreksi recoil E'/E = 1/[1 + (600/11175)×0,25] = 0,9868. Latihan: Hitung q untuk E = 420 MeV dan θ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai aproksimasi Born orde pertama; efek distorsi gelombang (DWBA) pada Z besar disebutkan sebagai batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12A. Lanjut ke: Bab 12C (faktor bentuk muatan F(q^2)). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi pental inti E'/E ketika menafsirkan hamburan elektron ratusan MeV pada target sangat ringan seperti proton atau deuteron.</p>
  </details>
  <details>
  <summary><h3>C. Faktor bentuk muatan F(q) sebagai transformasi Fourier kerapatan ρ(r)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bagaimana ukuran berhingga inti memodifikasi penampang lintang Mott melalui faktor interferensi F(q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F(q) dalam aproksimasi Born untuk kerapatan bola seragam dan menjelaskan munculnya minimum difraksi.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi eksperimental (dσ/dΩ)_exp = (dσ/dΩ)_Mott × |F(q^2)|^2.</li><li>Hubungan transformasi Fourier 3D: F(q) = ∫ ρ(r) e^(i q·r) d^3r (normalisasi F(0) = 1).</li><li>Penyederhanaan untuk inti sferis simetris: F(q) = (4π/q) ∫ r ρ(r) sin(qr) dr.</li><li>Bentuk analitik bola seragam berjari-jari R: F(q) = 3 [sin(qR) - qR cos(qR)] / (qR)^3.</li><li>Penentuan radius langsung dari lokasi minimum difraksi pertama q_1 R ≈ 4,493.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>F(q) = faktor bentuk muatan (tak berdimensi); ρ(r) = kerapatan muatan ternormalisasi (∫ ρ d^3r = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari posisi sudut minimum difraksi pertama θ_1, hitung q_1 = (2E/ħc)sin(θ_1/2), lalu taksir R ≈ 4,493 / q_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misal elektron E = 420 MeV pada 40Ca menunjukkan minimum difraksi pertama pada θ_1 ≈ 39°. Maka q_1 = (2×420/197,327)×sin(19,5°) = 4,257×0,3338 = 1,421 fm^-1. Nilai taksiran bola seragam R ≈ 4,493 / 1,421 = 3,16 fm (lebih kecil dari R_eq ≈ 4,49 fm karena efek difusitas permukaan dan distorsi gelombang!). Latihan: Evaluasi F(q) untuk bola seragam saat qR = 1,0.</p>
  <h4>Batas Cakupan</h4><p>Minimum difraksi pada eksperimen nyata (Z besar) tidak pernah nol sempurna akibat distorsi gelombang Coulomb.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12B. Lanjut ke: Bab 12D (ekspansi Taylor q kecil dan radius RMS). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda mutlak kuadrat pada |F(q)|^2 saat membandingkan langsung dengan rasio penampang lintang terukur.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi Taylor F(q) pada q kecil untuk mengekstrak radius RMS</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan metode bebas-model (model-independent) untuk mengukur radius akar-rata-kuadrat <r^2>^(1/2) langsung dari kemiringan awal F(q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspansi F(q) ≈ 1 - (1/6) q^2 <r^2> dan mengekstrak R_rms dari data kemiringan pada q^2 → 0.</p>
  <h4>Poin bahasan</h4><ul><li>Ekspansi deret Taylor sin(qr)/(qr) = 1 - (qr)^2/6 + (qr)^4/120 - ...</li><li>Substitusi ke integral Fourier menghasilkan F(q) = 1 - (1/6) q^2 <r^2> + (1/120) q^4 <r^4> - ...</li><li>Penentuan <r^2> = -6 [dF/d(q^2)]_{q^2=0} tanpa mengasumsikan bentuk profil ρ(r) tertentu.</li><li>Keunggulan praktis pengukuran pada transfer momentum rendah untuk proton dan inti ringan.</li><li>Alasan nilai R_rms dari metode ini disebut model-independent radius.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><r^2> = ∫ r^2 ρ(r) d^3r (fm^2); R_rms = sqrt(<r^2>) (fm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika data |F(q)|^2 pada q kecil di-fit ke garis lurus 1 - a q^2, maka karena |F|^2 ≈ 1 - (1/3) q^2 <r^2>, diperoleh R_rms = sqrt(3 a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu dataset hamburan elektron q kecil pada 12C memberikan kemiringan d|F(q)|^2/d(q^2) = -2,03 fm^2. Maka <r^2> = 3 × 2,03 = 6,09 fm^2 → R_rms = √6,09 = 2,468 fm (sangat dekat dengan nilai rujukan 2,470 fm!). Latihan: Hitung F(q) untuk 12C pada q = 0,20 fm^-1 memakai ekspansi hingga suku q^2.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah saat q R_rms ≪ 1; untuk q besar suku orde keempat <r^4> dan DWBA tidak boleh diabaikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12C. Lanjut ke: Bab 12E (keterbatasan aproksimasi Born dan koreksi DWBA). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 antara turunan F(q) (koefisien -1/6) dan turunan |F(q)|^2 (koefisien -1/3) menghasilkan galat faktor √2 pada R_rms.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan aproksimasi Born (PWBA) dan kebutuhan analisis DWBA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan fungsi gelombang bidang elektron tidak lagi akurat pada inti berat bermuatan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi parameter kopling Coulomb Zα untuk menentukan perlunya analisis gelombang terdistorsi (DWBA).</p>
  <h4>Poin bahasan</h4><ul><li>Syarat keabsahan aproksimasi Born bidang (PWBA): Zα ≪ 1.</li><li>Mengapa untuk 12C (Zα ≈ 0,044) PWBA cukup baik, sedangkan untuk 208Pb (Zα ≈ 0,60) PWBA gagal total.</li><li>Efek pemfokusan Coulomb: energi efektif elektron di dalam inti sedikit lebih besar (q_eff > q).</li><li>Pengisian lembah nol difraksi akibat interferensi gelombang terdistorsi.</li><li>Penggunaan metode phase-shift Dirac (DWBA) pada analisis presisi modern.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Zα = parameter kekuatan interaksi elektromagnetik inti-elektron (α = 1/137,036).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Zα dan pergeseran efektif q_eff ≈ q [1 + (3/2)(Z α ħc)/(E R)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 208Pb (Z=82, R≈7,1 fm) yang ditembak elektron 200 MeV: Zα = 82/137,036 = 0,598 (tidak kecil!). Energi efektif elektron naik sebesar ΔE ≈ (3/2)(82×1,440)/7,1 = +25 MeV. Akibatnya seluruh pola difraksi bergeser ke sudut lebih kecil. Latihan: Hitung nilai Zα untuk 40Ca (Z=20) dan 79Au (Z=79).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan integrasi numerik persamaan Dirac radial untuk pemecahan DWBA.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12D. Lanjut ke: Bab 13A (distribusi kerapatan muatan Fermi dua-parameter). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan posisi nol difraksi PWBA q_1 R = 4,493 secara naif pada data hamburan inti emas atau timbal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Distribusi Kerapatan Muatan Fermi Dua-Parameter dan Radius RMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan profil muatan dua-parameter Fermi (2pF / Woods-Saxon) yang menjadi temuan paling ikonik eksperimen Hofstadter: bagian dalam inti berkerapatan konstan dengan ketebalan kulit permukaan t yang hampir universal (~2,3–2,4 fm).</p>
  <details>
  <summary><h3>A. Bentuk matematis distribusi Fermi dua-parameter (2pF)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi ρ(r) yang memodelkan kerapatan datar di pusat dan peluruhan eksponensial halus di permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai ρ(r)/ρ_0 pada berbagai jari-jari r dan membuktikan makna fisis parameter c dan a.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus baku 2pF: ρ(r) = ρ_0 / [1 + exp((r - c)/a)].</li><li>Parameter c (radius setengah-kerapatan): saat r = c, ρ(c) = ρ_0 / 2.</li><li>Parameter a (difusitas permukaan): mengatur kelandaian tepi muatan inti.</li><li>Normalisasi total muatan: ∫ 4πr^2 ρ(r) dr = Z e.</li><li>Perbandingan visual 2pF terhadap bola bertepi tajam (limit a → 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ρ_0 = kerapatan pusat; c = radius setengah-kerapatan (fm); a = difusitas permukaan (fm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi x = (r - c)/a: ρ(r)/ρ_0 = 1 / (1 + e^x). Periksa nilai di r = c - 2a, c, dan c + 2a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 208Pb dengan c = 6,62 fm dan a = 0,55 fm: pada r = 5,52 fm (x=-2), ρ/ρ_0 = 1/(1+e^-2) = 0,881; pada r = 6,62 fm (x=0), ρ/ρ_0 = 0,500; pada r = 7,72 fm (x=+2), ρ/ρ_0 = 0,119. Latihan: Hitung ρ/ρ_0 di pusat r = 0 untuk 208Pb dan jelaskan mengapa exp(-c/a) ≪ 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi cekungan pusat tiga-parameter (3pF) atau osilasi kerapatan Gaussian (SOG).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12E. Lanjut ke: Bab 13B (ketebalan kulit t = 4 ln 3 · a). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan parameter a (difusitas ~0,54 fm) dengan ketebalan kulit t (jarak 90% ke 10%, ~2,4 fm).</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan kulit permukaan t (transisi 90% menuju 10%)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan analitik eksak antara difusitas a dan ketebalan kulit t yang terukur pada eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung t = 4 a ln(3) dan membandingkannya lintas inti dari magnesium hingga timbal.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi standar ketebalan kulit t = r_10% - r_90%.</li><li>Penurunan: ρ/ρ_0 = 0,9 → exp((r_90 - c)/a) = 1/9; ρ/ρ_0 = 0,1 → exp((r_10 - c)/a) = 9.</li><li>Pengurangan kedua persamaan memberi t = 2 a ln(9) = 4 a ln(3) ≈ 4,394 a.</li><li>Nilai universal eksperimental Hofstadter: t ≈ 2,3–2,4 fm (a ≈ 0,52–0,55 fm) untuk hampir semua inti A ≥ 16.</li><li>Mengapa t konstan mencerminkan jangkauan tetap gaya nuklir kuat di permukaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>t = r_10% - r_90% = ketebalan kulit (fm); ln(9) = 2 ln(3) ≈ 2,1972.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = 4 a ln(3) ≈ 4,394 4 a. Sebaliknya bila t diketahui dari grafik profil, a = t / 4,394 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada emas (197Au), Hofstadter menemukan a ≈ 0,535 fm. Ketebalan kulit t = 4,3944 × 0,535 = 2,35 fm. Artinya ~90% penurunan kerapatan berlangsung dalam bentang ~2,35 fm terlepas dari ukuran total inti! Latihan: Jika ketebalan kulit suatu inti terukur t = 2,40 fm, hitung nilai difusitas a-nya.</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk inti sedang–berat (c/a ≫ 1); untuk inti sangat ringan profil Gaussian lebih sesuai.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13A. Lanjut ke: Bab 13C (rumus analitik <r^2> dan R_rms untuk 2pF). Rujukan: Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan ketebalan kulit 2,4 fm sebagai selaput neutron terpisah; t adalah jarak transisi seluruh kerapatan muatan 90%→10%.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan radius RMS dengan parameter 2pF (c dan a)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan praktis antara <r^2> dengan parameter c dan a untuk mengaitkan profil Hofstadter dengan tabel modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_rms dari (c, a) menggunakan ekspansi Sommerfeld dan membandingkannya dengan nilai bola seragam.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk rasio penuh Sommerfeld saat exp(-c/a) ≪ 1: <r^2> = (3/5) c^2 [1 + (10/3)(π a / c)^2 + (7/3)(π a / c)^4] / [1 + (π a / c)^2].</li><li>Ekspansi orde pertama rasio tersebut menghasilkan aproksimasi <r^2> ≈ (3/5) c^2 [1 + (7/3)(π a / c)^2] = (3/5) c^2 + (7/5) π^2 a^2.</li><li>Pengaruh ketebalan kulit dalam memperbesar R_rms dibanding nilai bola tajam sqrt(3/5) c.</li><li>Mengapa untuk 208Pb perbedaan c (6,62 fm) dan R_eq (7,10 fm) mencapai ~0,48 fm.</li><li>Validitas numerik ekspansi Sommerfeld pada inti berat vs galat pada inti ringan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi Sommerfeld (exp(-c/a) → 0): <r^2> = (3/5) c^2 + (7/5) π^2 a^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_rms = sqrt[(3/5) c^2 + (7/5) π^2 a^2] (versi disederhanakan tanpa koreksi suku (πa/c)^2 pada penyebut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 208Pb (c = 6,624 fm, a = 0,549 fm): (3/5)c^2 = 0,6×43,877 = 26,326 fm^2; (7/5)π^2 a^2 = 13,817×0,3014 = 4,164 fm^2. Jumlah aproksimasi: 26,326 + 4,164 = 30,490 fm^2 → R_rms ≈ 5,522 fm. Versi rasio penuh [1 + (10/3)(πa/c)^2 + (7/3)(πa/c)^4] / [1 + (πa/c)^2] menghasilkan 26,326 × (1 + 0,2260 + 0,0107) / (1 + 0,0678) = 30,491 fm^2 → R_rms ≈ 5,522 fm (selisih <0,4% dari data eksperimental 5,501 fm Angeli & Marinova!). Latihan: Hitung R_rms bola tajam jika a = 0 dan c = 6,624 fm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan suku orde O(a^4/c^2) atau efek deformasi β_2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13B. Lanjut ke: Bab 13D (konvolusi ukuran berhingga proton). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menghitung R_rms dari rumus bola tajam √(3/5)c tanpa menyertakan kontribusi difusitas a.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi ukuran berhingga proton pada distribusi muatan inti</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan distribusi titik pusat proton ρ_p(r) dari distribusi muatan teramati ρ_ch(r) dalam eksperimen elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius titik-proton R_p dari radius muatan R_ch menggunakan penjumlahan kuadratur.</p>
  <h4>Poin bahasan</h4><ul><li>Muatan inti teramati merupakan konvolusi kerapatan posisi proton dengan ukuran muatan proton itu sendiri.</li><li>Rumus hubungan kuadratur: <r^2>_ch = <r^2>_p + <r^2>_proton + (N/Z) <r^2>_neutron + koreksi Darwin–Foldy.</li><li>Nilai radius muatan proton r_p ≈ 0,8414 fm (CODATA 2022) dan <r^2>_neutron ≈ -0,116 fm^2.</li><li>Koreksi Darwin–Foldy ħ^2/(8 m_p^2 c^2) ≈ +0,033 fm^2.</li><li>Signifikansi koreksi ini pada inti ringan (4He, 12C) dibanding inti berat (208Pb).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><r^2>_ch = <r^2>_p + r_p^2 + (N/Z) r_n^2 + 3/(4 m_p^2 c^2) [ħ=c=1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecahkan R_p = sqrt[<r^2>_ch - r_p^2 - (N/Z) r_n^2 - 0,033 fm^2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 12C (Z=6, N=6, R_ch = 2,470 fm → <r^2>_ch = 6,101 fm^2): kurangi r_p^2 = 0,708 fm^2, tambah -(1)(-0,116)=+0,116 fm^2, kurangi Darwin–Foldy 0,033 fm^2 → <r^2>_p = 5,476 fm^2 → R_p = 2,340 fm (lebih kecil 5,3%!). Latihan: Ulangi untuk 208Pb (R_ch = 5,501 fm, N/Z = 1,537) dan tunjukkan koreksi persentasenya jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi spin-orbit relativistik pada inti berat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13C. Lanjut ke: Bab 13E (konstanta kerapatan pusat ρ_0 lintas inti). Rujukan: Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan radius muatan terukur R_ch dengan radius sebaran titik-proton R_p pada inti sangat ringan seperti 4He.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi profil kerapatan pusat ρ_0 dari 12C hingga 208Pb</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif hasil utama Hofstadter: kerapatan pusat inti konstan ~0,16 nukleon/fm^3 untuk A ≥ 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerapatan muatan pusat ρ_0,ch dan kerapatan nukleon pusat ρ_0 ≈ (A/Z) ρ_0,ch dari normalisasi 2pF.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus normalisasi aproksimasi: Z ≈ (4/3)π c^3 ρ_0,ch [1 + (π a / c)^2].</li><li>Konversi kasar kerapatan muatan ke kerapatan materi: ρ_0 ≈ (A/Z) ρ_0,ch.</li><li>Mengapa 4He memiliki kerapatan pusat anomali lebih tinggi (~0,20 nukleon/fm^3) dibanding inti berat.</li><li>Grafik tumpuk (overlay) profil ρ(r) untuk 16O, 40Ca, 120Sn, dan 208Pb yang menunjukkan plateau identik.</li><li>Keterbatasan dalam mengukur pusat r → 0 secara presisi tinggi tanpa transfer momentum sangat besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ρ_0,ch = kerapatan proton pusat (fm^-3); ρ_0 = kerapatan nukleon total pusat (fm^-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ρ_0,ch = Z / {(4/3)π c^3 [1 + (π a / c)^2]}, lalu taksir ρ_0 = (A/Z) ρ_0,ch.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 208Pb (Z=82, c=6,624 fm, a=0,549 fm): (πa/c)^2 = 0,0678; (4/3)πc^3 = 1 217,6 fm^3 → penyebut = 1 217,6×1,0678 = 1 300,2 fm^3. Maka ρ_0,ch = 82/1 300,2 = 0,0631 p/fm^3 dan ρ_0 ≈ (208/82)×0,0631 = 0,160 nukleon/fm^3! Latihan: Hitung ρ_0 untuk 197Au (Z=79, c=6,38 fm, a=0,535 fm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada profil 2pF halus; fluktuasi kecil di r ≈ 0 tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13D. Lanjut ke: Bab 14A (metode pengukuran radius muatan alternatif). Rujukan: Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inti berat memiliki kerapatan pusat jauh lebih padat daripada inti sedang; justru kerapatan pusatnya hampir identik.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh parameter 2pF terhadap momen kuadratur keempat <r^4> dan faktor bentuk q menengah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana data transfer momentum q menengah memisahkan nilai c dan a secara independen, bukan hanya kombinasi R_rms.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sensitivitas bentuk tepi permukaan inti pada wilayah transfer momentum q ≈ 0,8–2,0 fm^-1.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa pengukuran q rendah hanya menentukan <r^2> (tidak dapat memisahkan c dan a sekaligus).</li><li>Peran suku orde keempat +(1/120) q^4 <r^4> dalam memecah degenerasi antara dua pasangan (c, a) yang berbeda.</li><li>Cara difusitas a meredam amplitudo puncak difraksi sekunder (exponential damping exp(-π a q)).</li><li>Perbandingan dua inti dengan R_rms mirip tetapi ketebalan kulit berbeda.</li><li>Kriteria kecukupan rentang q eksperimen Hofstadter untuk mengekstrak parameter 2pF secara unik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor peredam tepi permukaan ≈ exp(-π a q); momen keempat <r^4> = ∫ r^4 ρ(r) d^3r (fm^4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada q menengah, penurunan tajam amplitudo amplop difraksi mengikuti rasio exp(-π a q_2) / exp(-π a q_1) = exp(-π a Δq).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk a = 0,55 fm, kenaikan transfer momentum sebesar Δq = 1,0 fm^-1 menekan amplop faktor bentuk oleh faktor e^(-π×0,55×1,0) = e^(-1,728) = 0,178 (turun lebih dari lima kali lipat!). Bandingkan dengan bola tajam (a = 0) yang amplopnya hanya meluruh secara aljabar ∝ 1/(qR)^2. Latihan: Hitung faktor redaman amplop untuk Δq = 0,50 fm^-1 pada a = 0,52 fm.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau sensitivitas parameter 2pF; metode rekonstruksi bebas-model Fourier–Bessel tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13E. Lanjut ke: Bab 14A (metode pengukuran radius muatan alternatif). Rujukan: Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan satu nilai R_rms saja sudah cukup untuk menentukan profil ρ(r) secara unik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Metode Pengukuran Radius Muatan dan Radius Materi Alternatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi hamburan elektron Hofstadter dengan tiga metode modern utama penentuan radius inti—spektroskopi atom muon, pergeseran isotop laser optik, dan hamburan hadron—yang menjadi tulang punggung tabel Angeli & Marinova (2013).</p>
  <details>
  <summary><h3>A. Atom muon (muonic atoms) dan sinar-X transisi 2p → 1s</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penggantian elektron oleh muon (m_μ ≈ 207 m_e) meningkatkan sensitivitas terhadap ukuran inti secara dramatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius orbit Bohr muon pada inti berat dan membandingkannya dengan radius inti R.</p>
  <h4>Poin bahasan</h4><ul><li>Radius Bohr muon a_μ = a_0 (m_e / m_μ) ≈ 256 fm / Z.</li><li>Untuk timbal (Z=82), a_μ ≈ 3,1 fm—berada jauh di dalam inti (R ≈ 7,1 fm)!</li><li>Pergeseran tingkat energi 1s oleh ukuran berhingga inti mencapai puluhan persen energi transisi sinar-X.</li><li>Keunggulan atom muon dalam memetakan radius muatan absolut presisi tinggi bagi inti stabil.</li><li>Kisah teka-teki radius proton (proton radius puzzle) dari hidrogen muon 2010 vs CODATA lama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>m_μ / m_e ≈ 206,768; a_0 = 52 917,7 fm; a_μ = 255,9 fm / Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio a_μ / R = (255,9 / Z) / (1,20 A^(1/3)) untuk menilai derajat penetrasi fungsi gelombang muon ke dalam inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 208Pb (Z=82, A=208): a_μ = 255,9/82 = 3,12 fm, sedangkan R_eq ≈ 7,10 fm → rasio a_μ/R = 0,44 (< 1!). Muon menghabiskan sebagian besar waktunya di dalam inti sehingga energi sinar-X 2p→1s menyimpang drastis dari inti titik. Latihan: Hitung a_μ dan rasio a_μ/R untuk 12C (Z=6, R_eq ≈ 3,19 fm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi polarisasi nuklir dan QED tingkat tinggi pada spektroskopi muon.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13E. Lanjut ke: Bab 14B (pergeseran isotop optik/laser). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi transisi 2p→1s atom muon timbal masih mendekati rumus titik Bohr E = 13,6 Z^2 (m_μ/m_e)(3/4) eV.</p>
  </details>
  <details>
  <summary><h3>B. Spektroskopi laser dan pergeseran isotop optik δ<r^2></h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengukur perubahan radius muatan δ<r^2> = <r^2>_{A'} - <r^2>_A pada isotop radioaktif berumur pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan pergeseran massa (mass shift) dan pergeseran medan volume (field shift) dari data pergeseran frekuensi.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan dasar pergeseran isotop: δν^(A,A') = K_MS (A'-A)/(AA') + F_FS δ<r^2>^(A,A').</li><li>Mengapa spektroskopi optik mengukur selisih δ<r^2> dengan sangat presisi meski bukan R absolut.</li><li>Peran plot King dalam memisahkan faktor atomik F_FS dan K_MS secara empiris.</li><li>Kombinasi data absolut (elektron/muon) dengan rantai panjang δ<r^2> optik dalam Angeli & Marinova (2013).</li><li>Kemampuan spektroskopi laser kolinear menjangkau isotop eksotik berproduksi rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δν = pergeseran frekuensi garis spektrum (MHz); K_MS = faktor pergeseran massa; F_FS = faktor pergeseran medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari δν terukur dan K_MS, F_FS diketahui: δ<r^2> = [δν - K_MS (A'-A)/(AA')] / F_FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada inti berat, pergeseran massa sangat kecil (proporsional 1/A^2) sehingga pergeseran medan volume F_FS δ<r^2> mendominasi. Jika F_FS = -20 GHz/fm^2 dan teramati δν = -1,20 GHz antara dua isotop genap-genap, maka δ<r^2> = (-1,20)/(-20) = +0,060 fm^2. Latihan: Jelaskan mengapa pada inti ringan pergeseran massa justru jauh lebih besar dari pergeseran medan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan struktur atom multi-elektron (MCDF/CI) untuk mengekstrak F_FS.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14A. Lanjut ke: Bab 14C (pergeseran isotop sinar-X K_α). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menganggap spektroskopi optik laser dapat memberikan nilai R_rms absolut tanpa jangkar referensi dari elektron atau muon.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran isotop sinar-X elektronik K_α</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi data atom muon dan optik laser melalui pengukuran sinar-X kulit-dalam elektron 2p → 1s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan dan batas sensitivitas K_α terhadap pergeseran optik.</p>
  <h4>Poin bahasan</h4><ul><li>Elektron 1s atom memiliki peluang berhingga berada di dalam inti (efek volume).</li><li>Keunggulan K_α: pergeseran massa sangat kecil dan teori kulit-dalam jauh lebih sederhana dari elektron valensi.</li><li>Presisi lebih rendah daripada sinar-X muon karena energi ikat elektron 1s jauh lebih kecil.</li><li>Perannya dalam kompilasi gabungan 799+ radius muatan Angeli & Marinova (2013).</li><li>Kapan K_α berguna untuk verifikasi silang rantai isotop sedang–berat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δE(K_α) = selisih energi sinar-X K_α antara dua isotop (eV atau meV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi proporsionalitas: δE(K_α) ∝ Z^4 δ<r^2> sehingga sensitivitasnya melonjak tajam pada unsur berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena sebanding dengan Z^4, pergeseran volume K_α pada unsur Z=80 adalah (80/20)^4 = 256 kali lebih besar daripada unsur Z=20 untuk nilai δ<r^2> yang sama. Latihan: Bandingkan rasio sensitivitas Z^4 antara timah (Z=50) dan timbal (Z=82).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektrometer kristal melengkung DuMond yang digunakan dalam eksperimen K_α.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14B. Lanjut ke: Bab 14D (pengukuran radius materi via hamburan proton/hadron). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinar-X K_α hanya peka terhadap nomor atom Z dan sama sekali tidak bergantung pada jumlah neutron N.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran radius materi R_m melalui hamburan hadron dan penampang reaksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengukuran distribusi seluruh nukleon (proton + neutron) dari distribusi muatan (proton saja).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir radius interaksi total R_I dari penampang lintang reaksi σ_R pada energi tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa elektron dan muon hanya melihat proton bermuatan, sementara neutron hampir tak terlihat.</li><li>Pendekatan geometris hitam (black-sphere) untuk penampang lintang reaksi: σ_R ≈ π (R_p + R_t)^2.</li><li>Eksperimen hamburan proton elastis berenergi menengah (~0,8–1 GeV) untuk memetakan ρ_m(r).</li><li>Pembuktian keberadaan kulit/halo neutron pada isotop kaya-neutron (mis. 11Li, 6He).</li><li>Ketidakpastian ketergantungan model optik pada ekstraksi R_m.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>σ_R = penampang lintang reaksi total (mb atau fm^2; 1 barn = 100 fm^2); R_p, R_t = radius proyektil dan target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari σ_R terukur: R_p + R_t = sqrt(σ_R / π). Jika proyektil 12C (diketahui), maka radius efektif target dapat diisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika hamburan berkas 11Li pada target 12C memberi σ_R ≈ 1 040 mb = 104 fm^2, maka R_I(11Li) + R_I(12C) = √(104/π) = 5,75 fm. Jika R_I(12C) ≈ 2,61 fm, maka R_I(11Li) ≈ 3,14 fm—hampir menyamai inti 208Pb meski massanya hanya 11! Latihan: Konversikan penampang lintang 1,5 barn menjadi fm^2 dan hitung R_I totalnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model Glauber multi-hamburan secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14C. Lanjut ke: Bab 14E (kompilasi gabungan Angeli & Marinova 2013). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan radius interaksi σ_R/π langsung dengan radius muatan RMS R_ch tanpa mempertimbangkan jangkauan interaksi kuat.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi data multi-metode dalam tabel Angeli & Marinova (2013)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara menggabungkan data absolut (elektron/muon) dan data selisih (optik/K_α) menjadi satu tabel rujukan R_rms global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi antara dua nilai R_rms dari rantai isotop dan membaca ketidakpastian resminya.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi analisis gabungan kuadrat terkecil (least squares) pada dua kelas data: R absolut dan δ<r^2>.</li><li>Jangkauan tabel ADNDT 2013: mencakup isotop Z=1 hingga Z=96.</li><li>Perbedaan ketelitian antara isotop stabil (δR ~ 0,001 fm) dan isotop sangat jauh dari stabilitas (~0,05 fm).</li><li>Penggunaan format standar tabel CR2013 dalam riset fisika nuklir dan atom.</li><li>Daftar periksa verifikasi silang saat mengutip radius muatan untuk perhitungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CR2013 = basis data radius muatan Angeli & Marinova (2013) dalam satuan fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pasangan isotop A_1 dan A_2 dalam rantai sama, pastikan R(A_2)^2 - R(A_1)^2 konsisten dengan δ<r^2> optik dalam batas 1–2σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 40Ca dan 48Ca, tabel Angeli & Marinova mencatat R_ch(40Ca) = 3,4776 fm dan R_ch(48Ca) = 3,4771 fm—hampir identik meskipun ada tambahan 8 neutron! Itu merupakan salah satu anomali radius paling terkenal dalam fisika nuklir. Latihan: Hitung δ<r^2> antara 40Ca dan 48Ca dan bandingkan dengan prediksi hukum A^(1/3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompilasi pembaruan radius muatan terbaru setelah tahun 2020.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14D. Lanjut ke: Bab 15A (radius proton dan anomali teka-teki radius). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai R_ch dari dua publikasi berbeda tanpa memeriksa apakah keduanya memakai konvensi definisi R_rms yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perbandingan Radius Proton, Inti Cermin, dan Kulit Neutron</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas luar penelitian sifat dasar radius nuklir masa kini: ukuran proton tunggal, perbedaan radius neutron–proton (neutron skin), dan lonjakan eksotik inti halo.</p>
  <details>
  <summary><h3>A. Radius muatan proton: dari Hofstadter (1955) ke CODATA 2022</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri evolusi nilai r_p dari 0,74 fm (Hofstadter) hingga nilai konsensus mutakhir 0,8414 fm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dampak revisi r_p dari 0,877 fm ke 0,8414 fm terhadap koreksi radius inti ringan.</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran pionir Hofstadter (1954–1956): r_p ≈ (0,74 ± 0,24) fm (Nobel Lecture).</li><li>Pengukuran hamburan elektron dan spektroskopi hidrogen sebelum 2010: r_p ≈ 0,877 fm.</li><li>Terobosan spektroskopi hidrogen muon (2010): r_p ≈ 0,8418 fm (selisih > 5σ!).</li><li>Resolusi konsensus dan adopsi CODATA 2022: r_p = 0,8414 fm.</li><li>Mengapa profil muatan proton berbentuk eksponensial (faktor bentuk dipol), bukan Fermi datar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_p = radius muatan RMS proton (fm); faktor bentuk dipol G_E(q) = (1 + q^2 / Λ^2)^-2 dengan Λ^2 = 0,71 GeV^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari faktor bentuk dipol: R_p = sqrt(12) / (Λ / ħc) = sqrt(12) × 0,1973 / sqrt(0,71).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi rumus dipol: R_p = 3,464 × 0,1973 / 0,8426 = 0,811 fm (mendekati orde aktual 0,8414 fm). Perubahan r_p^2 dari 0,877^2=0,769 menjadi 0,8414^2=0,708 menggeser koreksi radius proton dalam 12C sebesar -0,061 fm^2. Latihan: Hitung persentase perubahan R_rms proton dari estimasi Hofstadter 0,74 fm ke CODATA 2022.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perdebatan teoritis mendalam penyebab perbedaan eksperimen hamburan elektron PRad vs Mainz.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14E. Lanjut ke: Bab 15B (ketebalan kulit neutron Δr_np). Rujukan: Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai lama r_p = 0,88 fm untuk perhitungan koreksi radius atom ringan presisi tinggi masa kini.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan kulit neutron (neutron skin) Δr_np = R_n - R_p</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan selisih radius distribusi neutron terhadap proton pada inti berat kaya-neutron seperti 208Pb dan 48Ca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara Δr_np, R_n, R_p, dan rasio kerapatan permukaan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi Δr_np = R_n,rms - R_p,rms.</li><li>Mengapa kelebihan neutron (N > Z) cenderung mendorong sebagian neutron ke permukaan luar (tekanan simetri).</li><li>Pengukuran hamburan elektron pelanggaran paritas (PREX-2 pada 208Pb dan CREX pada 48Ca).</li><li>Nilai tipikal Δr_np pada 208Pb berkisar ~0,15–0,28 fm.</li><li>Kaitan krusial Δr_np dengan kekakuan persamaan keadaan bintang neutron.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δr_np = R_n - R_p (fm); R_n, R_p = radius RMS titik-neutron dan titik-proton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan definisi R_m^2 = (Z/A) R_p^2 + (N/A) R_n^2 untuk menghitung R_m bila R_p dan Δr_np diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 208Pb (Z=82, N=126), ambil R_p = 5,45 fm dan Δr_np = 0,20 fm → R_n = 5,65 fm. Maka R_m^2 = (82/208)(5,45)^2 + (126/208)(5,65)^2 = 11,71 + 19,34 = 31,05 fm^2 → R_m = 5,572 fm. Latihan: Hitung R_m untuk 48Ca (Z=20, N=28) jika R_p = 3,39 fm dan Δr_np = 0,12 fm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model density functional Skyrme/RMF secara rinci untuk memprediksi Δr_np.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15A. Lanjut ke: Bab 15C (inti halo neutron seperti 11Li dan 6He). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kulit neutron hanya ada pada isotop radioaktif eksotik; inti stabil 208Pb dan 48Ca pun memilikinya.</p>
  </details>
  <details>
  <summary><h3>C. Inti halo neutron: pelanggaran ekstrem hukum R = r_0 A^(1/3)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis inti sangat dekat dengan garis tetes neutron tempat 1–2 neutron membentuk awan besar berkerapatan sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius ekor gelombang eksponensial κ = sqrt(2 μ S_n) / ħ dan membandingkannya dengan R_inti.</p>
  <h4>Poin bahasan</h4><ul><li>Ciri utama inti halo: energi separasi sangat kecil (S_n atau S_2n < 1 MeV) dan R_m jauh di atas r_0 A^(1/3).</li><li>Contoh klasik: 11Be (halo 1n), 6He (halo 2n), dan 11Li (halo 2n).</li><li>Perbandingan 11Li (R_m ≈ 3,1 fm) dengan prediksi A^(1/3) untuk A=11 (~2,2 fm).</li><li>Pengertian mekanika kuantum: penerowongan fungsi gelombang keluar dari sumur potensial dangkal.</li><li>Mengapa inti halo biasanya membutuhkan momentum sudut rendah (l = 0 atau 1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>κ = sqrt(2 μ S_n) / ħ (fm^-1); panjang peluruhan ekor λ_tail = 1 / κ (fm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang peluruhan ekor: λ_tail = ħc / sqrt(2 μ c^2 S_n) ≈ 4,55 / sqrt(S_n [MeV]) fm (untuk μ ≈ m_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 11Be (S_n ≈ 0,50 MeV), panjang ekor halo λ_tail = 4,55 / √0,50 = 6,43 fm! Bandingkan dengan neutron normal (S_n = 8 MeV) yang memiliki λ_tail = 4,55 / √8 = 1,61 fm. Ekor 11Be menjulur empat kali lebih jauh. Latihan: Hitung λ_tail untuk neutron terikat lemah dengan S_n = 0,20 MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi pemecahan Coulomb (Coulomb breakup) inti halo secara kinematis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15B. Lanjut ke: Bab 15D (pergeseran ganjil-genap pada radius isotop). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran raksasa 11Li disebabkan oleh 11 nukleon yang meregang seragam; intinya tetap memiliki teras padat 9Li.</p>
  </details>
  <details>
  <summary><h3>D. Efek osilasi ganjil–genap (odd-even staggering) pada radius muatan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal gejala halus bahwa isotop N-ganjil sering memiliki radius muatan sedikit lebih kecil dibanding rata-rata tetangga N-genapnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator staggering ΔR^(3)(N) dari tiga isotop berurutan.</p>
  <h4>Poin bahasan</h4><ul><li>Pola zig-zag halus pada kurva R_ch vs N sepanjang rantai isotop panjang (mis. Ca, Sn, Pb).</li><li>Mengapa inti N-genap sedikit lebih besar akibat korelasi pasangan dan getaran permukaan.</li><li>Inversi staggering di wilayah isotop sangat eksotik tertentu (mis. Hg, Bi).</li><li>Orde besaran efek staggering (~0,005–0,02 fm).</li><li>Pentingnya resolusi laser sub-fm untuk memetakan anomali kecil ini.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔR^(3)(N) = R(N) - 0,5[R(N-1) + R(N+1)] (fm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ΔR^(3)(N) pada tiga isotop berurutan: nilai negatif pada N ganjil menunjukkan staggering normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan R_ch(N=20)=3,478 fm, R_ch(N=21)=3,486 fm, dan R_ch(N=22)=3,518 fm. Rata-rata tetangga genap = 3,498 fm → ΔR^(3)(21) = 3,486 - 3,498 = -0,012 fm (staggering normal). Latihan: Jelaskan mengapa penentuan staggering mensyaratkan galat δR < 0,003 fm.</p>
  <h4>Batas Cakupan</h4><p>Hanya membedah fenomena empiris grafik radius; tidak membahas kalkulasi kopling fonon-partikel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15C. Lanjut ke: Bab 15E (keterkaitan radius dan energi inti cermin). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan osilasi ganjil-genap sebagai kesalahan kalibrasi instrumen spektrometer.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan empat jenis radius nuklir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis yang memisahkan R_ch, R_p, R_m, dan R_eq agar tidak tertukar saat membaca literatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel konversi dan hirarki magnitudo keempat jenis radius untuk 208Pb dan 12C.</p>
  <h4>Poin bahasan</h4><ul><li>R_eq (radius bola tajam setara): selalu terbesar di antara radius muatan (√(5/3) R_ch).</li><li>R_ch (radius muatan RMS): terukur paling presisi lewat elektron dan muon.</li><li>R_p (radius titik-proton RMS): lebih kecil dari R_ch sebesar koreksi ukuran proton.</li><li>R_m (radius materi RMS): lebih besar dari R_p pada inti kaya-neutron akibat Δr_np > 0.</li><li>Prosedur audit cepat: pastikan dua nilai yang dibandingkan berjenis sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hirarki khas inti berat (208Pb): R_p < R_ch < R_m < R_eq.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek numerik pada 208Pb: R_p ≈ 5,45 fm < R_ch ≈ 5,50 fm < R_m ≈ 5,57 fm < R_eq ≈ 7,10 fm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan R_p dari suatu makalah teori (5,45 fm) dengan R_eq dari buku teks pengantar (7,10 fm) akan menghasilkan selisih palsu 1,65 fm! Selalu samakan definisi terlebih dahulu sebelum menghitung selisih atau galat. Latihan: Urutkan nilai R_p (2,34 fm), R_ch (2,47 fm), dan R_eq (3,19 fm) untuk 12C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas radius kuadrupol atau momen magnetik nuklir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15D. Lanjut ke: Bab 16A (parabola massa isobarik). Rujukan: Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95; Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka 'radius inti timbal = 5,5 fm' dan 'radius inti timbal = 7,1 fm' seolah-olah saling bertentangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sistematika Parabola Massa dan Kestabilan Isobarik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan sifat massa dan energi ikat pada irisan A konstan (isobar) untuk menjelaskan secara tuntas mengapa A ganjil hanya memiliki satu isobar stabil, sementara A genap dapat memiliki dua bahkan tiga isobar stabil.</p>
  <details>
  <summary><h3>A. Bentuk kuadratik massa M_A(Z) pada nomor massa A tetap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dengan A konstan, fungsi massa atom terhadap nomor atom Z membentuk satu parabola untuk A ganjil dan dua parabola terpisah untuk A genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan M_A(Z) dalam bentuk standar α_0 + β Z + γ Z^2 dan menentukan titik minimum Z_0.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan koefisien parabola langsung dari formula massa semiempiris (SEMF).</li><li>Suku linear β dan suku kuadratik positif γ = 2(a_C A^-1/3 + 4 a_A A^-1)/c^2 > 0.</li><li>Titik minimum kontinu Z_0 = -β / (2γ) yang menentukan isobar paling stabil.</li><li>Arah peluruhan β^- (Z < Z_0) dan β^+/ε (Z > Z_0) menuju dasar lembah.</li><li>Alasan nilai Z_0 biasanya berupa bilangan pecahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M_A(Z) = M_A(Z_0) + γ (Z - Z_0)^2 ∓ δ (dalam MeV/c^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan ∂M/∂Z|_A = 0 → Z_0 = [A/2 + (m_n - m_H)A / (8 a_A)] / [1 + (a_C / 4 a_A) A^(2/3)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk isobar A = 101 (ganjil), γ ≈ 0,80 MeV/c^2 dan Z_0 ≈ 44,3. Isobar terdekat adalah Z=44 (101Ru, stabil). 101Tc (Z=43) meluruh β^- ke 101Ru; 101Rh (Z=45) meluruh ε ke 101Ru. Latihan: Tentukan jarak energi ΔM = M(Z_0±2) - M(Z_0) bila γ = 0,80 MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan bentuk tiba-tiba (shape coexistence) yang mendistorsi parabola lokal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15E. Lanjut ke: Bab 16B (isobar A ganjil dan isobar stabil tunggal). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengira parabola massa selalu simetris terhadap Z = A/2; efek Coulomb menggeser Z_0 ke bawah A/2.</p>
  </details>
  <details>
  <summary><h3>B. Isobar A ganjil: satu parabola dan satu isobar stabil tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa setiap nilai A ganjil (kecuali celah A=5, 147, 151, dll.) hanya menghasilkan satu nuklida stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q_β antara isobar tetangga Z dan Z+1 pada satu kurva parabola kontinu.</p>
  <h4>Poin bahasan</h4><ul><li>Pada A ganjil, suku pasangan δ = 0 sehingga semua isobar terletak pada satu parabola tunggal.</li><li>Urutan energi turun monoton menuju bilangan bulat Z terdekat ke Z_0.</li><li>Konsekuensi: hanya satu isobar di dasar parabola yang tak dapat meluruh β^- maupun β^+/ε.</li><li>Hukum isobar Mattauch: dua isobar bersebelahan (selisih ΔZ=1) hampir tidak pernah keduanya stabil.</li><li>Pengecualian langka berumur sangat panjang akibat larangan spin besar (mis. 113Cd/113In, 87Rb/87Sr).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_β^-(Z → Z+1) = [M_A(Z) - M_A(Z+1)] c^2 = γ [2 Z_0 - 2 Z - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi Z_0 dan γ untuk menguji tanda Q_β^- dan Q_ε pada tiap pasangan isobar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada A = 99 (Z_0 ≈ 43,5), kedua isobar 99Mo (Z=42) dan 99Ru (Z=44) mengapit 99Tc (Z=43). Karena Z_0 sedikit lebih dekat ke 44, 99Tc meluruh β^- lambat ke 99Ru (Q_β^- ≈ 0,294 MeV). Latihan: Jika Z_0 = 35,2 pada suatu A ganjil, tentukan isobar mana yang stabil dan arah peluruhan Z=34 dan Z=36.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aturan seleksi spin/paritas peluruhan beta terlarang (forbidden transitions).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16A. Lanjut ke: Bab 16C (isobar A genap dan pemisahan dua parabola). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tidak pernah ada dua isobar bersebelahan yang keduanya diamati di alam; 113Cd–113In adalah contoh pengecualian berumur sangat panjang.</p>
  </details>
  <details>
  <summary><h3>C. Isobar A genap: pemisahan parabola genap–genap dan ganjil–ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa A genap membentuk dua parabola sejajar terpisah sejauh 2δ ≈ 24 A^(-1/2) MeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat energetik terjadinya dua atau bahkan tiga isobar genap–genap stabil pada A genap.</p>
  <h4>Poin bahasan</h4><ul><li>Parabola bawah berisi inti genap–genap (M - δ); parabola atas berisi inti ganjil–ganjil (M + δ).</li><li>Inti ganjil–ganjil berada di atas sehingga selalu memiliki tetangga genap–genap lebih rendah (dapat meluruh β^- atau ε).</li><li>Kemungkinan peluruhan ganda β-cabang (mis. 40K meluruh ke 40Ar dan 40Ca).</li><li>Mengapa dua isobar genap–genap (Z dan Z+2) keduanya stabil terhadap peluruhan β tunggal.</li><li>Kemungkinan sangat langka peluruhan beta ganda (double beta decay) untuk pasangan Z → Z+2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_split = 2 δ ≈ 2 a_P A^(-1/2) (dengan a_P ≈ 11–12 MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat dua isobar stabil: inti ganjil–ganjil Z+1 harus terletak lebih tinggi dari Z maupun Z+2 sehingga baik β^- maupun β^+/ε dari Z dan Z+2 dilarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada A = 40 (δ ≈ 1,9 MeV), 40Ar (Z=18, ee) dan 40Ca (Z=20, ee) sama-sama stabil karena diapit oleh 40K (Z=19, oo) yang lebih berat! 40K meluruh baik β^- ke 40Ca maupun ε/β^+ ke 40Ar. Latihan: Hitung pemisahan 2δ untuk isobar A = 100 menggunakan a_P = 12 MeV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas energetik β tunggal; mekanisme peluruhan β ganda tanpa neutrino tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16B. Lanjut ke: Bab 16D (pembacaan Q_β dari selisih massa atom). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa transisi β^- dari inti ee (Z) menuju oo (Z+1) harus mendaki celah pasangan +2δ.</p>
  </details>
  <details>
  <summary><h3>D. Energi Q pada tiga cabang peluruhan β: β^-, β^+, dan tangkapan elektron (ε)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah hitung ambang 1,022 MeV (2 m_e c^2) ketika memakai massa atom netral pada peluruhan β^+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q_β^-, Q_β^+, dan Q_ε dari data ekses massa Δ AME2020 untuk satu isobar uji.</p>
  <h4>Poin bahasan</h4><ul><li>Q_β^- = [M_A(Z) - M_A(Z+1)] c^2 = Δ(Z) - Δ(Z+1) (massa elektron saling meniadakan).</li><li>Q_ε = [M_A(Z) - M_A(Z-1)] c^2 = Δ(Z) - Δ(Z-1) (energi ikat elektron atom diabaikan pada skala MeV).</li><li>Q_β^+ = [M_A(Z) - M_A(Z-1) - 2 m_e] c^2 = Q_ε - 1,022 MeV.</li><li>Jendela energetik 0 < Q_ε < 1,022 MeV tempat hanya tangkapan elektron (ε) yang diizinkan.</li><li>Contoh nyata pada 7Be (Q_ε = 0,862 MeV < 1,022 MeV → murni ε).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>2 m_e c^2 = 1,021 998 MeV ≈ 1,022 MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan Q_ε = Δ(induk) - Δ(anak) terhadap 1,022 MeV untuk menentukan apakah emisi positron β^+ diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 22Na (Δ=-5,182 MeV) → 22Ne (Δ=-8,024 MeV): Q_ε = -5,182 - (-8,024) = +2,842 MeV. Karena > 1,022 MeV, β^+ diizinkan dengan Q_β^+ = 2,842 - 1,022 = +1,820 MeV (energi maksimum positron ke keadaan dasar). Latihan: Uji apakah 55Fe (Δ=-57,481 MeV) → 55Mn (Δ=-57,712 MeV) dapat memancarkan positron.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bentuk spektrum energi kontinu elektron atau fungsi Fermi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16C. Lanjut ke: Bab 16E (peta lengkap stabilitas isobarik Z vs N). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Memakai Q_β^+ = Δ(induk) - Δ(anak) tanpa mengurangkan 1,022 MeV.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan topologi lembah stabilitas pada bidang (N, Z)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pemahaman kurva Bethe (arah A) dan parabola massa (arah Z) menjadi gambaran permukaan 3D M(N,Z).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah peluruhan spontan sebuah nuklida jauh dari lembah stabilitas berdasarkan posisinya di bidang (N, Z).</p>
  <h4>Poin bahasan</h4><ul><li>Penampang sepanjang lembah (Z ≈ Z_0) menghasilkan kurva Bethe.</li><li>Penampang melintang tegak lurus lembah (A tetap) menghasilkan parabola massa.</li><li>Sisi kanan lembah (kaya neutron, N > Z_0): didominasi peluruhan β^-.</li><li>Sisi kiri lembah (kaya proton, Z > Z_0): didominasi peluruhan ε / β^+.</li><li>Ujung atas lembah (A > 208): didominasi peluruhan α dan fisi spontan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Permukaan 3D massa M(N,Z) dengan sumbu koordinat (N, Z).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi (N, Z) nuklida target terhadap garis Z_stab(A) ≈ A/[2 + 0,015 A^(2/3)] untuk memprediksi mode peluruhan β utamanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 131I (Z=53, A=131), Z_stab ≈ 131 / (2 + 0,015×25,8) = 54,9. Karena Z=53 < 54,9 (kelebihan neutron), 131I pasti meluruh β^- menuju 131Xe (Z=54). Latihan: Prediksi arah peluruhan β untuk 18F (Z=9, A=18) dan 14C (Z=6, A=14).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas akhir eksistensi akibat umur paruh sub-pikodetik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16D. Lanjut ke: Bab 17A (aplikasi makroskopis pada fusi dan energi bintang). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menentukan arah peluruhan β dari rasio N/Z = 1 padahal untuk inti berat lembah stabilitas berada di N/Z ≈ 1,5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efek Makroskopis–Energetik pada Fusi, Fisi, dan Nukleosintesis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan dampak langsung angka-angka dasar massa, radius, dan energi ikat pada fenomena energi skala makroskopis: reaksi fusi bintang, batas produksi unsur di supernova, dan efisiensi energi bahan bakar nuklir.</p>
  <details>
  <summary><h3>A. Pelepasan energi fusi ringan dan mengapa reaksi D–T unggul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Q-value empat reaksi fusi ringan utama langsung dari nilai B/A Bab 3 dan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan energi total Q, energi per nukleon, dan tinggi penghalang Coulomb antar-reaksi fusi.</p>
  <h4>Poin bahasan</h4><ul><li>Reaksi p–p: p + p → d + e^+ + ν_e (Q ≈ 0,42 MeV; sangat lambat karena gaya lemah).</li><li>Reaksi D–D: d + d → 3He + n (3,27 MeV) atau t + p (4,03 MeV).</li><li>Reaksi D–T: d + t → 4He + n (Q = 17,59 MeV; 3,52 MeV/nukleon!).</li><li>Reaksi D–3He: d + 3He → 4He + p (Q = 18,35 MeV; aneutronik namun penghalang Coulomb lebih tinggi).</li><li>Peran radius R = R_1 + R_2 dalam menentukan tinggi penghalang Coulomb V_C = Z_1 Z_2 e^2 / (4πε_0 R).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_fusi = ΣB_produk - ΣB_reaktan; V_C = 1,440 Z_1 Z_2 / (R_1 + R_2) MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Q dari B AME2020 dan taksir V_C dengan R_i ≈ 1,2 A_i^(1/3) fm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk D–T (Z_1=Z_2=1), R_1 + R_2 ≈ 1,2(2^(1/3) + 3^(1/3)) = 3,24 fm → V_C ≈ 1,440 / 3,24 = 0,44 MeV (lebih rendah dari D–3He yang Z_1 Z_2 = 2 → V_C ≈ 0,89 MeV). Energi yang dilepas D–T mencapai 17,59 MeV! Latihan: Hitung energi kinetik neutron 14,1 MeV dan α 3,5 MeV dari kekekalan momentum reaksi D–T.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan plasma tokamak atau kriteria Lawson nTτ.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16E. Lanjut ke: Bab 17B (batas fusi bintang di puncak besi–nikel). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaksi fusi D–T menghasilkan lebih banyak energi total dibanding fisi 235U; yang lebih besar adalah energi per satuan massa bahan bakar.</p>
  </details>
  <details>
  <summary><h3>B. Batas termodinamika pembakaran bintang pada puncak besi–nikel</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda kemiringan d(B/A)/dA di sekitar A ≈ 56–62 dengan akhir masa hidup bintang masif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q-value fusi hipotetis dua inti 56Fe atau 56Ni untuk membuktikan sifat endotermiknya.</p>
  <h4>Poin bahasan</h4><ul><li>Selama d(B/A)/dA > 0, setiap tahap fusi bintang (H → He → C → Ne → O → Si) melepaskan energi.</li><li>Ketika inti besi/nikel terbentuk, bahan bakar fusi tidak lagi dapat melepaskan panas.</li><li>Perhitungan Q(56Fe + 56Fe → 112Xe/112Sn) yang negatif besar (~-80 MeV).</li><li>Konsekuensi astrofisika: runtuhnya inti bintang masif dalam hitungan milidetik (supernova keruntuhan inti).</li><li>Asal-usul unsur lebih berat dari besi melalui tangkapan neutron (proses-s dan proses-r).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_fusi(Fe+Fe) = B(112) - 2 B(56Fe) < 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir dari kurva Bethe: Q ≈ 112 × [B/A(112) - B/A(56)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan B/A(56Fe) = 8,79 MeV dan B/A(112Cd) ≈ 8,54 MeV, penggabungan hipotetis dua inti A=56 menyerap energi Q ≈ 112 × (8,54 - 8,79) = -28 MeV (dan jauh lebih negatif menuju produk tak stabil). Latihan: Bandingkan B/A(28Si) ≈ 8,448 MeV dengan B/A(56Ni) ≈ 8,643 MeV untuk mengestimasi Q reaksi fusi 28Si + 28Si.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas energetik makroskopis; detail evolusi bintang dan neutrino tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17A. Lanjut ke: Bab 17C (skala energi fisi vs kimia vs gravitasi). Rujukan: Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan seluruh unsur hingga uranium dibentuk melalui fusi eksotermik biasa di inti bintang.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan rapat energi: reaksi kimia, fisi nuklir, dan fusi nuklir</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan besaran MeV/nukleon menjadi satuan praktis MJ/kg atau kWh/g untuk intuisi teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi Q-value per reaksi ke rapat energi spesifik dalam MJ/kg dan ton setara batu bara.</p>
  <h4>Poin bahasan</h4><ul><li>Pembakaran karbon C + O_2 → CO_2: ~4 eV per atom C (~33 MJ/kg).</li><li>Fisi 235U: ~200 MeV per atom (~0,85 MeV/nukleon ≈ 8,2 × 10^7 MJ/kg).</li><li>Fusi D–T: ~17,59 MeV per 5 nukleon (~3,52 MeV/nukleon ≈ 3,4 × 10^8 MJ/kg).</li><li>Pemusnahan materi–antimateri (batas teoritis maksimum): 931,5 MeV/nukleon (≈ 9 × 10^10 MJ/kg).</li><li>Rasio efisiensi konversi massa Δm/m untuk keempat proses tersebut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor konversi: 1 MeV/nukleon ≈ 9,6485 × 10^7 MJ/kg (karena N_A e / (1 g/mol) = F = 96 485 C/mol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat energi spesifik u_E [MJ/kg] = (Q [MeV] / A_total) × 9,6485 × 10^7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk fusi D–T (Q = 17,59 MeV, A_total = 5): Q/A = 3,518 MeV/nukleon → u_E = 3,518 × 9,6485×10^7 = 3,39 × 10^8 MJ/kg (sekitar 10 juta kali bensin/batu bara!). Fraksi massa yang berubah menjadi energi Δm/m = 3,518 / 931,49 = 0,38%. Latihan: Hitung u_E dan Δm/m untuk fisi 235U (200 MeV per 236 nukleon).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efisiensi termodinamika turbin pembangkit listrik (~33%).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17B. Lanjut ke: Bab 17D (dampak massa inti pada batas drip-line proses-r). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002.</p>
  <h4>Kesalahan umum</h4><p>Mencampur massa reaktan (mis. 1 kg uranium murni vs 1 kg campuran D–T) dengan energi per reaksi tanpa membagi jumlah nukleon.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas perhitungan nukleosintesis terhadap ketidakpastian massa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana ketidakpastian massa 100 keV pada inti kaya-neutron dapat mengubah prediksi kelimpahan unsur berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh δS_n = 100 keV terhadap rasio kesetimbangan tangkapan neutron (n,γ) ⇄ (γ,n).</p>
  <h4>Poin bahasan</h4><ul><li>Pada suhu tinggi proses-r (T ~ 1 GK), keseimbangan statistik bergantung eksponensial pada exp(S_n / k_B T).</li><li>Pada T = 1 GK, k_B T ≈ 86 keV sehingga ralat δS_n = 100 keV mengubah faktor Boltzmann sebesar e^1,16 ≈ 3,2×!</li><li>Alasan eksperimen Penning trap dan cincin simpan terus memburu presisi < 10 keV di dekat jalur proses-r.</li><li>Peran evaluasi global AME2020 sebagai input wajib simulasi astrofisika nuklir.</li><li>Kaitan langsung ketidakpastian massa dengan posisi puncak kelimpahan N=82 dan N=126.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>k_B T = 0,086 17 MeV · (T / 10^9 K) = energi termal khas bintang (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor sensitivitas exp(δS_n / k_B T) pada suhu proses-r T_9 = T / 10^9 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T = 1,0 GK (k_B T = 86,2 keV), selisih ketidakpastian ΔS_n = 86 keV menghasilkan ketidakpastian faktor e^1 = 2,72 dalam rasio kelimpahan isotop tetangga! Jika presisi massa diperbaiki ke δS_n = 10 keV, faktor berubah menjadi e^(0,116) = 1,12 (12%). Latihan: Hitung faktor sensitivitas jika T = 0,5 GK dan δS_n = 50 keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan jaringan reaksi nuklir diferensial penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17C. Lanjut ke: Bab 17E (peran radius muatan dalam metrologi atom dan fisika dasar). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap presisi massa orde MeV sudah memadai bagi simulasi sintesis unsur di supernova atau merger bintang neutron.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi radius inti dalam fisika atom presisi tinggi dan kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data radius muatan R_ch dari Bab 11–15 dengan spektroskopi atom dan pengujian QED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir kontribusi pergeseran energi akibat ukuran berhingga inti (finite nuclear size shift) pada keadaan 1s.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan aproksimasi pergeseran energi 1s: ΔE_FNS ≈ (2/3) (Zα)^4 m_e c^2 (R_ch / λ_C)^2 (untuk inti ringan).</li><li>Penggunaan data R_ch untuk memverifikasi prediksi elektrodinamika kuantum (QED) pada ion berat mirip-hidrogen.</li><li>Kaitan ukuran inti dengan penentuan konstanta Rydberg R_∞ dalam penyesuaian CODATA 2022.</li><li>Mengapa ketidakpastian R_p sempat membatasi akurasi R_∞ sebelum resolusi hidrogen muon.</li><li>Jembatan menuju sintesis akhir dan transisi ke model inti lanjutan di Bab 18.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_FNS = pergeseran energi ukuran berhingga inti; λ_C = ħ/(m_e c) ≈ 386,16 fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi proporsionalitas ΔE_FNS ∝ Z^4 <r^2> untuk membandingkan besarnya efek pada 1H vs U^91+.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atom hidrogen (Z=1, R_p = 0,8414 fm), efek ukuran berhingga proton menggeser frekuensi transisi 1S–2S sekitar ~1,0 MHz (sangat kecil secara relatif, namun terukur hingga presisi Hz!). Karena rasio (Z)^4 R_ch^2, pada ion uranium mirip-hidrogen (Z=92, R_ch=5,86 fm), efeknya melonjak ~3,5 × 10^9 kali lipat menjadi orde ~200 eV! Latihan: Bandingkan magnitudo relatif efek ukuran inti antara 4He^+ (Z=2, R_ch=1,68 fm) dan 1H.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi diagram Feynman QED dua-loop.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17D. Lanjut ke: Bab 18A (sintesis dan verifikasi numerik mandiri). Rujukan: Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi ukuran inti hanya relevan untuk eksperimen fisika nuklir dan tidak berpengaruh pada fisika atom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Numerik, Verifikasi Mandiri, dan Batas Cakupan Menuju Buku 42–43</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh rantai metode kuantitatif buku—dari massa atom, defek massa, kurva Bethe, puncak 62Ni, hingga radius R = r_0 A^(1/3) dan profil Hofstadter—serta menegaskan batas cakupan tegas agar tidak melampaui materi model shell di Buku 43.</p>
  <details>
  <summary><h3>A. Daftar periksa terpadu perhitungan massa, energi ikat, dan radius</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan satu alur kerja audit tujuh langkah yang dapat diterapkan langsung pada nuklida sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan seluruh rangkaian perhitungan untuk satu inti uji dari data mentah AME2020 dan Angeli–Marinova.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: Ambil Z, N, A, Δ (keV/MeV) beserta status terukur/ekstrapolasi (#) dari AME2020.</li><li>Langkah 2: Hitung defek massa Δm dan energi ikat total B = ZΔ(1H) + NΔ(n) - Δ.</li><li>Langkah 3: Hitung B/A dan bandingkan terhadap plateau ~8 MeV serta puncak 62Ni (8,7945 MeV).</li><li>Langkah 4: Hitung S_n, S_p, dan Q_α untuk menilai kestabilan terhadap emisi partikel.</li><li>Langkah 5–7: Hitung taksiran R = 1,2 A^(1/3), bandingkan dengan R_eq = √(5/3) R_ch, dan uji konsistensi E_C.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Checklist 7-langkah terintegrasi (energi, stabilitas, dan geometri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi satu nuklida secara penuh lalu cek kesesuaian silang antara Δm, B/A, E_C, dan R_eq.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (Uji Lengkap 120Sn: Z=50, N=70, Δ=-91,100 MeV, R_ch=4,652 fm): B = 50×7,28897 + 70×8,07132 + 91,100 = 1 020,54 MeV; B/A = 8,505 MeV/nukleon. Geometri: R_eq = √(5/3)×4,652 = 6,006 fm; r_0,eq = 6,006/120^(1/3) = 1,218 fm. Energi Coulomb bola: E_C = 0,711×50×49/120^(1/3) = 353,3 MeV. Semua parameter konsisten sempurna! Latihan: Lakukan uji 7-langkah serupa untuk 90Zr (Z=40, N=50, Δ=-88,773 MeV, R_ch=4,269 fm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan perhitungan spektrum eksitasi atau spin-paritas keadaan dasar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17E. Lanjut ke: Bab 18B (validasi numerik perbandingan 56Fe vs 62Ni vs 208Pb). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Melewati pemeriksaan tanda Δ atau mencampur R_ch dengan R_eq pada langkah evaluasi silang.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus komparatif tiga inti jangkar: 4He, 62Ni, dan 208Pb</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tiga rezim utama kurva Bethe dalam satu perbandingan simetris yang menonjolkan kontras energi dan ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan B/A, rasio N/Z, fraksi permukaan A^(-1/3), E_C/A, dan ρ_0 lintas ketiga jangkar tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>4He (ringan, ekstrem klaster): B/A = 7,074 MeV, N/Z = 1,00, R_ch = 1,676 fm, densitas pusat anomali.</li><li>62Ni (puncak stabilitas): B/A = 8,795 MeV, N/Z = 1,21, R_ch = 3,842 fm, keseimbangan permukaan vs Coulomb optimal.</li><li>208Pb (berat stabil terakhir): B/A = 7,868 MeV, N/Z = 1,54, R_ch = 5,501 fm, dominasi tolakan Coulomb.</li><li>Ringkasan mengapa 62Ni unggul di atas 56Fe (+4,2 keV/nukleon) meski M_A/A(56Fe) lebih rendah.</li><li>Pemetaan visual ketiga jangkar terhadap profil ρ(r) 2pF.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter komparatif: A, Z, N/Z, B/A (MeV), R_ch (fm), R_eq (fm), E_C/A (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun perbandingan kolom sejajar ketiga inti dan verifikasi tren monoton N/Z naik dan R_eq ∝ A^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 4He → 62Ni → 208Pb, rasio N/Z naik 1,00 → 1,21 → 1,54; R_ch naik 1,676 → 3,842 → 5,501 fm; E_C/A naik ~0,22 → ~2,26 → ~3,88 MeV/nukleon. Sementara itu B/A naik lalu turun: 7,074 → 8,795 → 7,868 MeV/nukleon. Latihan: Tempatkan 12C dan 238U di dalam tabel komparatif yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan hanya meninjau keadaan dasar; tidak meninjau deformasi tingkat eksitasi kolektif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18A. Lanjut ke: Bab 18C (soal sintesis lintas bab). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Membuat perbandingan hanya berdasarkan B total alih-alih besaran intensif B/A dan E_C/A.</p>
  </details>
  <details>
  <summary><h3>C. Bank soal sintesis terhitung lintas massa, kurva Bethe, dan radius</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menggabungkan konsep dari Bab 1–17 dalam tiga skenario analitik terintegrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal bertingkat tanpa melompati konversi satuan, konvensi tanda, maupun pengecekan ketidakpastian.</p>
  <h4>Poin bahasan</h4><ul><li>Soal Tipe 1 (Energi): menentukan Q reaksi α dan Q_β^+ dari data ekses massa mentah AME2020.</li><li>Soal Tipe 2 (Geometri): mengekstrak c, a, t, dan R_rms dari data hamburan elektron Hofstadter.</li><li>Soal Tipe 3 (Sintesis): menguji konsistensi antara energi Coulomb inti cermin dan nilai R_eq.</li><li>Kriteria rubrik kebenaran angka penting dan verifikasi kewajaran fisik.</li><li>Petunjuk penggunaan tabel rujukan AME2020 dan CODATA 2022 saat mengerjakan soal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kumpulan metrik evaluasi: Δ, B, B/A, S_n, Q, R_rms, R_eq, t, ρ_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan setiap soal melalui 4 langkah: (1) identifikasi besaran diketahui; (2) pilih rumus baku; (3) substitusi dengan satuan SI/nuklir konsisten; (4) verifikasi kewajaran orde besaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu inti bermassa A=64 memiliki c=4,24 fm dan a=0,54 fm. (a) Ketebalan kulit t = 4,394×0,54 = 2,37 fm. (b) Radius ekuivalen bola tajam R_eq ≈ 1,20×64^(1/3) = 4,80 fm. (c) Volume efektif V = (4/3)π(4,80)^3 = 463 fm^3. (d) Kerapatan rata-rata ρ = 64/463 = 0,138 nukleon/fm^3. Latihan: Ulangi perhitungan (a)–(d) untuk inti bermassa A = 125 dengan c = 5,50 fm dan a = 0,55 fm.</p>
  <h4>Batas Cakupan</h4><p>Soal difokuskan pada besaran makroskopis sifat inti; soal model shell dan bilangan ajaib berada di Buku 43.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18B. Lanjut ke: Bab 18D (bibliografi beranotasi sumber primer). Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka tanpa menuliskan konversi 1 u = 931,494 MeV/c^2 dan ħc = 197,327 MeV·fm.</p>
  </details>
  <details>
  <summary><h3>D. Bibliografi beranotasi tujuh sumber primer terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh rujukan utama yang menopang angka, definisi, dan metode dalam Buku 41.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan setiap sumber primer ke bab-bab yang secara eksplisit menggunakannya.</p>
  <h4>Poin bahasan</h4><ul><li>AME2020 Bagian I (Huang dkk., 2021): metode evaluasi dan prosedur kuadrat terkecil (Bab 1, 4, 5, 17).</li><li>AME2020 Bagian II (Wang dkk., 2021): tabel massa, ekses massa, Q-value, dan S_n (Bab 1–3, 5–11, 16–18).</li><li>CODATA 2022 (Mohr dkk., 2025): konstanta dasar, faktor u→MeV, massa proton/neutron/elektron, r_p (Bab 1, 2, 14, 15, 17).</li><li>Hofstadter (1956 & Nobel Lecture 1961): hamburan elektron elastis dan profil 2pF (Bab 10–13, 15, 18).</li><li>Fewell (1995) dan Angeli & Marinova (2013): puncak 62Ni vs 56Fe dan kompilasi global radius muatan (Bab 7, 9, 11, 13–15, 18).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar 7 sumber primer terbuka dan jurnal telaah sejawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap tautan rujukan dan pastikan DOI, tahun, volume, dan nomor halaman sesuai naskah primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: Saat pembaca ingin memverifikasi klaim '62Ni lebih terikat ~4 keV/nukleon daripada 56Fe', rujukan utama yang harus dibuka ialah Fewell (1995, hlm. 653–658) dan verifikasi angka mutakhir pada AME2020 Bagian II. Latihan: Cocokkan nilai Δ(56Fe) dan Δ(62Ni) di Bab 9A dengan berkas PDF AME2020 Bagian II.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan sumber sekunder populer atau ensiklopedia daring tanpa telaah sejawat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18C. Lanjut ke: Bab 18E (batas cakupan tegas menuju Buku 42 dan 43). Rujukan: Huang, W. J., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-a.pdf">The AME 2020 atomic mass evaluation (I)</a>, Chin. Phys. C 45(3), 030002; Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Mohr, P. J., dkk. (2025), <a href="https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf">CODATA recommended values of the fundamental physical constants: 2022</a>, Rev. Mod. Phys. 97, 025002; Hofstadter, R. (1956), <a href="https://profchristophberger.com/wp-content/uploads/2015/02/hof56.pdf">Electron Scattering and Nuclear Structure</a>, Rev. Mod. Phys. 28, 214; Hofstadter, R. (1961), <a href="https://www.nobelprize.org/uploads/2018/06/hofstadter-lecture.pdf">Nobel Lecture: The Electron-Scattering Method</a>; Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan referensi generik tanpa menyebutkan nomor halaman, tahun terbit, atau peran spesifik sumber bagi bab tertentu.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan tegas dan jembatan menuju Buku 42 serta Buku 43</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kebersihan arsitektur seri Fisika Nuklir dan Partikel dengan menegaskan materi apa yang sengaja dikeluarkan dari Buku 41.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pertanyaan lanjutan yang muncul dari sifat makroskopis menuju model mikroskopis pada buku berikutnya.</p>
  <h4>Poin bahasan</h4><ul><li>Materi yang TUNTAS di Buku 41: defek massa, B dan B/A, kurva Bethe, puncak besi–nikel (62Ni), R = r_0 A^(1/3), dan profil muatan 2pF.</li><li>Yang sengaja TIDAK dibahas: penurunan mendalam parameter variasi model tetes cairan dan deformasi kolektif (jembatan ke Buku 42).</li><li>Yang sengaja TIDAK dibahas: model shell inti, potensial osilator harmonik + kopling spin-orbit, dan asal bilangan ajaib 2, 8, 20, 28, 50, 82, 126 (dibahas penuh di Buku 43!).</li><li>Yang juga tidak dibahas: teori penerowongan peluruhan α Gamow (Buku 33) dan instrumentasi detektor partikel.</li><li>Peta jalan baca lanjutan bagi mahasiswa dan penulis naskah ebook.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta batas cakupan seri: Buku 41 (sifat statis terukur) → Buku 42 (model tetes cairan/kolektif) → Buku 43 (model shell).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji batas cakupan: setiap pertanyaan 'berapa nilai/pola?' masuk Buku 41; pertanyaan 'mengapa bilangan 8, 20, 28, 50, 82, 126 melonjak stabil?' diarahkan ke Buku 43.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Buku 41 kita mendokumentasikan fakta empiris bahwa B/A 4He (7,074 MeV) melonjak tajam dan S_n(208Pb) jatuh setelah N=126. Namun penjelasan kuantum mengenai pemisahan subkulit j = l ± 1/2 akibat kopling spin-orbit sepenuhnya diserahkan ke Buku 43. Latihan: Klasifikasikan 3 topik berikut ke Buku 41 atau Buku 43: (i) kurva ketebalan kulit t = 2,35 fm; (ii) penentuan spin keadaan dasar 17O; (iii) perbandingan M_A/A antara 56Fe dan 62Ni.</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 41 tanpa melanggar batas cakupan resmi yang tertera pada tajuk dokumen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18D. Lanjut ke: Buku 42 / Buku 43 (Model Shell Inti) dalam cabang Fisika Nuklir dan Partikel. Rujukan: Wang, M., dkk. (2021), <a href="https://www-nds.iaea.org/amdc/ame2020/AME2020-b.pdf">The AME 2020 atomic mass evaluation (II)</a>, Chin. Phys. C 45(3), 030003; Fewell, M. P. (1995), <a href="https://www.physics.smu.edu/scalise/quarknet2008/FewellAJP000653.pdf">The atomic nuclide with the highest mean binding energy</a>, Am. J. Phys. 63(7), 653–658; Angeli, I. &amp; Marinova, K. P. (2013), <a href="http://adsabs.harvard.edu/abs/2013ADNDT..99...69A">Table of experimental nuclear ground state charge radii: An update</a>, ADNDT 99(1), 69–95.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bab panjang tentang kopling spin-orbit Mayer–Jensen dan diagram tingkat energi shell di dalam Buku 41.</p>
  </details>
</details>
