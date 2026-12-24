<h1>Gas Bergerak Cepat: Aliran Kompresibel dan Kejut</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Aliran kompresibel gas: batas Mach 0,3, gas ideal, dan proses isentropik; kecepatan suara dan kerucut Mach; kondisi stagnasi dan bintang; persamaan area-velocity dan hubungan luas A/A*; nosel konvergen dan choking; nosel konvergen-divergen de Laval; gelombang kejut normal (Rankine-Hugoniot dan Rayleigh Pitot); kejut di dalam nosel dan diffuser; aliran Fanno (gesekan); aliran Rayleigh (kalor); gelombang kejut miring (theta-beta-M) dan refleksi; ekspansi Prandtl-Meyer penuh; teori shock-expansion airfoil supersonik; aplikasi nosel roket dan terowongan angin; pemanasan aerodinamik dasar; panduan pemecahan soal; serta studi kasus terpadu nosel M=2,0. Tidak membahas dinamika gas suhu ekstrem/hipersonik penuh, aerodinamika pesawat supersonik menyeluruh, maupun putaran turbin gas (Buku 75).</p>

<details>
<summary><h2>Bab 1: Pengantar Aliran Kompresibel</h2></summary>
<p><strong>Catatan:</strong> Menetapkan kapan perubahan densitas gas tidak lagi dapat diabaikan pada analisis mekanika fluida.</p>
  <details>
  <summary><h3>A. Definisi kompresibilitas dan batas Mach 0,3</h3></summary>
  <p><strong>Catatan:</strong> Membahas Definisi kompresibilitas dan batas Mach 0,3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aliran inkompresibel dan kompresibel memakai persentase perubahan densitas.</p>
  <h4>Poin bahasan</h4><p>Untuk udara, perubahan densitas mencapai sekitar 4,4% pada Mach 0,3 sehingga menjadi batas praktis klasik. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Δrho / rho_0 ≈ 0,5 · M² (untuk M kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung bilangan Mach M terlebih dahulu sebelum menerapkan Bernoulli inkompresibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan udara 100 m/s (T=288 K, a≈340 m/s), M=0,294 sehingga galat Bernoulli masih di bawah ~5%. Di atas 150 m/s wajib memakai teori kompresibel. Hitung M pada U=200 m/s.</p>
  <h4>Batas Cakupan</h4><p>Cairan memiliki modulus elastisitas jauh lebih besar sehingga hampir selalu inkompresibel.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju seluruh Bab 2 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 0,5·rho·V² untuk pesawat terbang di kecepatan 250 m/s.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan gas ideal dan entalpi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan gas ideal dan entalpi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tekanan, densitas, temperatur absolut, dan energi dalam aliran cepat.</p>
  <h4>Poin bahasan</h4><p>Hampir seluruh aliran gas rekayasa memakai model gas kalorik sempurna (gamma dan c_p konstan). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P = rho · R · T; gamma = c_p / c_v; c_p = gamma · R / (gamma - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh temperatur dimasukkan dalam satuan absolut Kelvin (K).</p>
  <h4>Contoh &amp; latihan</h4><p>Udara standar memiliki R=287 J/(kg·K), gamma=1,4, c_p=1004,5 J/(kg·K), dan c_v=717,5 J/(kg·K). Cek nilai c_p - c_v = R.</p>
  <h4>Batas Cakupan</h4><p>Pada temperatur sangat tinggi (lebih dari  1000 K) efek disosiasi dan perubahan c_p wajib diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat rumus kecepatan suara Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu °C langsung ke dalam hukum gas ideal.</p>
  </details>
  <details>
  <summary><h3>C. Proses isentropik adiabatik reversibel</h3></summary>
  <p><strong>Catatan:</strong> Membahas Proses isentropik adiabatik reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan eksponensial antara P, rho, dan T pada aliran mulus bebas gesekan.</p>
  <h4>Poin bahasan</h4><p>Di luar lapisan batas dan gelombang kejut, aliran gas cepat umumnya mendekati isentropik. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P / rho^gamma = konstan; T_2/T_1 = (P_2/P_1)^((gamma-1)/gamma) = (rho_2/rho_1)^(gamma-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan isentropik untuk mencari sifat lokal dari rasio tekanan atau temperatur.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara terkompresi isentropik dari P_1=100 kPa ke 200 kPa (gamma=1,4) mengalami kenaikan T_2/T_1 = 2^(0,2857) = 1,219. Jika T_1=300 K, T_2=365,7 K. Hitung rasio densitasnya.</p>
  <h4>Batas Cakupan</h4><p>Gagal melintasi gelombang kejut (terjadi kenaikan entropi).</p>
  <h4>Keterkaitan</h4><p>Dasar penurunan seluruh hubungan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran melalui gelombang kejut tetap bersifat isentropik.</p>
  </details>
  <details>
  <summary><h3>D. Rezim aliran: subsonik, transonik, supersonik, hipersonik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rezim aliran: subsonik, transonik, supersonik, hipersonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan karakter fisis sinyal tekanan di empat rentang bilangan Mach.</p>
  <h4>Poin bahasan</h4><p>Pola gelombang berubah drastis saat melewati M=1 karena gangguan tidak lagi mampu melawan arus. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Subsonik: M di bawah 0,8; Transonik: 0,8-1,2; Supersonik: 1,2-5; Hipersonik: M di atas 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan metode desain nosel, profil sayap, dan perlindungan panas terhadap rezim Mach target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesawat komersial bekerja di transonik (M≈0,82); terowongan angin uji supersonik bekerja di M=1,5 hingga 4; kapsul masuk atmosfer bekerja di hipersonik. Sebutkan satu ciri unik tiap rezim.</p>
  <h4>Batas Cakupan</h4><p>Efek kimia gas panas hipersonik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Peta orientasi Bab 1 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira aliran transonik hanyalah rata-rata linier subsonik dan supersonik.</p>
  </details>
  <details>
  <summary><h3>E. Satuan SI dan batas cakupan seri</h3></summary>
  <p><strong>Catatan:</strong> Membahas Satuan SI dan batas cakupan seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan konsistensi satuan dan pemisahan topik dari turbin gas (Buku 75).</p>
  <h4>Poin bahasan</h4><p>Seluruh soal memakai SI dasar: P (Pa/kPa), T (K), rho (kg/m³), V (m/s), R (J/kg·K). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>T (K) = T (°C) + 273,15; P_abs = P_gage + P_atm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konversi tekanan gage ke absolut sebelum menghitung rasio P/P_0!</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kesalahan pemula terjadi akibat memasukkan P_gage=0 kPa sebagai tekanan udara luar sehingga rasio P/P_0 bernilai nol. Selalu tambahkan 101,325 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus turbin gas (Buku 75) atau aerodinamika pesawat supersonik penuh.</p>
  <h4>Keterkaitan</h4><p>Acuan seluruh Bab 2 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai tekanan gage negatif ke rumus rasio isentropik.</p>
  </details>
  <details>
  <summary><h3>F. Klasifikasi persamaan 1D kuasi-satudimensi vs 2D</h3></summary>
  <p><strong>Catatan:</strong> Membahas Klasifikasi persamaan 1D kuasi-satudimensi vs 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aliran di dalam nosel bertampang berubah dari gelombang kejut miring dan ekspansi 2D.</p>
  <h4>Poin bahasan</h4><p>Pendekatan kuasi-1D memadai untuk nosel konvergen-divergen; sudut belok tajam menuntut analisis 2D. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Kuasi-1D: A=A(x); 2D: sudut belok aliran theta dan sudut gelombang beta/mu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model sesederhana mungkin yang tetap menangkap fisika utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Nosel roket dihitung awal dengan model kuasi-1D (Bab 5-7), sementara sirip atau baji supersonik membutuhkan kejut miring dan ekspansi Prandtl-Meyer 2D (Bab 12-16).</p>
  <h4>Batas Cakupan</h4><p>Simulasi 3D penuh viskos dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Struktur pembacaan buku secara bertahap.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus kejut normal 1D untuk menganalisis sayap lancip bermiring 10°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kecepatan Suara dan Bilangan Mach</h2></summary>
<p><strong>Catatan:</strong> Memahami perambatan gangguan akustik kecil dan makna kerucut Mach pada aliran supersonik.</p>
  <details>
  <summary><h3>A. Penurunan kecepatan suara a</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penurunan kecepatan suara a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kecepatan rambat gelombang tekanan lemah dari kekekalan massa dan momentum.</p>
  <h4>Poin bahasan</h4><p>Gelombang akustik sangat lemah sehingga prosesnya dianggap isentropik. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>a = akar((dP/drho)_s) = akar(gamma · R · T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa untuk gas ideal, a hanya bergantung pada temperatur absolut T, bukan tekanan!</p>
  <h4>Contoh &amp; latihan</h4><p>Di udara 15 °C (288,15 K), a = akar(1,4×287×288,15) = 340,3 m/s. Pada ketinggian stratosfer 216,7 K, a turun ke 295,1 m/s. Hitung a di gas Helium (gamma=1,67, R=2077 J/kg·K) suhu 300 K.</p>
  <h4>Batas Cakupan</h4><p>Pada gas nyata sangat padat diperlukan koreksi kompresibilitas Z.</p>
  <h4>Keterkaitan</h4><p>Dipakai di setiap perhitungan Mach Bab 3 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tekanan udara pada suhu sama akan mempercepat suara.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Mach M dan klasifikasi kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Bilangan Mach M dan klasifikasi kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan kecepatan aliran sebagai kelipatan kecepatan suara lokal.</p>
  <h4>Poin bahasan</h4><p>Perubahan temperatur sepanjang nosel membuat a lokal berubah sehingga M tidak selalu linier dengan V. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M = V / a = V / akar(gamma · R · T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan temperatur statis lokal T (bukan T_0 stagnasi) saat menghitung a lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Gas pada V=400 m/s dan T=500 K (a=448 m/s) bersifat subsonik (M=0,89), meski pada udara ruang 288 K kecepatan 400 m/s sudah supersonik (M=1,18)! Jelaskan artinya.</p>
  <h4>Batas Cakupan</h4><p>Pada kecepatan sangat tinggi, angka Mach penerbangan berbeda dari Mach lokal permukaan.</p>
  <h4>Keterkaitan</h4><p>Inti Bab 4 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membagi kecepatan lokal dengan kecepatan suara permukaan laut 340 m/s di semua suhu.</p>
  </details>
  <details>
  <summary><h3>C. Zona aksi dan zona senyap (kerucut Mach)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Zona aksi dan zona senyap (kerucut Mach).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan perbedaan perambatan gelombang suara dari sumber diam, subsonik, dan supersonik.</p>
  <h4>Poin bahasan</h4><p>Pada M lebih dari 1, seluruh gangguan terkurung di belakang selubung kerucut Mach. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>sin(mu) = 1 / M (dengan mu sudut Mach).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut mu untuk memprediksi lokasi pertama gelombang suara pesawat atau baji menyentuh tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesawat M=2,0 membentuk sudut Mach mu = arcsin(0,5) = 30°. Semakin besar M, semakin runcing kerucut gelombang ke belakang. Hitung mu untuk M=1,25 dan M=4,0.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk gangguan lemah infinitesimal; kejut kuat memiliki sudut beta lebih besar dari mu.</p>
  <h4>Keterkaitan</h4><p>Dasar ekspansi Prandtl-Meyer Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gelombang tekanan dapat memberi peringatan ke hulu benda supersonik.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan sudut Mach dan ledakan sonik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan sudut Mach dan ledakan sonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal fisis sonic boom ketika pesawat supersonik melintasi pengamat.</p>
  <h4>Poin bahasan</h4><p>Akumulasi energi tekanan sepanjang kerucut gelombang berubah menjadi kejut berbentuk huruf N. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang depannya merambat tajam tepat setelah pesawat sudah melewati atas pengamat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan tan(mu) = h / d untuk memperkirakan posisi pesawat saat suara terdengar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesawat terbang setinggi h=10 km pada M=2 (mu=30°): suara kejut baru tiba di telinga ketika pesawat sudah maju sejauh d = 10/tan(30°) ≈ 17,3 km di depan pengamat!</p>
  <h4>Batas Cakupan</h4><p>Dissipasi atmosfer dan refraksi angin tidak dihitung di sini.</p>
  <h4>Keterkaitan</h4><p>Contoh intuitif akustik supersonik.</p>
  <h4>Kesalahan umum</h4><p>Mengira ledakan sonik hanya terjadi tepat sekali saat pesawat menembus M=1.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan suara di gas selain udara</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kecepatan suara di gas selain udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan a pada uap air, karbon dioksida, metana, dan gas ringan roket.</p>
  <h4>Poin bahasan</h4><p>Gas bermassa molekul kecil (H2, He) memiliki R tinggi sehingga kecepatan suaranya jauh melampaui udara. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>R = R_u / M_molar (dengan R_u = 8314,5 J/(kmol·K)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R masing-masing gas sebelum memasukkan ke akar(gamma·R·T).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu 300 K, udara (M=28,97) memiliki a=347 m/s sedangkan hidrogen (M=2,016, gamma=1,41) memiliki a≈1321 m/s! Jelaskan mengapa gas ringan unggul di propulsi roket.</p>
  <h4>Batas Cakupan</h4><p>Gas campuran memerlukan berat molekul rata-rata molar.</p>
  <h4>Keterkaitan</h4><p>Relevan pada aplikasi nosel roket Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta gamma=1,4 dan R=287 untuk gas buang CO2 atau Helium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kondisi Stagnasi dan Energi Total</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan besaran total T_0, P_0, dan rho_0 saat gas diperlambat secara isentropik hingga diam.</p>
  <details>
  <summary><h3>A. Temperatur stagnasi T_0 dan kekekalan entalpi total</h3></summary>
  <p><strong>Catatan:</strong> Membahas Temperatur stagnasi T_0 dan kekekalan entalpi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa T_0 tetap konstan pada seluruh aliran adiabatik meski terjadi gesekan maupun kejut.</p>
  <h4>Poin bahasan</h4><p>Persamaan energi gas sempurna menyatukan entalpi statis dan energi kinetik menjadi entalpi total h_0. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>h_0 = h + V²/2  ⇒  T_0 / T = 1 + [(gamma - 1)/2] · M².</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan T_0 sebagai jangkar tetap pada perhitungan aliran adiabatik melintasi kejut normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara M=2,0 (gamma=1,4) pada suhu statis T=220 K memiliki T_0 = 220·(1 + 0,2×4) = 396 K (123 °C!). Hitung kenaikan suhu stagnasi pada M=3,0.</p>
  <h4>Batas Cakupan</h4><p>Berubah hanya jika ada penambahan/pembuangan kalor luar atau kerja poros.</p>
  <h4>Keterkaitan</h4><p>Konstanta paling berharga di Bab 8 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap temperatur hidung pesawat supersonik sama dengan suhu udara sekitar.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan stagnasi P_0 dan densitas stagnasi rho_0</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tekanan stagnasi P_0 dan densitas stagnasi rho_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rasio P_0/P dan rho_0/rho pada perlambatan isentropik.</p>
  <h4>Poin bahasan</h4><p>P_0 adalah tekanan maksimum yang tercapai jika gas dihentikan tanpa rugi entropi. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_0 / P = (1 + [(gamma-1)/2]·M²)^(gamma/(gamma-1)); rho_0 / rho = (1 + [(gamma-1)/2]·M²)^(1/(gamma-1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bedakan P_0 isentropik terhadap tekanan Pitot di belakang gelombang kejut (Bab 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M=1,0 (gamma=1,4), rasio kritis bernilai P*/P_0 = 0,5283, T*/T_0 = 0,8333, dan rho*/rho_0 = 0,6339! Cek angka P_0/P untuk M=2,0 (≈7,824).</p>
  <h4>Batas Cakupan</h4><p>P_0 turun ketika melintasi gelombang kejut atau gesekan.</p>
  <h4>Keterkaitan</h4><p>Fondasi tabel isentropik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira P_0 tetap konstan saat gas melewati gelombang kejut normal.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi bintang (sonic reference state)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kondisi bintang (sonic reference state).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan sifat T*, P*, rho*, dan a* saat M=1 sebagai titik rujukan perhitungan.</p>
  <h4>Poin bahasan</h4><p>Memudahkan normalisasi kecepatan dan perhitungan tabel aliran tanpa mengetahui tangki sumber langsung. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>T* / T_0 = 2 / (gamma + 1); P* / P_0 = [2/(gamma+1)]^(gamma/(gamma-1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk udara gamma=1,4: hafalkan rasio penting 0,8333 (T*) dan 0,5283 (P*).</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki udara pada T_0=300 K dan P_0=500 kPa mencapai kecepatan suara di tenggorokan dengan T*=250 K, P*=264,1 kPa, dan V*=a*=316,9 m/s. Hitung rho* di tenggorokan.</p>
  <h4>Batas Cakupan</h4><p>Sifat bintang berbeda nilai jika gamma berubah.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 5, Bab 6, dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu tangki T_0 di dalam rumus kecepatan suara tenggorokan.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan maksimum adiabatik V_max</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kecepatan maksimum adiabatik V_max.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas kecepatan teoretis gas saat seluruh entalpi total diubah ke energi kinetik.</p>
  <h4>Poin bahasan</h4><p>Tercapai secara ideal ketika temperatur statis turun menuju nol mutlak (ekspansi ke vakum). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>V_max = akar(2 · c_p · T_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kecepatan keluar nosel terhadap V_max untuk menilai seberapa jauh energi termal telah dikonversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T_0=300 K udara (c_p=1004,5), V_max = akar(2×1004,5×300) ≈ 776 m/s. Bandingkan dengan gas panas roket T_0=3000 K.</p>
  <h4>Batas Cakupan</h4><p>Pada kenyataannya gas mengembun sebelum T benar-benar mencapai 0 K.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gas dapat dipercepat tak terhingga hanya dengan memperpanjang nosel.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh perubahan entropi terhadap P_0</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh perubahan entropi terhadap P_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan penurunan tekanan stagnasi secara eksak dengan kenaikan entropi aliran adiabatik.</p>
  <h4>Poin bahasan</h4><p>Semakin kuat irreversibilitas (kejut atau gesekan), semakin rendah P_0 yang tersisa. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_02 / P_01 = exp[ -(s_2 - s_1) / R ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio P_02/P_01 sebagai ukuran utama kerugian efisiensi nosel atau diffuser supersonik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proses kejut menaikkan entropi Δs = 50 J/(kg·K) pada udara (R=287), maka P_02/P_01 = exp(-50/287) ≈ 0,840 (kehilangan 16% tekanan total!). Hitung untuk Δs=100.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk aliran adiabatik di mana T_01 = T_02.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada Bab 9 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan entropi mengubah nilai T_0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aliran Isentropik Kuasi-1D dan Hubungan Luas</h2></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana perubahan luas penampang A(x) memengaruhi kecepatan dan bilangan Mach.</p>
  <details>
  <summary><h3>A. Persamaan area-velocity (Hugoniot)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan area-velocity (Hugoniot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan diferensial antara perubahan luas dA/A dan perubahan kecepatan dV/V.</p>
  <h4>Poin bahasan</h4><p>Perilaku nosel terbalik total saat melintasi batas sonik M = 1! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>dA / A = (M² - 1) · (dV / V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda (M² - 1) sebelum merancang geometri penyempitan atau pelebaran saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat subsonik (Mkurang dari 1), penyempitan (dAkurang dari 0) mempercepat aliran (dVlebih dari 0). Saat supersonik (Mlebih dari 1), justru pelebaran (dAlebih dari 0) yang mempercepat aliran! Pada M=1, dA wajib nol (tenggorokan).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran isentropik adiabatik kuasi-1D.</p>
  <h4>Keterkaitan</h4><p>Dasar eksistensi nosel de Laval Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mempercepat aliran udara di atas Mach 1 hanya memakai pipa yang terus menyempit.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan luas A/A* sebagai fungsi Mach</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan luas A/A* sebagai fungsi Mach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan rasio luas tenggorokan untuk menghubungkan geometri nosel terhadap M.</p>
  <h4>Poin bahasan</h4><p>Setiap nilai A/A* lebih dari  1 memiliki tepat dua solusi Mach: satu subsonik dan satu supersonik! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>A/A* = (1/M) · [ (2/(gamma+1)) · (1 + ((gamma-1)/2)·M²) ]^((gamma+1)/(2(gamma-1))).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan numerik atau baca tabel isentropik untuk mendapatkan dua akar M dari satu nilai A/A*.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara gamma=1,4 dan A/A*=2,0, akar subsoniknya M≈0,306 sedangkan akar supersoniknya M≈2,197! Verifikasi apakah P_back menentukan akar mana yang aktif.</p>
  <h4>Batas Cakupan</h4><p>A* selalu merepresentasikan luas tenggorokan hipotetis/aktual tempat M=1.</p>
  <h4>Keterkaitan</h4><p>Dipakai di setiap desain nosel Bab 6 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu nilai rasio luas A/A* hanya cocok dengan satu kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Laju aliran massa dan fenomena choking</h3></summary>
  <p><strong>Catatan:</strong> Membahas Laju aliran massa dan fenomena choking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan laju massa maksimum per satuan luas saat aliran mencapai kondisi sonik di tenggorokan.</p>
  <h4>Poin bahasan</h4><p>Saat tenggorokan mencapai M=1, menurunkan tekanan balik lebih jauh tidak dapat menambah debit massa lagi. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>m_dot_max = [ A* · P_0 / akar(T_0) ] · akar(gamma/R) · [2/(gamma+1)]^((gamma+1)/(2(gamma-1))).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk udara (gamma=1,4, R=287), sederhanakan menjadi m_dot_max ≈ 0,04042 · A* · P_0 / akar(T_0).</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang nosel berluas A*=10 cm² (1e-3 m²) dari tangki P_0=400 kPa, T_0=300 K menghasilkan m_dot_max = 0,04042·1e-3·4e5/17,32 ≈ 0,933 kg/s. Hitung jika P_0 dinaikkan jadi 800 kPa.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan m_dot saat choked hanya bisa lewat menaikkan P_0, memperbesar A*, atau menurunkan T_0.</p>
  <h4>Keterkaitan</h4><p>Inti perhitungan nosel konvergen Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira menurunkan P_back ke vakum akan melipatgandakan laju keluar tangki yang sudah choked.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh rasio kalor spesifik gamma</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh rasio kalor spesifik gamma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio tekanan kritis dan ekspansi antara gas monoatomik, diatomik, dan poliatomik.</p>
  <h4>Poin bahasan</h4><p>Nilai gamma bervariasi (He/Ar=1,67; udara/N2=1,4; CO2/gas buang≈1,2-1,3). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P*/P_0 untuk gamma=1,67 adalah 0,487; untuk gamma=1,4 adalah 0,528; untuk gamma=1,3 adalah 0,546.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu nilai gamma yang cocok dengan gas kerja, bukan angka default udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam ruang bakar roket bergas panas (gamma≈1,25), rasio tekanan kritis lebih tinggi dan perubahan luas A/A* untuk Mach sama berbeda cukup besar dibanding udara dingin. Hitung T*/T_0 untuk gamma=1,2.</p>
  <h4>Batas Cakupan</h4><p>Akan menjadi non-konstan pada gas sangat panas.</p>
  <h4>Keterkaitan</h4><p>Penting pada aplikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel isentropik udara 1,4 untuk aliran gas helium.</p>
  </details>
  <details>
  <summary><h3>E. Struktur tabel isentropik standar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Struktur tabel isentropik standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai pembacaan interpolasi tabel M, P/P_0, T/T_0, rho/rho_0, dan A/A*.</p>
  <h4>Poin bahasan</h4><p>Membaca satu kolom apa saja langsung mengunci seluruh baris kolom sifat lainnya. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Pola kerja: diketahui P/P_0 -lebih dari  baca M -lebih dari  baca T/T_0 dan A/A*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan interpolasi linier rapi bila angka berada di antara dua baris tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila P/P_0 = 0,200 pada udara 1,4, baca M ≈ 1,707 dan T/T_0 ≈ 0,632. Periksa kembali memakai rumus analitik.</p>
  <h4>Batas Cakupan</h4><p>Tabel berbeda untuk setiap nilai gamma.</p>
  <h4>Keterkaitan</h4><p>Keterampilan cepat untuk Bab 5 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih kolom P/P_0 dengan P_02/P_01 kejut normal.</p>
  </details>
  <details>
  <summary><h3>F. Penerapan gas nyata pada tekanan sangat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penerapan gas nyata pada tekanan sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan hukum gas ideal gagal pada tangki kompresi ratusan atmosfer.</p>
  <h4>Poin bahasan</h4><p>Pada P sangat tinggi atau T mendekati titik cair, faktor kompresibilitas Z menyimpang dari 1. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P = Z · rho · R · T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai Z dari tabel gas termodinamika bila P_0 melampaui 5 hingga 10 MPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara 300 K pada 10 MPa memiliki Z ≈ 0,99-1,02 (masih dekat ideal), tetapi di 50 MPa mulai menyimpang besar. Sebutkan efeknya pada perhitungan m_dot_max.</p>
  <h4>Batas Cakupan</h4><p>Model gas ideal tetap memadai untuk sebagian besar aplikasi industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hukum gas ideal tepat mutlak di segala tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Nosel Konvergen dan Choking</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perilaku nosel penyempit murni dari aliran lambat hingga kondisi tercekik (choked).</p>
  <details>
  <summary><h3>A. Pengaruh penurunan tekanan balik P_b</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh penurunan tekanan balik P_b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri kurva distribusi tekanan dan debit ketika P_b diturunkan bertahap dari P_0 ke vakum.</p>
  <h4>Poin bahasan</h4><p>Debit naik mulus hingga P_b/P_0 mencapai rasio kritis 0,5283 lalu mendatar datar (choked). (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P_b/P_0 ≥ 0,5283: P_exit = P_b (subsonik). Jika P_b/P_0 kurang dari  0,5283: P_exit = 0,5283·P_0 (M_exit=1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji selalu P_b/P_0 terhadap rasio kritis sebelum menghitung kecepatan keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki udara 300 kPa membuang ke atmosfer 101,3 kPa (P_b/P_0 = 0,338 kurang dari  0,528). Nosel pasti choked dengan P_exit = 158,5 kPa dan M_exit = 1! Hitung ulang bila P_0 turun ke 150 kPa.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk nosel konvergen murni tanpa bagian divergen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar nosel C-D Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan keluar nosel konvergen otomatis turun menjadi 101,3 kPa saat choked.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa M tidak pernah melewati 1 di nosel konvergen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Mengapa M tidak pernah melewati 1 di nosel konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas kecepatan sonik pada bidang keluar tersempit nosel penyempit.</p>
  <h4>Poin bahasan</h4><p>Informasi penurunan tekanan di luar ujung nosel tidak dapat merambat mundur melewati bidang sonik M=1. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan keluar maksimum tetap V* = akar(gamma · R · T*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa ekspansi sisa dari P_exit ke P_b terjadi di luar nosel dalam bentuk kipas ekspansi bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah keluar dari ujung nosel yang choked (158,5 kPa menuju 101,3 kPa), jet udara membentuk pola berlian kejut (shock diamonds) yang terlihat pada knalpot jet. Jelaskan penyebab fisiknya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan pola jet 2D berada di luar lingkup 1D.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan perlunya tambahan divergen di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendapatkan M=2 dengan menambah panjang bagian konvergen.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan gaya dorong sederhana nosel konvergen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perhitungan gaya dorong sederhana nosel konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya reaksi dorong gabungan suku momentum dan suku perbedaan tekanan.</p>
  <h4>Poin bahasan</h4><p>Saat choked, tekanan keluar lebih tinggi dari atmosfer sehingga suku tekanan ikut menyumbang dorong. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_thrust = m_dot · V_exit + (P_exit - P_atm) · A_exit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan kedua suku dengan memastikan satuan P dalam Pa dan A dalam m².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_dot=0,933 kg/s, V_exit=317 m/s, P_exit=211 kPa, P_atm=101,3 kPa, A_exit=1e-3 m²: F_thrust = 295,8 + 109,7 = 405,5 N. Hitung jika P_atm=0 (vakum).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan gaya gesekan dinding internal.</p>
  <h4>Keterkaitan</h4><p>Dasar persamaan dorong roket Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku (P_exit - P_atm)·A_exit saat nosel sedang underexpanded.</p>
  </details>
  <details>
  <summary><h3>D. Pengosongan tangki gas bertekanan (blowdown)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengosongan tangki gas bertekanan (blowdown).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan waktu transisi dari kondisi choked ke tak-choked ketika tangki bocor atau dibuka.</p>
  <h4>Poin bahasan</h4><p>Selama P_tank lebih dari  1,893 × P_atm, laju kebocoran berbanding lurus dengan P_tank. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria masih choked: P_tank ≥ 1,893 · P_atm (≈ 192 kPa absolut untuk udara luar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan perubahan massa dm/dt = -m_dot_exit dengan asumsi isotermal atau isentropik tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup udara terkompresi 700 kPa terbuka ke atmosfer tetap berada dalam rezim choked hingga tekanan tangki turun mencapai ~192 kPa. Sebutkan efek pendinginan gas selama blowdown cepat.</p>
  <h4>Batas Cakupan</h4><p>Perpindahan panas dinding tangki diabaikan dalam model isentropik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi teknik keselamatan pabrik dan pneumatik.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus kebocoran inkompresibel akar(2ΔP/rho) pada tekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran debit dengan sonic nozzle (critical flow venturi)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengukuran debit dengan sonic nozzle (critical flow venturi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat choked untuk membuat alat ukur debit gas presisi yang kebal fluktuasi tekanan hilir.</p>
  <h4>Poin bahasan</h4><p>Alat kalibrasi standar yang hanya memerlukan pembacaan P_0 dan T_0 hulu! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>m_dot = C_d · m_dot_ideal(P_0, T_0, A*); dengan C_d ≈ 0,98-0,995.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga agar tekanan hilir selalu tetap di bawah batas kritis (umumnya P_b/P_0 kurang dari  0,8 pada diffuser pemulihan).</p>
  <h4>Contoh &amp; latihan</h4><p>Nozel sonik sangat disukai di laboratorium kalibrasi flow meter otomotif dan gas alam karena tidak butuh sensor tekanan diferensial rumit. Daftar 2 syarat kerjanya.</p>
  <h4>Batas Cakupan</h4><p>Koreksi gas nyata (faktor Z) wajib bagi tekanan sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tekanan hilir melewati batas unchoking tanpa disadari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Nosel Konvergen-Divergen (de Laval)</h2></summary>
<p><strong>Catatan:</strong> Memetakan seluruh rezim operasi nosel supersonik mulai dari subsonik penuh hingga desain sempurna.</p>
  <details>
  <summary><h3>A. Tujuh rezim aliran sepanjang penurunan P_b/P_0</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tujuh rezim aliran sepanjang penurunan P_b/P_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri transisi bertahap dari venturi subsonik, kejut di dalam divergen, hingga ekspansi sempurna.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva tekanan internal nosel bergantung pada posisi P_b terhadap tiga tekanan ambang kritis. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang: P_1 (batas subsonik murni), P_2 (kejut normal tepat di ujung exit), P_3 (kondisi desain supersonik sempurna).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P_1, P_2, dan P_3 terlebih dahulu untuk memetakan semua rezim nosel secara pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P_b berada di antara P_1 dan P_2, sebuah gelombang kejut normal duduk di dalam bagian divergen dan mengembalikan aliran menjadi subsonik menuju exit. Sebutkan rezim di antara P_2 dan P_3.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan aliran bebas separasi lapisan batas pada dinding divergen.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nosel C-D otomatis menghasilkan supersonik begitu ada aliran masuk.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi desain ideal (adapted / perfectly expanded)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kondisi desain ideal (adapted / perfectly expanded).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio luas A_e/A* agar tekanan keluar tepat sama dengan tekanan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Gaya dorong maksimum tercapai tepat saat P_exit = P_atm tanpa kejut maupun kipas luar. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_e / P_0 = P_atm / P_0  ⇒  tentukan M_design dan A_e / A*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang geometri nosel terhadap ketinggian operasi utama (roket atau turbin).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan aliran supersonik M=2,0 di atmosfer 101,3 kPa (P_e/P_0 = 0,1278), dibutuhkan tekanan ruang P_0 = 792,6 kPa dan rasio luas A_e/A* = 1,688! Hitung untuk M=3,0.</p>
  <h4>Batas Cakupan</h4><p>Hanya sempurna pada satu tekanan lingkungan tertentu.</p>
  <h4>Keterkaitan</h4><p>Digunakan di studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mendesain satu nosel tetap dan mengharapkan P_exit=P_atm dari permukaan laut hingga luar angkasa.</p>
  </details>
  <details>
  <summary><h3>C. Aliran overexpanded versus underexpanded</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran overexpanded versus underexpanded.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerugian akibat tekanan keluar terlalu rendah dibanding terlalu tinggi.</p>
  <h4>Poin bahasan</h4><p>Overexpanded (P_e kurang dari  P_atm) memicu kejut miring di luar; underexpanded (P_e lebih dari  P_atm) memicu kipas ekspansi di luar. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Overexpanded: P_2 kurang dari  P_b kurang dari  P_3; Underexpanded: P_b kurang dari  P_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram tekanan keluar untuk menjelaskan pola berlian kejut pada jet.</p>
  <h4>Contoh &amp; latihan</h4><p>Roket peluncur saat lepas landas di permukaan laut sering sedikit overexpanded agar efisien saat naik ke atmosfer tipis di atas (menjadi underexpanded). Jelaskan perubahannya.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi ekstrem overexpanded dapat menyebabkan separasi dalam nosel (risiko beban samping).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dengan Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi overexpanded dan underexpanded.</p>
  </details>
  <details>
  <summary><h3>D. Rugi aliran dan efisiensi adiabatik nosel</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rugi aliran dan efisiensi adiabatik nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan efek gesekan dinding nyata memakai faktor efisiensi kecepatan atau entalpi.</p>
  <h4>Poin bahasan</h4><p>Gesekan viskos sedikit memperlambat aliran dan menaikkan entropi di sepanjang dinding divergen. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>eta_nozzle = (h_0 - h_e,act) / (h_0 - h_e,s); umumnya 0,94 hingga 0,98 untuk nosel halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan perubahan temperatur isentropik dengan eta_nozzle untuk memperoleh V_exit aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan eta_nozzle=0,95, energi kinetik keluar turun 5% sehingga kecepatan keluar aktual sekitar akar(0,95) ≈ 97,5% dari ideal. Hitung selisih kecepatan jika V_ideal=600 m/s.</p>
  <h4>Batas Cakupan</h4><p>Performa aktual juga dipengaruhi sudut setengah kerucut divergen.</p>
  <h4>Keterkaitan</h4><p>Menjaga realitas perhitungan desain Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi 100% pada nosel berpanjang besar dan sempit.</p>
  </details>
  <details>
  <summary><h3>E. Batas sudut divergen dan separasi dinding</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batas sudut divergen dan separasi dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan sudut buka aman bagian divergen agar aliran tetap menempel dan tidak kehilangan momentum.</p>
  <h4>Poin bahasan</h4><p>Sudut terlalu besar memicu separasi; terlalu kecil memperpanjang nosel dan menambah berat/gesekan. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut setengah kerucut konvensional: theta_div ≈ 7° hingga 15° (roket bell nozzle melengkung lebih pendek).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga permukaan transisi tenggorokan halus agar tidak menciptakan gelombang kompresi internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nosel terowongan angin kecil, sudut setengah sekitar 6°-8° menjaga aliran tetap rata tanpa distorsi. Sebutkan keunggulan kontur bell nozzle.</p>
  <h4>Batas Cakupan</h4><p>Perancangan kontur method of characteristics berada pada studi lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mendesain transisi divergen 45° demi menghemat panjang nosel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gelombang Kejut Normal (Normal Shock)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis lonjakan diskontinu tekanan, temperatur, dan penurunan kecepatan melintasi kejut tegak lurus.</p>
  <details>
  <summary><h3>A. Fisika dan ketebalan mikro gelombang kejut</h3></summary>
  <p><strong>Catatan:</strong> Membahas Fisika dan ketebalan mikro gelombang kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kejut normal sebagai daerah sangat tipis tempat viskositas dan konduksi panas mengubah aliran seketika.</p>
  <h4>Poin bahasan</h4><p>Ketebalan kejut hanya beberapa kali panjang jalur bebas rata-rata molekul (~10^-7 m di udara laut). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena sangat tipis, gelombang kejut diperlakukan sebagai permukaan diskontinuitas adiabatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan volume atur tipis mengapit kejut dari sisi 1 (hulu supersonik) ke sisi 2 (hilir subsonik).</p>
  <h4>Contoh &amp; latihan</h4><p>Melintasi kejut normal dalam hitungan nanodetik, tekanan dan suhu udara melonjak drastis sementara Mach anjlok di bawah 1. Jelaskan mengapa hukum kedua termodinamika melarang kejut ekspansi.</p>
  <h4>Batas Cakupan</h4><p>Pada aliran sangat encer (hipersonik atmosfer atas), ketebalan kejut membesar.</p>
  <h4>Keterkaitan</h4><p>Dasar persamaan Rankine-Hugoniot Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang kejut memiliki ketebalan beberapa sentimeter di udara laut.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan kekekalan massa, momentum, dan energi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan kekekalan massa, momentum, dan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sistem persamaan aljabar Rankine-Hugoniot melintasi kejut normal.</p>
  <h4>Poin bahasan</h4><p>Energi total T_0 tetap konstan; entropi wajib naik sehingga hanya kompresi (M_1 lebih dari  1) yang sah secara fisis. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_1 u_1 = rho_2 u_2; P_1 + rho_1 u_1² = P_2 + rho_2 u_2²; h_1 + u_1²/2 = h_2 + u_2²/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi densitas dan kecepatan untuk memperoleh hubungan sifat hanya sebagai fungsi M_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari persamaan energi, T_02 tepat sama dengan T_01 meski gas mengalami lonjakan entropi besar. Tuliskan syarat hukum II termodinamika s_2 ≥ s_1.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kejut normal stasioner gas sempurna.</p>
  <h4>Keterkaitan</h4><p>Menurunkan rumus eksplisit Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan stagnasi P_0 ikut konstan seperti T_0.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan M_2, P_2/P_1, dan T_2/T_1 terhadap M_1</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan M_2, P_2/P_1, dan T_2/T_1 terhadap M_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sifat hilir kejut normal secara cepat memakai rumus eksplisit atau tabel kejut.</p>
  <h4>Poin bahasan</h4><p>Saat M_1 membesar, M_2 turun asimtotik menuju batas bawah ~0,378 (untuk gamma=1,4). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M_2² = [ 1 + ((gamma-1)/2)M_1² ] / [ gamma M_1² - (gamma-1)/2 ]; P_2/P_1 = 1 + [2 gamma/(gamma+1)](M_1² - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pastikan M_1 lebih dari  1 sebelum mengevaluasi rumus kejut normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara M_1=2,0 (gamma=1,4) melintasi kejut normal: M_2 = 0,5774, P_2/P_1 = 4,500, T_2/T_1 = 1,6875, dan P_02/P_01 = 0,7209! Cek angka P_02/P_01 saat M_1=3,0 (anjlok ke 0,328!).</p>
  <h4>Batas Cakupan</h4><p>Berubah nilainya untuk gas non-1,4.</p>
  <h4>Keterkaitan</h4><p>Digunakan terus di Bab 8 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira kejut normal sangat kuat di M_1=4 masih menghasilkan M_2 mendekati 1.</p>
  </details>
  <details>
  <summary><h3>D. Kehilangan tekanan stagnasi P_02/P_01</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kehilangan tekanan stagnasi P_02/P_01.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kerugian efisiensi sistem akibat munculnya gelombang kejut normal.</p>
  <h4>Poin bahasan</h4><p>Kejut lemah (M_1=1,1) hampir isentropik (rugi P_0 kurang dari  0,2%), sedangkan kejut kuat merusak efisiensi parah. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk M_1=1,2: P_02/P_01=0,993; M_1=1,5: 0,930; M_1=2,0: 0,721; M_1=3,0: 0,328.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang intake pesawat atau diffuser supersonik memakai rangkaian kejut miring lemah ketimbang satu kejut normal kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah satu kejut normal M=2,5 (rugi 50% P_0) menjadi beberapa kejut miring lemah diikuti kejut normal M=1,3 memangkas kerugian total menjadi di bawah 15%! Jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Hubungan eksak bergantung nilai gamma.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 7 ke Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan P_0 saat gas melintasi kejut di dalam nosel.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran kecepatan supersonik (rumus Rayleigh Pitot)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengukuran kecepatan supersonik (rumus Rayleigh Pitot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi pembacaan tabung Pitot di aliran supersonik karena terbentuk kejut lengkung di depan ujung probe.</p>
  <h4>Poin bahasan</h4><p>Tekanan yang dibaca tabung adalah P_02 (stagnasi di belakang kejut), bukan P_01 aliran bebas! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_02 / P_1 = { [(gamma+1)² M_1²] / [4 gamma M_1² - 2(gamma-1)] }^(gamma/(gamma-1)) · [ (1 - gamma + 2 gamma M_1²) / (gamma+1) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca rasio P_02/P_1 terukur dari sensor lalu cari M_1 di tabel kejut normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor statis membaca P_1=50 kPa dan Pitot membaca P_02=282 kPa (P_02/P_1=5,64), aliran bebas berada tepat di M_1≈2,0 (bukan nilai keliru dari rumus isentropik). Jelaskan mengapa rumus isentropik salah besar di sini.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid bila probe menghadap lurus sejajar aliran.</p>
  <h4>Keterkaitan</h4><p>Contoh terapan kunci di terowongan angin supersonik.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus isentropik P_0/P untuk menghitung Mach dari pembacaan tabung Pitot supersonik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kejut Normal di Dalam Nosel dan Diffuser</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan aliran isentropik dan loncatan kejut normal dalam satu saluran utuh.</p>
  <details>
  <summary><h3>A. Hubungan A_1* dan A_2* akibat kejut</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan A_1* dan A_2* akibat kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kenaikan entropi melintasi kejut memperbesar luas tenggorokan hipotetis A*.</p>
  <h4>Poin bahasan</h4><p>Karena m_dot dan T_0 tetap, penurunan P_0 memaksa A* membesar berbanding terbalik dengan P_0! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>A_2* / A_1* = P_01 / P_02 (lebih dari 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan A_2* yang baru setelah melewati kejut untuk membaca M_exit dari A_e/A_2*.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kejut normal terjadi di M_1=2,0 (P_02/P_01=0,7209), maka A_2*/A_1* = 1,387! Artinya setelah kejut, titik keluar nosel dihitung terhadap basis tenggorokan baru yang 38,7% lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran adiabatik di dalam saluran.</p>
  <h4>Keterkaitan</h4><p>Kunci menyelesaikan seluruh soal nosel Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai A_1* asli untuk mencari M_exit sesudah gelombang kejut.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan posisi kejut normal di dalam divergen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Menentukan posisi kejut normal di dalam divergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lokasi tepat x_shock ketika tekanan balik berada di antara P_2 dan P_3.</p>
  <h4>Poin bahasan</h4><p>Lakukan iterasi (atau metode langsung memakai P_b·A_e/(P_01·A_1*)) guna mendapatkan M_exit subsonik lalu M_1. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah langsung: hitung (P_e·A_e)/(P_01·A_1*), cari M_e subsonik, hitung P_02/P_01, lalu temukan lokasi M_1 kejut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasi bahwa lokasi A_shock lebih besar dari A_throat dan lebih kecil dari A_exit.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat P_b dinaikkan sedikit, kejut terdorong masuk lebih dekat ke tenggorokan (menjadi lebih lemah) hingga menghilang di tenggorokan. Jelaskan arah gerak kejut saat P_b turun.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kejut murni normal tanpa interaksi lapisan batas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung posisi kejut dengan menebak tekanan statis rata-rata linier.</p>
  </details>
  <details>
  <summary><h3>C. Batas desain diffuser supersonik (swallowing shock)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batas desain diffuser supersonik (swallowing shock).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kesulitan menyalakan terowongan angin supersonik akibat syarat rasio tenggorokan kedua.</p>
  <h4>Poin bahasan</h4><p>Tenggorokan kedua diffuser harus cukup lebar (lebih dari  A_2*) agar mampu menelan gelombang kejut normal saat start-up! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>A_throat,diff / A_throat,nozzle ≥ P_01 / P_02(M_test).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbesar ukuran tenggorokan diffuser saat start-up (geometri variabel) lalu persempit kembali setelah aliran supersonik stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk terowongan M_test=2,0 (P_01/P_02 = 1,387), tenggorokan kedua minimal 38,7% lebih lebar dari tenggorokan pertama selama fase penyalaan awal. Sebutkan dampaknya jika terlalu sempit.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk analisis 1D ideal tanpa gesekan dinding.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata Bab 18 (terowongan angin supersonik).</p>
  <h4>Kesalahan umum</h4><p>Membuat dua tenggorokan sama besar pada terowongan supersonik tetap sehingga aliran gagal start.</p>
  </details>
  <details>
  <summary><h3>D. Tekanan stagnasi minimum pengoperasian terowongan angin</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tekanan stagnasi minimum pengoperasian terowongan angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya kompresor/rasio tekanan yang dibutuhkan agar seksi uji tetap supersonik.</p>
  <h4>Poin bahasan</h4><p>Saat kejut tertahan tepat di ujung seksi uji, rasio P_01/P_atm minimum ditentukan oleh P_01/P_02(M_test). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>PR_min ≈ P_01 / P_02 (atau lebih kecil jika memakai diffuser efisien).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencanakan tangki udara dan kapasitas pompa vakum berdasarkan PR_min ditambah margin gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=3,0 tanpa diffuser pemulihan, dibutuhkan PR ≥ 3,05; memakai diffuser supersonik baik dapat memangkas kebutuhan tekanan menjadi sekitar separuhnya. Hitung PR ideal untuk M=2,5.</p>
  <h4>Batas Cakupan</h4><p>Rugi gesekan pipa dan katup menambah kebutuhan nyata.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan terowongan M=3 bekerja memakai blower bertekanan rendah 1,2 atm.</p>
  </details>
  <details>
  <summary><h3>E. Catatan kejut bergerak (moving normal shock)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Catatan kejut bergerak (moving normal shock).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan transformasi kecepatan relatif untuk gelombang ledakan atau piston mendadak.</p>
  <h4>Poin bahasan</h4><p>Dengan berpindah ke kerangka acuan yang bergerak bersama kejut V_s, seluruh persamaan kejut stasioner kembali berlaku! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M_1,rel = (V_s - V_1) / a_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah semua kecepatan ke kerangka relatif kejut, selesaikan, lalu kembalikan ke kerangka diam lab.</p>
  <h4>Contoh &amp; latihan</h4><p>Gelombang kejut yang merambat di udara diam 340 m/s pada kecepatan 680 m/s memiliki M_1,rel=2,0 sehingga mendorong udara diam di belakangnya melaju ke depan. Sebutkan satu contoh alat lab (shock tube).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perambatan ledakan bola 3D.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kecepatan gas diam lab langsung ke tabel kejut tanpa transformasi V_s.</p>
  </details>
  <details>
  <summary><h3>F. Perhitungan langsung M_1 dari rasio P_02/P_01</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perhitungan langsung M_1 dari rasio P_02/P_01.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi kekuatan kejut yang mungkin terjadi hanya dari pengukuran efisiensi tekanan total.</p>
  <h4>Poin bahasan</h4><p>Karena P_02/P_01 menurun monoton terhadap M_1, satu nilai rasio menunjuk satu M_1 unik. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Baca balik kolom P_02/P_01 pada tabel kejut normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cara ini saat mendiagnosis kerugian diffuser atau intake yang diuji.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran menunjukkan P_02/P_01=0,813, langsung mengindikasikan kejut ekuivalen sekitar M_1≈1,80! Hitung estimasi kenaikan suhu melintasinya.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk satu kejut normal tunggal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan P_0 dari gesekan dinding selalu berasal dari kejut normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aliran Fanno (Gesekan dalam Pipa Konstan)</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan efek gesekan dinding adiabatik pada pipa berpenampang tetap terhadap bilangan Mach.</p>
  <details>
  <summary><h3>A. Asumsi dasar aliran Fanno dan entropi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membahas Asumsi dasar aliran Fanno dan entropi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurai mengapa gesekan mendorong aliran subsonik mempercepat ke M=1 dan supersonik melambat ke M=1.</p>
  <h4>Poin bahasan</h4><p>Gesekan selalu menaikkan entropi; pada diagram T-s kurva Fanno memuncak tepat di M=1! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Adiabatik (T_0 = konstan), luas konstan (A = konstan), ada gesekan (f lebih dari  0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan selalu perubahan Mach di garis Fanno menuju titik M=1.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dengan intuisi pipa inkompresibel, gas subsonik di pipa panjang adiabatik justru semakin cepat dan tekanannya turun akibat gesekan! Sebutkan perilaku berlawanannya pada gas supersonik.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pipa prismatik lurus tanpa transfer panas.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung aliran Rayleigh Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira gesekan dinding selalu memperlambat aliran gas supersonik maupun subsonik.</p>
  </details>
  <details>
  <summary><h3>B. Parameter panjang maksimum gesekan 4f L*/D</h3></summary>
  <p><strong>Catatan:</strong> Membahas Parameter panjang maksimum gesekan 4f L*/D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seberapa panjang pipa sebelum gesekan mencekik aliran mencapai M=1 di ujung keluar.</p>
  <h4>Poin bahasan</h4><p>Sifat * (M=1) menjadi titik jangkar ujung gesekan yang menghubungkan panjang pipa ke M_1 dan M_2. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>L_12 = L_1* - L_2* = (D / (4f)) · [ (4fL*/D)_1 - (4fL*/D)_2 ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f Fanning (f_F = f_Darcy / 4) atau selalu pakai bentuk f_Darcy · L* / D agar tidak tertukar faktor 4!</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa halus D=0,05 m, f_Darcy=0,020 mengalirkan udara M_1=0,3 ((fL*/D)_1 ≈ 5,30). Panjang maksimum hingga choked L* = 5,30·0,05/0,020 = 13,25 m! Hitung ulang jika M_1=0,5.</p>
  <h4>Batas Cakupan</h4><p>Faktor gesek rata-rata dianggap konstan sepanjang pipa.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk desain jaringan udara pabrik.</p>
  <h4>Kesalahan umum</h4><p>Tertukar faktor 4 antara f Fanning dan f Darcy-Weisbach.</p>
  </details>
  <details>
  <summary><h3>C. Perubahan P, T, dan P_0 sepanjang garis Fanno</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perubahan P, T, dan P_0 sepanjang garis Fanno.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tren turun-naiknya sifat gas pada dua cabang subsonik dan supersonik.</p>
  <h4>Poin bahasan</h4><p>Tekanan stagnasi P_0 selalu turun baik di cabang subsonik maupun supersonik karena kenaikan entropi. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Subsonik: M↑, P↓, T↓, V↑, P_0↓; Supersonik: M↓, P↑, T↑, V↓, P_0↓.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio P/P*, T/T*, dan P_0/P_0* dari tabel Fanno untuk stasiun 1 dan 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran gas pipa subsonik panjang, penurunan tekanan statis P jauh lebih tajam daripada prediksi inkompresibel karena gas terus mengembang. Sebutkan efeknya pada densitas.</p>
  <h4>Batas Cakupan</h4><p>T_0 tetap konstan sepanjang pipa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta Fanno Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira temperatur gas di ujung pipa berkecepatan tinggi naik akibat gesekan pada cabang subsonik.</p>
  </details>
  <details>
  <summary><h3>D. Efek pipa lebih panjang dari L* (choking gesekan)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Efek pipa lebih panjang dari L* (choking gesekan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan apa yang terjadi bila panjang fisik pipa melampaui L* awal aliran.</p>
  <h4>Poin bahasan</h4><p>Aliran memaksa M_1 turun agar L* baru tepat sama dengan panjang pipa, menurunkan debit massa! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada supersonik, panjang berlebih mendorong gelombang kejut normal masuk ke dalam pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang M_1 baru dari tabel memakai nilai (fL*/D) = f·L_pipa/D.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pipa subsonik M_1=0,3 (L*=13,25 m) diperpanjang menjadi 25 m, M_1 masuk akan merosot ke ~0,23 sehingga debit massa berkurang. Jelaskan perbedaannya dengan choking nosel.</p>
  <h4>Batas Cakupan</h4><p>Untuk pemodelan sangat presisi gunakan variasi f terhadap Re.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis sistem pneumatik industri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju masuk M_1 tetap sama saat panjang pipa dilipatgandakan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan Fanno vs nosel isentropik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ringkasan perbandingan Fanno vs nosel isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan intuisi perbedaan aliran akibat perubahan luas versus aliran akibat gesekan.</p>
  <h4>Poin bahasan</h4><p>Keduanya dapat mencapai choking M=1, tetapi Fanno menurunkan P_0 sedangkan isentropik mempertahankannya. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Cek cepat: ada A berubah -lebih dari  Isentropik; A tetap + ada gesek -lebih dari  Fanno; A tetap + ada kalor -lebih dari  Rayleigh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan setiap ruas pipa terlebih dahulu sebelum membuka tabel yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem nyata, nosel masuk bersifat isentropik pendek dan pipa lurus panjang setelahnya bersifat Fanno. Urutkan pasangan tabel yang dipakai.</p>
  <h4>Batas Cakupan</h4><p>Kombinasi simultan gesekan + kalor + perubahan luas memerlukan integrasi ODE.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke aliran Rayleigh Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel isentropik untuk pipa konstan panjang penuh gesekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aliran Rayleigh (Penambahan Kalor)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan dampak pemanasan atau pendinginan tanpa gesekan pada aliran gas dalam saluran berluas tetap.</p>
  <details>
  <summary><h3>A. Asumsi aliran Rayleigh dan pergeseran T_0</h3></summary>
  <p><strong>Catatan:</strong> Membahas Asumsi aliran Rayleigh dan pergeseran T_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penambahan kalor q mengubah temperatur total T_0 dan mendorong aliran menuju M=1.</p>
  <h4>Poin bahasan</h4><p>Seperti Fanno, pemanasan mendorong baik subsonik maupun supersonik menuju titik choking M=1! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>q = c_p · (T_02 - T_01); luas konstan, bebas gesekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio T_0/T_0* di tabel Rayleigh untuk mencari M_2 setelah diberi kalor q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang bakar ramjet atau saluran pembakar gas, panas masuk menaikkan T_0 namun bisa mencekik aliran jika q terlalu besar (thermal choking). Jelaskan batas q_max.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan penambahan massa bahan bakar kecil secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Pasangan konseptual dari Fanno Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap temperatur total T_0 tetap konstan saat gas dipanaskan.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena paradoks pendinginan sekitar M=1/akar(gamma)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Fenomena paradoks pendinginan sekitar M=1/akar(gamma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan rentang unik di mana penambahan panas justru menurunkan temperatur statis T!</p>
  <h4>Poin bahasan</h4><p>Puncak kurva T-s berada tepat di M = 1/akar(gamma) (~0,845 untuk udara), bukan di M=1! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 0,845 kurang dari  M kurang dari  1,0: menambah panas menaikkan M dan menurunkan T statis karena lonjakan energi kinetik melebihi panas masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek apakah M_1 masuk berada di atas atau di bawah 0,845 sebelum memprediksi tren T.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan kalor pada udara subsonik M=0,90 membuat temperatur statis justru turun meski T_0 naik! Jelaskan mekanisme energi di baliknya.</p>
  <h4>Batas Cakupan</h4><p>Fenomena unik di rentang transonik sempit.</p>
  <h4>Keterkaitan</h4><p>Memberi wawasan fisika mendalam Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah kalor selalu menaikkan temperatur statis T di seluruh rentang Mach.</p>
  </details>
  <details>
  <summary><h3>C. Kerugian tekanan stagnasi akibat pemanasan (Rayleigh loss)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kerugian tekanan stagnasi akibat pemanasan (Rayleigh loss).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan P_0 yang tak terhindarkan saat gas bergerak diberi panas.</p>
  <h4>Poin bahasan</h4><p>Penambahan kalor di kecepatan Mach tinggi menyebabkan penurunan tekanan total sangat besar. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_02 / P_01 selalu kurang dari  1 pada pemanasan (q lebih dari  0) baik subsonik maupun supersonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Usahakan ruang bakar bekerja pada bilangan Mach rendah (misal M ≈ 0,1-0,2) guna menekan rugi P_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Memanaskan gas di M=0,8 membuang jauh lebih banyak tekanan stagnasi dibanding memanaskannya di M=0,15. Jelaskan alasannya pada desain ruang bakar mesin jet.</p>
  <h4>Batas Cakupan</h4><p>Pendinginan (q kurang dari  0) justru dapat sedikit menaikkan P_0.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pemahaman awal mesin propulsi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan tekanan stagnasi di ruang bakar.</p>
  </details>
  <details>
  <summary><h3>D. Batas kalor maksimum (thermal choking)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batas kalor maksimum (thermal choking).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar kalor spesifik q_max yang tepat membawa aliran ke kondisi M=1 di keluar.</p>
  <h4>Poin bahasan</h4><p>Jika kalor melebihi q_max, aliran subsonik memaksa M_1 turun sehingga debit berkurang. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>q_max = c_p · (T_0* - T_01).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T_0* dari T_01 dan tabel Rayleigh sebelum menghitung q_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara masuk M_1=0,3 pada T_01=300 K (T_0/T_0* = 0,3469) memberi T_0* = 864,8 K sehingga q_max ≈ 567 kJ/kg. Hitung ulang bila M_1=0,5.</p>
  <h4>Batas Cakupan</h4><p>Pada cabang supersonik, q berlebih memicu kejut normal di hulu.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung ruang bakar kecepatan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan panas melebihi q_max tanpa mengecek perubahan aliran masuk.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Rayleigh dan contoh ruang bakar sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tabel Rayleigh dan contoh ruang bakar sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan satu perhitungan aliran pemanasan subsonik lengkap dari M_1 hingga T_2 dan P_2.</p>
  <h4>Poin bahasan</h4><p>Semua sifat P/P*, T/T*, P_0/P_0*, dan T_0/T_0* dibaca langsung dari satu kolom M. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio akhir = (sifat_2 / sifat*) / (sifat_1 / sifat*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: cari T_02, hitung rasio T_02/T_0*, baca M_2, lalu hitung P_2 dan T_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemanasan udara M_1=0,2 dari T_01=300 K menjadi T_02=600 K, kecepatan gas berlipat lebih dari dua kali lipat dan tekanan statis turun sedikit. Verifikasi memakai rasio T_0/T_0*.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perubahan komposisi gas akibat pembakaran.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira tekanan statis naik saat gas dipanaskan di pipa terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Gelombang Kejut Miring (Oblique Shock)</h2></summary>
<p><strong>Catatan:</strong> Memperluas teori gelombang kejut 1D ke kasus 2D ketika aliran supersonik berbelok menekan ke dalam.</p>
  <details>
  <summary><h3>A. Geometri sudut belok theta dan sudut kejut beta</h3></summary>
  <p><strong>Catatan:</strong> Membahas Geometri sudut belok theta dan sudut kejut beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara sudut baji theta, sudut gelombang miring beta, dan komponen kecepatan normal/tangensial.</p>
  <h4>Poin bahasan</h4><p>Komponen kecepatan tangensial tidak berubah melintasi kejut miring; hanya komponen normal yang mengalami loncatan! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M_n1 = M_1 · sin(beta); w_1 = w_2 (tangensial tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan seluruh rumus/tabel kejut normal Bab 7 memakai M_n1 untuk memperoleh M_n2, P_2/P_1, T_2/T_1, dan P_02/P_01.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara M_1=2,0 mengenai baji sehingga membentuk kejut miring beta=40°. Maka M_n1 = 2,0·sin(40°) = 1,286! Lonjakan tekanan P_2/P_1 jauh lebih lembut dibanding kejut normal M_1=2,0. Hitung P_2/P_1 dari M_n1.</p>
  <h4>Batas Cakupan</h4><p>Aliran di belakang kejut miring lemah tetap supersonik (M_2 lebih dari  1).</p>
  <h4>Keterkaitan</h4><p>Dasar Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan M_1 utuh (bukan M_1·sin beta) ke dalam rumus kejut normal.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan theta-beta-M dan batas defleksi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan theta-beta-M dan batas defleksi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan diagram theta-beta-M untuk menentukan apakah kejut terpasang (attached) atau terlepas (detached).</p>
  <h4>Poin bahasan</h4><p>Untuk setiap M_1 terdapat satu sudut belok maksimum theta_max di atas mana kejut wajib lepas melengkung! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>tan(theta) = 2 cot(beta) · [ (M_1² sin²(beta) - 1) / (M_1² (gamma + cos 2 beta) + 2) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk theta kurang dari  theta_max terdapat dua solusi: kejut lemah (beta kecil, umum terjadi di udara terbuka) dan kejut kuat (beta besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M_1=2,0 (gamma=1,4), theta_max ≈ 23°. Jika sudut setengah baji hanya 10°, kejut terpasang lemah muncul sekitar beta≈39,3°. Jika baji 30°, kejut lepas menjadi bow shock! Jelaskan penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Kejut kuat terjadi hanya bila tekanan hilir dipaksa sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan di analisis baji dan cone Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kejut selalu menempel pada sudut baji 40° di M=2.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung M_2 di belakang kejut miring</h3></summary>
  <p><strong>Catatan:</strong> Membahas Menghitung M_2 di belakang kejut miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan bilangan Mach penuh hilir dari komponen normal M_n2 dan selisih sudut beta-theta.</p>
  <h4>Poin bahasan</h4><p>Geometri segitiga kecepatan mengaitkan arah baru aliran yang sejajar permukaan baji. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M_2 = M_n2 / sin(beta - theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan memakai sudut (beta - theta) bukan beta saja di penyebut!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M_1=2,0, theta=10°, beta=39,3° didapat M_n1=1,267, M_n2≈0,803. Maka M_2 = 0,803/sin(29,3°) ≈ 1,64 (masih supersonik!). Bandingkan dengan M_2=0,577 pada kejut normal.</p>
  <h4>Batas Cakupan</h4><p>Cek bahwa P_02/P_01 juga jauh lebih baik daripada kejut normal.</p>
  <h4>Keterkaitan</h4><p>Kunci pemecahan soal supersonik 2D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi M_n2 dengan sin(beta - theta).</p>
  </details>
  <details>
  <summary><h3>D. Kejut lepas (detached bow shock) di depan benda tumpul</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kejut lepas (detached bow shock) di depan benda tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi hidung tumpul pada kapsul luar angkasa dalam membuang panas ke luar.</p>
  <h4>Poin bahasan</h4><p>Di pusat hidung tumpul terbentuk kejut normal lokal kuat diikuti pelemahan miring ke samping. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Benda tumpul mengalami wave drag jauh lebih besar namun panas radiasi gas lebih menjauh dari permukaan dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva empiris untuk memperkirakan jarak lepas kejut (stand-off distance).</p>
  <h4>Contoh &amp; latihan</h4><p>Wahana masuk atmosfer sengaja berbentuk kapsul tumpul berjarak kejut lepas agar sebagian besar energi kinetik dibuang ke udara, bukan membakar dinding. Bandingkan dengan ujung jarum rudal.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan profil aerotermodinamika penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kaitan desain bodi supersonik.</p>
  <h4>Kesalahan umum</h4><p>Mengira ujung paling tajam selalu terbaik bagi semua kendaraan supersonik.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan intake multi-kejut miring</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keunggulan intake multi-kejut miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana dua atau tiga kejut miring lemah menghemat tekanan stagnasi secara dramatis.</p>
  <h4>Poin bahasan</h4><p>Rangkaian belokan kecil menaikkan efisiensi pemulihan tekanan mesin jet supersonik. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_0,akhir / P_0,awal = perkalian (P_0i / P_0i-1) tiap kejut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kejut miring berurutan untuk mengerem aliran dari M=3 hingga M=1,3 sebelum masuk kejut normal terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkaian tiga kejut miring lemah dari M=3 memberi pemulihan tekanan P_0 lebih dari 2× lipat dibanding satu kejut normal tunggal di M=3! Sebutkan trade-off bobot dan sudut serang tetap.</p>
  <h4>Batas Cakupan</h4><p>Optimasi desain intake variabel dibahas pada propulsi lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7D dengan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan satu kejut normal pada intake pesawat M=2,5 bekerja efisien.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Refleksi dan Interaksi Gelombang Kejut</h2></summary>
<p><strong>Catatan:</strong> Mengulas perilaku saat gelombang kejut miring menumbuk dinding padat maupun bertemu gelombang lain.</p>
  <details>
  <summary><h3>A. Refleksi kejut miring pada dinding datar (regular reflection)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Refleksi kejut miring pada dinding datar (regular reflection).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kejut kedua harus muncul untuk mengembalikan arah aliran sejajar dinding.</p>
  <h4>Poin bahasan</h4><p>Karena dinding menghalangi komponen kecepatan vertikal, kejut pantulan membelokkan aliran balik sebesar theta. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum sudut pantul beta_r tidak sama dengan sudut datang beta_1 karena M_2 kurang dari  M_1!</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung M_2 setelah kejut pertama, lalu pakai M_2 dan theta sama untuk mencari beta_r pada diagram theta-beta-M.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah melewati kejut pertama M_1=2,8 (theta=10°), M_2 turun ke ~2,28 sehingga gelombang pantulan perlu sudut lebih curam untuk mengembalikan arah 10°. Hitung perubahan tekanannya.</p>
  <h4>Batas Cakupan</h4><p>Jika M_2 turun terlalu kecil untuk membelokkan theta, terjadi refleksi Mach.</p>
  <h4>Keterkaitan</h4><p>Penting pada dinding saluran supersonik.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut pantul gelombang kejut sama persis dengan sudut datang seperti cermin cahaya.</p>
  </details>
  <details>
  <summary><h3>B. Refleksi Mach (Mach stem)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Refleksi Mach (Mach stem).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan pembentukan jembatan kejut normal pendek ketika refleksi reguler tak lagi mampu terpasang.</p>
  <h4>Poin bahasan</h4><p>Titik temu tiga kejut (triple point) mengeluarkan gelombang geser slipstream lemah di belakangnya. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Muncul saat theta lebih dari  theta_max(M_2) pada pantulan dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari konfigurasi refleksi Mach di tengah terowongan angin karena menghasilkan daerah subsonik tak seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Gelombang refleksi Mach merugikan kualitas aliran seksi uji karena menyisakan gradien tekanan dan suhu melintang. Sebutkan perbedaan visualnya dari refleksi reguler.</p>
  <h4>Batas Cakupan</h4><p>Analisis analitik triple point berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap refleksi kejut selalu tetap terpasang di semua sudut.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi dua kejut dari sisi berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Interaksi dua kejut dari sisi berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pertemuan simetris dua kejut berlawanan yang saling melintas dan membelokkan aliran.</p>
  <h4>Poin bahasan</h4><p>Pola mirip pantulan cermin simetri dengan garis tengah berfungsi sebagai dinding maya. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi simetris identik dengan refleksi reguler dinding datar untuk sudut sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip simetri saat mengevaluasi saluran simetris seperti nozzle atau intake dua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua baji 8° berhadapan di terowongan angin M=3 memicu dua kejut berpotongan simetris yang kemudian saling membelokkan kembali ke arah sejajar. Sebutkan kondisi asimetrisnya.</p>
  <h4>Batas Cakupan</h4><p>Kasus kejut tak sama kuat menghasilkan slip line bertekanan sama namun kecepatan berbeda.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian pantulan kejut.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kejut sesudah titik potong seolah keduanya saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>D. Kejut pada aliran konis (cone) sekilas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kejut pada aliran konis (cone) sekilas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik kejut 3D sumbu-simetris di sekitar kerucut dari baji 2D.</p>
  <h4>Poin bahasan</h4><p>Karena udara bisa menyebar ke segala arah keliling (efek relieving), kejut kerucut lebih lemah dan sudutnya lebih kecil dari baji! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sudut setengah sama dan M_1 sama: beta_cone kurang dari  beta_wedge dan theta_max,cone lebih dari  theta_max,wedge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kerucut dibanding baji bila ingin meminimalkan kerugian wave drag hidung.</p>
  <h4>Contoh &amp; latihan</h4><p>Di M_1=2,0, kejut pada kerucut 10° memiliki sudut lebih rapat dekat dinding dan kenaikan tekanan lebih lembut dibanding baji 10°. Jelaskan arti istilah '3D relieving effect'.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Taylor-Maccoll kerucut diselesaikan secara numerik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi hidung roket dan sensor Pitot kerucut.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel baji 2D theta-beta-M langsung untuk kerucut 3D.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip pencegahan interaksi kejut-lapisan batas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Prinsip pencegahan interaksi kejut-lapisan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari lonjakan tekanan tajam kejut dapat langsung memisahkan lapisan batas dinding terowongan.</p>
  <h4>Poin bahasan</h4><p>Separasi lokal ini memicu kejut tambahan (lambda shock) dan fluktuasi tekanan berbahaya. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kontrol lapisan batas atau pembelokan halus untuk mengurangi kekuatan lonjakan ΔP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio P_2/P_1 kejut pantulan; rasio di atas ~1,5 hingga 2,0 sudah rawan memisahkan lapisan batas laminar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sayap transonik, kejut lemah yang berdiri di atas sayap memicu separasi turbulen dan getaran buffet. Sebutkan cara menundanya.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan SBLI penuh dilakukan dengan CFD lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 09 ke Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gas riil memantulkan kejut secara ideal tanpa berinteraksi dengan dinding viskos.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan visual kejut lemah vs kuat</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perbandingan visual kejut lemah vs kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kemiringan dan aliran hilir kedua solusi sah pada diagram theta-beta-M.</p>
  <h4>Poin bahasan</h4><p>Solusi lemah memiliki beta lebih kecil dan M_2 umumnya supersonik; solusi kuat lebih tegak dan subsonik. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Di alam bebas terbuka, hampir seluruh kejut baji memilih solusi lemah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah ada pembendungan tekanan tinggi di hilir yang dapat memicu cabang kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baji 10° di M=2, solusi lemah memberi beta=39,3° (M_2=1,64) sedangkan solusi kuat memberi beta≈83,7° (M_2≈0,60). Jelaskan perbedaan kerugian P_0 keduanya.</p>
  <h4>Batas Cakupan</h4><p>Cabang kuat lebih sering dijumpai di dalam pipa terbatas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengambil angka beta terbesar dari dua akar persamaan secara acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Ekspansi Prandtl-Meyer (Cakupan Penuh Buku 11)</h2></summary>
<p><strong>Catatan:</strong> Menguasai penurunan, fungsi nu(M), perhitungan sifat, dan aplikasi kipas ekspansi isentropik supersonik.</p>
  <details>
  <summary><h3>A. Fisika kipas ekspansi di sekitar sudut cembung</h3></summary>
  <p><strong>Catatan:</strong> Membahas Fisika kipas ekspansi di sekitar sudut cembung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana aliran supersonik berbelok menjauh secara mulus melewati serangkaian gelombang Mach.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan kejut yang diskontinu, ekspansi Prandtl-Meyer bersifat kontinu dan isentropik penuh! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_02 = P_01; T_02 = T_01; s_2 = s_1; M_2 lebih dari  M_1; P_2 kurang dari  P_1; T_2 kurang dari  T_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi garis Mach awal (sudut mu_1) dan akhir (sudut mu_2 - theta) pembatas kipas ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara supersonik M_1=2,0 berbelok menjauhi sudut tajam 10° mengembang mulus melalui kipas gelombang tanpa kenaikan entropi sehingga M naik dan tekanan turun. Bandingkan dengan belokan cekung yang memicu kejut.</p>
  <h4>Batas Cakupan</h4><p>Tidak terjadi pada aliran subsonik (M kurang dari  1).</p>
  <h4>Keterkaitan</h4><p>Inti keseluruhan Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap belokan cembung menghasilkan gelombang kejut ekspansi.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan fungsi Prandtl-Meyer nu(M)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penurunan fungsi Prandtl-Meyer nu(M).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sudut belok maksimum yang dibutuhkan untuk mempercepat aliran dari M=1 menuju M.</p>
  <h4>Poin bahasan</h4><p>Integrasi persamaan diferensial dtheta = akar(M²-1)·(dV/V) menghasilkan fungsi tertutup eksplisit. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>nu(M) = akar((gamma+1)/(gamma-1)) · arctan[ akar(((gamma-1)/(gamma+1))·(M²-1)) ] - arctan[ akar(M²-1) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nu dalam derajat (atau radian konsisten) dan selalu cek batas nu(1) = 0°.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara gamma=1,4: nu(1)=0°, nu(1,5)=11,91°, nu(2,0)=26,38°, nu(3,0)=49,76°, dan batas maksimum nu(inf)=130,45°! Verifikasi satu titik memakai kalkulator.</p>
  <h4>Batas Cakupan</h4><p>Pastikan rumus arctan memberi hasil derajat/radian yang konsisten.</p>
  <h4>Keterkaitan</h4><p>Rumus terpenting Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Salah mencampur keluaran radian dan derajat pada fungsi arctan.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur hitung sifat hilir ekspansi Prandtl-Meyer</h3></summary>
  <p><strong>Catatan:</strong> Membahas Prosedur hitung sifat hilir ekspansi Prandtl-Meyer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan M_2, P_2, T_2, dan rho_2 setelah gas supersonik membelok sebesar sudut theta.</p>
  <h4>Poin bahasan</h4><p>Karena sudut belok hanya menambahkan nilai fungsi nu, perhitungannya sangat cepat dan langsung! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>nu(M_2) = nu(M_1) + theta_deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) baca nu(M_1), (2) tambah theta, (3) cari M_2 dari nu(M_2), (4) hitung P_2 dan T_2 pakai rasio isentropik P_0 tetap!</p>
  <h4>Contoh &amp; latihan</h4><p>Udara M_1=1,5 (P_1=200 kPa, T_1=250 K) membelok 14,47°. Didapat nu_2 = 11,91 + 14,47 = 26,38° sehingga M_2 = 2,0! Karena P_0 tetap, P_2 = P_1·(P_2/P_0)/(P_1/P_0). Hitung nilai P_2 dan T_2.</p>
  <h4>Batas Cakupan</h4><p>Jika ekspansi ekstrem membuat T_2 sangat rendah, udara bisa mengembun.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada analisis pelat datar dan airfoil berlian Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kejut normal untuk mencari P_2/P_1 sesudah ekspansi.</p>
  </details>
  <details>
  <summary><h3>D. Geometri sudut depan dan belakang kipas ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Geometri sudut depan dan belakang kipas ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang sudut kemiringan fisik batas kipas gelombang terhadap arah horizontal.</p>
  <h4>Poin bahasan</h4><p>Garis Mach depan miring mu_1 = arcsin(1/M_1); garis Mach belakang miring (mu_2 - theta). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut bukaan sudut kipas = mu_1 - (mu_2 - theta) = theta + mu_1 - mu_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan kedua garis pembatas dari titik sudut untuk memeriksa apakah kipas bertemu dinding lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M_1=1,5 (mu_1=41,8°) berbelok theta=14,5° ke M_2=2,0 (mu_2=30°), garis depan miring +41,8° dan garis belakang miring +15,5° dari horizontal. Cek arah masing-masing garis.</p>
  <h4>Batas Cakupan</h4><p>Berlaku tepat untuk sudut tajam ideal di udara terbuka.</p>
  <h4>Keterkaitan</h4><p>Membantu visualisasi aliran supersonik 2D.</p>
  <h4>Kesalahan umum</h4><p>Menggambar sudut belakang sebesar mu_2 tanpa menguranginya dengan sudut belok theta.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi dan batas ekspansi menuju vakum</h3></summary>
  <p><strong>Catatan:</strong> Membahas Refleksi dan batas ekspansi menuju vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan sudut belok maksimum udara hanya 130,45° dari M=1 menuju vakum penuh.</p>
  <h4>Poin bahasan</h4><p>Secara fisik gas tidak dapat mengembang tanpa batas setelah temperatur absolut mencapai nol. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>theta_max = nu(inf) - nu(M_1) = 130,45° - nu(M_1) (untuk gamma=1,4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas ini untuk menguji validitas soal ekspansi ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M_1=2,0 (nu=26,38°), sudut belok ekspansi maksimum sebelum menjadi daerah vakum adalah 104,07°! Jelaskan artinya jika dinding dibelokkan 120°.</p>
  <h4>Batas Cakupan</h4><p>Pengembunan gas terjadi jauh sebelum mencapai kondisi vakum mutlak.</p>
  <h4>Keterkaitan</h4><p>Penutup lengkap teori Prandtl-Meyer.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan theta=150° ke tabel tanpa menyadari batas 130,45°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Teori Shock-Expansion untuk Airfoil Supersonik</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan kejut miring dan ekspansi Prandtl-Meyer untuk menghitung lift dan wave drag airfoil tajam.</p>
  <details>
  <summary><h3>A. Pelat datar supersonik pada sudut serang alpha</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pelat datar supersonik pada sudut serang alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan atas (ekspansi) dan bawah (kejut miring) guna memperoleh C_L dan C_D.</p>
  <h4>Poin bahasan</h4><p>Sisi atas mengalami ekspansi PM sehingga P_atas rendah; sisi bawah mengalami kejut miring sehingga P_bawah tinggi. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_N' = (P_bawah - P_atas) · c; L' = F_N' cos(alpha); D_w' = F_N' sin(alpha).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua permukaan secara independen karena informasi tidak menjalar ke hulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M_1=2,0 dan alpha=5°, sisi atas turun tekanannya lewat PM dan sisi bawah naik lewat kejut miring sehingga timbul gaya angkat sekaligus wave drag bahkan tanpa viskositas! Hitung C_L kasar dari teori linier 4 alpha/akar(M²-1).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan lapisan batas gesek kulit (Buku 09).</p>
  <h4>Keterkaitan</h4><p>Aplikasi puncak Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya drag pada pelat supersonik tanpa gesekan adalah nol.</p>
  </details>
  <details>
  <summary><h3>B. Airfoil berlian (diamond airfoil) empat panel</h3></summary>
  <p><strong>Catatan:</strong> Membahas Airfoil berlian (diamond airfoil) empat panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi urutan kejut-ekspansi-ekspansi-kejut di sekeliling profil simetris tajam.</p>
  <h4>Poin bahasan</h4><p>Panel depan bawah/atas mengarah menekan (kejut), lalu di titik puncak tebal berbelok menjauh (ekspansi PM). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat empat daerah tekanan seragam P_1, P_2, P_3, P_4 di sekeliling airfoil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tekanan masing-masing panel lalu proyeksikan gaya ke arah lift dan drag.</p>
  <h4>Contoh &amp; latihan</h4><p>Airfoil berlian simetris pada sudut serang 0° menghasilkan nol lift tetapi tetap memiliki wave drag positif akibat tekanan panel depan lebih tinggi dari belakang! Jelaskan perbedaannya dengan profil subsonik.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak bila seluruh kejut terpasang di ujung depan.</p>
  <h4>Keterkaitan</h4><p>Sintesis komprehensif seluruh teori 2D buku ini.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa aliran di panel belakang masih berbelok dua kali sudut setengah baji.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan dengan teori linier Ackeret</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perbandingan dengan teori linier Ackeret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus pendekatan cepat sudut kecil untuk memeriksa kewajaran hasil eksak shock-expansion.</p>
  <h4>Poin bahasan</h4><p>Untuk sudut tipis dan M sedang, rumus Ackeret sangat ringkas dan akurat. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_L ≈ 4 alpha / akar(M² - 1); C_D,w ≈ 4 alpha² / akar(M² - 1) (alpha dalam radian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Ackeret sebagai sanity check cepat terhadap tabel eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M=2,0 dan alpha=5° (0,0873 rad), rumus Ackeret memberi C_L ≈ 0,202 dan C_D,w ≈ 0,0176! Bandingkan jika M dinaikkan menjadi 3,0.</p>
  <h4>Batas Cakupan</h4><p>Galat membesar pada sudut serang besar atau mendekati M=1.</p>
  <h4>Keterkaitan</h4><p>Sangat membantu verifikasi cepat hasil hitungan.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan alpha dalam satuan derajat ke dalam rumus Ackeret.</p>
  </details>
  <details>
  <summary><h3>D. Konsep wave drag dan penekanan tebal airfoil</h3></summary>
  <p><strong>Catatan:</strong> Membahas Konsep wave drag dan penekanan tebal airfoil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa sayap pesawat supersonik selalu dibuat sangat tipis dan tajam.</p>
  <h4>Poin bahasan</h4><p>Wave drag sebanding kuadrat ketebalan relatif (t/c)² pada kecepatan supersonik! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D,w,ketebalan ≈ K · (t/c)² / akar(M² - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan rasio tebal-terhadap-kord t/c (umumnya 3% hingga 5% pada pesawat tempur) dibanding subsonik (12%-15%).</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas tebal relatif airfoil berlian dari 10% menjadi 5% memangkas wave drag ketebalannya sebesar 4 kali lipat (75%)! Sebutkan tantangan struktural sayap yang terlalu tipis.</p>
  <h4>Batas Cakupan</h4><p>Menambah ketebalan sayap subsonik justru tidak memicu wave drag di bawah M_crit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori dengan desain rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan ujung hidung bulat tebal untuk penerbangan supersonik efisien.</p>
  </details>
  <details>
  <summary><h3>E. Pola aliran ekor dan interaksi trailing edge</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pola aliran ekor dan interaksi trailing edge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana aliran atas dan bawah disatukan kembali lewat dua gelombang akhir.</p>
  <h4>Poin bahasan</h4><p>Di belakang ekor, aliran wajib sejajar pada satu tekanan bersama melalui kejut atau ekspansi akhir. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat garis slipstream belakang: P_atas,akhir = P_bawah,akhir dan sudut arah sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek secara singkat keseimbangan akhir agar pemahaman siklus aliran lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sudut datang kecil, garis slipstream hampir mendatar di belakang ekor sementara perbedaan entropi meninggalkan jejak tipis. Sebutkan dampaknya pada kecepatan lapisan tipis tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh ketebalan ekor tumpul (base drag) berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran atas dan bawah tidak pernah bertemu lagi dalam keseimbangan tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Nosel Roket dan Terowongan Angin</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh teori aliran kompresibel pada dua sistem rekayasa utama berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Persamaan dorong dan impuls spesifik roket I_sp</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan dorong dan impuls spesifik roket I_sp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung performa dorong dan efisiensi pemakaian propelan pada nosel roket.</p>
  <h4>Poin bahasan</h4><p>Impuls spesifik menyatakan efisiensi bahan bakar sebagai rasio dorong terhadap laju berat propelan. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F = m_dot · V_e + (P_e - P_a) · A_e; I_sp = F / (m_dot · g_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perbedaan dorong di permukaan laut (P_a = 101,3 kPa) versus luar angkasa (P_a = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin roket dengan F=100 kN dan m_dot=34 kg/s memiliki I_sp ≈ 100000/(34×9,81) ≈ 300 detik. Hitung peningkatan dorong saat berada di vakum bila P_e=50 kPa dan A_e=0,5 m².</p>
  <h4>Batas Cakupan</h4><p>Kimia pembakaran propelan dibahas pada teknik dirgantara lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Bab 5C dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan I_sp detik dengan durasi waktu terbakar roket.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh T_0 dan massa molekul gas buang</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh T_0 dan massa molekul gas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa roket LH2/LOX berkinerja jauh lebih tinggi dari propelan padat.</p>
  <h4>Poin bahasan</h4><p>Kecepatan keluar nosel sebanding akar(T_0 / M_molar) sehingga gas ringan panas unggul! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>V_e ∝ akar(T_0 · R) = akar(T_0 · R_u / M_molar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua parameter (T_0 tinggi dan gas ringan) saat membandingkan bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Uap air ringan dari pembakaran hidrogen-oksigen menghasilkan V_e sekitar 4,5 km/s (I_sp ~450 s), jauh melampaui gas berat propelan padat (~250 s). Jelaskan trade-off tangki kriogenik hidrogen.</p>
  <h4>Batas Cakupan</h4><p>Batas ketahanan termal dinding ruang bakar tetap harus didinginkan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2E ke propulsi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tekanan ruang bakar saja sudah cukup melipatgandakan V_e tanpa batas.</p>
  </details>
  <details>
  <summary><h3>C. Desain nosel terowongan angin supersonik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Desain nosel terowongan angin supersonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rasio luas A_e/A* dan ukuran tangki penyimpan untuk waktu uji tertentu.</p>
  <h4>Poin bahasan</h4><p>Terowongan blowdown bekerja singkat (detik hingga menit) memakai udara kering bertekanan tinggi. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>V_tank · Δrho = m_dot · t_run.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan udara dikeringkan terlebih dahulu agar uap air tidak mengembun membentuk es saat suhu statis turun drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji M=2,0 dari T_0=300 K, temperatur statis di seksi uji turun menjadi 166,7 K (-106 °C!). Tanpa pengeringan, kelembapan langsung membeku menjadi kabut es. Hitung m_dot untuk A*=5 cm², P_0=500 kPa.</p>
  <h4>Batas Cakupan</h4><p>Kontur dinding melengkung dihitung memakai metode karakteristik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4, 6, dan 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan pengering udara (air dryer) pada desain terowongan supersonik.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan diffuser dan pemulihan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemilihan diffuser dan pemulihan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi daya kompresor penggerak memakai diffuser geometri menyempit-melebar.</p>
  <h4>Poin bahasan</h4><p>Tujuan diffuser adalah memperlambat M_test secara efisien menjadi subsonik sebelum masuk atmosfer. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pemulihan tekanan = P_0,keluar / P_0,masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sistem tanpa diffuser (kejut di M_test) vs diffuser tenggorokan kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada terowongan tertutup terus-menerus, penurunan efisiensi diffuser sebesar 10% langsung menambah tagihan listrik kompresor secara besar-besaran. Sebutkan peran pengunci start-up.</p>
  <h4>Batas Cakupan</h4><p>Optimasi lapisan batas sudut diffuser dibahas pada riset CFD.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8C dan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Membuat ruang buang langsung membuka ke udara luar tanpa pemulihan tekanan.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran optik Schlieren dan shadowgraph</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengukuran optik Schlieren dan shadowgraph.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati gelombang kejut dan kipas ekspansi transparan secara visual melalui perubahan indeks bias.</p>
  <h4>Poin bahasan</h4><p>Perubahan densitas gas membelokkan sinar cahaya sehingga kejut tampak jelas sebagai garis terang-gelap. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Shadowgraph peka pada turunan kedua d²rho/dx²; Schlieren peka pada turunan pertama drho/dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kamera berkecepatan tinggi dengan pencahayaan collimated saat menangkap kejut bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Foto Schlieren pada uji baji di M=2,0 memungkinkan pengukuran langsung sudut beta dengan busur derajat untuk memvalidasi diagram theta-beta-M! Sebutkan kelebihan metode optik dibanding probe fisik.</p>
  <h4>Batas Cakupan</h4><p>Hanya bersifat kualitatif/geometris kecuali dikalibrasi khusus (BOS).</p>
  <h4>Keterkaitan</h4><p>Penutup eksperimen Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaruh probe logam besar tepat di depan model sehingga mengganggu pola kejut aslinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aliran Kompresibel Viskos dan Pemanasan Aerodinamik</h2></summary>
<p><strong>Catatan:</strong> Memberi pengenalan ringkas bagaimana gesekan lapisan batas memanaskan permukaan benda berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Temperatur adiabatik dinding T_aw dan faktor pemulihan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Temperatur adiabatik dinding T_aw dan faktor pemulihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu permukaan terisolasi saat fluida cepat direm oleh gesekan dalam lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Gas tidak mencapai penuh T_0 di dinding karena sebagian panas berdifusi keluar lapisan batas (Prandtl kurang dari  1). (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>T_aw = T_e · [ 1 + r · ((gamma - 1)/2) · M_e² ]; udara laminar r ≈ Pr^(1/2) ≈ 0,85, turbulen r ≈ Pr^(1/3) ≈ 0,89.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan T_aw (bukan T_e) sebagai temperatur penggerak perpindahan panas pada penerbangan supersonik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M=2,0 udara luar T_e=220 K dan turbulen (r=0,89), suhu permukaan adiabatik mencapai T_aw = 220·(1 + 0,89×0,2×4) ≈ 376,6 K (103 °C!). Hitung pada M=3,0.</p>
  <h4>Batas Cakupan</h4><p>Pada M lebih dari  5 efek udara nyata dan radiasi permukaan ikut mendominasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 09 dengan Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu kulit pesawat sama dengan suhu udara statis di luar.</p>
  </details>
  <details>
  <summary><h3>B. Efek kompresibilitas pada koefisien gesek pelat datar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Efek kompresibilitas pada koefisien gesek pelat datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa kenaikan suhu dekat dinding menurunkan densitas lokal dan sedikit menurunkan C_f.</p>
  <h4>Poin bahasan</h4><p>Pada Mach tinggi, evaluasi sifat fluida di temperatur referensi Eckert T* memperbaiki akurasi prediksi gesekan. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>C_f,komp / C_f,inkomp berkurang seiring naiknya M (turun sekitar 25% di M=3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel referensi atau rumus koreksi bila menghitung gesekan kulit wahana supersonik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat datar di M=3 tidak memiliki gesekan kulit sebesar perhitungan udara dingin tak termampatkan karena udara panas dekat dinding menjadi lebih encer. Jelaskan pengaruhnya pada daya dorong.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lengkap perpindahan kalor dinding dingin dibahas pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi korelasi Bab 7E Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Memakai densitas aliran bebas dingin untuk memperkirakan tau_w di penerbangan M=3.</p>
  </details>
  <details>
  <summary><h3>C. Konsep barrier panas (thermal barrier) pada bodi logam</h3></summary>
  <p><strong>Catatan:</strong> Membahas Konsep barrier panas (thermal barrier) pada bodi logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas bahan aluminium konvensional di sekitar Mach 2 hingga 2,2.</p>
  <h4>Poin bahasan</h4><p>Di atas M=2,2, temperatur pemulihan melebihi titik aman kekuatan struktural paduan aluminium. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M=2,2 -lebih dari  T_aw ~ 150 °C (batas nyaman Al); M=3,2 -lebih dari  titanium/baja tahan karat (SR-71).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pilihan material kulit dan pendinginan lokal sebelum merancang kendaraan supersonik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesawat penumpang Concorde dibatasi jelajah di M=2,02 agar suhu hidung (~127 °C) tetap aman bagi paduan aluminium khusus. Jelaskan pemakaian cat putih atau sistem pendingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain perisai panas ablatif ruang angkasa.</p>
  <h4>Keterkaitan</h4><p>Menjaga konteks teknik mesin material.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kekuatan tarik bahan pada suhu ruang 25 °C.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh lapisan batas pada penebalan efektif nosel</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh lapisan batas pada penebalan efektif nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhatikan pengurangan kecil luas bersih tenggorokan akibat pertumbuhan displacement thickness delta_star.</p>
  <h4>Poin bahasan</h4><p>Koefisien debit C_d nosel sedikit di bawah 1,0 terutama disebabkan penyempitan efektif oleh lapisan batas. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>A_eff = A_geom - P · delta_star.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan faktor C_d = 0,97 hingga 0,99 saat memprediksi debit nyata nosel kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nosel mikro berdiameter 2 mm, ketebalan delta_star 0,05 mm sudah memangkas hampir 10% luas bersih! Jelaskan mengapa efek ini jauh lebih kecil pada nosel roket raksasa.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kekasaran dinding ekstrem.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 2B Buku 09 ke Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira C_d nosel selalu tepat 1,000.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan model analitik dan peran CFD kompresibel</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keterbatasan model analitik dan peran CFD kompresibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan kondisi ketika penyelesaian numerik Euler/Navier-Stokes kompresibel wajib digunakan.</p>
  <h4>Poin bahasan</h4><p>Interaksi kompleks kejut-viskos, 3D penuh, dan aliran tak tunak diselesaikan dengan skema tangkap-kejut CFD. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Tetap gunakan hitungan isentropik, kejut normal, dan PM sebagai tolok ukur verifikasi wajib simulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek konservasi massa m_dot dan lokasi kejut saat memeriksa hasil simulasi CFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi baji 2D pada CFD wajib menghasilkan sudut kejut beta dan rasio P_2/P_1 yang cocok di bawah 1% terhadap diagram theta-beta-M analitik. Sebutkan dua tantangan mesh di sekitar kejut.</p>
  <h4>Batas Cakupan</h4><p>Metode Riemann solver numerik dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek fisika sebelum studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai output CFD supersonik tanpa verifikasi analitik.</p>
  </details>
  <details>
  <summary><h3>F. Strategi optimasi sudut serang sayap supersonik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Strategi optimasi sudut serang sayap supersonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan sudut serang terbaik untuk memaksimalkan rasio angkat-terhadap-hambat L/D.</p>
  <h4>Poin bahasan</h4><p>Rasio L/D maksimum tercapai saat drag gesek kulit tepat sama dengan wave drag akibat lift! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Dari teori linier: C_D,w = C_D,0 + k·C_L²; optimum saat C_D,0 = k·C_L².</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung alpha optimum dari kurva gabungan gesek dan wave drag.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesawat supersonik umumnya memiliki L/D puncak jauh lebih kecil (~4 hingga 7) dibanding pesawat subsonik (~15 hingga 20) akibat tambahan wave drag. Sebutkan implikasinya pada kebutuhan dorong mesin.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai pendekatan 2D linier.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan drag gesekan kulit saat mencari sudut serang optimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Metode Penyelesaian Soal Kompresibel</h2></summary>
<p><strong>Catatan:</strong> Menyediakan panduan memilih tabel/persamaan yang benar tanpa tertukar asumsi di setiap langkah.</p>
  <details>
  <summary><h3>A. Diagram alur pilihan tabel (Isentropik, Kejut, Fanno, Rayleigh)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Diagram alur pilihan tabel (Isentropik, Kejut, Fanno, Rayleigh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan masalah berdasarkan ada tidaknya perubahan luas, gesekan, kalor, dan loncatan kejut.</p>
  <h4>Poin bahasan</h4><p>Pilih jalur yang tepat berdasarkan asumsi dominan di setiap segmen saluran. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Luas berubah adiabatik -lebih dari  Isentropik; Kejut -lebih dari  Normal/Oblique; Gesek A tetap -lebih dari  Fanno; Kalor A tetap -lebih dari  Rayleigh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar diagram kotak blok saluran dan beri label jenis proses pada tiap batas sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah nosel C-D diikuti pipa panjang panas dipetakan menjadi tiga segmen berurutan: Isentropik -lebih dari  Kejut (bila ada) -lebih dari  Fanno/Rayleigh. Sebutkan kuantitas yang kekal di tiap batas.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penggabungan proses 1D standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi checklist praktis Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan satu tabel tunggal untuk seluruh panjang sistem majemuk.</p>
  </details>
  <details>
  <summary><h3>B. Daftar cek tiga kesalahan paling sering terjadi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Daftar cek tiga kesalahan paling sering terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan satuan suhu, tekanan gage, dan salah pilih komponen kecepatan.</p>
  <h4>Poin bahasan</h4><p>Tiga jebakan klasik: memakai °C, memakai P_gage, dan memakai V penuh di dalam kejut miring. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Cek: T dalam K; P absolut; sin(beta) untuk M_n1; (beta-theta) untuk M_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan 60 detik terhadap ketiga item tersebut sebelum melaporkan angka akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan memakai 20 °C alih-alih 293,15 K langsung merusak seluruh perhitungan rasio tekanan hingga puluhan kali lipat. Daftar dua jebakan umum lain di tabel Fanno.</p>
  <h4>Batas Cakupan</h4><p>Menghindari galat aritmetika berulang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Terburu-buru memasukkan angka dari soal ke rumus tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi kewajaran fisis hasil (sanity check)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Verifikasi kewajaran fisis hasil (sanity check).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah arah perubahan M, P, T, dan P_0 masuk akal secara termodinamika.</p>
  <h4>Poin bahasan</h4><p>Setiap gelombang kejut wajib menaikkan P, T, s dan menurunkan M serta P_0; ekspansi PM wajib sebaliknya! (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Cek cepat: s_2 ≥ s_1  ⇔  P_02 ≤ P_01 (pada aliran adiabatik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan dan ulangi perhitungan bila hasil menunjukkan P_0 bertambah melintasi kejut atau ekspansi menaikkan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil perhitungan kejut miring memberi P_2/P_1 = 0,8 (kurang dari  1), dapat dipastikan terjadi kesalahan input sudut atau M_n1. Sebutkan cek kewajaran untuk ekspansi PM.</p>
  <h4>Batas Cakupan</h4><p>Valid untuk gas sempurna biasa.</p>
  <h4>Keterkaitan</h4><p>Menumbuhkan intuisi rekayasa yang kuat.</p>
  <h4>Kesalahan umum</h4><p>Menerima bulat-bulat angka dari kalkulator tanpa memeriksa tanda fisisnya.</p>
  </details>
  <details>
  <summary><h3>D. Interpolasi tabel vs skrip numerik Python</h3></summary>
  <p><strong>Catatan:</strong> Membahas Interpolasi tabel vs skrip numerik Python.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan fungsi Python singkat (scipy.optimize) untuk memecahkan persamaan implisit A/A*, theta-beta-M, dan nu(M).</p>
  <h4>Poin bahasan</h4><p>Menghilangkan galat interpolasi kasar pada rentang sensitif dekat M=1. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan brentq() untuk mencari akar M dari persamaan tertutup tanpa turunan rumit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji kode dengan satu titik referensi buku teks (misal M=2,0, P/P_0=0,1278, A/A*=1,6875) sebelum dipakai untuk kasus desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Skrip 20 baris Python langsung menyelesaikan seluruh tabel isentropik dan kejut untuk gamma berapa pun (misal helium 1,67 atau gas buang 1,25). Sebutkan dua kelebihannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemahaman fisika di balik persamaan.</p>
  <h4>Keterkaitan</h4><p>Membekali pembaca modern untuk perhitungan cepat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kode hasil unduhan tanpa menguji titik validasi standar.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman hubungan antar-parameter di M=1</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rangkuman hubungan antar-parameter di M=1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan seluruh angka kritis gas udara gamma=1,4 sebagai rujukan cepat di satu tempat.</p>
  <h4>Poin bahasan</h4><p>Angka jangkar mempercepat verifikasi lisan dan perhitungan awal di lapangan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>T*/T_0 = 0,8333; P*/P_0 = 0,5283; rho*/rho_0 = 0,6339; a* = 0,9129·a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka ini untuk mengecek cepat apakah rasio tekanan memenuhi batas choked.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan P_0=200 kPa dan atmosfer 101,3 kPa (rasio 0,5065 kurang dari  0,5283), kita langsung tahu seketika tanpa kalkulator bahwa nosel konvergen sedang choked. Ulangi untuk P_0=180 kPa.</p>
  <h4>Batas Cakupan</h4><p>Khusus udara gamma=1,4.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung menuju Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghafal angka 0,5283 lalu memakainya untuk gas argon gamma=1,67.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Nosel Supersonik M=2,0</h2></summary>
<p><strong>Catatan:</strong> Merangkai desain nosel de Laval, pemeriksaan kondisi off-design kejut, dan evaluasi gaya dorong akhir.</p>
  <details>
  <summary><h3>A. Spesifikasi tangki, fluida, dan target keluaran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Spesifikasi tangki, fluida, dan target keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter awal nosel penguji udara kering pada M_design = 2,0.</p>
  <h4>Poin bahasan</h4><p>P_0 = 800 kPa absolut, T_0 = 300 K, udara (gamma=1,4, R=287), luas tenggorokan A* = 4 cm² (4×10^-4 m²). (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Target: hitung A_e, P_e, T_e, V_e, m_dot, dorong ideal, dan posisi kejut saat off-design.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi seluruh nilai ke satuan SI dasar sebelum memulai kalkulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P_0=800 kPa dan T_0=300 K, tekanan lingkungan standar atmosfer 101,3 kPa memberikan rasio P_a/P_0 = 0,1266 (sangat dekat dengan P_e/P_0 desain M=2!). Verifikasi angka P_a/P_0.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan udara kering bebas kondensasi.</p>
  <h4>Keterkaitan</h4><p>Memulai Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah cm² ke m² (1 cm² = 10^-4 m²).</p>
  </details>
  <details>
  <summary><h3>B. Dimensi tenggorokan, laju massa, dan kondisi exit desain</h3></summary>
  <p><strong>Catatan:</strong> Membahas Dimensi tenggorokan, laju massa, dan kondisi exit desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas keluar A_e dan seluruh sifat udara tepat di ujung nosel pada M=2,0.</p>
  <h4>Poin bahasan</h4><p>Untuk M=2,0: A_e/A* = 1,6875, P_e/P_0 = 0,1278, T_e/T_0 = 0,5556. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>A_e = 6,75 cm²; P_e = 102,2 kPa; T_e = 166,7 K; a_e = 258,8 m/s; V_e = 517,6 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung m_dot_max = 0,04042 × 4e-4 × 8e5 / akar(300) ≈ 0,747 kg/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena P_e=102,2 kPa hampir persis sama dengan atmosfer 101,3 kPa, nosel bekerja sangat dekat dengan kondisi desain sempurna! Hitung gaya dorong total F_thrust.</p>
  <h4>Batas Cakupan</h4><p>Abaikan dulu rugi lapisan batas sebelum Bab 20E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4, Bab 5C, dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan suara T_0 (347 m/s) saat menghitung V_e.</p>
  </details>
  <details>
  <summary><h3>C. Analisis kondisi off-design (kejut di exit)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Analisis kondisi off-design (kejut di exit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tekanan balik maksimum P_2 saat sebuah kejut normal tepat duduk di ujung keluar nosel.</p>
  <h4>Poin bahasan</h4><p>Pada M_1=2,0 di exit, rasio P_2/P_1 = 4,500 sehingga P_2 = 4,5 × 102,2 ≈ 460 kPa! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_02/P_01 = 0,7209; M_exit sesudah kejut = 0,5774.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan ketiga ambang: subsonik batas atas ~745 kPa, kejut exit 460 kPa, dan desain ideal 102 kPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan balik dinaikkan menjadi 550 kPa (antara 460 dan 745 kPa), gelombang kejut normal masuk ke dalam bagian divergen. Sebutkan efeknya terhadap gaya dorong.</p>
  <h4>Batas Cakupan</h4><p>Asumsi aliran tetap adiabatik tanpa separasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6A, Bab 7C, dan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan P_b kecil di atas 102 kPa langsung membuat seluruh nosel menjadi subsonik.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan profil suhu dinding dan risiko embun</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemeriksaan profil suhu dinding dan risiko embun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi suhu statis rendah di seksi uji serta temperatur adiabatik dinding turbulen.</p>
  <h4>Poin bahasan</h4><p>T_e statis turun ke 166,7 K (-106,5 °C), sementara T_aw dinding turbulen (r=0,89) sekitar 285 K (+12 °C). (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan titik embun udara masuk tangki jauh di bawah 166 K (pengeringan ekstrem!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang pengering desikan di hulu kompresor dan filter debu sebelum masuk ruang stagnasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski udara bergerak di tengah seksi uji sangat dingin (-106 °C), dinding logam nosel tetap mendekati suhu ruang berkat faktor pemulihan energi gesek! Hitung T_aw bila M=3,0.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perpindahan kalor sesaat pada awal start-up.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 18A dan Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka udara keluar nosel pada suhu ruang normal 25 °C.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi efisiensi nyata dan rangkuman akhir</h3></summary>
  <p><strong>Catatan:</strong> Membahas Verifikasi efisiensi nyata dan rangkuman akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan koreksi efisiensi nosel eta=0,96 dan menyusun tabel laporan akhir desain.</p>
  <h4>Poin bahasan</h4><p>Dengan eta_n=0,96, V_e aktual ≈ akar(0,96)×517,6 ≈ 507 m/s dan gaya dorong aktual sedikit menurun ~2%. (Anderson, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_d ≈ 0,98 memberi laju massa aktual ~0,732 kg/s dan F_act ≈ 372 N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan seluruh asumsi, kurva A(x), dan tiga tekanan ambang sebagai acuan pembuatan kontur CNC dan pengujian Schlieren.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan nosel bertransisi halus dengan sudut setengah 7° memberikan kompromi terbaik antara panjang kompak dan kehilangan gesekan rendah. Jelaskan satu rekomendasi uji validasi awal.</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD penuh kontur melengkung dilanjutkan di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan rangkaian Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka teoretis tanpa catatan faktor rugi gesekan dan kebutuhan udara kering.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah telah diverifikasi keberadaannya dan dirujuk langsung pada subbab terkait.</p>
<ul>
  <li>Anderson, J. D. (2021). kurang dari emlebih dari Modern Compressible Flow: With Historical Perspectivekurang dari /emlebih dari  (4th ed.). McGraw-Hill. ISBN 978-1-260-47144-1.</li>
  <li>Schlichting, H., &amp; Gersten, K. (2017). kurang dari emlebih dari Boundary-Layer Theorykurang dari /emlebih dari  (9th ed.). Springer. ISBN 978-3-662-52917-1.</li>
  <li>White, F. M., &amp; Xue, H. (2021). kurang dari emlebih dari Fluid Mechanicskurang dari /emlebih dari  (9th ed.). McGraw-Hill Education. ISBN 978-1-260-25831-8.</li>
</ul>
</details>
