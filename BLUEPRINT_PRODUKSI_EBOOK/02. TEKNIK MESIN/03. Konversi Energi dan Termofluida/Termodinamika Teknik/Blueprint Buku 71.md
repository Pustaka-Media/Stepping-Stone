<h1>Kesetimbangan dan Reaksi Kimia Pengantar</h1>

<h2>Daftar Bab Buku 71</h2>

<p><strong>Batas Cakupan:</strong> Kesetimbangan kimia pengantar dari sudut pandang Termodinamika Teknik: kuantitas dalam campuran (fraksi mol, tekanan parsial), kriteria kesetimbangan kimia dan energi bebas Gibbs, konstanta kesetimbangan K_p dan K_c, persen disosiasi, pengaruh suhu terhadap K_p (persamaan van &#x27;t Hoff), pengaruh tekanan dan gas inert, aplikasi pada pembakaran (disosiasi CO2/H2O di suhu tinggi), serta pengantar reaksi homogen, heterogen, dan reaktor kimia sekilas. Termokimia dan neraca entalpi pembakaran dibahas pada Buku 69 (Konversi Energi dan Termofluida). Buku ini TIDAK membahas kinetika reaksi penuh dan desain reaktor industri (milik bidang 07 KIMIA), tidak membahas kimia organik (milik bidang 07 KIMIA), dan tidak membahas pemodelan proses kimia lengkap.</p>

<details>
<summary><h2>Bab 1: Kuantitas Campuran Gas dan Reaksi Stoikiometrik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menyamakan notasi jumlah mol, fraksi mol, tekanan parsial, dan stoikiometri reaksi sebagai dasar perhitungan K_p.</p>

  <details>
  <summary><h3>A. Jumlah Mol, Massa Molar, dan Fraksi Mol</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1A mengulas Jumlah Mol, Massa Molar, dan Fraksi Mol dalam kerangka kuantitas campuran gas dan reaksi stoikiometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komposisi campuran gas pereaksi dan produk dalam satuan mol dan fraksi mol.</p>
  <h4>Poin bahasan</h4><p>Hubungan N_i = m_i / M_i; N_tot = ΣN_i; fraksi mol y_i = N_i / N_tot; sifat Σy_i = 1; peran koefisien stoikiometri ν_i.</p>
  <h4>Definisi &amp; notasi</h4><p>N_i = mol komponen-i (kmol); y_i = fraksi mol; M_i = massa molar (kg/kmol); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis seluruh spesies dalam tabel mol, 2) jumlahkan N_tot, 3) bagi tiap N_i dengan N_tot untuk memperoleh y_i dan periksa Σy_i = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada disosiasi 1 kmol CO2 sebesar 5% (α = 0,05), terdapat 0,95 kmol CO2, 0,05 kmol CO, dan 0,025 kmol O2 (N_tot = 1,025 kmol) sehingga y_CO2 = 0,9268, y_CO = 0,0488, dan y_O2 = 0,0244. Latihan: cek jumlah ketiga fraksi mol (kunci: 1,0000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme reaksi elementer bertahap (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat kuantitatif untuk seluruh persamaan K_p pada Bab 4–12.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan koefisien mol awal sebagai N_tot saat jumlah mol produk berbeda dari reaktan.</p>
  </details>

  <details>
  <summary><h3>B. Tekanan Parsial dan Hukum Dalton dalam Campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1B mengulas Tekanan Parsial dan Hukum Dalton dalam Campuran dalam kerangka kuantitas campuran gas dan reaksi stoikiometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan fraksi mol dengan tekanan parsial gas ideal pada reaksi kesetimbangan.</p>
  <h4>Poin bahasan</h4><p>Definisi tekanan parsial P_i = y_i · P_tot; asumsi gas ideal campuran Dalton; hubungan ΣP_i = P_tot.</p>
  <h4>Definisi &amp; notasi</h4><p>P_i = y_i · P (atm atau bar); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung y_i pada keadaan setimbang, 2) kalikan dengan tekanan total campuran P, 3) masukkan P_i ke dalam ekspresi K_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada campuran CO2 terdisosiasi 5% (subbab 1A) pada P = 1 atm, tekanan parsialnya adalah P_CO2 = 0,9268 atm, P_CO = 0,0488 atm, dan P_O2 = 0,0244 atm. Latihan: hitung tekanan parsial bila P_tot naik menjadi 10 atm (kunci: dikalikan 10).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fugacity campuran gas nyata bertekanan sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani fraksi mol (1A) ke definisi K_p (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memakai tekanan parsial awal sebelum reaksi terjadi saat menghitung konstanta kesetimbangan.</p>
  </details>

  <details>
  <summary><h3>C. Koefisien Stoikiometri dan Perubahan Jumlah Mol (Δn)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1C mengulas Koefisien Stoikiometri dan Perubahan Jumlah Mol (Δn) dalam kerangka kuantitas campuran gas dan reaksi stoikiometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai Δn untuk memprediksi sensitivitas reaksi terhadap tekanan.</p>
  <h4>Poin bahasan</h4><p>Definisi Δn = Σν_produk − Σν_reaktan (hanya spesies gas); arti Δn positif, nol, dan negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Δn = (ν_C + ν_D) − (ν_A + ν_B); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) setarakan persamaan reaksi kimia, 2) hitung jumlah koefisien gas di sisi kanan dan kiri, 3) kurangkan kanan minus kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk CO + 0,5 O2 ↔ CO2 nilai Δn = 1 − 1,5 = −0,5; untuk disosiasi CO2 ↔ CO + 0,5 O2 nilai Δn = +0,5; untuk N2 + 3 H2 ↔ 2 NH3 nilai Δn = −2. Latihan: hitung Δn untuk H2 + Cl2 ↔ 2 HCl (kunci: 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi polimerisasi makromolekul.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kunci dalam konversi K_p–K_c (Bab 5) dan efek tekanan (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan fasa padat (C_s) atau cair murni ke dalam perhitungan Δn gas.</p>
  </details>

  <details>
  <summary><h3>D. Peran Komponen Inert dalam Campuran Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1D mengulas Peran Komponen Inert dalam Campuran Reaktif dalam kerangka kuantitas campuran gas dan reaksi stoikiometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan spesies yang tidak ikut bereaksi (seperti N2 dari udara) dari pereaksi aktif.</p>
  <h4>Poin bahasan</h4><p>N2 pada pembakaran udara tetap utuh secara stoikiometrik namun ikut memperbesar N_tot; penurunan tekanan parsial pereaksi/produk saat gas inert ditambahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>N_inert = konstan pada neraca mol; N_tot = N_reaktif + N_inert; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) sertakan mol inert pada kolom tabel ICE, 2) pastikan perubahan mol inert = 0, 3) wajib masukkan N_inert dalam penyebut fraksi mol y_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila 3,76 kmol N2 hadir bersama 1 kmol O2, maka N2 tidak muncul dalam rasio K_p secara langsung, namun mengubah N_tot sehingga menggeser derajat disosiasi. Latihan: jelaskan efek menambah argon ke reaksi CO2 ↔ CO + 0,5 O2 pada tekanan tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembentukan NO_x termal di suhu ekstrem (pengantar di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis pembakaran udara nyata pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan mol N2 dari penyebut N_tot saat menghitung fraksi mol produk pembakaran.</p>
  </details>

  <details>
  <summary><h3>E. Tabel Neraca Mol Reaksi (ICE Table)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1E mengulas Tabel Neraca Mol Reaksi (ICE Table) dalam kerangka kuantitas campuran gas dan reaksi stoikiometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel Initial–Change–Equilibrium untuk menyelesaikan komposisi akhir reaksi.</p>
  <h4>Poin bahasan</h4><p>Pengenalan parameter derajat reaksi atau derajat disosiasi α; penulisan mol setimbang sebagai fungsi α; verifikasi seluruh mol bernilai non-negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>N_i,eq = N_i,0 + ν_i · ε; ε = tingkat kemajuan reaksi (kmol); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis baris mol awal (I), 2) tulis perubahan proporsional koefisien (C), 3) jumlahkan baris setimbang (E) dan ekspresikan N_tot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 1 kmol CO2 ↔ CO + 0,5 O2, baris setimbang adalah (1 − α), α, dan 0,5α dengan N_tot = 1 + 0,5α. Latihan: susun tabel ICE untuk 2 H2O ↔ 2 H2 + O2 dengan derajat disosiasi α.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi numerik reaksi simultan multipel secara matriks.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi alat hitung utama untuk Bab 6–12.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda positif/negatif pada baris perubahan (C) sehingga mol produk berkurang saat reaktan ikut berkurang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kesetimbangan Termodinamika dan Kriteria Kesetimbangan Kimia</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan syarat fisik tercapainya kesetimbangan kimia menggunakan Hukum II Termodinamika dan fungsi energi bebas Gibbs.</p>

  <details>
  <summary><h3>A. Empat Wujud Kesetimbangan dalam Termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2A mengulas Empat Wujud Kesetimbangan dalam Termodinamika dalam kerangka kesetimbangan termodinamika dan kriteria kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesetimbangan termal, mekanis, fasa, dan kimia.</p>
  <h4>Poin bahasan</h4><p>Syarat ΔT = 0 (termal), ΔP = 0 (mekanis), kesamaan potensial kimia antar-fasa (fasa), serta berhentinya perubahan bersih komposisi (kimia).</p>
  <h4>Definisi &amp; notasi</h4><p>dS_terisolasi = 0; (dG)_T,P = 0; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi variabel yang dijaga konstan (T, P atau U, V), 2) pilih kriteria potensial termodinamika yang tepat (G untuk T,P tetap; A untuk T,V tetap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reaksi kimia di dalam ruang bakar bertekanan dan bersuhu konstan mencapai kesetimbangan tepat saat energi bebas Gibbs total mencapai nilai minimum. Latihan: sebutkan syarat agar sebuah sistem berada dalam kesetimbangan termodinamika lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesetimbangan metastabil paduan logam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dasar Hukum II menuju penurunan rumus ΔG° pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira kesetimbangan kimia berarti reaksi berhenti total (nyatanya laju maju = laju balik secara dinamis).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Kriteria dG = 0 pada T dan P Konstan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2B mengulas Penurunan Kriteria dG = 0 pada T dan P Konstan dalam kerangka kesetimbangan termodinamika dan kriteria kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dari Hukum I dan II mengapa energi bebas Gibbs minimum menentukan titik setimbang.</p>
  <h4>Poin bahasan</h4><p>Gabungan dU = δQ − δW dan dS ≥ δQ/T menghasilkan d(U + PV − TS) = dG ≤ 0 pada T, P konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>G = H − T·S; (dG)_T,P ≤ 0; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis sifat G = H − TS, 2) diferensialkan pada T dan P konstan, 3) simpulkan arah spontan selalu menuju G yang lebih rendah hingga dG = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu reaksi berjalan spontan ke kanan bila ΔG bernilai negatif, ke kiri bila positif, dan tepat setimbang bila ΔG = 0. Latihan: jelaskan arti fisik perubahan entalpi dan entropi pada persamaan ΔG = ΔH − T·ΔS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan formal fungsi Helmholtz untuk sistem bom kalorimeter penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis pembentukan konstanta kesetimbangan K_p di Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan reaksi eksotermik (ΔH negatif) pasti selalu spontan pada semua suhu.</p>
  </details>

  <details>
  <summary><h3>C. Potensial Kimia dan Perubahan Gibbs Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2C mengulas Potensial Kimia dan Perubahan Gibbs Reaksi dalam kerangka kesetimbangan termodinamika dan kriteria kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan energi bebas Gibbs molar parsial setiap spesies dengan syarat kesetimbangan reaksi.</p>
  <h4>Poin bahasan</h4><p>Persamaan kesetimbangan kimia Σν_i·μ_i = 0; interpretasi keseimbangan &#x27;tarik-menarik&#x27; antara energi bebas reaktan dan produk.</p>
  <h4>Definisi &amp; notasi</h4><p>μ_i = (∂G/∂N_i)_T,P,N_j; Σν_P·μ_P = Σν_R·μ_R; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan μ_i = ḡ_i°(T) + R_u·T·ln(P_i/P_ref) untuk gas ideal, 2) substitusikan ke Σν_i·μ_i = 0, 3) pisahkan suku standar dari suku tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk reaksi aA + bB ↔ cC + dD, syarat setimbang ditulis sebagai c·μ_C + d·μ_D = a·μ_A + b·μ_B. Latihan: identifikasi tanda suku logaritma bila tekanan parsial P_i di bawah 1 atm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aktivitas ion dalam larutan elektrolit (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menurunkan langsung persamaan inti ΔG° = −R_u·T·ln(K_p) di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan potensial kimia μ_i dengan entalpi pembentukan h_f°.</p>
  </details>

  <details>
  <summary><h3>D. Batas Kesetimbangan Kimia vs Kecepatan Reaksi (Kinetika)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2D mengulas Batas Kesetimbangan Kimia vs Kecepatan Reaksi (Kinetika) dalam kerangka kesetimbangan termodinamika dan kriteria kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan apa yang mungkin terjadi (termodinamika) dari seberapa cepat itu terjadi (kinetika).</p>
  <h4>Poin bahasan</h4><p>Contoh campuran H2 dan O2 di suhu ruang yang secara termodinamika sangat condong membentuk H2O namun tak bereaksi tanpa percikan; peran katalis tidak menggeser nilai K_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Termodinamika = titik akhir; Kinetika = waktu tempuh; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan Termodinamika untuk menentukan komposisi maksimum yang mungkin, 2) ketahui bahwa katalis hanya mempercepat jalan menuju titik setimbang yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan katalis pada sintesis amonia (N2 + 3 H2 ↔ 2 NH3) menaikkan laju produksi secara drastis namun tidak mengubah nilai K_p pada suhu tersebut. Latihan: jelaskan mengapa NO_x bisa &#x27;terjebak&#x27; di gas buang mobil meski suhu sudah turun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan laju reaksi Arrhenius atau teori tumbukan (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas cakupan terhadap bidang 07 KIMIA.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim katalis mampu menghasilkan produk melampaui batas kesetimbangan termodinamika.</p>
  </details>

  <details>
  <summary><h3>E. Visualisasi Kurva Energi Bebas Gibbs terhadap Kemajuan Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2E mengulas Visualisasi Kurva Energi Bebas Gibbs terhadap Kemajuan Reaksi dalam kerangka kesetimbangan termodinamika dan kriteria kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca letak titik minimum pada grafik G vs α untuk memahami reaksi sempurna vs parsial.</p>
  <h4>Poin bahasan</h4><p>Bentuk lembah kurva G(α); mengapa pada suhu sangat tinggi titik minimum bergeser menjauh dari konversi 100% akibat kontribusi entropi pencampuran.</p>
  <h4>Definisi &amp; notasi</h4><p>α_eq = posisi minimum kurva G(α); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot G relatif terhadap nilai α dari 0 ke 1, 2) temukan titik bergradien nol (dG/dα = 0), 3) baca fraksi konversi kesetimbangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahkan pada reaksi sangat kuat seperti pembentukan CO2, pada suhu 2.500 K titik minimum Gibbs berada di sekitar α_disosiasi = 14,24% (bukan 0%!). Latihan: jelaskan mengapa mencampur produk sedikit justru menurunkan nilai G di dekat α = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan turunan kedua kestabilan termodinamika multi-komponen.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka perhitungan energi bebas Gibbs standar pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap reaksi kimia selalu berjalan sampai salah satu pereaksi habis tepat 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Energi Bebas Gibbs Pembentukan dan ΔG° Reaksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara menghitung perubahan energi bebas Gibbs standar (ΔG°) pada berbagai suhu dan mengaitkannya dengan konstanta K_p.</p>

  <details>
  <summary><h3>A. Energi Bebas Gibbs Pembentukan Standar (ḡ_f°)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3A mengulas Energi Bebas Gibbs Pembentukan Standar (ḡ_f°) dalam kerangka energi bebas gibbs pembentukan dan δg° reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai ḡ_f° dari tabel referensi dan memahami titik nol bagi unsur murni stabil.</p>
  <h4>Poin bahasan</h4><p>Referensi T_ref = 298,15 K dan P_ref = 1 atm (atau 1 bar); nilai ḡ_f° = 0 untuk O2, N2, H2, dan C(grafit) pada keadaan standar.</p>
  <h4>Definisi &amp; notasi</h4><p>ḡ_f° (kJ/kmol atau kJ/mol); ΔG° = Σν_P·ḡ_f,P° − Σν_R·ḡ_f,R°; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa satuan tabel (kJ/kmol vs kJ/mol), 2) kalikan tiap nilai dengan koefisien stoikiometri, 3) kurangkan total reaktan dari total produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 298 K, ΔG° bernilai negatif sangat besar untuk reaksi pembakaran karbon atau hidrogen sehingga reaksi berlangsung hampir tuntas ke kanan. Latihan: sebutkan unsur referensi dengan ḡ_f° = 0 pada 25 °C dan 1 atm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan fungsi partisi statistik molekuler (fisika statistik).</p>
  <h4>Keterkaitan</h4><p>Memakai notasi pembentukan yang sejalan dengan Buku 69 (Termokimia).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan satuan kJ/mol dan kJ/kmol dalam satu penjumlahan ΔG°.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung ΔG° pada Suhu Tinggi Non-Standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3B mengulas Menghitung ΔG° pada Suhu Tinggi Non-Standar dalam kerangka energi bebas gibbs pembentukan dan δg° reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan Gibbs standar pada suhu ruang bakar (1.000–3.000 K) menggunakan tabel h̄(T) dan s̄°(T).</p>
  <h4>Poin bahasan</h4><p>Rumus ΔG°(T) = ΔH°(T) − T·ΔS°(T); cara cepat memanfaatkan tabel JANAF/NIST yang sudah memuat fungsi Gibbs tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>ḡ°(T) = h̄(T) − T·s̄°(T); ΔG°(T) = Σν_P·ḡ_P°(T) − Σν_R·ḡ_R°(T); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil h̄_f° dan Δh̄(T) serta s̄°(T) tiap spesies pada suhu T, 2) hitung ΔH°(T) dan ΔS°(T), 3) substitusikan ke ΔG°(T) = ΔH°(T) − T·ΔS°(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk reaksi CO + 0,5 O2 ↔ CO2 pada T = 2.000 K, nilai ΔG° ≈ −109,0 MJ/kmol (−109.000 kJ/kmol) yang jauh lebih kecil besarnya dibanding pada 298 K. Latihan: hitung ΔG° saat ΔH° = −283 MJ/kmol, ΔS° = −87 kJ/(kmol·K), dan T = 2.000 K (kunci: −109,0 MJ/kmol).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan polinom NASA-7 untuk entropi suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan nilai ΔG°(T) untuk perhitungan K_p di subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai ḡ_f° pada suhu 298 K secara langsung untuk menghitung konstanta K_p pada 2.000 K.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan Fundamental ΔG° = −R_u · T · ln(K_p)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3C mengulas Hubungan Fundamental ΔG° = −R_u · T · ln(K_p) dalam kerangka energi bebas gibbs pembentukan dan δg° reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung konstanta kesetimbangan K_p langsung dari nilai energi bebas Gibbs standar.</p>
  <h4>Poin bahasan</h4><p>Konstanta gas universal R_u = 8,31446 kJ/(kmol·K); konversi dari ln(K_p) ke K_p = exp(−ΔG° / (R_u·T)); sensitivitas eksponensial terhadap galat ΔG°.</p>
  <h4>Definisi &amp; notasi</h4><p>ln(K_p) = −ΔG°(T) / (R_u · T); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan ΔG° dalam kJ/kmol dan T dalam Kelvin, 2) bagi −ΔG° dengan (8,31446 × T), 3) ambil fungsi eksponensial e^x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada T = 2.000 K dan ΔG° = −109.000 kJ/kmol, diperoleh ln(K_p) = 6,555 sehingga K_p = 702,6. Latihan: hitung nilai K_p tepat ketika ΔG° = 0 (kunci: 1,00).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakpastian data spektroskopi konstanta NIST.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama dari Bab 2–3 menuju Bab 4 (Aplikasi K_p).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi logaritma basis 10 (log) alih-alih logaritma natural (ln) pada rumus ΔG° = −R_u·T·ln(K_p).</p>
  </details>

  <details>
  <summary><h3>D. Arti Fisik Nilai K_p Sangat Besar, Mendekati 1, dan Sangat Kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3D mengulas Arti Fisik Nilai K_p Sangat Besar, Mendekati 1, dan Sangat Kecil dalam kerangka energi bebas gibbs pembentukan dan δg° reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan besarnya K_p tanpa harus menyelesaikan persamaan aljabar derajat tinggi.</p>
  <h4>Poin bahasan</h4><p>K_p sangat besar (produk mendominasi); K_p ≈ 1 (reaktan dan produk sebanding); K_p sangat kecil (reaksi hampir tidak berjalan).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔG° negatif besar → K_p besar; ΔG° positif besar → K_p kecil; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) perhatikan orde besaran K_p, 2) periksa arah reaksi yang tertulis (reaksi terbalik membalik nilai K_p menjadi 1/K_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 2.000 K, pembentukan CO2 memiliki K_p = 702,6 sehingga kebalikannya (disosiasi CO2) memiliki K_p,d = 1/702,6 = 0,00142. Latihan: tentukan nilai K_p bila reaksi CO + 0,5 O2 ↔ CO2 dikalikan dua menjadi 2 CO + O2 ↔ 2 CO2 (kunci: 702,6^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme reaksi berantai radikal bebas.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pengecekan kewajaran jawaban pada Bab 6–12.</p>
  <h4>Kesalahan umum</h4><p>Lupa memangkatkan nilai K_p ketika seluruh koefisien reaksi kimia dikalikan dua.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh Penulisan Arah Reaksi dan Kelipatan Koefisien</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3E mengulas Pengaruh Penulisan Arah Reaksi dan Kelipatan Koefisien dalam kerangka energi bebas gibbs pembentukan dan δg° reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan aljabar manipulasi konstanta K_p untuk reaksi bertingkat atau digabungkan.</p>
  <h4>Poin bahasan</h4><p>Membalik reaksi → K_p baru = 1/K_p; mengalikan koefisien dengan n → K_p baru = (K_p)^n; menjumlahkan dua reaksi → K_p total = K_p1 × K_p2.</p>
  <h4>Definisi &amp; notasi</h4><p>K_gabungan = K_1 · K_2; K_balik = 1 / K; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah persamaan reaksi di tabel persis sama dengan persamaan soal, 2) terapkan aturan pangkat/kebalikan sebelum memasukkan ke tabel ICE, 3) verifikasi satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengetahui K_p pembentukan CO2 (702,6) langsung memberi K_p reaksi water-gas shift bila digabung dengan K_p pembentukan H2O. Latihan: hitung K_p untuk 2 CO2 ↔ 2 CO + O2 pada 2.000 K (kunci: 0,00142^2 ≈ 2,02 × 10^-6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manipulasi matriks stoikiometri reaksi banyak tahap.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka penerapan langsung K_p di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai K_p (bukan mengalikannya) ketika dua persamaan reaksi kimia dijumlahkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Konstanta Kesetimbangan Tekanan (K_p)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bentuk operasional hukum aksi massa berbasis tekanan parsial dan fraksi mol untuk menyelesaikan komposisi campuran gas ideal.</p>

  <details>
  <summary><h3>A. Hukum Aksi Massa dalam Bentuk Tekanan Parsial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4A mengulas Hukum Aksi Massa dalam Bentuk Tekanan Parsial dalam kerangka konstanta kesetimbangan tekanan (k_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspresi K_p untuk sebarang reaksi gas ideal secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Rasio produk terhadap reaktan dipangkatkan koefisien stoikiometri; tekanan referensi standar P_ref = 1 atm sehingga K_p secara formal tidak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p = [(P_C/P_ref)^c · (P_D/P_ref)^d] / [(P_A/P_ref)^a · (P_B/P_ref)^b]; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tempatkan produk di pembilang dan reaktan di penyebut, 2) pangkatkan tiap tekanan parsial dengan koefisiennya, 3) pastikan semua P_i memakai satuan atm (sesuai P_ref tabel).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk disosiasi CO2 ↔ CO + 0,5 O2, ditulis K_p = (P_CO · P_O2^0,5) / P_CO2. Latihan: tuliskan rumus K_p untuk reaksi sintesis amonia N2 + 3 H2 ↔ 2 NH3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rasio aktivitas fugacity untuk gas bertekanan di atas 50 bar.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan hasil ΔG° Bab 3C pada persamaan aljabar campuran.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tekanan parsial dalam satuan kPa langsung ke dalam nilai K_p tabel berbasis 1 atm tanpa membagi 101,325.</p>
  </details>

  <details>
  <summary><h3>B. Ekspresi K_p dalam Bentuk Mol Setimbang dan Tekanan Total</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4B mengulas Ekspresi K_p dalam Bentuk Mol Setimbang dan Tekanan Total dalam kerangka konstanta kesetimbangan tekanan (k_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan tekanan parsial menjadi bentuk praktis berbasis jumlah mol N_i dari tabel ICE.</p>
  <h4>Poin bahasan</h4><p>Substitusi P_i = (N_i / N_tot) · P; munculnya faktor pengali (P / N_tot)^Δn yang langsung memperlihatkan pengaruh tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p = [(N_C^c · N_D^d) / (N_A^a · N_B^b)] × (P / N_tot)^Δn; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) salin baris E dari tabel ICE (Bab 1E), 2) hitung Δn, 3) kalikan rasio mol berpangkat koefisien dengan (P / N_tot)^Δn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 1 kmol CO2 ↔ CO + 0,5 O2 (Δn = +0,5), K_p = [α·(0,5α)^0,5 / ((1−α)·(1+0,5α)^0,5)] · P^0,5. Latihan: sederhanakan ekspresi K_p saat Δn = 0 (kunci: faktor P/N_tot hilang).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek volume kondensat cair.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama untuk menghitung persen disosiasi di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor (P/N_tot)^Δn ketika menulis K_p langsung dalam variabel mol N_i.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Tekanan Memengaruhi Reaksi Saat Δn ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4C mengulas Mengapa Tekanan Memengaruhi Reaksi Saat Δn ≠ 0 dalam kerangka konstanta kesetimbangan tekanan (k_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pergeseran komposisi setimbang terhadap tekanan secara aljabar sekaligus sesuai asas Le Chatelier.</p>
  <h4>Poin bahasan</h4><p>K_p hanya fungsi suhu T (bukan P); untuk menjaga K_p tetap konstan saat P berubah, rasio mol wajib bergeser jika Δn ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Δn positif: naikkan P → geser kiri (disosiasi turun); Δn negatif: naikkan P → geser kanan; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa nilai Δn, 2) terapkan perubahan P pada faktor (P/N_tot)^Δn, 3) arahkan pergeseran mol untuk mengimbangi perubahan P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada disosiasi CO2 di suhu 2.000 K (K_p,d = 0,00142), menaikkan tekanan dari 1 atm menjadi 10 atm menekan persen disosiasi dari 1,58% turun menjadi 0,74%! Latihan: jelaskan efek menaikkan tekanan pada sintesis amonia (Δn = −2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan K_p akibat efek Poynting pada tekanan ribuan atmosfer.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan validitas kuantitatif asas Le Chatelier melalui rumus Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai K_p ikut membesar saat tekanan total P dinaikkan.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Tekanan Referensi 1 atm vs 1 bar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4D mengulas Perbedaan Tekanan Referensi 1 atm vs 1 bar dalam kerangka konstanta kesetimbangan tekanan (k_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari galat kecil (≈ 1,3%) akibat perbedaan standar tekanan pada tabel buku teks berbeda.</p>
  <h4>Poin bahasan</h4><p>Nilai 1 atm = 101,325 kPa = 1,01325 bar; perbedaan berpengaruh jika Δn ≠ 0 (terutama saat |Δn| ≥ 2).</p>
  <h4>Definisi &amp; notasi</h4><p>K_p(bar) = K_p(atm) × (1,01325)^Δn; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek catatan kaki tabel K_p apakah memakai basis 1 atm atau 1 bar, 2) sesuaikan satuan P dalam perhitungan agar cocok dengan basis tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk reaksi CO2 ↔ CO + 0,5 O2 (Δn = 0,5), perbedaan antara basis atm dan bar hanya faktor √1,01325 ≈ 1,0066 (0,66%). Latihan: hitung rasio konversi bila Δn = −2 (kunci: 0,974).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas standar IUPAC penuh di luar konteks tekanan referensi.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian data saat menggunakan referensi gabungan NIST dan buku teks.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai K_p tabel berbasis bar namun memasukkan tekanan dalam atm pada reaksi dengan |Δn| besar.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Menyelesaikan Persamaan Non-Linier K_p</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4E mengulas Strategi Menyelesaikan Persamaan Non-Linier K_p dalam kerangka konstanta kesetimbangan tekanan (k_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan metode biseksi atau iterasi sederhana untuk mencari akar α pada persamaan berpangkat pecahan.</p>
  <h4>Poin bahasan</h4><p>Batas fisik domain akar (0 hingga 1); metode coba-banding (trial-and-error) sistematis; validasi kembali hasil ke persamaan K_p awal.</p>
  <h4>Definisi &amp; notasi</h4><p>f(α) = K_p,hitung(α) − K_p,tabel = 0; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih tebakan awal α dalam rentang (0, 1), 2) evaluasi sisi kanan persamaan, 3) persempit interval hingga galat relatif di bawah 0,1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada disosiasi CO2 di 2.500 K dan 1 atm (K_p,d = 1/23,36 = 0,0428), iterasi numerik memberi α = 14,24%. Latihan: uji tebakan α = 0,10 dan α = 0,15 untuk melihat tanda galatnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solver Jacobian Newton-Raphson multi-variabel.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pengerjaan soal disosiasi Bab 6 dan pembakaran Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi &#x27;α sangat kecil (1−α ≈ 1)&#x27; saat nilai α sebenarnya sudah di atas 10%.</p>
  </details>

  <details>
  <summary><h3>F. Contoh Verifikasi Pembacaan K_p terhadap Data Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4F mengulas Contoh Verifikasi Pembacaan K_p terhadap Data Suhu Tinggi dalam kerangka konstanta kesetimbangan tekanan (k_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi hubungan suhu, K_p, dan arah disosiasi pada pasangan data nyata.</p>
  <h4>Poin bahasan</h4><p>Membandingkan K_p reaksi pembentukan CO2 pada 2.000 K (702,6) dan 2.500 K (23,36); arti fisik bahwa suhu lebih tinggi merusak kestabilan molekul CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p turun tajam saat T naik pada reaksi eksotermik; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan K_p pada dua suhu, 2) pastikan arah perubahan sesuai tanda ΔH°, 3) konversikan ke perubahan persen disosiasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu dari 2.000 K ke 2.500 K menjatuhkan K_p pembentukan CO2 dari 702,6 ke 23,36 dan melonjakkan disosiasi dari 1,58% menjadi 14,24%. Latihan: prediksi apakah disosiasi H2O akan meningkat atau menurun saat suhu naik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ionisasi plasma di atas 4.000 K.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi pengantar K_c pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan suhu selalu mendorong reaksi ke arah pembentukan produk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Konstanta Kesetimbangan Konsentrasi (K_c) dan Konversi K_p–K_c</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan konstanta berbasis tekanan (K_p) dengan konstanta berbasis konsentrasi molar (K_c) yang lazim dipakai pada ilmu kimia dan teknik reaktor.</p>

  <details>
  <summary><h3>A. Definisi K_c dalam Satuan Konsentrasi Molar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5A mengulas Definisi K_c dalam Satuan Konsentrasi Molar dalam kerangka konstanta kesetimbangan konsentrasi (k_c) dan konversi k_p–k_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspresi hukum aksi massa memakai konsentrasi molar [i] = n_i / V.</p>
  <h4>Poin bahasan</h4><p>Hubungan [i] = P_i / (R·T) untuk gas ideal; pemakaian mol/L (M) pada literatur kimia; perhatikan satuan konsentrasi eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>K_c = ([C]^c · [D]^d) / ([A]^a · [B]^b); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi jumlah mol tiap spesies menjadi konsentrasi molar dengan membagi volume wadah V (L atau m^3), 2) substitusikan ke rasio produk/reaktan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reaksi pada volume wadah tetap V = 10 L lebih mudah ditulis dalam konsentrasi molar [i] = n_i/10 dibanding menghitung tekanan total terlebih dahulu. Latihan: tuliskan rumus K_c untuk N2 + 3 H2 ↔ 2 NH3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesetimbangan asam-basa atau kelarutan garam larutan encer (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi teknik mesin (K_p) dengan notasi kimia umum (K_c).</p>
  <h4>Kesalahan umum</h4><p>Menghitung K_c memakai jumlah mol langsung tanpa membaginya dengan volume wadah V.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan dan Aplikasi Rumus K_p = K_c · (R_u · T)^Δn</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5B mengulas Penurunan dan Aplikasi Rumus K_p = K_c · (R_u · T)^Δn dalam kerangka konstanta kesetimbangan konsentrasi (k_c) dan konversi k_p–k_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nilai K_p ke K_c dan sebaliknya dengan disiplin satuan konstanta gas R.</p>
  <h4>Poin bahasan</h4><p>Pemilihan R = 0,082057 L·atm/(mol·K) bila P dalam atm dan konsentrasi dalam mol/L; kasus khusus Δn = 0 menghasilkan K_p = K_c.</p>
  <h4>Definisi &amp; notasi</h4><p>K_c = K_p / (R · T)^Δn; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan Δn gas, 2) pilih nilai R yang cocok dengan satuan P dan V, 3) pastikan T dalam Kelvin dan lakukan pemangkatan eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sintesis amonia (N2 + 3 H2 ↔ 2 NH3, Δn = −2) pada T = 700 K dan K_p = 1,00 × 10^-4 (basis atm), maka K_c = 1,00×10^-4 / (0,082057×700)^−2 = 0,330 (L/mol)^2. Latihan: hitung K_c bila Δn = 0 dan K_p = 12,5 (kunci: 12,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstanta aktivitas termodinamika larutan tak ideal.</p>
  <h4>Keterkaitan</h4><p>Memakai Δn dari Bab 1C dan K_p dari Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memakai R = 8,314 kJ/(kmol·K) untuk mencampur satuan atm dan mol/L pada rumus K_p = K_c(RT)^Δn.</p>
  </details>

  <details>
  <summary><h3>C. Kapan K_c Lebih Praktis daripada K_p</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5C mengulas Kapan K_c Lebih Praktis daripada K_p dalam kerangka konstanta kesetimbangan konsentrasi (k_c) dan konversi k_p–k_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan metrik terbaik antara analisis volume tetap (reaktor batch) dan tekanan tetap (ruang bakar aliran).</p>
  <h4>Poin bahasan</h4><p>Sistem volume tetap (silinder/tangki kaku) → K_c; sistem tekanan tetap (boiler, turbin gas, atmosfer) → K_p.</p>
  <h4>Definisi &amp; notasi</h4><p>K_c vs K_p berdasarkan variabel kontrol; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah soal mengunci tekanan P atau volume V, 2) pilih K_p untuk P konstan dan K_c untuk V konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembakaran bensin di ruang bakar turbin gas bertekanan konstan 15 atm, K_p jauh lebih alami dipakai karena tekanan parsial langsung terhubung ke P_tot. Latihan: pilih metrik yang paling praktis untuk reaksi di dalam tabung bom kaku.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi kinetika ruang bakar silinder mesin torak.</p>
  <h4>Keterkaitan</h4><p>Menegaskan efisiensi perhitungan lintas sistem termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Mengubah bolak-balik K_p ke K_c tanpa kebutuhan sehingga menambah peluang galat satuan.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Satuan Tekanan dan Volume pada Konversi K_p–K_c</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5D mengulas Perbedaan Satuan Tekanan dan Volume pada Konversi K_p–K_c dalam kerangka konstanta kesetimbangan konsentrasi (k_c) dan konversi k_p–k_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan konsistensi dimensi antara mol/L vs kmol/m^3 saat menggunakan tabel internasional.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan 1 mol/L = 1 kmol/m^3; hubungan 1 bar = 0,08314 L·bar/(mol·K).</p>
  <h4>Definisi &amp; notasi</h4><p>1 mol/L = 1 kmol/m^3; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa basis tekanan K_p (atm vs bar), 2) pasangkan dengan R yang tepat (0,082057 untuk atm; 0,083145 untuk bar), 3) cek pangkat Δn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada reaksi N2 + 3 H2 ↔ 2 NH3, memakai R = 0,082057 pada K_p basis atm memberi K_c = 0,330 (L/mol)^2, sama nilainya dengan 0,330 (m^3/kmol)^2. Latihan: sebutkan nilai R bila tekanan dinyatakan dalam bar dan volume dalam liter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi ke satuan British (lbmol/ft^3).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi satuan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka 1 mol/L berbeda nilainya dari 1 kmol/m^3 (keduanya persis sama karena faktor 1.000 saling meniadakan).</p>
  </details>

  <details>
  <summary><h3>E. Latihan Konversi Multi-Reaksi K_p dan K_c</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5E mengulas Latihan Konversi Multi-Reaksi K_p dan K_c dalam kerangka konstanta kesetimbangan konsentrasi (k_c) dan konversi k_p–k_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kecepatan dan ketepatan konversi K_p–K_c pada tiga jenis reaksi berbeda (Δn negatif, nol, positif).</p>
  <h4>Poin bahasan</h4><p>Reaksi N2+3H2 ↔ 2NH3 (Δn = −2), CO+H2O ↔ CO2+H2 (Δn = 0), dan CO2 ↔ CO+0,5O2 (Δn = +0,5).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji balik K_p = K_c·(RT)^Δn; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung K_c dari K_p, 2) kalikan balik K_c dengan (RT)^Δn untuk memastikan K_p awal kembali tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 2.000 K untuk CO2 ↔ CO + 0,5 O2 (K_p,d = 0,00142, Δn = +0,5), diperoleh K_c = 0,00142 / √(0,082057 × 2.000) = 1,11 × 10^-4 (mol/L)^0,5. Latihan: hitung K_c untuk kebalikan reaksi (CO + 0,5 O2 ↔ CO2) pada suhu yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesetimbangan reaksi fase cair.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan penerapan persen disosiasi pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada nilai Δn negatif saat menghitung pembagian (RT)^Δn.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Persen Disosiasi dan Derajat Reaksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi seberapa besar molekul stabil (seperti CO2, H2O, dan N2O4) terurai kembali menjadi produk sederhana pada suhu tinggi atau tekanan rendah.</p>

  <details>
  <summary><h3>A. Definisi Derajat Disosiasi (α) dan Persen Disosiasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6A mengulas Definisi Derajat Disosiasi (α) dan Persen Disosiasi dalam kerangka persen disosiasi dan derajat reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan fraksi mol awal yang terurai dalam bentuk desimal maupun persentase.</p>
  <h4>Poin bahasan</h4><p>Definisi α = mol terdisosiasi / mol awal (rentang 0 sampai 1); persen disosiasi = α × 100%; hubungan langsung dengan sisa reaktan (1 − α).</p>
  <h4>Definisi &amp; notasi</h4><p>α = (N_0 − N_eq) / N_0; %disosiasi = 100% × α; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) definisikan α untuk 1 kmol pereaksi awal, 2) susun tabel ICE, 3) masukkan ke rumus K_p dan selesaikan α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila 1 kmol CO2 pada 2.500 K, 1 atm menyisakan 0,8576 kmol CO2 saat setimbang, maka α = 0,1424 atau persen disosiasi 14,24%. Latihan: hitung persen disosiasi jika sisa CO2 adalah 0,9842 kmol (kunci: 1,58%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pemutusan ikatan radikal bebas (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menerapkan tabel ICE Bab 1E dan persamaan K_p Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan persen disosiasi dengan fraksi mol produk y_CO (berbeda karena N_tot ikut berubah!).</p>
  </details>

  <details>
  <summary><h3>B. Analisis Disosiasi CO2 pada Suhu Ruang Bakar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6B mengulas Analisis Disosiasi CO2 pada Suhu Ruang Bakar dalam kerangka persen disosiasi dan derajat reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh suhu dan tekanan terhadap kestabilan molekul CO2.</p>
  <h4>Poin bahasan</h4><p>Disosiasi CO2 ↔ CO + 0,5 O2; mengapa kenaikan suhu dari 2.000 K ke 2.500 K menaikkan α hampir sepuluh kali lipat; peran tekanan tinggi menekan α.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p,d = [α·(0,5α)^0,5 / ((1−α)·(1+0,5α)^0,5)] · P^0,5; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil K_p,d dari tabel pada suhu T, 2) masukkan tekanan P (atm), 3) selesaikan α dengan iterasi biseksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 2.000 K, α = 1,58% (1 atm) dan turun ke 0,74% (10 atm); saat suhu naik ke 2.500 K pada 1 atm, α melonjak menjadi 14,24%! Latihan: bandingkan dampak kenaikan tekanan 10× pada 2.000 K (α turun lebih dari separuh).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi samping pembentukan jelaga (soot) karbon.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan kehilangan suhu nyala di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor tekanan total P^0,5 saat menyelesaikan disosiasi CO2 di mesin turbin gas bertekanan tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Pengantar Disosiasi H2O Menjadi H2 dan O2</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6C mengulas Pengantar Disosiasi H2O Menjadi H2 dan O2 dalam kerangka persen disosiasi dan derajat reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecenderungan disosiasi uap air terhadap CO2 pada suhu yang sama.</p>
  <h4>Poin bahasan</h4><p>Persamaan H2O ↔ H2 + 0,5 O2; bentuk aljabar identik dengan disosiasi CO2 namun nilai K_p,d H2O lebih kecil pada 2.000 K.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p,d(H2O) = (P_H2 · P_O2^0,5) / P_H2O; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan struktur tabel ICE yang sama dengan Bab 6B, 2) masukkan K_p,d khusus H2O pada suhu T, 3) bandingkan besar α terhadap CO2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 2.000 K dan 1 atm, uap air jauh lebih stabil dibanding CO2 sehingga persen disosiasinya lebih kecil daripada 1,58%. Latihan: jelaskan mengapa kedua gas ini tetap menyumbang rugi panas besar pada suhu 2.800 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas disosiasi menjadi radikal OH secara mendalam (reaksi simultan penuh).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan disosiasi utama produk pembakaran hidrokarbon.</p>
  <h4>Kesalahan umum</h4><p>Menganggap disosiasi CO2 dan H2O memiliki angka K_p yang sama karena bentuk stoikiometrinya mirip.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan Fraksi Mol Campuran dari Nilai α</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6D mengulas Perhitungan Fraksi Mol Campuran dari Nilai α dalam kerangka persen disosiasi dan derajat reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah nilai α yang telah ditemukan menjadi komposisi lengkap y_i dan tekanan parsial P_i.</p>
  <h4>Poin bahasan</h4><p>Substitusi balik α ke N_i dan N_tot; pemeriksaan penjumlahan Σy_i = 1 sebagai bukti konsistensi.</p>
  <h4>Definisi &amp; notasi</h4><p>y_CO2 = (1−α)/(1+0,5α); y_CO = α/(1+0,5α); y_O2 = 0,5α/(1+0,5α); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung N_tot = 1 + 0,5α, 2) bagi tiap mol setimbang dengan N_tot, 3) verifikasi Σy_i = 1,000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk α = 0,1424 (2.500 K, 1 atm), N_tot = 1,0712 sehingga y_CO2 = 0,8006, y_CO = 0,1329, dan y_O2 = 0,0665. Latihan: cek jumlah ketiga fraksi mol tersebut (kunci: tepat 1,0000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kromatografi gas buang eksperimental.</p>
  <h4>Keterkaitan</h4><p>Menyediakan komposisi akhir produk yang siap dipakai untuk neraca entalpi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan y_CO = α langsung tanpa membagi dengan N_tot = 1 + 0,5α.</p>
  </details>

  <details>
  <summary><h3>E. Aproksimasi Analitis untuk Derajat Disosiasi Kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6E mengulas Aproksimasi Analitis untuk Derajat Disosiasi Kecil dalam kerangka persen disosiasi dan derajat reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan persamaan pangkat pecahan saat α sangat kecil (mis. di bawah 5%) agar cepat dihitung manual.</p>
  <h4>Poin bahasan</h4><p>Mengambil 1 − α ≈ 1 dan 1 + 0,5α ≈ 1 menghasilkan bentuk tertutup α ≈ (√2 · K_p,d / √P)^(2/3); cek syarat validitas.</p>
  <h4>Definisi &amp; notasi</h4><p>α ≈ (2 · K_p,d^2 / P)^(1/3); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung taksiran cepat α menggunakan rumus pendekatan, 2) jika α di bawah 0,05 maka hasilnya akurat dalam ±2%, 3) jika di atas 0,05 wajib ulangi dengan iterasi eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 2.000 K, 1 atm (K_p,d = 0,00142), rumus aproksimasi memberi α ≈ (2×0,00142^2)^(1/3) = 1,59%, sangat dekat dengan solusi eksak 1,58%! Latihan: uji aproksimasi pada 2.500 K (K_p,d = 0,0428) dan bandingkan dengan eksak 14,24%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi deret Taylor orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar hubungan suhu van &#x27;t Hoff di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi α kecil untuk suhu ekstrem ketika disosiasi sebenarnya telah melampaui 10%–20%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengaruh Suhu terhadap Kesetimbangan: Persamaan van &#x27;t Hoff</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana konstanta K_p berubah terhadap suhu dan bagaimana menaksir entalpi reaksi (ΔH°) dari kemiringan kurva ln(K_p) terhadap 1/T.</p>

  <details>
  <summary><h3>A. Penurunan Persamaan Diferensial van &#x27;t Hoff</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7A mengulas Penurunan Persamaan Diferensial van &#x27;t Hoff dalam kerangka pengaruh suhu terhadap kesetimbangan: persamaan van &#x27;t hoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju perubahan ln(K_p) terhadap suhu dengan entalpi reaksi standar ΔH°.</p>
  <h4>Poin bahasan</h4><p>Turunan dari persamaan Gibbs–Helmholtz dan ΔG° = −R_u·T·ln(K_p); tanda positif pada reaksi endotermik dan negatif pada eksotermik.</p>
  <h4>Definisi &amp; notasi</h4><p>d(ln K_p) / dT = ΔH° / (R_u · T^2); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa tanda ΔH° (negatif = eksotermik, positif = endotermik), 2) tentukan apakah ln(K_p) naik atau turun saat T naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena pembentukan CO2 bersifat eksotermik (ΔH° = −283.000 kJ/kmol), kenaikan suhu T membuat turunan d(ln K_p)/dT bernilai negatif sehingga K_p turun tajam. Latihan: prediksi tanda d(ln K_p)/dT untuk reaksi disosiasi CO2 yang endotermik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan koreksi entalpi Kirchhoff integral penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi prediksi efek suhu di Bab 4F dan 6B.</p>
  <h4>Kesalahan umum</h4><p>Lupa kuadrat pada suhu T^2 pada bentuk diferensial van &#x27;t Hoff.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk Integral van &#x27;t Hoff (Asumsi ΔH° Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7B mengulas Bentuk Integral van &#x27;t Hoff (Asumsi ΔH° Konstan) dalam kerangka pengaruh suhu terhadap kesetimbangan: persamaan van &#x27;t hoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai K_p pada suhu baru T_2 jika diketahui K_p1 pada T_1 dan nilai ΔH° rata-rata.</p>
  <h4>Poin bahasan</h4><p>Bentuk praktis integrasi pada rentang suhu terbatas: ln(K_p2/K_p1) = −(ΔH°/R_u)·(1/T_2 − 1/T_1); syarat akurasi ΔH° relatif datar.</p>
  <h4>Definisi &amp; notasi</h4><p>ln(K_p2 / K_p1) = −(ΔH° / R_u) · (1/T_2 − 1/T_1); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan ΔH° dalam kJ/kmol dan R_u = 8,31446 kJ/(kmol·K), 2) masukkan T_1 dan T_2 dalam Kelvin, 3) hitung eksponensial untuk memperoleh K_p2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk CO + 0,5 O2 ↔ CO2 (ΔH° = −283.000 kJ/kmol), dari T_1 = 2.000 K (K_p1 = 702,6) ke T_2 = 2.500 K diperoleh ln(K_p2/K_p1) = −3,404 sehingga K_p2 = 23,36. Latihan: cek arah perubahan bila T diturunkan dari 2.000 K ke 1.500 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi polinomial Δc_p(T) panjang.</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara kuantitatif lonjakan disosiasi Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Salah urutan tanda (1/T_1 − 1/T_2 vs 1/T_2 − 1/T_1) yang membalik arah kenaikan K_p.</p>
  </details>

  <details>
  <summary><h3>C. Grafik Arrhenius/van &#x27;t Hoff: ln(K_p) vs 1/T</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7C mengulas Grafik Arrhenius/van &#x27;t Hoff: ln(K_p) vs 1/T dalam kerangka pengaruh suhu terhadap kesetimbangan: persamaan van &#x27;t hoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca entalpi reaksi rata-rata ΔH° langsung dari kemiringan garis lurus grafik eksperimen.</p>
  <h4>Poin bahasan</h4><p>Persamaan garis lurus y = m·x + c dengan y = ln(K_p), x = 1/T, dan kemiringan m = −ΔH°/R_u.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔH° = −R_u · slope; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot pasangan data ln(K_p) terhadap 1/T (K^-1), 2) hitung kemiringan garis lurus terbaik, 3) kalikan dengan −8,31446 kJ/(kmol·K) untuk memperoleh ΔH°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kemiringan positif menandakan reaksi eksotermik (ΔH° negatif), sedangkan kemiringan negatif menandakan reaksi endotermik (ΔH° positif). Latihan: hitung ΔH° jika grafik memiliki slope = +34.000 K (kunci: −282,7 MJ/kmol).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi statistik ketidakpastian kemiringan garis.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat verifikasi silang antara data tabel K_p dan data kalorimetri Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Memplot log_10(K_p) terhadap 1/T namun tetap memakai rumus −R_u tanpa faktor ln(10) = 2,3026.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir Batas Kesalahan Asumsi ΔH° Konstan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7D mengulas Menaksir Batas Kesalahan Asumsi ΔH° Konstan dalam kerangka pengaruh suhu terhadap kesetimbangan: persamaan van &#x27;t hoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan persamaan van &#x27;t Hoff dua-titik tetap akurat dan kapan harus memakai nilai ΔH° rata-rata.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecil Δc_p reaksi pada rentang suhu sempit; penggunaan ΔH° pada suhu rata-rata T_avg = (T_1+T_2)/2 untuk memperpanjang akurasi.</p>
  <h4>Definisi &amp; notasi</h4><p>T_avg = 0,5·(T_1 + T_2); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan rentang T_2 − T_1, 2) bila selisih suhu di atas 500 K gunakan tabel K_p langsung atau ΔH° pada suhu tengah, 3) laporkan margin ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada selang 2.000→2.500 K untuk CO + 0,5 O2 ↔ CO2, memakai ΔH° = −283 MJ/kmol sudah memberi estimasi orde besaran K_p sangat baik untuk analisis teknik awal. Latihan: sebutkan syarat agar grafik ln(K_p) vs 1/T melengkung tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulus tabel termodinamika presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin akurasi pemodelan termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi nilai ΔH° pada suhu 298 K melewati rentang suhu ribuan Kelvin tanpa pemeriksaan.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Pengaruh Suhu (Endotermik vs Eksotermik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7E mengulas Ringkasan Pengaruh Suhu (Endotermik vs Eksotermik) dalam kerangka pengaruh suhu terhadap kesetimbangan: persamaan van &#x27;t hoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum arah pergeseran reaksi akibat pemanasan atau pendinginan dalam satu matriks ringkas.</p>
  <h4>Poin bahasan</h4><p>Reaksi eksotermik (pembakaran, sintesis amonia): suhu rendah memaksimalkan K_p; reaksi endotermik (disosiasi, reforming): suhu tinggi memaksimalkan K_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaitan van &#x27;t Hoff dan asas Le Chatelier; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi tanda ΔH°, 2) kaitkan dengan konflik laju kinetika (seperti sintesis amonia yang butuh suhu cukup tinggi agar cepat namun suhu rendah agar K_p tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sintesis amonia (eksotermik), insinyur memilih suhu kompromi ~700 K disertai tekanan tinggi agar laju reaksi tetap cepat dan konversi ekonomis. Latihan: tentukan apakah pemanasan menguntungkan reaksi reforming metana yang endotermik.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang optimasi reaktor amonia Haber–Bosch industri (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka pengaruh tekanan &amp; inert di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan suhu selalu memperbesar hasil panen pada setiap reaksi industri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengaruh Tekanan, Volume, dan Gas Inert</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis pergeseran komposisi kesetimbangan akibat perubahan tekanan total, volume wadah, maupun penambahan gas inert tanpa mengubah nilai K_p.</p>

  <details>
  <summary><h3>A. Pergeseran Kesetimbangan akibat Perubahan Tekanan Total</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8A mengulas Pergeseran Kesetimbangan akibat Perubahan Tekanan Total dalam kerangka pengaruh tekanan, volume, dan gas inert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi arah pergeseran mol reaksi pada T konstan berdasarkan nilai Δn.</p>
  <h4>Poin bahasan</h4><p>Tiga kasus: Δn positif (tekanan tinggi menghambat produk), Δn negatif (tekanan tinggi mendukung produk), Δn = 0 (tidak bergantung pada tekanan).</p>
  <h4>Definisi &amp; notasi</h4><p>P_eff = (P / N_tot)^Δn; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung Δn gas, 2) ingat K_p tetap konstan pada T tetap, 3) geser reaksi ke sisi dengan jumlah mol gas lebih sedikit bila P dinaikkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan tekanan dari 1 atm ke 10 atm pada disosiasi CO2 (2.000 K, Δn = +0,5) memotong disosiasi dari 1,58% menjadi 0,74%. Latihan: jelaskan efek penurunan tekanan pada reaksi N2 + 3 H2 ↔ 2 NH3 (Δn = −2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem tekanan ekstrem berlian-landasan (GPa).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi kuantitatif dari Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaksi dengan Δn = 0 seperti water-gas shift dapat digeser komposisinya dengan menaikkan tekanan.</p>
  </details>

  <details>
  <summary><h3>B. Penambahan Gas Inert pada Tekanan Tetap vs Volume Tetap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8B mengulas Penambahan Gas Inert pada Tekanan Tetap vs Volume Tetap dalam kerangka pengaruh tekanan, volume, dan gas inert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua skenario injeksi gas mulia/N2 yang sering menjadi jebakan klasik.</p>
  <h4>Poin bahasan</h4><p>Pada P konstan: volume membesar, N_tot membesar, sehingga P_i turun — bekerja seperti penurunan tekanan (menggeser ke sisi mol lebih banyak!). Pada V konstan: P_i tidak berubah sehingga komposisi setimbang tidak bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>P_const: (P/N_tot)^Δn turun bila N_inert naik; V_const: [i] = n_i/V tetap; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan apakah wadah bertekanan tetap atau kaku (V tetap), 2) jika P tetap hitung N_tot baru termasuk gas inert, 3) jika V tetap simpulkan tidak ada pergeseran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembakaran udara (banyak N2 inert) bertekanan tetap 1 atm, penambahan N2 menaikkan N_tot sehingga memperbesar derajat disosiasi CO2 dibanding pembakaran oksigen murni pada suhu sama. Latihan: sebutkan efek menambah helium ke tangki kaku (V tetap) berisi CO2 setimbang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan suhu adiabatik akibat kapasitas panas gas inert (lihat Bab 9D).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tuntas peran komponen inert yang diperkenalkan di Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan penambahan gas inert tidak pernah memengaruhi kesetimbangan pada kondisi apa pun.</p>
  </details>

  <details>
  <summary><h3>C. Penambahan Salah Satu Pereaksi (Excess Air)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8C mengulas Penambahan Salah Satu Pereaksi (Excess Air) dalam kerangka pengaruh tekanan, volume, dan gas inert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana udara berlebih (excess air) menekan pembentukan CO akibat disosiasi.</p>
  <h4>Poin bahasan</h4><p>Kehadiran O2 berlebih di sisi produk disosiasi CO2 ↔ CO + 0,5 O2 menggeser kesetimbangan kembali ke kiri membentuk CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>N_O2,eq = N_O2,excess + 0,5α; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) masukkan mol O2 berlebih ke baris I tabel ICE, 2) perhatikan bahwa mol O2 tidak lagi nol di awal disosiasi, 3) hitung ulang α yang jauh lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sedikit oksigen berlebih pada ruang bakar boiler tidak hanya mencegah pembakaran tak sempurna fisik, tetapi juga secara termodinamika menekan disosiasi CO2 menjadi CO beracun. Latihan: jelaskan efek penambahan H2 berlebih pada reaksi H2O ↔ H2 + 0,5 O2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi rasio udara-bahan bakar mesin injeksi modern.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori kesetimbangan menuju praktik pembakaran Bab 9 dan kontrol NO_x pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek pengenceran N2 yang ikut terbawa bersama udara berlebih.</p>
  </details>

  <details>
  <summary><h3>D. Komparasi Kuantitatif: Tekanan vs Suhu terhadap Disosiasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8D mengulas Komparasi Kuantitatif: Tekanan vs Suhu terhadap Disosiasi dalam kerangka pengaruh tekanan, volume, dan gas inert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sensitivitas α terhadap perubahan tekanan 10× dibanding kenaikan suhu 500 K.</p>
  <h4>Poin bahasan</h4><p>Efek eksponensial suhu (van &#x27;t Hoff) jauh lebih dominan dibanding efek pangkat pecahan tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas T (eksponensial) vs P (aljabar berpangkat Δn); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) susun tabel kecil 2×2 variasi T (2.000/2.500 K) dan P (1/10 atm), 2) bandingkan lonjakan nilai α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada CO2, menaikkan P sebesar 10× menurunkan α dari 1,58% ke 0,74% (selisih −0,84%), sedangkan menaikkan T hanya 25% (2.000→2.500 K) melonjakkan α dari 1,58% ke 14,24% (+12,66%!). Latihan: tarik kesimpulan desain bagi insinyur turbin gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan sensitivitas turunan parsial penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 7 dan Bab 8 dalam satu perspektif rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Berupaya menghilangkan disosiasi suhu sangat tinggi semata dengan menaikkan tekanan ruang bakar sedikit.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Asas Le Chatelier dalam Persamaan Aljabar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8E mengulas Ringkasan Asas Le Chatelier dalam Persamaan Aljabar dalam kerangka pengaruh tekanan, volume, dan gas inert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan prinsip kualitatif Le Chatelier menjadi aturan matematis yang bebas keraguan.</p>
  <h4>Poin bahasan</h4><p>Setiap gangguan (T, P, komposisi) selalu direspons sistem untuk menjaga kesamaan sisi kiri (K_p(T)) dan sisi kanan (rasio mol × (P/N_tot)^Δn).</p>
  <h4>Definisi &amp; notasi</h4><p>K_p(T) = Q_p(N_i, P, N_tot); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) evaluasi apakah gangguan mengubah sisi kiri (hanya T!) atau sisi kanan (P, N_inert, N_i), 2) geser komposisi agar persamaan kembali seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tidak seperti tekanan dan inert, perubahan suhu selalu memaksa penyesuaian kedua sisi sekaligus karena nilai K_p(T) ikut berganti. Latihan: uji aturan tersebut pada kasus ekstraksi produk uap dari reaktor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan Le Chatelier pada kesetimbangan fase larutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan studi aplikasi pembakaran Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai asas Le Chatelier secara verbal tanpa memeriksa apakah Δn bernilai nol atau tidak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi Pembakaran: Disosiasi pada Suhu Nyala Adiabatik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa suhu nyala adiabatik aktual di ruang bakar selalu lebih rendah dari perhitungan pembakaran sempurna tanpa disosiasi.</p>

  <details>
  <summary><h3>A. Mengapa Suhu Nyala Aktual Lebih Rendah dari Nilai Teoretis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9A mengulas Mengapa Suhu Nyala Aktual Lebih Rendah dari Nilai Teoretis dalam kerangka aplikasi pembakaran: disosiasi pada suhu nyala adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme penyerapan kalor oleh reaksi disosiasi endotermik di suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Energi pembakaran sebagian terpakai memutus ikatan CO2 → CO + 0,5 O2 dan H2O → H2 + 0,5 O2; akibatnya energi termal untuk menaikkan suhu gas berkurang.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_hilang_disosiasi ≈ α · ΔH_disosiasi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung suhu nyala ideal tanpa disosiasi (referensi Buku 69), 2) ketahui bahwa pada T di atas 1.800–2.000 K disosiasi mulai memakan kalor, 3) estimasi penurunan suhu nyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada disosiasi CO2 sebesar 14,24% (2.500 K), energi yang terserap untuk mengurai 1 kmol CO2 sekitar 0,1424 × 283.000 = 40.300 kJ/kmol! Latihan: sebutkan dampak suhu nyala lebih rendah terhadap efisiensi termal turbin gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang neraca entalpi pembakaran dasar dari Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6–7 dengan topik pembakaran suhu tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh energi bahan bakar keluar sebagai panas sensibel pada suhu 3.000 K tanpa memperhitungkan disosiasi.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Iterasi Kopel Energi dan Kesetimbangan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9B mengulas Konsep Iterasi Kopel Energi dan Kesetimbangan Kimia dalam kerangka aplikasi pembakaran: disosiasi pada suhu nyala adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur iterasi untuk menemukan suhu nyala adiabatik dengan disosiasi.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan melingkar: suhu T menentukan K_p(T) → K_p menentukan komposisi α → komposisi α menentukan H_produk(T) → H_produk harus sama dengan H_reaktan.</p>
  <h4>Definisi &amp; notasi</h4><p>H_produk(T, α) = H_reaktan(T_in); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tebak suhu nyala T (lebih rendah dari T_ideal tanpa disosiasi), 2) cari K_p(T) dan hitung α, 3) hitung entalpi produk H_produk dan cek kecocokan dengan H_reaktan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika H_produk hasil tebakan masih lebih tinggi dari H_reaktan, turunkan tebakan T dan ulangi hingga selisih energi mendekati nol. Latihan: urutkan 4 langkah iterasi tersebut dalam sebuah diagram alir singkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma solver NASA-CEA multi-spesies penuh.</p>
  <h4>Keterkaitan</h4><p>Memadukan Hukum I (Buku 69) dengan Kesetimbangan Kimia (Buku 71).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai K_p pada suhu awal T_ideal tanpa memperbarui K_p ketika tebakan suhu T diturunkan.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Disosiasi terhadap Pembentukan CO dan O2 Sisa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9C mengulas Dampak Disosiasi terhadap Pembentukan CO dan O2 Sisa dalam kerangka aplikasi pembakaran: disosiasi pada suhu nyala adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa gas buang pembakaran suhu sangat tinggi tetap mengandung CO meski udara cukup.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan kimia lokal menghasilkan CO dan O2 bersamaan pada suhu tinggi; pendinginan cepat (quenching) dapat membekukan sebagian CO sebelum sempat bereaksi ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>CO2 ↔ CO + 0,5 O2 (keseimbangan dinamis); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur komposisi gas buang suhu tinggi, 2) bandingkan kadar CO terhadap prediksi keseimbangan pada suhu zona api, 3) evaluasi apakah pendinginan terlalu cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembakaran oksigen murni dengan bahan bakar gas, suhu sangat tinggi (&gt; 2.800 K) membuat sebagian CO2 tetap berada sebagai CO dan O2 bebas. Latihan: jelaskan mengapa membakar dengan udara bertekanan menghasilkan lebih sedikit CO disosiasi daripada membakar pada tekanan atmosfer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika oksidasi CO lengkap di ruang bakar (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal emisi gas buang dari prinsip termodinamika dasar.</p>
  <h4>Kesalahan umum</h4><p>Mengira keberadaan CO di gas buang hanya disebabkan kekurangan pasokan udara (campuran kaya).</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Pengenceran Nitrogen pada Pembakaran Udara vs Oksigen</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9D mengulas Pengaruh Pengenceran Nitrogen pada Pembakaran Udara vs Oksigen dalam kerangka aplikasi pembakaran: disosiasi pada suhu nyala adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penurunan suhu nyala akibat gas inert N2 terhadap penurunan akibat disosiasi.</p>
  <h4>Poin bahasan</h4><p>Pada pembakaran udara, N2 menyerap kalor sehingga suhu turun dari ~3.000 K (O2 murni) ke ~2.200 K (udara) — secara otomatis menekan disosiasi secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>T_flame(udara) jauh lebih rendah dari T_flame(O2 murni); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan kapasitas panas gas buang dengan dan tanpa N2, 2) evaluasi persentase disosiasi pada masing-masing suhu nyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembakaran metana dengan udara menghasilkan suhu nyala lebih rendah daripada dengan oksigen murni sehingga porsi disosiasi CO2 jauh lebih terkendali. Latihan: sebutkan satu kerugian energi dan satu keuntungan termodinamika dari kehadiran N2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembentukan NO_x Zeldovich secara kinetik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan efek gas inert Bab 8B dengan realitas pembakaran.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengenceran N2 hanya memperbesar disosiasi tanpa memperhitungkan efek penurunan suhunya yang jauh lebih kuat.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Peran Kesetimbangan Kimia pada Desain Ruang Bakar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9E mengulas Ringkasan Peran Kesetimbangan Kimia pada Desain Ruang Bakar dalam kerangka aplikasi pembakaran: disosiasi pada suhu nyala adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum mengapa insinyur mesin memakai batas suhu maksimum ruang bakar berbasis kesetimbangan dan material.</p>
  <h4>Poin bahasan</h4><p>Batas ketahanan material sudu turbin (~1.500–1.700 K), emisi NO_x/CO, serta efisiensi pembakaran aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>T_operasi = kompromi material, efisiensi, dan emisi; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan batas suhu maksimum material, 2) rancang pengenceran udara untuk menjaga suhu aman, 3) cek batas kesetimbangan emisi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membatasi suhu gas masuk turbin gas modern menjaga agar disosiasi rendah dan emisi CO tetap minimal. Latihan: sebutkan dua alasan non-termodinamik mengapa ruang bakar jarang dioperasikan di suhu nyala adiabatik puncak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi paduan superalloy sudu turbin.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi pembakaran Bab 9 dan membuka reaksi homogen/heterogen di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek pendinginan dinding ruang bakar saat membandingkan data lapangan dengan suhu nyala adiabatik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Reaksi Homogen vs Heterogen Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan reaksi satu fasa (gas saja) dari reaksi multi-fasa (gas dan padat/cair) serta menjelaskan cara menulis konstanta K_p untuk sistem heterogen.</p>

  <details>
  <summary><h3>A. Definisi Reaksi Homogen dan Heterogen</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10A mengulas Definisi Reaksi Homogen dan Heterogen dalam kerangka reaksi homogen vs heterogen pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan sistem reaksi berdasarkan jumlah fasa yang terlibat di dalam campuran.</p>
  <h4>Poin bahasan</h4><p>Homogen: semua reaktan dan produk berada pada satu fasa (contoh CO + 0,5 O2 ↔ CO2); Heterogen: melibatkan lebih dari satu fasa (contoh pembakaran karbon padat C_s + O2 ↔ CO2).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah fasa = 1 (homogen) vs lebih dari 1 (heterogen); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi label fasa (g, l, s) pada tiap spesies, 2) tentukan apakah seluruh spesies berada di fasa gas yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reaksi gasifikasi batubara C(s) + CO2(g) ↔ 2 CO(g) (reaksi Boudouard) adalah reaksi heterogen karena melibatkan fasa padat dan gas. Latihan: klasifikasikan 3 reaksi: H2O(l) ↔ H2O(g), CaCO3(s) ↔ CaO(s) + CO2(g), dan 2 SO2(g) + O2(g) ↔ 2 SO3(g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perpindahan massa difusi pori dalam partikel padat (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan kesetimbangan gas murni Bab 1–9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konsentrasi padatan murni seperti [C(s)] ke dalam persamaan rasio K_p atau K_c.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Penulisan K_p untuk Reaksi Heterogen (Aktivitas = 1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10B mengulas Aturan Penulisan K_p untuk Reaksi Heterogen (Aktivitas = 1) dalam kerangka reaksi homogen vs heterogen pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa padatan dan cairan murni tidak muncul dalam ekspresi konstanta K_p.</p>
  <h4>Poin bahasan</h4><p>Aktivitas termodinamika fasa padat/cair murni bernilai konstan ≈ 1 pada tekanan moderat; hanya spesies fasa gas yang masuk ke K_p.</p>
  <h4>Definisi &amp; notasi</h4><p>C(s) + CO2(g) ↔ 2 CO(g) ⇒ K_p = P_CO^2 / P_CO2; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tandai seluruh spesies berfasa padat (s) atau cair murni (l), 2) hilangkan spesies tersebut dari pembilang dan penyebut K_p, 3) pastikan zat padat tetap ada secara fisik agar kesetimbangan tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dekomposisi kapur CaCO3(s) ↔ CaO(s) + CO2(g), ekspresi kesetimbangannya sangat sederhana yaitu K_p = P_CO2! Latihan: tuliskan ekspresi K_p untuk reaksi C(s) + H2O(g) ↔ CO(g) + H2(g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi aktivitas larutan padat atau paduan logam.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan aturan Δn Bab 1C dengan kasus nyata multi-fasa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap zat padat tidak perlu hadir sama sekali di dalam reaktor karena tidak tertulis pada rumus K_p.</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi: Reaksi Boudouard dan Gasifikasi Karbon</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10C mengulas Aplikasi: Reaksi Boudouard dan Gasifikasi Karbon dalam kerangka reaksi homogen vs heterogen pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan contoh nyata industri tentang pentingnya reaksi heterogen dalam konversi bahan bakar padat.</p>
  <h4>Poin bahasan</h4><p>Kesetimbangan C(s) + CO2(g) ↔ 2 CO(g) pada tungku dan gasifier; suhu tinggi menggeser reaksi ke kanan menghasilkan gas CO bahan bakar (syngas).</p>
  <h4>Definisi &amp; notasi</h4><p>Δn = 2 − 1 = +1; reaksi endotermik kuat; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek pengaruh suhu (tinggi mendorong pembentukan CO) dan tekanan (rendah mendorong pembentukan CO), 2) hitung perbandingan P_CO dan P_CO2 dari K_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada gasifier suhu tinggi (&gt; 1.000 K), CO mendominasi campuran gas produk, sedangkan di suhu rendah reaksi bergeser ke kiri menghasilkan jelaga karbon padat (deposit karbon). Latihan: sebutkan dampak menaikkan tekanan pada reaksi Boudouard.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi unggun terfluidisasi gasifier (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterkaitan reaksi kimia dengan konversi energi termal.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembentukan jelaga karbon di saluran buang suhu sedang murni akibat kurang udara.</p>
  </details>

  <details>
  <summary><h3>D. Kesetimbangan Fasa sebagai Kasus Khusus Heterogen</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10D mengulas Kesetimbangan Fasa sebagai Kasus Khusus Heterogen dalam kerangka reaksi homogen vs heterogen pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menautkan penguapan air (tekanan jenuh P_sat) dengan hukum aksi massa sederhana.</p>
  <h4>Poin bahasan</h4><p>Proses H2O(l) ↔ H2O(g) memiliki K_p = P_H2O = P_sat(T); menyatukan kembali konsep tabel uap dengan persamaan van &#x27;t Hoff (Clausius–Clapeyron).</p>
  <h4>Definisi &amp; notasi</h4><p>d(ln P_sat)/dT = h_fg / (R·T^2); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali kesamaan matematis persamaan van &#x27;t Hoff dengan persamaan Clausius–Clapeyron, 2) terapkan untuk menaksir tekanan uap jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sifat air mendidih pada 1 atm tepat ketika P_sat(T) = 1 atm adalah wujud sederhana dari reaksi kesetimbangan heterogen dengan ΔG° = 0. Latihan: sebutkan arti fisik kalor penguapan h_fg dalam analogi ΔH° reaksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva binodal campuran biner destilasi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman Termodinamika Fasa dan Termodinamika Kimia.</p>
  <h4>Kesalahan umum</h4><p>Memandang hukum kesetimbangan kimia dan hukum tekanan uap jenuh sebagai dua teori yang sama sekali terpisah.</p>
  </details>

  <details>
  <summary><h3>E. Syarat Fisik Keberadaan Seluruh Fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10E mengulas Syarat Fisik Keberadaan Seluruh Fasa dalam kerangka reaksi homogen vs heterogen pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca mengecek ketersediaan massa zat padat agar rumus heterogen tetap valid.</p>
  <h4>Poin bahasan</h4><p>Jika seluruh padatan CaCO3 habis terurai, sistem berubah menjadi gas murni dan tidak lagi berada di titik kesetimbangan heterogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek batas neraca mol N_padat tetap di atas 0; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung berapa mol gas CO2 maksimum yang terbentuk pada tekanan P_CO2 = K_p, 2) pastikan jumlah mol padatan awal mencukupi kebutuhan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila wadah terlalu besar sehingga tekanan CO2 gagal mencapai nilai K_p meski seluruh kapur habis terurai, kesetimbangan heterogen tidak akan tercapai. Latihan: sebutkan variabel apa yang menentukan tekanan dekomposisi CaCO3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram fasa terner mineralogi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka pengantar sekilas reaktor kimia Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tekanan gas CO2 selalu tepat sama dengan K_p meskipun seluruh padatan CaCO3 sudah habis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pengantar Sekilas Reaktor Kimia dan Batas Bidang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi gambaran ringkas jenis reaktor utama (batch, CSTR, PFR) dari sudut neraca massa/energi pengantar tanpa memasuki desain reaktor bidang 07 KIMIA.</p>

  <details>
  <summary><h3>A. Gambaran Tiga Jenis Reaktor Dasar (Batch, CSTR, PFR)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11A mengulas Gambaran Tiga Jenis Reaktor Dasar (Batch, CSTR, PFR) dalam kerangka pengantar sekilas reaktor kimia dan batas bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri umum tiga model reaktor ideal dalam rekayasa proses.</p>
  <h4>Poin bahasan</h4><p>Batch (sistem tertutup tanpa aliran masuk-keluar), CSTR (aliran kontinu teraduk sempurna, kondisi seragam), dan PFR (aliran sumbat kontinu dalam pipa).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan aliran tunak vs tak tunak; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan apakah operasi bersifat kontinu atau terputus (batch), 2) kaitkan model aliran dengan konsep volume atur (Buku 65).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang bakar kontinu pada turbin gas secara konseptual lebih dekat ke model aliran tunak dibanding ruang bakar silinder mesin piston yang bersifat batch siklik. Latihan: pilih jenis reaktor yang sesuai untuk uji laboratorium skala kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan desain volume reaktor V = F_A0·∫dX/(−r_A) (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi batas cakupan dengan bidang 07 KIMIA.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan desain reaktor industri tercakup penuh di dalam buku Termodinamika Teknik.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Konversi Maksimum Termodinamika vs Konversi Aktual</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11B mengulas Konsep Konversi Maksimum Termodinamika vs Konversi Aktual dalam kerangka pengantar sekilas reaktor kimia dan batas bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas atas yang diizinkan K_p dari hasil nyata yang dicapai di reaktor.</p>
  <h4>Poin bahasan</h4><p>Konversi kesetimbangan X_eq sebagai langit-langit termodinamika; konversi aktual X_act ≤ X_eq karena keterbatasan waktu tinggal dan laju reaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>X_act ≤ X_eq; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung batas X_eq menggunakan K_p dari Bab 4–6, 2) bandingkan hasil pengukuran reaktor terhadap batas atas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hasil uji sebuah reaktor dilaporkan melebihi batas X_eq pada suhu dan tekanan yang sama, pasti terjadi galat ukur suhu/komposisi atau ada reaksi samping yang belum diperhitungkan. Latihan: sebutkan 2 faktor penyebab X_act jauh di bawah X_eq.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katalisis heterogen maupun keracunan katalis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman Termodinamika (Buku 71) sebagai pagar batas bagi desain Kimia.</p>
  <h4>Kesalahan umum</h4><p>Merancang reaktor raksasa untuk mengejar konversi 99% padahal batas X_eq termodinamika hanya 65%.</p>
  </details>

  <details>
  <summary><h3>C. Manajemen Panas Reaksi pada Reaktor (Isotermal vs Adiabatik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11C mengulas Manajemen Panas Reaksi pada Reaktor (Isotermal vs Adiabatik) dalam kerangka pengantar sekilas reaktor kimia dan batas bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tanda ΔH° reaksi dengan kebutuhan pendingin atau pemanas reaktor.</p>
  <h4>Poin bahasan</h4><p>Reaksi eksotermik menaikkan suhu reaktor adiabatik (risiko runaway atau pergeseran K_p balik); reaksi endotermik mendinginkan campuran sehingga perlu pasokan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇ = ΔH° · r_reaksi (pengantar neraca energi); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek tanda ΔH°, 2) identifikasi apakah sistem butuh jaket pendingin atau tungku pemanas untuk menjaga suhu optimum K_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada reaksi sintesis amonia (eksotermik), panas dilepas bertahap menggunakan pendingin antar-bed agar suhu tidak naik terlalu tinggi dan menjatuhkan nilai K_p. Latihan: jelaskan efek suhu jika reaksi disosiasi endotermik dijalankan secara adiabatik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kestabilan termal Semenov maupun runaway safety (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan neraca entalpi (Buku 69) dengan kendali suhu K_p (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelepasan panas reaksi saat mengevaluasi pergeseran kesetimbangan di dalam reaktor nyata.</p>
  </details>

  <details>
  <summary><h3>D. Pendaurulangan Aliran (Recycle) untuk Mengatasi Batas X_eq</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11D mengulas Pendaurulangan Aliran (Recycle) untuk Mengatasi Batas X_eq dalam kerangka pengantar sekilas reaktor kimia dan batas bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep sederhana bagaimana industri meningkatkan konversi total melampaui batas satu lintasan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan produk dari reaktan yang belum bereaksi lalu mengembalikan reaktan ke umpan masuk (mis. kondensasi NH3 cair dalam sintesis amonia).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi per lintasan vs konversi total; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung konversi satu lintasan X_eq, 2) pisahkan produk setelah keluar reaktor, 3) kembalikan sisa gas ke masukan untuk siklus berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski konversi satu lintasan sintesis amonia pada suhu industri hanya ~15%–25%, pemisahan produk dan recycle membuat efisiensi bahan baku total mendekati 98%. Latihan: jelaskan mengapa recycle membutuhkan pemisahan produk di setiap putaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kolom distilasi atau pemisah membran (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Memberikan gambaran utuh sistem proses secara singkat.</p>
  <h4>Kesalahan umum</h4><p>Mengira rendahnya nilai X_eq per lintasan selalu berarti suatu reaksi tidak layak secara ekonomi.</p>
  </details>

  <details>
  <summary><h3>E. Peta Batas Menuju Bidang 07 Kimia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11E mengulas Peta Batas Menuju Bidang 07 Kimia dalam kerangka pengantar sekilas reaktor kimia dan batas bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan topik lanjutan mana yang dipelajari pada buku-buku bidang Kimia dan Teknik Kimia.</p>
  <h4>Poin bahasan</h4><p>Kinetika reaksi penuh, mekanisme katalis, neraca massa pabrik lengkap, kimia organik, dan desain reaktor industri berada di luar cakupan Teknik Mesin/Termodinamika Teknik.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kurikulum lintas bidang; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan Buku 71 untuk menetapkan batas termodinamika K_p, K_c, disosiasi, dan ΔG°, 2) lanjutkan ke literatur bidang 07 KIMIA untuk desain reaktor detail.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur mesin menggunakan Buku 71 untuk menghitung disosiasi CO2 di turbin gas, sementara insinyur kimia melanjutkannya untuk merancang kolom sintesis amonia. Latihan: identifikasi topik mana yang cocok masuk ke buku ini vs bidang 07 KIMIA.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci struktur kurikulum nasional teknik kimia.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok aplikasi Bab 9–11 dan membuka topik lanjutan ringkas Bab 12–18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang reaktor industri lengkap hanya menggunakan data kesetimbangan K_p tanpa data kinetika.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pengantar Pembentukan NO_x dan Reaksi Simultan Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan reaksi suhu tinggi tambahan di ruang bakar (reaksi NO) serta konsep reaksi simultan tanpa memasuki simulasi kimia multipel kompleks.</p>

  <details>
  <summary><h3>A. Kesetimbangan Pembentukan NO di Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12A mengulas Kesetimbangan Pembentukan NO di Suhu Tinggi dalam kerangka pengantar pembentukan no_x dan reaksi simultan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa nitrogen udara mulai bereaksi dengan oksigen saat suhu melampaui 1.800 K.</p>
  <h4>Poin bahasan</h4><p>Reaksi 0,5 N2 + 0,5 O2 ↔ NO (Δn = 0, endotermik kuat); pengaruh eksponensial suhu terhadap K_p; ketidaktergantungan terhadap tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p = P_NO / (P_N2^0,5 · P_O2^0,5); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek nilai K_p pembentukan NO pada 2.000 K dan 2.500 K, 2) perhatikan bahwa Δn = 0 sehingga menaikkan tekanan tidak menekan NO secara termodinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena pembentukan NO bersifat endotermik, menurunkan suhu puncak ruang bakar adalah strategi utama menekan pembentukan NO kesetimbangan. Latihan: jelaskan mengapa NO tetap sulit dihindari pada mesin diesel bersuhu nyala tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme kinetika Zeldovich/prompt NO_x penuh (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip van &#x27;t Hoff Bab 7 dengan isu emisi termal.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tekanan ruang bakar menurunkan konsentrasi NO sebagaimana menekan disosiasi CO2.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Reaksi Simultan (CO2 dan H2O Bersamaan)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12B mengulas Konsep Reaksi Simultan (CO2 dan H2O Bersamaan) dalam kerangka pengantar pembentukan no_x dan reaksi simultan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa perhitungan kesetimbangan pembakaran nyata membutuhkan lebih dari satu persamaan K_p.</p>
  <h4>Poin bahasan</h4><p>Spesies CO2, CO, H2O, H2, dan O2 saling berbagi oksigen bebas yang sama; kebutuhan menyelesaikan dua persamaan K_p secara serentak bersama neraca atom C, H, dan O.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca atom: N_C, N_H, N_O konstan; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis neraca jumlah atom setiap unsur (C, H, O, N), 2) tulis persamaan K_p independen sejumlah derajat kebebasan reaksi, 3) selesaikan simultan dengan perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reaksi water-gas shift (CO + H2O ↔ CO2 + H2) merupakan kombinasi linier dari disosiasi CO2 dan H2O sehingga nilai K_p-nya otomatis diturunkan dari keduanya. Latihan: sebutkan mengapa neraca jumlah atom selalu berlaku meskipun reaksi kimia berjalan bolak-balik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membangun solver kimia multipel matriks penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan reaksi disosiasi CO2 (6B) dan H2O (6C).</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan disosiasi CO2 dan H2O secara terpisah sepenuhnya tanpa berbagi mol O2 yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Reaksi Water-Gas Shift (CO + H2O ↔ CO2 + H2)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12C mengulas Reaksi Water-Gas Shift (CO + H2O ↔ CO2 + H2) dalam kerangka pengantar pembentukan no_x dan reaksi simultan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan reaksi Δn = 0 ini sebagai contoh ideal reaksi simultan dan penyederhanaan aturan K_p.</p>
  <h4>Poin bahasan</h4><p>Aturan penggabungan K_p = K_p(CO2) / K_p(H2O); sifat tidak bergantung tekanan (Δn = 0); peran dalam produksi hidrogen dan gasifier.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p,WGS = (P_CO2 · P_H2) / (P_CO · P_H2O); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kurangkan persamaan H2 + 0,5 O2 ↔ H2O dari CO + 0,5 O2 ↔ CO2, 2) bagi nilai K_p masing-masing, 3) terapkan langsung untuk rasio produk syngas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena Δn = 0, nilai tekanan total P dan gas inert N2 sama-sama saling mencoret di dalam ekspresi K_p reaksi water-gas shift. Latihan: buktikan bahwa perubahan tekanan dari 1 atm ke 20 atm tidak menggeser komposisi WGS.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang reaktor shift katalitik bertingkat (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan aturan manipulasi K_p Bab 3E pada reaksi industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan angka K_p (bukan membaginya) saat mengurangkan satu reaksi dari reaksi lain.</p>
  </details>

  <details>
  <summary><h3>D. Neraca Unsur (Atom Balance) dalam Campuran Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12D mengulas Neraca Unsur (Atom Balance) dalam Campuran Reaktif dalam kerangka pengantar pembentukan no_x dan reaksi simultan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan stoikiometri reaksi dengan menghitung atom C, H, O, dan N sebelum dan sesudah reaksi.</p>
  <h4>Poin bahasan</h4><p>Hukum kekekalan massa pada tingkat atom (unsur tidak berubah meski molekul terpecah); menyusun persamaan pembantu selain K_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Σ(n_i · a_ij)_awal = Σ(n_i · a_ij)_setimbang; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) daftar jumlah atom C, H, O, N dari seluruh reaktan awal, 2) samakan dengan jumlah atom pada seluruh produk setimbang, 3) pakai untuk mengurangi jumlah variabel tak diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam disosiasi 1 kmol CO2, jumlah atom C selalu tepat 1 dan jumlah atom O selalu tepat 2 terlepas dari berapa pun nilai α. Latihan: verifikasi neraca atom O untuk α = 0,1424 pada CO2 ↔ CO + 0,5 O2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi nuklir transmutasi unsur.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat verifikasi cepat bebas kesalahan pada setiap tabel ICE.</p>
  <h4>Kesalahan umum</h4><p>Menyusun tabel reaksi kesetimbangan yang jumlah atom oksigennya berbeda antara baris awal dan setimbang.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Peran Termodinamika dalam Analisis Emisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12E mengulas Ringkasan Peran Termodinamika dalam Analisis Emisi dalam kerangka pengantar pembentukan no_x dan reaksi simultan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum jenis emisi mana yang dapat diprediksi oleh kesetimbangan K_p dan mana yang membutuhkan kinetika.</p>
  <h4>Poin bahasan</h4><p>Batas atas disosiasi CO/H2/O2 cukup akurat dengan K_p di zona api panas; NO_x dan jelaga sangat dikendalikan kinetika dan waktu tinggal.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p (batas termodinamika) vs laju pembakaran (kinetika); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung prediksi kesetimbangan sebagai batas referensi, 2) bandingkan dengan emisi terukur di cerobong, 3) nilai apakah reaksi sudah mencapai setimbang atau &#x27;membeku&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang turbin yang didinginkan sangat cepat sering menyimpan NO di atas nilai kesetimbangan suhu ruang karena laju reaksi balik terlalu lambat. Latihan: sebutkan satu emisi utama yang diprediksi sangat baik oleh batas suhu nyala.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar baku mutu emisi nasional secara pasal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka pembahasan kesalahan umum &amp; verifikasi di Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh emisi cerobong pabrik dapat dihitung hanya dengan tabel K_p pada suhu cerobong (300–450 K).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Kesetimbangan pada Proses Energi Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas contoh singkat peran K_p pada teknologi konversi energi modern seperti reforming metana dan gasifikasi biomassa.</p>

  <details>
  <summary><h3>A. Steam Methane Reforming (SMR) untuk Produksi Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13A mengulas Steam Methane Reforming (SMR) untuk Produksi Hidrogen dalam kerangka aplikasi kesetimbangan pada proses energi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran suhu tinggi dan tekanan sedang dalam memproduksi H2 dari metana dan uap air.</p>
  <h4>Poin bahasan</h4><p>Reaksi CH4 + H2O ↔ CO + 3 H2 (Δn = +2, endotermik kuat); hubungan arah pergeseran T dan P terhadap hasil H2.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p = (P_CO · P_H2^3) / (P_CH4 · P_H2O); Δn = +2; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa tanda ΔH° (positif → butuh suhu tinggi) dan Δn (+2 → tekanan rendah menguntungkan K_p), 2) pahami kompromi industri memakai tekanan menengah untuk menghemat ukuran pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena Δn = +2 dan endotermik, industri menjalankan reformer pada suhu tinggi (~1.000–1.150 K) agar K_p cukup besar untuk mengonversi metana menjadi hidrogen. Latihan: prediksi dampak menambah uap air berlebih terhadap konversi CH4.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tungku tabung katalis reformer (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh kaidah Bab 7–8 pada teknologi hidrogen modern.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan tekanan sangat tinggi untuk meningkatkan K_p reforming padahal Δn bernilai positif (+2).</p>
  </details>

  <details>
  <summary><h3>B. Konsep Awal Gasifikasi Biomassa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13B mengulas Konsep Awal Gasifikasi Biomassa dalam kerangka aplikasi kesetimbangan pada proses energi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan reaksi heterogen Boudouard (10C) dan water-gas shift (12C) pada konversi biomassa menjadi syngas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pembakaran penuh (pasokan O2 cukup) vs gasifikasi (pasokan O2 terbatas) untuk menghasilkan CO dan H2 sebagai bahan bakar gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Campuran produk utama: CO, H2, CO2, CH4, H2O, N2; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat rasio udara terhadap bahan bakar (equivalence ratio), 2) petakan reaksi heterogen utama arang karbon, 3) evaluasi potensi energi gas hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga suhu gasifier cukup tinggi mendorong reaksi endotermik Boudouard sehingga kadar CO dalam gas mampu-bakar meningkat. Latihan: sebutkan perbedaan tujuan antara tungku boiler biasa dan gasifier.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembersihan tar dan debu siklon gasifier.</p>
  <h4>Keterkaitan</h4><p>Menyatukan reaksi heterogen Bab 10 dan WGS Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio udara sedikit pada gasifier selalu menimbulkan kerugian karena tidak semua karbon langsung jadi CO2.</p>
  </details>

  <details>
  <summary><h3>C. Sel Bahan Bakar (Fuel Cell) sebagai Alternatif Non-Pembakaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13C mengulas Sel Bahan Bakar (Fuel Cell) sebagai Alternatif Non-Pembakaran dalam kerangka aplikasi kesetimbangan pada proses energi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hubungan langsung antara energi bebas Gibbs (−ΔG) dengan kerja listrik maksimum sel bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pembakaran biasa (dibatasi efisiensi Carnot) vs konversi elektrokimia H2 + 0,5 O2 → H2O yang dibatasi langsung oleh ΔG reaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>W_listrik,max = −ΔG = n · F · E_sel; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil ΔG° pembentukan H2O pada suhu kerja sel, 2) bagi dengan (−n·F) untuk mendapat tegangan ideal Nernst, 3) bandingkan dengan efisiensi pembakaran biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: energi bebas Gibbs yang menentukan nilai K_p di Bab 3 ternyata merupakan ukuran langsung kerja listrik maksimum yang bisa dipanen tanpa melalui panas dan turbin! Latihan: sebutkan satu keunggulan termodinamika sel bahan bakar dibanding mesin kalor Carnot.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika overpotensial elektroda maupun desain membran PEMFC.</p>
  <h4>Keterkaitan</h4><p>Memperluas makna fisis ΔG melampaui reaksi gas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi ideal sel bahan bakar dibatasi oleh rumus efisiensi Carnot (1 − T_L/T_H).</p>
  </details>

  <details>
  <summary><h3>D. Batas Suhu Kerja pada Reformer dan Desulfurisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13D mengulas Batas Suhu Kerja pada Reformer dan Desulfurisasi dalam kerangka aplikasi kesetimbangan pada proses energi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa perubahan suhu kecil memengaruhi kemurnian gas hasil.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan H2S/oksida logam sebagai penangkap belerang; stabilitas termal katalis; keseimbangan antara efisiensi energi dan perlindungan alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas suhu berbasis ΔH°; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi reaksi utama dan reaksi samping berbahaya, 2) pilih jendela suhu kerja yang menguntungkan reaksi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga suhu terlalu tinggi pada reformer dapat memicu pengendapan karbon (coking) yang menutup pori katalis. Latihan: sebutkan alasan mengapa suhu operasi reaktor jarang disetel tepat di batas ekstrem teori.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika deaktivasi katalis industri (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi Bab 13A–13B.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan suhu murni berdasarkan nilai K_p satu reaksi tanpa memantau reaksi samping.</p>
  </details>

  <details>
  <summary><h3>E. Sinergi Energi Termodinamika dan Reaksi Kimia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13E mengulas Sinergi Energi Termodinamika dan Reaksi Kimia dalam kerangka aplikasi kesetimbangan pada proses energi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum mengapa insinyur mesin dan kimia saling memerlukan dalam sistem energi rendah karbon.</p>
  <h4>Poin bahasan</h4><p>Pemetaan peran: efisiensi siklus &amp; perpindahan panas (mesin) vs kinetika &amp; katalis (kimia) dengan titik temu di energi bebas Gibbs dan neraca massa.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik temu: ΔH°, ΔG°, K_p; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan bahasa mol dan energi yang konsisten, 2) nyatakan jelas asumsi ideal/setimbang, 3) verifikasi neraca massa dan energi sebelum mendesain alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek pembangkit hidrogen membutuhkan baik perhitungan K_p reformer (Buku 71) maupun perhitungan kerja kompresor/penukar kalor (Buku 65). Latihan: sebutkan 2 parameter kunci yang dipakai bersama oleh tim teknik mesin dan kimia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek EPC pabrik kimia.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka verifikasi numerik di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan sistem energi reaktif hanya dari sisi hukum gas tanpa memperhatikan pergeseran komposisi kimia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Verifikasi Numerik, Audit Satuan, dan Jebakan Klasik</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh prosedur pengujian mandiri untuk memastikan setiap perhitungan K_p, K_c, α, dan van &#x27;t Hoff bebas dari galat konseptual maupun satuan.</p>

  <details>
  <summary><h3>A. Audit Konsistensi Satuan R_u, T, dan P</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14A mengulas Audit Konsistensi Satuan R_u, T, dan P dalam kerangka verifikasi numerik, audit satuan, dan jebakan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah empat galat satuan paling sering terjadi dalam soal kesetimbangan kimia.</p>
  <h4>Poin bahasan</h4><p>Daftar cek: R_u = 8,31446 kJ/(kmol·K) untuk ΔG° dan van &#x27;t Hoff; R = 0,082057 L·atm/(mol·K) untuk konversi K_p–K_c; T wajib Kelvin; P wajib cocok dengan basis K_p (atm vs bar).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek dimensi setiap ruas persamaan; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis daftar konstanta beserta satuannya di awal hitungan, 2) pastikan T sudah ditambah 273,15 bila berasal dari °C, 3) samakan basis mol vs kmol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan R = 8,314 ke rumus K_p = K_c(RT)^Δn berbasis atm dan mol/L menghasilkan galat lebih dari 100 kali lipat! Latihan: periksa satuan R yang benar bila ΔG° dinyatakan dalam J/mol (kunci: 8,31446 J/(mol·K)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel konversi satuan British lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi jaring pengaman numerik lintas Bab 3–13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu Celsius di dalam persamaan ΔG° = −R_u·T·ln(K_p) atau persamaan van &#x27;t Hoff.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi Substitusi Balik Nilai α ke Persamaan K_p</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14B mengulas Verifikasi Substitusi Balik Nilai α ke Persamaan K_p dalam kerangka verifikasi numerik, audit satuan, dan jebakan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan akar persamaan derajat disosiasi benar dengan memasukkannya kembali ke hukum aksi massa.</p>
  <h4>Poin bahasan</h4><p>Menghitung ulang P_i dari α final → memasukkan ke rasio K_p → membandingkan dengan nilai K_p tabel awal (target galat di bawah 0,5%).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif = |K_p,hitung − K_p,tabel| / K_p,tabel × 100%; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung mol setimbang dan N_tot dari α, 2) hitung tekanan parsial P_i, 3) evaluasi ulang rasio produk/reaktan dan cocokkan dengan K_p awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada CO2 2.000 K, 1 atm (K_p,d = 0,00142), substitusi balik α = 0,0158 memberi rasio 0,00141–0,00142 (selisih pembulatan kecil). Latihan: uji substitusi balik untuk α = 0,1424 pada K_p,d = 0,0428 (P = 1 atm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode numerik analisis sensitivitas galat Jacobian.</p>
  <h4>Keterkaitan</h4><p>Menutup celah kesalahan iterasi pada Bab 4E dan 6B.</p>
  <h4>Kesalahan umum</h4><p>Berhenti segera setelah mendapat satu angka α tanpa memasukkannya kembali ke persamaan awal.</p>
  </details>

  <details>
  <summary><h3>C. Uji Konsistensi Neraca Atom dan Jumlah Fraksi Mol</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14C mengulas Uji Konsistensi Neraca Atom dan Jumlah Fraksi Mol dalam kerangka verifikasi numerik, audit satuan, dan jebakan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan dua hukum konservasi dasar untuk memverifikasi hasil komposisi campuran.</p>
  <h4>Poin bahasan</h4><p>Syarat wajib 1: Σy_i = 1,0000; Syarat wajib 2: jumlah atom tiap unsur C, H, O, N sebelum reaksi tepat sama dengan sesudah reaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Σy_i = 1 dan N_atom,awal = N_atom,akhir; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jumlahkan seluruh kolom fraksi mol, 2) hitung ulang total atom O dari seluruh molekul produk, 3) perbaiki segera jika terdapat selisih selain pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tabel komposisi menghasilkan Σy_i = 1,05 atau jumlah atom O berkurang, berarti ada kesalahan aljabar pada N_tot atau koefisien ICE. Latihan: cek Σy_i untuk campuran (y_CO2=0,8006; y_CO=0,1329; y_O2=0,0665).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pemeriksaan neraca unsur reaksi multi-fasa kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi substitusi balik subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil fraksi mol yang jumlahnya melampaui 100% akibat salah membagi N_tot.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari Tanda Minus Terbalik pada Reaksi Balik &amp; van &#x27;t Hoff</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14D mengulas Menghindari Tanda Minus Terbalik pada Reaksi Balik &amp; van &#x27;t Hoff dalam kerangka verifikasi numerik, audit satuan, dan jebakan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda reaksi eksotermik/endotermik serta konvensi ΔG° dan ΔH° secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Reaksi eksotermik (ΔH° negatif): suhu naik → K_p turun; disosiasi (endotermik, ΔH° positif): suhu naik → K_p naik; reaksi dibalik → K_p = 1/K_p dan ΔG° berganti tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi tanda ΔH°, ΔG°, dan arah K_p; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa secara intuitif sebelum menghitung eksponensial, 2) pastikan apakah hasil akhir K_p2 lebih besar atau lebih kecil sesuai tanda ΔH°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila untuk reaksi eksotermik CO + 0,5 O2 ↔ CO2 perhitungan Anda malah menghasilkan K_p pada 2.500 K lebih besar dari 2.000 K, pasti ada tanda minus yang hilang pada van &#x27;t Hoff! Latihan: cek tanda ΔG° dan K_p saat membalik reaksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar tanda entropi.</p>
  <h4>Keterkaitan</h4><p>Menyaring kesalahan umum yang paling merusak pada Bab 3 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin tanda ΔH° reaksi pembentukan ke reaksi penguraian (disosiasi) kebalikannya.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Cepat dengan Skrip Python 10 Baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14E mengulas Validasi Cepat dengan Skrip Python 10 Baris dalam kerangka verifikasi numerik, audit satuan, dan jebakan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Python standar untuk menyelesaikan persamaan non-linier K_p dan memeriksa van &#x27;t Hoff secara instan.</p>
  <h4>Poin bahasan</h4><p>Struktur skrip biseksi sederhana untuk α; fungsi exp/log modul math; pencetakan tabel sensitivitas P dan T otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pustaka math Python 3; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tuliskan fungsi residu K_p(α) − K_p_target, 2) jalankan loop biseksi 60–80 iterasi pada rentang (1e-8, 0,999), 3) cetak α, N_tot, dan y_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: metode biseksi Python menghitung akar eksak disosiasi CO2 pada 2.000 K (1,58% di 1 atm; 0,74% di 10 atm) dan 2.500 K (14,24% di 1 atm) dalam hitungan milidetik. Latihan: ubah nilai tekanan pada skrip menjadi 5 atm dan amati nilai α.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman ilmiah lanjutan SciPy.</p>
  <h4>Keterkaitan</h4><p>Membantu otomasi pengecekan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persamaan berpangkat 0,5 dan pecahan hanya dengan tebakan kasar sekali coba di kalkulator.</p>
  </details>

  <details>
  <summary><h3>F. Daftar Periksa Audit 5 Poin Sebelum Finalisasi Jawaban</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14F mengulas Daftar Periksa Audit 5 Poin Sebelum Finalisasi Jawaban dalam kerangka verifikasi numerik, audit satuan, dan jebakan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan checklist ringkas bagi mahasiswa dan praktisi untuk menguji kelayakan jawaban kesetimbangan kimia.</p>
  <h4>Poin bahasan</h4><p>Lima cek: 1) satuan R_u/R cocok? 2) suhu dalam Kelvin? 3) fasa padat dikeluarkan dari K_p? 4) Σy_i = 1 dan α ∈ (0,1)? 5) arah perubahan T/P masuk akal?</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 5 langkah; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) beri tanda centang pada kelima cek setiap kali menyelesaikan satu soal, 2) koreksi segera bila satu poin gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengecek poin 3 langsung mencegah kesalahan memasukkan padatan karbon C(s) pada rumus K_p reaksi Boudouard. Latihan: terapkan checklist ini untuk mengaudit satu contoh perhitungan Bab 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan sejawat teknik kimia penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan menyiapkan panduan bacaan tabel Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengirim laporan perhitungan tanpa memeriksa kelayakan batas fisik 0 hingga 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Sumber Data Termodinamika: Tabel K_p dan JANAF/NIST</h2></summary>

<p><strong>Catatan:</strong> Bab ini membantu pembaca menavigasi dan membaca tabel standar ln(K_p) serta ḡ_f° secara akurat dari buku teks maupun basis data resmi NIST-JANAF.</p>

  <details>
  <summary><h3>A. Cara Membaca Tabel ln(K_p) pada Lampiran Buku Teks</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15A mengulas Cara Membaca Tabel ln(K_p) pada Lampiran Buku Teks dalam kerangka sumber data termodinamika: tabel k_p dan janaf/nist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data logaritmik tabel (ln K_p atau log_10 K_p) menjadi nilai K_p dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan format tabel: Çengel/Moran memakai ln(K_p) sedangkan beberapa sumber kimia memakai log_10(K_p); pengecekan basis e vs basis 10.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p = exp(ln K_p) vs K_p = 10^(log_10 K_p); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa judul kolom tabel dengan teliti (ln vs log_10!), 2) pastikan arah reaksi yang ditulis di kepala kolom, 3) hitung K_p dengan basis eksponensial yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tabel menulis ln(K_p) = 6,555 maka K_p = e^6,555 = 702,6; salah membacanya sebagai log_10 akan menghasilkan angka raksasa 3,59 × 10^6! Latihan: konversikan nilai ln(K_p) = −3,404 menjadi rasio K_p (kunci: 0,0332).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin lampiran tabel K_p berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemakaian tabel secara mandiri pada Bab 3–12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara logaritma natural (ln) dan logaritma basis 10 (log_10).</p>
  </details>

  <details>
  <summary><h3>B. Interpolasi Linier pada Nilai ln(K_p) terhadap 1/T</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15B mengulas Interpolasi Linier pada Nilai ln(K_p) terhadap 1/T dalam kerangka sumber data termodinamika: tabel k_p dan janaf/nist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan nilai K_p antara dua baris suhu tabel dengan ketelitian jauh lebih tinggi dibanding interpolasi biasa.</p>
  <h4>Poin bahasan</h4><p>Mengingat hubungan van &#x27;t Hoff (ln K_p linier terhadap 1/T!), interpolasi terbaik dilakukan pada ruang (1/T, ln K_p), bukan (T, K_p).</p>
  <h4>Definisi &amp; notasi</h4><p>ln(K_p) ≈ a + b · (1/T); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil dua baris suhu terdekat T_1 dan T_2, 2) hitung 1/T_1, 1/T_2, dan 1/T_target, 3) lakukan interpolasi linier pada nilai ln(K_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menginterpolasi langsung nilai K_p antara 2.000 K (702,6) dan 2.500 K (23,36) secara linier akan memberi kesalahan besar di suhu 2.250 K dibanding menginterpolasi ln(K_p) terhadap 1/T. Latihan: jelaskan mengapa kurva K_p terhadap T sangat melengkung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitting spline kubik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil Bab 7C untuk mempertinggi akurasi pembacaan tabel.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linier langsung pada nilai K_p (bukan ln K_p) pada rentang suhu lebar.</p>
  </details>

  <details>
  <summary><h3>C. Mengenal Basis Data NIST-JANAF Thermochemical Tables</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15C mengulas Mengenal Basis Data NIST-JANAF Thermochemical Tables dalam kerangka sumber data termodinamika: tabel k_p dan janaf/nist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali sumber primer terbuka untuk data Δ_f H°, S°, Δ_f G°, dan K_f dari 0 hingga 6.000 K.</p>
  <h4>Poin bahasan</h4><p>Informasi utama pada tabel JANAF: referensi tekanan 1 bar (0,1 MPa), penanda fasa, dan log_10(K_f) pembentukan dari unsur.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis standar 1 bar; format log_10(K_f); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cari spesies yang dibutuhkan di katalog NIST-JANAF, 2) pastikan fasa gas (g) sesuai, 3) gabungkan nilai log_10(K_f) produk minus reaktan untuk membentuk reaksi apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: log_10(K_p) reaksi sembarang dapat dihitung instan dengan menjumlahkan ν_P·log_10(K_f,P) − ν_R·log_10(K_f,R) dari tabel pembentukan NIST. Latihan: sebutkan perbedaan basis tekanan tabel NIST-JANAF (1 bar) vs beberapa tabel buku lama (1 atm).</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan daftar URL unduhan pihak ketiga tidak resmi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sumber rujukan data sekunder yang tepercaya.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel JANAF 1 bar tanpa mencatat perbedaan kecil terhadap tabel 1 atm pada reaksi ber-|Δn| besar.</p>
  </details>

  <details>
  <summary><h3>D. Menjaga Konsistensi Sumber Referensi Data dalam Satu Proyek</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15D mengulas Menjaga Konsistensi Sumber Referensi Data dalam Satu Proyek dalam kerangka sumber data termodinamika: tabel k_p dan janaf/nist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah diskontinuitas kecil akibat mencampur tabel entalpi dan Gibbs dari dua buku berbeda.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecil kondisi standar dan referensi h_0; praktik baik memilih satu sumber utama yang konsisten untuk satu paket perhitungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi basis data internal; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat sumber tabel yang digunakan di bagian awal laporan, 2) gunakan sumber yang sama untuk seluruh spesies dalam satu reaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencampur nilai ΔG° pembentukan dari satu publikasi dengan ΔH° dari publikasi lain berisiko menghasilkan nilai ΔS° atau K_p yang sedikit melenceng. Latihan: sebutkan informasi minimum yang wajib ditulis saat mengutip angka K_p.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar metadata basis data kimia.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterlacakan bibliografis perhitungan.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka ΔG° dari satu sumber blog tanpa mengetahui suhu dan tekanan referensinya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Ketersediaan Data Gas Umum Ruang Bakar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15E mengulas Ringkasan Ketersediaan Data Gas Umum Ruang Bakar dalam kerangka sumber data termodinamika: tabel k_p dan janaf/nist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan spesies kunci yang umum dipakai pada latihan dan proyek Termodinamika Teknik.</p>
  <h4>Poin bahasan</h4><p>Spesies utama: CO2, CO, H2O, H2, O2, N2, NO, dan OH beserta reaksi kesetimbangan standarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar reaksi standar pembakaran; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan seluruh spesies utama tersedia pada tabel referensi pilihan, 2) verifikasi kelengkapan koefisien stoikiometri reaksi sebelum memulai iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cukup dengan tiga data reaksi dasar (CO2, H2O, NO), pembaca sudah dapat menganalisis sebagian besar fenomena kesetimbangan pembakaran pengantar. Latihan: susun daftar 4 reaksi pembentukan utama untuk gas buang hidrokarbon.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat ribuan spesies kimia industri kompleks.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka studi kasus terpadu Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah pembakaran tanpa memastikan semua spesies produk berada pada fasa gas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu Kesetimbangan Kimia</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh konsep Bab 1–15 melalui dua kasus numerik utuh: disosiasi CO2 pada suhu &amp; tekanan bervariasi serta sintesis amonia (konversi K_p–K_c).</p>

  <details>
  <summary><h3>A. Kasus 1: Matriks Suhu dan Tekanan pada Disosiasi CO2</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16A mengulas Kasus 1: Matriks Suhu dan Tekanan pada Disosiasi CO2 dalam kerangka studi kasus terpadu kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan analisis lengkap efek gabungan T (2.000 K vs 2.500 K) dan P (1 atm vs 10 atm) terhadap α dan komposisi gas.</p>
  <h4>Poin bahasan</h4><p>Data terverifikasi: K_p pembentukan CO2 = 702,6 (2.000 K) dan 23,36 (2.500 K); K_p disosiasi = 0,00142 (2.000 K) dan 0,0428 (2.500 K).</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan Bab 3C, 4B, 6B, dan 7B; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung ΔG° dan ln(K_p) di 2.000 K, 2) proyeksikan ke 2.500 K lewat van &#x27;t Hoff, 3) selesaikan α dan fraksi mol y_i pada tiap kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 2.000 K, α = 1,58% (1 atm) turun ke 0,74% (10 atm); saat suhu naik ke 2.500 K pada 1 atm, α melonjak menjadi 14,24% (y_CO2 = 0,8006; y_CO = 0,1329; y_O2 = 0,0665). Latihan: simpulkan faktor mana yang lebih menentukan kestabilan CO2 (suhu vs tekanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan disosiasi simultan uap air dalam kasus ini.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti kuantitatif buku secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan tekanan 10× mampu membatalkan lonjakan disosiasi akibat kenaikan suhu 500 K.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Evaluasi K_p ke K_c pada Sintesis Amonia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16B mengulas Kasus 2: Evaluasi K_p ke K_c pada Sintesis Amonia dalam kerangka studi kasus terpadu kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengilustrasikan penerapan konstanta kesetimbangan pada reaksi Δn negatif besar (Δn = −2).</p>
  <h4>Poin bahasan</h4><p>Reaksi N2 + 3 H2 ↔ 2 NH3 pada T = 700 K dan K_p = 1,00 × 10^-4 (basis atm); konversi satuan menjadi K_c = 0,330 (L/mol)^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan Bab 1C, 5B, dan 5D; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan Δn = 2 − 4 = −2, 2) gunakan R = 0,082057 L·atm/(mol·K), 3) hitung K_c dan lakukan cek balik ke K_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena Δn bernilai negatif, nilai numerik K_c (0,330) berbeda lebih dari 3.000 kali lipat dibanding nilai numerik K_p (1,00×10^-4)! Latihan: hitung ulang K_c bila suhu naik ke 800 K (dengan K_p tetap sebagai latihan konversi).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sistem katalis besi maupun kolom kondensasi NH3 (bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya disiplin satuan R pada reaksi Δn negatif.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan K_c dan K_p memiliki orde besaran angka yang mirip pada semua reaksi.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Perhitungan Komposisi dan Energi Terkait pada Disosiasi 5%</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16C mengulas Kasus 3: Perhitungan Komposisi dan Energi Terkait pada Disosiasi 5% dalam kerangka studi kasus terpadu kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi mol, tekanan parsial, dan perkiraan energi yang terserap ketika 5% CO2 terdisosiasi.</p>
  <h4>Poin bahasan</h4><p>Data: 1 kmol CO2, α = 0,05, P = 1 atm, ΔH°_diss = +283.000 kJ/kmol; N_tot = 1,025 kmol; y_CO2 = 0,9268, y_CO = 0,0488, y_O2 = 0,0244.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan Bab 1A, 1B, dan 9A; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung mol setimbang dan N_tot, 2) hitung y_i dan P_i, 3) kalikan α dengan ΔH°_diss untuk mendapat kalor terserap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: disosiasi 5% dari 1 kmol CO2 menyerap energi 0,05 × 283.000 = 14.150 kJ (14,15 MJ) yang menahan kenaikan suhu gas buang. Latihan: hitung energi terserap pada disosiasi 14,24% (kunci: 40,30 MJ/kmol).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perubahan suhu ruang bakar transien secara penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan komposisi kimia langsung dengan dampak energi termal.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan y_CO (0,0488) alih-alih α (0,0500) dengan ΔH°_diss untuk menghitung kalor terserap.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas terhadap Kesalahan Pembacaan ΔG°</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16D mengulas Analisis Sensitivitas terhadap Kesalahan Pembacaan ΔG° dalam kerangka studi kasus terpadu kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan betapa peka nilai K_p terhadap perubahan kecil energi bebas Gibbs karena fungsi eksponensial.</p>
  <h4>Poin bahasan</h4><p>Dampak selisih 5% pada ΔG° (−109 MJ/kmol vs −103,5 MJ/kmol) di 2.000 K terhadap ln(K_p) dan nilai K_p.</p>
  <h4>Definisi &amp; notasi</h4><p>δK_p / K_p ≈ −δ(ΔG°) / (R_u · T); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung ln(K_p) dengan dua nilai ΔG° berbeda 5%, 2) bandingkan nilai K_p keduanya, 3) catat pentingnya ketelitian data tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan ΔG° sebesar +5,5 MJ/kmol di 2.000 K menurunkan ln(K_p) sebesar 0,33 sehingga K_p anjlok sekitar 28% (dari 702,6 ke ~504). Latihan: hitung persentase perubahan K_p jika ΔG° bergeser 1,0 MJ/kmol pada T = 2.000 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perambatan ketidakpastian data eksperimen NIST.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pesan ketelitian sumber data Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan angka ΔG° secara kasar sebelum memasukkannya ke fungsi eksponensial.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran dari Tiga Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16E mengulas Ringkasan Pelajaran dari Tiga Studi Kasus dalam kerangka studi kasus terpadu kesetimbangan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan wawasan utama agar mudah dibawa ke mata kuliah dan proyek rekayasa lanjutan.</p>
  <h4>Poin bahasan</h4><p>Pelajaran kunci: 1) suhu mengendalikan K_p secara eksponensial, 2) tekanan &amp; gas inert menggeser rasio bila Δn ≠ 0, 3) selalu cek satuan R dan substitusi balik α.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis Bab 1–16; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi variabel kontrol (T, P, V, N_inert), 2) tulis tabel ICE dan neraca atom, 3) verifikasi hasil dengan substitusi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketiga studi kasus di atas menunjukkan bahwa disiplin verifikasi kecil mampu mencegah galat orde besaran ratusan kali lipat. Latihan: pilih satu kasus yang paling relevan dengan bidang studi Anda dan ringkas dalam 3 baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah rumus baru di subbab penutup kasus.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka sintesis akhir Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hafalan angka contoh tanpa menguasai struktur aljabar tabel ICE.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Lintas Konsep</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan kumpulan latihan berjenjang untuk menguji penguasaan siswa dari level dasar (fraksi mol) hingga analisis terpadu (van &#x27;t Hoff + disosiasi).</p>

  <details>
  <summary><h3>A. Latihan Tingkat 1: Stoikiometri, Fraksi Mol, dan Δn</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17A mengulas Latihan Tingkat 1: Stoikiometri, Fraksi Mol, dan Δn dalam kerangka latihan terpadu lintas konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantapkan keterampilan menulis reaksi setimbang, tabel ICE, dan menghitung P_i.</p>
  <h4>Poin bahasan</h4><p>Empat soal singkat: CO2, H2O, N2+3H2, dan reaksi heterogen CaCO3 dengan pemeriksaan Σy_i = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci akhir ringkas; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kerjakan mandiri tanpa membuka Bab 1, 2) cek seluruh koefisien fasa gas vs padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal 1 meminta menghitung N_tot, y_i, dan P_i untuk disosiasi 8% CO2 pada P = 2 atm. Latihan: verifikasi Σy_i dan neraca atom C serta O pada seluruh soal.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat kunci langkah panjang penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan fondasi Bab 1 dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan fasa (s)/(g) saat menghitung Δn reaksi heterogen.</p>
  </details>

  <details>
  <summary><h3>B. Latihan Tingkat 2: ΔG°, K_p, dan K_c</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17B mengulas Latihan Tingkat 2: ΔG°, K_p, dan K_c dalam kerangka latihan terpadu lintas konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konversi bebas galat antara ΔG°, ln(K_p), K_p, dan K_c pada berbagai suhu.</p>
  <h4>Poin bahasan</h4><p>Tiga soal: ΔG° ke K_p (basis K), pembalikan/pengalian reaksi, dan konversi K_p–K_c dengan Δn = −2 dan +1.</p>
  <h4>Definisi &amp; notasi</h4><p>Disiplin konstanta R_u vs R; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konfirmasi suhu dalam Kelvin, 2) cek arah panah reaksi, 3) uji balik konversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal menuntut mengubah K_p pembentukan NH3 menjadi K_c pada 700 K lalu menghitung balik ke K_p. Latihan: cocokkan orde besaran hasil dengan skala fisik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan tabel entalpi lengkap.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3–5.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih basis logaritma (ln vs log_10) atau salah tanda Δn.</p>
  </details>

  <details>
  <summary><h3>C. Latihan Tingkat 3: Persen Disosiasi dan van &#x27;t Hoff</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17C mengulas Latihan Tingkat 3: Persen Disosiasi dan van &#x27;t Hoff dalam kerangka latihan terpadu lintas konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan menggabungkan efek suhu dan tekanan dalam menyelesaikan derajat disosiasi α.</p>
  <h4>Poin bahasan</h4><p>Dua soal: proyeksi K_p dari 2.000 K ke 2.500 K lalu hitung α pada P = 1 atm dan P = 10 atm; bandingkan dengan aproksimasi α kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode biseksi dan aproksimasi (Bab 6E); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung K_p2 memakai van &#x27;t Hoff, 2) selesaikan α secara numerik, 3) substitusi balik ke K_p2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siswa membandingkan galat aproksimasi α kecil pada kondisi disosiasi 1,58% (akurat) vs 14,24% (meleset cukup jauh). Latihan: jelaskan kapan aproksimasi wajib ditinggalkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut penggunaan solver komputer komersial.</p>
  <h4>Keterkaitan</h4><p>Menguji integrasi Bab 6, 7, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui nilai N_tot ketika menghitung persen disosiasi tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan Konseptual: Gas Inert, Katalis, dan Kinetika</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17D mengulas Latihan Konseptual: Gas Inert, Katalis, dan Kinetika dalam kerangka latihan terpadu lintas konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji pemahaman kualitatif batas termodinamika agar tidak terjebak miskonsepsi umum.</p>
  <h4>Poin bahasan</h4><p>Lima pertanyaan benar/salah beralasan mengenai efek gas inert pada V vs P tetap, peran katalis, dan reaksi heterogen tanpa sisa padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Penalaran berbasis Hukum II dan K_p(T); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jawab setiap pernyataan dengan merujuk persamaan spesifik (bukan sekadar hafalan verbal), 2) berikan satu contoh tandingan bila pernyataan salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menguji pernyataan &#x27;menambah katalis besi menaikkan nilai K_p sintesis amonia&#x27; (Salah — katalis hanya mempercepat laju menuju K_p yang sama). Latihan: jelaskan perbedaan efek argon pada P konstan vs V konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas soal essay sejarah kimia.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman konseptual Bab 2D, 8B, dan 10E.</p>
  <h4>Kesalahan umum</h4><p>Menjawab berdasarkan intuisi harian tanpa memeriksa ketergantungan persamaan K_p.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik Penilaian Mandiri Penyelesaian Soal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17E mengulas Rubrik Penilaian Mandiri Penyelesaian Soal dalam kerangka latihan terpadu lintas konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan standar penilaian sederhana bagi pelajar dan pengajar untuk memeriksa mutu pengerjaan.</p>
  <h4>Poin bahasan</h4><p>Lima komponen bobot: skema/tabel ICE (20%), asumsi &amp; satuan (20%), rumus tepat (25%), perhitungan numerik (20%), dan verifikasi balik/kewajaran (15%).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala evaluasi diri 0–100; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nilai pengerjaan Anda sendiri pada tiap komponen, 2) ulangi bab terkait jika total skor di bawah 75.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jawaban benar tanpa satuan dan tanpa verifikasi substitusi balik tetap kehilangan poin pada rubrik mutu rekayasa. Latihan: gunakan rubrik untuk menilai ulang satu kasus Bab 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman penilaian resmi perguruan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan mengantar ke peta rumus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai pekerjaan teknik hanya dari angka akhir tanpa memeriksa ketertiban langkah dan satuan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Rumus Inti, dan Arah Bacaan Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum seluruh persamaan kunci Buku 71 dalam satu peta referensi cepat dan menghubungkannya dengan buku lanjutan lintas cabang dan bidang.</p>

  <details>
  <summary><h3>A. Peta Rumus Inti Kesetimbangan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18A mengulas Peta Rumus Inti Kesetimbangan Kimia dalam kerangka sintesis, peta rumus inti, dan arah bacaan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan semua persamaan utama Buku 71 pada satu lembar ringkas untuk referensi belajar dan kerja.</p>
  <h4>Poin bahasan</h4><p>Daftar persamaan: P_i = y_i·P, ΔG° = ΔH° − T·ΔS°, ΔG° = −R_u·T·ln(K_p), K_p = [(N_prod)/(N_reak)]·(P/N_tot)^Δn, K_c = K_p/(RT)^Δn, dan van &#x27;t Hoff.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan Bab 1–10; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan syarat gas ideal/fasa padat dipenuhi sebelum memakai rumus, 2) pasangkan setiap rumus dengan konstanta R yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumus paling ringkas untuk memeriksa efek suhu adalah van &#x27;t Hoff, sedangkan untuk efek tekanan cukup memeriksa pangkat Δn. Latihan: tulis ulang 6 rumus inti beserta satuan masing-masing variabelnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat tabel nilai K_p lampiran.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh alur matematis Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan satuan atm, bar, dan kPa tanpa konversi saat memakai lembar rumus ringkas.</p>
  </details>

  <details>
  <summary><h3>B. Peta Keterkaitan dengan Buku 69 dan Bidang 07 Kimia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18B mengulas Peta Keterkaitan dengan Buku 69 dan Bidang 07 Kimia dalam kerangka sintesis, peta rumus inti, dan arah bacaan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas transisi dari Termodinamika Teknik menuju bidang Kimia dan Teknik Kimia.</p>
  <h4>Poin bahasan</h4><p>Buku 69: Termokimia dan neraca entalpi pembakaran; Buku 71: Kesetimbangan dan disosiasi; Bidang 07 Kimia: kinetika reaksi, mekanisme organik, dan desain reaktor industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta struktur seri Stepping Stone; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi apakah persoalan menanyakan titik akhir (termodinamika) atau kecepatan/ukuran alat (kinetika/desain reaktor), 2) rujuk buku yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penentuan suhu nyala adiabatik lengkap menggabungkan neraca entalpi (Buku 69) dengan disosiasi K_p (Buku 71). Latihan: sebutkan satu topik yang berada di luar cakupan kedua buku tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian panjang batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian antarmuka antar-bidang.</p>
  <h4>Kesalahan umum</h4><p>Mencari penurunan hukum laju reaksi orde dua atau mekanisme katalis di dalam buku pengantar kesetimbangan.</p>
  </details>

  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18C mengulas Daftar Periksa Kesiapan Pembaca dalam kerangka sintesis, peta rumus inti, dan arah bacaan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca mengevaluasi penguasaan akhir setelah menyelesaikan seluruh 18 bab.</p>
  <h4>Poin bahasan</h4><p>Enam indikator: mampu menyusun tabel ICE, mampu menghitung ΔG°→K_p, mampu mengonversi K_p↔K_c, mampu menghitung α disosiasi, mampu memakai van &#x27;t Hoff, dan paham batas reaksi heterogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala evaluasi diri (Belum / Cukup / Mahir); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) centang tiap indikator, 2) tinjau ulang subbab terkait untuk setiap indikator yang masih belum mantap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila indikator konversi K_p↔K_c masih ragu, ulangi Bab 5B dan 16B sebelum melanjutkan ke simulasi pembakaran. Latihan: evaluasi skor kesiapan pribadi Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi kompetensi profesi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi mandiri Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke perangkat lunak kesetimbangan kimia otomatis tanpa memahami konsep dasar di balik angkanya.</p>
  </details>

  <details>
  <summary><h3>D. Catatan Etika Penggunaan Perangkat Lunak dan Data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18D mengulas Catatan Etika Penggunaan Perangkat Lunak dan Data dalam kerangka sintesis, peta rumus inti, dan arah bacaan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan pentingnya validasi manual sederhana saat memakai solver kimia otomatis atau basis data daring.</p>
  <h4>Poin bahasan</h4><p>Verifikasi selalu neraca atom, basis tekanan referensi (1 atm vs 1 bar), dan daftar spesies aktif; jangan memperlakukan perangkat lunak sebagai kotak hitam.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip rekayasa bertanggung jawab; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) uji perangkat lunak pada satu kasus sederhana yang sudah diketahui jawabannya (seperti CO2 2.000 K), 2) catat versi basis data termodinamika yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melupakan spesies CO dan H2 dalam daftar output solver kesetimbangan pembakaran otomatis akan menghasilkan suhu nyala yang terlalu tinggi secara keliru. Latihan: tuliskan 2 cek wajib sebelum mempercayai output simulasi kimia.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi atau lisensi perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4><p>Menanamkan disiplin profesional insinyur.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil simulasi komputer mentah tanpa memeriksa apakah Δn dan basis tekanan sudah sesuai.</p>
  </details>

  <details>
  <summary><h3>E. Rujukan Primer dan Daftar Bacaan Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18E mengulas Rujukan Primer dan Daftar Bacaan Lanjutan dalam kerangka sintesis, peta rumus inti, dan arah bacaan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan bibliografi buku teks klasik ber-ISBN terverifikasi untuk pendalaman lanjutan.</p>
  <h4>Poin bahasan</h4><p>Sumber utama: Çengel et al. (2019) edisi ke-9, Moran et al. (2018) edisi ke-9, dan Borgnakke &amp; Sonntag (2019) edisi ke-10.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas penerbitan resmi terverifikasi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca bab &#x27;Chemical and Phase Equilibrium&#x27; pada ketiga buku teks untuk ratusan soal tambahan, 2) rujuk tabel JANAF resmi NIST untuk data suhu ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bab 16 pada Çengel et al. (2019) menyajikan pembahasan lengkap K_p, van &#x27;t Hoff, dan disosiasi pembakaran beserta lampiran tabel ln(K_p) yang konsisten. Latihan: bandingkan satu nilai K_p pembentukan CO2 antar dua buku teks tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin lampiran tabel berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 71 dengan lengkap.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka konstanta kesetimbangan dari laman tidak resmi tanpa mengetahui tahun, basis tekanan, maupun satuan logaritmanya.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Borgnakke, C., &amp; Sonntag, R. E. (2019). <em>Fundamentals of Thermodynamics</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-49496-6.</li>
<li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed.). New York: McGraw-Hill Education. ISBN 978-1-259-82267-4 (edisi SI: ISBN 978-981-315-787-3).</li>
<li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (9th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-39138-8.</li>
</ul>
