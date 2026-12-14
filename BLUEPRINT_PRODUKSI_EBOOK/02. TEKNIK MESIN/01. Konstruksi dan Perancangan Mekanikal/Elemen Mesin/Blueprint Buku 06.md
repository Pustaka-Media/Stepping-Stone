<h1>Bantalan Luncur: Pelumasan Hidrodinamik dan Desain Bantalan</h1>
<h2>Daftar Bab Buku 06</h2>
<p><strong>Batas Cakupan:</strong> Seleksi dan desain bantalan luncur: klasifikasi bantalan jurnal dan tumpu aksial, viskositas fluida dan standar ISO VG/SAE, persamaan Petroff, persamaan Reynolds dan baji minyak, bilangan Sommerfeld, kurva dan interpolasi Raimondi–Boyd, keseimbangan termal swasirkulasi, bantalan berumpan tekanan dan alur oli, suaian ISO 286-2 dan ekspansi termal, material bantalan (Babbitt, perunggu, aluminium, tri-metal), pelumasan batas kriteria PV, bantalan tumpu pelat miring dan tilting-pad, pengantar hidrostatik, ketidaksejajaran dan kekasaran permukaan, serta dinamika oil whirl, kavitasi, dan diagnosis kegagalan. Analisis bantalan gelinding bola dan rol dibahas di Buku 07.</p>
<details>
<summary><h2>Bab 1: Klasifikasi Bantalan Luncur dan Rezim Pelumasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan jenis bantalan luncur radial serta aksial dan membedakan lima rezim pelumasan pada kurva Stribeck. Pembahasan dibatasi pada konsep pengelompokan dan identifikasi rezim kerja sebelum hitungan viskositas dan tebal film pada bab berikutnya.</p>
<details>
<summary><h3>A. Bantalan Jurnal Penuh, Parsial, dan Bantalan Selongsong</h3></summary>
<p><strong>Catatan:</strong> Cek klasifikasi geometri busur kontak bantalan jurnal radial serta fungsi bantalan selongsong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan bantalan jurnal penuh (360°), bantalan parsial (busur 60°–180°), dan bantalan selongsong (bushing) beserta kriteria pemilihannya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) sudut busur dukung θ pada bantalan penuh vs. parsial; (2) konstruksi satu bagian (solid bushing) dan belah dua (split shell); (3) beban radial W serta arah garis kerja beban; (4) perbandingan gesekan awal dan kemudahan perakitan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bantalan penuh: θ = 360°; bantalan parsial: θ kurang dari 360° (umumnya 120° atau 180°); d = diameter jurnal (mm); L = panjang aksial bantalan (mm); W = beban radial total (N). Sumber: ISO 4378-1 (2017) Pasal 3.1; Budynas & Nisbett (2020) Bab 12 §12-13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi arah beban radial W (konstan atau berputar). 2) Jika arah beban selalu ke bawah tanpa beban balik, pertimbangkan bantalan parsial θ = 120°–180° untuk menekan gesekan parasit. 3) Jika arah beban berbalik atau poros perlu dibongkar tanpa melepas kopling ujung, pilih bantalan penuh belah dua (split bearing). 4) Hitung luas proyeksi A_p = L × d dan tekanan rata-rata P = W / (L × d).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan selongsong berdiameter d = 60 mm dan panjang L = 45 mm menumpu beban radial konstan W = 5.400 N. Luas proyeksi A_p = 45 × 60 = 2.700 mm², hingga P = 5.400 / 2.700 = 2,00 MPa. Karena arah beban tetap ke bawah, bantalan parsial 180° menurunkan rugi gesek di zona tak terbebani. Latihan: Hitung P jika L diperpendek menjadi 36 mm pada W = 4.320 N.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: klasifikasi geometri radial dan tekanan proyeksi nominal P; analisis film hidrodinamik diulas di Bab 4–6 dan bantalan aksial pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan untuk Subbab 1.B soal bantalan tumpu aksial dan Bab 5 soal rasio L/D.</p>
<h4>Kesalahan umum</h4>
<p>Memasang bantalan parsial 120° pada poros berbeban dinamis yang arahnya berputar 360°, hingga jurnal kehilangan tumpuan pada setengah siklus putaran.</p>
</details>
<details>
<summary><h3>B. Bantalan Tumpu Aksial, Bantalan Flens, dan Gabungan Radial-Aksial</h3></summary>
<p><strong>Catatan:</strong> Cek geometri bantalan luncur yang menahan gaya aksial sejajar sumbu poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan bantalan tumpu datar (flat thrust), cincin flens terpadu, dan bantalan tumpu pelat miring serta menghitung luas dukung cincin anulus.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) bantalan kerah (collar thrust) dan bantalan ujung (step bearing); (2) peran flens pada selongsong radial untuk beban aksial ringan; (3) perbedaan mekanisme baji minyak pada pelat miring; (4) parameter jari-jari dalam r_i dan luar r_o.</p>
<h4>Definisi &amp; notasi</h4>
<p>r_i = jari-jari dalam bidang tumpu (mm); r_o = jari-jari luar bidang tumpu (mm); F_a = gaya aksial (N); A_t = π(r_o² − r_i²) = luas bidang tumpu anulus (mm²); p_a = F_a / A_t (MPa). Sumber: Mott dkk. (2018) Bab 16 §16-2; Juvinall & Marshek (2020) Bab 13 §13.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan besar gaya aksial F_a dan arahnya (satu arah atau bolak-balik). 2) Pilih konfigurasi: flens terpadu jika F_a ≤ 15% W, atau bantalan tumpu terpisah jika F_a dominan. 3) Hitung A_t = π(r_o² − r_i²) dan periksa tekanan tumpu rata-rata p_a = F_a / A_t. 4) Pastikan ada saluran radial agar pelumas mengalir keluar oleh gaya sentrifugal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan tumpu cincin punya r_i = 25 mm dan r_o = 45 mm dengan gaya aksial F_a = 6.600 N. Luas A_t = π(45² − 25²) = π(2.025 − 625) = 1.400π ≈ 4.398,2 mm². Tekanan tumpu rata-rata p_a = 6.600 / 4.398,2 = 1,50 MPa. Latihan: Tentukan r_o minimum jika r_i = 30 mm, F_a = 8.000 N, dan p_a,izin = 1,6 MPa.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: identifikasi konfigurasi dan tekanan aksial rata-rata; desain bantalan pelat miring dan tilting-pad diuraikan pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A (beban radial) dan menuju Subbab 1.C soal lima rezim pelumasan.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan alur oli radial di permukaan cincin tumpu datar hingga oli terhalang keluar dan pelumasan terjebak dalam rezim batas.</p>
</details>
<details>
<summary><h3>C. Lima Rezim Pelumasan: Hidrodinamik, Hidrostatik, EHD, Campuran, dan Batas</h3></summary>
<p><strong>Catatan:</strong> Memaparkan lima mekanisme pemisahan permukaan yang mungkin terjadi pada kontak luncur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi rezim pelumasan atas dasar perbandingan tebal film minimum h_0 atas kekasaran permukaan gabungan σ_q.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) pelumasan hidrodinamik (film tebal); (2) pelumasan hidrostatik (pompa luar); (3) elastohidrodinamik/EHD (deformasi elastis); (4) pelumasan campuran (mixed); (5) pelumasan batas (boundary) dan aditif anti-aus.</p>
<h4>Definisi &amp; notasi</h4>
<p>λ = h_0 / σ_q (rasio film spesifik); σ_q = √(R_q1² + R_q2²) = kekasaran akar kuadrat rata-rata gabungan (µm); h_0 = tebal film minimum (µm). Sumber: Hamrock dkk. (2004) Bab 1 §1.3; Stachowiak & Batchelor (2014) Bab 1 §1.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ukur atau tentukan kekasaran R_q1 poros dan R_q2 bantalan. 2) Hitung σ_q = √(R_q1² + R_q2²). 3) Hitung rasio λ = h_0 / σ_q. 4) Klasifikasikan rezim: λ lebih dari 3,0–5,0 adalah film penuh (hidrodinamik/EHD), 1,0 ≤ λ ≤ 3,0 adalah campuran, dan λ kurang dari 1,0 adalah pelumasan batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros baja punya R_q1 = 0,40 µm dan bantalan perunggu R_q2 = 0,80 µm. Kekasaran gabungan σ_q = √(0,40² + 0,80²) = √0,80 = 0,894 µm. Jika tebal film h_0 = 4,5 µm, maka λ = 4,5 / 0,894 = 5,03 (lebih dari 3,0), hingga bantalan bekerja pada rezim hidrodinamik penuh. Latihan: Tentukan rezim jika h_0 turun menjadi 1,5 µm.</p>
<h4>Batas Cakupan</h4>
<p>Membahas klasifikasi rezim secara kualitatif dan parameter λ; hitungan h_0 dari bilangan Sommerfeld dilakukan pada Bab 6 dan evaluasi kekasaran rinci pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Subbab 1.B ke Subbab 1.D (kurva Stribeck dan bilangan Hersey).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap bantalan hidrodinamik selalu bebas keausan saat start-up dan shut-down, padahal pada putaran nol hingga rendah terjadi rezim batas.</p>
</details>
<details>
<summary><h3>D. Kurva Stribeck, Parameter Hersey, dan Pelumasan Stabil</h3></summary>
<p><strong>Catatan:</strong> Mengulas transisi koefisien gesek f atas parameter pelumasan μN/P pada kurva Stribeck.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca kurva Stribeck untuk tentukan titik gesekan minimum dan menilai kestabilan operasi bantalan luncur.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi parameter Hersey μN/P; (2) tiga zona kurva Stribeck (batas, campuran, hidrodinamik); (3) mekanisme umpan-balik suhu pada sisi kanan vs. sisi kiri titik minimum; (4) margin kestabilan operasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>H = μN / P (tak berdimensi bila satuan konsisten); μ = viskositas dinamik (Pa·s); N = putaran poros (rps); P = tekanan proyeksi (Pa); f = koefisien gesek. Sumber: Budynas & Nisbett (2020) Bab 12 §12-4; Norton (2020) Bab 11 §11.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Konversi putaran n (rpm) ke N = n / 60 (rps) dan P ke Pa. 2) Hitung H = μN / P. 3) Pastikan titik desain berada cukup jauh di sebelah kanan minimum kurva Stribeck (zona hidrodinamik stabil). 4) Uji gangguan: jika T naik → μ turun → H turun → pada sisi kanan f ikut turun hingga panas berkurang dan sistem kembali stabil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan bekerja dengan μ = 0,024 Pa·s, n = 1.500 rpm (N = 25 rps), dan P = 1,50 MPa = 1,50 × 10⁶ Pa. Nilai H = (0,024 × 25) / (1,50 × 10⁶) = 0,60 / 1.500.000 = 4,00 × 10⁻⁷. Nilai ini terletak di kanan daerah transisi campuran (~5 × 10⁻⁸), hingga tergolong stabil. Latihan: Hitung H jika P naik dua kali lipat.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengkaji kestabilan termal kurva Stribeck; penyertaan rasio kelonggaran (r/c)² pada bilangan Sommerfeld diulas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari Subbab 1.C dan menjadi pengantar untuk Subbab 1.E soal pemilihan tipe bantalan.</p>
<h4>Kesalahan umum</h4>
<p>Merancang bantalan tepat di titik minimum kurva Stribeck tanpa margin, hingga kenaikan suhu sesaat mendorong operasi ke zona campuran yang tak stabil.</p>
</details>
<details>
<summary><h3>E. Alur Pemilihan Bantalan Luncur vs. Bantalan Gelinding</h3></summary>
<p><strong>Catatan:</strong> Menyajikan kriteria teknis untuk memutuskan penggunaan bantalan luncur alih-alih bantalan gelinding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi batas kecepatan, umur lelah, ruang radial, peredaman getaran, dan kebisingan untuk memilih bantalan luncur secara objektif.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) faktor dn (diameter × rpm) dan umur tak hingga bantalan hidrodinamik; (2) keterbatasan ruang radial (dinding tipis); (3) peredaman tumbukan dan kebisingan; (4) kerugian torsi start-up dan sensitivitas atas kontaminasi oli.</p>
<h4>Definisi &amp; notasi</h4>
<p>dn = d × n (mm·rpm); d = diameter jurnal (mm); n = putaran (rpm); L_10 = umur nominal bantalan gelinding (jam). Sumber: Mott dkk. (2018) Bab 16 §16-2; Juvinall & Marshek (2020) Bab 13 §13.1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan kebutuhan umur operasi (kontinu lebih dari 50.000 jam atau intermiten), batas ruang radial, dan tingkat kebisingan. 2) Hitung faktor dn = d × n. 3) Pilih bantalan luncur jika dn tinggi, butuh peredaman tinggi, konstruksi terbelah (crankshaft), atau ruang radial sempit. 4) Pilih bantalan gelinding jika torsi start rendah dan pelumasan cair sulit disediakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros turbin berdiameter d = 120 mm berputar pada n = 3.600 rpm secara kontinu 8.760 jam/tahun. Nilai dn = 120 × 3.600 = 432.000 mm·rpm. Pada beban kejut rendah dan operasi kontinu, bantalan luncur hidrodinamik memberi umur film tak terbatas serta peredaman akustik lebih baik dibanding bantalan rol. Latihan: Bandingkan dn untuk pompa d = 40 mm pada 1.450 rpm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kriteria pemilihan tingkat sistem atas bantalan gelinding (yang dibahas di Buku 07); tidak menghitung umur fatik L_10.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dan menuju Bab 2 soal sifat viskositas pelumas.</p>
<h4>Kesalahan umum</h4>
<p>Memilih bantalan gelinding pada ruang radial sangat sempit atau poros engkol tunggal tanpa meninjau kesulitan pemasangan cincin dalam.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Viskositas Fluida, Klasifikasi ISO VG & SAE, dan Kurva Viskositas-Temperatur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat dasar pelumas cair: hukum viskositas Newton, konversi viskositas dinamik dan kinematik, standar ISO 3448 dan SAE J300, serta persamaan ketergantungan viskositas atas temperatur.</p>
<details>
<summary><h3>A. Hukum Viskositas Newton, Fluida Newtonian, dan Satuan SI–Imperial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan definisi viskositas dinamik dari tegangan geser fluida antara dua pelat sejajar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung gaya geser fluida serta mengonversi satuan viskositas dinamik antara Pa·s, cP (mPa·s), dan reyn.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) eksperimen dua pelat sejajar Newton; (2) gradien kecepatan du/dy; (3) definisi fluida Newtonian vs. non-Newtonian (oli multigrade); (4) faktor konversi 1 Pa·s = 1.000 cP = 1,4504 × 10⁻⁴ reyn.</p>
<h4>Definisi &amp; notasi</h4>
<p>τ = μ (du/dy) ≈ μ (U / h) (Pa); F_s = τ A = μ A U / h (N); μ = viskositas dinamik (Pa·s); 1 cP = 10⁻³ Pa·s; 1 reyn = 6.894,76 Pa·s. Sumber: Budynas & Nisbett (2020) Bab 12 §12-2; Hamrock dkk. (2004) Bab 2 §2.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi kecepatan relatif U (m/s), luas geser A (m²), dan tebal film h (m). 2) Pastikan fluida bersifat Newtonian pada laju geser kerja. 3) Hitung tegangan geser τ = μ U / h dan gaya geser F_s = τ A. 4) Konversikan cP ke Pa·s dengan membagi 1.000 sebelum masuk ke rumus SI.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pelat seluas A = 0,020 m² bergerak dengan kecepatan U = 6,0 m/s di atas lapisan oli setebal h = 0,040 mm = 4,0 × 10⁻⁵ m dengan μ = 28 cP = 0,028 Pa·s. Tegangan geser τ = 0,028 × (6,0 / 4,0 × 10⁻⁵) = 4.200 Pa. Gaya geser F_s = 4.200 × 0,020 = 84,0 N. Latihan: Konversi μ = 28 cP ke satuan mikroreyn (µreyn).</p>
<h4>Batas Cakupan</h4>
<p>Fokus: aliran Couette satu dimensi pelat datar; gradien tekanan dp/dx ditambahkan pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Mendasari Subbab 2.B (viskositas kinematik) dan Bab 3 (persamaan Petroff).</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan angka viskositas dalam cP langsung ke rumus SI tanpa mengalikan 10⁻³, memberi kesalahan gaya gesek faktor 1.000.</p>
</details>
<details>
<summary><h3>B. Viskositas Kinematik, Densitas Pelumas, dan Koreksi Termal Densitas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan viskositas kinematik dari viskometer kapiler dengan viskositas dinamik untuk hitungan bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung viskositas dinamik μ dari viskositas kinematik ν (cSt) dan densitas ρ yang dikoreksi atas temperatur operasi.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi ν = μ / ρ; (2) satuan cSt (mm²/s) dan konversi 1 cSt = 10⁻⁶ m²/s; (3) variasi densitas oli mineral atas suhu ρ(T); (4) hitungan μ(T) dari data katalog oli.</p>
<h4>Definisi &amp; notasi</h4>
<p>ν = μ / ρ (m²/s); μ = ρ ν (Pa·s); ρ(T) = ρ_15 − β_ρ (T − 15) (kg/m³), dengan β_ρ ≈ 0,65 kg/(m³·°C) untuk oli mineral; 1 cSt = 1 mm²/s = 10⁻⁶ m²/s. Sumber: Juvinall & Marshek (2020) Bab 13 §13.5; ISO 3104 / ASTM D445.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil nilai ν pada temperatur target (mm²/s atau cSt) serta ρ_15 (umumnya 860–890 kg/m³ pada 15 °C). 2) Koreksi densitas ke suhu kerja T: ρ(T) = ρ_15 − 0,65(T − 15). 3) Hitung μ = ρ(T) × ν × 10⁻⁶ (Pa·s) atau μ(cP) = (ρ(T)/1.000) × ν(cSt).</p>
<h4>Contoh &amp; latihan</h4>
<p>Oli turbin punya ρ_15 = 875 kg/m³ dan ν = 18,5 cSt pada T = 65 °C. Densitas pada 65 °C adalah ρ(65) = 875 − 0,65(65 − 15) = 875 − 32,5 = 842,5 kg/m³. Viskositas dinamik μ = 842,5 × 18,5 × 10⁻⁶ = 0,01559 Pa·s = 15,59 cP. Latihan: Hitung μ jika ν = 12,0 cSt pada 80 °C dengan ρ_15 = 880 kg/m³.</p>
<h4>Batas Cakupan</h4>
<p>Untuk oli mineral hidrokarbon standar pada tekanan atmosfer; efek tekanan tinggi (piezoviskositas) diulas di Subbab 2.E.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.A dan menyiapkan data untuk Subbab 2.C soal standar ISO VG dan SAE.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ρ = 1.000 kg/m³ (densitas air) saat mengonversi cSt ke cP, hingga nilai μ lebih tinggi sekitar 14–18% dari nilai sebenarnya.</p>
</details>
<details>
<summary><h3>C. Klasifikasi Viskositas Industri ISO 3448 (ISO VG) dan SAE J300</h3></summary>
<p><strong>Catatan:</strong> Memaparkan sistem penamaan tingkat kekentalan oli industri (ISO VG) dan oli otomotif (SAE).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan rentang viskositas kinematik izin pada 40 °C untuk grade ISO VG 22–220 serta membedakannya dari skala SAE J300.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi titik tengah ISO 3448 pada 40 °C dan pita toleransi ±10%; (2) contoh grade umum bantalan (VG 32, VG 46, VG 68, VG 100); (3) klasifikasi SAE monograde vs. multigrade (misal SAE 10W-30 pada 100 °C); (4) bahaya menukar kode ISO VG dan SAE secara langsung.</p>
<h4>Definisi &amp; notasi</h4>
<p>ISO VG X: ν_40 nominal = X cSt dengan batas [0,90 X, 1,10 X] pada 40 °C; SAE J300 mengukur ν pada 100 °C dan HTHS pada 150 °C. Sumber: ISO 3448 (1992); SAE J300 (2021); Khonsari & Booser (2017) Bab 2 §2.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi standar yang dipakai mesin (industri → ISO VG, mesin bakar → SAE). 2) Untuk ISO VG, cek pita ±10% pada 40 °C (misal VG 46 = 41,4–50,6 cSt). 3) Jangan menyamakan angka VG dengan SAE (misal ISO VG 46 setara kira-kira dengan SAE 15W/20, bukan SAE 40). 4) Selalu periksa lembar data produk untuk nilai ν pada 40 °C dan 100 °C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah spesifikasi mensyaratkan oli ISO VG 68 pada 40 °C. Rentang kinematik izinnya menurut ISO 3448 adalah 68 × 0,90 = 61,2 cSt hingga 68 × 1,10 = 74,8 cSt. Oli uji dengan ν_40 = 67,3 cSt dinyatakan memenuhi syarat, sementara SAE 30 (ν_40 ≈ 95–110 cSt) terlalu kental dan setara ISO VG 100. Latihan: Tentukan pita toleransi untuk ISO VG 32 dan ISO VG 100.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: klasifikasi kekentalan fluida dasar tanpa membahas paket aditif kimia (AW, EP, antioksidan).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan hasil Subbab 2.B dan menjadi masukan untuk kurva viskositas-temperatur pada Subbab 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti oli ISO VG 32 dengan SAE 30 karena sama-sama bernomor 30, padahal viskositas pada 40 °C berbeda lebih dari tiga kali lipat.</p>
</details>
<details>
<summary><h3>D. Kurva Viskositas-Temperatur (ASTM D341), Persamaan Walther, dan Indeks Viskositas</h3></summary>
<p><strong>Catatan:</strong> Membahas cara tentukan viskositas pelumas pada sembarang temperatur operasi dari dua titik data katalog.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung viskositas kinematik ν(T) memakai persamaan Walther (ASTM D341) dan menilai sensitivitas suhu melalui Indeks Viskositas (VI).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) persamaan Walther log₁₀ log₁₀(ν + 0,7) = A − B log₁₀(T_K); (2) penentuan konstanta A dan B dari ν_40 dan ν_100; (3) definisi Indeks Viskositas (VI, ASTM D2270); (4) pemilihan oli VI tinggi untuk rentang suhu lebar.</p>
<h4>Definisi &amp; notasi</h4>
<p>log₁₀(log₁₀(ν + 0,7)) = A − B log₁₀(T + 273,15), dengan ν dalam cSt dan T dalam °C; VI = [(L − U) / (L − H)] × 100. Sumber: ASTM D341-20; Stachowiak & Batchelor (2014) Bab 2 §2.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil data ν_40 (pada 313,15 K) dan ν_100 (pada 373,15 K). 2) Hitung Z_40 = log₁₀ log₁₀(ν_40 + 0,7) dan Z_100 = log₁₀ log₁₀(ν_100 + 0,7). 3) Hitung B = (Z_40 − Z_100) / (log₁₀ 373,15 − log₁₀ 313,15) dan A = Z_40 + B log₁₀ 313,15. 4) Untuk suhu kerja T, hitung Z_T = A − B log₁₀(T + 273,15) lalu ν = 10^(10^Z_T) − 0,7.</p>
<h4>Contoh &amp; latihan</h4>
<p>Oli ISO VG 46 punya ν_40 = 46,0 cSt (313,15 K) dan ν_100 = 6,80 cSt (373,15 K). Diperoleh Z_40 = log₁₀(1,6693) = 0,22254 dan Z_100 = log₁₀(0,87506) = −0,05796. Dengan Δlog₁₀(T_K) = 2,57188 − 2,49575 = 0,07613, didapat B = 0,28050 / 0,07613 = 3,6845 dan A = 9,4181. Pada T = 70 °C (343,15 K), Z_70 = 9,4181 − 3,6845(2,53548) = 0,0761, hingga ν_70 = 10^(10^0,0761) − 0,7 = 15,54 − 0,7 = 14,84 cSt. Latihan: Hitung ν pada 55 °C untuk oli yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada tekanan atmosfer dan rentang suhu 0–150 °C di atas titik tuang oli; perilaku polimer penambah VI pada laju geser tinggi diulas di Subbab 2.E.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 2.C dan digunakan langsung pada iterasi keseimbangan termal Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan interpolasi linear sederhana antara ν_40 dan ν_100 untuk mencari ν pada 70 °C, memberi galat jauh lebih besar dibanding persamaan log-log Walther.</p>
</details>
<details>
<summary><h3>E. Pengaruh Tekanan (Barus) dan Penurunan Viskositas Akibat Laju Geser (Shear Thinning)</h3></summary>
<p><strong>Catatan:</strong> Membahas penyimpangan viskositas dari kondisi Newtonian atmosferik akibat tekanan film tinggi dan laju geser ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung peningkatan viskositas akibat tekanan (persamaan Barus) serta mengenali penurunan viskositas temporer dan permanen pada oli multigrade.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) persamaan Barus μ_p = μ_0 exp(α p); (2) nilai koefisien piezoviskositas α untuk oli mineral (~1,5–2,5 × 10⁻⁸ Pa⁻¹); (3) kapan efek tekanan dapat diabaikan pada bantalan jurnal hidrodinamik (p kurang dari 10 MPa) vs. kontak EHD; (4) mekanisme shear thinning pada polimer VI improver.</p>
<h4>Definisi &amp; notasi</h4>
<p>μ_p = μ_0 exp(α p); α = koefisien tekanan-viskositas (Pa⁻¹); γ̇ = U / h = laju geser (s⁻¹). Sumber: Hamrock dkk. (2004) Bab 2 §2.5; Khonsari & Booser (2017) Bab 2 §2.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung tekanan film maksimum p_max pada bantalan. 2) Cek rasio exp(α p_max): jika p_max kurang dari 10 MPa (misal p_max = 5 MPa, α = 2 × 10⁻⁸ Pa⁻¹ → exp(0,10) = 1,105), koreksi piezoviskositas sering diabaikan pada analisis pendahuluan. 3) Hitung laju geser γ̇ = U / h_0; jika γ̇ lebih dari 10⁵ s⁻¹ pada oli multigrade, gunakan viskositas HTHS atau oli monograde.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan jurnal berkecepatan tinggi punya U = 25 m/s, h_0 = 12 µm = 1,2 × 10⁻⁵ m, dan p_max = 6,0 MPa dengan α = 2,0 × 10⁻⁸ Pa⁻¹. Faktor Barus adalah exp(2,0 × 10⁻⁸ × 6,0 × 10⁶) = exp(0,12) = 1,127 (+12,7%). Laju geser γ̇ = 25 / (1,2 × 10⁻⁵) = 2,08 × 10⁶ s⁻¹, hingga oli monograde tanpa aditif polimer lebih stabil atas kehilangan viskositas geser. Latihan: Hitung faktor Barus jika p_max = 20 MPa.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi analisis pada taksiran orde pertama efek tekanan dan laju geser tanpa pemodelan reologi non-Newtonian tiga dimensi.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dan mempersiapkan parameter μ_efektif untuk Bab 3 (Persamaan Petroff).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan oli multigrade berpolimer tinggi pada bantalan kecepatan tinggi dengan asumsi viskositas efektifnya tetap sama dengan nilai viskometer laju geser rendah.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Persamaan Petroff, Torsi Gesek Konsentris, dan Daya Hilang Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model analitis paling sederhana untuk bantalan jurnal, yaitu asumsi jurnal konsentris tanpa beban (atau beban ringan) memberi Persamaan Petroff sebagai batas dasar gesekan dan rugi daya.</p>
<details>
<summary><h3>A. Asumsi Jurnal Konsentris dan Penurunan Persamaan Gesek Petroff</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan persamaan koefisien gesek Petroff dari keseimbangan tegangan geser fluida di sekeliling keliling jurnal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan persamaan torsi gesek dan koefisien gesek Petroff beserta batas keberlakuannya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) asumsi jarak celah seragam h = c di seluruh keliling 2πr; (2) gaya gesek keliling F_f = τ (2πrL); (3) torsi gesek T_f = F_f r; (4) penyederhanaan koefisien gesek f = 2π² (μN/P)(r/c).</p>
<h4>Definisi &amp; notasi</h4>
<p>U = 2πrN (m/s); τ = μ (2πrN) / c (Pa); T_f = 4π² μ r³ L N / c (N·m); f = T_f / (W r) = 2π² (μN/P)(r/c). Sumber: Budynas & Nisbett (2020) Bab 12 §12-3 Pers. (12-1)–(12-5); Juvinall & Marshek (2020) Bab 13 §13.7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nyatakan jari-jari jurnal r = d/2 (m), panjang L (m), kelonggaran radial c (m), dan putaran N (rps). 2) Pastikan beban cukup ringan hingga eksentrisitas ε ≈ 0 (atau sebagai taksiran awal). 3) Hitung T_f = 4π² μ r³ L N / c. 4) Hitung f = 2π² (μN/P)(r/c) dan gaya gesek ekuivalen F_f = f W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan dengan d = 50 mm (r = 0,025 m), L = 50 mm (0,050 m), c = 0,040 mm (4,0 × 10⁻⁵ m), μ = 0,020 Pa·s, N = 25 rps (1.500 rpm), dan beban ringan W = 1.000 N (P = 1.000 / (0,050 × 0,050) = 4,0 × 10⁵ Pa). Nilai f = 2π² × (0,020 × 25 / 4,0 × 10⁵) × (0,025 / 4,0 × 10⁻⁵) = 19,7392 × 1,25 × 10⁻⁶ × 625 = 0,01542. Torsi T_f = 0,01542 × 1.000 × 0,025 = 0,3855 N·m. Latihan: Ulangi hitungan jika c diperbesar menjadi 0,050 mm.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku tepat untuk jurnal konsentris (ε → 0); pada bantalan berbeban berat (ε lebih dari 0,3), koefisien gesek aktual ditentukan lewat grafik Raimondi–Boyd pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan viskositas pada Bab 2 dengan geometri kelonggaran pada Subbab 3.B dan 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap persamaan Petroff akurat untuk bantalan berbeban berat dengan rasio eksentrisitas ε = 0,8, padahal ketakseragaman celah mengubah gradien geser tajam.</p>
</details>
<details>
<summary><h3>B. Hubungan Persamaan Petroff dengan Variabel Gesek Tak Berdimensi (r/c)f dan Bilangan Sommerfeld</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menuliskan ulang Persamaan Petroff dalam bentuk bilangan tak berdimensi agar sebanding dengan kurva desain modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan hubungan (r/c)f = 2π² S saat konsentris dan membandingkannya dengan asimtot kurva Raimondi–Boyd.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi bilangan Sommerfeld S = (r/c)² (μN/P); (2) perkalian kedua ruas persamaan Petroff dengan (r/c); (3) penyederhanaan (r/c)f = 2π² S ≈ 19,739 S; (4) makna fisik garis asimtot S besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>S = (r/c)² (μN/P); (r/c)f = 2π² S (Petroff). Sumber: Budynas & Nisbett (2020) Bab 12 §12-3 Pers. (12-6)–(12-7); Mott dkk. (2018) Bab 16 §16-6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rasio kelonggaran (r/c) dan bilangan Sommerfeld S = (r/c)² (μN/P). 2) Hitung taksiran awal variabel gesek (r/c)f_Petroff = 2π² S. 3) Gunakan nilai ini sebagai batas bawah teoretis pada S tinggi (S lebih dari 0,5) saat membaca grafik (r/c)f.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S = 0,40 dan r/c = 625, nilai Petroff adalah (r/c)f = 2π² × 0,40 = 7,896, hingga f = 7,896 / 625 = 0,01263. Jika kurva Raimondi–Boyd untuk L/D = 1 pada S = 0,40 memberi (r/c)f ≈ 8,4, selisihnya hanya sekitar 6% karena jurnal hampir konsentris (ε kecil). Latihan: Hitung (r/c)f_Petroff untuk S = 0,15.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: transformasi tak berdimensi Petroff; nilai (r/c)f untuk ε signifikan dianalisis pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung antara Subbab 3.A dan definisi formal Bilangan Sommerfeld di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Salah menyusun pangkat rasio (r/c) pada bilangan Sommerfeld (memakai r/c pangkat 1 alih-alih kuadrat), hingga relasi (r/c)f = 2π² S gagal dipenuhi.</p>
</details>
<details>
<summary><h3>C. Perhitungan Torsi Gesek dan Daya Hilang Mekanik Awal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah hasil torsi gesek bantalan menjadi laju kehilangan daya mekanik H_loss dalam satuan watt dan kilowatt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung daya gesek parasit H_loss dari persamaan Petroff dan mengevaluasi kontribusinya atas efisiensi mesin.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) konversi torsi ke daya H_loss = 2π N T_f = ω T_f; (2) pengaruh kuat pangkat tiga jari-jari r³ dan kuadrat putaran N² atas daya hilang; (3) perbandingan daya hilang akibat viskositas berlebih.</p>
<h4>Definisi &amp; notasi</h4>
<p>H_loss = 2π N T_f = 8π³ μ r³ L N² / c (W); ω = 2π N (rad/s). Sumber: Juvinall & Marshek (2020) Bab 13 §13.7; Norton (2020) Bab 11 §11.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung torsi gesek T_f (N·m) dan kecepatan sudut ω = 2π N (rad/s). 2) Hitung H_loss = ω T_f (W). 3) Evaluasi sensitivitas: menggandakan putaran N menaikkan H_loss 4 kali lipat (pada μ tetap), dan menaikkan d dua kali lipat pada L/d dan r/c tetap menaikkan daya hilang secara tajam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan contoh Subbab 3.A (T_f = 0,3855 N·m, N = 25 rps), kecepatan sudut ω = 2π × 25 = 157,08 rad/s. Daya hilang H_loss = 157,08 × 0,3855 = 60,55 W. Jika oli diganti dengan viskositas dua kali lipat (μ = 0,040 Pa·s) pada suhu sama, daya hilang langsung naik menjadi 121,1 W. Latihan: Hitung H_loss jika putaran dinaikkan menjadi 3.000 rpm (N = 50 rps) dengan μ = 0,020 Pa·s.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan temperatur dan viskositas μ konstan (isotermal); penggabungan H_loss ke neraca panas untuk mencari suhu kesetimbangan diulas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.B dan menyiapkan rumus panas gesekan untuk Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan torsi dengan putaran dalam rpm (bukan rps atau rad/s), hingga nilai daya dalam watt meleset faktor 60.</p>
</details>
<details>
<summary><h3>D. Pengaruh Kelonggaran Radial atas Gesekan Petroff dan Ketidakpekaan atas Beban</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menganalisis paradoks teoretis Persamaan Petroff bahwa torsi gesek tidak bergantung pada beban radial W.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas secara fisik mengapa T_f Petroff independen atas W serta menaksir sensitivitas rugi daya atas perubahan kelonggaran c.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) analisis T_f = 4π² μ r³ L N / c yang tidak memuat W; (2) batas fisis mengapa W tetap memengaruhi gesekan aktual melalui eksentrisitas ε; (3) perbandingan celah sempit vs. celah longgar atas rugi daya dan kebisingan.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_f ∝ 1 / c; ∂H_loss / ∂c = −H_loss / c. Sumber: Budynas & Nisbett (2020) Bab 12 §12-3; Khonsari & Booser (2017) Bab 3 §3.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan T_f pada dua nilai kelonggaran c_1 dan c_2 (T_f2 / T_f1 = c_1 / c_2). 2) Gunakan rasio ini untuk mengevaluasi efek toleransi manufaktur minimum dan maksimum pada bantalan berkecepatan tinggi. 3) Verifikasi ulang dengan metode Raimondi–Boyd bila beban P cukup besar (ε lebih dari 0,3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan berdiameter 60 mm dirancang dengan c_min = 0,030 mm dan c_max = 0,060 mm. Pada kondisi beban ringan, torsi gesek Petroff pada celah tersempit (0,030 mm) adalah tepat 2,0 kali lipat torsi pada celah terlonggar (0,060 mm). Jika H_loss pada c = 0,060 mm 90 W, maka pada c = 0,030 mm melonjak menjadi 180 W. Latihan: Berapa persen kenaikan H_loss jika c menyusut dari 0,050 mm menjadi 0,040 mm?</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengkaji sensitivitas parameter c saat konsentris; dampak toleransi suaian ISO atas kebocoran oli diulas di Bab 7 dan Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.C dan menuju Subbab 3.E soal batasan pemakaian Petroff.</p>
<h4>Kesalahan umum</h4>
<p>Memperkecil kelonggaran c secara berlebihan demi mengurangi getaran tanpa memperhitungkan lonjakan panas gesekan (∝ 1/c) yang dapat memicu macet termal (thermal seizure).</p>
</details>
<details>
<summary><h3>E. Validitas dan Batas Penerapan Persamaan Petroff dalam Desain Awal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum kapan Persamaan Petroff layak dipakai dan kapan perancang wajib beralih ke teori hidrodinamik penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi kelayakan Persamaan Petroff memakai batas eksentrisitas dan menjadikannya alat cek kewajaran (sanity check).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kriteria batas ε ≤ 0,25 (S ≥ 0,5) untuk akurasi ±10%; (2) penggunaan Petroff untuk bantalan kecepatan tinggi berbeban sangat ringan (poros motor listrik horizontal tanpa sabuk); (3) perbandingan nilai Petroff atas nilai Raimondi–Boyd pada beban sedang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat relatif δ_f = |f_Petroff − f_aktual| / f_aktual; batas praktis Petroff: S ≥ 0,5. Sumber: Juvinall & Marshek (2020) Bab 13 §13.7; Hamrock dkk. (2004) Bab 8 §8.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung bilangan Sommerfeld S dari data beban W dan putaran N. 2) Jika S ≥ 0,5, Persamaan Petroff dapat dipakai untuk taksiran cepat torsi dan panas. 3) Jika S kurang dari 0,5, wajib lanjut ke teori Reynolds / Raimondi–Boyd (Bab 4–6) karena efek baji tekanan dan aliran balik sangat dominan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros kipas ringan dengan d = 40 mm, L = 40 mm, c = 0,040 mm (r/c = 500), μ = 0,018 Pa·s, N = 48 rps, dan W = 160 N (P = 0,10 MPa). Bilangan Sommerfeld S = 500² × (0,018 × 48 / 1,0 × 10⁵) = 250.000 × 8,64 × 10⁻⁶ = 2,16 (lebih dari 0,5). Nilai f_Petroff = 2π² × 2,16 / 500 = 0,0853 cukup akurat untuk taksiran awal rugi daya. Latihan: Uji apakah Petroff layak jika W naik menjadi 1.600 N.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: keputusan kelayakan model konsentris; perumusan aliran baji bertekanan dimulai pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dan memotivasi kebutuhan Persamaan Reynolds pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus Petroff untuk menyimpulkan bahwa bantalan mampu memikul beban W tanpa batas, padahal bantalan konsentris secara fisik tidak membangkitkan tekanan hidrodinamik sama sekali.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Mekanika Pelumasan Hidrodinamik dan Persamaan Reynolds</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan mekanisme fisik terbentuknya tekanan hidrodinamik pada baji konvergen dan menurunkan Persamaan Reynolds 1D/2D serta kondisi batas kavitasi pada bantalan jurnal.</p>
<details>
<summary><h3>A. Mekanisme Baji Minyak Konvergen (Menara Beauchamp & Reynolds)</h3></summary>
<p><strong>Catatan:</strong> Mengulas mengapa pelat sejajar tidak mampu memikul beban tegak lurus, sementara celah konvergen membangkitkan tekanan positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas syarat geometri dan kinematika terbentuknya tekanan hidrodinamik atas dasar eksperimen Beauchamp Tower dan teori Osborne Reynolds.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) hasil eksperimen Beauchamp Tower (1883) soal tekanan oli yang melampaui tekanan rata-rata P; (2) dua syarat mutlak pembangkitan tekanan: gerak relatif tangensial dan celah konvergen (dh/dx kurang dari 0); (3) profil kecepatan gabungan Couette (segitiga) dan Poiseuille (parabolik).</p>
<h4>Definisi &amp; notasi</h4>
<p>u(y) = U (1 − y/h) + [1/(2μ)] (dp/dx) (y² − hy); q_x = U h / 2 − [h³ / (12μ)] (dp/dx). Sumber: Budynas & Nisbett (2020) Bab 12 §12-6; Hamrock dkk. (2004) Bab 7 §7.1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan permukaan gerak membawa fluida masuk ke celah yang menyempit (dh/dx kurang dari 0). 2) Pada sisi masuk (h besar), gradien tekanan dp/dx lebih dari 0 menahan sebagian aliran Couette agar debit q_x konstan. 3) Pada puncak tekanan (dp/dx = 0), profil kecepatan kembali linear dengan tebal film h_m. 4) Pada sisi keluar sebelum celah melebar, dp/dx kurang dari 0 mempercepat aliran keluar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bantalan luncur dengan U = 8,0 m/s, di titik puncak tekanan (dp/dx = 0) tercatat tebal film h_m = 24 µm = 2,4 × 10⁻⁵ m. Debit per satuan lebar di titik puncak itu adalah q_x = (8,0 × 2,4 × 10⁻⁵) / 2 = 9,6 × 10⁻⁵ m²/s. Nilai q_x ini konstan di sepanjang zona konvergen 1D tanpa kebocoran samping. Latihan: Hitung tebal film h pada titik masuk jika di sana (dp/dx) = 4,0 × 10⁸ Pa/m dan μ = 0,020 Pa·s.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: mekanika aliran laminer tunak dua pelat tak berhingga; efek kelengkungan jurnal dan kebocoran aksial diulas di Subbab 4.B–4.D.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari kegagalan model konsentris Bab 3 dan membuka penurunan Persamaan Reynolds pada Subbab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Membuat alur oli aksial tepat di zona beban maksimum (bawah bantalan), hingga tekanan hidrodinamik bocor ke atmosfer dan bantalan kehilangan daya dukungnya.</p>
</details>
<details>
<summary><h3>B. Asumsi Dasar dan Penurunan Persamaan Reynolds 2D</h3></summary>
<p><strong>Catatan:</strong> Menyajikan penurunan ringkas Persamaan Reynolds dari persamaan Navier–Stokes dan kontinuitas massa untuk film tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan Persamaan Reynolds 2D tunak serta menyebutkan delapan asumsi fisik penyederhanaannya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) delapan asumsi Reynolds (fluida Newtonian, laminer, tak termampatkan, inersia diabaikan, viskositas konstan sepanjang tebal film, kelengkungan diabaikan karena h/r ≈ 10⁻³, tanpa slip di dinding, tekanan konstan melintasi tebal film ∂p/∂y = 0); (2) bentuk PDE 2D untuk ∂/∂x dan ∂/∂z.</p>
<h4>Definisi &amp; notasi</h4>
<p>∂/∂x (h³ ∂p/∂x) + ∂/∂z (h³ ∂p/∂z) = 6 μ U (dh/dx) (bentuk tunak tak termampatkan); x = rθ (m); z = koordinat aksial (m). Sumber: Budynas & Nisbett (2020) Bab 12 §12-6 Pers. (12-10); Stachowiak & Batchelor (2014) Bab 4 §4.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi validitas aliran laminer lewat bilangan Reynolds celah Re_c = ρ U c / μ kurang dari 2.000. 2) Verifikasi rasio kelengkungan c/r (umumnya 0,0005–0,002) hingga kelengkungan dapat dibuka menjadi koordinat Kartesius x = rθ. 3) Tetapkan fungsi tebal film h(θ) = c(1 + ε cos θ) untuk bantalan jurnal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan berdiameter d = 80 mm (U = π × 0,080 × 25 = 6,283 m/s), c = 0,060 mm, ρ = 850 kg/m³, dan μ = 0,016 Pa·s. Bilangan Reynolds celah Re_c = (850 × 6,283 × 6,0 × 10⁻⁵) / 0,016 = 0,3204 / 0,016 = 20,03 (jauh di bawah 2.000). Karena c/r = 0,060 / 40 = 0,0015, seluruh asumsi aliran laminer film tipis Reynolds terpenuhi dengan sangat baik. Latihan: Hitung Re_c jika putaran naik menjadi 6.000 rpm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: bentuk tunak (∂h/∂t = 0) dan viskositas isoviskos; efek squeeze-film dan aliran turbulen berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.A dan menjadi dasar aproksimasi analitis Sommerfeld (Subbab 4.C) serta Ocvirk (Subbab 4.D).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Persamaan Reynolds laminer pada bantalan turbin uap berkecepatan sangat tinggi atau pelumas air berviskositas rendah tanpa memeriksa apakah Re_c telah melampaui batas transisi turbulen (~1.500–2.000).</p>
</details>
<details>
<summary><h3>C. Solusi Bantalan Panjang (Aproksimasi Sommerfeld 1D)</h3></summary>
<p><strong>Catatan:</strong> Membahas solusi analitis Persamaan Reynolds bila kebocoran oli ke arah aksial (∂p/∂z) diabaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memahami distribusi tekanan solusi Sommerfeld penuh untuk bantalan panjang (L/D lebih dari 2) serta ketimpangan hasil tekanan negatifnya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) penyederhanaan ∂/∂z = 0 pada Persamaan Reynolds; (2) profil tekanan antisimetris solusi Sommerfeld penuh; (3) munculnya sudut sikap teoretis φ = 90° pada solusi Sommerfeld penuh; (4) alasan fisik mengapa oli tidak mampu menahan tegangan tarik.</p>
<h4>Definisi &amp; notasi</h4>
<p>d/dx (h³ dp/dx) = 6 μ U (dh/dx); h(θ) = c(1 + ε cos θ); p(θ) − p_0 = [6 μ U r ε sin θ (2 + ε cos θ)] / [c² (2 + ε²)(1 + ε cos θ)²]. Sumber: Hamrock dkk. (2004) Bab 8 §8.2; Juvinall & Marshek (2020) Bab 13 §13.8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan model Sommerfeld 1D hanya jika rasio L/D ≥ 2,0 sebagai taksiran teoretis. 2) Evaluasi sudut puncak tekanan θ_max dari cos θ_max = −3ε / (2 + ε²). 3) Ganti kondisi batas penuh dengan kondisi setengah Sommerfeld (Gumbel) atau Reynolds (Subbab 4.E) untuk membuang tekanan negatif tak fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bantalan panjang dengan eksentrisitas ε = 0,60, letak tekanan maksimum menurut solusi Sommerfeld berada pada cos θ_max = −3(0,60) / (2 + 0,36) = −1,80 / 2,36 = −0,7627, hingga θ_max = 139,7° dari garis pusat celah maksimum (θ = 0°). Nilai ini memperlihatkan puncak tekanan terjadi di bagian akhir zona konvergen sebelum celah minimum (θ = 180°). Latihan: Hitung θ_max untuk ε = 0,40 dan ε = 0,80.</p>
<h4>Batas Cakupan</h4>
<p>Hanya sebagai landasan teoretis bantalan panjang; desain praktis L/D = 0,25–1,5 memakai solusi numerik Raimondi–Boyd pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan PDE Reynolds (Subbab 4.B) dengan aproksimasi bantalan pendek Ocvirk (Subbab 4.D).</p>
<h4>Kesalahan umum</h4>
<p>Mengintegrasikan seluruh kurva tekanan Sommerfeld 0°–360° termasuk daerah tekanan negatif memberi gaya tarik buatan dan arah gaya meleset 90°.</p>
</details>
<details>
<summary><h3>D. Solusi Bantalan Pendek (Aproksimasi Ocvirk) untuk L/D ≤ 0,5</h3></summary>
<p><strong>Catatan:</strong> Membahas solusi analitis Persamaan Reynolds bila aliran keliling (Poiseuille θ) diabaikan dibanding kebocoran aksial (z).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung distribusi tekanan dan kapasitas beban perkiraan untuk bantalan pendek (L/D ≤ 0,5) memakai teori Ocvirk.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) penghapusan suku ∂/∂x(h³ ∂p/∂x) pada Persamaan Reynolds; (2) profil tekanan parabolik sepanjang sumbu aksial z; (3) angka muatan Ocvirk C_n dan hubungan atas bilangan Sommerfeld; (4) kesesuaian model Ocvirk pada bantalan otomotif modern.</p>
<h4>Definisi &amp; notasi</h4>
<p>∂/∂z (h³ ∂p/∂z) = 6 μ U (dh/dx); p(θ, z) = [3 μ U ε sin θ / (r c² (1 + ε cos θ)³)] × (L²/4 − z²); φ = arctan[(π √(1 − ε²)) / (4 ε)]. Sumber: Norton (2020) Bab 11 §11.4; Khonsari & Booser (2017) Bab 8 §8.4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan rasio L/D ≤ 0,5 (ideal 0,25–0,5). 2) Hitung sudut sikap φ = arctan[π √(1 − ε²) / (4 ε)]. 3) Hitung kapasitas beban aksial-parabolik dan periksa bahwa tekanan puncak berada di bidang tengah z = 0 lalu nol pada kedua tepi z = ±L/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan pendek punya L/D = 0,40 dan beroperasi pada rasio eksentrisitas ε = 0,70. Menurut rumus Ocvirk, sudut sikap φ = arctan[π √(1 − 0,70²) / (4 × 0,70)] = arctan[3,1416 × 0,7141 / 2,80] = arctan(0,8013) = 38,7°. Pada bidang tengah (z = 0), faktor (L²/4 − z²) mencapai maksimum L²/4, yang mengulas turunnya daya dukung secara tajam saat L diperpendek. Latihan: Hitung sudut sikap φ untuk ε = 0,50.</p>
<h4>Batas Cakupan</h4>
<p>Akurat hanya pada L/D ≤ 0,5 dan ε moderat (kurang dari 0,8); untuk L/D = 0,5–2,0 wajib memakai solusi beda hingga 2D Raimondi–Boyd pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi solusi bantalan panjang (Subbab 4.C) dan menuju syarat batas kavitasi (Subbab 4.E).</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus Ocvirk pada bantalan panjang L/D = 1,5, yang meremehkan kapasitas beban hingga lebih dari dua kali lipat karena mengabaikan tahanan aliran keliling.</p>
</details>
<details>
<summary><h3>E. Kondisi Batas Kavitasi: Gumbel vs. Swift–Stieber (Reynolds)</h3></summary>
<p><strong>Catatan:</strong> Membahas pemodelan zona divergen (θ lebih dari 180°) tempat film oli pecah akibat tekanan uap/udara terlarut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kondisi batas setengah Sommerfeld (Gumbel) dan kondisi batas Reynolds (Swift–Stieber) dalam penentuan sudut akhir film θ_0.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) pemotongan tekanan negatif pada θ = π (model Gumbel) beserta pelanggaran kontinuitas fluks; (2) syarat batas Reynolds p = 0 dan ∂p/∂θ = 0 pada θ_0 lebih dari π; (3) implikasi konservasi massa aliran saat film pecah menjadi pita-pita oli (striations); (4) landasan numerik grafik Raimondi–Boyd.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kondisi Gumbel: p(θ) = 0 untuk π ≤ θ ≤ 2π; Kondisi Swift–Stieber (Reynolds): p(θ_0) = 0 dan ∂p/∂θ|_θ0 = 0 pada π kurang dari θ_0 kurang dari 2π. Sumber: Hamrock dkk. (2004) Bab 8 §8.2.2; Stachowiak & Batchelor (2014) Bab 4 §4.4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hindari solusi Gumbel untuk hitungan debit keluar karena melanggar kontinuitas pada θ = π. 2) Gunakan kondisi batas Swift–Stieber (yang menjadi basis komputasi Raimondi–Boyd) untuk memperoleh sudut berakhirnya film tekanan θ_p0 lebih dari 180°. 3) Catat bahwa setelah θ_p0, fluida mengalir sebagai aliran pita parsial menuju zona pasok oli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada hitungan Raimondi–Boyd untuk L/D = 1 dan S = 0,121 (ε = 0,60), kondisi batas Swift–Stieber menempatkan sudut berakhirnya film tekanan pada θ_p0 = 194° (yaitu 14° melewati garis pusat celah minimum h_0), bukan berhenti tepat di 180° seperti model Gumbel. Titik tekanan puncak terjadi lebih awal pada θ_pmax ≈ 163°. Latihan: Jelaskan mengapa ∂p/∂θ harus nol pada titik pecah film θ_p0.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: syarat batas numerik film kontinu 2D; kerusakan fisik permukaan akibat kavitasi implosi diulas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dan membuka definisi parameter desain praktis pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan keberadaan zona kavitasi pada bagian atas/tak berbeban bantalan hingga menempatkan lubang pasok oli di sisi konvergen bertekanan tinggi alih-alih di zona tekanan rendah.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Geometri Jurnal, Kelonggaran Radial, Rasio L/D, dan Bilangan Sommerfeld</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan seluruh variabel geometri dasar bantalan jurnal dan merumuskan bilangan tak berdimensi Sommerfeld sebagai parameter pengendali tunggal kurva kinerja.</p>
<details>
<summary><h3>A. Geometri Jurnal Eksentris, Sudut Sikap φ, dan Tebal Film h(θ)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan posisi pusat jurnal relatif atas pusat selongsong bantalan saat memikul beban radial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung eksentrisitas e, rasio eksentrisitas ε, tebal film minimum h_0, dan posisi sudut sikap φ dalam koordinat bantalan.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kelonggaran radial c = R_b − r_j dan kelonggaran diametral c_d = 2c; (2) eksentrisitas e dan rasio ε = e / c (0 ≤ ε kurang dari 1); (3) rumus tebal film lokal h(θ) = c(1 + ε cos θ) dan h_0 = c(1 − ε); (4) arah pergeseran jurnal membentuk sudut sikap φ atas garis beban.</p>
<h4>Definisi &amp; notasi</h4>
<p>c = (D_b − d) / 2 (mm); ε = e / c; h_0 = c − e = c(1 − ε); h_max = c(1 + ε). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8; Mott dkk. (2018) Bab 16 §16-6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung c = (D_b − d) / 2. 2) Dari posisi pusat jurnal e atau rasio ε, hitung tebal film minimum h_0 = c(1 − ε). 3) Tentukan letak h_0 atas vektor beban W sudut sikap φ searah putaran jurnal. 4) Periksa bahwa ε selalu kurang dari 1 agar tidak terjadi kontak logam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan berdiameter D_b = 50,080 mm menumpu poros berdiameter d = 50,000 mm. Kelonggaran diametral c_d = 0,080 mm dan kelonggaran radial c = 0,040 mm = 40 µm. Jika jurnal beroperasi pada rasio eksentrisitas ε = 0,65, maka pergeseran pusat e = 0,65 × 40 = 26 µm dan tebal film minimum h_0 = 40(1 − 0,65) = 14 µm, sementara h_max = 40(1 + 0,65) = 66 µm. Latihan: Hitung ε jika h_0 terukur 10 µm pada c = 40 µm.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi analisis pada poros kaku yang sejajar sempurna dengan sumbu bantalan; efek defleksi dan kemiringan poros diulas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari fungsi h(θ) pada Bab 4 dan mendasari Subbab 5.B soal rasio kelonggaran c/r.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan kelonggaran diametral c_d (yang sering tercantum di gambar teknik) dengan kelonggaran radial c, hingga hasil tebal film h_0 dan bilangan Sommerfeld meleset faktor 2 hingga 4.</p>
</details>
<details>
<summary><h3>B. Rasio Kelonggaran (c/r) dan Pengaruhnya atas Stabilitas serta Panas</h3></summary>
<p><strong>Catatan:</strong> Membahas rentang praktis rasio kelonggaran radial c/r serta kompromi antara tebal film, aliran oli, dan kenaikan suhu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih rasio c/r awal tepat dengan diameter poros dan kecepatan putar menurut pedoman standar desain.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) rentang umum c/r = 0,001 hingga 0,002 (atau c_d/d = 0,001–0,002); (2) efek c/r terlalu kecil (panas gesekan tinggi, sensitif atas deformasi termal); (3) efek c/r terlalu besar (kebocoran samping tinggi, risiko oil whirl, kebisingan); (4) panduan cepat c ≈ 0,001 r hingga 0,0015 r untuk mesin industri.</p>
<h4>Definisi &amp; notasi</h4>
<p>ψ = c / r = c_d / d (tak berdimensi); rentang standar industri: 0,0008 ≤ ψ ≤ 0,0025. Sumber: Juvinall & Marshek (2020) Bab 13 §13.13; DIN 31652-1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan diameter jurnal d dan kecepatan keliling U. 2) Untuk mesin industri umum, mulai taksiran awal dengan c/r = 0,0010–0,0015 (untuk kecepatan sangat tinggi atau poros turbin, dapat mencapai 0,0015–0,0020 guna menekan panas). 3) Hitung c = ψ × r dan pastikan c masih dapat dicapai oleh toleransi pemesinan ISO (Bab 11).</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros berdiameter d = 80 mm (r = 40 mm) diproyeksikan berputar pada 1.800 rpm. Dengan memilih rasio kelonggaran awal ψ = c/r = 0,0012, didapat kelonggaran radial c = 0,0012 × 40 = 0,048 mm = 48 µm (kelonggaran diametral c_d = 96 µm). Jika mesin berputar sangat cepat pada 10.000 rpm, ψ dinaikkan ke 0,0018 hingga c = 72 µm untuk memperlancar aliran pendingin. Latihan: Tentukan rentang c dalam µm untuk poros d = 100 mm dengan ψ = 0,0010–0,0015.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemilihan nilai nominal ψ; distribusi statistik toleransi lubang dan poros diulas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.A dan menuju Subbab 5.C soal pemilihan rasio L/D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai c/r yang seragam 0,0005 untuk semua ukuran dan putaran poros tanpa memverifikasi kemampuan manufaktur dan bahaya pemuaian termal poros.</p>
</details>
<details>
<summary><h3>C. Pemilihan Rasio Panjang atas Diameter (L/D) dan Tekanan Proyeksi P</h3></summary>
<p><strong>Catatan:</strong> Mengulas trade-off teknik dalam tentukan panjang aksial L bantalan relatif atas diameternya D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih rasio L/D yang seimbang antara kapasitas beban, kebocoran samping, rugi gesek, dan sensitivitas atas defleksi poros.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) rentang praktis L/D = 0,25 hingga 1,5 (paling umum 0,5–1,0); (2) kelemahan L/D lebih dari 1,5 (peka atas tepi miring/edge loading akibat lenturan poros); (3) kelemahan L/D kurang dari 0,3 (tekanan proyeksi P tinggi, kebocoran samping besar); (4) batas tekanan izin P_izin untuk aplikasi umum.</p>
<h4>Definisi &amp; notasi</h4>
<p>P = W / (L × D) (Pa atau MPa); rasio L/D = L / d. Sumber: Mott dkk. (2018) Bab 16 §16-7; Khonsari & Booser (2017) Bab 8 §8.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih L/D awal (misal 0,5 untuk mesin kompak/otomotif, atau 0,8–1,0 untuk pompa/turbin/motor industri). 2) Hitung L = (L/D) × D. 3) Hitung tekanan proyeksi P = W / (L × D). 4) Bandingkan P dengan batas material bantalan (Bab 12); jika terlalu tinggi, naikkan D atau L/D dalam batas ≤ 1,2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah poros berdiameter D = 60 mm memikul beban radial W = 6.300 N. Jika dipilih L/D = 0,75, maka panjang bantalan L = 0,75 × 60 = 45 mm. Luas proyeksi A_p = 45 × 60 = 2.700 mm², hingga tekanan proyeksi P = 6.300 / 2.700 = 2,33 MPa. Nilai ini aman di bawah batas tekanan tipikal bantalan Babbitt/perunggu (~3–10 MPa). Latihan: Hitung P jika dipilih L/D = 0,50 dan nilai D = 60 mm.</p>
<h4>Batas Cakupan</h4>
<p>Membahas rasio L/D efektif permukaan luncur; pengurangan panjang efektif akibat alur oli keliling dianalisis pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari Subbab 5.B dan melengkapi semua variabel masukan untuk Bilangan Sommerfeld (Subbab 5.D).</p>
<h4>Kesalahan umum</h4>
<p>Memperpanjang L hingga L/D = 2,5 demi menurunkan tekanan P tanpa memeriksa sudut defleksi poros di tepi bantalan yang justru memicu keausan tepi.</p>
</details>
<details>
<summary><h3>D. Formulasi Bilangan Sommerfeld S dan Makna Fisiknya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan bentuk standar Bilangan Sommerfeld S yang memadukan geometri, viskositas, kecepatan, dan beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Bilangan Sommerfeld S secara tepat dalam satuan SI konsisten dan menafsirkan arah perubahan operasi ketika salah satu parameter berubah.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) rumus S = (r/c)² (μN/P); (2) keharusan konsistensi satuan (r dan c sama, μ dalam Pa·s, N dalam rps, P dalam Pa); (3) tafsir fisik: S besar berarti beban ringan/kecepatan tinggi/oli kental (ε kecil); S kecil berarti beban berat/oli encer/kecepatan rendah (ε besar).</p>
<h4>Definisi &amp; notasi</h4>
<p>S = (r / c)² × (μ N / P) (tak berdimensi); N = n / 60 (rps); P = W / (L × d) (Pa). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Pers. (12-11); Juvinall & Marshek (2020) Bab 13 §13.9.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan r dan c memakai satuan serupa (mm atau m) hingga r/c tak berdimensi. 2) Konversi n (rpm) ke N = n/60 (rps). 3) Pastikan μ dalam Pa·s dan P dalam Pa (= N/m² = MPa × 10⁶). 4) Hitung S = (r/c)² (μ N / P) dan cek kewajarannya (umumnya 0,01–2,0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Data bantalan: d = 50 mm (r = 25 mm), L = 50 mm, c = 0,050 mm (r/c = 500), W = 3.200 N, n = 1.490 rpm (N = 24,833 rps), dan μ = 25 cP = 0,025 Pa·s. Tekanan proyeksi P = 3.200 / (0,050 × 0,050) = 1,28 × 10⁶ Pa. Bilangan Sommerfeld S = 500² × (0,025 × 24,833 / 1,28 × 10⁶) = 250.000 × 4,8502 × 10⁻⁷ = 0,1213. Latihan: Hitung S jika μ turun menjadi 15 cP akibat kenaikan suhu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: hitungan S dengan asumsi viskositas rata-rata film μ diketahui; pencarian μ secara iteratif diulas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Subbab 5.A–5.C dan menjadi kunci masuk utama untuk seluruh grafik Raimondi–Boyd pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kelonggaran diametral c_d sebagai c pada suku (r/c)² (kesalahan faktor 4) atau memasukkan P dalam MPa sementara μ dalam Pa·s (kesalahan faktor 10⁶).</p>
</details>
<details>
<summary><h3>E. Bilangan Ocvirk vs. Bilangan Sommerfeld dan Konversi Antar-Notasi Literatur</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyelaraskan perbedaan notasi antar-buku teks (Shigley, Mott, Juvinall, dan ISO 7902) agar tidak terjadi kesalahan baca grafik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi definisi bilangan karakteristik bantalan antara notasi Shigley (S), Juvinall (S), dan ISO 7902 / DIN 31652 (So).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi S_Shigley = (r/c)²(μN/P); (2) definisi kebalikan pada standar DIN 31652 / ISO 7902-1: So = (P ψ²) / (η ω) = 1 / (2π S); (3) penggunaan c_d/d vs. c/r; (4) kewaspadaan saat membaca tabel dari sumber berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>S_Shigley = (r/c)² (μN/P); ω = 2πN; So_DIN = (P_m ψ²) / (η ω) = 1 / (2π S_Shigley), dengan ψ = c_d / d = c / r dan η = μ. Sumber: ISO 7902-1 (2020); Budynas & Nisbett (2020) Bab 12 §12-8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Selalu periksa definisi S di sumbu horizontal grafik atau header tabel sebelum membaca data. 2) Jika memakai literatur Eropa (DIN 31652 / ISO 7902), periksa apakah So berbanding terbalik dengan S_Shigley dan memakai kecepatan sudut ω (rad/s) alih-alih putaran N (rps). 3) Konversi: So_DIN = 1 / (2π S_Shigley).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S_Shigley = 0,1213 (dari contoh Subbab 5.D), nilai bilangan Sommerfeld menurut konvensi DIN 31652 / ISO 7902 adalah So_DIN = 1 / (2π × 0,1213) = 1 / 0,7622 = 1,312. Perhatikan bahwa makin besar beban W, S_Shigley makin kecil sementara So_DIN makin besar. Latihan: Konversi So_DIN = 2,50 ke nilai S_Shigley.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: konversi notasi tak berdimensi antar-standar; pembacaan nilai kinerja perancangan tetap memakai S_Shigley pada Bab 6–8.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dan menjamin konsistensi pembacaan kurva Raimondi–Boyd pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai So dari standar DIN 31652 lalu memasukkannya langsung ke grafik Raimondi–Boyd yang berskala S_Shigley tanpa membalik dan membagi 2π.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Kurva dan Tabel Raimondi–Boyd: Eksentrisitas, Tebal Film Minimum, dan Tekanan Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan penggunaan solusi numerik Raimondi dan Boyd (1958) untuk tentukan parameter desain utama bantalan jurnal penuh 360° pada rasio L/D standar (∞, 1, 1/2, 1/4).</p>
<details>
<summary><h3>A. Pembacaan Variabel Tebal Film Minimum (h_0/c) dan Rasio Eksentrisitas (ε)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara tentukan tebal film minimum h_0 dan posisi eksentrisitas jurnal dari Bilangan Sommerfeld S.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca atau menginterpolasi nilai h_0/c dan ε dari tabel/kurva Raimondi–Boyd untuk L/D = 1, 1/2, dan 1/4 serta menghitung h_0.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) hubungan identitas h_0/c = 1 − ε; (2) struktur Tabel 12-1 Shigley (data numerik Raimondi–Boyd); (3) tren penurunan h_0/c saat S mengecil atau L/D mengecil; (4) pemeriksaan kecukupan h_0 atas batas minimum desain.</p>
<h4>Definisi &amp; notasi</h4>
<p>h_0 = c × (h_0 / c); ε = 1 − (h_0 / c). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Tabel 12-1 & Gbr. 12-16; Raimondi & Boyd (1958).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung S dan pilih kurva L/D yang sesuai. 2) Baca nilai (h_0/c) dan ε pada S itu (perhatikan skala logaritmik grafik di S lebih dari 0,01 dan linear di S ≤ 0,01). 3) Hitung h_0 = c × (h_0/c). 4) Bandingkan h_0 dengan syarat aman minimum (umumnya ≥ 10–20 µm tergantung kekasaran dan ukuran poros).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bantalan dengan L/D = 1, c = 0,050 mm (50 µm), dan S = 0,121 (sesuai data Subbab 5.D), pembacaan grafik/tabel Raimondi–Boyd memberi h_0/c = 0,40 dan ε = 0,60. tebal film minimum h_0 = 0,40 × 50 µm = 20,0 µm. Jika L/D dikurangi menjadi 1/2 pada S serupa (0,121), h_0/c turun drastis mendekati 0,21 (h_0 ≈ 10,5 µm). Latihan: Tentukan h_0 jika L/D = 1, c = 45 µm, dan S = 0,264 (dimana h_0/c = 0,60).</p>
<h4>Batas Cakupan</h4>
<p>Fokus: bantalan penuh 360° dengan L/D diskret (1, 1/2, 1/4); teknik interpolasi untuk L/D antara (misal L/D = 0,75) diulas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan nilai S dari Bab 5 dan menyiapkan nilai ε untuk membaca variabel gesek pada Subbab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Membaca sumbu S secara linear di daerah logaritmik (misal menganggap 0,2 berada di tengah antara 0,1 dan 1,0), hingga pembacaan h_0/c meleset jauh.</p>
</details>
<details>
<summary><h3>B. Variabel Koefisien Gesek (r/c)f, Torsi Gesek, dan Daya Hilang Aktual</h3></summary>
<p><strong>Catatan:</strong> Membahas penentuan koefisien gesek aktual f pada jurnal eksentris melalui variabel gesek tak berdimensi (r/c)f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung koefisien gesek f, torsi gesek T_f, dan daya hilang panas H_f saat hidrodinamik penuh berbeban.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi variabel gesek (r/c)f pada grafik Raimondi–Boyd; (2) perbedaan dengan Petroff pada S rendah akibat komponen tekanan eksentrisitas; (3) hitungan T_f = f W r dan H_f = 2π N T_f; (4) verifikasi laju pembuangan panas.</p>
<h4>Definisi &amp; notasi</h4>
<p>f = [(r/c)f] / (r/c); T_f = f W r (N·m); H_f = 2π N T_f (W). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-18 & Tabel 12-1; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Dari S dan L/D yang sama, baca variabel gesek (r/c)f dari grafik/tabel Raimondi–Boyd. 2) Bagi nilai itu dengan rasio (r/c) untuk memperoleh f. 3) Hitung torsi T_f = f W r dan daya gesek H_f = 2π N T_f. 4) Gunakan H_f sebagai laju pembangkitan panas pada analisis termal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan data Subbab 5.D (d = 50 mm, r = 0,025 m, L = 50 mm, c = 0,050 mm → r/c = 500, W = 3.200 N, N = 24,833 rps, S = 0,121, L/D = 1). Dari grafik Raimondi–Boyd terbaca (r/c)f = 3,22. Maka f = 3,22 / 500 = 0,00644. Torsi gesek T_f = 0,00644 × 3.200 × 0,025 = 0,5152 N·m, dan daya hilang panas H_f = 2π × 24,833 × 0,5152 = 80,4 W. Latihan: Bandingkan T_f ini dengan taksiran Petroff pada S = 0,121.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menghitung panas mekanik H_f yang timbul di film oli; neraca pendinginan untuk tentukan ΔT diulas di Bab 7 dan Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 6.A dan memberi nilai H_f untuk analisis temperatur Bab 7 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka yang terbaca dari grafik (yaitu 3,22) sebagai koefisien gesek f langsung tanpa membaginya dengan r/c, hingga nilai torsi menjadi 500 kali lebih besar.</p>
</details>
<details>
<summary><h3>C. Distribusi Tekanan Film, Tekanan Maksimum p_max, dan Letak θ_pmax</h3></summary>
<p><strong>Catatan:</strong> Membahas penentuan tekanan puncak fluida hidrodinamik p_max dan lokasinya di sekeliling bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung p_max dari rasio tekanan (P/p_max) Raimondi–Boyd dan memverifikasinya atas kekuatan tekan fatik material pelapis bantalan.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi rasio (P / p_max) sebagai fungsi S dan L/D; (2) hubungan p_max atas tekanan rata-rata P (umumnya p_max = 2–5 kali P); (3) posisi sudut puncak tekanan θ_pmax atas vektor beban W; (4) pentingnya p_max dalam mencegah fatik Babbitt.</p>
<h4>Definisi &amp; notasi</h4>
<p>p_max = P / (P / p_max) (MPa); θ_pmax = sudut posisi tekanan maksimum diukur dari arah beban/garis pusat. Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-21 & 12-22; Juvinall & Marshek (2020) Bab 13 §13.9.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca rasio (P / p_max) dan sudut θ_pmax pada nilai S dan L/D desain. 2) Hitung p_max = P / (P / p_max). 3) Pastikan p_max lebih kecil dari batas kekuatan lelah tekan material pelapis bantalan pada suhu kerja (misal Babbitt timah tipis ~10–14 MPa).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bantalan L/D = 1 dengan P = 1,28 MPa dan S = 0,121 (ε = 0,60), grafik Raimondi–Boyd memberi P/p_max = 0,413 dan θ_pmax ≈ 163° (dari garis pusat celah maksimum). Tekanan puncak film oli adalah p_max = 1,28 / 0,413 = 3,10 MPa, yaitu 2,42 kali lipat tekanan proyeksi rata-rata P. Nilai 3,10 MPa aman bagi lapisan Babbitt maupun perunggu. Latihan: Hitung p_max jika S turun ke 0,0446 (dimana P/p_max = 0,313) pada P = 2,50 MPa.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: tekanan puncak hidrodinamik film oli statis/tunak; hitungan umur lelah dinamis beban bolak-balik motor bakar berada di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 6.A–6.B dan menjadi masukan pemilihan material pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa tekanan proyeksi rata-rata P atas kekuatan luluh material bantalan tanpa menghitung p_max, hingga lapisan Babbitt mengalami retak fatik lokal di zona puncak tekanan.</p>
</details>
<details>
<summary><h3>D. Sudut Sikap φ dan Posisi Film Minimum serta Posisi Akhir Film (θ_p0)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini tentukan orientasi sudut posisi tebal film minimum (φ) dan posisi berakhirnya zona tekanan positif (θ_p0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan lokasi keliling titik celah tersempit h_0 dan batas akhir tekanan film untuk tentukan posisi alur/lubang pasok oli yang aman.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi sudut sikap φ antara garis kerja beban W dan garis hubung pusat bantalan–jurnal; (2) pergeseran φ mengecil saat beban bertambah (ε → 1); (3) sudut berakhirnya film tekanan θ_p0 saat Reynolds; (4) larangan menempatkan lubang oli pada busur bertekanan (0° s.d. θ_p0).</p>
<h4>Definisi &amp; notasi</h4>
<p>φ = posisi h_0 diukur searah putaran dari garis kerja beban W (°); zona tekanan aktif membentang hingga θ_p0. Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-17 & 12-22; Khonsari & Booser (2017) Bab 8 §8.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca sudut sikap φ dari kurva posisi tebal film minimum pada nilai S dan L/D desain. 2) Baca sudut akhir film θ_p0 dari kurva batas kavitasi. 3) Tandai sektor aman untuk penempatan lubang atau alur pasok oli (di luar zona tekanan utama, umumnya 90°–180° sebelum garis beban atau di sisi tak terbebani).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk L/D = 1 dan S = 0,121, kurva Raimondi–Boyd memberi φ = 50,5° searah putaran dari garis kerja beban W, dan sudut berakhirnya film θ_p0 = 194° dari garis pusat celah maksimum. Artinya, lubang masuk oli dilarang ditempatkan pada kuadran bawah searah beban, melainkan di sisi atas (sekitar 180° berlawanan arah beban). Latihan: Bagaimana perubahan φ jika putaran N berkurang setengahnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penentuan orientasi sudut pada beban searah konstan; bantalan dengan arah beban bolak-balik dibahas singkat pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri eksentris Subbab 5.A dengan desain sistem pasok oli pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Membuat lubang masuk oli tepat di bawah rumah bantalan (segaris dengan vektor beban gravitasi/radial) hingga tekanan hidrodinamik langsung bocor.</p>
</details>
<details>
<summary><h3>E. Evaluasi Batas Cacat dan Pembacaan Grafik Skala Campuran (Linear–Logaritmik)</h3></summary>
<p><strong>Catatan:</strong> Membahas teknik pembacaan presisi pada kurva Raimondi–Boyd di daerah S sangat kecil (S ≤ 0,01) serta batas penggunaan bantalan parsial 180° dan 120°.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca skala linear (0–0,01) dan logaritmik (lebih dari 0,01) tanpa salah baca serta menimbang parameter untuk bantalan parsial pada tabel Raimondi–Boyd.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) transisi skala sumbu-x pada S = 0,01 di grafik Shigley/Raimondi–Boyd; (2) pembacaan tabel untuk bantalan parsial θ = 180°, 120°, 60° (Tabel 12-1 lanjutan); (3) sensitivitas tinggi pada ε lebih dari 0,90; (4) keharusan memperbesar L, D, atau μ bila S kurang dari 0,02.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rentang linear grafik: 0 ≤ S ≤ 0,01; rentang logaritmik: 0,01 ≤ S ≤ 10; β = busur bantalan parsial (°). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-16 & Tabel 12-1; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa posisi S atas garis batas 0,01 pada grafik. 2) Jika S jatuh pada 0,02–0,04 (daerah batas tipis, ε ≈ 0,8–0,9), hindari desain di sini bila tidak ada jaminan filtrasi sangat halus dan kekakuan poros tinggi. 3) Untuk bantalan parsial, pastikan arah beban masuk dalam sektor β dengan margin sudut yang aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan L/D = 1 berbeban berat memberi S = 0,0188. Pada nilai S ini, tabel Raimondi–Boyd memperlihatkan ε = 0,90 hingga h_0/c = 0,10. Jika kelonggaran c = 40 µm, maka h_0 hanya 4,0 µm—terlalu tipis atas deformasi atau partikel kotoran. Perancang wajib menaikkan L/D, D, atau viskositas μ agar S naik ke ≥ 0,05. Latihan: Tentukan nilai h_0/c untuk bantalan parsial 180° pada L/D = 1 dan S = 0,121.</p>
<h4>Batas Cakupan</h4>
<p>Menutup rangkaian pembacaan grafik dasar Raimondi–Boyd; parameter laju aliran oli dan kenaikan suhu diulas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 dan mempersiapkan langkah hitungan aliran pelumas pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Merancang bantalan pada S kurang dari 0,01 tanpa menyadari bahwa grafik bagian kiri berskala linear (bukan logaritmik) dan film oli berada di ambang sentuhan logam.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Laju Aliran Pelumas, Aliran Samping, dan Rasio Kebocoran Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan debit oli masuk ke zona tekanan (Q) dan debit oli yang bocor keluar dari kedua sisi aksial bantalan (Q_s) beserta kaitannya dengan kenaikan temperatur oli.</p>
<details>
<summary><h3>A. Variabel Aliran Masuk Q/(r c N L) pada Grafik Raimondi–Boyd</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung debit total oli Q yang dipompa oleh putaran jurnal memasuki zona beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju aliran volume Q (m³/s dan L/menit) dari variabel aliran tak berdimensi Q/(r c N L).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi variabel aliran q_v = Q / (r c N L); (2) pengaruh eksentrisitas ε atas kenaikan Q/(r c N L); (3) konversi m³/s ke liter/menit (× 60.000); (4) arti fisik debit minimum yang harus tersedia di celah masuk.</p>
<h4>Definisi &amp; notasi</h4>
<p>Q = [Q / (r c N L)] × r c N L (m³/s); Q_Lpm = Q × 60.000 (L/menit). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-19; Juvinall & Marshek (2020) Bab 13 §13.9.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca nilai Q/(r c N L) pada S dan L/D tepat dari kurva Raimondi–Boyd. 2) Hitung produk (r c N L) dengan seluruh panjang dalam meter dan N dalam rps. 3) Kalikan untuk memperoleh Q (m³/s), lalu konversi ke L/menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan data L/D = 1, S = 0,121 (r = 0,025 m, c = 5,0 × 10⁻⁵ m, N = 24,833 rps, L = 0,050 m). Variabel aliran terbaca Q/(r c N L) = 4,33. Maka Q = 4,33 × (0,025 × 5,0 × 10⁻⁵ × 24,833 × 0,050) = 4,33 × 1,5521 × 10⁻⁶ = 6,72 × 10⁻⁶ m³/s = 0,403 L/menit. Latihan: Hitung Q dalam L/menit jika putaran N dinaikkan menjadi 30 rps dengan variabel aliran 4,05.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menghitung aliran masuk hidrodinamik akibat gerak jurnal (drag flow); tambahan aliran akibat tekanan pompa luar pada alur oli dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari pembacaan S pada Bab 6 dan menuju Subbab 7.B soal rasio aliran samping Q_s/Q.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan r, c, dan L dalam milimeter lalu mengalikan langsung dengan hasil konversi m³/s ke L/menit, yang mengacaukan debit hingga orde 10⁹.</p>
</details>
<details>
<summary><h3>B. Rasio Aliran Samping Q_s/Q dan Aliran Sirkulasi Internal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memisahkan debit total Q menjadi oli yang keluar melalui kedua tepi bantalan (Q_s) dan oli yang bersirkulasi ulang dalam celah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju kebocoran sisi Q_s dan aliran resirkulasi Q_r = Q − Q_s serta memahami perannya dalam pendinginan bantalan.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi rasio Q_s / Q sebagai fungsi S dan L/D; (2) mengapa Q_s / Q membesar saat L/D mengecil atau beban bertambah (ε naik); (3) kebutuhan kapasitas pompa pasok minimum ≥ Q_s; (4) aliran balik Q_r yang membawa panas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Q_s = (Q_s / Q) × Q (m³/s); Q_r = Q − Q_s (m³/s). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-20; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca rasio (Q_s / Q) pada kurva Raimondi–Boyd sesuai S dan L/D desain. 2) Hitung debit bocor sisi Q_s = (Q_s / Q) × Q. 3) Hitung aliran resirkulasi Q_r = Q − Q_s. 4) Tetapkan Q_s sebagai laju minimum oli segar yang harus menggantikan kebocoran di kedua tepi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kondisi L/D = 1 dan S = 0,121 (Q = 6,72 × 10⁻⁶ m³/s), grafik Raimondi–Boyd memberi Q_s/Q = 0,68. Jadi, aliran keluar samping Q_s = 0,68 × 6,72 × 10⁻⁶ = 4,57 × 10⁻⁶ m³/s (0,274 L/menit), sementara sisanya Q_r = 0,32 × 6,72 × 10⁻⁶ = 2,15 × 10⁻⁶ m³/s ikut berputar kembali dalam selongsong. Latihan: Jika L/D = 0,5 dan S = 0,121 memberi Q_s/Q = 0,88, berapa persen oli yang resirkulasi?</p>
<h4>Batas Cakupan</h4>
<p>Untuk bantalan tanpa alur keliling di tengah; penambahan alur keliling mengubah panjang efektif menjadi dua bantalan paralel (Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan menjadi kunci neraca entalpi oli pada Subbab 7.C.</p>
<h4>Kesalahan umum</h4>
<p>Merancang kapasitas pompa pelumas lebih kecil dari Q_s, yang memicu bantalan kekurangan oli (oil starvation) dan penipisan film secara tiba-tiba.</p>
</details>
<details>
<summary><h3>C. Kenaikan Temperatur Oli ΔT dan Asumsi Keseimbangan Entalpi Penuh</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan kenaikan suhu oli ΔT = T_out − T_in dari kesetimbangan antara panas gesekan H_f dan kapasitas kalor aliran keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung ΔT oli dan temperatur rata-rata film T_avg = T_in + ΔT/2 saat semua panas terbawa oleh aliran oli.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) sifat termal oli mineral (ρ ≈ 850–860 kg/m³, c_p ≈ 1.750–2.000 J/(kg·°C)); (2) debit efektif pembawa panas Q_eff = Q − Q_s/2; (3) rumus kenaikan suhu ΔT = H_f / (ρ c_p Q_eff); (4) definisi T_avg dan T_max ≈ T_in + ΔT.</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔT = H_f / [ρ c_p Q (1 − 0,5 Q_s/Q)] (°C); T_avg = T_in + ΔT / 2 (°C); T_max = T_in + ΔT (°C). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Pers. (12-12)–(12-14); Khonsari & Booser (2017) Bab 8 §8.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya gesek H_f (W) dan debit Q (m³/s) serta rasio Q_s/Q. 2) Hitung Q_eff = Q (1 − 0,5 Q_s/Q). 3) Hitung ΔT = H_f / (ρ c_p Q_eff). 4) Tentukan T_avg = T_in + ΔT/2 dan bandingkan viskositas μ(T_avg) dengan asumsi awal μ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari contoh Bab 6 dan 7 (H_f = 80,4 W, Q = 6,72 × 10⁻⁶ m³/s, Q_s/Q = 0,68), dengan ρ = 850 kg/m³ dan c_p = 1.850 J/(kg·°C), didapat Q_eff = 6,72 × 10⁻⁶ × (1 − 0,34) = 4,435 × 10⁻⁶ m³/s. Kenaikan suhu ΔT = 80,4 / (850 × 1.850 × 4,435 × 10⁻⁶) = 80,4 / 6,974 = 11,53 °C. Jika T_in = 50 °C, maka T_avg = 55,8 °C dan T_max = 61,5 °C. Latihan: Hitung ΔT jika H_f naik menjadi 120 W pada debit yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan seluruh panas H_f dibawa keluar oleh aliran oli (cocok untuk bantalan berumpan tekanan); disipasi panas rumah bantalan swasirkulasi dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan hasil H_f (Bab 6) dan Q, Q_s (Subbab 7.A–7.B) menuju grafik ΔT tak berdimensi (Subbab 7.D).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Q saja (atau Q_s saja) dalam penyebut rumus ΔT tanpa faktor (1 − 0,5 Q_s/Q), yang menyimpangkan ΔT hingga 30–40%.</p>
</details>
<details>
<summary><h3>D. Variabel Kenaikan Temperatur Tak Berdimensi (ρ c ΔT / P) Raimondi–Boyd</h3></summary>
<p><strong>Catatan:</strong> Menyajikan cara cepat tentukan ΔT dari grafik/tabel Raimondi–Boyd tanpa menghitung H_f dan Q secara terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca variabel suhu tak berdimensi (J ρ c_p ΔT / P atau ρ c_p ΔT / P dalam SI) dan mengonversinya menjadi ΔT dalam °C.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) penurunan variabel suhu tak berdimensi dari H_f dan Q_eff; (2) variasi nilai (ρ c_p ΔT / P) sebagai fungsi S dan L/D; (3) batasan suhu maksimum keluar oli (~90–120 °C untuk mencegah oksidasi); (4) verifikasi silang atas rumus langsung Subbab 7.C.</p>
<h4>Definisi &amp; notasi</h4>
<p>(ρ c_p ΔT / P) = [4π (r/c)f] / {[Q/(r c N L)] × (1 − 0,5 Q_s/Q)}; ΔT = [(ρ c_p ΔT / P) × P] / (ρ c_p). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-23 & Tabel 12-1; Hamrock dkk. (2004) Bab 8 §8.4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung tekanan proyeksi P (Pa). 2) Baca nilai (ρ c_p ΔT / P) dari Tabel 12-1 atau Gbr. 12-23 pada nilai S dan L/D. 3) Hitung ΔT = nilai_tabel × P / (ρ c_p). 4) Pastikan T_max ≤ 90–100 °C untuk oli mineral standar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk L/D = 1 dan S = 0,121, formula variabel suhu memberi (ρ c_p ΔT / P) = 4π(3,22) / [4,33 × (1 − 0,34)] = 40,464 / 2,8578 = 14,16. Dengan P = 1,28 × 10⁶ Pa, ρ = 850 kg/m³, dan c_p = 1.850 J/(kg·°C), didapat ΔT = (14,16 × 1,28 × 10⁶) / (850 × 1.850) = 18,125 × 10⁶ / 1,5725 × 10⁶ = 11,53 °C—identik dengan hasil Subbab 7.C. Latihan: Hitung ΔT jika P dinaikkan ke 2,0 MPa pada S tetap.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku saat adiabatik (seluruh panas dibawa oli); tidak memasukkan kehilangan panas konveksi ke udara sekitar.</p>
<h4>Keterkaitan</h4>
<p>Memvalidasi Subbab 7.C dan menyiapkan metode iterasi suhu–viskositas pada Subbab 7.E dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memasukkan konstanta konversi termal J (778 ft·lbf/Btu) saat memakai grafik versi satuan Imperial, atau salah memasukkan P dalam MPa saat memakai satuan SI.</p>
</details>
<details>
<summary><h3>E. Iterasi Suhu–Viskositas (T_avg vs. μ) pada Aliran Pelumas Tunak</h3></summary>
<p><strong>Catatan:</strong> Membahas prosedur iterasi konvergen untuk menemukan temperatur film rata-rata T_avg dan viskositas aktual μ secara simultan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan 2–3 siklus iterasi untuk menyelaraskan T_avg asumsi dengan T_avg hitungan hingga selisih ≤ 1 °C.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) alasan mengapa μ bergantung pada T_avg sementara ΔT bergantung pada μ; (2) pemilihan tebakan awal T_avg,0 (misal T_in + 10 °C); (3) tabel iterasi T_avg → μ → S → ΔT → T_avg,baru; (4) kriteria berhenti |T_avg,baru − T_avg,lama| ≤ 1 °C.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_avg,(k+1) = T_in + 0,5 ΔT(μ(T_avg,k)); kriteria konvergensi: |T_avg,(k+1) − T_avg,k| ≤ 1,0 °C. Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Contoh 12-2; Juvinall & Marshek (2020) Bab 13 §13.13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan T_in dan tebakan awal T_avg,0. 2) Cari μ pada T_avg,0 dari kurva Walther (Bab 2). 3) Hitung S, baca variabel gesek/suhu, dan hitung ΔT. 4) Hitung T_avg,hitung = T_in + ΔT/2. 5) Jika selisih lebih dari 1 °C, ambil nilai rata-rata (T_avg,0 + T_avg,hitung)/2 sebagai tebakan lanjut dan ulangi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan berumpan oli masuk T_in = 50 °C dengan tebakan awal T_avg,0 = 60 °C (μ = 0,018 Pa·s) memberi ΔT = 10,0 °C, hingga T_avg,hitung = 50 + 5,0 = 55,0 °C. Karena selisih 5 °C, iterasi kedua memakai T_avg,1 = 57,0 °C (μ = 0,020 Pa·s) yang memberi ΔT = 11,2 °C dan T_avg,hitung = 55,6 °C. Pada T_avg,2 = 56,0 °C (μ = 0,0208 Pa·s), didapat ΔT = 11,6 °C → T_avg,hitung = 55,8 °C (selisih 0,2 °C, konvergen). Latihan: Jelaskan ke mana arah pergeseran T_avg jika tebakan awal terlalu rendah.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: iterasi suhu–viskositas dengan T_in tetap (bantalan pendinginan oli sirkulasi); pencarian T_sump pada rumah bantalan swasirkulasi dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dan menjadi dasar metode desain untuk rasio L/D tak standar pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah satu kali hitung meski T_avg hasil berbeda 15 °C dari T_avg asumsi awal, hingga nilai h_0 dan f aktual jauh menyimpang.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Interpolasi Rasio L/D Antara dan Titik Kerja Optimum Bantalan Jurnal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan metode interpolasi Raimondi–Boyd untuk rasio L/D non-standar (selain ∞, 1, 1/2, 1/4) serta penentuan zona kerja optimum antara gesekan minimum dan tebal film maksimum.</p>
<details>
<summary><h3>A. Persamaan Interpolasi Kuadratik Raimondi–Boyd untuk L/D Antara</h3></summary>
<p><strong>Catatan:</strong> Menyajikan rumus interpolasi polinomial orde-3 empat titik yang dirumuskan Raimondi dan Boyd untuk nilai L/D antara 0,25 hingga ∞.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung parameter tak berdimensi y pada sembarang L/D (misalnya 0,75 atau 0,60) memakai persamaan interpolasi empat titik Raimondi–Boyd.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) transformasi variabel x = D/L = 1/(L/D) dengan empat titik baku x = 0 (L/D=∞), 1 (L/D=1), 2 (L/D=1/2), 4 (L/D=1/4); (2) bentuk rumus interpolasi Lagrange/Raimondi–Boyd; (3) parameter y yang dapat diinterpolasi (h_0/c, (r/c)f, Q/(rcNL), Q_s/Q, P/p_max).</p>
<h4>Definisi &amp; notasi</h4>
<p>y = (1 / (L/D)³) × [ −(1/8)(1 − L/D)(1 − 2 L/D)(1 − 4 L/D) y_∞ + (1/3)(1 − 2 L/D)(1 − 4 L/D) y_1 − (1/4)(1 − L/D)(1 − 4 L/D) y_1/2 + (1/24)(1 − L/D)(1 − 2 L/D) y_1/4 ]. Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Pers. (12-16); Raimondi & Boyd (1958).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung S dan pilih L/D target (misal L/D = 0,75). 2) Baca keempat nilai y_∞, y_1, y_1/2, y_1/4 pada S itu dari Tabel 12-1. 3) Substitusikan L/D dan keempat nilai y ke Pers. (12-16). 4) Cek kewajaran: hasil y harus berada antara y_1 dan y_1/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S = 0,20 dan L/D target = 0,75, misalkan dari tabel Raimondi–Boyd pada S = 0,20 diketahui y = h_0/c: y_∞ = 0,68, y_1 = 0,52, y_1/2 = 0,30, y_1/4 = 0,14. Menggunakan Pers. (12-16) untuk L/D = 0,75: suku-1 = −(1/8)(0,25)(−0,5)(−2)(0,68) = −0,02125; suku-2 = (1/3)(−0,5)(−2)(0,52) = 0,17333; suku-3 = −(1/4)(0,25)(−2)(0,30) = 0,03750; suku-4 = (1/24)(0,25)(−0,5)(0,14) = −0,00073. Jumlah kurung = 0,18885; dibagi 0,75³ (0,421875) memberi h_0/c = 0,448. Latihan: Interpolasi (r/c)f pada L/D = 0,75 jika y_∞ = 4,90, y_1 = 4,70, y_1/2 = 5,40, y_1/4 = 7,20.</p>
<h4>Batas Cakupan</h4>
<p>Akurat untuk 0,25 ≤ L/D ≤ 1,5; di luar rentang L/D kurang dari 0,25 gunakan teori bantalan pendek Ocvirk.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan data diskret Bab 6–7 dengan dimensi L/D praktis pada desain nyata.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan interpolasi linear sederhana langsung atas L/D (terutama antara L/D = ∞ dan L/D = 1), padahal variasi atas L/D sangat non-linear.</p>
</details>
<details>
<summary><h3>B. Interpolasi Berbasis Kebalikan (D/L) dan Kapan Interpolasi Linear Cukup Memadai</h3></summary>
<p><strong>Catatan:</strong> Menimbang interpolasi polinomial 4-titik atas interpolasi linear berbasis D/L pada rentang sempit 0,5 ≤ L/D ≤ 1,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menilai galat interpolasi linear atas D/L dibandingkan rumus Raimondi–Boyd untuk mempercepat pengecekan awal.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) pemetaan x = D/L (x = 1 untuk L/D=1, x = 2 untuk L/D=0,5); (2) perbandingan nilai h_0/c dan Q_s/Q antara interpolasi linear D/L vs. kubik; (3) batas galat kurang dari 3–5% pada rentang 0,5 ≤ L/D ≤ 1,0.</p>
<h4>Definisi &amp; notasi</h4>
<p>y_lin(D/L) = y_1 + [(D/L − 1) / (2 − 1)] × (y_1/2 − y_1) untuk 1 ≤ D/L ≤ 2. Sumber: Khonsari & Booser (2017) Bab 8 §8.3; Juvinall & Marshek (2020) Bab 13 §13.9.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung x = D/L untuk L/D antara 0,5 dan 1,0 (misal L/D = 0,75 → x = 1,333). 2) Hitung taksiran linear y_lin = y_1 + (x − 1)(y_1/2 − y_1). 3) Gunakan y_lin untuk iterasi awal suhu, lalu jalankan rumus kubik Subbab 8.A pada tahap verifikasi akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menggunakan data Subbab 8.A (y_1 = 0,52, y_1/2 = 0,30) untuk L/D = 0,75 (D/L = 1,333): interpolasi linear berbasis D/L memberi h_0/c = 0,52 + (1,333 − 1)(0,30 − 0,52) = 0,52 − 0,073 = 0,447, sangat dekat dengan hasil kubik 0,448 (selisih hanya 0,2%). Sebaliknya, interpolasi linear atas L/D langsung memberi 0,410 (galat 8,5%). Latihan: Hitung y_lin untuk L/D = 0,60 (D/L = 1,667).</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk taksiran cepat pada interval 0,5 ≤ L/D ≤ 1,0; tidak berlaku untuk interval L/D lebih dari 1 hingga ∞.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 8.A dan menuju Subbab 8.C soal zona optimum desain.</p>
<h4>Kesalahan umum</h4>
<p>Menginterpolasi secara linear antara L/D = 1 dan L/D = ∞ karena ∞ tidak dapat dimasukkan secara numerik tanpa membalik menjadi D/L = 0.</p>
</details>
<details>
<summary><h3>C. Zona Optimum Operasi: Kompromi Gesekan Minimum vs. Beban Maksimum</h3></summary>
<p><strong>Catatan:</strong> Membahas daerah arsiran optimum pada grafik tebal film minimum Raimondi–Boyd yang menyeimbangkan kapasitas beban dan rugi gesek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan batas kelonggaran radial optimum c_opt untuk suatu beban W, putaran N, dan viskositas μ agar bantalan berada di zona optimum.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi dua batas zona optimum pada grafik h_0/c Raimondi–Boyd (batas kiri = beban maksimum, batas kanan = gesekan minimum); (2) nilai S_opt dan ε_opt untuk L/D = 1 (~S = 0,07–0,22, ε = 0,45–0,70); (3) cara memilih c dari S_opt.</p>
<h4>Definisi &amp; notasi</h4>
<p>c_opt = r × √[ (μ N) / (P × S_opt) ]; untuk L/D = 1, zona optimum berada pada 0,07 ≤ S ≤ 0,22 (0,30 ≤ h_0/c ≤ 0,55). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8 Gbr. 12-16; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan L/D desain (misal 1,0) dan baca rentang S_opt pada zona arsiran grafik h_0/c. 2) Pilih S target di tengah zona optimum (misal S_opt ≈ 0,12 untuk L/D = 1 atau S_opt ≈ 0,20 untuk L/D = 0,5). 3) Hitung kelonggaran desain c = r √[(μN)/(P S_opt)]. 4) Periksa apakah c/r berada di rentang 0,001–0,002.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan L/D = 1 dengan d = 60 mm (r = 30 mm), P = 1,50 MPa, N = 25 rps, dan μ = 0,022 Pa·s dirancang pada titik tengah zona optimum S_opt = 0,12. Nilai (r/c)² = S_opt × P / (μN) = 0,12 × 1,50 × 10⁶ / (0,022 × 25) = 180.000 / 0,55 = 327.273, hingga r/c = 572,1 dan c_opt = 30 / 572,1 = 0,0524 mm = 52,4 µm. Latihan: Hitung rentang c jika S_opt diambil di batas 0,07 dan 0,22.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi optimasi saat beban tunak tunggal; jika mesin bekerja pada rentang kecepatan lebar, cek S pada kecepatan terendah dan tertinggi.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari grafik h_0/c Bab 6 dan menuju Subbab 8.D soal pengaruh perubahan kelonggaran.</p>
<h4>Kesalahan umum</h4>
<p>Memilih c terlalu besar hingga S sangat kecil demi meniru batas beban maksimum tanpa menyisakan margin untuk keausan awal maupun pemuaian termal.</p>
</details>
<details>
<summary><h3>D. Kurva Optimasi Kelonggaran Radial c atas T_max, h_0, dan H_f</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengajarkan metode plot parametrik kinerja bantalan (h_0, Q, ΔT, H_f) sebagai fungsi variasi kelonggaran c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi trade-off sensitivitas ketika c bervariasi dalam pita toleransi manufaktur [c_min, c_max].</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) perilaku h_0 mencapai puncak lalu turun saat c membesar terus-menerus; (2) perilaku H_f turun monoton saat c membesar; (3) perilaku Q naik monoton saat c membesar hingga ΔT menurun; (4) penentuan jendela toleransi c aman di kedua ujung.</p>
<h4>Definisi &amp; notasi</h4>
<p>h_0(c) = c × f_h(S(c)); syarat desain: min(h_0(c_min), h_0(c_max)) ≥ h_izin dan T_max(c_min) ≤ T_izin. Sumber: Budynas & Nisbett (2020) Bab 12 §12-10 Gbr. 12-27; Khonsari & Booser (2017) Bab 8 §8.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kinerja pada minimal 3–5 nilai c dalam rentang toleransi (misal c_min, c_nom, c_max). 2) Catat bahwa c_min paling kritis atas kenaikan suhu ΔT dan rugi daya H_f, sementara c_max atau c_min dapat membatasi h_0. 3) Pilih toleransi lubang–poros agar kedua ujung [c_min, c_max] memenuhi batas izin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bantalan d = 60 mm, L = 60 mm, P = 1,5 MPa, N = 25 rps, T_in = 50 °C: pada c_min = 0,035 mm didapat h_0 = 18,5 µm dan T_max = 72 °C; pada c_nom = 0,050 mm didapat h_0 = 20,8 µm dan T_max = 61 °C; pada c_max = 0,070 mm didapat h_0 = 17,5 µm dan T_max = 55 °C. Terlihat puncak h_0 berada di sekitar c = 0,050 mm, dan seluruh pita 0,035–0,070 mm aman. Latihan: Mengapa T_max tertinggi selalu terjadi pada c_min?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: variasi kelonggaran c atas kinerja hidrodinamik; pemetaan ke kode toleransi ISO (H7/f7, H7/g6) dilakukan pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 8.C ke Subbab 8.E (keputusan ukuran D dan L) dan Bab 11 (toleransi ISO).</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa desain pada kelonggaran nominal c_nom dan melupakan kondisi terburuk c_min (panas berlebih) dan c_max (kebocoran besar/film menipis).</p>
</details>
<details>
<summary><h3>E. Prosedur Desain Sistematis Penentuan D, L, c, dan Grade Oli</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum algoritma desain terstruktur dari data masukan (W, n, d_poros) hingga spesifikasi lengkap bantalan hidrodinamik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun urutan keputusan desain tertutup untuk tentukan L, c, serta grade ISO VG oli pelumas.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) parameter tetap (W, n, diameter poros d dari syarat kekakuan/kekuatan); (2) variabel keputusan (L/D, c/r, ISO VG, T_in); (3) kriteria keberhasilan (h_0 ≥ h_min, T_max ≤ T_izin, p_max ≤ p_izin, Q_s terpenuhi); (4) alur penyesuaian bila salah satu kriteria gagal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria lolos desain: h_0 ≥ h_min_izin; T_max ≤ 90–100 °C; p_max ≤ p_fatik_material; S ∈ [0,04; 0,50]. Sumber: Juvinall & Marshek (2020) Bab 13 §13.13; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil d poros dan tentukan L/D = 0,5–1,0 hingga P ≤ P_izin. 2) Pilih oli awal (misal ISO VG 32 atau 46) dan T_in (40–55 °C). 3) Pilih c dari c/r = 0,001–0,0015 atau dari S_opt. 4) Jalankan iterasi suhu–viskositas (Subbab 7.E). 5) Uji h_0, T_max, p_max; jika gagal, naikkan viskositas atau perbesar L/D.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pompa sentrifugal punya d = 50 mm, W = 3.500 N, n = 1.450 rpm (N = 24,17 rps). Dipilih L/D = 1 (L = 50 mm, P = 1,40 MPa), c = 0,045 mm (r/c = 555,6), oli ISO VG 46 dengan T_in = 45 °C. Iterasi konvergen pada T_avg = 58 °C (μ = 0,019 Pa·s), memberi S = 0,101, h_0 = 16,6 µm, dan T_max = 71 °C. Semua kriteria desain terpenuhi. Latihan: Apa langkah penyesuaian tercepat jika h_0 ternyata kurang dari target?</p>
<h4>Batas Cakupan</h4>
<p>Menutup prosedur desain saat pelumas berumpan cukup; metode neraca panas rumah bantalan swasirkulasi diulas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dan menuju Bab 9 soal bantalan swasirkulasi tanpa pompa luar.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah diameter poros d sesuka hati demi menaikkan bilangan Sommerfeld tanpa memeriksa ulang tegangan lentur-torsi poros dan dimensi dudukan mesin.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Keseimbangan Termal Bantalan Swasirkulasi (Self-Contained Bearings)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bantalan luncur swasirkulasi (pelumasan cincin oli/oil-ring atau bak oli tanpa sirkuit pendingin luar), tempat panas gesekan dibuang ke udara melalui permukaan rumah bantalan.</p>
<details>
<summary><h3>A. Mekanisme Pendinginan Konveksi–Radiasi Rumah Bantalan dan Koefisien h_CR</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memodelkan laju pembuangan panas dari rumah bantalan (pillow block) ke udara sekitar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju pelepasan panas H_loss,rumah sebagai fungsi luas permukaan efektif rumah bantalan A_h dan beda suhu atas udara ambien T_∞.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) jalur perpindahan panas dari film oli → selongsong → rumah bantalan → udara luar; (2) koefisien gabungan konveksi–radiasi h_CR dalam W/(m²·°C); (3) pengaruh aliran udara sekitar (udara tenang vs. berhembus); (4) faktor koreksi suhu film rata-rata atas suhu rumah bantalan T_b.</p>
<h4>Definisi &amp; notasi</h4>
<p>H_dissipated = h_CR A_h (T_b − T_∞) (W); h_CR ≈ 11,4 W/(m²·°C) (udara tenang) hingga 15,3–33,5 W/(m²·°C) (udara bergerak). Sumber: Budynas & Nisbett (2020) Bab 12 §12-9 Pers. (12-17)–(12-20); Khonsari & Booser (2017) Bab 8 §8.6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan luas permukaan luar rumah bantalan A_h (m²) yang membuang panas secara efektif. 2) Pilih h_CR atas dasar kondisi ventilasi ruang (11,4 W/(m²·°C) untuk udara diam; 15,3 W/(m²·°C) untuk kondisi industri rata-rata; hingga 33,5 W/(m²·°C) jika terhembus kipas). 3) Hitung H_dissipated = h_CR A_h (T_b − T_∞).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah pillow-block bearing punya luas permukaan efektif A_h = 0,28 m² dan beroperasi di ruang mesin berventilasi sedang (h_CR = 15,3 W/(m²·°C)) dengan suhu ambien T_∞ = 30 °C. Jika suhu dinding rumah bantalan T_b mencapai 65 °C, maka panas yang dibuang ke udara adalah H_dissipated = 15,3 × 0,28 × (65 − 30) = 15,3 × 0,28 × 35 = 149,9 W. Latihan: Berapa suhu T_b jika panas gesekan mencapai 200 W pada udara tenang (h_CR = 11,4)?</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pemodelan perpindahan panas rumah bantalan memakai model lumped satu node dengan koefisien h_CR empiris Shigley; analisis CFD sirip pendingin di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan daya gesek H_f (Bab 6) dengan neraca energi tunak Subbab 9.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan seluruh panas H_f dibuang oleh aliran kebocoran oli saja pada bantalan bak oli (oil-bath) tanpa sirkulasi eksternal, memberi prediksi suhu jauh lebih rendah dari kenyataan.</p>
</details>
<details>
<summary><h3>B. Hubungan Temperatur Film Rata-Rata (T_f), Suhu Rumah (T_b), dan Suhu Bak Oli (T_s)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan persamaan empiris Shigley yang mengaitkan temperatur film oli rata-rata dengan temperatur dinding rumah bantalan dan bak oli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung temperatur kesetimbangan film oli T_f memakai persamaan keseimbangan energi (T_f − T_∞) = α_T (T_b − T_∞).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) gradien termal dari film oli ke rumah bantalan (T_f lebih dari T_b lebih dari T_∞); (2) konstanta desain α_T (α_T = 2 untuk pelumasan cincin oli atau bak oli penuh, α_T = 1 hingga 1,5 untuk dinding tipis/transfer baik); (3) penyusunan persamaan gabungan H_gen(T_f) = H_loss(T_f).</p>
<h4>Definisi &amp; notasi</h4>
<p>T_f − T_∞ = α_T (T_b − T_∞), dengan α_T = 2 untuk bantalan cincin oli (oil-ring/oil-bath); H_loss = h_CR A_h (T_f − T_∞) / α_T. Sumber: Budynas & Nisbett (2020) Bab 12 §12-9 Pers. (12-19)–(12-20); Norton (2020) Bab 11 §11.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan jenis pelumasan swasirkulasi (untuk oil-ring atau oil-bath, gunakan α_T = 2 sebagai pendekatan konservatif). 2) Nyatakan H_loss sebagai fungsi T_f: H_loss = h_CR A_h (T_f − T_∞) / α_T. 3) Tetapkan nilai T_∞ (umumnya 25–35 °C di ruang mesin tropis).</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan data Subbab 9.A (A_h = 0,28 m², h_CR = 15,3 W/(m²·°C), T_∞ = 30 °C) dengan pelumasan oil-ring (α_T = 2). Pada T_b = 65 °C, suhu film rata-rata diperkirakan T_f = 30 + 2(65 − 30) = 100 °C. Jika kondisi T_f = 100 °C ini memicu oksidasi oli terlalu cepat, maka A_h harus diperbesar atau dipasang pendingin udara paksa. Latihan: Hitung T_f jika h_CR ditingkatkan menjadi 25 W/(m²·°C) pada T_b = 60 °C.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan korelasi satu-parameter α_T standar Shigley; analisis perpindahan panas konduksi poros ke kopling diabaikan secara konservatif.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.A dan menjadi inti metode grafis/iterasi kesetimbangan pada Subbab 9.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan langsung T_f = T_b saat menghitung viskositas oli, padahal film oli dalam celah mikroskopis selalu jauh lebih panas daripada dinding luar rumah bantalan.</p>
</details>
<details>
<summary><h3>C. Penentuan Titik Kesetimbangan Termal dengan Metode Kurva H_gen vs. H_loss</h3></summary>
<p><strong>Catatan:</strong> Mengulas cara mencari temperatur operasi tunak T_f* sebagai perpotongan kurva pembangkitan panas H_gen(T_f) dan kurva pelepasan panas H_loss(T_f).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan temperatur kesetimbangan termal T_f* secara tabulasi/iteratif untuk menjamin operasi tunak yang aman.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) sifat kurva H_gen(T_f) yang menurun seiring naiknya T_f karena penurunan μ; (2) sifat kurva H_loss(T_f) yang naik linear atas (T_f − T_∞); (3) perpotongan tunggal yang stabil secara termal; (4) verifikasi h_0 pada titik perpotongan T_f*.</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik kesetimbangan T_f*: H_gen(T_f*) = H_loss(T_f*); di mana H_gen = 2π N T_f(μ(T_f*)) dan H_loss = h_CR A_h (T_f* − T_∞) / α_T. Sumber: Budynas & Nisbett (2020) Bab 12 §12-9 Contoh 12-4; Juvinall & Marshek (2020) Bab 13 §13.11.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih 3–4 titik uji T_f (misal 55 °C, 65 °C, 75 °C, 85 °C). 2) Pada setiap T_f, hitung μ(T_f), S, (r/c)f, f, dan H_gen. 3) Pada setiap T_f, hitung H_loss = h_CR A_h (T_f − T_∞)/α_T. 4) Cari T_f* tempat H_gen = H_loss lewat interpolasi atau plot, lalu verifikasi h_0 pada T_f*.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan oil-ring (A_h = 0,30 m², h_CR = 15,3, α_T = 2, T_∞ = 25 °C) dievaluasi pada dua suhu: pada T_f = 65 °C, H_gen = 115 W dan H_loss = 15,3 × 0,30 × (65 − 25)/2 = 91,8 W (H_gen lebih dari H_loss → suhu masih naik). Pada T_f = 75 °C, μ turun hingga H_gen = 98 W dan H_loss = 15,3 × 0,30 × (75 − 25)/2 = 114,8 W (H_gen kurang dari H_loss → suhu turun). Interpolasi linear memberi titik kesetimbangan T_f* = 65 + 10 × (115 − 91,8) / [(115 − 91,8) + (114,8 − 98)] = 65 + 10 × (23,2 / 40,0) = 70,8 °C. Latihan: Hitung T_b saat kesetimbangan T_f* = 70,8 °C.</p>
<h4>Batas Cakupan</h4>
<p>Untuk operasi putaran dan beban konstan hingga tercapai kondisi tunak (steady-state); transien pemanasan awal saat start-up tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Subbab 9.B dan menuju Subbab 9.D soal desain komponen cincin oli (oil ring).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap bantalan swasirkulasi beroperasi pada suhu rendah yang dipilih bebas (misal 50 °C) tanpa menghitung apakah luas rumah bantalan A_h benar-benar mampu membuang panasnya.</p>
</details>
<details>
<summary><h3>D. Pelumasan Cincin Oli (Oil-Ring), Rantai, dan Bantalan Bak Oli (Oil-Bath)</h3></summary>
<p><strong>Catatan:</strong> Membahas komponen mekanis pembawa oli pada bantalan swasirkulasi beserta batasan kecepatan linier jurnal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan rasio diameter cincin oli, kedalaman celup, dan batas kecepatan permukaan jurnal agar suplai oli tetap memadai.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) prinsip kerja oil ring yang bertumpu di puncak jurnal melalui celah selongsong; (2) rasio diameter cincin D_ring ≈ (1,5–2,0) d; (3) batas kecepatan keliling jurnal U untuk cincin oli (umumnya U ≤ 10–15 m/s sebelum slip atau cipratan berlebihan); (4) pemilihan tinggi level oli pada bak.</p>
<h4>Definisi &amp; notasi</h4>
<p>U = π d N (m/s); rasio D_ring / d = 1,5–2,0; kecepatan cincin v_ring kurang dari U akibat slip hidrodinamik. Sumber: Khonsari & Booser (2017) Bab 9 §9.2; Mott dkk. (2018) Bab 16 §16-8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kecepatan keliling jurnal U = π d N. 2) Jika U ≤ 12 m/s, oil ring tunggal/ganda cocok dipakai dengan D_ring = 1,6–2,0 d dan celah puncak selongsong selebar 1,2–1,5 kali lebar cincin. 3) Jika U lebih dari 15 m/s, ganti ke sistem berumpan tekanan (Bab 10) karena oil ring mengalami slip berat dan busa oli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros berdiameter d = 75 mm berputar pada 1.500 rpm (N = 25 rps). Kecepatan keliling U = π × 0,075 × 25 = 5,89 m/s (kurang dari 12 m/s), hingga sangat cocok memakai pelumasan oil ring. Dipilih cincin kuningan dengan diameter dalam D_ring = 1,75 × 75 = 131 mm (dibulatkan ke 130 mm) yang tercelup 10–15 mm di bak oli. Latihan: Pada putaran berapa rpm poros d = 75 mm mencapai batas U = 12 m/s?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: aturan desain mekanis pembawa oli swasirkulasi; hitungan hidraulik debit pompa luar diulas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 9.C dan menuju Subbab 9.E soal batas panas dan kipas/sirip pendingin.</p>
<h4>Kesalahan umum</h4>
<p>Memakai oil ring berdiameter terlalu besar pada rumah bantalan sempit hingga cincin menyentuh dinding bak atau bergetar hebat pada putaran tinggi.</p>
</details>
<details>
<summary><h3>E. Strategi Penurunan Suhu Operasi: Sirip Pendingin, Pendingin Udara, dan Alih ke Sirkulasi Paksa</h3></summary>
<p><strong>Catatan:</strong> Membahas opsi rekayasa bila temperatur kesetimbangan T_f* bantalan swasirkulasi melampaui batas izin oli (~85–95 °C).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi kapan cukup menambah sirip/kipas pada rumah bantalan dan kapan wajib beralih ke sistem pelumasan sirkulasi berpompa.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) ambang batas T_f* maksimum untuk umur oksidasi oli mineral; (2) efektivitas penambahan sirip pendingin (menambah A_h) dan kipas poros (menaikkan h_CR dari 15 ke 30 W/(m²·°C)); (3) opsi koil pendingin air di bak oli; (4) transisi wajib ke sistem berumpan tekanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>H_target = h_CR,baru × A_h,baru × (T_f,izin − T_∞) / α_T (W). Sumber: Budynas & Nisbett (2020) Bab 12 §12-9; Juvinall & Marshek (2020) Bab 13 §13.11.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika T_f* lebih dari 85–90 °C, hitung defisit pembuangan panas ΔH = H_gen(T_f,izin) − H_loss(T_f,izin). 2) Uji apakah menaikkan h_CR (hembusan kipas) atau A_h (sirip cor) dapat menutup ΔH. 3) Jika kapasitas panas masih kurang, rancang koil pendingin bak atau beralih ke sistem berumpan tekanan (Bab 10).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan oil-ring memberi H_gen = 280 W pada T_f,izin = 85 °C (T_∞ = 30 °C, α_T = 2), sementara rumah bantalan awal (A_h = 0,30 m², h_CR = 15,3) hanya membuang H_loss = 15,3 × 0,30 × (85 − 30)/2 = 126,2 W. Dengan memasang sirip pendingin (A_h naik ke 0,48 m²) dan kipas poros (h_CR naik ke 28 W/(m²·°C)), kemampuan buang panas naik menjadi 28 × 0,48 × 55/2 = 369,6 W (lebih dari 280 W), hingga desain terselamatkan tanpa pompa oli luar. Latihan: Berapa A_h minimum jika tanpa kipas (h_CR = 15,3) untuk membuang 280 W pada T_f = 85 °C?</p>
<h4>Batas Cakupan</h4>
<p>Membatasi analisis pada kelayakan termal tingkat sistem; perancangan rinci sistem berpompa diulas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dan menjadi pengantar logis menuju Bab 10 soal bantalan berumpan tekanan.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan grade viskositas oli (misal dari VG 46 ke VG 100) untuk mengatasi film tipis akibat panas berlebih pada bantalan swasirkulasi—yang justru memperbesar gesekan dan membuat suhu makin melonjak.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Bantalan Berumpan Tekanan (Pressure-Fed), Alur Oli, dan Lubang Pasok</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan desain bantalan yang mendapat pasokan oli bertekanan dari pompa eksternal, termasuk geometri alur keliling penuh maupun parsial, hitungan debit tekanan p_s, serta efek panjang efektif.</p>
<details>
<summary><h3>A. Bantalan dengan Alur Oli Keliling Penuh (360° Circumferential Groove)</h3></summary>
<p><strong>Catatan:</strong> Membahas efek mekanis pembelahan bantalan oleh alur oli keliling di bidang tengah atas kapasitas beban dan laju aliran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kapasitas beban dan debit aliran bocor pada bantalan beralur keliling 360° sebagai dua sub-bantalan paralel berpanjang L' = (L − w_g)/2.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) geometri alur keliling di tengah (lebar w_g, kedalaman d_g); (2) reduksi panjang efektif menjadi dua bantalan sejajar tiap panjang L' = (L − w_g)/2; (3) penurunan drastis L'/D yang menurunkan h_0 tetapi menggandakan kemampuan pendinginan; (4) rumus aliran masuk bertekanan p_s.</p>
<h4>Definisi &amp; notasi</h4>
<p>L' = (L − w_g) / 2; P' = W / (2 L' d); Q_s_alur = [π d c³ p_s / (3 μ L')] × (1 + 1,5 ε²). Sumber: Budynas & Nisbett (2020) Bab 12 §12-11 Pers. (12-21)–(12-26); Khonsari & Booser (2017) Bab 8 §8.7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kurangi lebar alur w_g dari total panjang L untuk memperoleh L' = (L − w_g)/2. 2) Hitung rasio L'/d (perhatikan bahwa L'/d menjadi kurang dari setengah L/d semula). 3) Hitung tekanan efektif P' = (W/2)/(L' d) dan gunakan grafik Raimondi–Boyd pada L'/d tersebut. 4) Hitung aliran sisi akibat tekanan pasok p_s dengan rumus Poiseuille eksentris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan berdiameter d = 60 mm (c = 0,045 mm) dan panjang total L = 60 mm diberi alur keliling tengah selebar w_g = 6 mm, memikul W = 6.480 N pada μ = 0,020 Pa·s, ε = 0,60, dan tekanan pasok p_s = 0,25 MPa = 2,5 × 10⁵ Pa. Panjang tiap paruh L' = (60 − 6)/2 = 27 mm (rasio L'/d = 0,45). Tekanan proyeksi naik dari 1,80 MPa menjadi P' = 3.240 / (27 × 60) = 2,00 MPa. Debit bocor akibat p_s adalah Q_s_alur = [π(0,060)(4,5×10⁻⁵)³(2,5×10⁵) / (3 × 0,020 × 0,027)] × (1 + 1,5×0,60²) = [4,295×10⁻⁹ / 1,62×10⁻³] × 1,54 = 4,08 × 10⁻⁶ m³/s (0,245 L/menit). Latihan: Hitung L'/d jika L = 50 mm dan w_g = 4 mm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: alur keliling 360° di tengah (umum pada bantalan utama mesin otomotif dengan pasokan lubang poros); alur aksial parsial diulas di Subbab 10.B.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan kebutuhan pendinginan dari Bab 9 dan menuju desain alur aksial Subbab 10.B.</p>
<h4>Kesalahan umum</h4>
<p>Hitung bilangan Sommerfeld dan Raimondi–Boyd memakai L total alih-alih L' tiap paruh saat terdapat alur keliling 360°, hingga tebal film h_0 ditaksir jauh terlalu tebal.</p>
</details>
<details>
<summary><h3>B. Lubang Pasok Tunggal dan Alur Aksial (Axial Oil Grooves) di Zona Tak Terbebani</h3></summary>
<p><strong>Catatan:</strong> Membahas desain lubang bor tunggal dan alur aksial untuk menyebarkan oli selebar L tanpa memotong zona beban bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan lokasi sudut, panjang aksial alur l_g, dan ukuran saluran masuk agar oli menyebar merata ke seluruh lebar L tanpa bocor ke tepi.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) syarat batas tepi land: alur aksial dilarang menembus ujung bantalan (sisakan land 0,10–0,15 L di tiap sisi); (2) penempatan pada busur tak terbebani (umumnya 180° dari arah beban atau pada belahan horizontal 90° untuk beban vertikal); (3) talang (chamfer) tepi alur agar tidak mengikis film oli.</p>
<h4>Definisi &amp; notasi</h4>
<p>l_g = (0,70 hingga 0,80) L; jarak tepi bebas land_tepi = (0,10 hingga 0,15) L; l_d = diameter lubang pasok. Sumber: Mott dkk. (2018) Bab 16 §16-7; ISO 7902-1 (2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan vektor arah beban W. 2) Tempatkan lubang/alur aksial pada zona tekanan nol/kavitasi (sekitar 90° atau 180° dari titik h_0). 3) Tetapkan panjang alur l_g ≤ 0,80 L agar tersisa land penahan bocor di kedua ujung. 4) Beri radius/chamfer halus pada tepi alur menghadap arah putaran jurnal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bantalan panjang L = 80 mm dan d = 80 mm dengan beban vertikal ke bawah pada belahan bawah, dibuat dua alur aksial di garis belahan horizontal (kiri dan kanan, ±90° dari garis beban). Panjang alur ditetapkan l_g = 0,75 × 80 = 60 mm, menyisakan land penahan selebar 10 mm di sisi kiri dan 10 mm di sisi kanan. Lebar alur dibuat 6 mm dengan kedalaman 2,5 mm. Latihan: Tentukan panjang maksimum alur aksial untuk bantalan L = 50 mm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: alur aksial pada bantalan beban searah; alur spiral atau alur ganda untuk beban berputar penuh berada di luar subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Menimbang alternatif alur aksial atas alur keliling penuh Subbab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Memanjangkan alur aksial hingga tembus ke kedua ujung bantalan, hingga oli bertekanan langsung menyembur keluar dari samping sebelum membangun film hidrodinamik.</p>
</details>
<details>
<summary><h3>C. Perhitungan Aliran Oli Akibat Tekanan Pasok p_s pada Lubang dan Alur Aksial</h3></summary>
<p><strong>Catatan:</strong> Memaparkan rumus perkiraan debit pasok Q_p untuk bantalan dengan lubang tunggal atau alur aksial bertekanan pompa p_s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju aliran pasok paksa Q_p serta mengombinasikannya ke dalam neraca suhu keluar oli T_out.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) rumus pendekatan aliran tekanan pada lubang/alur aksial (Budynas & Nisbett / Raimondi–Boyd); (2) ketergantungan kubik atas kelonggaran c³; (3) penentuan tekanan pompa p_s (umumnya 0,1–0,5 MPa); (4) hitungan kenaikan suhu ΔT pada aliran bertekanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Q_p ≈ [ (1,25 − 0,25 L/d) × p_s c³ / μ ] × f(ε, θ_g) (pendekatan desain praktis; lihat juga Q_s = Q_drag + Q_tekanan). Sumber: Budynas & Nisbett (2020) Bab 12 §12-11; Khonsari & Booser (2017) Bab 8 §8.7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan tekanan pasok p_s (umumnya 150–350 kPa / 1,5–3,5 bar). 2) Pastikan ukuran pompa memenuhi Q_pompa ≥ Q_s_total untuk seluruh bantalan pada manifold. 3) Hitung suhu keluar baru dengan memasukkan Q_total aktual dalam penyebut rumus panas H_f / (ρ c_p Q_total).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem pelumasan berumpan tekanan beroperasi pada p_s = 0,25 MPa dengan debit total terukur melalui bantalan Q_total = 0,65 L/menit = 1,083 × 10⁻⁵ m³/s. Jika daya gesek bantalan H_f = 160 W dengan ρ = 850 kg/m³ dan c_p = 1.850 J/(kg·°C), maka kenaikan suhu oli ΔT = 160 / (850 × 1.850 × 1,083 × 10⁻⁵) = 160 / 17,03 = 9,39 °C. Latihan: Jika p_s dinaikkan hingga Q_total menjadi 0,90 L/menit, berapakah ΔT yang baru?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: hubungan debit paksa Q_p dan pendinginan oli; pemilihan jenis pompa roda gigi dan katup pelepas diulas di buku sistem hidrolik/pelumasan terpisah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 10.A–10.B dan mendasari desain sirkuit pendingin Subbab 10.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan ketergantungan debit bocor atas pangkat tiga kelonggaran (c³): jika celah bantalan aus dua kali lipat, debit bocor melonjak 8 kali lipat hingga tekanan manifold oli anjlok.</p>
</details>
<details>
<summary><h3>D. Sirkuit Pelumasan Eksternal: Tangki, Pompa, Penukar Kalor, dan Filtrasi</h3></summary>
<p><strong>Catatan:</strong> Membahas persyaratan sistem pendukung pelumasan bertekanan atas ukuran partikel kotoran dan kapasitas penukar kalor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan tingkat kehalusan saringan (mikron rating) atas dasar tebal film minimum h_0 serta tentukan kapasitas penukar kalor oli.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) aturan emas ukuran pori filter atas tebal film minimum (rating filter ≤ 0,25–0,50 h_0); (2) kapasitas beban panas total penukar kalor Σ H_f + faktor keamanan; (3) volume tangki penampung (residence time 3–5 menit) untuk pelepasan gelembung udara.</p>
<h4>Definisi &amp; notasi</h4>
<p>d_filter_abs ≤ 0,5 h_0 (µm); V_tangki = t_res × Q_total (L), dengan t_res = 3–5 menit; Q_cooler = Σ H_f × 1,25 (W). Sumber: Khonsari & Booser (2017) Bab 9 §9.4; Stachowiak & Batchelor (2014) Bab 16 §16.4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil nilai h_0 terkecil dari seluruh bantalan di sirkuit. 2) Tetapkan rating filter absolut β_x ≥ 200 dengan ukuran x ≤ 0,5 h_0 (umumnya 5–25 µm). 3) Hitung kapasitas tangki V_tangki = 4 × ΣQ_total (dalam L/menit). 4) Rancang penukar kalor untuk membuang 1,25 × ΣH_f agar T_in terjaga konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah mesin dengan 4 bantalan identik tiap punya h_0 = 18 µm, H_f = 220 W, dan kebutuhan aliran 0,80 L/menit (total ΣQ = 3,20 L/menit). Ukuran saringan absolut harus ≤ 0,5 × 18 = 9 µm (dipilih filter β_6 ≥ 200 atau 10 µm nominal). Volume tangki minimum = 4 × 3,20 = 12,8 L (dipilih 15 L), dan kapasitas penukar kalor = 1,25 × (4 × 220) = 1.100 W. Latihan: Tentukan ukuran filter absolut jika h_0 = 12 µm.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi spesifikasi komponen eksternal pada syarat batas bagi keandalan bantalan (filtrasi, volume tangki, beban kalor).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan hitungan H_f dan h_0 ke keandalan jangka panjang serta Subbab 10.E soal start-up dan shutdown.</p>
<h4>Kesalahan umum</h4>
<p>Memasang filter kasar 40 µm pada bantalan berkecepatan tinggi dengan h_0 = 15 µm, yang membiarkan partikel abrasif 20–35 µm menggores lunak lapisan Babbitt dan jurnal.</p>
</details>
<details>
<summary><h3>E. Perlindungan Start-Up, Pre-Lubrication, dan Katup Penahan Balik (Check Valve)</h3></summary>
<p><strong>Catatan:</strong> Membahas risiko keausan sesaat pada fase start-up ketika kecepatan masih rendah dan tekanan pompa belum penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan kapan sistem perlu pompa pre-lubrikasi (pre-lube) atau akumulator hidraulik sebelum poros mulai berputar.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) waktu tunda pembentukan film hidrodinamik saat start; (2) beban awal statis P_start vs. kecepatan angkat (lift-off speed) n_lift; (3) penggunaan pompa pre-lube listrik pada mesin berat (turbin, kompresor besar); (4) fungsi check valve agar saluran tidak kosong saat mesin mati.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_start = W / (L × d); kecepatan transisi lift-off N_lift kira-kira pada λ = h_0 / σ_q ≈ 2–3. Sumber: Hamrock dkk. (2004) Bab 8 §8.5; Khonsari & Booser (2017) Bab 9 §9.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung beban statis P_start saat poros diam. 2) Jika P_start lebih dari 1,5 MPa pada mesin berat atau poros turbin dengan inersia besar, wajib tambahkan sistem jacking oil hidrostatik atau pre-lube pump yang bekerja 30–60 detik sebelum motor utama menyala. 3) Pasang check valve sedekat mungkin dengan rumah bantalan agar jalur tetap terisi oli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rotor turbin uap berdiameter d = 150 mm dan panjang L = 120 mm menumpu massa 3.600 kg (W = 35.316 N). Tekanan statis diam P_start = 35.316 / (120 × 150) = 1,96 MPa (lebih dari 1,5 MPa). Tanpa sistem pre-lube/jacking, start-up berulang akan menggerus lapisan Babbitt di kuadran bawah; dipasang pompa pre-lube bertekanan 0,30 MPa sebelum pemutar poros (turning gear) aktif. Latihan: Mengapa check valve harus dipasang dekat bantalan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: proteksi suplai oli saat transien start/stop; hitungan tekanan kantong hidrostatik penuh diulas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 dan menuju Bab 11 soal suaian ISO dan variasi manufaktur kelonggaran c.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan pompa pelumas langsung ke poros utama mesin tanpa pompa bantu listrik pada beban diam berat, hingga bantalan berjalan kering selama detik-detik awal akselerasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Suaian Poros-Bantalan, Toleransi ISO, dan Ekspansi Termal Kelonggaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan nilai kelonggaran desain c ke dalam sistem suaian lubang–poros standar ISO 286-2 dan mengevaluasi perubahan kelonggaran akibat beda temperatur serta tekan pasang selongsong.</p>
<details>
<summary><h3>A. Pemilihan Suaian Berbasis Lubang (Hole-Basis) ISO 286-2: H7/f7, H7/g6, H7/e7</h3></summary>
<p><strong>Catatan:</strong> Membahas sistem penunjukan toleransi ISO yang lazim dipakai demi celah luncur bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih kombinasi kelas toleransi ISO (H7/g6, H7/f7, H7/e7, H8/f7) dan menghitung kelonggaran radial minimum c_min serta maksimum c_max.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) sistem basis lubang H7 dan H8; (2) pasangan poros g6 (celah presisi), f7 (celah luncur standar), dan e7 (celah longgar kecepatan tinggi); (3) hitungan c_d,min = EI_lubang − es_poros dan c_d,max = ES_lubang − ei_poros; (4) pembagian dua demi c_min dan c_max.</p>
<h4>Definisi &amp; notasi</h4>
<p>c_min = (D_min − d_max) / 2; c_max = (D_max − d_min) / 2. Sumber: ISO 286-2 (2010); Budynas & Nisbett (2020) Bab 12 §12-10 & Lampiran A-11.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil diameter nominal D (mm) dan baca tabel ISO 286-2 untuk lubang (misal H7) dan poros (misal f7 atau g6). 2) Hitung D_min, D_max, d_min, d_max. 3) Hitung c_min = (D_min − d_max)/2 dan c_max = (D_max − d_min)/2. 4) Cocokkan [c_min, c_max] dengan jendela kelonggaran aman dari Bab 8.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk diameter nominal 50 mm (rentang lebih dari30–50 mm menurut ISO 286-2), lubang 50H7 punya deviasi [0, +25] µm (D = 50,000–50,025 mm), dan poros 50f7 punya deviasi [−25, −50] µm (d = 49,950–49,975 mm). Maka c_d,min = 50,000 − 49,975 = 0,025 mm (c_min = 12,5 µm) dan c_d,max = 50,025 − 49,950 = 0,075 mm (c_max = 37,5 µm). Jika butuh celah lebih longgar (~25–50 µm radial), gunakan 50H7/e7 ([−50, −75] µm). Latihan: Hitung c_min dan c_max untuk 50H7/g6 jika 50g6 punya deviasi [−9, −25] µm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemilihan suaian lubang–poros nominal siap pakai; koreksi penyusutan akibat press-fit selongsong diulas di Subbab 11.B.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan rentang c dari Subbab 8.D dengan gambar teknik manufaktur.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perbedaan lebar pita toleransi IT6/IT7 atas IT8/IT9 hingga c_max menjadi dua kali lipat c_min dan memicu hilangnya tekanan oli saat celah maksimum.</p>
</details>
<details>
<summary><h3>B. Penyusutan Diameter Dalam Selongsong Akibat Tekan Pasang (Press Fit) ke Rumah Bantalan</h3></summary>
<p><strong>Catatan:</strong> Membahas perubahan diameter dalam selongsong (bushing) setelah ditekan masuk (press fit) ke dalam lubang rumah bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penyusutan lubang dalam selongsong δ_bore akibat interferensi luar serta menyertakannya dalam hitungan kelonggaran terpasang.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) mekanisme silinder tebal Lamé pada pemasangan tekan selongsong berdinding tipis/sedang; (2) penyusutan diameter dalam δ_bore ≈ 0,7–0,95 × interferensi luar δ_ext (tergantung rasio diameter dan kekakuan material rumah); (3) perlunya pemesinan akhir (reaming/boring) setelah selongsong terpasang.</p>
<h4>Definisi &amp; notasi</h4>
<p>δ_bore = [2 p_fit D_i D_o²] / [E_bushing (D_o² − D_i²)], dengan pendekatan praktis selongsong baja-perunggu berdinding tipis-sedang δ_bore ≈ (0,70 hingga 0,90) δ_ext. Sumber: Budynas & Nisbett (2020) Bab 3 §3-17 & Bab 12 §12-10; DIN 1494.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung interferensi tekan antara diameter luar bushing D_o dan lubang rumah bantalan D_h: δ_ext = D_o − D_h. 2) Hitung tekanan kontak p_fit dari rumus Lamé (dengan modulus E_bushing dan E_rumah). 3) Hitung penyusutan lubang dalam bushing δ_bore. 4) Kurangkan δ_bore dari kelonggaran sebelum pasang: c_terpasang = c_awal − δ_bore/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bushing perunggu (D_i = 40 mm, D_o = 48 mm) ditekan masuk ke rumah baja kaku dengan interferensi diametral δ_ext = 0,040 mm (40 µm). Akibat kekakuan rumah baja tinggi (~207 GPa vs. perunggu ~105 GPa), penyusutan diameter dalam bushing tercatat sekitar 82% dari interferensi luar, yaitu δ_bore ≈ 0,82 × 40 = 32,8 µm (radial 16,4 µm). Jika sebelum dipasang kelonggaran radialnya 30 µm, setelah terpasang kelonggaran menyusut menjadi 30 − 16,4 = 13,6 µm. Latihan: Mengapa bushing sering di-reaming ulang setelah ditekan ke rumah?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: silinder elastis isotropik; analisis kekuatan lelah rumah bantalan akibat tekan pasang berada di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.A dan menuju Subbab 11.C soal ekspansi termal diferensial.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur diameter dalam bushing sebelum ditekan masuk ke rumah bantalan dan menganggap nilainya tetap sama sesudah perakitan, yang berujung poros macet saat uji coba.</p>
</details>
<details>
<summary><h3>C. Ekspansi Termal Diferensial antara Poros, Selongsong, dan Rumah Bantalan</h3></summary>
<p><strong>Catatan:</strong> Hitung perubahan kelonggaran radial saat suhu operasi naik dan terjadi perbedaan temperatur serta koefisien muai termal α.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Δc_termal bila poros baja lebih panas daripada rumah bantalan besi cor, atau saat bushing perunggu/aluminium memuai dalam rumah baja.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) koefisien muai linier α_baja ≈ 11,5 × 10⁻⁶ /°C, α_perunggu ≈ 18 × 10⁻⁶ /°C, α_aluminium ≈ 23 × 10⁻⁶ /°C; (2) efek poros lebih panas dari rumah (mengurangi celah c); (3) efek bushing aluminium/perunggu yang tertahan rumah baja (memuai ke dalam, mengurangi celah); (4) hitungan c_operasi = c_dingin + Δc_termal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Δr_poros = α_poros × r × ΔT_poros; Δc_bebas = (α_bantalan ΔT_bantalan − α_poros ΔT_poros) × r (bila ekspansi bebas); untuk bushing tertahan kaku, c menyusut tambahan. Sumber: Juvinall & Marshek (2020) Bab 13 §13.13; Khonsari & Booser (2017) Bab 8 §8.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan T_0 (20 °C) dan estimasi T_poros serta T_rumah saat operasi tunak. 2) Hitung pertambahan jari-jari poros Δr_j = α_j r (T_j − 20). 3) Hitung pertambahan jari-jari lubang rumah Δr_h = α_h r (T_h − 20). 4) Evaluasi c_operasi = c_dingin + Δr_h − Δr_j (ditambah koreksi muai tebal dinding bushing bila berbeda material).</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros baja (α_j = 11,5 × 10⁻⁶ /°C, r = 50 mm) beroperasi pada suhu 80 °C dalam rumah besi cor (α_h = 10,5 × 10⁻⁶ /°C) yang bersuhu 55 °C, dengan c_dingin = 50 µm (pada 20 °C). Pemuaian jari-jari poros Δr_j = 11,5 × 10⁻⁶ × 50.000 µm × (80 − 20) = 34,5 µm. Pemuaian lubang rumah Δr_h = 10,5 × 10⁻⁶ × 50.000 × (55 − 20) = 18,4 µm. Kelonggaran operasi menyusut menjadi c_operasi = 50 + 18,4 − 34,5 = 33,9 µm. Latihan: Hitung c_operasi jika suhu poros mencapai 95 °C dan suhu rumah tetap 55 °C.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi analisis pada ekspansi termal radial seragam; distorsi ovalitas rumah bantalan belah diulas di Subbab 11.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 11.B dan mengulas pentingnya margin c_min dingin pada mesin turbin atau kompresor panas.</p>
<h4>Kesalahan umum</h4>
<p>Memakai c_dingin yang sempit pada bantalan paduan aluminium dalam rumah baja untuk mesin panas tanpa memperhitungkan koefisien muai aluminium yang dua kali lipat baja.</p>
</details>
<details>
<summary><h3>D. Deformasi Elastis Rumah Bantalan dan Ovalitas (Out-of-Roundness)</h3></summary>
<p><strong>Catatan:</strong> Membahas efek deformasi elastis cangkang bantalan akibat tekanan film tinggi dan jepitan baut rumah belah (split housing).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi batas kebulatan (roundness) lubang dan efek pelebaran celah lokal akibat tekanan hidrodinamik pada bantalan dinding tipis.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) batas kebulatan dan silindrisitas jurnal (IT4–IT5, ≤ 0,1–0,2 c); (2) efek over-torquing baut tutup rumah bantalan belah yang menjepit arah horizontal; (3) penggunaan crush relief (eccentric bore relief) pada cangkang bantalan belah dua.</p>
<h4>Definisi &amp; notasi</h4>
<p>Toleransi kebulatan jurnal δ_round ≤ 0,15 c; relief samping (crush relief) umum 0,015–0,030 mm di garis belah. Sumber: ISO 7902-1 (2020); Khonsari & Booser (2017) Bab 8 §8.8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan toleransi bentuk (kebulatan &amp; silindrisitas) jurnal lebih ketat dari toleransi ukuran (umumnya ≤ 15% dari c_min). 2) Pada bantalan shell belah dua, periksa spesifikasi tinggi tekan (bearing crush) dan torsi baut tutup agar tidak menjepit poros di garis belah. 3) Tambahkan relief tipis di dekat garis belah agar sisi sambungan tidak menggesek poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan belah berdiameter 80 mm punya kelonggaran radial minimum c_min = 40 µm. Maka kesalahan kebulatan (out-of-roundness) jurnal dan lubang harus dibatasi di bawah 0,15 × 40 = 6,0 µm. Pada garis belah (±15° dari sambungan), pabrikan memberi crush relief 20 µm agar deformasi jepitan baut tutup tidak menyentuh poros. Latihan: Apa akibatnya bila cangkang bantalan dipasang tanpa torsi baut yang merata?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: spesifikasi toleransi geometrik GD&amp;T permukaan luncur; analisis elemen hingga (EHD) penuh di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 11.C dan menuju Subbab 11.E soal prosedur pemeriksaan kelonggaran saat perakitan.</p>
<h4>Kesalahan umum</h4>
<p>Mengikir atau mengampelas permukaan dalam cangkang bantalan bi-metal/tri-metal di lapangan saat kelonggaran dirasa sempit, yang merusak lapisan overlay tipis dan geometri hidrodinamik.</p>
</details>
<details>
<summary><h3>E. Pengukuran Kelonggaran Perakitan (Plastigage, Bore Gauge, dan Dial Indicator)</h3></summary>
<p><strong>Catatan:</strong> Membahas metode verifikasi fisik kelonggaran radial/diametral saat perakitan maupun inspeksi perawatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih alat ukur tepat (micrometer + bore gauge, plastigage, atau jacking dial gauge) dan menginterpretasikan hasil ukurnya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) pengukuran selisih langsung bore gauge dikurangi mikrometer luar; (2) teknik Plastigage pada cangkang belah (ketelitian ~5–10 µm tanpa merusak Babbitt); (3) metode angkat poros dengan dial indicator pada bantalan utuh; (4) kriteria terima-tolak perakitan.</p>
<h4>Definisi &amp; notasi</h4>
<p>c_d,ukur = D_bore − d_jurnal; c_ukur = c_d,ukur / 2. Sumber: Mott dkk. (2018) Bab 16 §16-7; Khonsari & Booser (2017) Bab 9 §9.6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bersihkan minyak dari jurnal dan cangkang sebelum memakai Plastigage agar strip tidak melebar palsu. 2) Pasang tutup bantalan dan kencangkan baut sesuai torsi spesifikasi, lalu buka dan ukur lebar gepengan Plastigage. 3) Jangan pernah memutar poros saat Plastigage berada dalam celah. 4) Bandingkan c_d,ukur dengan pita [c_d,min, c_d,max] pada gambar kerja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat merakit bantalan utama pompa (spesifikasi c_d = 0,060–0,100 mm), teknisi mengukur diameter jurnal d = 69,960 mm di tiga posisi aksial dengan mikrometer, lalu mengukur diameter lubang bantalan terpasang D_b = 70,035 mm dengan bore gauge tiga titik. Kelonggaran diametral terukur c_d = 70,035 − 69,960 = 0,075 mm (c = 37,5 µm), berada tepat di tengah rentang spesifikasi. Latihan: Mengapa poros dilarang diputar saat pengujian Plastigage?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: metode metrologi bengkel standar untuk kelonggaran; analisis vibrasi dan orbit poros diulas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 dan menuju Bab 12 soal pemilihan material pelapis bantalan.</p>
<h4>Kesalahan umum</h4>
<p>Memukul atau memutar poros saat Plastigage masih terjepit dalam bantalan, yang mengoyak strip lilin dan menggores lapisan lunak Babbitt.</p>
</details>
<details>
<summary><h3>F. Analisis Toleransi Tumpuk Statistik (RSS) pada Kelonggaran Terpasang</h3></summary>
<p><strong>Catatan:</strong> Hitung sebaran probabilistik kelonggaran terpasang dari gabungan toleransi lubang rumah dan diameter poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menimbang metode batas terburuk (worst-case) atas metode akar jumlah kuadrat (RSS) untuk menjaga rentang kelonggaran ekonomis.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) penjumlahan toleransi terburuk vs. distribusi normal 3σ; (2) rumus variasi RSS; (3) peningkatan biaya manufaktur pada toleransi terlalu ketat; (4) verifikasi batas c_min RSS.</p>
<h4>Definisi &amp; notasi</h4>
<p>c_nom = (D_nom − d_nom)/2; T_wc = (T_D + T_d)/2; T_rss_rad = 0,25 √(T_D² + T_d²). Sumber: Budynas & Nisbett (2020) Bab 12 §12-10; ISO 286-2 (2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung pita toleransi lubang T_D dan poros T_d. 2) Hitung selisih terburuk T_wc = (T_D + T_d)/2. 3) Untuk produksi massal terkendali (Cp ≥ 1,33), hitung T_rss_rad = 0,25 √(T_D² + T_d²). 4) Pastikan c_nom − T_rss ≥ c_min_desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suaian 50H7/f7, lebar toleransi lubang T_D = 25 µm dan poros T_d = 25 µm dengan c_nom = 25 µm. Batas terburuk memberi variasi ±12,5 µm (c ∈ [12,5; 37,5] µm). Dengan pendekatan statistik RSS, variasi 3σ menyusut menjadi T_rss_rad = 0,25 √(25² + 25²) = 8,84 µm (c ∈ [16,2; 33,8] µm pada 99,7% unit). Latihan: Hitung T_rss_rad jika T_D = 30 µm dan T_d = 20 µm.</p>
<h4>Batas Cakupan</h4>
<p>Untuk produksi seri dengan kapabilitas proses statistik terukur; unit tunggal tetap memakai batas terburuk.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 11.E dan menutup Bab 11 sebelum Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan toleransi RSS pada bengkel kecil tanpa pengendalian proses statistik, hingga unit di ujung toleransi tetap melanggar c_min.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Material Bantalan Luncur: Babbitt, Perunggu, Paduan Aluminium, dan Lapisan Tri-Metal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat mekanis dan tribologis material bantalan luncur, kompromi antara kekuatan fatik dan ketahanan tempel (embeddability), serta pengaruh tebal lapisan pelapis atas umur pakai.</p>
<details>
<summary><h3>A. Lima Sifat Kunci Material Bantalan dan Kompromi Kekuatan vs. Kompatibilitas</h3></summary>
<p><strong>Catatan:</strong> Memaparkan lima syarat tribologis utama material bantalan beserta kontradiksi alaminya atas kekuatan mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi trade-off antara kekuatan tekan/fatik, kompatibilitas (anti-seizure), konformabilitas, ketahanan tempel (embeddability), dan ketahanan korosi.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kompatibilitas (kecenderungan rendah mengelas dingin dengan baja saat kontak sesaat); (2) konformabilitas (kemampuan luluh plastis ringan menyesuaikan ketidaksejajaran); (3) embeddability (kemampuan menelan partikel kotoran halus); (4) kekuatan lelah dan ketahanan suhu tinggi; (5) ketahanan korosi atas asam hasil oksidasi oli.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indeks kecocokan tribologis: Babbitt unggul pada embeddability &amp; konformabilitas namun lemah pada kekuatan fatik; Perunggu unggul pada kekuatan tekan namun rendah pada embeddability. Sumber: Budynas & Nisbett (2020) Bab 12 §12-12; Juvinall & Marshek (2020) Bab 13 §13.12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi prioritas aplikasi: beban kejut/tinggi vs. kecepatan tinggi dengan risiko kontaminasi/ketidaksejajaran. 2) Untuk mesin berkecepatan tinggi dengan poros baja standar dan filtrasi biasa, utamakan material lunak (Babbitt). 3) Untuk beban sangat berat dan kecepatan rendah, pilih perunggu berkekuatan tinggi dengan syarat poros dikeraskan (≥ 50 HRC) dan filtrasi sangat ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah generator turbin 1.500 rpm memakai poros baja non-case-hardened (220 HB) dan punya defleksi ringan pada bentang panjang. Dipilih Babbitt berbasis timah karena konformabilitas dan embeddability-nya tinggi melindungi jurnal mahal dari goresan saat start-up, sementara perunggu keras berisiko menggores poros bila terjadi kontak sesaat. Latihan: Mengapa material dengan kekerasan tertinggi tidak selalu menjadi material bantalan terbaik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: evaluasi sifat kualitatif–kuantitatif material logam bantalan; material polimer dan komposit kering diulas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka perbandingan untuk seluruh keluarga paduan pada Subbab 12.B–12.E.</p>
<h4>Kesalahan umum</h4>
<p>Memilih bantalan perunggu aluminium keras berpasangan dengan poros baja lunak (180 HB) di lingkungan berdebu tanpa pengamanan segel, yang memicu keausan abrasif parah pada jurnal poros.</p>
</details>
<details>
<summary><h3>B. Babbitt Berbasis Timah (Tin-Base) dan Timbal (Lead-Base) beserta Efek Tebal Lapisan</h3></summary>
<p><strong>Catatan:</strong> Membahas paduan Babbitt (white metal) sebagai standar klasik bantalan hidrodinamik serta pengaruh ketebalan lapisan atas kekuatan fatik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih jenis Babbitt (timah vs. timbal) dan tentukan ketebalan lapisan (lining thickness) tepat untuk mencegah retak lelah.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) komposisi tipikal Babbitt timah (Sn-Sb-Cu, ASTM B23 Grade 2) vs. Babbitt timbal (Pb-Sb-Sn, Grade 7/15); (2) ketahanan korosi Babbitt timah lebih unggul dibanding timbal; (3) fenomena peningkatan kekuatan fatik dramatis bila tebal Babbitt diturunkan dari 1,0 mm menjadi 0,05–0,25 mm di atas backing baja; (4) batas suhu operasi (~120–150 °C).</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas tekanan desain Babbitt tebal (lebih dari 0,5 mm): ~5–10 MPa; Babbitt tipis (0,05–0,15 mm di atas baja): ~14–18 MPa; T_max kerja ≤ 130 °C. Sumber: Budynas & Nisbett (2020) Bab 12 §12-12 Tabel 12-6; Khonsari & Booser (2017) Bab 4 §4.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan tekanan puncak p_max dan suhu film di bawah batas Babbitt (T_max kurang dari 130 °C karena kekuatan luluh turun tajam mendekati titik lebur ~240 °C). 2) Gunakan Babbitt timah (Grade 2) untuk ketahanan korosi pada oli turbin/kompresor. 3) Gunakan lapisan tipis (0,05–0,20 mm) pada backing baja/perunggu untuk melipatgandakan umur lelah pada beban tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan dengan p_max = 12,0 MPa tidak aman memakai Babbitt cor tebal 1,5 mm (batas fatik ~7 MPa), namun dapat bertahan dengan aman bila ketebalan lapisan Babbitt diturunkan menjadi 0,10 mm di atas cangkang baja (batas fatik naik hingga ~15 MPa). Sebaliknya, pada turbin besar yang rentan atas partikel kotoran 30 µm, lapisan 0,4–0,8 mm tetap dipakai agar embeddability terjaga karena P-nya rendah (~1,5 MPa). Latihan: Mengapa suhu operasi Babbitt harus dibatasi jauh di bawah titik leburnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: paduan Babbitt konvensional; proses pengelasan/pengecoran sentrifugal white metal pada cangkang tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.A dan menuju Subbab 12.C soal bantalan perunggu.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Babbitt timbal murah pada mesin yang mengalami pencemaran asam atau sulfur pada oli pelumas tanpa aditif inhibitor, hingga timbal terkorosi cepat.</p>
</details>
<details>
<summary><h3>C. Paduan Tembaga: Perunggu Timah, Perunggu Timbal (Leaded Bronze), dan Kuningan</h3></summary>
<p><strong>Catatan:</strong> Membahas keluarga paduan tembaga untuk bantalan beban berat, kecepatan rendah-menengah, dan suhu kerja lebih tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan perunggu timah (SAE 660 / C93200), perunggu bertimbal tinggi (copper-lead), dan aluminium bronze beserta syarat kekerasan poros pasangannya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) peran timbal sebagai pelumas padat internal di matriks tembaga; (2) kapasitas beban tekan tinggi C93200 (SAE 660, ~20–30 MPa) dan C95400 (aluminium bronze, lebih dari 40 MPa); (3) kewajiban kekerasan jurnal minimum (300–550 HB tergantung paduan); (4) batas suhu kerja (~200–250 °C).</p>
<h4>Definisi &amp; notasi</h4>
<p>C93200 (SAE 660): 83Cu-7Sn-7Pb-3Zn, batas tekanan dinamis ~20–28 MPa, syarat kekerasan poros ≥ 300 HB; Aluminium bronze C95400: syarat kekerasan poros ≥ 450–550 HB. Sumber: Mott dkk. (2018) Bab 16 §16-4; Khonsari & Booser (2017) Bab 4 §4.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih paduan tembaga jika tekanan P melampaui batas Babbitt (lebih dari 10 MPa) atau suhu operasi lebih dari 130 °C. 2) Untuk pelumasan kurang ideal/kecepatan menengah, pilih high-leaded bronze (misal C93200 atau Cu-Pb). 3) Pastikan kekerasan permukaan jurnal baja (HB_poros) memenuhi rasio aman (minimal 2–3 kali kekerasan bushing, umumnya ≥ 300–500 HB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan lengan ayun industri mengalami beban tekan rata-rata P = 18 MPa pada kecepatan rendah dan suhu 140 °C. Babbitt tidak memenuhi syarat karena melebihi batas tekan dan suhu. Dipilih bushing perunggu bertimbal C93200 (SAE 660) dengan syarat poros baja dikeraskan hingga ≥ 350 HB dan kekasaran R_a ≤ 0,4 µm. Latihan: Apa konsekuensi jika C95400 dipasangkan dengan poros baja 200 HB?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: paduan tembaga padat maupun berlapis; aplikasi pelumasan batas dan kriteria PV dibahas rinci pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari Subbab 12.B dan menjadi pengantar ke paduan aluminium serta komposit multi-lapis pada Subbab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Memasang bushing aluminium bronze (sangat keras) untuk menggantikan bushing SAE 660 pada poros baja lunak tanpa mengeraskan poros terlebih dahulu, hingga poros cepat aus termakan.</p>
</details>
<details>
<summary><h3>D. Paduan Aluminium–Timah dan Konstruksi Cangkang Bi-Metal serta Tri-Metal</h3></summary>
<p><strong>Catatan:</strong> Membahas bantalan berdinding tipis modern (bi-metal dan tri-metal) yang banyak digunakan pada mesin pembakaran dalam, kompresor, dan pompa bertekanan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas fungsi setiap lapisan pada bantalan tri-metal (backing baja, lapisan perunggu-timbal/aluminium, penghalang nikel, dan overlay lunak).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) paduan Al-20%Sn (reticular tin-aluminium) yang memadukan kekuatan aluminium dengan kompatibilitas fasa timah kontinu; (2) struktur tri-metal: baja (kekuatan struktural) + Cu-Pb sinter (penahan beban 35–50 MPa) + lapisan nikel tipis (barrier difusi Sn) + overlay Pb-Sn-Cu/Sn-Cu (0,015–0,025 mm untuk embeddability).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas beban dinamis tri-metal: 40–70 MPa; ketebalan overlay: 15–25 µm; ketebalan intermediate Cu-Pb: 0,25–0,40 mm. Sumber: Budynas & Nisbett (2020) Bab 12 §12-12; Stachowiak & Batchelor (2014) Bab 11 §11.6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih bi-metal Al-Sn atau baja-Babbitt untuk beban menengah (15–35 MPa) dengan biaya ekonomis dan ketahanan korosi tinggi. 2) Pilih tri-metal dengan overlay elektroplating bila beban kejut sangat tinggi (40–70 MPa), seperti bantalan batang penggerak (connecting rod). 3) Pastikan penyaringan oli ≤ 10–15 µm karena lapisan overlay sangat tipis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kompresor torak industri mengalami beban puncak P = 32 MPa pada bantalan pangkal batang penggerak (big-end). Bantalan Babbitt tunggal akan retak dalam beberapa jam. Dipilih cangkang tri-metal berbacking baja dengan lapisan tengah Cu-Pb-Sn setebal 0,30 mm dan overlay elektroplating Pb-Sn 20 µm yang mampu memikul hingga ~50 MPa sekaligus menoleransi ketidaksejajaran awal saat break-in. Latihan: Mengapa lapisan penghalang nikel (nickel dam) dibutuhkan di bawah overlay timah?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: struktur dan batas beban desain cangkang multi-lapis; proses elektroplating dan metalurgi serbuk di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi jajaran material logam Bab 12 dan menuju Subbab 12.E soal syarat kekerasan dan kehalusan poros pasangan.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tanda keausan overlay saat inspeksi berkala: begitu overlay 20 µm habis tergerus hingga menampakkan lapisan tembaga di bawahnya, poros baja lunak akan rentan macet jika pelumas menipis.</p>
</details>
<details>
<summary><h3>E. Persyaratan Kekerasan, Kehalusan Permukaan, dan Kompatibilitas Jurnal Pasangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini tentukan spesifikasi teknis permukaan jurnal poros (kekerasan HRC/HB dan kekasaran R_a) agar serasi dengan material bantalan yang dipilih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan spesifikasi minimum kekerasan dan kekasaran R_a jurnal poros sesuai jenis material bantalan pasangannya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) aturan rasio kekerasan (jurnal minimal 100–150 HB lebih keras dari bantalan untuk Babbitt, hingga ≥ 50 HRC untuk perunggu keras/tri-metal berat); (2) batas kekasaran jurnal R_a (0,2–0,4 µm untuk bantalan kecepatan tinggi/Babbitt tipis, 0,1–0,2 µm untuk tri-metal beban tinggi); (3) arah gerinda akhir (finish grinding searah putaran).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rekomendasi umum: Babbitt → poros ≥ 180–220 HB, R_a ≤ 0,4 µm; Al-Sn / Tri-metal → poros ≥ 250–350 HB (atau 50 HRC), R_a ≤ 0,2 µm; Perunggu keras → poros ≥ 450 HB. Sumber: Khonsari & Booser (2017) Bab 4 §4.6; ISO 7902-1 (2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan material bantalan yang dipilih. 2) Tetapkan nilai kekerasan minimum poros pada gambar teknik sesuai tabel pasangan material. 3) Tetapkan kekasaran permukaan jurnal R_a agar tebal film izin (Bab 16) tetap memberi λ lebih dari 3. 4) Cantumkan catatan arah pemolesan akhir searah putaran kerja agar puncak mikroskopis tidak mengikis bantalan seperti kikir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bantalan poros turbin berkecepatan tinggi dengan lapisan Babbitt tipis (h_0 = 15 µm) dan material Sn-Sb-Cu, spesifikasi jurnal ditetapkan memakai baja paduan 240 HB dengan kekasaran akhir R_a ≤ 0,25 µm (R_q ≈ 0,32 µm). Jika poros diganti dengan material bantalan perunggu keras, kekerasan jurnal wajib dinaikkan ke 50–55 HRC melalui pengerasan induksi. Latihan: Mengapa arah penggerindaan/pemolesan akhir jurnal harus berlawanan arah dengan pengupasan saat berputar?</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan spesifikasi gambar kerja bagi jurnal poros; pengukuran kekasaran gabungan λ atas tebal film dibahas tuntas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dan menuju Bab 13 soal pelumasan batas, kriteria PV, dan bantalan polimer/berpori.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan permukaan jurnal hasil bubut kasar (R_a = 1,6 µm) langsung dipasangkan dengan bantalan tri-metal beroverlay tipis, yang mengamplas habis overlay dalam beberapa menit pertama operasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Pelumasan Batas (Boundary Lubrication), Kriteria PV, dan Bantalan Polimer/Berpori</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas desain bantalan luncur yang beroperasi pada kecepatan terlalu rendah atau tanpa suplai oli kontinu (bantalan kering, polimer, komposit PTFE, dan perunggu sinter berpori) memakai kriteria tekanan-kecepatan (PV).</p>
<details>
<summary><h3>A. Mekanisme Pelumasan Batas dan Parameter PV (Pressure–Velocity)</h3></summary>
<p><strong>Catatan:</strong> Mengulas bagaimana beban dipikul oleh kontak puncak asperitas dan lapisan kimia batas serta definisi faktor PV.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung nilai operasi P, V, dan produk PV serta membandingkannya atas batas PV_max material bantalan.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) definisi tekanan proyeksi P = W/(L·d); (2) definisi kecepatan luncur V = π d n / 60 (m/s); (3) produk PV (MPa·m/s atau W/mm²) yang sebanding dengan fluks panas gesekan μ_f P V; (4) keharusan mengecek tiga batas sekaligus: P ≤ P_max, V ≤ V_max, dan PV ≤ PV_max.</p>
<h4>Definisi &amp; notasi</h4>
<p>P = W / (L d) (MPa); V = π d n / 60 (m/s); PV = P × V (MPa·m/s); laju panas per satuan luas q_f = f_b × PV (W/mm²). Sumber: Budynas & Nisbett (2020) Bab 12 §12-15; Mott dkk. (2018) Bab 16 §16-5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung tekanan proyeksi P = W / (L d). 2) Hitung kecepatan luncur permukaan V = π d n / 60. 3) Hitung produk PV = P × V. 4) Terapkan faktor keamanan desain (umumnya PV_desain ≤ 0,5 PV_katalog pada suhu kamar, atau koreksi suhu &amp; siklus kerja), lalu pastikan P ≤ P_max dan V ≤ V_max secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bushing polimer berdiameter d = 30 mm dan panjang L = 30 mm memikul beban W = 1.350 N pada putaran n = 200 rpm. Tekanan proyeksi P = 1.350 / (30 × 30) = 1,50 MPa. Kecepatan luncur V = π × 0,030 × (200 / 60) = 0,3142 m/s. Produk PV = 1,50 × 0,3142 = 0,471 MPa·m/s. Jika katalog material memberi batas P_max = 10 MPa, V_max = 1,5 m/s, dan PV_max = 0,70 MPa·m/s, maka ketiga batas terpenuhi dengan faktor keamanan PV 0,70 / 0,471 = 1,49. Latihan: Mengapa syarat PV ≤ PV_max saja tidak cukup bila P = 15 MPa dan V = 0,02 m/s?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: desain PV tunak untuk gerak putar kontinu; gerak osilasi/ayunan diulas di Subbab 13.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas rezim batas (Subbab 1.C) ke pemilihan material perunggu berpori dan polimer pada Subbab 13.B–13.C.</p>
<h4>Kesalahan umum</h4>
<p>Hitung PV saja dan lolos, padahal P melebihi batas tekan material hingga bushing mengalami ekstrusi plastis meski kecepatannya sangat rendah.</p>
</details>
<details>
<summary><h3>B. Bantalan Perunggu Sinter Berpori (Oil-Impregnated Sintered Bronze)</h3></summary>
<p><strong>Catatan:</strong> Membahas bantalan logam serbuk berpori (SAE 841 / ISO 5755) yang menyimpan oli dalam pori-porinya secara kapiler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang ukuran bushing perunggu sinter berpori dan menghitung batas PV serta pengaruh temperatur atas umur suplai oli internal.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) porositas 18–25% volume yang terisi oli secara vakum; (2) mekanisme pompa termal: saat poros berputar, panas memuaikan oli keluar dari pori ke celah dan saat berhenti oli terserap kembali; (3) batas PV tipikal perunggu berpori (~1,75 MPa·m/s); (4) larangan mengebor atau menggerinda ulang permukaan dalam karena menyumbat pori.</p>
<h4>Definisi &amp; notasi</h4>
<p>SAE 841 (90Cu-10Sn): P_max ≈ 14 MPa (statis), V_max ≈ 6,0 m/s, PV_max ≈ 1,75 MPa·m/s; porositas 18–25%. Sumber: Budynas & Nisbett (2020) Bab 12 §12-15 Tabel 12-10; Mott dkk. (2018) Bab 16 §16-5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung P, V, dan PV aplikasi. 2) Cek atas batas SAE 841 (PV ≤ 1,75 MPa·m/s atau lebih rendah untuk umur panjang tanpa isi ulang). 3) Pilih suaian press-fit ringan agar lubang dalam menyusut ke ukuran akhir tanpa perlu reaming. 4) Jika umur operasi lebih dari 2.000–5.000 jam, tambahkan sumbu/bantalan felt penyimpan oli cadangan di luar bushing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Motor kipas kecil berporos d = 12 mm pada n = 1.400 rpm (V = π × 0,012 × 1.400/60 = 0,880 m/s) memikul beban radial W = 120 N dengan panjang bushing SAE 841 L = 15 mm. Tekanan P = 120 / (15 × 12) = 0,667 MPa. Produk PV = 0,667 × 0,880 = 0,587 MPa·m/s (≈ 33% dari batas 1,75 MPa·m/s), hingga sangat awet dengan cadangan felt oli. Latihan: Tentukan L minimum jika beban naik menjadi 240 N dengan batas PV desain 0,85 MPa·m/s.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: bushing logam sinter berpelumas internal; analisis pelumasan gemuk diulas di Subbab 13.E.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.A dan menuju bantalan polimer kering pada Subbab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pembubutan atau pengikiran ulang diameter dalam bushing perunggu sinter, yang mengoles menutup pori-pori permukaan hingga oli tidak dapat keluar melumasi poros.</p>
</details>
<details>
<summary><h3>C. Bantalan Polimer Kering (PTFE, PEEK, POM, Nilon) dan Komposit Serat/Logam</h3></summary>
<p><strong>Catatan:</strong> Membahas bantalan tanpa pelumas cair (dry running) berbahan polimer rekayasa dan komposit berlapis backing logam untuk lingkungan bersih atau bebas perawatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih jenis polimer atau komposit PTFE (seperti DU/baja-perunggu-PTFE) atas dasar PV, laju keausan spesifik k_w, suhu, dan penyerapan air.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) polimer homogen (Nilon/PA, Asetal/POM, UHMWPE, PEEK) vs. komposit backing baja + perunggu sinter + PTFE/Pb; (2) koefisien gesek kering f ≈ 0,05–0,25 dan pembentukan transfer film PTFE ke poros; (3) estimasi kedalaman aus Δh = k_w × P × V × t; (4) ekspansi termal dan penyerapan kelembapan pada Nilon.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman aus linier: w_d = k_w × P × V × t (mm), dengan k_w = faktor aus spesifik (mm³/(N·m)); komposit baja-PTFE: P_max ≈ 140 MPa (statis), PV_kering ≈ 1,8–3,6 MPa·m/s. Sumber: Budynas & Nisbett (2020) Bab 12 §12-15 Tabel 12-10 & 12-11; Stachowiak & Batchelor (2014) Bab 16 §16.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan apakah lingkungan melarang oli (makanan, farmasi, tekstil) atau suhu tinggi (lebih dari 150 °C → PEEK/PTFE). 2) Pilih polimer homogen (POM/PA) untuk beban ringan atau komposit backing baja-PTFE untuk beban tinggi dan kestabilan dimensi. 3) Hitung estimasi kedalaman aus w_d = k_w P V t sepanjang umur target t (detik) dan pastikan w_d ≤ batas kelonggaran izin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bushing komposit baja-PTFE (k_w = 2,0 × 10⁻⁸ mm³/(N·m)) beroperasi kering pada P = 2,0 MPa dan V = 0,25 m/s (PV = 0,50 MPa·m/s = 0,50 N·m/(mm²·s)) selama t = 2.000 jam (7,2 × 10⁶ s). Dengan laju aus spesifik k_w = 2,0 × 10⁻⁸ mm³/(N·m) khas komposit PTFE terisi, perkiraan kedalaman ausnya adalah w_d = 2,0 × 10⁻⁸ × 0,50 × 7,2 × 10⁶ = 0,072 mm = 72 µm, sangat aman untuk umur 2.000 jam. Latihan: Hitung w_d jika kecepatan naik menjadi V = 0,40 m/s pada jam operasi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: gerak luncur kering kontinu; kelonggaran radial lebih besar yang dibutuhkan akibat muai polimer diuraikan secara ringkas bersama pemilihan material.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 13.B dan menuju Subbab 13.D soal koreksi gerak osilasi serta batas panjang.</p>
<h4>Kesalahan umum</h4>
<p>Memakai kelonggaran standar bantalan logam (c/r = 0,001) pada bushing polimer dinding tebal seperti Nilon di lingkungan basah, hingga pembengkakan air + muai termal menjepit poros.</p>
</details>
<details>
<summary><h3>D. Koreksi Desain Bantalan Batas: Gerak Osilasi, Faktor Suhu, dan Rasio L/D</h3></summary>
<p><strong>Catatan:</strong> Membahas penyesuaian nilai PV dan P_max katalog untuk gerak ayun (osilasi), temperatur ambien tinggi, dan siklus kerja intermiten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kecepatan ekuivalen gerak osilasi V_eq dan mengoreksi nilai PV_izin memakai faktor suhu f_T dan faktor siklus kerja.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kecepatan luncur rata-rata gerak osilasi V_eq = (π d θ_osc / 180) × (f_osc / 60) × 2 (bolak-balik); (2) risiko keausan fretting pada sudut osilasi sangat kecil (θ_osc kurang dari 5°–10°); (3) derating PV_izin pada T lebih dari 40 °C; (4) penentuan kelonggaran radial khusus polimer.</p>
<h4>Definisi &amp; notasi</h4>
<p>V_eq = (2 θ_osc / 360) × π d × (f_cpm / 60) × 2 = (π d θ_osc f_cpm) / 5.400 (m/s), dengan θ_osc = amplitudo sudut satu arah (°) dan f_cpm = siklus/menit; PV_koreksi = PV_katalog × f_T × f_L/D. Sumber: Mott dkk. (2018) Bab 16 §16-5; Budynas & Nisbett (2020) Bab 12 §12-15.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk gerak osilasi, hitung jarak tempuh total per siklus = 2 × (θ_osc / 360) × π d (bila θ_osc adalah sudut total ayunan bolak-balik, jarak 1 siklus penuh = 2 × busur). 2) Kalikan dengan frekuensi (Hz) untuk memperoleh V_eq. 3) Terapkan faktor derating suhu f_T (misal 0,6 jika T_amb = 80 °C) dan periksa P ≤ P_max.</p>
<h4>Contoh &amp; latihan</h4>
<p>Engsel lengan robot berdiameter d = 25 mm berayun bolak-balik dengan sudut ayun ±30° (busur total 60° satu arah, 120° per siklus penuh) pada frekuensi 30 siklus/menit (0,50 Hz), memikul W = 2.000 N pada L = 25 mm (P = 3,20 MPa). Jarak tempuh per siklus = (120/360) × π × 0,025 = 0,02618 m, hingga V_eq = 0,02618 × 0,50 = 0,01309 m/s. Maka PV = 3,20 × 0,01309 = 0,0419 MPa·m/s, sangat aman untuk komposit PTFE. Latihan: Hitung V_eq jika sudut ayun menjadi ±45° pada 60 siklus/menit.</p>
<h4>Batas Cakupan</h4>
<p>Untuk analisis keausan makro gerak osilasi; mekanika kontak elastis fretting mikroskopis berada di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan hitungan PV Subbab 13.A–13.C dan menuju Subbab 13.E soal bantalan berpelumas gemuk.</p>
<h4>Kesalahan umum</h4>
<p>Memakai frekuensi putar ekuivalen 360° penuh tanpa mereduksi sudut ayun, atau mengabaikan fakta bahwa osilasi kecil (kurang dari 5°) tidak menyebarkan kembali pelumas di zona kontak.</p>
</details>
<details>
<summary><h3>E. Bantalan Luncur Berpelumas Gemuk (Grease-Lubricated Plain Bearings)</h3></summary>
<p><strong>Catatan:</strong> Membahas penggunaan gemuk (grease) pada bantalan luncur kecepatan rendah–menengah dengan beban berat, termasuk desain alur penahan gemuk dan interval pelumasan ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan kapan gemuk dipilih alih-alih oli, merancang alur distribusi gemuk, dan menaksir interval pengisian ulang gemuk.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) peran pengental (sabun litium, kalsium, poliurea) dan viskositas oli dasar; (2) keunggulan gemuk sebagai perapat debu/air pada poros kecepatan rendah (V kurang dari 2–3 m/s); (3) geometri alur gemuk melingkar/silang untuk mempertahankan kantong gemuk; (4) batas suhu atas atas dasar titik leleh (dropping point).</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas kecepatan luncur umum bantalan luncur berpelumas gemuk: V ≤ 2,0–3,0 m/s; P_dinamis ≤ 15–25 MPa pada bushing perunggu. Sumber: Mott dkk. (2018) Bab 16 §16-3; Khonsari & Booser (2017) Bab 3 §3.8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih gemuk jika kecepatan V ≤ 2–3 m/s, gerak osilasi berat, atau butuh perlindungan kontaminasi debu/air tanpa segel rumit. 2) Sediakan saluran grease nipple di zona tak berbebani yang terhubung ke alur kantong (tidak tembus ke tepi) dan biarkan sebagian kecil gemuk lama terdorong keluar saat pengisian ulang untuk membilas kotoran. 3) Tetapkan interval relubrikasi atas dasar jam kerja dan suhu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah poros konveyor berdiameter d = 60 mm berputar pada 180 rpm (V = π × 0,060 × 180/60 = 0,565 m/s) memikul beban W = 9.000 N pada bushing perunggu C93200 panjang L = 60 mm (P = 2,50 MPa). Karena kecepatan rendah (0,565 m/s kurang dari 2 m/s) dan lingkungan berdebu, dipilih pelumasan gemuk NLGI No. 2 beroli dasar ISO VG 220 dengan alur penahan gemuk di tengah dan pengisian ulang tiap 200 jam operasi. Latihan: Mengapa gemuk tidak cocok untuk bantalan turbin 3.600 rpm?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penerapan gemuk untuk bantalan luncur kecepatan rendah; formulasi kimia pengental dan relubrikasi bantalan gelinding diulas di Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dan menuju Bab 14 soal bantalan tumpu aksial hidrodinamik.</p>
<h4>Kesalahan umum</h4>
<p>Memakai gemuk berviskositas oli dasar terlalu rendah atau membiarkan gemuk mengeras karena suhu tinggi hingga saluran nipple tersumbat.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Bantalan Tumpu Aksial Hidrodinamik: Pelat Miring Tetap dan Tilting-Pad</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan mekanika pelumasan hidrodinamik aksial untuk menahan gaya dorong (thrust), mulai dari bantalan kerah datar yang gagal membentuk baji hingga pelat miring tetap (tapered-land) dan bantalan sepatu miring (Michell/Kingsbury tilting-pad).</p>
<details>
<summary><h3>A. Ketidakmampuan Pelat Sejajar Datar dan Mekanisme Baji pada Pelat Miring (Inclined Slider)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan solusi 1D Persamaan Reynolds untuk bantalan luncur miring linier (plane slider bearing) sebagai dasar seluruh bantalan tumpu hidrodinamik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan mengapa celah sejajar (h_1 = h_2) memberi tekanan nol teoretis dan menghitung kapasitas beban pelat miring.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) geometri bantalan luncur datar miring: tinggi masuk h_1, tinggi keluar h_2, panjang B_s, rasio kemiringan a = h_1/h_2 atau K_s = (h_1 − h_2)/h_2; (2) profil tekanan hidrodinamik 1D dan rasio kemiringan optimum (h_1/h_2 ≈ 2,2); (3) rumus kapasitas beban per satuan lebar W/L_s.</p>
<h4>Definisi &amp; notasi</h4>
<p>W / L_s = (6 μ U B_s² / h_2²) × C_w(h_1/h_2); pada rasio optimum h_1/h_2 = 2,2, faktor C_w_opt ≈ 0,0267 (1D tanpa bocor samping) → W/L_s ≈ 0,160 μ U B_s² / h_2². Sumber: Hamrock dkk. (2004) Bab 6 §6.2; Budynas & Nisbett (2020) Bab 12 §12-14.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan kecepatan rata-rata cincin pada jari-jari tengah U = 2π r_m N. 2) Tetapkan panjang keliling per segmen pad B_s dan lebar radial L_s. 3) Gunakan rasio h_1/h_2 ≈ 2,0–2,5 untuk efisiensi beban maksimum. 4) Hitung tebal film keluar minimum h_2 = √[ C_w_koreksi × 6 μ U B_s² / (W_pad / L_s) ].</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu segmen pelat miring lebar radial L_s = 40 mm dan panjang keliling B_s = 50 mm bergerak pada U = 12 m/s dengan μ = 0,020 Pa·s dan rasio h_1/h_2 = 2,2. Untuk pendekatan 1D, jika ditargetkan h_2 = 25 µm = 2,5 × 10⁻⁵ m, kapasitas beban teoretis 1D adalah W = 0,160 × 0,020 × 12 × (0,050)² × 0,040 / (2,5 × 10⁻⁵)² = 3,84 × 10⁻⁶ / 6,25 × 10⁻¹⁰ = 6.144 N (sebelum faktor reduksi kebocoran samping 2D ~0,4–0,5 untuk L_s/B_s = 0,8). Latihan: Hitung kapasitas beban bila h_2 diperbolehkan turun ke 20 µm.</p>
<h4>Batas Cakupan</h4>
<p>Menurunkan dasar analitis 1D pelat miring; koreksi lebar berhingga 2D (L_s/B_s) dan desain bantalan multi-pad diulas di Subbab 14.B–14.C.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari Bab 1.B dan Bab 4.A menuju desain bantalan tumpu aksial praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pelat kerah datar sejajar (h_1 = h_2) untuk beban aksial berat berkecepatan tinggi tanpa alur/kemiringan, yang hanya mengandalkan efek termal lemah dan cepat tergerus.</p>
</details>
<details>
<summary><h3>B. Bantalan Tumpu Pelat Miring Tetap (Tapered-Land Thrust Bearing)</h3></summary>
<p><strong>Catatan:</strong> Membahas desain bantalan tumpu aksial berbentuk cincin tersegmentasi dengan bidang miring permanen (taper) dan bidang datar kecil (land) di sisi keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah segmen pad N_p, dimensi B_s × L_s, rasio kemiringan, dan faktor reduksi kebocoran samping pada tapered-land thrust bearing.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) pemecahan anulus menjadi N_p sektor dipisahkan alur distribusi oli radial; (2) proporsi bidang miring (75–85% panjang sektor) dan flat land (15–25% untuk menopang beban statis saat berhenti); (3) faktor koreksi 2D Raimondi–Boyd untuk rasio L_s/B_s; (4) arah putaran tunggal (unidirectional).</p>
<h4>Definisi &amp; notasi</h4>
<p>r_m = (r_o + r_i) / 2; L_s = r_o − r_i; B_s ≈ (2π r_m / N_p) × 0,85; W_total = N_p × W_pad. Sumber: Khonsari & Booser (2017) Bab 7 §7.3; Juvinall & Marshek (2020) Bab 13 §13.15.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jari-jari rata-rata r_m = (r_o + r_i)/2 dan lebar radial L_s = r_o − r_i. 2) Pilih jumlah pad N_p hingga rasio L_s/B_s mendekati 0,8–1,2 (bujur sangkar optimal meminimalkan kebocoran samping). 3) Tentukan tinggi langkah taper Δh = h_1 − h_2 ≈ (1,0–1,5) × h_2_desain. 4) Kalikan hasil beban 1D dengan faktor kebocoran samping (≈ 0,44 untuk L_s/B_s = 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan tumpu punya r_i = 40 mm, r_o = 80 mm (r_m = 60 mm, L_s = 40 mm) memikul F_a = 18.000 N pada 1.800 rpm (U = 2π × 0,060 × 30 = 11,31 m/s). Untuk mendekati L_s/B_s = 1 (B_s ≈ 40 mm) dengan 15% keliling untuk alur oli radial, jumlah pad N_p ≈ (2π × 60 × 0,85) / 40 = 8,0 buah (tiap memikul 18.000 / 8 = 2.250 N). Pada L_s/B_s = 1, faktor reduksi 2D adalah 0,44, hingga tekanan rata-rata per pad 2.250 / (40 × 40) = 1,41 MPa mudah dicapai dengan h_2 ≈ 22 µm. Latihan: Apa yang terjadi bila mesin dengan tapered-land berputar ke arah sebaliknya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: bantalan tumpu satu arah dengan geometri mesin tetap; desain sepatu dapat berputar (tilting-pad) diulas di Subbab 14.C.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teori Subbab 14.A ke geometri cincin anulus nyata.</p>
<h4>Kesalahan umum</h4>
<p>Memasang bantalan tapered-land searah pada mesin yang berputar bolak-balik (reversible), karena putaran balik memaksa oli mengalir dari celah sempit ke celah lebar hingga tekanan hidrodinamik runtuh.</p>
</details>
<details>
<summary><h3>C. Bantalan Tumpu Sepatu Miring Bebas (Kingsbury / Michell Tilting-Pad Thrust Bearing)</h3></summary>
<p><strong>Catatan:</strong> Membahas bantalan tumpu paling unggul untuk turbin dan pompa besar, tempat setiap sepatu (pad) bertumpu pada engsel/pivot agar miring otomatis membentuk baji optimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan posisi pivot (offset vs. central), keseimbangan beban antar-pad dengan tuas penyamarata (equalizing links), serta menghitung tebal film h_2.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) prinsip keseimbangan momen hidrodinamik atas garis pivot; (2) letak pivot optimal untuk satu arah putaran (offset pivot x_p / B_s = 0,58–0,62) vs. dua arah putaran (central pivot x_p / B_s = 0,50 yang mengandalkan distorsi termal/mahkota ringan); (3) mekanisme leveling plates untuk menyamaratakan beban saat poros miring.</p>
<h4>Definisi &amp; notasi</h4>
<p>Offset pivot optimal: x_p / B_s = 0,58–0,60 dari tepi masuk; kapasitas pad kuadrat L_s/B_s ≈ 1,0 memberi efisiensi tertinggi; P_pad_izin ≈ 2,5–5,0 MPa. Sumber: Khonsari & Booser (2017) Bab 7 §7.4; Budynas & Nisbett (2020) Bab 12 §12-14.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan apakah poros berputar searah (pilih offset pivot x_p/B_s ≈ 0,58–0,60) atau dua arah (pilih central pivot x_p/B_s = 0,50). 2) Pilih N_p (umumnya 6, 8, atau 12 pad) agar rasio L_s/B_s ≈ 0,8–1,2. 3) Hitung tekanan rata-rata p_pad = F_a / (N_p × L_s × B_s) dan pastikan ≤ 3,5–5,0 MPa (dengan Babbitt). 4) Evaluasi daya gesek dan aliran pendingin total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah pompa vertikal berbeban aksial F_a = 48.000 N pada 1.500 rpm memakai 8 tilting-pad (L_s = 50 mm, B_s = 50 mm) pada r_m = 75 mm. Luas total pad = 8 × 50 × 50 = 20.000 mm², hingga tekanan rata-rata p_pad = 48.000 / 20.000 = 2,40 MPa. Karena pompa hanya berputar searah, dipilih offset pivot pada x_p = 0,58 × 50 = 29 mm dari tepi masuk untuk memaksimalkan tebal film minimum h_2 tanpa mengandalkan distorsi termal. Latihan: Berapa banyak pad dibutuhkan jika tekanan rata-rata dibatasi ≤ 2,0 MPa pada ukuran pad yang sama?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: prinsip pemilihan jumlah pad, posisi pivot, dan tekanan pad; pemodelan termoelastohidrodinamik (TEHD) kelengkungan pad berada di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 14.B dan menuju Subbab 14.D soal rugi daya serta pendinginan bantalan tumpu.</p>
<h4>Kesalahan umum</h4>
<p>Memakai offset pivot x_p/B_s = 0,60 pada mesin reversible yang sesekali berputar balik, yang memicu pad menukik terbalik (tepi masuk lebih sempit dari keluar) dan menyentuh kerah.</p>
</details>
<details>
<summary><h3>D. Perhitungan Daya Gesek, Aliran Oli, dan Pendinginan Bantalan Tumpu Aksial</h3></summary>
<p><strong>Catatan:</strong> Membahas penentuan torsi gesek, daya hilang panas H_thrust, dan debit oli pendingin yang diperlukan pada bantalan tumpu berkecepatan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menaksir daya gesek dan kebutuhan aliran oli pendingin pada bantalan tumpu aksial serta memilih skema pelumasan bak penuh (flooded) vs. semprot langsung (directed lubrication).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kontribusi gesekan viskos di permukaan pad dan gesekan pengadukan (churning loss) kerah dalam rumah bantalan penuh oli; (2) rumus pendekatan daya hilang pad dan kenaikan suhu ΔT; (3) keunggulan directed lubrication (nozel semprot di tepi masuk tiap pad) yang memangkas rugi churning hingga 40–60% pada U lebih dari 40 m/s.</p>
<h4>Definisi &amp; notasi</h4>
<p>τ_pad ≈ μ U / h_m; T_thrust ≈ N_p × τ_pad × L_s × B_s × r_m (N·m); H_thrust = 2π N T_thrust + H_churning (W); Q_thrust = H_thrust / (ρ c_p ΔT_izin). Sumber: Hamrock dkk. (2004) Bab 6 §6.4; Khonsari & Booser (2017) Bab 7 §7.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya gesek hidrodinamik pada seluruh N_p pad memakai tebal film rata-rata h_m ≈ (h_1 + h_2)/2. 2) Tambahkan taksiran rugi churning bila rumah bantalan terendam penuh (flooded) pada kecepatan tinggi U lebih dari 30 m/s. 3) Hitung kebutuhan aliran pendingin Q_thrust = H_total / (ρ c_p ΔT_izin) dengan ΔT_izin = 10–20 °C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan tilting-pad 8 sepatu (L_s = 50 mm, B_s = 50 mm, r_m = 75 mm) berputar pada N = 25 rps (U = 11,78 m/s) dengan μ = 0,018 Pa·s, h_1 = 50 µm, dan h_2 = 25 µm (h_m = 37,5 µm). Tegangan geser rata-rata tiap pad τ ≈ 0,018 × 11,78 / (3,75 × 10⁻⁵) = 5.654 Pa. Gaya gesek total 8 pad = 8 × 5.654 × (0,050 × 0,050) = 113,1 N, memberi T_thrust = 113,1 × 0,075 = 8,48 N·m dan H_pad = 2π × 25 × 8,48 = 1.332 W. Untuk ΔT_izin = 15 °C (ρ = 850, c_p = 1.850), debit oli minimum Q = 1.332 / (850 × 1.850 × 15) = 5,65 × 10⁻⁵ m³/s = 3,39 L/menit. Latihan: Hitung Q jika ΔT_izin diperketat menjadi 10 °C.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan taksiran desain orde pertama untuk daya gesek dan aliran pendingin; desain nozel semprot terarah secara CFD di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 14.C dan menuju Subbab 14.E soal bantalan langkah dan pemilihan tipe bantalan tumpu.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan rugi churning kerah bantalan saat terendam oli penuh pada kecepatan keliling U lebih dari 50 m/s, yang sering lebih besar daripada gesekan pad itu sendiri dan membuat oli cepat panas.</p>
</details>
<details>
<summary><h3>E. Bantalan Tumpu Langkah (Rayleigh Step) dan Panduan Seleksi Bantalan Tumpu</h3></summary>
<p><strong>Catatan:</strong> Membahas bantalan langkah Rayleigh (Rayleigh step bearing) yang mudah dikerjakan secara permesinan serta menyajikan matriks pemilihan bantalan tumpu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung geometri langkah optimal Rayleigh step dan memilih antara flat land, tapered-land, dan tilting-pad sesuai beban serta kecepatan.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) geometri langkah tegak lurus Rayleigh (kedalaman s, rasio panjang zona masuk B_1/B_s); (2) rasio optimal 1D Rayleigh (B_1/B_s = 0,718, h_1/h_2 = 1,866); (3) kemudahan pembuatannya lewat etching atau milling dangkal; (4) matriks seleksi beban rendah–menengah–tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rayleigh step 1D optimum: h_1 / h_2 = 1,866, B_1 / B_s = 0,718, kapasitas beban W/L_s = 0,206 μ U B_s² / h_2². Sumber: Hamrock dkk. (2004) Bab 6 §6.3; Stachowiak & Batchelor (2014) Bab 4 §4.6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan flat thrust dengan alur radial hanya untuk beban ringan (kurang dari 0,5 MPa) dan V rendah. 2) Pilih Rayleigh step atau tapered-land untuk arah putar tunggal dan poros kaku (P = 0,5–2,5 MPa). 3) Pilih tilting-pad untuk beban berat (lebih dari 2,0 MPa), kecepatan tinggi, atau poros dengan potensi ketidaksejajaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan tumpu miniatur pada kompresor kecil perlu geometri mudah diproduksi dengan panjang segmen B_s = 20 mm dan target tebal film h_2 = 15 µm. Dengan profil Rayleigh step 1D optimum, zona dalam dibuat sepanjang B_1 = 0,718 × 20 = 14,36 mm dan kedalaman langkah s = (1,866 − 1) × 15 = 13,0 µm (hingga h_1 = 28 µm). Profil datar bertingkat ini lebih mudah dibuat secara milling presisi atau photo-etching daripada kemiringan tirus 13 µm. Latihan: Berapa panjang zona land sempit B_2 pada segmen tersebut?</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembahasan bantalan tumpu hidrodinamik; bantalan tumpu hidrostatik bertekanan pompa eksternal diulas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dan membuka pembahasan pelumasan hidrostatik pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Membuat langkah Rayleigh s terlalu dalam (misal 200 µm saat h_2 = 15 µm), yang memicu pusaran resirkulasi di depan langkah dan meruntuhkan tekanan hidrodinamik.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pengantar Pelumasan Hidrostatik untuk Beban Diam Berat dan Kecepatan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan mekanisme bantalan hidrostatik yang memisahkan permukaan sepenuhnya dengan tekanan pompa eksternal bahkan pada kecepatan nol (N = 0), meliputi rancangan kantong (recess), resistor pembatas (capillary/orifice), kekakuan film, dan daya pompa.</p>
<details>
<summary><h3>A. Prinsip Bantalan Hidrostatik, Kantong Tekanan (Recess), dan Luas Efektif</h3></summary>
<p><strong>Catatan:</strong> Mengulas cara kerja bantalan hidrostatik pelat datar dan silindris yang punya kantong bertekanan (recess) dikelilingi tepi penahan (sill/land).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung tekanan kantong p_r dan luas efektif A_e untuk menopang beban W pada kecepatan nol.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) komponen bantalan hidrostatik (pompa, resistor, recess, sill/land); (2) distribusi tekanan konstan p_r dalam kantong dan turun di sepanjang sill; (3) definisi luas efektif A_e = W / p_r; (4) rumus A_e untuk bantalan melingkar sederhana (step pad).</p>
<h4>Definisi &amp; notasi</h4>
<p>A_e = π (R_o² − R_i²) / [2 ln(R_o / R_i)] (untuk bantalan cincin melingkar tunggal); W = p_r × A_e (N). Sumber: Mott dkk. (2018) Bab 16 §16-9 Pers. (16-6)–(16-9); Hamrock dkk. (2004) Bab 10 §10.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan jari-jari luar bantalan R_o dan jari-jari kantong R_i (umumnya R_i/R_o ≈ 0,4–0,6). 2) Hitung luas efektif A_e = π(R_o² − R_i²) / [2 ln(R_o/R_i)]. 3) Hitung tekanan kantong yang diperlukan untuk memikul beban W: p_r = W / A_e. 4) Pastikan tekanan pasok pompa p_s lebih dari p_r (umumnya p_s ≈ 1,5–2,0 p_r).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bantalan tumpu hidrostatik melingkar punya R_o = 60 mm dan jari-jari kantong R_i = 30 mm (R_o/R_i = 2,0) memikul beban W = 25.000 N pada putaran nol. Luas efektif A_e = π(60² − 30²) / [2 ln(2,0)] = π(2.700) / 1,3863 = 6.118 mm² = 6,118 × 10⁻³ m². Tekanan kantong yang dibutuhkan adalah p_r = 25.000 / 6,118 × 10⁻³ = 4,086 × 10⁶ Pa = 4,09 MPa. Maka tekanan pompa p_s dipilih sekitar 7,0–8,0 MPa. Latihan: Hitung A_e dan p_r jika R_i diperbesar menjadi 36 mm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: bantalan hidrostatik melingkar dan persegi panjang dasar untuk pengantar; desain bantalan jurnal hidrostatik multi-kantong 4-recess dijelaskan secara ringkas di Subbab 15.D.</p>
<h4>Keterkaitan</h4>
<p>Menjawab kebutuhan penyangga beban berat pada kecepatan nol dari Subbab 10.E dan 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tekanan kantong p_r langsung dengan tekanan pompa p_s tanpa selisih jatuh tekanan di kompensator, hingga bantalan kehilangan kekakuan dan langsung ambles saat beban bertambah.</p>
</details>
<details>
<summary><h3>B. Laju Aliran Kebocoran Sill, Daya Pompa, dan Daya Gesek Total</h3></summary>
<p><strong>Catatan:</strong> Hitung debit fluida yang harus dipasok pompa untuk mempertahankan celah h serta menimbang daya pompa atas daya gesek putar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung debit aliran Q dan daya pompa H_p = p_s Q serta menemukan tebal film optimal yang meminimalkan total daya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) rumus aliran Poiseuille melingkar Q = [π h³ p_r] / [6 μ ln(R_o/R_i)]; (2) ketergantungan kubik atas tebal film h³; (3) daya pompa H_p = p_s Q / η_pompa dan daya gesek putar H_f pada land; (4) kompromi memilih h (h kecil hemat daya pompa, h besar hemat daya gesek putar).</p>
<h4>Definisi &amp; notasi</h4>
<p>Q = [π h³ p_r] / [6 μ ln(R_o / R_i)] (m³/s); H_p = p_s Q (W); H_f = [π μ ω² (R_o⁴ − R_i⁴)] / (2 h) (W). Sumber: Mott dkk. (2018) Bab 16 §16-9 Pers. (16-10)–(16-12); Khonsari & Booser (2017) Bab 10 §10.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan tebal film target h (umumnya 25–75 µm) dan viskositas μ. 2) Hitung Q = π h³ p_r / [6 μ ln(R_o/R_i)]. 3) Hitung daya hidraulik pompa H_p = p_s Q (lalu bagi efisiensi pompa ~0,75 untuk daya motor). 4) Pada poros berputar, hitung juga daya gesek land H_f dan optimalkan h agar H_p + H_f minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan contoh Subbab 15.A (R_o = 60 mm, R_i = 30 mm, p_r = 4,086 MPa, p_s = 7,0 MPa) dengan celah desain h = 0,040 mm (4,0 × 10⁻⁵ m) dan μ = 0,035 Pa·s. Laju aliran yang keluar melalui sill adalah Q = [π (4,0 × 10⁻⁵)³ × 4,086 × 10⁶] / [6 × 0,035 × ln(2,0)] = 8,215 × 10⁻⁷ / 0,14556 = 5,64 × 10⁻⁶ m³/s (0,339 L/menit). Daya hidraulik pompa H_p = 7,0 × 10⁶ × 5,64 × 10⁻⁶ = 39,5 W. Latihan: Berapa kali lipat Q melonjak bila celah h membesar menjadi 0,080 mm?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan aliran laminer tak termampatkan dengan dinding sejajar sempurna; efek pemanasan fluida melalui sill tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.A dan menuju Subbab 15.C soal peran kompensator dalam menciptakan kekakuan film.</p>
<h4>Kesalahan umum</h4>
<p>Memilih celah h yang terlalu besar (misal 150 µm) dengan asumsi lebih aman, padahal kebutuhan debit pompa dan daya pompa naik 3,75³ ≈ 53 kali lipat.</p>
</details>
<details>
<summary><h3>C. Kompensator Aliran (Kapiler, Orifice, dan Katup Aliran Konstan) serta Kekakuan Film k_h</h3></summary>
<p><strong>Catatan:</strong> Membahas elemen pembatas (restrictor) antara manifold pompa bertekanan p_s dan kantong p_r yang wajib ada agar bantalan punya kekakuan positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas fungsi kompensator kapiler dan orifice, tentukan rasio tekanan desain β_r = p_r / p_s, serta menghitung kekakuan film k_h = −dW/dh.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) mengapa pompa bertekanan konstan tanpa resistor punya kekakuan nol (tidak stabil pada beban berubah); (2) cara kerja kapiler (laminer, Q ∝ Δp/μ) dan orifice (turbulen, Q ∝ √Δp); (3) rasio optimum β_r = p_r / p_s = 0,50 (kapiler) dan 0,67 (orifice) untuk kekakuan maksimum; (4) perbandingan kekakuan kapiler vs. orifice.</p>
<h4>Definisi &amp; notasi</h4>
<p>β_r = p_r / p_s; untuk kompensator kapiler: k_h = [3 W / h] × (1 − β_r) (N/m) dengan β_r_opt = 0,50 → k_h = 1,5 W / h; untuk orifice (pada beban W dan celah h): k_h = (3 W / h) × [(1 − β_r) / (1 − 0,5 β_r)], yang memberi k_h = 2,0 W/h saat β_r = 0,50 dan k_h = 1,5 W/h saat β_r = 0,67 (titik kekakuan maksimum pada tekanan pasok p_s dan celah h konstan). Sumber: Hamrock dkk. (2004) Bab 10 §10.3; Khonsari & Booser (2017) Bab 10 §10.3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih tipe kompensator: kapiler (tahan perubahan suhu karena μ di kapiler dan sill saling meniadakan, ukuran panjang l_c, diameter d_c) atau orifice (lebih kompak dan kekakuan lebih tinggi). 2) Tetapkan rasio β_r = p_r / p_s = 0,50 untuk kapiler (p_s = 2 p_r). 3) Hitung kekakuan k_h = 1,5 W / h dan cek defleksi δ = ΔW / k_h.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan hidrostatik dengan kompensator kapiler memikul beban nominal W = 25.000 N pada tebal film h = 40 µm (4,0 × 10⁻⁵ m) dengan rasio β_r = p_r / p_s = 0,50 (p_r = 4,09 MPa, p_s = 8,18 MPa). Kekakuan film hidrauliknya adalah k_h = 1,5 × 25.000 / (4,0 × 10⁻⁵) = 9,375 × 10⁸ N/m = 937,5 N/µm. Bila beban bertambah tiba-tiba ΔW = 3.000 N, film hanya memampat δ = 3.000 / 937,5 = 3,20 µm. Latihan: Mengapa kompensator kapiler lebih kebal atas fluktuasi viskositas oli dibanding orifice?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis kekakuan statis satu kantong dengan pompa tekanan konstan; dinamika peredaman fluida bergetar (squeeze-film) di luar subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 15.B dan menuju Subbab 15.D soal konfigurasi multi-kantong dan sistem jacking oil.</p>
<h4>Kesalahan umum</h4>
<p>Menghubungkan dua kantong berlawanan langsung ke satu saluran tanpa kompensator terpisah tiap kantong, hingga seluruh oli lari ke sisi yang celahnya lebih besar dan bantalan ambles di sisi berbeban.</p>
</details>
<details>
<summary><h3>D. Bantalan Hidrostatik Multi-Kantong (4-Recess) dan Sistem Jacking Oil Mesin Berat</h3></summary>
<p><strong>Catatan:</strong> Membahas penerapan kantong ganda berlawanan (opposed pads) pada meja mesin presisi dan kantong jacking oil tunggal di dasar bantalan jurnal turbin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas keunggulan bantalan berlawanan atas kekakuan dua arah serta cara kerja sistem jacking oil sementara saat start/stop turbin.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) bantalan meja perkakas (opposed-pad) yang menggandakan kekakuan dan membatalkan gaya preload; (2) bantalan jurnal hidrostatik 4-kantong (kompensator individu tiap kantong); (3) desain pocket jacking oil kecil di kuadran bawah bantalan hidrodinamik berat untuk mengangkat poros saat putaran kurang dari 50 rpm.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kekakuan opposed-pad simetris: k_total ≈ 2 k_tunggal = 3 W_preload / h; tekanan jacking oil umum: 8–15 MPa pada luas kantong kecil. Sumber: Stachowiak & Batchelor (2014) Bab 5 §5.5; Khonsari & Booser (2017) Bab 10 §10.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk poros/meja perkakas yang menerima beban bolak-balik, gunakan kantong berpasangan berlawanan (opposed) atau 4 kantong keliling dengan 4 kompensator terpisah. 2) Untuk bantalan turbin/generator berat, cukup pasang 1 kantong jacking oil di dasar bantalan hidrodinamik (6–10% luas proyeksi) yang dipasok pompa tekanan tinggi khusus saat putaran di bawah batas lift-off.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rotor generator berbobot W = 60.000 N per bantalan memakai bantalan jurnal hidrodinamik berdiameter 250 mm dan panjang 200 mm. Di dasar selongsong (180° dari puncak) dibuat kantong jacking oil berluas efektif A_e = 5.000 mm² = 5,0 × 10⁻³ m². Saat turning gear berputar 3 rpm, pompa jacking memasok tekanan kantong p_r = 60.000 / 5,0 × 10⁻³ = 12,0 MPa untuk mengangkat poros setebal ~30 µm tanpa gesekan logam. Setelah mencapai 600 rpm, pompa jacking dimatikan dan bantalan bekerja secara hidrodinamik murni. Latihan: Mengapa alur jacking oil dilarang mengganggu operasi hidrodinamik saat pompa jacking dimatikan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: konsep arsitektur multi-kantong dan integrasi jacking oil; analisis aliran silang antar-kantong 2D perlu pemodelan numerik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori hidrostatik Subbab 15.A–15.C dengan praktik turbin industri.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan saluran jacking oil tanpa katup searah (check valve) bertekanan tinggi saat pompa jacking dimatikan, hingga tekanan hidrodinamik utama bocor balik lewat saluran jacking.</p>
</details>
<details>
<summary><h3>E. Kriteria Pemilihan Hidrostatik vs. Hidrodinamik dan Keamanan Kegagalan Pompa</h3></summary>
<p><strong>Catatan:</strong> Menyajikan perbandingan teknis–ekonomis antara bantalan hidrostatik dan hidrodinamik serta persyaratan pengamanan bila pompa hidrostatik mati mendadak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memutuskan kapan sistem hidrostatik sepadan dengan biayanya dan merancang pengaman kegagalan pasokan (akumulator / material darurat).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kelebihan hidrostatik (gesekan nyaris nol pada N=0, akurasi posisi sub-mikron, kekakuan tinggi di semua kecepatan); (2) kelemahan (kompleksitas pompa tekanan tinggi, kebocoran, biaya perawatan); (3) sistem pengaman akumulator hidraulik dan interlock trip motor utama saat tekanan pasok p_s turun.</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat trip keselamatan: p_s kurang dari 0,7 p_s,nominal → aktivasi akumulator + perintah coast-down trip. Sumber: Mott dkk. (2018) Bab 16 §16-9; Hamrock dkk. (2004) Bab 10 §10.1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih hidrostatik hanya bila dibutuhkan akurasi gerak sangat tinggi (spindle mesin gerinda presisi, teleskop), beban berat berkecepatan sangat lambat, atau siklus start-stop sangat sering di bawah beban penuh. 2) Wajib pasang sensor tekanan diferensial/manifold dan akumulator hidraulik yang sanggup menopang tekanan selama waktu henti poros (coast-down time).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mesin gerinda CNC presisi menuntut kesalahan putaran (runout) spindel kurang dari 0,5 µm dari 50 rpm hingga 3.000 rpm. Bantalan hidrodinamik tidak mampu mempertahankan posisi pusat tetap karena sudut sikap φ dan eksentrisitas ε berubah atas kecepatan; dipilih bantalan hidrostatik 4-kantong dengan akumulator pengaman berkapasitas 30 detik agar spindel sempat berhenti tanpa kontak logam jika listrik padam. Latihan: Sebutkan dua alasan mengapa bantalan hidrostatik tetap dilapisi material anti-macet seperti perunggu/Babbitt.</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembahasan bantalan hidrostatik; analisis ketidaksejajaran poros dan kekasaran permukaan pada bantalan hidrodinamik diulas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dan menuju Bab 16 soal kondisi batas tepi dan toleransi kekasaran.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan bantalan hidrostatik pada pompa industri biasa tanpa interlock tekanan oli dan akumulator, hingga kegagalan sekring pompa langsung menghancurkan permukaan bantalan dalam hitungan detik.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Ketidaksejajaran Jurnal, Kekasaran Permukaan, dan Batas Tebal Film Izin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji penyimpangan kondisi ideal akibat defleksi lentur poros (misalignment) dan kekasaran mikroskopis permukaan, yang tentukan batas bawah tebal film minimum h_0,izin.</p>
<details>
<summary><h3>A. Pengaruh Defleksi Lentur Poros dan Ketidaksejajaran atas Tebal Film Tepi (h_edge)</h3></summary>
<p><strong>Catatan:</strong> Hitung kemiringan sumbu jurnal θ_m dalam bantalan akibat beban lentur poros serta penurunan tebal film di tepi bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penurunan tebal film tepi Δh_edge = (L / 2) tan θ_m dan memverifikasi margin aman atas kontak tepi.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) sumber ketidaksejajaran (lenturan elastis poros di bawah beban roda gigi/sabuk, kesalahan pemesinan rumah bantalan); (2) jarak penurunan tepi pada setengah panjang bantalan: Δh_edge = 0,5 L θ_m; (3) konsekuensi rasio L/D terlalu besar; (4) aturan praktis batas kemiringan izin θ_m ≤ (0,3–0,5) × (2 c / L).</p>
<h4>Definisi &amp; notasi</h4>
<p>Δh_edge = (L / 2) × θ_m (mm); h_edge = h_0 − Δh_edge (pendekatan geometris awal); batas kasar: θ_m_max kurang dari h_0 / (0,5 L). Sumber: Khonsari & Booser (2017) Bab 8 §8.9; ISO 7902-1 (2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung sudut kemiringan lentur poros θ_m (rad) pada posisi bantalan dari analisis defleksi poros (Buku 01/03). 2) Hitung pengurangan celah tepi Δh_edge = 0,5 L θ_m. 3) Periksa sisa film tepi h_edge = h_0 − Δh_edge; nilai ini harus tetap melampaui batas kekasaran gabungan (Subbab 16.B). 4) Jika h_edge terlalu kecil, perpendek L (turunkan L/D) atau gunakan rumah bantalan swa-selaras (self-aligning spherical seat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah poros mengalami kemiringan lentur di bantalan θ_m = 0,00025 rad (0,25 mrad). Bantalan punya panjang L = 80 mm dan tebal film minimum nominal pusat h_0 = 20 µm. Pengurangan tebal film akibat kemiringan pada tepi bantalan adalah Δh_edge = (80 / 2) × 0,00025 = 40 × 0,00025 = 0,010 mm = 10 µm, menyisakan h_edge = 20 − 10 = 10 µm. Jika L diperpanjang menjadi 140 mm, Δh_edge menjadi 17,5 µm dan tepi nyaris menyentuh logam (h_edge = 2,5 µm). Latihan: Hitung L maksimum bila Δh_edge dibatasi ≤ 8 µm pada θ_m = 0,0004 rad.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan pendekatan kinematika garis lurus untuk memperkirakan hilangnya celah tepi; deformasi elastis lokal Babbitt di tepi tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas L/D (Bab 5.C) dengan analisis defleksi poros dan menyiapkan evaluasi kekasaran pada Subbab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Memperpanjang bantalan hingga L/D = 1,8 pada poros lentur berbentang panjang dengan anggapan h_0 pusat menjadi lebih tebal, padahal tepi bantalan mengalami kontak logam berat.</p>
</details>
<details>
<summary><h3>B. Rasio Tebal Film Spesifik (λ = h_0 / σ_q) dan Batas Aman Kekasaran Permukaan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan kriteria mikro-geometri kekasaran permukaan untuk menjamin tidak terjadi kontak puncak asperitas saat operasi tunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi data gambar teknik R_a menjadi kekasaran RMS (R_q), menghitung σ_q gabungan, dan tentukan syarat h_0,min atas dasar λ_izin.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) hubungan empiris permukaan gerinda/bubut halus R_q ≈ 1,25 R_a; (2) kekasaran gabungan σ_q = √(R_q,poros² + R_q,bantalan²); (3) batas transisi λ = h_0 / σ_q ≥ 3,0–4,0 untuk bebas keausan hidrodinamik penuh; (4) penambahan margin kekasaran ke batas h_0,izin.</p>
<h4>Definisi &amp; notasi</h4>
<p>R_q ≈ 1,25 R_a; σ_q = √(R_q1² + R_q2²); syarat film penuh: λ = h_0 / σ_q ≥ 3,0 (aman industri ≥ 4,0–5,0). Sumber: Hamrock dkk. (2004) Bab 3 §3.6; Stachowiak & Batchelor (2014) Bab 10 §10.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil nilai kekasaran R_a,poros dan R_a,bantalan dari spesifikasi manufaktur. 2) Konversi ke R_q ≈ 1,25 R_a (bila R_q tidak terukur langsung). 3) Hitung σ_q = √(R_q1² + R_q2²). 4) Tetapkan h_0,izin ≥ 4,0 σ_q (atau ≥ nilai minimum praktis 8–15 µm memperhitungkan kemiringan dan partikel).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jurnal poros digerinda dengan R_a1 = 0,30 µm (R_q1 ≈ 0,375 µm) dan selongsong Babbitt dibor halus dengan R_a2 = 0,60 µm (R_q2 ≈ 0,750 µm). Kekasaran gabungan σ_q = √(0,375² + 0,750²) = √(0,1406 + 0,5625) = √0,7031 = 0,839 µm. Untuk menjamin operasi hidrodinamik penuh (λ ≥ 5,0), tebal film minimum di tepi harus melampaui 5,0 × 0,839 = 4,2 µm. Setelah ditambah margin ketidaksejajaran 10 µm, maka h_0 pusat harus ≥ 14,2 µm. Latihan: Hitung σ_q jika poros dipoles hingga R_a1 = 0,15 µm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kriteria statistik ketinggian puncak asperitas; analisis pelumasan mikro-hidrodinamik EHD pada daerah campuran berada di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 16.A dan merangkum syarat batas h_0,izin pada Subbab 16.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan nilai R_a langsung sebagai tinggi puncak maksimum R_t/R_z: nilai R_z puncak-ke-lembah di permukaan gerinda bisa mencapai 4–6 kali R_a.</p>
</details>
<details>
<summary><h3>C. Penetapan Batas Tebal Film Minimum Izin (h_0,izin) Menurut Ukuran Poros dan Standar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pedoman penetapan nilai h_0,izin akhir yang menggabungkan kekasaran permukaan, kemiringan poros, dan ukuran partikel kontaminan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan batas h_0,izin yang realistis sesuai diameter poros d dan jenis mesin memakai korelasi standar (DIN 31652 / ISO 7902 / Shigley).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) korelasi empiris batas h_0,izin atas diameter poros d (misal h_0,izin ≈ 5 + 0,1 d dalam µm atau 0,00025 d + 2,5 µm sebagai panduan awal); (2) batas praktis per kategori mesin (otomotif/kecil 3–8 µm, industri umum 12–20 µm, turbin besar 25–40 µm); (3) verifikasi akhir h_edge ≥ h_limit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Panduan praktis Trumpler / Shigley: h_0,min ≈ 0,005 + 0,00004 d (mm) atau standar industri ISO 7902-3 untuk batas transisi h_lim. Sumber: Budynas & Nisbett (2020) Bab 12 §12-8; ISO 7902-3 (2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung batas kekasaran 4 σ_q dan pengurangan tepi Δh_edge. 2) Bandingkan dengan rumus batas empiris h_0,izin atas dasar diameter d dan kualitas filtrasi. 3) Ambil nilai terbesar sebagai h_0,izin desain. 4) Jika h_0 hasil Raimondi–Boyd kurang dari h_0,izin, revisi viskositas, L/D, atau kelonggaran c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bantalan pompa industri berdiameter d = 80 mm, batas transisi kekasaran 5 σ_q = 4,2 µm dan Δh_edge = 8,0 µm. Menggunakan rumus batas praktis Trumpler h_0,min ≈ 5 + 0,04 × 80 = 8,2 µm (atau standar konservatif industri 12–15 µm), ditetapkan h_0,izin = 15 µm. Apabila desain awal memberi h_0 = 11 µm, desain ditolak dan viskositas dinaikkan dari ISO VG 32 ke ISO VG 46. Latihan: Tentukan h_0,izin untuk poros turbin d = 200 mm menurut panduan praktis tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan aturan keputusan nilai ambang desain h_0,izin; teknik mitigasi kemiringan melalui rumah swa-selaras dan crowning diulas di Subbab 16.D.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan hasil Subbab 16.A dan 16.B menjadi satu ambang batas tunggal desain.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas otomotif 3 µm (yang ditopang filtrasi sangat halus dan poros pendek super kaku) pada bantalan industri lapangan berbentang panjang.</p>
</details>
<details>
<summary><h3>D. Mitigasi Ketidaksejajaran: Rumah Bantalan Swa-Selaras, Chamfer Tepi, dan Axial Crowning</h3></summary>
<p><strong>Catatan:</strong> Membahas solusi desain mekanis untuk mencegah beban tepi (edge loading) bila defleksi poros sulit diperkecil lagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara rumah bantalan dudukan sferis (spherical seat), pembuatan talang/mahkota ringan (crowning) di tepi selongsong, dan pengurangan rasio L/D.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) dudukan sferis (spherical self-aligning housing) untuk menyelaraskan selongsong atas sumbu poros saat perakitan dan operasi beban statis; (2) profil mahkota (axial crowning) 5–15 µm di kedua ujung selongsong; (3) batasan rumah sferis atas gaya gesek koreksi saat poros bergetar dinamis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman relief tepi (edge crowning): δ_crown ≈ Δh_edge = (0,5 L) θ_m (umumnya 5–20 µm pada 15% panjang ujung). Sumber: Khonsari & Booser (2017) Bab 8 §8.9; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika kemiringan berasal dari kesalahan pemasangan struktur rangka (static misalignment), pilih rumah bantalan berpenampang luar sferis (spherical-seated pillow block). 2) Jika kemiringan berasal dari lenturan beban dinamis yang konstan arahnya, perpendek L/D hingga ≤ 0,6 atau terapkan axial crowning ringan pada selongsong. 3) Hindari pengikatan baut pengunci yang mematikan kebebasan putar dudukan sferis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros kipas industri dengan L/D = 1,0 (L = 70 mm) dipasang pada rangka baja las yang berisiko terpuntir saat pengencangan baut pondasi 1,5 mrad. Untuk mencegah edge loading 0,035 × 1,5 = 52 µm yang pasti merusak bantalan kaku, dipilih pillow-block dengan dudukan bola sferis (spherical seat) yang membuat selongsong menyesuaikan sudut sumbu poros otomatis saat perakitan. Latihan: Mengapa spherical seat kurang efektif meredam kemiringan dinamis berfrekuensi tinggi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: fitur mekanis anti-misalignment; prosedur kalibrasi kelurusan kopling laser tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari Subbab 16.A–16.C dan menuju Subbab 16.E soal beban kejut dan run-in awal.</p>
<h4>Kesalahan umum</h4>
<p>Memasang pin anti-putar (anti-rotation dowel) yang terlalu ketat pada dudukan sferis hingga bola sferis macet dan tidak bisa bergerak menyelaraskan diri.</p>
</details>
<details>
<summary><h3>E. Proses Run-In (Break-In) Awal dan Toleransi Beban Sesaat</h3></summary>
<p><strong>Catatan:</strong> Membahas penyesuaian mikro-topografi permukaan bantalan dan jurnal selama jam-jam pertama operasi (running-in).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun protokol run-in bertahap untuk menurunkan tinggi puncak asperitas tanpa memicu keausan lekat (scuffing).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) perubahan kekasaran R_a dan R_pk selama fase run-in; (2) prosedur peningkatan kecepatan dan beban bertahap (misal 25%, 50%, 75%, 100% beban selama 2–4 jam); (3) pemantauan suhu rumah bantalan dan pengecekan serpihan logam pada filter pertama setelah run-in.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target pasca run-in: penurunan tinggi puncak (reduced peak height R_pk) 40–60% di permukaan lunak tanpa kenaikan suhu melebihi ΔT_desain + 10 °C. Sumber: Stachowiak & Batchelor (2014) Bab 10 §10.4; Khonsari & Booser (2017) Bab 9 §9.6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sebelum start pertama, pastikan sirkuit oli sudah dibilas (flushing) dan bertekanan pre-lube. 2) Jalankan mesin pada beban ringan/tanpa beban dan pantau stabilitas suhu T_b selama 30–60 menit. 3) Naikkan beban bertahap (50% → 75% → 100%) sambil memantau tren suhu agar tidak melonjak mendadak. 4) Inspeksi atau ganti elemen filter oli setelah 24–50 jam pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah pemasangan bantalan Babbitt baru pada kompresor 250 kW, teknisi menjalankan protokol run-in 4 tahap: 30 menit tanpa beban (suhu rumah bantalan stabil di 48 °C), 1 jam pada 50% beban (stabil 56 °C), 1 jam pada 75% beban (61 °C), lalu 100% beban (65 °C). Saat filter inspeksi dibuka pasca 50 jam, hanya ditemukan debu halus normal tanpa serpihan putih Babbitt. Latihan: Apa tindakan segera jika suhu bantalan terus menanjak melewati 85 °C pada tahap beban 50%?</p>
<h4>Batas Cakupan</h4>
<p>Menutup rangkaian pembahasan kondisi permukaan dan perakitan aktual sebelum memasuki diagnosis getaran dan kegagalan pada Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dan menuju Bab 17 soal dinamika rotor, kavitasi, dan diagnosis kerusakan.</p>
<h4>Kesalahan umum</h4>
<p>Langsung membebani mesin baru pada 100% kapasitas di jam ke-0 tanpa fase run-in dan tanpa membilas serpihan las/geram dalam pipa oli pasok.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Dinamika Rotor Dasar, Oil Whirl, Kavitasi Film Minyak, dan Diagnosis Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fenomena instabilitas fluida-struktur (oil whirl &amp; oil whip), kerusakan kavitasi, serta metode identifikasi akar masalah dari pola cacat visual permukaan bantalan.</p>
<details>
<summary><h3>A. Mekanisme Oil Whirl dan Oil Whip pada Bantalan Jurnal Kecepatan Tinggi</h3></summary>
<p><strong>Catatan:</strong> Mengulas timbulnya getaran subsinkron (~0,42–0,48 × frekuensi putar) akibat aliran rata-rata oli yang mendorong jurnal mengorbit dalam celah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali gejala oil whirl vs. oil whip pada spektrum getaran serta menghitung frekuensi ambang instabilitas.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) kecepatan aliran rata-rata keliling oli (~0,5 ω) yang memicu pusaran jurnal pada f_whirl ≈ (0,42–0,48) f_putar; (2) perbedaan oil whirl (frekuensi mengikuti kenaikan rpm) vs. oil whip (frekuensi terkunci di frekuensi pribadi pertama rotor f_n1 saat ω ≈ 2 ω_n1); (3) mengapa bantalan berbeban sangat ringan (ε kurang dari 0,3) dan silindris murni paling rentan.</p>
<h4>Definisi &amp; notasi</h4>
<p>f_whirl ≈ (0,42 hingga 0,48) × f_putar (Hz); ambang onset oil whip: n_whip ≈ 2 × n_kritis_1 (rpm). Sumber: Khonsari & Booser (2017) Bab 8 §8.10; Norton (2020) Bab 11 §11.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung frekuensi kritis lentur pertama rotor n_cr1 (rpm). 2) Periksa rasio eksentrisitas ε saat kerja: jika ε kurang dari 0,35 pada n lebih dari 1,8 n_cr1, waspadai risiko oil whirl/whip. 3) Cek spektrum FFT getaran: puncak tajam di 0,42–0,48× rpm menandakan oil whirl; puncak terkunci pada n_cr1 saat rpm terus naik menandakan oil whip berbahaya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rotor kompresor ringan punya kecepatan kritis pertama n_cr1 = 4.200 rpm dan bekerja pada 9.500 rpm (f_putar = 158,3 Hz) dengan bantalan silindris murni pada ε = 0,22. Pada spektrum getaran muncul puncak subsinkron beramplitudo besar di 70 Hz (70 / 158,3 = 0,442× f_putar ≈ f_cr1 = 4.200/60 = 70 Hz). Karena n_operasi lebih dari 2 n_cr1 dan frekuensi terkunci di 70 Hz, terdiagnosis terjadi oil whip penuh. Latihan: Mengapa menaikkan viskositas oli secara sembarangan justru sering memperparah oil whirl?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: mekanisme fisik dan deteksi frekuensi; hitungan penuh delapan koefisien kekakuan–redaman bantalan [K] dan [C] berada pada mata kuliah dinamika rotor lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan posisi eksentrisitas ε (Bab 5–6) ke stabilitas dinamik dan menuju desain bantalan anti-whirl pada Subbab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap getaran 0,45× sebagai ketidakseimbangan massa (unbalance, yang selalu tepat 1× rpm) lalu mencoba menyeimbangkan rotor berulang kali tanpa hasil.</p>
</details>
<details>
<summary><h3>B. Bantalan Anti-Whirl: Elliptical (Lemon Bore), Pressure-Dam, dan Tilting-Pad Journal</h3></summary>
<p><strong>Catatan:</strong> Membahas modifikasi geometri selongsong bantalan jurnal untuk menumpas instabilitas oil whirl/whip pada mesin berkecepatan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih tipe bantalan jurnal penstabil (elliptical, 3-lobe, pressure-dam, atau tilting-pad) sesuai tingkat keparahan instabilitas dan biaya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) bantalan elliptical/lemon-bore (celah horizontal lebih besar dari vertikal untuk memberi beban awal/preload); (2) pressure-dam (kantong undakan di setengah atas untuk menekan poros ke bawah); (3) multi-lobe (3-lobe / 4-lobe); (4) tilting-pad journal bearing (4–5 sepatu yang menghilangkan kekakuan silang k_xy, bebas oil whirl secara mutlak).</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor preload geometris: m_p = 1 − (c_b / c_p), dengan c_b = kelonggaran terpasang dan c_p = kelonggaran terkeliling pad (umumnya m_p = 0,3–0,6); tilting-pad punya kekakuan silang k_xy = k_yx ≈ 0. Sumber: Khonsari & Booser (2017) Bab 8 §8.10; ISO 7902-1 (2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika oil whirl ringan muncul pada mesin standar, ubah ke bantalan elliptical (lemon bore) atau pressure-dam dengan menambah preload ke bawah. 2) Untuk mesin turbomachinery berkecepatan sangat tinggi (lebih dari 2× n_cr1) dan berbeban ringan (kompresor sentrifugal, turbin gas), wajib pilih tilting-pad journal bearing (4 atau 5 pad) dengan preload m_p = 0,3–0,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan kasus kompresor 9.500 rpm (Subbab 17.A) yang mengalami oil whip pada bantalan silindris murni. Solusi paling andal adalah mengganti selongsong silindris menjadi 5-pad tilting-pad journal bearing (konfigurasi load-between-pad) dengan preload m_p = 0,40. Karena tiap pad bebas berputar mengikuti sudut jurnal, gaya silang pemicu whirl lenyap (k_xy ≈ 0) hingga getaran subsinkron 70 Hz hilang total. Latihan: Apa kerugian utama mengganti bantalan silindris menjadi tilting-pad dari sisi perawatan dan ukuran rumah?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemilihan arsitektur geometri penstabil; optimasi numerik koefisien dinamik tiap pad berada di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan masalah Subbab 17.A dan menuju Subbab 17.C soal kavitasi film minyak.</p>
<h4>Kesalahan umum</h4>
<p>Memasang bantalan pressure-dam secara terbalik arah putarannya, hingga kantong undakan tidak membangun tekanan penekan ke bawah dan poros justru terangkat.</p>
</details>
<details>
<summary><h3>C. Erosi Kavitasi Film Minyak pada Zona Divergen dan Beban Dinamis</h3></summary>
<p><strong>Catatan:</strong> Membahas kerusakan permukaan Babbitt akibat terbentuknya dan pecahnya gelembung uap/gas di zona tekanan rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kavitasi aliran (flow cavitation) dari kavitasi isapan beban dinamis (suction cavitation) serta tentukan tindakan mitigasi yang tepat.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) mekanisme implosi gelembung mikroskopis yang mengikis butiran Babbitt berlubang-lubang tajam (pitting); (2) kavitasi di tepi alur oli akibat perubahan luas mendadak; (3) kavitasi isapan pada mesin torak akibat pergerakan cepat jurnal menjauhi dinding; (4) mitigasi: menaikkan tekanan pasok p_s, melandaikan tepi alur, atau mengurangi kadar udara terlarut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat bebas kavitasi isapan: p_lokal lebih dari p_uap_oli; menaikkan p_s dari 0,15 MPa ke 0,35 MPa menekan radius gelembung implosi secara drastis. Sumber: Stachowiak & Batchelor (2014) Bab 4 §4.4; Khonsari & Booser (2017) Bab 9 §9.6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa lokasi lubang erosi: jika terletak tepat di hilir lubang/alur pasok atau zona divergen 190°–230°, penyebabnya adalah kavitasi aliran/isapan. 2) Haluskan transisi sudut masuk/keluar alur oli (berikan chamfer/blend radius). 3) Naikkan tekanan pasok p_s (atau kurangi kelonggaran yang terlalu longgar) dan periksa tangki oli dari busa/aerasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Inspeksi bantalan utama mesin diesel kecepatan menengah memperlihatkan lubang-lubang erosi kasar bertepi tajam tepat 15° di hilir alur keliling di sisi tak terbebani, sementara sisi berbeban masih mulus. Tidak ditemukan partikel abrasif keras. Pola ini khas erosi kavitasi isapan akibat jatuh tekanan lokal dan busa oli. Mitigasi dilakukan dengan menaikkan tekanan pasok p_s dari 0,20 MPa ke 0,35 MPa serta membuang sudut tajam di tepi alur. Latihan: Bagaimana membedakan pitting akibat kavitasi dari pitting akibat retak fatik Babbitt?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: identifikasi pola erosi kavitasi dan perbaikan geometri/tekanan pasok; pemodelan dinamika gelembung Rayleigh–Plesset di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kondisi batas kavitasi Subbab 4.E dan menuju Subbab 17.D soal diagnosis cacat visual lainnya.</p>
<h4>Kesalahan umum</h4>
<p>Mengira lubang erosi kavitasi sebagai korosi kimia lalu mengganti merek oli tanpa memperbaiki geometri alur tajam atau tekanan pasok p_s yang terlalu rendah.</p>
</details>
<details>
<summary><h3>D. Diagnosis Visual Kegagalan Bantalan: Abrasi, Kelelahan (Fatigue), Korosi, dan Listrik (EDM)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun panduan identifikasi akar masalah kegagalan bantalan atas dasar ciri fisik permukaan selongsong yang dibongkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendiagnosis enam modus kegagalan utama bantalan (abrasi, fatik, wiping/seizure, korosi, ketidaksejajaran, dan erosi listrik) dari ciri visualnya.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) goresan melingkar + partikel tertanam = abrasi/filtrasi buruk; (2) retak pola mosaik/batu bata (mud-flat cracking) + pengelupasan kepingan = fatik beban/suhu berlebih; (3) lelehan logam terseret searah putaran = wiping/kekurangan oli atau kelonggaran terlalu sempit; (4) warna hitam/cokelat terkikis selektif pada fasa timbal = korosi asam; (5) pola frosted/kawah mikro seragam = arus poros listrik (EDM).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pola diagnostik 6 modus: Abrasi (goresan sejajar arah putar), Fatik (retak mosaik tanpa leleh), Wiping (lapisan tergeser plastis), Korosi (terkikis selektif/gelap), Misalignment (aus berat di satu tepi), EDM (fluting/frosting kawah mikro). Sumber: Khonsari & Booser (2017) Bab 9 §9.6; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Dokumentasikan posisi cacat atas jam arah beban dan tepi bantalan sebelum membersihkan oli. 2) Cocokkan morfologi permukaan (gores, retak mosaik, leleh, kawah mikro, aus tepi) dengan daftar ciri modus kegagalan. 3) Tangani akar penyebabnya (perbaiki filter, periksa pentanahan poros VFD, tambah kelonggaran, atau cek keselarasan) sebelum memasang bantalan baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat membongkar bantalan motor penggerak VFD 400 kW, ditemukan permukaan Babbitt tampak buram keabu-abuan (frosted) di seluruh zona beban minimum dengan kawah-kawah mikroskopis seragam berdiameter ~10 µm di bawah kaca pembesar, namun suhu operasi normal (62 °C) dan filter bersih. Gejala ini didiagnosis sebagai kerusakan pelepasan muatan listrik (EDM shaft current) dari inverter VFD; solusinya adalah memasang sikat pentanahan poros (shaft grounding brush) dan isolasi rumah bantalan sisi non-drive. Latihan: Ciri visual apa yang membedakan wiping akibat celah terlalu sempit vs. ketidaksejajaran?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis kegagalan visual selongsong bantalan; teknik diagnostik analisis spektrum getaran lanjutan atau uji laboratorium oli (ferrografi) dibahas terpisah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 17.C dan menuju Subbab 17.E soal pemantauan kondisi saat operasi.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengganti bantalan yang rusak dengan komponen baru tanpa mendiagnosis akar kegagalan (misal membiarkan arus poros VFD atau poros miring), yang memicu bantalan baru rusak ulang dalam waktu singkat.</p>
</details>
<details>
<summary><h3>E. Pemantauan Kondisi Operasi: Sensor Suhu RTD, Proximity Probe, dan Batas Alarm–Trip</h3></summary>
<p><strong>Catatan:</strong> Membahas pemasangan instrumen pemantau kesehatan bantalan saat beroperasi untuk mencegah kerusakan katastropik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan lokasi pemasangan sensor suhu RTD/termokopel dan sensor getaran eddy-current (proximity probe) serta tentukan ambang batas alarm dan trip.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) pemasangan RTD tertanam di balik lapisan Babbitt tepat di zona beban maksimum (h_0/p_max) alih-alih di aliran oli buangan; (2) sepasang proximity probe X–Y bersudut 90° untuk membaca orbit poros dan posisi rata-rata jurnal; (3) penetapan batas Alarm dan Trip (misal Babbitt: Alarm 95–100 °C, Trip 110–115 °C).</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas tipikal RTD Babbitt tertanam: Normal 65–85 °C, Alarm 95–100 °C, Trip 110–115 °C; batas getaran relatif poros (API 610 / ISO 7919-3): Alarm ≈ 0,4–0,5 c_d, Trip ≈ 0,6–0,7 c_d. Sumber: ISO 7919-3 (2009); Khonsari & Booser (2017) Bab 9 §9.5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tanamkan sensor RTD 2–3 mm di bawah permukaan Babbitt tepat pada zona tekanan maksimum (sekitar 15°–30° searah putaran dari garis beban). 2) Pasang dua proximity probe terpisah 90° untuk memantau orbit dinamis dan celah rata-rata. 3) Tetapkan nilai Alarm 10–15 °C di atas suhu operasi normal puncak dan Trip di bawah batas pelunakan Babbitt (~115 °C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan turbin berdiameter d = 120 mm (c_d = 0,150 mm = 150 µm) beroperasi normal dengan suhu RTD Babbitt tertanam 78 °C dan getaran puncak-ke-puncak poros 32 µm. Berdasarkan panduan industri, ditetapkan batas suhu Alarm = 95 °C dan Trip = 110 °C, serta batas getaran Alarm = 0,45 × 150 = 67,5 µm (dibulatkan 65 µm) dan Trip = 0,65 × 150 = 97,5 µm (dibulatkan 95 µm). Latihan: Mengapa mengukur suhu oli keluar saja sering terlambat mendeteksi wiping lokal?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: spesifikasi penempatan sensor dan penetapan ambang alarm/trip bantalan; arsitektur PLC/sistem proteksi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dan menuju studi desain terpadu pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan RTD di rumah bantalan bagian atas (zona tak terbebani) atau di pipa pembuangan oli, yang bereaksi lambat dan tetap terbaca rendah saat lapisan Babbitt di zona beban sudah mulai meleleh.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Studi Desain Terpadu: Bantalan Jurnal Poros Turbin dan Pompa Sentrifugal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh tahapan perancangan dari Bab 1 hingga Bab 17 melalui dua studi kasus nyata ujung-ke-ujung: bantalan berumpan tekanan untuk turbin uap kecil dan bantalan swasirkulasi untuk pompa sentrifugal industri.</p>
<details>
<summary><h3>A. Studi Kasus 1 (Bagian 1): Spesifikasi Awal, Pemilihan D, L, c, dan Suaian ISO Bantalan Turbin</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memulai studi kasus terpadu perancangan bantalan jurnal berumpan tekanan untuk poros turbin uap kecil 3.600 rpm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan dimensi awal L, memilih suaian ISO 286-2 (H7/e7 atau H7/f7) dengan [c_min, c_max], dan memeriksa tekanan proyeksi P.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) data masukan turbin (d = 80 mm, W = 7.680 N, n = 3.600 rpm → N = 60 rps, suhu masuk oli T_in = 50 °C, ISO VG 32); (2) pemilihan L/D = 0,75 → L = 60 mm → P = 1,60 MPa; (3) pemilihan suaian 80H7/e7 (c_min = 30 µm, c_max = 60 µm, r/c_nom = 40/0,045 = 889); (4) pemilihan material baja-Babbitt Sn-Sb-Cu.</p>
<h4>Definisi &amp; notasi</h4>
<p>d = 80 mm (r = 40 mm); L = 60 mm (L/D = 0,75); P = 7.680 / (60 × 80) = 1,60 MPa; 80H7 = [0, +30] µm, 80e7 = [−60, −90] µm → c_d ∈ [60, 120] µm → c ∈ [30, 60] µm. Sumber: Budynas & Nisbett (2020) Bab 12 §12-8–12-10; ISO 286-2 (2010).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung tekanan proyeksi P = W/(L·d) dan cek batas material Babbitt (kurang dari 3 MPa). 2) Pilih suaian ISO 286-2 agar rasio c/r berada di rentang kecepatan tinggi (~0,0010–0,0015). 3) Catat c_min = 30 µm, c_nom = 45 µm, dan c_max = 60 µm untuk dievaluasi pada Subbab 18.B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk d = 80 mm, L = 60 mm, W = 7.680 N: P = 7.680 / 4.800 = 1,60 MPa. Dengan suaian 80H7/e7: lubang 80,000–80,030 mm, poros 79,910–79,940 mm, hingga c_min = (80,000 − 79,940)/2 = 0,030 mm (r/c_max_ratio = 1.333) dan c_max = (80,030 − 79,910)/2 = 0,060 mm (r/c_min_ratio = 667), dengan nilai tengah c_nom = 0,045 mm (r/c = 888,9). Kecepatan keliling U = π × 0,080 × 60 = 15,08 m/s (lebih dari 12 m/s), hingga wajib memakai pelumasan berumpan tekanan (ISO VG 32, ρ_15 = 870 kg/m³). Latihan: Hitung ulang P jika L/D diubah menjadi 0,50.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi tahap awal studi kasus 1 pada penetapan geometri dan suaian dingin sebelum iterasi termal dan hidrodinamik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5, 11, dan 12 menuju iterasi termal pada Subbab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Memilih suaian ketat H7/g6 pada poros 80 mm berkecepatan 3.600 rpm (U = 15,1 m/s), memberi c_min terlalu kecil (kurang dari 15 µm) dan suhu operasi melonjak tajam.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 1 (Bagian 2): Iterasi Suhu–Viskositas, Interpolasi L/D = 0,75, dan Cek Kondisi Ekstrem</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengeksekusi iterasi suhu–viskositas dan interpolasi Raimondi–Boyd pada kasus turbin (Subbab 18.A) untuk kelonggaran c_min, c_nom, dan c_max.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan konvergensi T_avg, menghitung h_0, H_f, Q, p_max, dan T_max pada ketiga batas toleransi, serta memeriksa kepatuhan atas h_0,izin.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) persamaan Walther oli ISO VG 32 (ν_40 = 32,0 cSt, ν_100 = 5,4 cSt); (2) iterasi pada c_nom = 45 µm (konvergen di T_avg = 64 °C, μ = 0,0114 Pa·s → S = 888,9² × (0,0114 × 60 / 1,60 × 10⁶) = 0,338); (3) interpolasi L/D = 0,75 dari tabel Raimondi–Boyd; (4) verifikasi c_min = 30 µm (T_max tertinggi) dan c_max = 60 µm (h_0 teraman).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada c_nom = 45 µm (hasil konvergen T_avg = 64 °C, μ = 0,0114 Pa·s): S = 0,338; untuk L/D = 0,75 hasil interpolasi: h_0/c ≈ 0,53 (h_0 = 23,9 µm), (r/c)f ≈ 7,3 (f = 0,00821), H_f ≈ 950 W, Q = 1,22 L/menit, ΔT = 28 °C (T_max = 78 °C). Sumber: Budynas & Nisbett (2020) Bab 12 §12-8–12-10; ASTM D341.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung μ(T_avg) untuk ISO VG 32 pada tebakan awal 60 °C. 2) Hitung S = (r/c)² (μN/P) dan interpolasi parameter L/D = 0,75. 3) Hitung ΔT dan perbarui T_avg hingga konvergen (kurang dari 1 °C). 4) Ulangi untuk c_min = 30 µm dan c_max = 60 µm untuk menjamin T_max(c_min) ≤ 90 °C dan h_0(c_min/c_max) ≥ 18 µm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada c_nom = 45 µm dengan tebakan awal T_avg = 61,3 °C (μ = 0,0125 Pa·s), didapat S = 0,370, h_0 = 24,8 µm, dan H_f = 1.042 W sehingga ΔT naik; iterasi konvergen di T_avg = 64 °C (μ = 0,0114 Pa·s, S = 0,338, h_0/c = 0,53 → h_0 = 23,9 µm, (r/c)f = 7,3 → f = 0,00821, T_f = 2,52 N·m, H_f ≈ 950 W, Q = 1,22 L/menit, ΔT = 28 °C → T_max = 78 °C kurang dari 90 °C). Pada c_min = 30 µm, T_max ≈ 86 °C dan h_0 ≈ 21 µm; pada c_max = 60 µm, h_0 ≈ 23 µm. Latihan: Periksa h_0 atas h_0,izin jika kekasaran gabungan σ_q = 0,8 µm dan Δh_edge = 7 µm.</p>
<h4>Batas Cakupan</h4>
<p>Menyelesaikan hitungan inti hidrodinamik–termal kasus turbin; desain sistem pendukung dan pengamanan getaran diselesaikan di Subbab 18.C.</p>
<h4>Keterkaitan</h4>
<p>Lanjut dari Subbab 18.A dengan metode Bab 7, 8, dan 16.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan evaluasi pada c_min = 30 µm, padahal pada c_min suhu maksimum T_max mendekati batas oksidasi oli dan hanya selisih 4 °C dari batas desain 90 °C.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 1 (Bagian 3): Sistem Pasok Bertekanan, Filtrasi, Anti-Whirl, dan Sensor Proteksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melengkapi desain bantalan turbin (Subbab 18.A–18.B) dengan spesifikasi alur oli, filter, dan instrumen pengaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan alur oli aksial, ukuran filter absolut, kapasitas pendingin/tangki, serta mitigasi stabilitas rotor untuk kasus turbin 3.600 rpm.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) penempatan 2 alur aksial pada garis belahan ±90° sepanjang l_g = 0,75 L = 45 mm (menyisakan land 7,5 mm tiap sisi); (2) tekanan pasok p_s = 0,25 MPa dan kapasitas pompa/cooler untuk 2 bantalan (ΣH_f ≈ 1,9 kW → cooler 2,4 kW); (3) rating filter ≤ 0,5 h_0,min ≈ 10 µm absolut; (4) evaluasi ε ≈ 0,45 (lebih dari 0,35, stabil) serta pemasangan RTD + proximity probe X–Y.</p>
<h4>Definisi &amp; notasi</h4>
<p>l_g = 45 mm; d_filter ≤ 10 µm (β_10 ≥ 200); Q_cooler = 1,25 × 2 × 950 = 2.375 W; Alarm RTD = 95 °C, Trip = 110 °C. Sumber: Khonsari & Booser (2017) Bab 9 §9.4–9.5; ISO 7919-3 (2009).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan posisi alur aksial di luar zona beban bawah agar L = 60 mm tidak terbelah. 2) Pilih filter absolut ≤ 0,5 h_0,min. 3) Cek risiko oil whirl dengan menimbang 3.600 rpm atas 2× n_cr1; bila rotor fleksibel (n_cr1 kurang dari 1.800 rpm), tingkatkan ke profil elliptical bore. 4) Cantumkan spesifikasi RTD dan proximity probe pada gambar susunan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk turbin 2 bantalan ini (h_0_min = 21 µm, H_f ≈ 950 W/bantalan), dipilih saringan oli absolut 10 µm (β_10 ≥ 200), pompa sirkulasi minimum 4,0 L/menit pada p_s = 0,25 MPa, tangki 20 L, dan oil cooler berkapasitas 2,5 kW menjaga T_in = 50 °C. Karena ε = 0,45 berada di zona stabil dan bila n_cr1 = 2.400 rpm (3.600 kurang dari 4.800), selongsong silindris beralur aksial dua sisi sudah stabil tanpa perlu tilting-pad mahal. Latihan: Apa perubahan yang wajib dilakukan bila n_cr1 rotor hanya 1.500 rpm?</p>
<h4>Batas Cakupan</h4>
<p>Menutup studi kasus 1 (bantalan berumpan tekanan); studi kasus 2 untuk bantalan swasirkulasi diulas di Subbab 18.D–18.E.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 10, 16, dan 17 ke dalam satu paket spesifikasi lengkap.</p>
<h4>Kesalahan umum</h4>
<p>Membuat alur oli melingkar 360° pada bantalan L = 60 mm yang sudah pendek, karena akan membelahnya menjadi dua sub-bantalan 27 mm (L'/d = 0,34) dan meruntuhkan tebal film.</p>
</details>
<details>
<summary><h3>D. Studi Kasus 2 (Bagian 1): Bantalan Swasirkulasi Oil-Ring Pompa Sentrifugal 1.450 rpm</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memulai studi kasus kedua: desain bantalan pillow-block swasirkulasi (pelumasan oil-ring) untuk pompa sentrifugal industri tanpa sistem pompa oli luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan dimensi rumah bantalan, cincin oli, grade ISO VG oli, dan menyelesaikan kesetimbangan termal H_gen(T_f) = H_loss(T_f).</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) data masukan pompa (d = 50 mm, W = 3.000 N, n = 1.450 rpm → N = 24,17 rps, U = 3,80 m/s, T_∞ = 30 °C); (2) pemilihan L = 50 mm (L/D = 1,0, P = 1,20 MPa), suaian 50H7/f7 (c_nom = 25 µm → r/c = 1.000), oli ISO VG 68; (3) estimasi luas efektif rumah bantalan A_h = 0,24 m², h_CR = 15,3 W/(m²·°C), α_T = 2; (4) tabulasi H_gen vs. H_loss untuk menemukan T_f*.</p>
<h4>Definisi &amp; notasi</h4>
<p>P = 3.000 / (50 × 50) = 1,20 MPa; H_loss = 15,3 × 0,24 × (T_f − 30) / 2 = 1,836 (T_f − 30) (W). Sumber: Budynas & Nisbett (2020) Bab 12 §12-9; Juvinall & Marshek (2020) Bab 13 §13.11.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi kelayakan oil ring dari kecepatan keliling U = π d N ≤ 12 m/s. 2) Tetapkan L/D = 1,0 dan c_nom dari suaian 50H7/f7 (atau 50H7/e7 jika panas tinggi). 3) Hitung H_gen dan H_loss pada tiga titik T_f (misal 60 °C, 70 °C, 80 °C). 4) Tentukan titik kesetimbangan T_f* dan suhu dinding rumah T_b*.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan U = 3,80 m/s (kurang dari 12 m/s), oil-ring D_ring = 85 mm sangat cocok. Menggunakan oli ISO VG 68 (ρ ≈ 850 kg/m³): pada T_f = 70 °C (ν = 19,5 cSt → μ = 0,0166 Pa·s), S = 1.000² × (0,0166 × 24,17 / 1,20 × 10⁶) = 0,334 → (r/c)f ≈ 7,2 → f = 0,0072 → H_gen = 2π × 24,17 × (0,0072 × 3.000 × 0,025) = 82,0 W, sementara H_loss = 1,836 × (70 − 30) = 73,4 W (suhu masih naik). Pada T_f = 75 °C (μ = 0,0142 Pa·s), S = 0,286 → (r/c)f ≈ 6,3 → f = 0,0063 → H_gen = 71,7 W dan H_loss = 1,836 × 45 = 82,6 W. Interpolasi memberi kesetimbangan pada T_f* = 72,2 °C (T_b* = 51,1 °C). Latihan: Bagaimana T_f* berubah jika rumah bantalan berventilasi buruk (h_CR = 11,4)?</p>
<h4>Batas Cakupan</h4>
<p>Membatasi tahap pertama studi kasus 2 pada kesetimbangan termal dan penentuan T_f*; verifikasi tebal film dan spesifikasi manufaktur diselesaikan di Subbab 18.E.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan prosedur Bab 9 ke dalam kasus desain pompa lengkap.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan c terlalu sempit (misal 15 µm) pada bantalan swasirkulasi yang memicu kenaikan H_gen tanpa pendinginan oli paksa, hingga T_f* melampaui 95 °C.</p>
</details>
<details>
<summary><h3>E. Studi Kasus 2 (Bagian 2): Verifikasi Tebal Film, Kekasaran, Cek Batas Ekstrem, dan Gambar Kerja</h3></summary>
<p><strong>Catatan:</strong> Subbab penutup ini memverifikasi tebal film h_0, λ, p_max, dan margin toleransi pada titik kesetimbangan T_f* = 72,2 °C (Subbab 18.D) lalu menyusun ringkasan gambar teknik akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan audit akhir seluruh kriteria kelayakan desain bantalan pompa dan menyusun lembar spesifikasi siap produksi.</p>
<h4>Poin bahasan</h4>
<p>Pokok: (1) evaluasi kinerja pada T_f* = 72,2 °C (S = 0,313 → h_0/c = 0,64 → h_0 = 16,0 µm pada c_nom = 25 µm); (2) verifikasi c_min = 12,5 µm dan c_max = 37,5 µm; (3) cek kekasaran λ = h_0 / σ_q ≥ 4 dan tekanan puncak p_max kurang dari 5 MPa; (4) kelengkapan catatan gambar kerja (suaian, kekasaran R_a, kekerasan poros, tipe oil ring, dan grade oli).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada T_f* = 72,2 °C, c_nom = 25 µm: S = 0,313, h_0 = 16,0 µm, P/p_max ≈ 0,52 → p_max = 2,31 MPa; jika R_a_poros = 0,25 µm dan R_a_Babbitt = 0,50 µm → σ_q = 0,70 µm → λ = 16,0 / 0,70 = 22,9 (jauh di atas 4). Sumber: Budynas & Nisbett (2020) Bab 12 §12-9–12-10; Mott dkk. (2018) Bab 16 §16-7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung h_0 dan p_max pada titik kesetimbangan T_f* dan periksa batas ekstrem c_min serta c_max. 2) Hitung rasio λ = h_0 / σ_q dan sisa film tepi h_edge setelah dikurangi defleksi poros. 3) Susun daftar periksa gambar kerja akhir (material selongsong, toleransi ISO lubang &amp; poros, kekasaran R_a, kekerasan jurnal, alur distribusi oil ring, segel debu, dan rekomendasi ISO VG 68).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada titik kesetimbangan pompa (T_f* = 72,2 °C, c_nom = 25 µm), didapat h_0 = 16,0 µm dan p_max = 2,31 MPa (aman jauh di bawah batas fatik Babbitt ~10 MPa). Dengan c_min = 12,5 µm (hasil suaian 50H7/f7), suhu naik sedikit ke ~78 °C namun h_0 tetap ~11 µm; pada c_max = 37,5 µm, S turun ke 0,139 (h_0/c = 0,43 → h_0 = 16,1 µm). Spesifikasi akhir gambar teknik: Bushing baja berlapis Babbitt Sn-Sb-Cu 0,5 mm, lubang 50H7, poros baja 220 HB berdiameter 50f7 (R_a ≤ 0,25 µm), pelumasan oil-ring Ø85 mm dengan oli ISO VG 68. Latihan: Susun spesifikasi perubahan bila suhu ruang mesin pompa mencapai 45 °C (T_∞ = 45 °C).</p>
<h4>Batas Cakupan</h4>
<p>Menutup seluruh rangkaian Blueprint Buku 06 soal bantalan luncur hidrodinamik, batas, dan hidrostatik; bantalan gelinding diulas di Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 18 dan mengaitkan ke Blueprint Buku 07 (Bantalan Gelinding: Bola dan Rol).</p>
<h4>Kesalahan umum</h4>
<p>Menerbitkan gambar teknik bantalan tanpa mencantumkan grade viskositas oli (ISO VG) dan batas kekasaran R_a poros, hingga bengkel memasang poros bertekstur kasar dengan oli encer.</p>
</details>
</details>
