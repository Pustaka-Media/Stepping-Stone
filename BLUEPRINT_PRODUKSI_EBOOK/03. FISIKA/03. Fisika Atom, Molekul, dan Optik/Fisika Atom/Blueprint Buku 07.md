<h1>Atom dalam Medan: Efek Zeeman dan Efek Stark</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Zeeman normal dan anomali; efek Paschen-Back; efek Stark linier dan kuadratik; aturan seleksi untuk transisi dipol listrik dan magnet. TIDAK membahas interferometri laser (dibahas di Laser dan Optika Kuantum).</p>

<details>
<summary><h2>Bab 1: Atom Bebas Medan sebagai Keadaan Referensi dan Teori Gangguan</h2></summary>
<p><strong>Catatan:</strong> Menetapkan Hamiltonian atom tak terganggu beserta kerangka teori gangguan bebas-waktu tak terdegenerasi dan terdegenerasi sebelum menerapkan medan magnet atau listrik.</p>
  <details>
  <summary><h3>A. Hamiltonian Atom Tak Terganggu dan Hierarki Energi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun acuan energi atomik dari interaksi Coulomb pusat hingga struktur halus dan hiperhalus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan besar energi interaksi medan luar relatif terhadap skala energi internal atom.</p>
  <h4>Poin bahasan</h4><p>Hamiltonian atom bebas medan tersusun sebagai H₀ = H_C + H_{ee} + H_{SO} + H_{HF}. Pengaruh medan luar H' hanya dianggap gangguan lemah apabila |H'| jauh lebih kecil daripada pemisahan antar-tingkat yang bersangkutan (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala internal: H_C (eV–keV), H_{SO} (meV–eV), H_{HF} (μeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi magnetik μ_B B (57,88 μeV/T) dan energi listrik e a₀ E (0,529 meV per 10⁷ V/m) terhadap ΔE_{SO} dan ΔE_{HF} atom target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam medan B = 1 T, μ_B B = 57,9 μeV — jauh lebih kecil dari struktur halus Na 3p (2.130 μeV) sehingga berada di rezim Zeeman lemah, tetapi lebih besar dari struktur hiperhalus 3s Na (7,3 μeV) sehingga hiperhalus memasuki rezim Paschen–Back! Latihan: Hitung medan B di mana μ_B B tepat sama dengan ΔE_{SO} atom litium 2p (42 μeV).</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap teori Konfigurasi Elektron Z=1..36 berada pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu tunggal apakah sistem masuk rezim medan lemah, menengah, atau kuat.</p>
  <h4>Kesalahan umum</h4><p>Menyebut medan 1 tesla selalu 'medan lemah' untuk semua atom dan semua struktur energi tanpa memeriksa skala ΔE_{SO} dan ΔE_{HF}.</p>
  </details>
  <details>
  <summary><h3>B. Teori Gangguan Bebas-Waktu Orde Pertama dan Kedua</h3></summary>
  <p><strong>Catatan:</strong> Meninjau rumus pergeseran energiorde pertama (efek linier) dan orde kedua (efek kuadratik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus gangguan orde pertama dan kedua untuk membedakan efek Zeeman/Stark linier dari kuadratik.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan tak terdegenerasi |n⟩, koreksi energi adalah E_n^{(1)} = ⟨n|H'|n⟩ dan E_n^{(2)} = Σ_{k≠n} |⟨k|H'|n⟩|² / (E_n^{(0)} − E_k^{(0)}). Bila ⟨n|H'|n⟩ lenyap oleh paritas (seperti pada efek Stark atom non-hidrogen), suku dominan pertama adalah orde kedua kuadratik (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen matriks gangguan H'_{kn} = ⟨k|H'|n⟩, celah energi E_n − E_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa paritas operator gangguan H' terlebih dahulu: operator genap (μ·B) menghasilkan elemen diagonal tak nol; operator ganjil (d·E) menuntut keadaan berparitas berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena atom keadaan dasar non-hidrogenik memiliki paritas pasti, ⟨n|−d·E|n⟩ = 0 sehingga pergeseran Stark selalu berawal di orde kuadratik ΔE ∝ E². Latihan: Jelaskan mengapa keadaan dasar hidrogen 1s juga mengalami Stark kuadratik sementara kulit n=2 mengalami Stark linier.</p>
  <h4>Batas Cakupan</h4><p>Teori gangguan bergantung waktu untuk eksitasi laser pulsa tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan mekanisme matematis efek Zeeman (orde 1) dan efek Stark (orde 1 pada H n≥2, orde 2 pada atom umum).</p>
  <h4>Kesalahan umum</h4><p>Menghitung gangguan orde kedua sebelum memeriksa apakah elemen matriks orde pertama atau degenerasi sudah muncul.</p>
  </details>
  <details>
  <summary><h3>C. Teori Gangguan Terdegenerasi dan Diagonalisasi Sekuler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur membentuk matriks subruang terdegenerasi saat beberapa keadaan M_J atau l memiliki energi sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan sekuler det|H' − E^{(1)} I| = 0 untuk subruang berdimensi 2×2 dan 4×4.</p>
  <h4>Poin bahasan</h4><p>Dalam ruang terdegenerasi berdimensi g, eigen energi orde pertama ditentukan dengan mendiagonalisasi submatriks H'_{ij} = ⟨i|H'|j⟩. Keadaan eigen baru berupa kombinasi linier 'keadaan baik' yang mengdiagonalisasi gangguan (Foot, 2005, Bab 5 &amp; 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan karakteristik det(H' − λI) = 0, basis baru (good eigenstates).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun matriks elemen H'_{ij} dalam basis awal, temukan akar polinomial karakteristik, lalu hitung vektor eigen ternormalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada subkulit n=2 hidrogen (2s, 2p_0, 2p_{+1}, 2p_{−1}), operator Stark −eEz hanya mengkopel |2s⟩ dengan |2p_0⟩ sehingga matriks 4×4 tereduksi menjadi blok 2×2 yang mudah didiagonalisasi! Latihan: Tunjukkan bahwa kedua keadaan |2p_{±1}⟩ tetap tak tergeser pada orde pertama.</p>
  <h4>Batas Cakupan</h4><p>Metode perturbasi degenerasi orde kedua (Löwdin partitioning) berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat aljabar wajib untuk efek Stark linier hidrogen dan efek Zeeman medan menengah.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus orde kedua non-degenerat secara langsung pada subruang yang memiliki selisih penyebut E_n − E_k = 0.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Rotasi, Inversi Paritas, dan Kekekalan Bilangan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji bagaimana medan luar menurunkan simetri sferis SO(3) menjadi simetri silindris SO(2) di sekitar sumbu medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi bilangan kuantum mana yang rusak dan mana yang tetap eksak di dalam medan B dan E.</p>
  <h4>Poin bahasan</h4><p>Medan magnet seragam B = Bẑ mempertahankan simetri rotasi terhadap sumbu z dan simetri inversi paritas (karena B vektor aksial) sehingga M_J dan paritas tetap kekal. Medan listrik seragam E = Eẑ mempertahankan simetri rotasi sumbu z (M_J kekal) tetapi *merusak* simetri paritas (karena E vektor polar) (Foot, 2005, Bab 5 &amp; 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor aksial B (genap inversi), vektor polar E (ganjil inversi), sisa simetri sumbu z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi komutasi [H', J_z] = 0 dan uji inversi r → −r untuk memetakan bilangan kuantum baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam medan E kuat, keadaan |2s⟩ dan |2p_0⟩ bercampur menjadi keadaan paritas campuran, tetapi M_L = 0 tetap eksak. Latihan: Mengapa energi atom dalam medan listrik tidak bergantung pada tanda M_J (degenerasi ±M_J bertahan)?</p>
  <h4>Batas Cakupan</h4><p>Simetri medan silang (crossed E and B fields) hanya dibahas secara singkat di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara mendalam perbedaan struktur pembelahan Zeeman (membedakan +M_J dan −M_J) dari Stark (menyamakan +M_J dan −M_J).</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan listrik dan medan magnet memiliki sifat paritas yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Satuan, Konstanta Fundamental, dan Konversi Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan nilai konstanta magneton Bohr, polarisabilitas atomik, serta faktor konversi SI–spektroskopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi pergeseran energi antar satuan J, eV, cm⁻¹, dan GHz tanpa galat faktor.</p>
  <h4>Poin bahasan</h4><p>Magneton Bohr μ_B = eℏ/(2m_e) = 9,27401×10⁻²⁴ J/T = 5,78838×10⁻⁵ eV/T = 13,9962 GHz/T = 0,46686 cm⁻¹/T. Untuk medan listrik, 1 V/cm = 100 V/m; dipole atom e a₀ = 8,47836×10⁻³⁰ C·m (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>μ_B/h = 13,996 GHz/T, μ_B/hc = 0,4669 cm⁻¹/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satuan konversi μ_B yang cocok dengan data spektrum (GHz/T untuk laser/hiperhalus, cm⁻¹/T untuk spektrometer optik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pergeseran Zeeman normal pada B = 2,0 T adalah Δν_L = μ_B B / h = 27,99 GHz (≈ 0,934 cm⁻¹). Latihan: Hitung selisih panjang gelombang Δλ untuk garis λ = 500 nm jika Δν̃ = 0,467 cm⁻¹ (B = 1 T).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konversi ke satuan cgs/Gaussian kecuali bila dirujuk di literatur klasik.</p>
  <h4>Keterkaitan</h4><p>Menjaga presisi numerik seluruh contoh perhitungan Zeeman, Paschen–Back, dan Stark.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara μ_B/h (14,0 GHz/T) dan μ_B/ℏ (87,9 Grad·s⁻¹/T) dalam menghitung frekuensi garis spektrum.</p>
  </details>
  <details>
  <summary><h3>F. Uji Cepat Batas Validitas Rezim Medan pada Lima Atom Standar</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan nilai medan kritis B_c struktur halus dan B_{HF} hiperhalus lima atom populer laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pendekatan perhitungan yang tepat hanya dengan melihat tabel parameter lima atom acuan.</p>
  <h4>Poin bahasan</h4><p>Nilai B_c struktur halus: Li 2p (0,73 T), Na 3p (37 T), K 4p (124 T), Rb 5p (510 T), Hg 6s6p ³P° (lebih dari 1.000 T). Nilai B_{HF} hiperhalus: H 1s (0,051 T), ²³Na 3s (0,063 T), ⁸⁷Rb 5s (0,244 T), ¹³³Cs 6s (0,328 T) (NIST ASD, 2024; Foot, 2005, Bab 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan B_c dan B_{HF} 5 atom standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan medan kerja magnet laboratorium (misal 1 T) terhadap kedua kolom tabel untuk menentukan rezim hiperhalus dan rezim struktur halus secara simultan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada B = 1,0 T, atom ⁸⁷Rb berada di rezim *Paschen–Back hiperhalus* (1 T lebih besar dari 0,244 T) namun masih jauh di rezim *Zeeman lemah struktur halus* (1 T jauh lebih kecil dari 510 T)! Latihan: Tentukan rezim kerja ganda untuk atom litium 2p pada medan B = 5,0 T.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi konfigurasi keadaan dasar dan tingkat eksitasi terendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi lembar rujukan cepat sepanjang pembahasan Bab 2–17.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan status 'medan kuat' antara struktur hiperhalus dan struktur halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Momen Magnetik Atom dan Efek Zeeman Normal</h2></summary>
<p><strong>Catatan:</strong> Mengkaji interaksi atom berspin nol (S = 0) dengan medan magnet seragam yang menghasilkan triplet Lorentz klasik.</p>
  <details>
  <summary><h3>A. Momen Magnetik Orbital dan Spin Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rasio giromagnetik berbeda antara momentum sudut orbital (g_L = 1) dan spin (g_S ≈ 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan operator momen magnetik total atomik μ = −μ_B (L + g_S S)/ℏ.</p>
  <h4>Poin bahasan</h4><p>Momen magnetik orbital adalah μ_L = −(μ_B/ℏ) L (g_L = 1), sedangkan momen magnetik spin dari persamaan Dirac adalah μ_S = −g_S (μ_B/ℏ) S dengan g_S ≈ 2,002319 (sering didekati g_S = 2) (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Hamiltonian Zeeman: H_Z = −μ·B = (μ_B / ℏ)(L_z + 2 S_z) B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih tanda negatif akibat muatan negatif elektron (−e) sehingga μ berlawanan arah dengan momentum sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi magnetik minimum elektron bebas terjadi ketika spin S anti-sejajar medan B (m_s = −1/2). Latihan: Hitung koreksi anomali relatif antara g_S Dirac (2) dan nilai QED presisi (2,002319).</p>
  <h4>Batas Cakupan</h4><p>Koreksi QED Schwinger α/(2π) dibahas hanya sebagai referensi presisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber utama munculnya efek Zeeman anomali ketika S ≠ 0.</p>
  <h4>Kesalahan umum</h4><p>Menulis g_S = 1 atau lupa bahwa μ_S memiliki faktor 2 relatif terhadap μ_L.</p>
  </details>
  <details>
  <summary><h3>B. Syarat dan Mekanisme Efek Zeeman Normal (S = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembelahan seragam seluruh term singlet (¹S, ¹P, ¹D, ...) dalam medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran energi dan jarak sublevel Zeeman normal untuk transisi singlet–singlet.</p>
  <h4>Poin bahasan</h4><p>Pada atom dengan spin total S = 0 (seperti transisi singlet Cd 643,8 nm ¹D_2 → ¹P°_1 atau Hg 579,1 nm ¹D_2 → ¹P°_1), operator Zeeman tereduksi menjadi H_Z = μ_B B M_L. Semua tingkat memiliki jarak pemisahan identik ΔE = μ_B B (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran energi Zeeman normal: ΔE_Z = μ_B B M_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan pergeseran tingkat atas dan tingkat bawah untuk mendapatkan ΔE_foton = ΔE₀ + μ_B B (M'_L − M_L) = ΔE₀ + μ_B B ΔM_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada transisi ¹D_2 → ¹P°_1 kadmium (643,8 nm) dalam B = 1,5 T, semua transisi ΔM_L = +1 bertumpuk menjadi satu garis, ΔM_L = 0 satu garis, dan ΔM_L = −1 satu garis, dengan pemisahan antar-komponen Δν = 21,0 GHz! Latihan: Hitung pemisahan panjang gelombang Δλ untuk garis 643,8 nm dalam medan 1,5 T.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek diamagnetik kuadratik pada atom Rydberg n besar (dibahas pada Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan historis antara teori elektron klasik Lorentz dan mekanika kuantum.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan jumlah garis spektrum Zeeman normal selalu lebih dari tiga untuk tingkat dengan L besar (padahal jaraknya identik sehingga hanya tampak 3 frekuensi berbeda!).</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi Tiga Komponen Triplet Lorentz (π, σ⁺, σ⁻)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan seleksi ΔM_L = 0, ±1 dengan polarisasi cahaya teramati dari sudut pandang longitudinal dan transversal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi pola polarisasi linier dan sirkular ketika mengamati sejajar maupun tegak lurus medan B.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan pengamatan transversal (tegak lurus B): komponen π (ΔM_L = 0) terpolarisasi linier sejajar B; komponen σ⁺/σ⁻ (ΔM_L = ±1) terpolarisasi linier tegak lurus B. Berdasarkan pengamatan longitudinal (sejajar B): komponen π hilang sama sekali (zero intensity) dan kedua komponen σ⁺/σ⁻ terpolarisasi sirkular berlawanan (Bransden &amp; Joachain, 2003, Bab 4 &amp; 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen π (ΔM = 0), komponen σ± (ΔM = ±1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan orientasi vektor osilasi dipol listrik (sejajar z untuk π, berputar di bidang xy untuk σ±) untuk memprediksi polarisasi pada detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gelombang elektromagnetik bersifat transversal sehingga dipol berosilasi sepanjang B (komponen π) tidak memancarkan energi ke arah pengamatan sejajar B. Latihan: Tentukan jenis polarisasi yang diamati pada detektor dengan sudut pandang 0° dan 90° terhadap sumbu B.</p>
  <h4>Batas Cakupan</h4><p>Efek Faraday dan rotasi magneto-optik medium padat berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik pengukuran langsung arah medan magnet pada bintik matahari (magnetografi surya).</p>
  <h4>Kesalahan umum</h4><p>Mengira ketiga garis triplet Lorentz dapat dilihat semua ketika spektrometer mengarah tepat sejajar medan magnet B.</p>
  </details>
  <details>
  <summary><h3>D. Model Klasik Lorentz dan Pengukuran Rasio e/m</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan matematis frekuensi Larmor klasik terhadap pergeseran Zeeman kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rasio e/m elektron dari selisih frekuensi triplet Lorentz terukur.</p>
  <h4>Poin bahasan</h4><p>Dalam model osilator Lorentz, medan magnet B memecah frekuensi osilasi ω₀ menjadi ω₀ dan ω₀ ± ω_L, di mana frekuensi Larmor ω_L = eB / (2m_e) tepat sama dengan Δω_Z = μ_B B / ℏ (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Larmor ω_L = eB / (2m_e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e/m = 4π c Δν̃ / B dari data selisih bilangan gelombang triplet Lorentz terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pada B = 1,2 T terukur selisih Δν̃ = 0,560 cm⁻¹, maka e/m = 4π(3×10¹⁰)(0,560) / 1,2 ≈ 1,76×10¹¹ C/kg (cocok dengan nilai baku 1,7588×10¹¹ C/kg!). Latihan: Hitung pemisahan frekuensi (GHz) triplet Lorentz dalam medan magnet laboratorium 0,8 T.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid bagi transisi S = 0; gagal menjelaskan pola lebih dari 3 garis pada atom alkali.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa penemuan Zeeman tahun 1896 menjadi bukti awal partikel bermuatan negatif di dalam atom.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 pada ω_L = eB/(2m_e) sehingga menghasilkan e/m dua kali lipat terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Spektroskopi Nyata: Garis Merah Kadmium 643,8 nm dan Kuning Merkuri 579,1 nm</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur eksperimen interferometer Fabry–Pérot untuk mengamati triplet Lorentz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung syarat minimum daya pisah spektrometer agar ketiga komponen Zeeman terpisah jelas.</p>
  <h4>Poin bahasan</h4><p>Pada garis 643,8 nm Cd I (¹D_2 → ¹P°_1) di medan B = 1,0 T, selisih Δλ adalah 0,0193 nm (Δν = 14,0 GHz). Oleh sebab itu diperlukan kisi resolusi sangat tinggi atau etalon Fabry–Pérot dengan Free Spectral Range (FSR) lebih besar dari 28 GHz (NIST ASD, 2024; Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pisah minimum R = λ / Δλ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R = λ / Δλ untuk garis Cd 643,8 nm dan Hg 579,1 nm pada medan magnet B = 1,0 T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 643,8 nm di B = 1,0 T, R_min = 643,8 / 0,0193 ≈ 33.400. Latihan: Berapa nilai medan magnet B minimum agar garis 579,1 nm Hg terpisah sejauh 0,02 nm?</p>
  <h4>Batas Cakupan</h4><p>Rincian desain optik dan pelapisan cermin etalon Fabry–Pérot dibahas di cabang Optika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Zeeman normal dengan praktikum fisika modern standar universitas.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengamati efek Zeeman pada B = 1 T menggunakan spektrometer prisma pendidikan berdaya pisah R ~ 1.000.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Efek Zeeman Anomali dan Faktor-g Landé</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pembelahan tidak seragam pada atom berspin tak nol (S ≠ 0) dalam rezim medan magnet lemah.</p>
  <details>
  <summary><h3>A. Proyeksi Operator Momen Magnetik ke Momentum Sudut Total J</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor-g Landé menggunakan teorema proyeksi Wigner–Eckart dalam basis |L, S, J, M_J⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara matematis rumus faktor-g Landé g_J untuk sembarang term ²ˢ⁺¹L_J.</p>
  <h4>Poin bahasan</h4><p>Dalam medan lemah (μ_B B jauh lebih kecil dari ΔE_{SO}), L dan S memprosesi cepat di sekitar J sehingga hanya komponen sejajar J yang bertahan: g_J = 1 + [J(J+1) + S(S+1) − L(L+1)] / [2J(J+1)] (untuk g_S = 2) (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor-g Landé g_J, pergeseran energi ΔE_Z = g_J μ_B B M_J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai (L, S, J) ke dalam rumus g_J dan periksa dua batas: S=0 → g_J = 1; L=0 → g_J = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tingkat 3s ²S_{1/2} (Na), g_J = 2; untuk 3p ²P°_{1/2}, g_J = 2/3; untuk 3p ²P°_{3/2}, g_J = 4/3. Latihan: Hitung g_J untuk ketiga sublevel term ³P_{0,1,2} (catatan: J=0 tidak memiliki proyeksi M_J).</p>
  <h4>Batas Cakupan</h4><p>Koreksi g_S = 2,002319 hanya diperlukan untuk pengukuran presisi resonansi magnetik (ESR/NMR).</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus paling sentral dalam seluruh analisis efek Zeeman anomali.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai faktor-g rata-rata yang sama bagi tingkat atas dan bawah saat menggambar spektrum anomali.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Khusus Pembatalan Momen Magnetik (g_J = 0)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi keadaan eksotik dengan J ≠ 0 namun sama sekali tidak mengalami pergeseran Zeeman linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan syarat agar g_J tepat bernilai nol pada suatu term LS.</p>
  <h4>Poin bahasan</h4><p>Ketika S(S+1) − L(L+1) = −3J(J+1), nilai g_J menjadi tepat nol sehingga seluruh sublevel M_J tidak terbelah di orde pertama. Kasus klasik terkenal adalah term ⁵F_1 (L=3, S=2, J=1) dan ⁴D_{1/2} (L=2, S=3/2, J=1/2) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat g_J = 0: g_J = 1 + [J(J+1)+S(S+1)−L(L+1)]/[2J(J+1)] = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pasangan (L, S, J) dengan substitusi langsung ke rumus g_J untuk memeriksa apakah pembilang meniadakan angka 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ⁴D_{1/2} (L=2, S=3/2, J=1/2): g_J = 1 + (0,75 + 3,75 − 6) / 1,5 = 1 + (−1,5/1,5) = 0! Latihan: Verifikasi nilai g_J untuk term ⁵F_1 (L=3, S=2, J=1) dan jelaskan makna fisisnya.</p>
  <h4>Batas Cakupan</h4><p>Tetap terdapat pergeseran Zeeman kuadratik sangat kecil akibat pencampuran orde kedua dengan J=2.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsekuensi mengejutkan dari rasio anomali g_S ≈ 2 spin elektron.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya keadaan J = 0 yang kebal terhadap pembelahan Zeeman orde pertama.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Frekuensi Transisi Anomali: Rumus Umum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan posisi seluruh komponen π dan σ± dalam satuan pergeseran Lorentz μ_B B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran Δν / Δν_L = g'_J M'_J − g_J M_J untuk semua transisi diizinkan.</p>
  <h4>Poin bahasan</h4><p>Selisih energi antara tingkat atas (g'_J, M'_J) dan bawah (g_J, M_J) memberikan pergeseran relatif ΔE / (μ_B B) = g'_J M'_J − g_J M_J = (g'_J − g_J) M_J + g'_J ΔM_J. Karena g'_J ≠ g_J, setiap nilai M_J menghasilkan frekuensi unik! (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran tereduksi Δν / Δν_L = g'_J M'_J − g_J M_J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel pasangan (M'_J, M_J) yang memenuhi ΔM_J = 0, ±1 dan hitung nilai g'_J M'_J − g_J M_J untuk masing-masing garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada transisi ³P_1 (g'=3/2) → ¹S_0 (g=0), semua garis terbelah simetris pada 0, ±3/2 μ_B B (lebarnya 1,5× triplet Lorentz normal!). Latihan: Hitung pola pergeseran Zeeman untuk transisi ²D_{3/2} → ²P°_{1/2}.</p>
  <h4>Batas Cakupan</h4><p>Bukan membahas aturan intensitas terperinci koefisien 3j pada medan menengah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis lengkap dua garis kuning natrium pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira ΔM_J = 0 selalu menghasilkan garis tepat di frekuensi tak terganggu ω₀ (hanya benar jika g'_J = g_J!).</p>
  </details>
  <details>
  <summary><h3>D. Pola Zeeman Anomali Garis Natrium D₁ (4 Garis) dan D₂ (6 Garis)</h3></summary>
  <p><strong>Catatan:</strong> Membedah secara lengkap contoh spektroskopi anomali paling terkenal dalam sejarah fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan memberi label seluruh 4 komponen D₁ dan 6 komponen D₂ natrium dalam medan lemah.</p>
  <h4>Poin bahasan</h4><p>Pada D₁ (3p ²P°_{1/2}, g'=2/3 → 3s ²S_{1/2}, g=2): muncul tepat 4 komponen simetris pada ±2/3 (π) dan ±4/3 (σ±) dalam satuan μ_B B. Pada D₂ (3p ²P°_{3/2}, g'=4/3 → 3s ²S_{1/2}, g=2): muncul tepat 6 komponen simetris pada ±1/3 (π), ±1 (σ±), dan ±5/3 (σ±) dalam satuan μ_B B (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola D₁: ±2/3, ±4/3 (4 garis); Pola D₂: ±1/3, ±1, ±5/3 (6 garis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel empat kolom (M'_J, M_J, ΔM_J, pergeseran g'M'−gM) untuk kedua garis D₁ dan D₂ natrium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen π paling dalam D₂ berasal dari M'_J = +½ → M_J = +½ dengan pergeseran (4/3)(½) − 2(½) = −1/3 μ_B B. Latihan: Tentukan berapa banyak total garis Zeeman yang terlihat bila kedua garis D₁ dan D₂ tidak tercampur pada B = 0,5 T.</p>
  <h4>Batas Cakupan</h4><p>Struktur hiperhalus ²³Na (1,77 GHz) diabaikan dalam perhitungan rezim struktur halus ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penguasaan praktis efek Zeeman anomali sebelum transisi ke medan kuat.</p>
  <h4>Kesalahan umum</h4><p>Menggambar komponen π garis D₁ natrium berada tepat di pusat nol (0 μ_B B).</p>
  </details>
  <details>
  <summary><h3>E. Uji Rasio Intensitas Relatif Komponen Zeeman Anomali</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan aturan intensitas relatif untuk komponen π dan σ± berdasarkan bilangan kuantum J dan M_J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa jumlah intensitas seluruh komponen π sama dengan jumlah komponen σ pada pengamatan isotropik.</p>
  <h4>Poin bahasan</h4><p>Untuk transisi dengan ΔJ = 0 (misal M → M), intensitas komponen π sebanding dengan M²; untuk ΔJ = ±1, intensitas π sebanding dengan J_max² − M². Aturan jumlah menjamin tidak adanya polarisasi bersih bila cahaya dikumpulkan merata dari semua arah ruang (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan intensitas relatif π dan σ±.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio bobot intensitas antar 4 garis D₁ natrium (semuanya sama kuat: 1:1:1:1) dibandingkan 6 garis D₂ natrium (σ luar 3 : π 2 : σ dalam 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada D₂ natrium, komponen σ terluar (±5/3 μ_B B) tiga kali lebih terang dibandingkan komponen σ terdalam (±1 μ_B B)! Latihan: Verifikasi jumlah total intensitas π sama dengan jumlah total σ⁺ ditambah σ⁻ pada garis D₂ natrium.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan efek pemompaan optik yang dapat memiringkan populasi antar sublevel M_J.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagram spektrum Zeeman dengan tinggi batang intensitas yang akurat secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Menggambar keenam komponen garis Zeeman D₂ natrium dengan tinggi intensitas seragam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Efek Paschen–Back dan Transisi Medan Magnet Kuat</h2></summary>
<p><strong>Catatan:</strong> Mengkaji pelepasan kopling L dan S ketika energi magnetik melampaui interaksi spin-orbit.</p>
  <details>
  <summary><h3>A. Syarat Medan Magnet Kuat dan Pelepasan Kopling LS</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai medan kritis B_c saat energi Zeeman melampaui pemisahan struktur halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B_c = ΔE_{SO} / μ_B untuk mengklasifikasikan rezim kerja atom di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Apabila μ_B B jauh melampaui konstanta spin-orbit A(L,S), kedua vektor L dan S memprosesi secara independen mengelilingi sumbu B. Bilangan kuantum J dan M_J bukan lagi bilangan kuantum yang baik, digantikan oleh basis tak terkopling |L, S, M_L, M_S⟩ (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan kritis transisi B_c ≈ ΔE_{SO} / μ_B (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan B laboratorium terhadap B_c = ΔE_{SO}(μeV) / 57,88 (T) untuk berbagai atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk litium 2p (ΔE_{SO} = 42 μeV), B_c ≈ 0,73 T sehingga medan 5 T sudah merupakan Paschen–Back penuh; sedangkan natrium 3p (ΔE_{SO} = 2.130 μeV) butuh B_c ≈ 37 T! Latihan: Hitung medan kritis B_c untuk doublet kalium 4p (Δν̃ = 57,7 cm⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup medan magnet ultra-kuat bintang neutron (B ~ 10⁸ T).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas berlakunya rumus faktor-g Landé Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek Paschen–Back selalu membutuhkan medan magnet ratusan tesla untuk semua atom.</p>
  </details>
  <details>
  <summary><h3>B. Energi Tingkat Paschen–Back dan Sisa Struktur Halus</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan koreksi energi orde pertama di dalam basis |L, S, M_L, M_S⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi masing-masing sublevel (M_L, M_S) termasuk koreksi rata-rata spin-orbit A M_L M_S.</p>
  <h4>Poin bahasan</h4><p>Di dalam rezim Paschen–Back penuh, Hamiltonian H_Z diperlakukan sebagai suku utama dan H_{SO} = A L·S sebagai gangguan kecil: E_{PB} = E₀ + μ_B B (M_L + 2 M_S) + A M_L M_S (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Paschen–Back: ΔE_{PB} = μ_B B (M_L + 2 M_S) + A M_L M_S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai jumlah (M_L + 2 M_S) untuk setiap kombinasi terpisah, lalu tambahkan koreksi kecil A M_L M_S guna memecah degenerasi tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan ²P (L=1, S=1/2), pasangan (M_L=+1, M_S=−½) dan (M_L=−1, M_S=+½) sama-sama memiliki M_L+2M_S = 0 namun sedikit tergeser ke bawah oleh A M_L M_S = −½ A. Latihan: Tentukan nilai (M_L + 2 M_S) untuk keenam keadaan ²P pada medan sangat kuat.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran diamagnetik orde kuadratik B² belum dominan di medan laboratorium biasa (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana seluruh pola rumit Zeeman anomali kembali menyederhana di medan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku spin-orbit A L·S hilang seratus persen pada Paschen–Back (suku diagonal A M_L M_S tetap bertahan!).</p>
  </details>
  <details>
  <summary><h3>C. Aturan Seleksi dan Kembalinya Triplet Lorentz dalam Paschen–Back</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa spektrum yang terpecah menjadi 10 garis anomali kembali mengumpul menjadi 3 garis utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aturan seleksi ΔM_S = 0 bahwa transisi Paschen–Back mereproduksi triplet Lorentz.</p>
  <h4>Poin bahasan</h4><p>Karena foton listrik (E1) tidak berinteraksi langsung dengan spin elektron, dalam basis tak terkopling berlaku ΔM_S = 0 dan ΔM_L = 0, ±1. Akibatnya suku 2 M_S saling meniadakan dalam selisih energi sehingga ΔE = ΔE₀ + μ_B B ΔM_L — tepat triplet Lorentz klasik (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan seleksi Paschen–Back: ΔM_S = 0, ΔM_L = 0, ±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih ΔE_{PB} untuk transisi ΔM_S = 0, ΔM_L = 0, ±1 dan amati pemisahan halus kecil akibat selisih A M_L M_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gabungan doublet D₁ dan D₂ natrium (10 garis Zeeman anomali) pada B ≫ 37 T mengerut kembali menjadi tiga kelompok garis utama berjarak μ_B B, masing-masing berstruktur halus tipis. Latihan: Jelaskan mengapa transisi yang mengubah M_S menjadi sangat lemah di dalam medan magnet sangat kuat.</p>
  <h4>Batas Cakupan</h4><p>Transisi flip-spin M1 tetap diizinkan secara magnetik (seperti ESR).</p>
  <h4>Keterkaitan</h4><p>Menjawab paradoks klasik mengapa pembelahan magnetik yang tampak rumit justru menjadi sederhana ketika medan diperkuat.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan efek Paschen–Back memunculkan lebih banyak garis spektrum yang tersebar acak dibanding Zeeman anomali.</p>
  </details>
  <details>
  <summary><h3>D. Rezim Medan Menengah dan Rumus Breit–Rabi (Untuk J = 1/2 atau S = 1/2)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan solusi diagonalisasi eksak untuk doublet ²P dan keadaan hiperhalus saat μ_B B ≈ ΔE_{SO}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan diagonalisasi matriks 2×2 untuk memetakan energi kontinu dari medan nol hingga Paschen–Back penuh.</p>
  <h4>Poin bahasan</h4><p>Pada sistem dua keadaan bermutu M_J sama (misal M_J = +½ pada ²P_{3/2} dan ²P_{1/2}), matriks 2×2 dari H_{SO} + H_Z dapat diselesaikan eksak untuk semua nilai B (menggambarkan fenomena avoided crossing). Kasus identik pada hiperhalus menghasilkan rumus Breit–Rabi terkenal (Foot, 2005, Bab 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Breit–Rabi, avoided crossing untuk M_J sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis matriks 2×2 dalam basis |M_L, M_S⟩ untuk subruang M_J = +½ atom alkali ²P lalu cari kedua nilai eigennya sebagai fungsi parameter x = μ_B B / ΔE_{SO}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keadaan teregang (stretched states) M_J = +3/2 (M_L=+1, M_S=+½) dan M_J = −3/2 (M_L=−1, M_S=−½) bersifat satu dimensi sehingga energinya *selalu* linier persis di seluruh nilai B! Latihan: Verifikasi kedua akar nilai eigen matriks 2×2 pada batas x → 0 dan x ≫ 1.</p>
  <h4>Batas Cakupan</h4><p>Diagonalisasi numerik matriks besar (contoh ³D atau ⁴F) dibahas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kedua limit ekstrem (Bab 3 dan Bab 4) secara mulus dan tanpa diskontinuitas.</p>
  <h4>Kesalahan umum</h4><p>Menyilangkan dua kurva energi dengan nilai M_J identik saat memplot transisi Zeeman menuju Paschen–Back.</p>
  </details>
  <details>
  <summary><h3>E. Efek Paschen–Back Hiperhalus pada Medan Magnet Sedang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelepasan kopling I·J yang terjadi pada medan ratusan gauss (puluhan militesla).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan transisi hiperhalus B_{HF} dan membedakannya dari B_c struktur halus.</p>
  <h4>Poin bahasan</h4><p>Karena energi hiperhalus ΔE_{HF} ribuan kali lebih kecil dari ΔE_{SO}, pelepasan kopling spin inti I dan momentum sudut elektron J terjadi pada medan magnet laboratorium yang jauh lebih rendah (B_{HF} ≈ 0,06 T untuk ²³Na, 0,05 T untuk H 1s, 0,24 T untuk ⁸⁷Rb) (Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan kritis hiperhalus B_{HF} = ΔE_{HF} / μ_B, basis |M_I, M_J⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung B_{HF} = h A_{HF} / μ_B dari data frekuensi hiperhalus (MHz) dibagi 13.996 MHz/T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan dasar hidrogen (garis 21 cm, Δν_{HF} = 1.420 MHz), B_{HF} = 1.420 / 28.000 ≈ 0,051 T (510 gauss). Latihan: Hitung medan transisi hiperhalus untuk keadaan dasar ²³Na (Δν_{HF} = 1.771,6 MHz).</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan titik sihir (magic magnetic field) untuk jam atom dibahas sebagai konteks terapan.</p>
  <h4>Keterkaitan</h4><p>Memberikan wawasan lengkap tentang hierarki pemutusan kopling (pertama I·J di ~0,1 T, lalu L·S di ~1–50 T).</p>
  <h4>Kesalahan umum</h4><p>Mengira atom berada di rezim Zeeman lemah pada seluruh tingkatan hanya karena B = 1 T lebih kecil dari B_c struktur halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Efek Stark Linier pada Atom Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Mengkaji interaksi atom hidrogen dengan medan listrik seragam E dan pembelahan orde pertama akibat degenerasi l.</p>
  <details>
  <summary><h3>A. Operator Interaksi Dipol Listrik H_S = −d · E</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan Hamiltonian Stark dalam koordinat bola dan membuktikan sifat paritas ganjilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa operator Stark hanya menghubungkan keadaan dengan Δl = ±1 dan Δm = 0.</p>
  <h4>Poin bahasan</h4><p>Dalam medan listrik seragam E = Eẑ, energi potensial interaksi dipol adalah H_S = −d · E = e E z = e E r cos θ. Karena z berparitas ganjil dan tak bergantung sudut azimut φ, elemen matriks ⟨n'l'm'|H_S|nlm⟩ hanya tak nol bila l' = l ± 1 dan m' = m (Foot, 2005, Bab 7; Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Hamiltonian Stark H_S = e E z = e E r cos θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji syarat paritas (−1)^{l+l'+1} = +1 dan kekekalan azimut m' = m pada integral sudut harmonik bola Y_{lm}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk keadaan dasar hidrogen 1s (tidak ada pasangan berlawanan paritas dalam kulit n=1), ⟨1s|z|1s⟩ = 0 sehingga efek Stark linier tepat lenyap. Latihan: Mengapa operator Stark eEz tidak menghubungkan |2p_{+1}⟩ dengan |2p_{−1}⟩?</p>
  <h4>Batas Cakupan</h4><p>Medan listrik bolak-balik AC Stark shift (light shift) dibahas singkat pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak analisis efek Stark baik linier (H n≥2) maupun kuadratik.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda potensial Stark sebagai −eEz alih-alih +eEz (lupa muatan elektron bernilai negatif −e).</p>
  </details>
  <details>
  <summary><h3>B. Diagonalisasi Matriks Stark n = 2 Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pembelahan empat keadaan terdegenerasi (2s, 2p_0, 2p_{+1}, 2p_{−1}) secara analitis eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung elemen matriks ⟨2s|eEz|2p_0⟩ = −3 e a₀ E beserta ketiga nilai eigennya.</p>
  <h4>Poin bahasan</h4><p>Dengan mengabaikan struktur halus sementara, subruang n=2 memiliki satu elemen matriks kopel tak nol ⟨2s|z|2p_0⟩ = −3 a₀. Diagonalisasi blok 2×2 menghasilkan tiga tingkat energi: E = E₂ + 3 e a₀ E, E = E₂ (ganda: 2p_{±1}), dan E = E₂ − 3 e a₀ E (Foot, 2005, Bab 7; Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran Stark linier n=2: ΔE = ±3 e a₀ E, keadaan campuran |±⟩ = (|2s⟩ ∓ |2p_0⟩)/√2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai numerik ΔE / E = 3 e a₀ = 3 × 0,529×10⁻¹⁰ eV/(V/m) = 1,587×10⁻¹⁰ eV/(V/m) = 1,59×10⁻⁴ eV per MV/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam medan E = 10⁶ V/m (10 kV/cm), pembelahan antara keadaan atas dan bawah n=2 adalah 2 × 159 μeV = 318 μeV (≈ 77 GHz!). Latihan: Buktikan secara langsung melalui integral radial bahwa ⟨2s|r cos θ|2p_0⟩ = −3 a₀.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan struktur halus (45 μeV) hanya valid bila medan E jauh lebih besar dari ~300 kV/m (3 kV/cm).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh paling bersih pembentukan momen dipol listrik permanen melalui pencampuran paritas.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan keempat keadaan n=2 hidrogen semuanya bergeser secara linier di dalam medan listrik.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi Momen Dipol Permanen dan Keadaan Parabolik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pencampuran 2s dan 2p_0 menggeser pusat awan elektron menjauhi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan tanda pergeseran energi ΔE = ±3 e a₀ E dengan arah pergeseran kerapatan elektron.</p>
  <h4>Poin bahasan</h4><p>Keadaan eigen campuran |±⟩ = (|2s⟩ ∓ |2p_0⟩)/√2 tidak memiliki paritas pasti sehingga membentuk momen dipol listrik permanen sejajar atau anti-sejajar medan E (⟨d_z⟩ = ∓3 e a₀). Dalam simetri koordinat parabolik (n₁, n₂, m), rumus umumnya adalah ΔE = (3/2) e a₀ E n (n₁ − n₂) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum parabolik n₁, n₂, m dengan n = n₁ + n₂ + |m| + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rumus umum parabolik pada n=2: (n₁, n₂, m) = (1,0,0), (0,1,0), dan (0,0,±1) menghasilkan n₁−n₂ = +1, −1, 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n=3 hidrogen, n(n₁−n₂) menghasilkan 5 tingkat terpisah merata di 0, ±3, ±6 satuan (3/2 e a₀ E). Latihan: Hitung jumlah dan jarak tingkat energi Stark linier untuk kulit n=4 atom hidrogen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi gelombang parabolik pada efek ionisasi medan listrik (tunneling ionization).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keindahan simetri tersembunyi SO(4) potensial Coulomb.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom hidrogen 2s memiliki momen dipol permanen sebelum medan listrik dinyalakan.</p>
  </details>
  <details>
  <summary><h3>D. Kompetisi Efek Stark terhadap Struktur Halus dan Pergeseran Lamb</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis transisi dari efek Stark kuadratik (medan lemah) ke Stark linier (medan kuat) pada n = 2 hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan listrik kritis E_c di mana interaksi Stark mulai menyaingi pergeseran Lamb dan struktur halus.</p>
  <h4>Poin bahasan</h4><p>Karena keadaan |2s_{1/2}⟩ dan |2p_{1/2}⟩ sesungguhnya terpisah oleh pergeseran Lamb (ΔE_L ≈ 1.057 MHz ≈ 4,37 μeV), pada medan listrik sangat lemah (E kurang dari 1 kV/cm) efek Stark bersifat *kuadratik*! Efek Stark baru berubah menjadi *linier* ketika 3 e a₀ E melampaui ΔE_L (≈ 110 kV/m atau 1,1 kV/cm) (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan kritis Lamb E_L ≈ ΔE_L / (3 e a₀) ≈ 110 kV/m (1,1 kV/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi kopel Stark 3 e a₀ E terhadap ΔE_L (4,37 μeV) dan struktur halus 2p_{3/2}–2p_{1/2} (45,3 μeV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada medan kecil E = 20 kV/m, kopel Stark hanya 3,2 μeV sehingga pencampuran 2s_{1/2}–2p_{1/2} menyebabkan peluruhan radiatif cepat (Stark quenching) dari keadaan metastabil 2s! Latihan: Hitung medan E di mana 3 e a₀ E tepat menyamai struktur halus 45,3 μeV.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengukuran presisi pergeseran Lamb RF dibahas terpisah pada cabang QED.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis realistis efek Stark n=2 hidrogen melampaui aproksimasi degenerasi kasar.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan efek Stark pada hidrogen n=2 selalu linier bahkan pada medan listrik 1 V/m.</p>
  </details>
  <details>
  <summary><h3>E. Pemecahan Garis Balmer-α (656,3 nm) dan Efek Ionisasi Medan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hasil Stark linier pada transisi n=3 → n=2 dan batas kestabilan atom dalam medan sangat kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas rentang frekuensi komponen Stark garis Balmer-α dan ambang ionisasi medan.</p>
  <h4>Poin bahasan</h4><p>Pada garis Hα (n=3 → n=2), pergeseran linier maksimum tingkat atas adalah ±6(3/2)e a₀ E dan bawah ±3 e a₀ E, menghasilkan pola simetris multi-komponen π dan σ. Bila medan diperkuat hingga mendekati medan ionisasi klasik E_ion ≈ E_n² / (16 e a₀), penghalang potensial runtuh sehingga elektron lolos menerowong (tunneling) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang komponen Stark Hα, medan ionisasi klasik ∝ n⁻⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan ionisasi klasik (dalam V/cm) untuk atom hidrogen pada keadaan dasar n=1 dibanding keadaan Rydberg n=30.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n=1, medan ionisasi mencapai ~3×10⁸ V/cm (luar biasa tinggi); namun untuk atom Rydberg n=30, medan ionisasi turun drastis 30⁴ kali menjadi hanya ~370 V/cm! Latihan: Hitung ambang medan ionisasi untuk atom Rydberg n=50.</p>
  <h4>Batas Cakupan</h4><p>Metode pendeteksian ionisasi medan selektif (SSFI) pada atom Rydberg dibahas secara aplikatif di bab terakhir.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sensitivitas ekstrem atom Rydberg terhadap medan listrik liar.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan listrik laboratorium 10 kV/cm dapat langsung mengionisasi atom hidrogen keadaan dasar 1s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Efek Stark Kuadratik dan Polarisabilitas Atomik</h2></summary>
<p><strong>Catatan:</strong> Mengkaji pergeseran energi sebanding E² pada atom non-hidrogen dan keadaan dasar hidrogen yang tidak memiliki degenerasi paritas.</p>
  <details>
  <summary><h3>A. Hilangnya Efek Stark Linier pada Atom Non-Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa atom dalam keadaan paritas pasti tidak memiliki momen dipol permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara simetri inversi bahwa ⟨n|−d·E|n⟩ = 0 untuk atom alkali dan gas mulia.</p>
  <h4>Poin bahasan</h4><p>Pada atom non-hidrogen, subkulit ber-l berbeda terpisah jauh oleh efek perisai inti sehingga setiap tingkat energi memiliki paritas pasti (±1). Karena operator dipol d = −e Σ r_j bersifat ganjil di bawah inversi ruang, integral diagonal ⟨n|d|n⟩ pasti tepat nol (Foot, 2005, Bab 7; Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri paritas P d P⁻¹ = −d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tanda integral ⟨n|d|n⟩ di bawah substitusi koordinat r → −r untuk menunjukkan bahwa nilainya sama dengan minus dirinya sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan dasar 3s natrium maupun 1s hidrogen, awan elektron simetris bola sehingga tidak ada efek Stark orde pertama. Latihan: Tunjukkan bahwa atom helium pada konfigurasi 1s2p ¹P° juga tidak mengalami Stark linier pada medan sedang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas molekul polar permanen seperti H₂O atau HCl (ranah Fisika Molekul).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar munculnya efek Stark kuadratik sebagai respons listrik utama hampir semua atom netral.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh atom netral menunjukkan pembelahan Stark linier seperti subkulit n=2 hidrogen.</p>
  </details>
  <details>
  <summary><h3>B. Polarisabilitas Dipol Listrik Statik α₀</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara gangguan orde kedua dan polarisabilitas listrik atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran energi Stark kuadratik ΔE = −½ α₀ E² dari data polarisabilitas atomik.</p>
  <h4>Poin bahasan</h4><p>Medan listrik luar menginduksi momen dipol d_ind = α₀ E yang selalu menurunkan energi keadaan dasar: E^{(2)} = −½ α₀ E² = Σ_{k≠n} |⟨k|eEz|n⟩|² / (E_n^{(0)} − E_k^{(0)}). Polarisabilitas meningkat tajam seiring bertambahnya ukuran atom (α₀ ∝ ⟨r⟩³) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Polarisabilitas statik α₀ (C·m²/V atau satuan atom a₀³), 1 a₀³ = 1,64878×10⁻⁴¹ C·m²/V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan nilai α₀ dari satuan atom a₀³ ke satuan SI dan evaluasi ΔE = −½ α₀ E².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hidrogen keadaan dasar 1s memiliki nilai eksak α₀ = 4,5 a₀³; pada E = 10⁸ V/m (1 MV/cm), pergeseran energinya hanya −2,3 μeV. Sebaliknya, atom natrium 3s memiliki α₀ ≈ 162,7 a₀³ (36 kali lebih besar!). Latihan: Hitung pergeseran energi Stark kuadratik keadaan dasar cesium (α₀ ≈ 401 a₀³) dalam medan E = 10⁷ V/m.</p>
  <h4>Batas Cakupan</h4><p>Polarisabilitas kuadrupol dan hiperpolarisabilitas orde keempat γ tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat respon mikroskopik dengan indeks bias makroskopik gas melalui relasi Clausius–Mossotti.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda negatif pada ΔE = −½ α₀ E² untuk keadaan dasar (energi keadaan dasar selalu *turun* akibat gangguan orde kedua!).</p>
  </details>
  <details>
  <summary><h3>C. Polarisabilitas Skalar α_s dan Tensor α_t pada Keadaan J ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa sublevel |M_J| yang berbeda bergeser tidak seragam dalam efek Stark kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran pusat gravitasi (skalar) dari pembelahan kuadratik antar-|M_J| (tensor).</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan dengan J ≥ 1 (seperti Na 3p ²P°_{3/2} atau Hg 6s6p ³P°_1), polarisabilitas terpecah menjadi komponen skalar α_s dan tensor α_t: ΔE(J, M_J) = −½ α_s E² − ½ α_t E² [3M_J² − J(J+1)] / [J(2J−1)] (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Polarisabilitas skalar α_s dan tensor α_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi suku [3M_J² − J(J+1)]/[J(2J−1)] untuk memisahkan sublevel |M_J| = 1/2 dan |M_J| = 3/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tingkat 3p ²P°_{3/2} natrium, pasangan M_J = ±1/2 dan M_J = ±3/2 mengalami pergeseran berlawanan dari komponen tensor α_t sehingga garis D₂ terpecah menjadi komponen bergeser berbeda dalam medan E kuat! Latihan: Mengapa komponen tensor α_t selalu bernilai nol untuk J = 0 dan J = 1/2?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung jumlah elemen matriks tereduksi 6j dari seluruh deret atas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tepat pembelahan garis spektral alkali di dalam medan listrik seragam.</p>
  <h4>Kesalahan umum</h4><p>Mengira tingkat J = 1/2 dapat mengalami pemisahan antar M_J = +1/2 dan −1/2 akibat medan listrik statik (melanggar teorema Kramers).</p>
  </details>
  <details>
  <summary><h3>D. Degenerasi ±M_J dan Teorema Kramers dalam Medan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa medan listrik statik tidak pernah bisa mengangkat degenerasi antara +M_J dan −M_J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda pemisahan simetri pembalikan waktu (time reversal) pada medan E versus medan B.</p>
  <h4>Poin bahasan</h4><p>Operator Stark H_S = eEz invarian terhadap pembalikan waktu T (yang membalik tanda momentum sudut M_J → −M_J). Akibatnya E(J, +M_J) tepat sama dengan E(J, −M_J) untuk semua nilai medan listrik E, berlawanan dengan medan magnet yang memecah +M_J dan −M_J (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi pembalikan waktu T: E(+M_J) = E(−M_J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah tingkat energi unik yang dihasilkan oleh efek Stark pada tingkat dengan J tertentu: J + 1 (jika J bulat) atau J + 1/2 (jika J setengah bulat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tingkat 3p ²P°_{3/2} (J=3/2, 4 keadaan) hanya terbelah menjadi *dua* tingkat energi ganda (±1/2 dan ±3/2) dalam medan listrik murni, bukan empat tingkat seperti dalam medan magnet. Latihan: Tentukan jumlah tingkat energi Stark unik untuk keadaan ³D_3 (J=3).</p>
  <h4>Batas Cakupan</h4><p>Simetri pembalikan waktu saat medan E dan B hadir bersamaan (medan silang) dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi ciri pembeda paling cepat saat mengidentifikasi spektrum Stark dibandingkan spektrum Zeeman.</p>
  <h4>Kesalahan umum</h4><p>Menggambar empat garis terpisah untuk J = 3/2 di dalam medan listrik statik murni.</p>
  </details>
  <details>
  <summary><h3>E. Efek Stark Kuadratik pada Garis Resonansi Natrium D₁ dan D₂</h3></summary>
  <p><strong>Catatan:</strong> Menelaah aplikasi kuantitatif polarisabilitas pada standar kalibrasi medan listrik tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan pergeseran frekuensi garis D₁ natrium dari selisih polarisabilitas α(3p) − α(3s).</p>
  <h4>Poin bahasan</h4><p>Karena keadaan atas 3p lebih mudah terpolarisasi dibandingkan 3s (α(3p) ≈ 359 a₀³ vs α(3s) ≈ 163 a₀³), frekuensi transisi garis D₁ bergeser ke merah (energi lebih kecil) sebesar Δν = −½ Δα E² / h (NIST ASD, 2024; Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran garis merah Δν = −½ [α(atas) − α(bawah)] E² / h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi Δα = (359 − 163) a₀³ dalam satuan SI ke rumus pergeseran frekuensi untuk medan E = 10⁷ V/m (100 kV/cm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Δα = 196 × 1,649×10⁻⁴¹ ≈ 3,23×10⁻³⁹ C·m²/V; pada E = 10⁷ V/m, Δν ≈ −244 MHz (pergeseran merah kecil namun sangat terukur oleh laser!). Latihan: Hitung pergeseran frekuensi jika medan listrik dinaikkan dua kali lipat menjadi 200 kV/cm.</p>
  <h4>Batas Cakupan</h4><p>Efek pelebaran Stark tak homogen akibat ion-ion plasma dibahas terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan bagaimana laser beresolusi tinggi mampu mengukur medan listrik ruang melalui pergeseran Stark atom alkali.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai polarisabilitas keadaan dasar saja tanpa mengurangkan dengan polarisabilitas keadaan tereksitasi atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aturan Seleksi Transisi Dipol Listrik (E1) dalam Medan Luar</h2></summary>
<p><strong>Catatan:</strong> Mengkaji aturan seleksi ΔM_J, polarisasi π/σ±, dan pencampuran paritas akibat medan listrik.</p>
  <details>
  <summary><h3>A. Elemen Matriks Dipol Listrik pada Basis Sublevel M_J</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat kekekalan komponen z momentum sudut saat foton E1 diserap atau dipancarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan aturan seleksi ΔM_J = 0, ±1 dari ketergantungan azimut e^{imφ} fungsi gelombang atom.</p>
  <h4>Poin bahasan</h4><p>Operator dipol listrik dalam koordinat bola terurai menjadi komponen D₀ = −e z (∝ Y_{1,0}) dan D_{±1} = ±e (x ± iy)/√2 (∝ Y_{1,±1}). Integrasi terhadap sudut azimut φ langsung menghasilkan syarat eksak ΔM_J = M'_J − M_J = q dengan q = 0, ±1 (Foot, 2005, Bab 7; Bransden &amp; Joachain, 2003, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen bola tensor dipol D_0 (π), D_{+1} (σ⁺), D_{−1} (σ⁻).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan nilai q operator dipol dengan perubahan bilangan kuantum magnetik ΔM_J dan polarisasi foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi penyerapan ΔM_J = +1 dipicu khusus oleh cahaya terpolarisasi sirkular kanan (σ⁺) yang merambat sejajar sumbu medan z. Latihan: Tunjukkan secara integral ∫₀^{2π} e^{i(m−m'+q)φ} dφ mengapa transisi ΔM_J = ±2 terlarang secara dipol listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus simbol 3j Wigner penuh untuk faktor radial.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu tunggal jumlah komponen dan polarisasi pada efek Zeeman maupun Stark.</p>
  <h4>Kesalahan umum</h4><p>Mengira foton E1 dapat memicu transisi ΔM_J = ±2 dalam medan magnet kuat.</p>
  </details>
  <details>
  <summary><h3>B. Pengecualian ΔM_J = 0 → 0 pada Transisi ΔJ = 0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan seleksi halus mengapa transisi J = J' dengan M_J = 0 → M'_J = 0 tepat lenyap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan menggunakan koefisien Clebsch–Gordan bahwa komponen π lenyap pada M_J = 0 → 0 saat ΔJ = 0.</p>
  <h4>Poin bahasan</h4><p>Menurut teorema Wigner–Eckart, amplitudo transisi ΔJ = 0, ΔM_J = 0 sebanding dengan koefisien Clebsch–Gordan ⟨J, 0; 1, 0 | J, 0⟩ yang bernilai tepat nol karena simetri paritas kombinasi J + 1 + J ganjil (Bransden &amp; Joachain, 2003, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan khusus: jika ΔJ = 0, maka M_J = 0 ↛ M'_J = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah suatu garis π tengah berasal dari J' = J dengan M_J = 0; bila ya, tandai sebagai hilang/terlarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada transisi ³P_1 → ³P_1 (ΔJ = 0), garis π tengah (M=0 → M'=0) tepat lenyap sehingga hanya tersisa komponen π dari M = ±1. Latihan: Uji apakah garis M_J = 0 → 0 diizinkan pada transisi ³P_2 → ³P_1 (ΔJ = −1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk transisi dipol listrik dan magnetik (Δk = 1); tidak berlaku untuk kuadrupol listrik E2.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan menghitung jumlah komponen π pada spektrum Zeeman ΔJ = 0.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecualian 0 ↛ 0 pada komponen π saat ΔJ = 0.</p>
  </details>
  <details>
  <summary><h3>C. Pelanggaran Aturan Paritas (Garis Terlarang Terinduksi Medan Listrik)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji bagaimana pencampuran paritas oleh medan listrik mengaktifkan transisi yang semula terlarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kemunculan garis Stark-induced (seperti 2s → 1s hidrogen atau 3d → 3s natrium).</p>
  <h4>Poin bahasan</h4><p>Karena medan listrik mencampurkan keadaan berparitas berlawanan (|ψ'⟩ = |n, l⟩ + β |n', l±1⟩ dengan β ∝ E), transisi yang semula melanggar aturan Laporte (Δl = 0, ±2) menjadi sedikit diizinkan dengan intensitas sebanding |β|² ∝ E² (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Pencampuran paritas β = ⟨n'l±1|eEz|nl⟩ / ΔE, intensitas I ∝ E².</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah keadaan awal atau akhir memiliki pasangan dekat berparitas berlawanan yang dicampur oleh medan E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keadaan metastabil 2s_{1/2} hidrogen berumur 0,12 s (peluruhan dua foton), namun dalam medan listrik lemah 20 kV/m pencampuran dengan 2p_{1/2} memangkas waktu hidupnya ribuan kali lewat emisi Lyman-α 121,6 nm! Latihan: Mengapa garis 3d → 3s natrium dapat muncul lemah di dalam plasma bertekanan tinggi bermedan mikro kuat?</p>
  <h4>Batas Cakupan</h4><p>Deteksi efek pelanggaran paritas lemah (APV) melalui interferensi Stark berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perbedaan fundamental dampak simetri medan E versus medan B terhadap aturan seleksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan magnet seragam juga dapat menginduksi pencampuran paritas seperti medan listrik.</p>
  </details>
  <details>
  <summary><h3>D. Pola Polarisasi π dan σ pada Transisi Efek Stark</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pola polarisasi komponen spektrum Stark terhadap Zeeman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi polarisasi linier komponen ΔM_J = 0 dan ±1 pada pengamatan transversal terhadap medan listrik E.</p>
  <h4>Poin bahasan</h4><p>Seperti pada Zeeman, aturan sudut dipol sama-sama menentukan bahwa komponen ΔM_J = 0 (π) terpolarisasi linier sejajar sumbu kuantisasi E dan ΔM_J = ±1 (σ) terpolarisasi linier tegak lurus E pada pengamatan transversal. Namun karena +M_J dan −M_J terdegenerasi, komponen σ⁺ dan σ⁻ selalu tepat bertumpuk (tidak terpolarisasi sirkular pada arah longitudinal!) (Bransden &amp; Joachain, 2003, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpukan σ⁺ + σ⁻ tanpa polarisasi sirkular bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil pengukuran pelat gelombang seperempat (quarter-wave plate) pada pengamatan sejajar medan B versus sejajar medan E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada arah pandang sejajar sumbu E, cahaya komponen σ merupakan jumlah tak koheren σ⁺ dan σ⁻ sehingga tampak tak terpolarisasi (berbeda total dengan Zeeman yang terpolarisasi sirkular tajam!). Latihan: Jelaskan mengapa pengamatan longitudinal Stark tidak memperlihatkan komponen π.</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan polarisasi Stark untuk diagnostik medan listrik plasma (Motional Stark Effect) dibahas singkat di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi penanda diagnostik paling mudah membedakan garis terpecah oleh medan listrik vs medan magnet.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan spektrum Stark sejajar medan menghasilkan cahaya terpolarisasi sirkular seperti spektrum Zeeman longitudinal.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Arah Polarisasi Laser pada Eksitasi Selektif Sublevel M_J</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan seleksi ΔM_J dengan kendali populasi keadaan kuantum menggunakan laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema polarisasi laser untuk mengosongkan atau mengisi satu sublevel M_J tertentu.</p>
  <h4>Poin bahasan</h4><p>Dengan mengarahkan laser berpolarisasi sirkular σ⁺ sejajar medan magnet kecil (sumbu kuantisasi), setiap penyerapan menaikkan M_J sebesar +1 sementara peluruhan spontan rata-rata tidak menaikkan M_J, sehingga seluruh populasi atom terpompa ke keadaan teregang M_J = +J (optical pumping) (Foot, 2005, Bab 6 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemompaan optik σ⁺ → M_J = +J (keadaan gelap atau siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan diagram anak panah naik (σ⁺, ΔM_J = +1) dan panah turun spontan (ΔM_J = 0, ±1) pada tingkat J=1/2 → J'=1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada garis D₁ natrium (²S_{1/2} → ²P°_{1/2}), penyinaran σ⁺ menaikkan M_J = −½ ke M'_J = +½; karena tidak ada penyerapan σ⁺ dari M_J = +½, seluruh atom terkumpul di M_J = +½! Latihan: Apa yang terjadi bila polarisasi laser diganti menjadi σ⁻?</p>
  <h4>Batas Cakupan</h4><p>Dinamika persamaan Bloch optik tidak diturunkan dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan seleksi teoritis langsung ke eksperimen laboratorium atom dingin dan magnetometer optik.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemompaan optik memakai cahaya linier π dapat mengarahkan seluruh populasi ke M_J = +J.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aturan Seleksi dan Transisi Dipol Magnetik (M1)</h2></summary>
<p><strong>Catatan:</strong> Mengkaji interaksi transisi magnetik ordo tinggi yang menjadi dasar resonansi magnetik elektron (ESR), NMR atomik, dan transisi antar-sublevel Zeeman.</p>
  <details>
  <summary><h3>A. Operator Dipol Magnetik μ dan Perbandingan Kekuatan terhadap E1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan orde besar laju transisi dipol magnetik M1 terhadap dipol listrik E1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara dimensional mengapa laju emisi spontan M1 sekitar α² ~ 10⁻⁵ kali lebih lambat dari E1.</p>
  <h4>Poin bahasan</h4><p>Operator dipol magnetik μ = −(μ_B/ℏ)(L + 2S) bernilai orde μ_B = eℏ/(2m_e), sedangkan dipol listrik e a₀. Rasio amplitudo M1/E1 sebanding dengan μ_B / (c e a₀) = α/2 ≈ 3,6×10⁻³, sehingga rasio laju emisi (kuadrat amplitudo) adalah ~ α² ≈ 10⁻⁵ (Bransden &amp; Joachain, 2003, Bab 4; Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor struktur halus α ≈ 1/137, rasio laju A_{M1}/A_{E1} ≈ α² ≈ 5×10⁻⁵.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung orde laju emisi spontan A_{M1} dari nilai referensi A_{E1} ≈ 10⁸ s⁻¹ (pada panjang gelombang yang sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk transisi frekuensi optik M1 yang diizinkan, waktu hidupnya berkisar ~10⁻³ detik (dibanding 10⁻⁸ detik untuk E1). Latihan: Mengapa transisi M1 pada pita gelombang mikro (seperti 21 cm hidrogen) memiliki waktu hidup luar biasa panjang (~11 juta tahun!)?</p>
  <h4>Batas Cakupan</h4><p>Bukan membahas transisi kuadrupol magnetik M2.</p>
  <h4>Keterkaitan</h4><p>Memberikan dasar kuat kapan transisi M1 mendominasi dalam medan magnet maupun gelombang radio.</p>
  <h4>Kesalahan umum</h4><p>Mengira transisi M1 selalu sama lemahnya di semua frekuensi tanpa memperhitungkan ketergantungan kuat ω³.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Seleksi Dipol Magnetik (M1)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat simetri paritas dan momentum sudut bagi seluruh transisi M1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pasangan sublevel di dalam multiplet atau hiperhalus yang terhubung oleh transisi M1.</p>
  <h4>Poin bahasan</h4><p>Karena μ adalah vektor aksial (berparitas genap) dan bebas koordinat radial r, aturan seleksi M1 mengharuskan: (1) Paritas *tidak berubah* (genap → genap atau ganjil → ganjil), (2) Δn = 0 (konfigurasi sama dalam limit non-relativistik), (3) ΔL = 0, (4) ΔS = 0, (5) ΔJ = 0, ±1 (0 ↛ 0), (6) ΔM_J = 0, ±1 (jika ΔJ=0 maka 0 ↛ 0) (Foot, 2005, Bab 7; Bransden &amp; Joachain, 2003, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan seleksi M1: paritas tetap, ΔL = 0, ΔS = 0, ΔJ = 0,±1 (0 ↛ 0), ΔM_J = 0,±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kedua tingkat berasal dari term dan konfigurasi yang sama (seperti sublevel Zeeman atau hiperhalus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi antar sublevel Zeeman ΔM_J = ±1 (g_J μ_B B) berada di dalam satu level J yang sama → paritas tetap, ΔJ = 0, ΔM_J = ±1 → murni M1! Latihan: Uji aturan seleksi M1 untuk transisi struktur halus keadaan dasar karbon ³P_1 → ³P_0 (609 μm).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian kecil Δn ≠ 0 pada ion sangat bermuatan (seperti M1 1s2s ³S_1 → 1s² ¹S_0 helium-like) disebabkan efek relativistik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan seluruh transisi di dalam satu garis Zeeman dan hiperhalus.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat 'paritas berubah' milik E1 ketika memeriksa transisi M1.</p>
  </details>
  <details>
  <summary><h3>C. Resonansi Paramagnetik Elektron (ESR/EPR) pada Atom Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan transisi M1 terinduksi gelombang mikro di antara sublevel Zeeman ΔM_J = ±1 dengan pengukuran faktor-g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi resonansi Larmor hν = g_J μ_B B untuk eksperimen resonansi magnetik atomik.</p>
  <h4>Poin bahasan</h4><p>Ketika gelombang elektromagnetik berfrekuensi ω memenuhi syarat resonansi ℏω = g_J μ_B B dengan medan magnet osilasi B_1 tegak lurus medan statik B_0, operator M1 memicu transisi ΔM_J = ±1 di antara sublevel Zeeman. Frekuensi khas berada di pita gelombang mikro X-band (~9,5 GHz pada B ≈ 0,34 T untuk g_J = 2) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi ν = g_J (13,996 GHz/T) B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai medan magnet B resonansi pada frekuensi klystron X-band 9,5 GHz untuk atom alkali (g_J = 2) dan tingkat ²P°_{1/2} (g_J = 2/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g_J = 2 pada ν = 9,50 GHz, B = 9,50 / (2 × 13,996) = 0,339 T (3.394 gauss). Latihan: Berapa frekuensi resonansi M1 antar sublevel Zeeman tingkat 3p ²P°_{3/2} natrium (g_J = 4/3) di dalam medan B = 0,50 T?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi kimia ESR pada radikal bebas dalam larutan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana transisi M1 menjadi alat ukur paling akurat bagi faktor-g atomik.</p>
  <h4>Kesalahan umum</h4><p>Mengatur medan magnet osilasi B_1 sejajar medan statik B_0 ketika ingin memicu transisi ΔM_J = ±1 (komponen sejajar hanya memicu ΔM_J = 0!).</p>
  </details>
  <details>
  <summary><h3>D. Garis Hiperhalus 21 cm Hidrogen dan Standar Frekuensi Atomik</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dua transisi M1 paling terkenal di astrofisika dan metrologi waktu modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal-usul garis 1.420 MHz (hidrogen) dan 9.192 MHz (sesium-133) sebagai transisi M1.</p>
  <h4>Poin bahasan</h4><p>Pada keadaan dasar 1s hidrogen (F=1 → F=0), kedua tingkat berparitas genap dan berjarak Δν = 1.420,405 MHz (λ = 21,1 cm) — terhubung murni melalui M1. Pada ¹³³Cs (6s ²S_{1/2}, F=4 → F=3), transisi M1 (M_F=0 → M_F=0) pada ν = 9.192.631.770 Hz mendefinisikan detik SI! (NIST ASD, 2024; Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi jam (clock transition) M_F = 0 ↔ M_F = 0 (kebal Zeeman orde pertama!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan menggunakan rumus Breit–Rabi mengapa transisi M_F = 0 → M_F = 0 hanya memiliki ketergantungan medan magnet *kuadratik* B².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena pergeseran Zeeman linier sebanding dengan M_F = 0, gangguan medan magnet liar kecil hanya menggeser jam sesium sebesar ordo μHz–mHz (sangat stabil!). Latihan: Jelaskan mengapa transisi ΔM_F = 0 (seperti 0→0) diizinkan untuk M1 pada ⁴F→³F tetapi terlarang saat ΔF = 0.</p>
  <h4>Batas Cakupan</h4><p>Rekayasa air mancur atom (atomic fountain clock) berada di cabang Metrologi Kuantum.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan peran transisi M1 ΔM_F = 0 dalam standar waktu global peradaban modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira definisi detik SI berbasis pada transisi dipol listrik optik E1.</p>
  </details>
  <details>
  <summary><h3>E. Polarisasi Medan Magnet RF (B₁) pada Transisi M1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan orientasi geometri kumparan RF untuk memicu transisi π (ΔM=0) versus σ± (ΔM=±1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang orientasi kumparan penggerak RF agar tepat memicu transisi target.</p>
  <h4>Poin bahasan</h4><p>Dalam interaksi H_{M1} = −μ·B₁(t): komponen B₁ sejajar B₀ (B₁z) memicu transisi ΔM = 0 (komponen π, digunakan pada jam atom sesium 0→0!), sedangkan komponen B₁ tegak lurus B₀ (B₁x, B₁y) memicu transisi ΔM = ±1 (komponen σ±, digunakan pada ESR!) (Foot, 2005, Bab 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Orientasi B₁ ∥ B₀ → ΔM = 0; B₁ ⊥ B₀ → ΔM = ±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan eksperimen (0→0 atau flip-spin ΔM=±1) dengan orientasi sumbu rongga gelombang mikro/kumparan Helmholtz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam jam atom sesium, medan magnet RF harus mengarah *sejajar* medan C (B₀) agar mampu menggerakkan transisi F=3, M_F=0 ↔ F=4, M_F=0. Latihan: Tentukan orientasi ideal kumparan RF untuk eksperimen resonansi optik Zeeman ΔM_J = +1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain impedansi dan faktor Q rongga gelombang mikro.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teori dasar transisi E1 dan M1 dengan presisi laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Menganggap orientasi B₁ relatif terhadap B₀ tidak memengaruhi aturan seleksi transisi M1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Resonansi Ganda Optik–Magnetik dan Pengukuran Presisi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana gabungan cahaya optik (E1) dan medan magnet RF (M1) memungkinkan pengukuran pemisahan Zeeman dan faktor-g melampaui batas Doppler.</p>
  <details>
  <summary><h3>A. Prinsip Resonansi Ganda Brossel–Bitter</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan teknik pengukuran struktur halus dan Zeeman tingkat tereksitasi menggunakan emisi fluoresensi terpolarisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan pola polarisasi cahaya fluoresensi saat frekuensi RF tepat menyamai pemisahan Zeeman.</p>
  <h4>Poin bahasan</h4><p>Pada eksperimen Brossel–Bitter (klasik pada tingkat Hg 6s6p ³P°_1), cahaya UV 253,7 nm terpolarisasi π secara selektif hanya memompa sublevel M_J = 0. Ketika medan RF menyamai ΔE_Z = g_J μ_B B, transisi M1 memindahkan atom ke M_J = ±1 sehingga cahaya fluoresensi yang semula murni π tiba-tiba memunculkan komponen σ! (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal resonansi optik pada ω_{RF} = g_J μ_B B / ℏ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai faktor-g Landé dari kemiringan grafik ω_{RF} versus B lalu bandingkan dengan nilai teoretis LS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Hg 6s6p ³P°_1 (L=1, S=1, J=1), teori LS memprediksi g_J = 1,500; eksperimen Brossel–Bitter mengukur g_J = 1,4838 (selisih kecil 1,1% membuktikan pencampuran ~3% dengan ¹P°_1 yang memiliki g_J = 1,00!). Latihan: Hitung persentase karakter ¹P°_1 |β|² dari g_J = (1 − |β|²)(1,5) + |β|²(1,0) = 1,4838.</p>
  <h4>Batas Cakupan</h4><p>Bukan membahas interferometri laser (dibatasi ke cabang Laser dan Optika Kuantum).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara luar biasa indah antara Buku 06 (pencampuran Hg) dan Buku 07 (efek Zeeman &amp; M1).</p>
  <h4>Kesalahan umum</h4><p>Mengira lebar garis Doppler uap merkuri membatasi resolusi pengukuran frekuensi RF (resolusi ditentukan lebar alami 1/2πτ!).</p>
  </details>
  <details>
  <summary><h3>B. Efek Hanle (Level-Crossing di Medan Nol)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tumpang tindih sublevel Zeeman di B = 0 memodulasi polarisasi cahaya terhambur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu hidup radiatif τ dari lebar kurva Lorentzian efek Hanle.</p>
  <h4>Poin bahasan</h4><p>Di medan magnet B = 0, semua sublevel M_J dari keadaan tereksitasi terdegenerasi sehingga mengalami interferensi koheren saat dieksitasi cahaya terpolarisasi linier. Ketika medan magnet dinaikkan, presesi Larmor memutar dipol emisi sehingga polarisasi cahaya berubah mengikuti kurva Lorentzian dengan setengah lebar B_{1/2} = ℏ / (2 g_J μ_B τ) (Foot, 2005, Bab 5 &amp; 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan setengah lebar Hanle B_{1/2} = ℏ / (2 g_J μ_B τ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai τ dari lebar B_{1/2} yang teramati pada grafik intensitas polarisasi terhadap medan magnet B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Hg ³P°_1 (g_J = 1,484, τ = 119 ns), diperoleh B_{1/2} ≈ 3,2×10⁻⁵ T (0,32 gauss!). Latihan: Hitung perkiraan B_{1/2} efek Hanle untuk tingkat Na 3p ²P°_{3/2} (g_J = 4/3, τ = 16,2 ns).</p>
  <h4>Batas Cakupan</h4><p>Efek level-crossing di medan tinggi (persilangan dua sublevel M_J berbeda dari tingkat hiperhalus berbeda) hanya disebut singkat.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alat ukur presisi waktu hidup atomik tanpa memerlukan laser pulsa ultra-cepat.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek Hanle membutuhkan medan magnet besar puluhan tesla seperti efek Paschen–Back.</p>
  </details>
  <details>
  <summary><h3>C. Resonansi Magnetik Optically Detected (ODMR) dan Magnetometer Atom</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aplikasi resonansi ganda optik–RF pada pengukuran medan magnet ultra-lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas pengukuran medan magnet dari rasio lebar garis terhadap g_J μ_B.</p>
  <h4>Poin bahasan</h4><p>Karena pergeseran frekuensi Zeeman sebanding dengan B (14 GHz/T × g_J), pengukuran resonansi optik–RF pada uap alkali (Rb, Cs, K) mampu mendeteksi perubahan medan magnet hingga skala femtotesla (10⁻¹⁵ T) untuk aplikasi biomedis (MEG otak) dan geofisika (Foot, 2005, Bab 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons magnetometer δB = h δν / (g_J μ_B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan frekuensi Δν untuk variasi medan magnet bumi (~50 μT) dan perubahan kecil 1 nT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g_J = 2, medan magnet bumi 50 μT menggeser resonansi sebesar 2 × 13,996 × 50×10⁻⁶ ≈ 1,40 MHz; perubahan 1 nT menggeser 28 Hz. Latihan: Hitung lebar garis maksimum yang diperlukan agar magnetometer alkali mencapai resolusi 10 pT.</p>
  <h4>Batas Cakupan</h4><p>Teknik sel anti-relaksasi dan rezim SERF (spin-exchange relaxation-free) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyajikan relevansi teknologi terkini efek Zeeman di luar spektroskopi laboratorium klasik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran pelebaran garis akibat tumbukan dinding sel atau gas buffer.</p>
  </details>
  <details>
  <summary><h3>D. Efek Ramsey: Pengukuran Berkas Atom Bebas Medan dan Berfasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua pulsa medan RF terpisah meningkatkan ketelitian pemisahan Zeeman dan hiperhalus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lebar pinggiran interferensi Ramsey dari waktu terbang T antar dua zona medan.</p>
  <h4>Poin bahasan</h4><p>Pada metode medan osilasi terpisah Ramsey, atom melintasi dua zona RF singkat yang dipisahkan waktu terbang bebas T. Interferensi gelombang kuantum menghasilkan pola pinggiran sangat tajam dengan lebar Δν ≈ 1 / (2T) — lebih sempit dan jauh lebih akurat dibanding metode Rabi satu zona (Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pinggiran Ramsey Δν = 1 / (2T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu terbang T = L / v untuk tabung berkas atom sepanjang 1 m dan kecepatan termal v = 250 m/s guna menaksir lebar garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan T = 4 ms, Δν_Ramsey ≈ 125 Hz (ketelitian ~10⁻⁸ terhadap frekuensi 9,19 GHz sesium!). Latihan: Mengapa memperlambat atom dengan pendinginan laser menjadi v = 2,5 m/s mampu mempertajam ketelitian Ramsey seratus kali lipat?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis derau tembakan kuantum (quantum projection noise).</p>
  <h4>Keterkaitan</h4><p>Menjembatani fisika Zeeman/M1 ke perancangan jam atom primer dunia.</p>
  <h4>Kesalahan umum</h4><p>Mengira lebar garis ditentukan oleh durasi pulsa RF singkat τ, bukan waktu evolusi bebas T.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sensitivitas Spektroskopi Optik vs RF terhadap Medan</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis batas praktis tiap metode pengukuran efek medan magnet pada rentang 10⁻⁹ T hingga 50 T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih instrumen pengukuran paling sesuai menurut besar medan magnet target.</p>
  <h4>Poin bahasan</h4><p>Untuk medan sangat kecil (nT–mT): magnetometer/ODMR/Hanle (resolusi MHz–Hz). Untuk medan laboratorium sedang (0,1–2 T): interferometer Fabry–Pérot / kisi resolusi tinggi pada triplet Lorentz atau pola D₁/D₂. Untuk medan ultra-kuat (10–100 T): spektroskopi Paschen–Back pulsa (Foot, 2005, Bab 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta rentang pengukuran 11 orde magnitudo medan magnet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tiga kasus (medan otak fT, magnet laboratorium 1 T, bintang katai putih 10³ T) dengan metode pengamatan yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengamatan bintik matahari (~0,3 T) paling efektif memakai polarimetri Zeeman garis besi optik, sedangkan pengujian pergeseran hiperhalus 0,05 T memakai metode RF. Latihan: Tentukan rentang medan di mana teknik Fabry–Pérot dan RF saling tumpang tindih.</p>
  <h4>Batas Cakupan</h4><p>Bukan membahas interferometri laser Mach–Zehnder/Sagnac.</p>
  <h4>Keterkaitan</h4><p>Memberikan panduan pemilihan instrumen terpadu di akhir paruh pertama buku.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kisi spektrometer optik biasa untuk mengukur variasi medan magnet bumi sebesar beberapa mikrotelsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transisi Zeeman pada Atom Dua Elektron dan Kopling Menengah (Hg I)</h2></summary>
<p><strong>Catatan:</strong> Menerapkan analisis medan magnet pada konfigurasi singlet–triplet dan menguji penyimpangan faktor-g akibat pencampuran spin-orbit.</p>
  <details>
  <summary><h3>A. Perbandingan Triplet ³P°_{0,1,2} pada Medan Lemah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor-g Landé ketiga sublevel ³P° untuk memprediksi pola pemisahan garis triplet tampak merkuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pola Zeeman untuk transisi 6s7s ³S_1 → 6s6p ³P°_{0,1,2} merkuri.</p>
  <h4>Poin bahasan</h4><p>Dalam aproksimasi LS: ³S_1 memiliki g = 2; ³P°_2 memiliki g = 3/2; ³P°_1 memiliki g = 3/2; ³P°_0 tidak terbelah (J=0). Karena g(³P°_1) = g(³P°_2) = 3/2, pola Zeeman garis 404,7 nm (³S_1 → ³P°_0) hanya berupa triplet (0, ±2 μ_B B) sedangkan 435,8 nm (³S_1 → ³P°_1) terbelah menjadi 6 komponen (Foot, 2005, Bab 5; NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor-g LS: g(³S_1)=2, g(³P°_1)=g(³P°_2)=3/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel pasangan M'_J → M_J untuk ketiga garis triplet tampak merkuri (404,7 nm, 435,8 nm, dan 546,1 nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada garis hijau 546,1 nm (³S_1 → ³P°_2), terdapat 9 komponen Zeeman yang terpisah simetris dengan rentang terlebar ±5/2 μ_B B! Latihan: Hitung jumlah komponen π dan σ pada garis biru merkuri 435,8 nm (³S_1 → ³P°_1).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek pencampuran kecil dengan ¹P°_1 pada orde pertama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung struktur term Buku 06 dengan pengamatan medan magnet Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh tiga garis triplet merkuri menghasilkan pola triplet Lorentz normal (3 garis).</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Faktor-g Akibat Pencampuran Kopling Menengah</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana pengukuran g_J secara akurat mengungkap komposisi fungsi gelombang atom berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien pencampuran singlet–triplet |β|² dari simpangan eksperimental faktor-g Landé.</p>
  <h4>Poin bahasan</h4><p>Karena keadaan nyata |³P°_1⟩_{aktual} = α|³P°_1⟩ + β|¹P°_1⟩, faktor-g terukur menjadi rata-rata berbobot: g_aktual = |α|² g(³P°_1) + |β|² g(¹P°_1) = 1,5(1−|β|²) + 1,0|β|². Aturan jumlah g tetap berlaku: g(³P°_1) + g(¹P°_1) = 2,500 eksak! (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan jumlah faktor-g: g(³P°_1) + g(¹P°_1) = 2,500.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai eksperimen g(³P°_1) = 1,4838 pada merkuri untuk memprediksi nilai g(¹P°_1) yang harusnya terukur (1,0162).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih 1,5000 − 1,4838 = 0,0162 langsung memberi |β|² = 0,0162 / 0,5 = 3,24%, cocok dengan laju emisi garis interkombinasi 253,7 nm! Latihan: Jika sebuah atom dua elektron memiliki g(³P°_1) = 1,45, hitung |β|² dan prediksi g(¹P°_1).</p>
  <h4>Batas Cakupan</h4><p>Koreksi diamagnetik orde sangat kecil dari inti tertutup diabaikan.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan betapa tajamnya efek Zeeman sebagai uji kemurnian model atomik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih 0,016 pada g_J merkuri hanya berupa galat instrumen eksperimen.</p>
  </details>
  <details>
  <summary><h3>C. Pengangkatan Aturan Seleksi ΔS = 0 di dalam Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana medan magnet mencampurkan tingkat ber-S sama/berbeda saat J tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kapan garis interkombinasi terlarang baru muncul di dalam medan magnet.</p>
  <h4>Poin bahasan</h4><p>Dalam medan magnet, operator H_Z = μ_B B (L_z + 2S_z) memiliki elemen matriks tak nol di antara dua keadaan yang memiliki L sama, M_L sama, M_S sama, namun *S berbeda* (seperti |³P_0⟩ dan |¹S_0⟩? Tidak: ⟨L,S'=0,M_L,0|S_z|L,S=1,M_L,0⟩ = 0! Yang tercampur ialah M_S = 0 antara S=0 dan S=1 bila L=L' dan M_L≠0, misalnya ³P_1 dengan ¹P_1!) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pencampuran Zeeman antar-term S=0 dan S=1 dengan J sama (ΔM_J = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi elemen matriks ⟨³P_1, M_J|L_z + 2S_z|¹P_1, M_J⟩ untuk membuktikan mengapa pencampuran terjadi hanya pada M_J = ±1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada M_J = 0, elemen matriks Zeeman antara ¹P_1 dan ³P_1 tepat lenyap; pencampuran muncul untuk M_J = ±1 (bergantung tanda B) sehingga pada medan kuat garis terlarang ³P_0 → ¹S_0 pun bisa terinduksi oleh pencampuran ³P_0 dengan ³P_1! Latihan: Jelaskan mengapa transisi jam strontium ³P°_0 → ¹S_0 dapat diaktifkan sedikit memakai medan magnet B statik.</p>
  <h4>Batas Cakupan</h4><p>Teknologi jam kisi optik strontium (magnetic-field-induced spectroscopy) hanya dibahas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mekanisme penting di balik aktifnya garis terlarang pada metrologi modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan magnet seragam hanya dapat menggeser posisi energi tanpa pernah mengubah intensitas transisi terlarang.</p>
  </details>
  <details>
  <summary><h3>D. Efek Zeeman pada Garis Interkombinasi 253,7 nm Merkuri</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembelahan paling populer untuk eksperimen resonansi ganda Brossel–Bitter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi ketiga komponen π dan σ± garis 253,7 nm Hg I dalam medan magnet lemah.</p>
  <h4>Poin bahasan</h4><p>Karena keadaan bawah 6s² ¹S_0 memiliki J=0 (tak terbelah) dan keadaan atas 6s6p ³P°_1 memiliki J=1 (g_J ≈ 1,484), garis 253,7 nm terbelah tepat menjadi 3 komponen simetris: 0 (π) dan ±1,484 μ_B B (σ±) — menyerupai triplet Lorentz namun berjarak hampir 1,5 kali lebih lebar! (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Triplet anomali 0, ±1,484 μ_B B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pemisahan frekuensi antara σ⁺ dan σ⁻ dalam medan B = 0,10 T (1.000 gauss).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Δν = 2 × 1,484 × 13,996 × 0,10 = 4,15 GHz (≈ 0,138 cm⁻¹). Latihan: Bandingkan lebar ini terhadap triplet Lorentz normal (S=0) pada medan magnet yang sama.</p>
  <h4>Batas Cakupan</h4><p>Struktur hiperhalus isotop ganjil ¹⁹⁹Hg dan ²⁰¹Hg dipisahkan ke analisis resolusi tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi langsung efek Zeeman pada dua garis paling terkenal Hg I.</p>
  <h4>Kesalahan umum</h4><p>Menyebut garis 253,7 nm sebagai Zeeman normal karena hanya memunculkan 3 garis.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Aturan Jumlah Faktor-g (g-Sum Rule)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan teorema umum yang menyederhanakan pemeriksaan faktor-g seluruh konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi tabel faktor-g LS maupun jj menggunakan invariansi trace matriks.</p>
  <h4>Poin bahasan</h4><p>Karena transformasi basis antara kopling LS dan jj bersifat uniter, jumlah seluruh faktor-g diagonal untuk semua level dengan nilai J yang *sama* di dalam satu konfigurasi atom selalu tetap (invariant), tidak bergantung pada kekuatan spin-orbit! (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan jumlah Pauli g-sum: Σ_{J tetap} g_J = konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji invariansi trace Σ g_J untuk level J = 1 konfigurasi sp pada batas LS murni (1,5 + 1,0 = 2,5) dibandingkan batas jj murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konfigurasi sp dalam kopling jj, dua level J=1 adalah (1/2, 1/2)_1 (g = 4/3) dan (1/2, 3/2)_1 (g = 7/6). Jumlahnya: 4/3 + 7/6 = 8/6 + 7/6 = 15/6 = 2,500 eksak! Latihan: Verifikasi aturan g-sum untuk ketiga level J = 2 pada konfigurasi p² (³P_2, ¹D_2) antara batas LS dan jj.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku selama interaksi antar-konfigurasi berbeda dapat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup matematis anggun untuk efek Zeeman pada atom banyak elektron.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai Σ g_J ketika kopling berubah dari LS ke jj.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efek Zeeman dalam Medan Listrik–Magnet Campuran (Medan Silang)</h2></summary>
<p><strong>Catatan:</strong> Mengkaji perilaku spektrum ketika atom terpapar medan listrik E dan medan magnet B secara bersamaan.</p>
  <details>
  <summary><h3>A. Medan Sejajar (E ∥ B): Tetapnya Simetri Sumbu z</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus sederhana saat kedua medan menunjuk ke arah yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi total atomik di dalam medan sejajar E ∥ B sebagai fungsi M_J.</p>
  <h4>Poin bahasan</h4><p>Bila E ∥ B ∥ ẑ, baik H_Z maupun H_S bersifat diagonal terhadap M_J sehingga bilangan kuantum M_J tetap eksak. Pada atom non-hidrogen (efek Stark kuadratik), kedua pergeseran tinggal dijumlahkan: ΔE = g_J μ_B B M_J − ½ α_s E² − ½ α_t E² f(J, M_J) (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi linier Zeeman + kuadratik Stark.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda relatif pergeseran M_J = +J dan −J ketika medan E menaikkan atau menurunkan energi rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atom alkali, degenerasi ±M_J yang masih bertahan pada efek Stark murni langsung diangkat begitu medan magnet sejajar B dinyalakan. Latihan: Gambarkan skema energi tingkat J = 3/2 dalam medan E ∥ B tetap.</p>
  <h4>Batas Cakupan</h4><p>Kasus hidrogen terdegenerasi (Stark linier + Zeeman) dibahas pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar eksperimen pengukuran momen dipol listrik permanen (EDM) elektron.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan sejajar E dan B tetap mempertahankan simetri pembalikan waktu.</p>
  </details>
  <details>
  <summary><h3>B. Medan Silang (E ⊥ B): Pemecahan Simetri Rotasi dan Pencampuran M_J</h3></summary>
  <p><strong>Catatan:</strong> Membedah rusaknya kekekalan M_J saat kedua medan membentuk sudut siku-siku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan elemen matriks H_S dalam basis sumbu kuantisasi B untuk menunjukkan pencampuran ΔM_J = ±1.</p>
  <h4>Poin bahasan</h4><p>Jika B sepanjang ẑ dan E sepanjang x̂, maka H_S = e E x menghubungkan keadaan dengan ΔM_J = ±1. Untuk subkulit n=2 hidrogen tanpa struktur halus, eigen energi analitis tepat sama dengan kombinasi kuadratur vektor: ΔE = ±√[(μ_B B)² + (3 e a₀ E)²] (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi vektor energi medan silang: Ω_eff = √(ω_L² + ω_S²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai eigen pada tiga batas: E = 0 (Zeeman murni), B = 0 (Stark murni), dan μ_B B = 3 e a₀ E (medan silang setara).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat μ_B B = 3 e a₀ E pada n=2 hidrogen, kedua suku berkontribusi sama besar sehingga pergeseran energi √2 kali lebih lebar dibandingkan satu medan saja. Latihan: Hitung perbandingan kekuatan E/B (dalam V/m per tesla) agar pergeseran Stark dan Zeeman pada n=2 hidrogen tepat sama besar.</p>
  <h4>Batas Cakupan</h4><p>Dinamika chaos klasik atom hidrogen Rydberg dalam medan silang berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan transisi mulus antara efek Zeeman dan efek Stark.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan pergeseran energi E dan B secara skalar langsung (ΔE = ΔE_Z + ΔE_S) ketika kedua medan saling tegak lurus.</p>
  </details>
  <details>
  <summary><h3>C. Efek Stark Gerak (Motional Stark Effect) pada Berkas Atom Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana atom netral yang bergerak menembus medan magnet merasakan medan listrik efektif E_m = v × B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar medan listrik gerak E_m = v × B untuk berkas atom cepat dalam plasma fusi atau akselerator.</p>
  <h4>Poin bahasan</h4><p>Sesuai transformasi Lorentz relativistik, atom berkecepatan v melintasi medan magnet B merasakan medan listrik efektif di kerangka diamnya sebesar E_m = v × B (tegak lurus B!). Pada berkas deuterium cepat (v ~ 3×10⁶ m/s) di tokamak (B ~ 5 T), E_m mencapai 15 MV/m — menghasilkan pembelahan Stark linier yang sangat lebar (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan gerak Lorentz E_m = v × B (V/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung besar E_m = v B sin θ untuk berkas hidrogen atau deuterium berkecepatan 10⁶ m/s dalam medan magnet 3 T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada v = 2×10⁶ m/s, B = 4 T, θ = 90°, E_m = 8×10⁶ V/m (80 kV/cm), yang membelah garis Balmer-α sejauh beberapa nanometer! Latihan: Hitung energi kinetik atom hidrogen (dalam keV) yang bergerak pada kecepatan 2×10⁶ m/s.</p>
  <h4>Batas Cakupan</h4><p>Detail rekonstruksi profil medan magnet poloidal tokamak dibahas pada Fisika Plasma.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu penerapan spektakuler efek Stark linier pada teknologi energi fusi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap atom netral yang bergerak di dalam medan magnet murni tidak akan pernah merasakan medan listrik.</p>
  </details>
  <details>
  <summary><h3>D. Pembatalan Efek Stark dan Pencarian Momen Dipol Listrik Elektron (EDM)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan bagaimana batas atas EDM elektron diukur menggunakan pergeseran frekuensi dalam medan sejajar E ∥ B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran Stark kuadratik (genap terhadap pembalikan E) dari sinyal EDM sejajar medan (ganjil terhadap pembalikan E).</p>
  <h4>Poin bahasan</h4><p>Apabila elektron memiliki EDM permanen d_e, interaksi −d_e · E menghasilkan pergeseran energi linier yang berubah tanda saat arah E dibalik relatif terhadap B (Δν_{EDM} = 2 d_e E_{eff} / h). Sebaliknya, efek Stark kuadratik tetap identik saat E dibalik sehingga dapat disaring bersih (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal selisih Δν = ν(E↑↑B) − ν(E↑↓B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan operasi pembalikan arah medan E → −E untuk memisahkan suku ganjil (EDM) dari suku genap (Stark kuadratik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batas eksperimen modern membatasi |d_e| kurang dari ~10⁻²⁹ e·cm—hampir setara menimbang bola bermassa selisih sehelai rambut dibanding bumi! Latihan: Jelaskan mengapa eksperimen EDM lebih menyukai molekul polar berat dibanding atom bebas.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pelanggaran simetri CP dalam Model Standar berada di Fisika Partikel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori medan luar sederhana menuju batas terdepan fisika fundamental.</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran Stark kuadratik ikut berbalik tanda ketika polaritas pelat kapasitor dibalik.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Fasa Kualitatif Regim Dominasi E versus B</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ruang parameter (E, B) menjadi empat wilayah perilaku spektrum atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sifat dominan spektrum (Zeeman, Paschen–Back, Stark kuadratik, Stark linier) dari pasangan angka (E, B).</p>
  <h4>Poin bahasan</h4><p>Peta dua sumbu (log B, log E) dibagi oleh tiga garis batas: (1) μ_B B = ΔE_{SO} (Zeeman vs Paschen–Back), (2) ½ α₀ E² = μ_B B (Stark kuadratik vs Zeeman), dan (3) 3 e a₀ E = ΔE_L (Stark linier hidrogen) (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat wilayah ruang parameter (E, B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot posisi tiga lingkungan nyata pada diagram: laboratorium bumi (1 T, 1 kV/cm), plasma padat (0 T, 100 kV/cm), dan bintang katai putih (10³ T, 10 kV/cm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atmosfer tokamak dengan berkas cepat, motional Stark (100 kV/cm) menyaingi bahkan mengungguli pembelahan Zeeman struktur halus. Latihan: Tentukan batas medan E di mana pergeseran Stark kuadratik natrium 3s tepat menyamai pergeseran Zeeman di medan 1 T.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan medan osilasi laser AC pada peta statik ini.</p>
  <h4>Keterkaitan</h4><p>Menyajikan panduan cepat sebelum memasuki bab medan osilasi (AC Stark) dan atom Rydberg.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa transisi batas antara dominasi E dan B sangat bergantung pada nilai n (ukuran atom).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Efek AC Stark (Light Shift) dan Interaksi Atom dengan Cahaya Kuat</h2></summary>
<p><strong>Catatan:</strong> Memperluas konsep efek Stark statik menuju medan listrik bolak-balik berfrekuensi optik (laser) yang memicu pergeseran energi bergantung detuning.</p>
  <details>
  <summary><h3>A. Mekanisme Efek AC Stark pada Atom Dua Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pergeseran energi level bawah dan atas akibat medan listrik osilasi E(t) = E₀ cos(ωt).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar dan tanda pergeseran AC Stark dari frekuensi Rabi Ω dan detuning Δ.</p>
  <h4>Poin bahasan</h4><p>Dalam aproksimasi gelombang berputar (RWA) pada rezim detuning besar (|Δ| ≫ Ω), interaksi dipol cahaya menggeser kedua tingkat atom berlawanan arah sebesar ΔE_AC = ± ℏ Ω² / (4 Δ), di mana Δ = ω_laser − ω₀ (Foot, 2005, Bab 7 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Rabi Ω = |⟨e|d·E₀|g⟩|/ℏ, detuning Δ = ω_L − ω₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda detuning: red-detuned (Δ kurang dari 0) menurunkan energi keadaan dasar (gaya tarik ke intensitas tinggi!); blue-detuned (Δ lebih dari 0) menaikkan energi keadaan dasar (gaya tolak!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laser inframerah CO₂ atau Nd:YAG (1.064 nm, jauh red-detuned dari transisi 589 nm Na) menciptakan sumur potensial tarik yang menjebak atom netral (optical dipole trap). Latihan: Tentukan tanda pergeseran energi keadaan dasar bila frekuensi laser sedikit *di atas* frekuensi resonansi atom.</p>
  <h4>Batas Cakupan</h4><p>Pendinginan laser Doppler dan Sisyphus tidak dibahas penuh (dibatasi ke cabang Laser dan Optika Kuantum).</p>
  <h4>Keterkaitan</h4><p>Menjembatani efek Stark statik ke perangkap optik modern fisika atom.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek AC Stark selalu menurunkan energi keadaan dasar seperti efek Stark DC.</p>
  </details>
  <details>
  <summary><h3>B. Polarisabilitas Dinamik α(ω) dan Panjang Gelombang Sihir (Magic Wavelength)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana respons polarisabilitas atom berubah tajam di dekat resonansi dan mendekati nol di antara dua resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara menghilangkan pergeseran AC Stark diferensial pada transisi jam atom.</p>
  <h4>Poin bahasan</h4><p>Polarisabilitas dinamik α(ω) mengikuti kurva dispersi yang meledak di setiap frekuensi resonansi ω_k. Pada jam kisi optik (optical lattice clock), dipilih panjang gelombang laser khusus (magic wavelength λ_m) di mana α_atas(λ_m) = α_bawah(λ_m) sehingga pergeseran frekuensi transisi jam tepat saling meniadakan (Foot, 2005, Bab 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat magic wavelength: α_e(λ_m) = α_g(λ_m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva α_g(ω) dan α_e(ω) untuk mengidentifikasi titik potong magic wavelength.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jam atom kisi optik strontium (⁸⁷Sr), panjang gelombang sihirnya terletak di λ_m ≈ 813,4 nm sehingga jebakan optik tidak merusak akurasi frekuensi jam 10⁻¹⁸! Latihan: Mengapa perubahan intensitas laser tidak lagi menggeser frekuensi transisi jam ketika beroperasi tepat pada λ_m?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek hiperpolarisabilitas orde keempat kisi optik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan paling presisi efek AC Stark dalam metrologi abad ke-21.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai polarisabilitas statik α₀ (DC) untuk memperkirakan pergeseran AC Stark di dekat resonansi optik.</p>
  </details>
  <details>
  <summary><h3>C. Pembelahan Autler–Townes pada Resonansi Kuat</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kasus khusus ketika frekuensi laser tepat berada di resonansi (Δ = 0) dan intensitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak doublet Autler–Townes Δω = Ω dari intensitas laser penggerak.</p>
  <h4>Poin bahasan</h4><p>Saat laser kuat mendorong satu transisi pada resonansi tepat (Δ = 0), masing-masing tingkat terpecah menjadi sepasang keadaan terbungkus foton (dressed states) yang terpisah oleh tepat frekuensi Rabi Ω (Foot, 2005, Bab 7 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan Autler–Townes = ℏΩ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Ω dari intensitas laser I dan kekuatan dipol d menggunakan Ω = (d/ℏ)√(2I / (ε₀ c)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila laser pemompa kuat mengunci dua tingkat dengan Ω = 2π × 100 MHz, spektroskopi probe ke tingkat ketiga akan menampilkan dua puncak terpisah tepat 100 MHz (pengukuran langsung momen dipol transisi!). Latihan: Jelaskan perbedaan fisis antara doublet Autler–Townes dan pembelahan Zeeman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena Electromagnetically Induced Transparency (EIT) penuh.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan analogi langsung efek Stark linier statik terhadap medan cahaya resonan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus pergeseran ΔE = ℏΩ²/(4Δ) tepat pada Δ = 0 (menyebabkan pembagian dengan nol!).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Efek Stark DC versus AC Stark</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan ciri utama medan listrik statik dan medan cahaya optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda pergeseran, selektivitas resonansi, dan arah gaya antara kedua efek.</p>
  <h4>Poin bahasan</h4><p>Stark DC (ω=0): selalu menurunkan energi keadaan dasar, berlaku non-resonan bagi seluruh atom, tidak mengalami peluruhan foton. AC Stark (ω_L): tanda bergantung detuning (red vs blue), mengalami resonansi kuat di dekat ω₀, disertai hamburan foton spontan sebanding (Ω/Δ)² Γ (Foot, 2005, Bab 7 &amp; 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio hamburan spontan terhadap kedalaman sumur ∝ Γ / |Δ|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keuntungan memakai detuning besar (far-off-resonance trap) untuk menekan pemanasan hamburan spontan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbesar detuning 10× sambil mempertahankan kedalaman sumur (menaikkan intensitas 10×) memangkas laju hamburan spontan sebesar 10×! Latihan: Hitung mengapa perangkap optik Nd:YAG 1.064 nm memiliki waktu koherensi atom jauh lebih lama daripada perangkap detuning dekat.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada interaksi satu atom; tidak membahas pendinginan kolektif kavitas optik.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan efek medan osilasi tanpa melanggar batas cakupan interferometri laser.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kedalaman sumur optik dengan laju hamburan foton spontan.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Terhadap Interferometri Laser dan Optika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan garis batas tegas agar Buku 07 tidak tumpang tindih dengan seri Laser dan Optika Kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali topik optika laser mana yang sengaja diserahkan ke cabang lanjutan.</p>
  <h4>Poin bahasan</h4><p>Buku ini membatasi pembahasan AC Stark pada model atom dua tingkat semi-klasik (pergeseran energi, magic wavelength, Autler–Townes). Interferometri atom berbasis pulsa Bragg/Raman, laser terkunci-moda, pemampatan cahaya (squeezed light), dan rongga optik kuantum berada sepenuhnya di cabang Laser dan Optika Kuantum (Foot, 2005, Bab 7; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas disiplin: respons energi atom (Buku 07) vs interferometri &amp; QED rongga (Laser/Optika Kuantum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan tiga fenomena (pergeseran Zeeman, magic wavelength, interferometer Mach–Zehnder) sesuai cabang bukunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analisis pemisahan frekuensi doublet Autler–Townes termasuk Buku 07; desain cermin kavitas interferometer laser termasuk Laser dan Optika Kuantum. Latihan: Sebutkan satu prasyarat dari Buku 07 yang dibutuhkan untuk memahami pendinginan Sisyphus.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat persamaan Maxwell rongga kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan batas cakupan yang tercantum pada judul dan pengantar buku.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan bab panjang rekayasa laser interferometri di dalam buku Atom dalam Medan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Atom Rydberg dan Efek Diamagnetik Kuadratik dalam Medan Kuat</h2></summary>
<p><strong>Catatan:</strong> Mengkaji respons ekstrem atom berbilangan kuantum utama besar (n ≫ 1) terhadap medan magnet maupun medan listrik.</p>
  <details>
  <summary><h3>A. Penskalaan Ekstrem Atom Rydberg Terhadap n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa atom Rydberg (n ~ 30–100) ratusan hingga jutaan kali lebih peka terhadap medan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penskalaan jari-jari, momen dipol, polarisabilitas, dan celah energi sebagai pangkat n.</p>
  <h4>Poin bahasan</h4><p>Pada atom Rydberg: jari-jari ⟨r⟩ ∝ n², celah energi antar-kulit ΔE_n ∝ n⁻³, momen dipol listrik d ∝ n², polarisabilitas listrik α₀ ∝ n⁷, dan ambang medan ionisasi listrik E_ion ∝ n⁻⁴ (Foot, 2005, Bab 4 &amp; 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum penskalaan: ⟨r⟩ ∝ n², α₀ ∝ n⁷, E_ion ∝ n⁻⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai polarisabilitas dan jari-jari atom pada n=50 terhadap keadaan dasar n=1 (50⁷ = 7,8×10¹¹ kali lebih polarisabel!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atom natrium Rydberg n=50 berdiameter ~0,26 μm (menyaingi ukuran bakteri kecil!) dan dapat terionisasi oleh medan listrik sangat lemah ~45 V/cm! Latihan: Berapa kali lebih besar pergeseran Stark kuadratik pada n=40 dibandingkan n=20?</p>
  <h4>Batas Cakupan</h4><p>Interaksi blokade Rydberg antar dua atom (komputasi kuantum) dibahas sebagai topik pengantar terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Stark dan Zeeman dengan eksperimen paling dramatis fisika atom.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom Rydberg masih tetap terlindungi dari medan listrik liar ruang laboratorium biasa.</p>
  </details>
  <details>
  <summary><h3>B. Peta Stark Manifold dan Persilangan Tingkat (Avoided Crossing) Atom Rydberg</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kipas garis energi Stark linier dari keadaan l tinggi yang menabrak keadaan s, p, d berdefek kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pola kipas Stark dan ambang medan Inglis–Teller saat dua kulit n dan n+1 bertemu.</p>
  <h4>Poin bahasan</h4><p>Pada atom alkali Rydberg, keadaan l ≥ 3 memiliki defek kuantum hampir nol sehingga langsung membentuk kipas Stark linier terdegenerasi. Saat medan dinaikkan, garis ekstrem terbawah dari kulit n+1 bertemu garis teratas kulit n pada batas Inglis–Teller E_{IT} ≈ 1 / (3 n⁵) (satuan atom) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan Inglis–Teller E_{IT} = 1 / (3 n⁵) a.u. (1 a.u. = 5,14×10⁹ V/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai medan listrik Inglis–Teller (dalam V/cm) untuk n = 20 dan n = 40.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n=30, E_{IT} = 5,14×10⁹ / (3 × 30⁵) ≈ 70 V/cm — jauh di bawah ambang ionisasi klasik (~370 V/cm)! Latihan: Hitung nilai E_{IT} untuk n = 50.</p>
  <h4>Batas Cakupan</h4><p>Metode penyelesaian matriks Hamiltonian ribuan tingkat pada n = 100 hanya dibahas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat klasik pengukur medan listrik liar di dalam ruang vakum eksperimen fisika atom.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pergeseran Stark pada keadaan s dan p atom alkali Rydberg juga langsung linier di medan sangat kecil.</p>
  </details>
  <details>
  <summary><h3>C. Efek Diamagnetik Kuadratik dalam Medan Magnet Kuat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suku Hamiltonian diamagnetik (e²B² / 8m_e)(x² + y²) yang mendominasi pada n besar atau B sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapan suku diamagnetik B² melampaui suku paramagnetik Zeeman/Paschen–Back B.</p>
  <h4>Poin bahasan</h4><p>Selain suku linier μ_B B(L_z+2S_z), Hamiltonian lengkap elektron dalam medan magnet memiliki suku diamagnetik kuadratik H_{dia} = [e² B² / (8 m_e)] r² sin² θ. Karena ⟨r²⟩ ∝ n⁴, pada atom Rydberg atau katai putih suku H_{dia} mampu menyaingi jarak antar kulit n⁻³ sehingga rasio H_{dia}/ΔE_n ∝ n⁷ B² (Foot, 2005, Bab 5; Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku diamagnetik H_{dia} = (e²B²/8m_e)(x²+y²), penskalaan ∝ n⁴ B².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi suku diamagnetik terhadap energi paramagnetik μ_B B untuk n=1 versus n=40 pada medan B = 5 T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada n=1 dalam B=5 T, H_{dia}/H_Z ≈ 10⁻⁶ (terabaikan!). Namun pada n=40 dalam B=5 T, energi diamagnetik melonjak (40⁴ = 2,56×10⁶×) sehingga mendominasi penuh dan menghasilkan spektrum kuasi-Landau! Latihan: Tentukan nilai n di mana H_{dia} mulai menyamai 1% dari jarak kulit ΔE_n pada medan 2 T.</p>
  <h4>Batas Cakupan</h4><p>Kajian orbit klasik periodik dan quantum chaos diamagnetik tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis medan magnet lengkap melampaui batas orde pertama Zeeman dan Paschen–Back.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan efek diamagnetik kuadratik selalu terlalu kecil untuk diamati pada semua atom di laboratorium.</p>
  </details>
  <details>
  <summary><h3>D. Medan Magnet Astrofisika: Bintik Matahari dan Katai Putih</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penerapan nyata efek Zeeman, Paschen–Back, dan diamagnetik dalam astronomi observasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar medan magnet permukaan bintang dari lebar pembelahan garis spektral.</p>
  <h4>Poin bahasan</h4><p>Bintik matahari memiliki B ≈ 0,1–0,4 T (diukur dari pembelahan Zeeman garis Fe I tampak); bintang Ap magnetik mencapai 0,1–3 T (Paschen–Back garis ringan); sedangkan bintang katai putih magnetik mencapai 10–10⁵ T sehingga menampakkan efek diamagnetik kuadratik kuat pada deret Balmer hidrogen! (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi medan astrofisika: matahari (0,3 T), Ap (1 T), katai putih (10⁴ T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pembelahan panjang gelombang garis Fe I 525,0 nm (g_eff = 3,0) di dalam bintik matahari bermedan B = 0,25 T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Δν̃ = 3,0 × 0,4669 × 0,25 = 0,35 cm⁻¹ → Δλ = (525×10⁻⁷)² × 0,35 ≈ 0,0096 nm (terukur jelas dengan spektrograf surya beresolusi tinggi!). Latihan: Jelaskan mengapa pada katai putih bermedan 10⁴ T garis Balmer bergeser jauh ke biru (akibat pergeseran diamagnetik kuadratik positif!).</p>
  <h4>Batas Cakupan</h4><p>Proses polarisasi siklotron bintang neutron melampaui batas non-relativistik buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan jangkauan universal mekanika kuantum atomik dari laboratorium bumi hingga astrofisika ekstrem.</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran diamagnetik kuadratik menurunkan energi tingkat seperti efek Stark kuadratik (sebenarnya H_{dia} selalu bernilai *positif* sehingga menggeser tingkat ke atas!).</p>
  </details>
  <details>
  <summary><h3>E. Ionisasi Medan Selektif (SSFI) untuk Deteksi Atom Rydberg</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik membaca keadaan kuantum n atom Rydberg menggunakan tanjakan medan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tegangan kritis ionisasi untuk memisahkan dua keadaan n berdekatan.</p>
  <h4>Poin bahasan</h4><p>Dengan menaikkan medan listrik E(t) secara linier terhadap waktu pada pasangan pelat elektroda, atom pada kulit n+1 akan terionisasi lebih awal (karena E_ion ∝ n⁻⁴) dibandingkan kulit n. Sinyal arus elektron terdeteksi pada waktu berbeda sehingga memetakan populasi tiap tingkat secara efisien (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang ionisasi klasik E_ion ≈ 1 / (16 n⁴) a.u. (≈ 3,21×10⁸ / n⁴ V/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beda medan ionisasi antara n = 30 dan n = 31 menggunakan rumus 3,21×10⁸ / n⁴ V/cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E_ion(30) ≈ 396 V/cm dan E_ion(31) ≈ 348 V/cm (selisih 48 V/cm sangat mudah dipisahkan!). Latihan: Berapa medan ionisasi untuk memisahkan n = 50 dari n = 51?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rangkaian pembangkit pulsa tegangan tinggi detektor MCP.</p>
  <h4>Keterkaitan</h4><p>Menyediakan aplikasi langsung konsep batas kestabilan efek Stark.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan tanjakan konstan tanpa memperhitungkan sifat adiabatik vs diabatik lintasan avoided crossing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sintesis Menyeluruh: Diagnosis Spektrum dan Batas Teori</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh teori Zeeman, Paschen–Back, Stark, dan aturan seleksi E1/M1 ke dalam panduan diagnostik siap pakai.</p>
  <details>
  <summary><h3>A. Kunci Identifikasi Cepat: Membedakan Efek Zeeman vs Stark di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pohon keputusan praktis untuk mengklasifikasikan pembelahan garis spektral yang tak dikenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu pembelahan garis disebabkan oleh medan B atau E menggunakan empat uji fisis.</p>
  <h4>Poin bahasan</h4><p>Empat uji penentu: (1) Polarisasi longitudinal (sirkular σ⁺/σ⁻ → medan B; tak terpolarisasi → medan E), (2) Degenerasi ±M_J (jumlah garis genap/penuh → medan B; berkurang separuh karena ±M_J bertumpuk → medan E), (3) Penskalaan terhadap kuat medan (linier ∝ B → Zeeman; kuadratik ∝ E² → Stark atom umum; linier ∝ E → H n≥2), (4) Kemunculan garis terlarang paritas (muncul → medan E) (Foot, 2005, Bab 5 &amp; 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks diagnosis 4 kriteria B vs E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan keempat uji terhadap dua kasus data spektral laboratorium untuk memastikan identitas medan penyebabnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah garis atom alkali terpecah menjadi 2 komponen ganda berjarak sebanding E² tanpa polarisasi sirkular pada sumbu pengamatan → pasti efek Stark kuadratik! Latihan: Mengapa garis triplet normal S=0 di medan B tidak menunjukkan garis terlarang paritas baru?</p>
  <h4>Batas Cakupan</h4><p>Kasus medan silang E ⊥ B diuji melalui analisis sudut sumbu polarisasi gabungan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan teoretis buku dalam satu alat diagnostik cepat.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan jumlah garis (misal 'lebih dari 3 garis berarti Zeeman anomali') tanpa memeriksa polarisasi dan penskalaan.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Perbandingan Lima Rezim Utama Atom dalam Medan</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan Zeeman normal, Zeeman anomali, Paschen–Back, Stark linier, dan Stark kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan Hamiltonian, basis baik, hukum penskalaan, aturan seleksi, dan contoh kanonik kelima rezim.</p>
  <h4>Poin bahasan</h4><p>Perbandingan lima kolom meliputi: (1) Zeeman normal (S=0, basis |L,M_L⟩, ΔE = μ_B B M_L, Cd 643,8 nm), (2) Zeeman anomali (S≠0, |L,S,J,M_J⟩, g_J μ_B B M_J, Na D₁/D₂), (3) Paschen–Back (μ_B B ≫ ΔE_{SO}, |L,S,M_L,M_S⟩, μ_B B(M_L+2M_S)+AM_LM_S, Li 2p pada 5 T), (4) Stark linier (degenerasi l, koordinat parabolik, ±(3/2)ea₀En(n₁−n₂), H n=2), (5) Stark kuadratik (non-degenerat, −½αE², Na 3s/3p) (Foot, 2005, Bab 5 &amp; 7; Bransden &amp; Joachain, 2003, Bab 6 &amp; 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks perbandingan 5 rezim × 5 atribut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks perbandingan untuk memvalidasi konsistensi seluruh perhitungan pada contoh-contoh sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hanya Paschen–Back dan Zeeman normal yang mengembalikan struktur spektrum ke tiga komponen utama (triplet Lorentz). Latihan: Sebutkan dua rezim yang mempertahankan basis |J, M_J⟩ sebagai bilangan kuantum yang baik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek hiperhalus kuat atau diamagnetik ultra-tinggi pada tabel ringkas 5 baris ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan ikhtisar satu halaman seluruh isi Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aturan seleksi ΔM_S = 0 (Paschen–Back) ke dalam rezim Zeeman lemah.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Menghindari Kesalahan Hitung Umum dalam Zeeman dan Stark</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tujuh jebakan perhitungan yang paling kerap menurunkan akurasi mahasiswa dan peneliti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit ulang hasil perhitungan medan luarnya sebelum dipublikasikan.</p>
  <h4>Poin bahasan</h4><p>Tujuh jebakan: (1) tertukar μ_B/h (14,0 GHz/T) dengan μ_B/ℏ, (2) memakai g_J = 1 untuk atom S≠0, (3) lupa tanda negatif pada Stark kuadratik keadaan dasar, (4) mengabaikan pergeseran Lamb pada H n=2 medan rendah, (5) memakai rumus E = ΔE_Z + ΔE_S skalar saat E ⊥ B, (6) membiarkan M=0 → 0 aktif saat ΔJ = 0, (7) mengabaikan konversi satuan a₀³ ke SI (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar audit 7 galat klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit tujuh titik terhadap satu lembar soal komprehensif Zeeman dan Stark.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan faktor 2π karena tertukar μ_B/h vs μ_B/ℏ selalu langsung terbaca bila dilakukan uji besaran (1 tesla ≈ 14 GHz untuk g=1). Latihan: Tunjukkan cara mengecek dimensi SI dari satuan polarisabilitas C·m²/V.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada galat fisika atom dasar.</p>
  <h4>Keterkaitan</h4><p>Memastikan kehandalan teknis seluruh pembaca Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai nilai numerik dalam satuan campur (eV dan GHz) tanpa konversi konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Rujukan Primer dan Jembatan ke Buku Lanjutan Seri Fisika Atom</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 07 dengan memetakan rujukan baku serta kelanjutan menuju spektroskopi atom dan fisika laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri sumber primer untuk memperdalam topik transisi atom, pendinginan laser, dan atom berat.</p>
  <h4>Poin bahasan</h4><p>Tiga rujukan tulang punggung: Foot (2005) untuk intuisi eksperimental Zeeman, Brossel–Bitter, Hanle, dan AC Stark; Bransden &amp; Joachain (2003) untuk penurunan teori gangguan Stark parabolik, kopling menengah, dan diamagnetik; serta NIST ASD (2024) untuk nilai akurat energi tingkat, struktur halus, dan panjang gelombang acuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan seri: Buku 05 (Konfigurasi) → Buku 06 (Term/Grotrian) → Buku 07 (Medan Luar) → Spektroskopi / Optika Kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan materi lanjutan yang paling relevan bagi target riset pembaca (metrologi jam atom, astrofisika bintang bermedan kuat, atau atom Rydberg).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembaca yang fokus pada perangkap optik dan pendinginan atom dapat melanjutkan ke Optika Kuantum menggunakan bekal AC Stark Bab 16. Latihan: Susun rencana belajar singkat menghubungkan konsep magic wavelength dengan jam kisi optik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan daftar pustaka ekstensif artikel jurnal terkhusus di luar cakupan buku teks.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan seluruh rangkaian Buku 07 secara utuh dan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke penelitian interferometri atom tanpa menguasai aturan seleksi π/σ dan pergeseran AC Stark.</p>
  </details>
  <details>
  <summary><h3>E. Proyek Evaluasi Akhir: Analisis Spektrum Medan Lengkap Na I dan Cd I</h3></summary>
  <p><strong>Catatan:</strong> Memberikan tugas akhir integratif yang menggabungkan Zeeman normal, Zeeman anomali, Paschen–Back, dan Stark kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan paket analisis komprehensif dua unsur nyata dari perhitungan hingga interpretasi eksperimen.</p>
  <h4>Poin bahasan</h4><p>Proyek akhir menuntut perhitungan: (a) pola Zeeman normal garis merah Cd I 643,8 nm pada B = 1,2 T beserta daya pisah interferometer minimum, (b) pola lengkap 4+6 garis Zeeman anomali D₁ dan D₂ Na I pada B = 0,8 T beserta rasio intensitasnya, (c) medan kritis Paschen–Back Na 3p (B_c ≈ 37 T), dan (d) pergeseran Stark kuadratik D₁ Na pada E = 50 kV/cm (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Proyek empat bagian terintegrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan keempat bagian secara berurutan, lalu periksa hasil menggunakan daftar audit Bab 18.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di bagian (a), daya pisah minimum Cd I 643,8 nm pada 1,2 T adalah ~27.800. Latihan: Bandingkan besar pergeseran energi pada bagian (b) dan (d) dalam satuan MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan akses laboratorium fisik atau simulasi numerik skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur keberhasilan pencapaian seluruh tujuan belajar Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan perhitungan numerik tanpa menyertakan deskripsi polarisasi (π vs σ±) dari masing-masing komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Efek Zeeman pada Struktur Hiperhalus di Medan Lemah</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pembelahan sublevel M_F dalam medan magnet sangat lemah ketika kopling I·J masih utuh.</p>
  <details>
  <summary><h3>A. Faktor-g Hiperhalus g_F dan Pergeseran ΔE = g_F μ_B B M_F</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor-g efektif g_F dari penggabungan momen magnetik elektron dan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor-g hiperhalus g_F untuk keadaan dasar atom alkali ²S_{1/2}.</p>
  <h4>Poin bahasan</h4><p>Pada medan sangat lemah (μ_B B jauh lebih kecil dari ΔE_{HF}), I dan J memprosesi di sekitar F = I + J. Karena momen magnetik inti ~1.836 kali lebih kecil dari μ_B, faktor-g hiperhalus tereduksi menjadi g_F ≈ g_J [F(F+1) + J(J+1) − I(I+1)] / [2F(F+1)] (Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor-g hiperhalus g_F, pergeseran ΔE = g_F μ_B B M_F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi (I, J, F, g_J) untuk tingkat F = I+1/2 dan F = I−1/2 guna membuktikan keduanya memiliki tanda g_F berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ²³Na (I=3/2, J=1/2, g_J=2): tingkat F=2 memiliki g_F = +1/2 (+7,0 MHz/mT) dan F=1 memiliki g_F = −1/2 (−7,0 MHz/mT). Latihan: Hitung nilai g_F kedua tingkat hiperhalus keadaan dasar ⁸⁷Rb (I=3/2) dan ¹³³Cs (I=7/2).</p>
  <h4>Batas Cakupan</h4><p>Suku kecil momen magnetik inti g_I (m_e/m_p) diabaikan pada orde pertama.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak perancangan perangkap magnetik atom alkali netral.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai g_J langsung untuk menghitung pergeseran sublevel hiperhalus M_F di medan lemah.</p>
  </details>
  <details>
  <summary><h3>B. Keadaan Terperangkap Medan Lemah (Weak-Field Seekers)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda g_F M_F dengan gaya magnetik Stern–Gerlach untuk menjebak atom dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sublevel hiperhalus mana yang dapat dijebak pada minimum medan magnet statik.</p>
  <h4>Poin bahasan</h4><p>Sesuai teorema Earnshaw, medan magnet bebas arus hanya memiliki *minimum* lokal, bukan maksimum. Hanya atom dengan energi magnetik U = g_F μ_B B M_F yang *naik* terhadap B (g_F M_F lebih besar dari 0, weak-field seekers) yang dapat terperangkap stabil (Foot, 2005, Bab 6 &amp; 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi potensial perangkap U = +μ_eff B (g_F M_F lebih besar dari 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan semua kombinasi (F, M_F) dari atom ²³Na (F=2, g_F=+½ dan F=1, g_F=−½) yang termasuk weak-field seekers.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ²³Na, keadaan |F=2, M_F=+2⟩, |F=2, M_F=+1⟩, dan |F=1, M_F=−1⟩ semuanya adalah weak-field seekers yang stabil di perangkap magnetik! Latihan: Mengapa keadaan |F=2, M_F=−2⟩ tidak dapat terperangkap pada perangkap magnetik statik?</p>
  <h4>Batas Cakupan</h4><p>Perangkap optik dipol tidak memiliki batasan weak-field seeker ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika Zeeman klasik ke eksperimen kondensat Bose–Einstein (BEC).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh sublevel M_F negatif tertarik menuju daerah medan magnet rendah.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Eksak Breit–Rabi untuk Transisi Hiperhalus J = 1/2</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan rumus analitis lengkap evolusi energi sublevel M_F dari B = 0 hingga Paschen–Back hiperhalus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot kurva Breit–Rabi dan menemukan titik balik (turning point) sensitivitas nol terhadap B.</p>
  <h4>Poin bahasan</h4><p>Untuk J=1/2 dan sembarang spin inti I, energi eksak seluruh 2(2I+1) sublevel dinyatakan oleh rumus Breit–Rabi: E(F=I±½, M_F) = −ΔE_{HF}/[2(2I+1)] + g_I μ_B B M_F ± (ΔE_{HF}/2) √[1 + 4M_F x/(2I+1) + x²], dengan x = (g_J − g_I) μ_B B / ΔE_{HF} (Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter medan tak berdimensi x = μ_B B / ΔE_{HF}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi M_F = 0 ke rumus Breit–Rabi untuk memverifikasi ketergantungan kuadratik E ∝ ±√(1 + x²) ≈ ±(1 + ½ x²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada hidrogen 1s (I=½, Δν_{HF}=1.420 MHz), transisi M_F=0 → M_F=0 bergeser sebesar +275,0 B² Hz (dengan B dalam gauss!). Latihan: Hitung pergeseran kuadratik transisi jam hidrogen (maser H) pada medan B = 10 mG.</p>
  <h4>Batas Cakupan</h4><p>Untuk J ≥ 3/2, solusi memerlukan diagonalisasi matriks berdimensi lebih besar dari 2×2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus Breit–Rabi struktur halus Bab 4 dengan versi hiperhalusnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira kurva M_F = 0 → M_F = 0 sepenuhnya bebas pengaruh medan magnet hingga medan tak terhingga.</p>
  </details>
  <details>
  <summary><h3>D. Sinyal Momen Dipol Magnetik Inti (Koreksi g_I)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur rasio kecil magneton nuklir terhadap magneton Bohr melalui spektroskopi atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan suku g_I μ_B B M_F yang sangat kecil dari respons elektron pada medan tinggi.</p>
  <h4>Poin bahasan</h4><p>Magneton nuklir μ_N = eℏ/(2m_p) ≈ μ_B / 1.836,15 menyebabkan momen magnetik inti jauh lebih lemah. Pada rezim Paschen–Back hiperhalus, setiap garis elektron terbelah lagi oleh interaksi inti ΔE = A_{HF} M_I M_J − g_I μ_B B M_I (Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio μ_N / μ_B = m_e / m_p ≈ 5,446×10⁻⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kemiringan kecil energi terhadap B akibat faktor g_I dibandingkan kemiringan utama g_J μ_B B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam atom hidrogen pada B = 1 T, pembelahan elektron bernilai ~28 GHz sedangkan pembelahan spin proton murni hanya ~42,6 MHz. Latihan: Mengapa garis transisi hiperhalus pada medan sangat kuat mengelompok berdasarkan nilai M_I?</p>
  <h4>Batas Cakupan</h4><p>Detail struktur kuark penyusun momen magnetik proton/neutron berada di Fisika Nuklir.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi skala energi dari inti hingga elektron valensi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan magneton nuklir dengan magneton Bohr tanpa membagi 1.836.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Seleksi ΔF dan ΔM_F pada Spektrum Optik Bermedan Lemah</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah komponen transisi hiperhalus terpecah Zeeman dalam spektroskopi laser resolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah garis komponen dari tingkat F ke F' dalam medan magnet lemah.</p>
  <h4>Poin bahasan</h4><p>Untuk transisi optik E1 dalam medan lemah (μ_B B ≪ ΔE_{HF}), berlaku aturan seleksi ΔF = 0, ±1 (0 ↛ 0) dan ΔM_F = 0, ±1 (jika ΔF=0 maka 0 ↛ 0). Bila medan dinaikkan melampaui B_{HF}, aturan seleksi berubah menjadi ΔM_J = 0, ±1 dan ΔM_I = 0 (Foot, 2005, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi aturan seleksi: (ΔF, ΔM_F) → (ΔM_J, ΔM_I = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan transisi ΔM_F = +1 untuk garis pendinginan laser tertutup |F=2, M_F=+2⟩ → |F'=3, M_F'=+3⟩ pada ²³Na atau ⁸⁷Rb.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi stretched |F=2, M_F=+2⟩ ↔ |F'=3, M_F'=+3⟩ yang dipompa σ⁺ tidak memiliki cabang peluruhan lain sehingga bekerja sebagai siklus dua-tingkat murni! Latihan: Mengapa pada rezim Paschen–Back hiperhalus nilai M_I tidak pernah berubah saat menyerap foton optik E1?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transisi Raman dua-foton untuk manipulasi qubit hiperhalus.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan struktur magnetik paling halus atom dalam medan luar.</p>
  <h4>Kesalahan umum</h4><p>Mengira foton optik listrik E1 dapat membalik arah spin inti M_I secara langsung di medan kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pelebaran Stark Plasma dan Diagnostik Medan Mikro</h2></summary>
<p><strong>Catatan:</strong> Menerapkan teori efek Stark pada lingkungan nyata bermuatan tinggi di laboratorium plasma dan atmosfer bintang.</p>
  <details>
  <summary><h3>A. Distribusi Medan Mikro Ion Holtsmark dalam Plasma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ion-ion tetangga menciptakan medan listrik acak yang memicu pelebaran garis Stark.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan listrik rata-rata tipikal E₀ = 2,60 e n_i^{2/3} / (4πε₀) dari kerapatan ion plasma.</p>
  <h4>Poin bahasan</h4><p>Di dalam plasma terionisasi, atom merasakan medan listrik lokal fluktuatif dari ion dan elektron sekitarnya. Medan normal Holtsmark berskala E₀ ∝ n_e^{2/3}, yang menyebabkan pelebaran garis hidrogen Balmer proporsional terhadap kerapatan elektron (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan mikro Holtsmark E₀ (V/m), kerapatan elektron n_e (m⁻³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai medan E₀ (dalam kV/cm) untuk plasma laboratorium khas dengan kerapatan n_e = 10²¹ m⁻³ dan 10²³ m⁻³.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kerapatan n_e = 10²² m⁻³, jarak rata-rata antar-ion r₀ ≈ 0,46 μm dan medan Holtsmark E₀ ≈ 17 kV/cm — langsung menghasilkan pelebaran Stark Balmer-β sebesar ~0,5 nm! Latihan: Hitung peningkatan lebar Stark apabila kerapatan plasma dinaikkan 8 kali lipat (8^{2/3} = 4×).</p>
  <h4>Batas Cakupan</h4><p>Teori pelebaran dinamis elektron (impact approximation) berada di cabang Spektroskopi Plasma.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efek Stark linier Bab 5 dengan pengukuran kerapatan plasma bintang dan fusi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelebaran Stark plasma selalu berbanding lurus linier dengan n_e.</p>
  </details>
  <details>
  <summary><h3>B. Cekungan Pusat Balmer-β (Hβ) vs Puncak Tengah Balmer-α (Hα)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa profil pelebaran Stark garis Hβ (486,1 nm) memiliki dua bahu dan lekukan tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan ketiadaan komponen π pusat tak tergeser pada garis Hβ dari paritas bilangan kuantum parabolik.</p>
  <h4>Poin bahasan</h4><p>Pada Hα (n=3→2), terdapat komponen kuat tak tergeser (n₁=n₂) sehingga profil Stark memiliki puncak sentral tunggal. Sebaliknya pada Hβ (n=4→2), tidak ada komponen kuat tepat di pusat nol sehingga profil pelebaran Stark memperlihatkan ciri khas lekukan ganda (central dip) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Profil puncak tunggal (Hα) vs lekukan ganda (Hβ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah transisi dengan pergeseran ΔE = 0 pada tabel parabolik Hα versus Hβ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak antara dua bahu puncak Hβ dipakai secara luas oleh astrofisikawan dan insinyur plasma untuk mengukur n_e tanpa mengkalibrasi intensitas absolut. Latihan: Mengapa garis Hβ jauh lebih sensitif terhadap pelebaran Stark daripada Hα?</p>
  <h4>Batas Cakupan</h4><p>Kalkulasi penuh profil Voigt-Stark tidak dibahas dalam bab ringkas ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi spektroskopi nyata dari perhitungan kuantum koordinat parabolik.</p>
  <h4>Kesalahan umum</h4><p>Mengira lekukan tengah pada garis Hβ plasma disebabkan oleh penyerapan diri (self-absorption) semata.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Kerapatan Elektron dari Lebar Garis Balmer</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan hubungan empiris praktis Δλ_{FWHM} ∝ n_e^{2/3} bagi diagnostik plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kerapatan elektron plasma dari lebar FWHM garis Hβ yang terukur.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan perhitungan teori Stark standar (Griem), lebar setengah maksimum penuh garis Hβ mengikuti Δλ_{1/2} (nm) ≈ 0,25 × (n_e / 10²² m⁻³)^{2/3} (dalam rentang suhu 10⁴ K) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus praktis estimasi kerapatan plasma dari Hβ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Balikkan rumus untuk menghitung n_e dari Δλ_{1/2} yang diukur di spektrometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika lebar FWHM garis Hβ terukur 1,0 nm, maka (n_e / 10²²)^{2/3} ≈ 4 → n_e ≈ 8×10²² m⁻³. Latihan: Hitung lebar garis Hβ yang diharapkan pada plasma bersuhu sedang dengan n_e = 10²¹ m⁻³.</p>
  <h4>Batas Cakupan</h4><p>Efek pelebaran Doppler termal wajib dikurangkan terlebih dahulu pada kerapatan rendah n_e kurang dari 10²⁰ m⁻³.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh kuantitatif penerapan langsung fisika atom dalam teknik energi dan astrofisika.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Hβ pada garis Hα atau garis helium tanpa koefisien spesifik masing-masing garis.</p>
  </details>
  <details>
  <summary><h3>D. Satelit Plasma (Baranger–Mozer) Akibat Medan Listrik Osilasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan munculnya garis satelit di sekitar transisi terlarang akibat gelombang plasma frekuensi ω_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi satelit ±ω_p relatif terhadap garis terlarang yang diinduksi medan listrik.</p>
  <h4>Poin bahasan</h4><p>Pada plasma bermedan gelombang Langmuir berfrekuensi plasma ω_p = √(n_e e² / ε₀ m_e), pencampuran paritas Stark osilasi memunculkan sepasang garis satelit di sisi ±ω_p dari posisi garis terlarang (seperti He I 492,2 nm / 447,1 nm) (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi plasma ω_p, posisi satelit ω_{forb} ± ω_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih frekuensi satelit dari nilai kerapatan elektron plasma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada n_e = 10²⁰ m⁻³, ω_p / 2π ≈ 90 GHz, sehingga kedua garis satelit tampak jelas di sisi garis terlarang helium pada spektrometer resolusi tinggi. Latihan: Hitung frekuensi plasma ω_p/(2π) untuk n_e = 10¹⁹ m⁻³.</p>
  <h4>Batas Cakupan</h4><p>Detail kinetika turbulensi plasma berada di cabang Fisika Plasma.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan hubungan antara AC Stark Bab 10 dengan spektroskopi gelombang plasma.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan garis satelit Baranger–Mozer simetris di sekitar garis yang *diizinkan*, padahal posisinya simetris di sekitar garis *terlarang*.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Pelebaran Stark versus Pelebaran Zeeman dalam Plasma</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis cara memisahkan kontribusi medan listrik mikro dan medan magnet makroskopik dalam satu spektrum bintang/fusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih garis spektroskopi sensitif-Stark vs sensitif-Zeeman untuk memisahkan kedua parameter.</p>
  <h4>Poin bahasan</h4><p>Garis hidrogen ber-n tinggi (seperti Hβ, Hγ) sangat sensitif terhadap pelebaran Stark (Δλ ∝ n_e^{2/3}) namun hanya sedikit sensitif terhadap Zeeman. Sebaliknya garis atom logam berat bermomen magnetik besar (seperti Fe I 525,0 nm, g_eff = 3) sangat sensitif terhadap Zeeman namun nyaris kebal terhadap Stark (NIST ASD, 2024; Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi dua-garis ortogonal: Hβ (n_e) dan Fe I (B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji polarisasi linier/sirkular serta perbandingan lebar antar anggota seri Balmer untuk memisahkan kedua efek secara bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika lebar Δλ/λ² meningkat tajam dari Hα ke Hδ, penyebab dominannya pasti medan listrik (Stark); jika tetap konstan dan terpolarisasi, penyebabnya medan magnet (Zeeman)! Latihan: Jelaskan perbedaan penskalaan Δλ/λ² terhadap nomor kulit atas n untuk Zeeman versus Stark.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas inversi tomografi penuh spektrum matahari.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi plasma dari prinsip pertama yang sangat praktis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pelebaran garis simetris pada bintang panas pasti disebabkan oleh rotasi atau medan magnet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efek Zeeman dalam Eksperimen Laboratorium: Desain dan Analisis Data</h2></summary>
<p><strong>Catatan:</strong> Menyajikan panduan praktis merancang percobaan Zeeman normal/anomali serta mengekstraksi nilai μ_B dan e/m secara akurat.</p>
  <details>
  <summary><h3>A. Tata Letak Eksperimen Zeeman: Elektromagnet, Lampu Sumber, dan Polariser</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen optik wajib untuk pengamatan transversal dan longitudinal yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema meja optik pengamatan efek Zeeman lengkap dengan filter polarisasi.</p>
  <h4>Poin bahasan</h4><p>Susunan standar terdiri dari: (1) sumber spektrum bertekanan rendah (misal lampu Cd atau Hg) di celah kutub elektromagnet yang dilengkapi lubang aksial untuk pandang longitudinal, (2) lensa kolimator, (3) filter interferensi pita sempit untuk memilih satu garis tunggal (misal 643,8 nm Cd), (4) polariser linier / pelat λ/4, (5) etalon Fabry–Pérot, dan (6) kamera CCD (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter pita sempit, pelat λ/4, etalon Fabry–Pérot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sudut orientasi polariser linier untuk mengisolasi komponen π saja versus komponen σ saja pada pengamatan transversal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan menempatkan polariser sejajar medan B, komponen σ terpadamkan bersih sehingga tinggal cincin interferensi π tunggal di layar CCD! Latihan: Apa fungsi pelat gelombang seperempat (λ/4) pada pengamatan arah longitudinal?</p>
  <h4>Batas Cakupan</h4><p>Prosedur kalibrasi mekanik elektromagnet Tesla-meter tidak dirinci secara elektrik.</p>
  <h4>Keterkaitan</h4><p>Mengubah teori Bab 2–3 menjadi panduan kerja nyata di laboratorium fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penggunaan filter pita sempit sehingga cincin Fabry–Pérot dari beberapa garis spektral saling bertumpuk.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Free Spectral Range (FSR) Etalon Fabry–Pérot</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak optimal antara dua pelat etalon agar cincin interferensi tidak saling tumpang tindih (overlap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tebal rongga etalon d yang tepat untuk mengamati triplet Lorentz Cd 643,8 nm pada medan 1 T.</p>
  <h4>Poin bahasan</h4><p>Free Spectral Range etalon adalah FSR = c / (2 n d) (dalam Hz) atau Δν̃_{FSR} = 1 / (2 n d) (dalam cm⁻¹). Agar ketiga komponen triplet Lorentz (−Δν_L, 0, +Δν_L) tidak bertumpuk antar-orde interferensi, syarat wajibnya adalah FSR lebih besar dari 2 Δν_L (biasanya dipilih FSR ≈ 3–4 Δν_L) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>FSR = 1 / (2 d) cm⁻¹ untuk rongga udara (n=1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rentang tebal d etalon yang diizinkan untuk medan B = 1,0 T (2 Δν̃_L = 0,934 cm⁻¹).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 2Δν̃_L = 0,934 cm⁻¹, jika dipilih FSR = 3,33 cm⁻¹ maka tebal etalon d = 1 / (2 × 3,33) = 0,15 cm (1,5 mm) — sangat rapat! (atau Lummer–Gehrcke / Fabry–Pérot spacer 3–5 mm untuk B ≈ 0,5 T). Latihan: Hitung FSR (dalam GHz dan cm⁻¹) untuk etalon udara berjarak d = 4,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis koefisien finesse reflektansi cermin F dibahas di cabang Optika.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan eksperimen paling umum dalam praktikum efek Zeeman.</p>
  <h4>Kesalahan umum</h4><p>Memakai etalon terlalu tebal (misal d = 5 cm) sehingga cincin orde ke-m dari σ⁺ menyatu dengan cincin orde ke-(m+1) dari σ⁻.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Rasio e/m dan Ketidakpastian dari Data Cincin Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan metode pengukuran diameter cincin kuadrat untuk menurunkan nilai Δν̃ tanpa galat pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan Δν̃ = Δν̃_{FSR} × (D_{σ}² − D_{π}²) / (D_{m+1}² − D_m²) dari citra CCD.</p>
  <h4>Poin bahasan</h4><p>Pada pola cincin Fabry–Pérot, kuadrat diameter cincin berubah linier terhadap orde interferensi m. Dengan mengukur diameter kuadrat cincin π, σ⁺, dan σ⁻ pada dua orde berurutan, selisih bilangan gelombang diperoleh presisi lalu diplot sebagai grafik Δν̃ versus B untuk menghasilkan gradien e/(4πm_e c) (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan linier D_m² ∝ m, regresi linier Δν̃(B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode regresi linier berbobot melalui titik nol pada plot Δν̃ terhadap B (minimal 5 titik medan magnet) untuk menekan galat acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan 6 titik data dari B = 0,2 T hingga 1,2 T dan kalibrasi Gaussmeter ±1%, rasio e/m umumnya diperoleh dalam galat ±2–3% terhadap nilai CODATA 1,7588×10¹¹ C/kg! Latihan: Mengapa pengukuran diameter kuadrat (D²) jauh lebih akurat dibanding mengukur jari-jari R linier?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakpastian non-uniformitas medan magnet tepi kutub.</p>
  <h4>Keterkaitan</h4><p>Menanamkan disiplin metrologi dan analisis galat pada pembaca.</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya satu nilai medan magnet B lalu langsung membagi Δν̃ / B tanpa menguji kelinieran atau offset medan sisa (remanence).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Efek Zeeman Anomali Menggunakan Garis Natrium/Merkuri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana menyesuaikan FSR dan medan magnet saat mengamati garis dengan 4–6 komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan medan magnet maksimum agar pola 6 garis D₂ natrium (rentang ±5/3 μ_B B) tidak mengalami tumpang tindih orde.</p>
  <h4>Poin bahasan</h4><p>Karena pola D₂ merentang hingga ±5/3 μ_B B (lebar total 10/3 μ_B B), syarat anti-tumpang tindih FSR menjadi lebih ketat dibanding triplet normal (FSR lebih besar dari 1,67 × 2 Δν_L). Untuk B = 0,4 T, rentang totalnya adalah 18,7 GHz (0,62 cm⁻¹) (NIST ASD, 2024; Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat anti-tumpang tindih D₂: FSR lebih besar dari (10/3) μ_B B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan magnet maksimum yang diizinkan untuk etalon berjarak d = 5,0 mm (FSR = 30 GHz) saat mengamati garis D₂ natrium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada FSR = 30 GHz, batas mutlak (10/3) × 13,996 × B = 30 → B_max ≈ 0,64 T (sebaiknya bekerja di B ≤ 0,5 T agar masih ada ruang antar-orde!). Latihan: Hitung B_max yang aman untuk pengamatan garis interkombinasi merkuri 253,7 nm (rentang ±1,484 μ_B B).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup spektroskopi saturasi bebas-Doppler untuk D₂.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan analisis teoretis D₁/D₂ langsung ke parameter perangkat keras laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor pengali g_eff maksimum (5/3 pada D₂ atau 5/2 pada Hg 546 nm) saat menentukan batas medan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Keselamatan Elektromagnet dan Lampu UV Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur keselamatan standar dalam pengoperasian eksperimen Zeeman berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi empat bahaya fisik utama (medan magnet kuat, UV-C merkuri, panas kumparan, dan uap logam).</p>
  <h4>Poin bahasan</h4><p>Pengoperasian elektromagnet arus besar memerlukan: (1) pemantauan suhu kumparan dan pendinginan air, (2) penjauhan benda feromagnetik dan kartu/alat pacu jantung dari celah kutub, (3) penggunaan kacamata pelindung UV-C saat bekerja dengan lampu uap merkuri kuarsa (garis 185/254 nm merusak kornea!), serta (4) protokol penanganan pecahan tabung merkuri (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol keselamatan lab: UV-C, termal, feromagnetik, limbah Hg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan daftar periksa keselamatan sebelum menyalakan catu daya elektromagnet atau lampu uap merkuri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lampu merkuri berjaket kuarsa mentransmisikan garis 253,7 nm yang tidak tampak namun menyebabkan luka bakar mata/kulit dalam hitungan menit tanpa kacamata polikarbonat penyerap UV. Latihan: Sebutkan dua perbedaan keselamatan utama antara lampu uap natrium dan lampu uap merkuri kuarsa.</p>
  <h4>Batas Cakupan</h4><p>Bukan menggantikan buku manual keselamatan resmi laboratorium institusi.</p>
  <h4>Keterkaitan</h4><p>Memenuhi standar etika dan keselamatan eksperimen fisika.</p>
  <h4>Kesalahan umum</h4><p>Menatap langsung lampu uap merkuri kuarsa saat menyelaraskan sumbu optik etalon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Simetri Dasar dan Invariansi CPT pada Respons Atom dalam Medan</h2></summary>
<p><strong>Catatan:</strong> Menelaah keterkaitan mendalam antara hukum transformasi simetri (P, T, C) dengan aturan pemisahan Zeeman dan Stark.</p>
  <details>
  <summary><h3>A. Transformasi Paritas (P) pada Medan Listrik dan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan perbedaan sifat vektor polar (E) versus vektor aksial (B) di bawah inversi ruang r → −r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi suku mana saja di dalam Hamiltonian atom dalam medan yang diperbolehkan oleh simetri paritas.</p>
  <h4>Poin bahasan</h4><p>Di bawah inversi paritas P (r → −r, p → −p): momentum sudut L = r × p dan spin S bernilai *genap* (vektor aksial), medan magnet B bernilai *genap*, sedangkan momen dipol d = −er dan medan listrik E bernilai *ganjil* (vektor polar). Akibatnya baik −μ·B maupun −d·E sama-sama invarian terhadap paritas! (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>P(E) = −E, P(B) = +B, P(d) = −d, P(μ) = +μ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kombinasi −μ·E (efek magnetoelektrik linier) invarian paritas; tunjukkan bahwa kombinasinya berubah tanda sehingga dilarang di atom!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Interaksi −d_e·E (EDM elektron) juga ganjil di bawah P sehingga tidak muncul tanpa pelanggaran simetri paritas sekaligus pembalikan waktu. Latihan: Buktikan bahwa suku diamagnetik B² r² sin²θ invarian penuh di bawah inversi paritas.</p>
  <h4>Batas Cakupan</h4><p>Diskusi pelanggaran paritas lemah (PV) nukleus cesium berada di ranah Fisika Partikel.</p>
  <h4>Keterkaitan</h4><p>Memberikan akar konseptual terdalam bagi perbedaan perilaku atom dalam medan E dan B.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan magnet B berbalik arah saat kita melihatnya melalui cermin inversi ruang.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Pembalikan Waktu (T) dan Teorema Kramers</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem berelektron ganjil selalu mempertahankan degenerasi ganda di dalam medan listrik statik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan operator pembalikan waktu T untuk membuktikan degenerasi ganda ±M_J pada efek Stark.</p>
  <h4>Poin bahasan</h4><p>Di bawah pembalikan waktu T (t → −t): r tetap, p → −p, L → −L, S → −S, B → −B, dan E tetap. Teorema Kramers menjamin bahwa untuk setiap Hamiltonian yang invarian terhadap T pada sistem fermion berjumlah ganjil (J setengah bulat), setiap tingkat energi minimal terdegenerasi dua kali (|J, +M_J⟩ dan |J, −M_J⟩) (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>T(E) = +E, T(B) = −B, T(J) = −J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sifat invarian T pada Hamiltonian Stark (eEz: genap) versus Zeeman (−μ·B: ganjil!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena medan listrik statik invarian terhadap T, atom natrium (J=1/2 dan 3/2) tidak pernah kehilangan degenerasi pasangan Kramers ±M_J di dalam medan E sekuat apa pun. Latihan: Apakah teorema Kramers menjamin degenerasi ganda pada atom helium atau merkuri (jumlah elektron genap)?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan operator anti-uniter Wigner T secara formal hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara kokoh alasan mengapa Zeeman memecah ±M_J sedangkan Stark tidak.</p>
  <h4>Kesalahan umum</h4><p>Mengira teorema Kramers juga berlaku pada medan magnet statik.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Seleksi Terpadu dari Sudut Pandang Simetri Tensor Sferis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hubungan antara orde tensor k (dipol k=1, kuadrupol k=2) dengan perubahan ΔJ dan ΔM_J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi aturan seleksi ΔJ dan ΔM_J secara seragam untuk E1, M1, dan E2 dari rank tensor k.</p>
  <h4>Poin bahasan</h4><p>Seluruh operator radiatif tergolong tensor sferis ber-rank k: E1 (k=1, paritas ganjil), M1 (k=1, paritas genap), E2 (k=2, paritas genap). Teorema Wigner–Eckart memberikan syarat segitiga universal |J − J'| ≤ k ≤ J + J' dan ΔM_J = q ∈ {−k, ..., +k} (Bransden &amp; Joachain, 2003, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Rank tensor k=1 (E1, M1) dan k=2 (E2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan syarat segitiga |J − J'| ≤ k ≤ J + J' pada k=1 dan k=2 untuk menurunkan langsung larangan 0 ↛ 0 (E1, M1) dan 0 ↛ 0, 0 ↛ 1 (E2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk J=0 dan J'=1 dengan k=2 (E2), syarat segitiga |0−1| ≤ 2 ≤ 0+1 gagal (2 tidak ≤ 1) sehingga transisi E2 0 → 1 mutlak terlarang! Latihan: Uji apakah transisi J = 1/2 → J' = 1/2 diizinkan oleh kuadrupol listrik E2 (k=2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai tereduksi ⟨J'||T^(k)||J⟩ untuk kasus spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengangkat seluruh aturan seleksi Buku 06 dan 07 ke tingkat simetri universal fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan transisi E2 dari J = 0 ke J' = 1.</p>
  </details>
  <details>
  <summary><h3>D. Penerapan Simetri pada Uji Pencarian Pelanggaran Simetri P dan T</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana atom dalam medan E dan B digunakan menguji batas Model Standar fisika partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif mengapa pengukuran presisi pada atom berat sensitif terhadap pelanggaran P/T.</p>
  <h4>Poin bahasan</h4><p>Dengan mengukur interferensi kecil antara amplitudo E1 terlarang-paritas (dipicu boson Z⁰ lemah) dengan amplitudo E1 terinduksi-Stark dalam medan listrik E diketahui, fisikawan atom mengukur sudut pencampuran paritas pada sesium (¹³³Cs) dengan presisi tinggi (Foot, 2005, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Interferensi Stark–APV (Atomic Parity Violation).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tanda perubahan laju transisi ketika arah medan listrik E atau polarisasi laser dibalik relatif terhadap sumbu medan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran APV pada sesium 6s → 7s memberikan uji energi-rendah independen yang mengonfirmasi nilai sudut Weinberg sin²θ_W dalam Model Standar! Latihan: Mengapa kekuatan sinyal APV melonjak sangat cepat (≈ Z³) pada atom berat?</p>
  <h4>Batas Cakupan</h4><p>Kalkulasi fungsi gelombang Dirac inti berat tidak termasuk lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan peran sentral fisika atom meja (tabletop physics) dalam menguji fisika fundamental.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan efek medan luar pada atom hanya relevan untuk teknologi penerangan dan magnetometri.</p>
  </details>
  <details>
  <summary><h3>E. Penutup Ringkas Simetri Atom dalam Medan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga hukum kekekalan utama yang mengikat seluruh isi Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menautkan masing-masing fenomena utama buku ini ke satu simetri ruang-waktu yang mengaturnya.</p>
  <h4>Poin bahasan</h4><p>Tiga ikatan emas: (1) Simetri rotasi sumbu z → kekekalan M_J dan polarisasi π/σ±; (2) Simetri paritas P → pembedaan E1 vs M1 dan munculnya Stark kuadratik pada atom non-hidrogen; (3) Simetri pembalikan waktu T → degenerasi Kramers ±M_J dalam medan listrik statik dan tidak adanya degenerasi itu dalam medan magnet (Bransden &amp; Joachain, 2003, Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pilar simetri: SO(2), P, dan T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ketiga pilar simetri ini untuk merangkum respons sebuah atom tak dikenal ketika ditempatkan di dalam medan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah medan baru menghancurkan ketiga simetri sekaligus, seluruh degenerasi sublevel terangkat dan hampir seluruh aturan seleksi aproksimatif gugur. Latihan: Pilar simetri mana yang masih utuh ketika atom diletakkan dalam medan silang E ⊥ B?</p>
  <h4>Batas Cakupan</h4><p>Penutup konseptual tanpa perhitungan tambahan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menutup seri inti Fisika Atom dengan pemahaman struktural yang mendalam.</p>
  <h4>Kesalahan umum</h4><p>Melupakan hubungan erat antara aturan seleksi spektroskopi dan simetri geometri ruang-waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Efek Zeeman dan Stark dalam Bahan Ajar dan Studi Kasus Soal</h2></summary>
<p><strong>Catatan:</strong> Menyediakan paket bank masalah terstruktur berjenjang (mudah, sedang, menantang) lengkap dengan kunci analisis dan verifikasi satuan.</p>
  <details>
  <summary><h3>A. Soal Kasus Level Dasar: Perhitungan Faktor-g dan Triplet Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketangkasan dasar menghitung g_J, pergeseran μ_B B, dan pemisahan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan lima soal perhitungan Zeeman normal dan faktor-g tanpa galat satuan.</p>
  <h4>Poin bahasan</h4><p>Cakupan soal: (1) g_J untuk ²P_{1/2}, ²P_{3/2}, ³D_2, ⁴F_{3/2}; (2) pemisahan frekuensi dan panjang gelombang Cd 643,8 nm pada B = 0,6 T dan 1,5 T; (3) pengukuran e/m dari data simulasi interferometer (Foot, 2005, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist solusi: rumus → substitusi → satuan → makna fisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan soal dengan memeriksa dimensi akhir (GHz, cm⁻¹, nm, atau meV) di setiap baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ³D_2 (L=2, S=1, J=2), g_J = 1 + (6 + 2 − 6)/12 = 7/6 ≈ 1,167. Latihan: Hitung pemisahan panjang gelombang komponen σ⁺ dan σ⁻ garis Hg 579,1 nm (¹D_2 → ¹P°_1) di dalam medan B = 2,0 T.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan koreksi QED anomali g_S pada latihan tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan penguasaan teknis sebelum soal analisis multi-rezim.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan μ_B terlalu kasar menjadi 6×10⁻⁵ eV/T sehingga galat mencapai 3,7%.</p>
  </details>
  <details>
  <summary><h3>B. Soal Kasus Level Menengah: Pola Anomali D₁/D₂ dan Paschen–Back</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuatan tabel transisi lengkap ΔM_J = 0, ±1 dan penentuan medan kritis B_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh komponen Zeeman anomali dan transisi Paschen–Back untuk sembarang doublet alkali.</p>
  <h4>Poin bahasan</h4><p>Cakupan soal: (1) peta 4+6 garis D₁/D₂ natrium pada B = 0,5 T; (2) pola 6 garis ⁴S_{3/2} → ⁴P_{5/2}; (3) medan kritis Paschen–Back Li 2p (42 μeV), Na 3p (2,13 meV), dan K 4p (7,15 meV) (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 4 kolom komponen transisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis lengkap (M'_J, M_J, ΔM_J, pergeseran tereduksi g'M'−gM) dan gambar spektrum garis simetrisnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada K 4p (ΔE_{SO} = 7,15 meV), B_c = 7.150 / 57,88 ≈ 123,5 T — mustahil dicapai magnet DC biasa! Latihan: Tentukan jumlah komponen π dan σ untuk transisi ²D_{5/2} → ²P°_{3/2} dalam medan lemah.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup atom satu elektron valensi dan term triplet sederhana.</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan pemetaan spektrum dua dimensi.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung komponen σ terluar yang memiliki |Δ(gM)| maksimum saat mencari lebar total pola.</p>
  </details>
  <details>
  <summary><h3>C. Soal Kasus Level Menengah: Efek Stark Linier dan Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan diagonalisasi subruang 2×2 dan aplikasi polarisabilitas α₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal Stark linier n=2/n=3 hidrogen serta Stark kuadratik atom alkali.</p>
  <h4>Poin bahasan</h4><p>Cakupan soal: (1) pergeseran Stark linier n=2 H pada E = 200 kV/m; (2) perbandingan terhadap pergeseran Lamb (4,37 μeV); (3) pergeseran merah garis D₁ Na pada E = 100 kV/cm; (4) ambang ionisasi medan klasik n=1 vs n=40 (Bransden &amp; Joachain, 2003, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi 1 a₀³ = 1,649×10⁻⁴¹ C·m²/V, 1 eV = 2,418×10¹⁴ Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi terlebih dahulu apakah atom berada di rezim linier (degenerasi l atau 3ea₀E ≫ ΔE_L) atau kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada H n=2 dengan E = 200 kV/m, 3 e a₀ E = 31,7 μeV (7,3× lebih besar dari pergeseran Lamb, mendekati struktur halus 45,3 μeV!). Latihan: Hitung pergeseran energi kuadratik keadaan dasar rubidium (α₀ ≈ 319 a₀³) pada medan 50 kV/cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan diagonalisasi penuh n ≥ 4.</p>
  <h4>Keterkaitan</h4><p>Memastikan kelancaran matematis kedua jenis efek Stark.</p>
  <h4>Kesalahan umum</h4><p>Tertukar satuan V/cm dengan V/m sehingga hasil kuadratik meleset tepat faktor 10.000 (100²)!</p>
  </details>
  <details>
  <summary><h3>D. Soal Kasus Level Lanjut: Pencampuran Kopling Menengah dan Breit–Rabi</h3></summary>
  <p><strong>Catatan:</strong> Menantang pembaca menganalisis data eksperimental g_J nyata dan titik potong avoided crossing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien pencampuran LS, nilai B_{HF}, serta pergeseran kuadratik jam atom dari rumus Breit–Rabi.</p>
  <h4>Poin bahasan</h4><p>Cakupan soal: (1) pencampuran ¹P°_1–³P°_1 merkuri dari g_J = 1,4838; (2) efek Hanle Hg ³P°_1 (B_{1/2} = 0,32 G); (3) frekuensi resonansi ESR X-band (9,5 GHz) dan medan kritis hiperhalus ⁸⁷Rb (6,835 GHz) (Foot, 2005, Bab 5–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan analitis non-perturbasi (matriks 2×2 dan Breit–Rabi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik 2×2 dari H₀ + H_Z dan verifikasi bahwa determinan menghasilkan akar kontinu tanpa perpotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ⁸⁷Rb (Δν_{HF} = 6.834,7 MHz), medan transisi hiperhalus B_{HF} = 6.834,7 / 28.000 ≈ 0,244 T (2.441 gauss). Latihan: Hitung pergeseran energi dua sublevel ekstrem M_F = ±2 pada keadaan dasar ⁸⁷Rb di B = 0,5 T.</p>
  <h4>Batas Cakupan</h4><p>Memakai kalkulator ilmiah/skrip sederhana untuk evaluasi numerik akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori tingkat lanjut buku dengan soal setara ujian pascasarjana.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai frekuensi hiperhalus sebagai pengganti ΔE_{SO} dalam mencari B_c Paschen–Back elektron.</p>
  </details>
  <details>
  <summary><h3>E. Rubrik Penilaian Mandiri dan Audit Kesesuaian NIST</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan standar evaluasi akurasi akhir bagi seluruh penyelesaian soal dalam Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa sendiri ketepatan numerik, satuan, polarisasi, dan batas validitas model pada setiap jawaban.</p>
  <h4>Poin bahasan</h4><p>Rubrik empat kriteria: (1) Identifikasi rezim tepat (lemah/menengah/kuat, linier/kuadratik), (2) Rumus &amp; aturan seleksi benar, (3) Konversi satuan SI/cm⁻¹/GHz akurat ≤ 1%, (4) Verifikasi batas berlaku asumsi (misal mengabaikan hiperhalus atau pergeseran Lamb) (NIST ASD, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan mandiri 4 kriteria.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jawaban mandiri Anda terhadap rubrik empat kriteria dan catat satu kelemahan perhitungan yang perlu diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jawaban tanpa menyebutkan polarisasi π vs σ atau tanpa mencatat batas validitas medan lemah hanya memenuhi 2 dari 4 kriteria. Latihan: Tinjau kembali satu soal dari subbab A dan lengkapi deskripsi polarisasinya.</p>
  <h4>Batas Cakupan</h4><p>Bukan menggantikan evaluasi akademik formal.</p>
  <h4>Keterkaitan</h4><p>Menutup koleksi latihan buku dengan budaya kerja presisi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka akhir yang benar sudah cukup tanpa memverifikasi satuan dan asumsi rezim medan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Foot, C. J. (2005). <em>Atomic Physics</em> (Oxford Master Series in Physics). Oxford University Press. ISBN 978-0-19-850696-6. <a href="https://global.oup.com/academic/product/atomic-physics-9780198506966">https://global.oup.com/academic/product/atomic-physics-9780198506966</a></li>
<li>Bransden, B. H., &amp; Joachain, C. J. (2003). <em>Physics of Atoms and Molecules</em> (2nd ed.). Harlow: Prentice Hall / Pearson Education. ISBN 978-0-582-35692-4. <a href="https://discovered.ed.ac.uk/discovery/fulldisplay/alma9912472163502466/44UOE_INST:44UOE_VU2">https://discovered.ed.ac.uk/discovery/fulldisplay/alma9912472163502466/44UOE_INST:44UOE_VU2</a></li>
<li>NIST Atomic Spectra Database (SRD 78). <em>Levels &amp; Lines Forms</em> (pembaruan terakhir November 2024). National Institute of Standards and Technology. <a href="https://www.nist.gov/pml/atomic-spectra-database">https://www.nist.gov/pml/atomic-spectra-database</a></li>
<li>NIST Atomic Spectra Database (SRD 78). <em>Ionization Energies Form</em> (pembaruan terakhir November 2024). National Institute of Standards and Technology. <a href="https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html">https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html</a></li>
</ul>
