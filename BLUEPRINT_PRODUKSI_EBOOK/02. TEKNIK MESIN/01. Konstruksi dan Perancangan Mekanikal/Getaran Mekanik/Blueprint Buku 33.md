<h1>Sunyi yang Dirancang: Isolasi Getaran, Pengukuran, dan Evaluasi ISO 20816</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Transmissibilitas isolator dan kriteria isolasi (frekuensi gangguan di atas √2 × frekuensi sistem); dasar anti-getar dan isolasi mesin serta perpipaan; pengukuran lapangan (akselerometer piezoelektrik, amplifier muatan/IEPE, pemasangan sesuai ISO 5348:2021, dan akuisisi data dasar); analisis spektrum FFT pengantar (fundamental, harmonik, noise floor); interpretasi zona A/B/C/D menurut ISO 20816-1:2016, ISO 20816-3:2022 (beserta catatan pembaruan ISO 20816-3:2026 Group 3 ≤ 15 kW), dan ISO 20816-8:2018 untuk kompresor resiprokal (dasar besaran dan kelas mesin mengikuti Buku 25: Ritme Mesin, Konstruksi dan Perancangan Mekanikal). Buku ini adalah acuan tunggal tabel zona dan interpretasinya untuk seluruh seri; prosedur balancing bukan cakupan buku ini (lihat Buku 54, Konstruksi dan Perancangan Mekanikal); dokumentasi hasil pengukuran. TIDAK membahas penyusunan program predictive maintenance dan alarm management (milik rumpun Perawatan Prediktif dan Condition Monitoring), serta isolasi getaran seismik bangunan (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Transmissibilitas Isolator dan Kriteria Frekuensi Gangguan di Atas Akar Dua Kali Frekuensi Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menurunkan persamaan transmissibilitas gaya dan perpindahan untuk dudukan isolator linier satu derajat kebebasan, sekaligus membuktikan ambang batas kritis r = √2 sebagai syarat awal isolasi efektif.</p>

  <details>
  <summary><h3>A. Definisi dan Penurunan Transmissibilitas Gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rasio amplitudo gaya yang diteruskan ke fondasi F_T terhadap gaya gangguan harmonik F_0 pada sistem pegas-peredam paralel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya pada fondasi adalah jumlah gaya pegas k·x dan gaya peredam c·ẋ.</li>
    <li>Penyelesaian tunak sistem harmonik m·ẍ + c·ẋ + k·x = F_0 sin(ωt).</li>
    <li>Identitas transmissibilitas gaya dan perpindahan (base excitation) bernilai sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TR = F_T / F_0 adalah transmissibilitas tanpa dimensi; r = f_d / f_n = ω / ω_n rasio frekuensi; ζ = c / (2√(km)) rasio redaman viskos.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>TR = √[(1 + (2ζr)²) / ((1 - r²)² + (2ζr)²)].</li>
    <li>Untuk sistem tanpa redaman (ζ = 0): TR = 1 / |1 - r²|.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rasio frekuensi r = 3,0 dan redaman ζ = 0,05, diperoleh TR = 0,130 (sekitar 13,0% gaya diteruskan ke fondasi, atau efisiensi isolasi 87,0%).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk isolator linier satu derajat kebebasan dengan fondasi diasumsikan kaku tak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan seluruh Bab 2, Bab 3, dan latihan seleksi Bab 15.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10, hal. 865-870.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian Ambang Batas Isolasi r = √2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar mengapa isolasi (TR &lt; 1) baru dimulai saat frekuensi gangguan melampaui √2 kali frekuensi alami dudukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan syarat TR &lt; 1 pada rumus transmissibilitas.</li>
    <li>Suku (2ζr)² saling menghapus di pembilang dan penyebut.</li>
    <li>Menyisakan (1 - r²)² &gt; 1 yang menghasilkan r² &gt; 2 atau r &gt; √2 ≈ 1,414.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_cross = √2 ≈ 1,414 adalah titik potong semua kurva TR lintas nilai redaman ζ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk r &lt; √2: TR &gt; 1 (zona amplifikasi getaran).</li>
    <li>Untuk r = √2: TR = 1 tepat untuk semua ζ.</li>
    <li>Untuk r &gt; √2: TR &lt; 1 (zona isolasi efektif).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin berputar 1.500 RPM (f_d = 25,0 Hz) wajib memiliki frekuensi alami dudukan f_n &lt; 25,0 / 1,414 = 17,68 Hz agar isolasi mulai bekerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik potong r = √2 hanya berlaku untuk model redaman viskos linier.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan kriteria desain praktis pada Bab 3 dan Bab 15.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2, hal. 442-448.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Redaman ζ pada Zona Resonansi vs Zona Isolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan trade-off redaman tinggi yang menekan puncak resonansi saat start-up tetapi memperburuk isolasi pada kecepatan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada r = 1, redaman tinggi menurunkan puncak TR ≈ 1 / (2ζ).</li>
    <li>Pada r &gt; √2, redaman tinggi justru menaikkan nilai TR (menurunkan efisiensi isolasi).</li>
    <li>Kompromi desain umumnya ζ = 0,03 sampai 0,10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_iso = (1 - TR) × 100% efisiensi isolasi; TR_max ≈ 1/(2ζ) di sekitar resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi TR pada r_operasi untuk dua nilai ζ ekstrem: ζ = 0,02 (pegas baja) dan ζ = 0,15 (karet teredam).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada r = 3,0: pegas baja (ζ = 0,02) memberi TR = 0,126 (isolasi 87,4%), sedangkan karet teredam (ζ = 0,15) memberi TR = 0,167 (isolasi 83,3%).</p>

  <h4>Batas Cakupan</h4>
  <p>Redaman sangat rendah berbahaya bila mesin sering melintasi resonansi dengan akselerasi lambat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan pemilihan pegas baja vs karet di Bab 2.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10, hal. 868-872.</p>

  </details>

  <details>
  <summary><h3>D. Kurva Efisiensi Isolasi dalam Persen dan Desibel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi nilai transmissibilitas TR menjadi pengurangan gaya dalam persen (% isolation) dan skala desibel (dB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi isolasi = (1 - TR) × 100%.</li>
    <li>Reduksi getaran (dB) = 20 log₁₀(1 / TR) = -20 log₁₀(TR).</li>
    <li>Target industri umum berada di rentang isolasi 80% sampai 95% (14–26 dB).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IL = -20 log₁₀(TR) insertion loss atau atenuasi (dB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk ζ kecil dan r ≥ 2: TR ≈ 1 / (r² - 1).</li>
    <li>Untuk target isolasi 90% (TR = 0,10) tanpa redaman: r = √(1/0,10 + 1) = √11 = 3,32.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 4,0 dan ζ = 0,05: TR = 0,072, sehingga efisiensi isolasi = 92,8% dan atenuasi = 22,9 dB.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai dB di atas mengasumsikan fondasi kaku; pada lantai lentur atenuasi nyata berkurang.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengevaluasi klaim katalog pabrikan isolator pada Bab 2 dan Bab 15.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>E. Isolasi Transmissibilitas Gaya vs Eksitasi Dasar (Base Isolation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan melindungi gedung dari getaran mesin (force isolation) dan melindungi instrumen presisi dari getaran lantai (base isolation).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan TR = X/Y pada base isolation identik secara matematis dengan F_T/F_0.</li>
    <li>Pada base isolation, isolator lunak menurunkan amplitudo relatif pada frekuensi gangguan lantai tinggi.</li>
    <li>Periksa gerak relatif maksimum z = x - y agar tidak menyentuh stopper.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Y amplitudo getaran lantai (m); X amplitudo alat presisi (m); z = x - y simpangan relatif (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan rumus TR yang sama untuk menghitung rasio X / Y.</li>
    <li>Untuk frekuensi sangat tinggi (r ≫ 1), amplitudo relatif mendekati Y.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin CNC presisi terpasang di lantai yang bergetar pada 30 Hz (Y = 20 μm). Dengan dudukan berfrekuensi alami f_n = 6 Hz (r = 5,0, ζ = 0,05), TR = 0,047 sehingga getaran meja turun ke 0,93 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila lantai memiliki frekuensi getar sangat rendah (&lt; 5 Hz), pegas baja biasa sulit mencukupi; beralih ke dudukan udara (Bab 2D).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi sistem isolasi dua tahap mesin presisi di Bab 11.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2, hal. 448-452.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pemilihan Isolator Karet, Pegas Baja, dan Dudukan Udara Sekilas</h2></summary>

<p><strong>Catatan:</strong> Setiap teknologi isolator memiliki rentang frekuensi alami efektif, rasio redaman, ketahanan lingkungan, dan keterbatasan gelombang internal. Bab ini membandingkan ketiganya secara praktis.</p>

  <details>
  <summary><h3>A. Isolator Elastomer (Karet Neoprena dan Karet Alam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi karakteristik kekakuan dinamis, redaman intrinsik, dan batas suhu kerja bantalan karet industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio redaman tipikal ζ = 0,05 sampai 0,15.</li>
    <li>Rentang frekuensi alami kerja umumnya 6 Hz hingga 20 Hz.</li>
    <li>Meredam kebisingan struktur frekuensi tinggi secara alami tanpa efek surge pegas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_dyn kekakuan dinamis elastomer; k_stat kekakuan statik; rasio k_dyn / k_stat ≈ 1,2–1,8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu gunakan k_dyn (bukan k_stat) saat menghitung f_n isolator karet.</li>
    <li>Periksa batas suhu operasi (-20°C sampai +70°C untuk karet alam; hingga +100°C untuk neoprena/silikon).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan karet dengan defleksi statik δ_st = 6 mm memberi f_n ≈ 6,4 Hz jika memakai k_stat, namun bila rasio k_dyn/k_stat = 1,44 maka frekuensi alami dinamis aktual naik 1,2× menjadi 7,7 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Karet dapat mengalami creep (mulur permanen) seiring waktu dan mengeras akibat paparan oli atau ozon.</p>

  <h4>Keterkaitan</h4>
  <p>Koreksi defleksi statik dibahas tepat pada Bab 3.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 32.</p>

  </details>

  <details>
  <summary><h3>B. Isolator Pegas Baja Heliks (Coil Spring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis keunggulan pegas baja untuk defleksi besar dan isolasi mesin berkecepatan rendah di bawah 1.000 RPM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Redaman internal sangat kecil (ζ ≈ 0,005–0,02) sehingga isolasi sangat tinggi pada r &gt; 3.</li>
    <li>Frekuensi alami tipikal 1,5 Hz sampai 5 Hz (defleksi 10–100 mm).</li>
    <li>Wajib dipasangkan pad karet tipis di alas untuk memutus rambat suara frekuensi tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_s = G d⁴ / (8 D³ n_a) kekakuan pegas heliks; r_st rasio kekakuan lateral terhadap vertikal (k_h / k_v ≥ 1,0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa kestabilan lateral: pegas tinggi kurus rentan tertekuk miring tanpa housing atau rasio D/h memadai.</li>
    <li>Tambahkan snubber/pembatas gerak untuk menahan lonjakan saat start-up.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas sentrifugal 720 RPM (12 Hz) diisolasi pegas baja berdefleksi 25 mm (f_n = 3,15 Hz, r = 3,81). Dengan ζ = 0,01, diperoleh TR = 0,074 (isolasi 92,6%).</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang lonjakan internal (coil surge) pada pegas baja dapat meneruskan frekuensi tinggi di atas 200–500 Hz jika tanpa pad elastomer.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada desain isolasi lantai atas Bab 21.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>C. Isolator Bantalan Kabel Baja (Wire Rope Isolator)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku gesekan kering (Coulomb) pada isolator kabel baja untuk beban kejut berat dan lingkungan ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahan suhu ekstrem (-180°C hingga +300°C), korosi, oli, dan radiasi.</li>
    <li>Redaman tinggi berasal dari gesekan antar helai kawat baja (ζ efektif 0,10–0,20).</li>
    <li>Cocok untuk alat militer, mesin kelautan, dan peredaman kejut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ζ_eq rasio redaman ekuivalen gesekan antar helai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih kapasitas beban sesuai kurva defleksi nonlinier katalog pabrikan untuk arah kompresi, geser, dan roll.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa dek kapal yang terpapar air laut dan getaran kejut gelombang memakai wire rope isolator stainless steel karena karet biasa retak dan pegas baja polos berkarat.</p>

  <h4>Batas Cakupan</h4>
  <p>Kekakuan wire rope bersifat nonlinier sehingga kurva TR bergantung pada amplitudo eksitasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif khusus pada kasus gaya guncang besar di Bab 18.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 32.</p>

  </details>

  <details>
  <summary><h3>D. Dudukan Udara (Pneumatic / Air Spring Isolator)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme pegas udara bertekanan dengan frekuensi alami sangat rendah (0,8–2,5 Hz) dan fitur perataan otomatis (self-leveling).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami f_n udara nyaris konstan walaupun beban massa di atas meja berubah (k ∝ tekanan × luas ∝ m).</li>
    <li>Sangat efektif untuk mesin metrologi presisi, mikroskop elektron, dan mesin fotolitografi.</li>
    <li>Dilengkapi katup perata otomatis menjaga ketinggian meja tetap datar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P tekanan udara absolut (Pa); V volume ruang udara (m³); γ = 1,4 indeks politropik adiabatik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_n = (1/(2π)) √(γ A_e² P / (m V)) = (1/(2π)) √(γ g / h_eff).</li>
    <li>Menambah tangki reservoir eksternal memperbesar V dan menurunkan f_n lebih jauh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Meja optik berpegas udara dengan tinggi ekuivalen h_eff = 0,25 m memiliki f_n = (1/(2π))√(1,4×9,81/0,25) = 1,18 Hz, langsung mengisolasi gangguan lantai mulai frekuensi 1,67 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan suplai udara tekan kering bersih dan pemeliharaan katup leveling.</p>

  <h4>Keterkaitan</h4>
  <p>Komponen utama isolasi dua tahap meja presisi Bab 11.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Pemilihan Awal Berdasarkan Putaran Mesin (RPM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan praktis pemilihan jenis isolator cepat berdasarkan kecepatan putar kerja mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>N &gt; 2.400 RPM (f_d &gt; 40 Hz): pad atau dudukan karet umumnya sudah mencukupi.</li>
    <li>900–2.400 RPM (15–40 Hz): karet defleksi besar atau pegas baja.</li>
    <li>N &lt; 900 RPM (&lt; 15 Hz): pegas baja berdefleksi tinggi (25–100 mm) atau pegas udara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_d = N / 60 frekuensi fundamental eksitasi (Hz); target f_n ≤ f_d / 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan frekuensi eksitasi terendah (1× RPM atau harmonik dominan).</li>
    <li>Bagi dengan rasio r target (minimal 2,5–3,5) untuk memperoleh f_n maksimum.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor kompresor 1.200 RPM (20 Hz) memerlukan f_n ≤ 20/3 = 6,67 Hz. Target ini paling ekonomis dipenuhi oleh pegas baja berdefleksi 15 mm (f_n = 4,07 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan pipa penghubung turut diberi sambungan fleksibel (Bab 19) agar tidak menjembatani isolator.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada latihan Bab 15.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications (Sound and Vibration Control), Bab 48.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Membeli Isolator Hanya Berdasarkan Kapasitas Berat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kekeliruan memilih isolator dengan rating beban terlalu besar sehingga pegas menjadi terlalu kaku dan kehilangan efek isolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pegas berkapasitas 500 kg yang hanya dibebani 100 kg hanya melendut 20% dari spesifikasi.</li>
    <li>Defleksi mengecil → frekuensi alami f_n melonjak √5 = 2,24× lebih tinggi.</li>
    <li>Dapat menarik titik kerja masuk tepat ke zona resonansi r ≈ 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_aktual beban aktual (kg); m_rated kapasitas katalog (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih beban kerja aktual di rentang 60% sampai 90% dari kapasitas maksimum isolator.</li>
    <li>Hitung ulang defleksi aktual δ_aktual = δ_rated × (m_aktual / m_rated).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Isolator katalog berdefleksi 25 mm pada 200 kg (f_n = 3,15 Hz) bila hanya dibebani 50 kg cuma melendut 6,25 mm sehingga f_n melonjak ke 6,30 Hz dan isolasi mesin 600 RPM (10 Hz) runtuh ke zona amplifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu timbang distribusi berat per kaki mesin, jangan sekadar membagi berat total dengan 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan defleksi statik eksak pada Bab 3.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Defleksi Statik Isolator dan Hubungannya dengan Frekuensi Alami Dudukan</h2></summary>

<p><strong>Catatan:</strong> Hubungan langsung antara defleksi statik δ_st (mm) dan frekuensi alami f_n (Hz) menjadikan penggaris ukur di lapangan sebagai alat verifikasi isolasi paling cepat dan jujur.</p>

  <details>
  <summary><h3>A. Penurunan Rumus f_n = 15,76 / √δ_mm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus standar konversi defleksi statik gravitasi menjadi frekuensi alami dudukan pegas linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan statik: k · δ_st = m · g.</li>
    <li>Substitusi k / m = g / δ_st ke ω_n = √(k/m).</li>
    <li>Konversi ω_n ke Hz dengan satuan δ_mm dalam milimeter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_st defleksi statik (m); δ_mm = 1000 δ_st (mm); g = 9,81 m/s².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_n = (1/(2π)) √(9,81 / (δ_mm × 10⁻³)) = 15,76 / √δ_mm (Hz).</li>
    <li>Kebalikannya: δ_mm = (15,76 / f_n)² ≈ 248,4 / f_n² (mm).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Isolator pegas baja dengan defleksi terukur δ_mm = 25 mm memiliki f_n = 15,76 / √25 = 3,15 Hz. Untuk mencapai f_n = 2,0 Hz dibutuhkan defleksi statik δ_mm = 248,4 / 4 = 62,1 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksak untuk pegas linier tanpa gesekan atau efek pengerasan dinamis elastomer.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan terus-menerus pada latihan pemilihan isolator Bab 15.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 2.2 &amp; 9.10.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Kekakuan Dinamis pada Defleksi Isolator Karet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan rumus f_n = 15,76 / √δ_mm dengan faktor kekakuan dinamis (k_dyn / k_stat) untuk bantalan elastomer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karet lebih kaku saat bergetar cepat dibanding saat dibebani berat statik.</li>
    <li>Faktor pengali √(k_dyn / k_stat) berkisar 1,10 sampai 1,35.</li>
    <li>Pengabaian faktor ini menaksir isolasi terlalu optimis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_d = k_dyn / k_stat rasio kekakuan dinamis terhadap statik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_n,dyn = (15,76 / √δ_mm) × √R_d.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan karet defleksi statik δ_mm = 9 mm memberi f_n,stat = 5,25 Hz. Jika R_d = 1,44, maka f_n,dyn = 6,30 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Ambil nilai R_d dari lembar data resmi pabrikan elastomer pada suhu kerja aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sifat bahan elastomer dari Bab 2A.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 32.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Hubungan Defleksi Statik terhadap Efisiensi Isolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan defleksi minimum yang diperlukan untuk target efisiensi 80%, 90%, dan 95% pada berbagai kecepatan putar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin rendah RPM mesin, makin besar defleksi statik yang dituntut secara kuadratik (δ ∝ 1/f_n²).</li>
    <li>Pada 600 RPM (10 Hz), isolasi 90% butuh defleksi ~27 mm.</li>
    <li>Pada 3.000 RPM (50 Hz), isolasi 90% cukup ~1,1 mm.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_min defleksi minimum (mm) pada rasio r target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung r dari TR tanpa redaman: r = √(1/TR + 1).</li>
    <li>Hitung f_n = f_d / r, lalu δ_mm = 248,4 / f_n².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mesin 1.200 RPM (20 Hz) dengan target isolasi 90% (TR = 0,10 → r = 3,32): f_n = 6,03 Hz dan δ_mm = 6,83 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk instalasi di lantai atas gedung bertingkat yang lentur, ASHRAE menyarankan defleksi 2× nilai dasar lantai beton tanah.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan aturan fondasi gedung pada Bab 4 dan Bab 21.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Tabel Pemilihan Defleksi Statik Isolator, Bab 48.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakseimbangan Distribusi Beban (Eksentrisitas Pusat Massa)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa isolator harus dipilih terpisah tiap titik tumpu bila pusat gravitasi mesin tidak berada tepat di tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin dengan motor berat di satu sisi menekan pegas sisi tersebut lebih dalam.</li>
    <li>Jika keempat isolator identik, rangka mesin miring dan kopel mode roll/vertical meningkat.</li>
    <li>Menghitung reaksi titik tumpu R₁ sampai R₄ dari posisi pusat massa (x_cg, y_cg).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_i gaya reaksi statik isolator ke-i (N); (x_cg, y_cg) koordinat pusat massa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan kesetimbangan statik ΣF_z = 0 dan ΣM = 0 untuk menentukan beban tiap sudut.</li>
    <li>Pilih kekakuan k_i proporsional terhadap R_i agar semua isolator memiliki defleksi δ_st yang seragam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit pompa 400 kg dengan pusat massa berjarak 30% dari sisi motor dan 70% dari sisi pompa membebani tiap kaki sisi motor 140 kg dan sisi pompa 60 kg (rasio 2,33×).</p>

  <h4>Batas Cakupan</h4>
  <p>Defleksi tidak rata yang melebihi 3 mm pada unit terkopel langsung dapat merusak penyelarasan poros (misalignment).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada perancangan blok inersia Bab 20.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>E. Enam Mode Benda Tegar Mesin di Atas Isolator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali keberadaan 6 frekuensi alami terkopel (translasi X, Y, Z serta rotasi roll, pitch, yaw) pada dudukan empat titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model 1-DOF vertikal hanya memprediksi satu dari enam mode.</li>
    <li>Mode rocking (pitch/roll) sering kali muncul lebih tinggi dari mode vertikal bila tinggi pusat massa h_cg besar.</li>
    <li>Tujuannya menjaga semua enam mode berada di bawah f_d / √2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_z mode vertikal; f_x, f_y mode lateral; f_θ mode goyangan (rocking).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Perlebar jarak antar kaki isolator (rasio lebar terhadap tinggi pusat massa &gt; 1,5) untuk menurunkan kopling rocking.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor tinggi di atas 4 pegas lunak dengan jarak kaki sempit sering mengalami goyangan horizontal hebat walaupun uji perhitungan 1-DOF vertikal menunjukkan f_z aman di 4 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk analisis 6-DOF lengkap mesin besar gunakan perangkat lunak rotordinamika atau model matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan prinsip blok inersia penurun pusat massa pada Bab 20.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan Lapangan Defleksi Nyata dengan Penggaris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi bahwa isolator yang terpasang benar-benar bekerja sesuai desain hanya dengan mengukur tinggi bebas vs tinggi terbebani.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur tinggi pegas sebelum beban diturunkan (h₀) dan setelah beroperasi (h₁).</li>
    <li>Selisih δ_ukur = h₀ - h₁ langsung menunjukkan f_n aktual.</li>
    <li>Periksa bahwa pegas tidak bottom out (kumparan saling bersentuhan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h₀ tinggi bebas pegas (mm); h₁ tinggi terbebani (mm); δ_ukur = h₀ - h₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan δ_ukur dengan δ_desain; toleransi wajar ±15%.</li>
    <li>Pastikan ruang sisa gerak pegas menuju posisi padat (solid height) minimal 50% dari δ_ukur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gambar desain mensyaratkan δ = 25 mm namun di lapangan terukur 8 mm, maka isolator salah tipe atau baut pengunci pengiriman (shipping bolts) belum dilepas.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan lupa melepas semua braket atau baut pengunci pengiriman sebelum mesin dinyalakan.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar periksa komisioning sebelum pengukuran ISO 20816 Bab 9.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Menganggap Isolator Berdefleksi Besar Aman Tanpa Stopper</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai risiko gerak berlebih saat gempa kecil, start-up torsi tinggi, atau dorongan pipa pada sistem pegas sangat lunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pegas 2 Hz (δ = 62 mm) mudah bergoyang bila terdorong tangan.</li>
    <li>Tambahkan penahan batas lateral dan vertikal (limit stops) berjarak aman.</li>
    <li>Jangan biarkan limit stop bersentuhan saat operasi tunak karena memicu short-circuit getaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah bebas (clearance) stopper umumnya 3–6 mm di atas/bawah posisi kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa secara visual dan rasakan bahwa baut stopper tidak memikul beban saat mesin berjalan normal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah baut penahan yang menyentuh rangka mesin menciptakan jembatan kaku paralel yang langsung membatalkan efisiensi isolasi 90% menjadi hampir 0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa ulang celah stopper setelah pengisian air pipa atau penambahan oli.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke pencegahan short-circuit pipa pada Bab 4 dan Bab 19.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Dasar Anti-Getar untuk Mesin dan Perpipaan yang Terhubung ke Struktur Gedung</h2></summary>

<p><strong>Catatan:</strong> Isolator sempurna di bawah mesin menjadi sia-sia jika pipa baja kaku, saluran listrik logam, atau baut jangkar langsung menancap ke dinding gedung dan menciptakan jalur pintas (flanking path) getaran.</p>

  <details>
  <summary><h3>A. Konsep Jalur Rambat Paralel (Vibration Short-Circuit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana satu koneksi kaku paralel menghilangkan manfaat isolator lunak di bawah rangka mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua elemen kekakuan paralel menjumlah langsung: k_total = k_isolator + k_pipa.</li>
    <li>Pipa baja DN100 dapat memiliki kekakuan aksial ribuan kali lebih besar dari pegas karet.</li>
    <li>Satu titik jembatan kaku cukup untuk menaikkan f_n melampaui batas √2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_iso kekakuan isolator (N/m); k_pipe kekakuan pipa penghubung (N/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Syarat agar pipa tidak merusak isolasi: k_pipe ≤ 0,05 k_iso.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa di atas pegas 200 kN/m yang disambung langsung ke pipa baja kaku berkekakuan 20 MN/m berubah menjadi sistem 20,2 MN/m, sehingga frekuensi alami melonjak 10× lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa pula konduit listrik baja (rigid conduit) dan baut penahan pengiriman.</p>

  <h4>Keterkaitan</h4>
  <p>Konsekuensi desain pipa fleksibel diuraikan tuntas pada Bab 19.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>B. Isolasi Gantung (Spring Hanger) untuk Pipa Dekat Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan gantungan pegas pada tiga sampai empat penyangga pipa pertama yang keluar dari mesin terisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga gantungan pertama menahan berat pipa sekaligus memberi kelenturan dinamis.</li>
    <li>Defleksi hanger minimal sama dengan defleksi isolator mesin (biasanya 12–25 mm).</li>
    <li>Hanger dekat dinding/lantai atas mencegah bunyi dengung menjalar ke ruang kantor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_hanger defleksi pegas gantungan pipa (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasang isolator hanger dengan rating defleksi ≥ δ_mesin pada minimal 3 titik pertama atau hingga jarak 15–20 diameter pipa dari mesin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa discharge chiller di atas pegas 25 mm wajib memakai hanger pegas 25 mm pada tiga penyangga awal sebelum beralih ke penyangga karet biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan batang gantungan (threaded rod) tidak menyentuh sisi lubang pelat baja (menghindari kontak logam).</p>

  <h4>Keterkaitan</h4>
  <p>Sinergi bersama konektor fleksibel Bab 19.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>C. Saluran Listrik Fleksibel (Flexible Conduit Loop)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah transmisi getaran frekuensi tinggi melalui kabel daya berpelindung baja kaku (rigid EMT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan selang logam fleksibel sepanjang minimal 0,6–1,0 m berbentuk lengkung U atau S.</li>
    <li>Posisi lengkungan mengabsorpsi gerak relatif tiga sumbu selama start-up dan berhenti.</li>
    <li>Jangan menarik kabel kencang tegang antar motor dan dinding panel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop radius lengkung fleksibel minimum 6× diameter konduit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasang flexible liquid-tight conduit di antara kotak terminal motor dan panel sakelar dinding.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Getaran dengung 100 Hz (2× frekuensi listrik) dari motor listrik 3-fasa sering merambat ke ruang kontrol melalui pipa kabel kaku yang menempel langsung pada dinding partisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Jaga agar selang fleksibel tidak tertekuk tajam (kink) saat perawatan.</p>

  <h4>Keterkaitan</h4>
  <p>Jalur flanking non-pipa yang kerap terlewat dalam audit lapangan.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>D. Isolasi Tumpuan Mesin Terkopel Satu Rangka (Common Base)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kewajiban memasang motor dan pompa di atas satu pelat dasar kaku (common skid) sebelum diletakkan di atas isolator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasang motor dan pompa terpisah di atas isolator masing-masing membuat keduanya bergerak sendiri-sendiri.</li>
    <li>Gerak relatif merusak penyelarasan poros (misalignment) dan kopling.</li>
    <li>Pelat dasar baja kaku atau blok beton menjaga keselarasan konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Common baseplate/inertia base rangka kaku bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Satukan driver (motor) dan driven machine (pompa/kipas) di atas satu skid kaku, lalu letakkan isolator di bawah skid tersebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit kipas-motor terpisah di atas karet masing-masing cepat mengalami keausan sabuk (V-belt) dan misalignment akibat tarikan sabuk menarik kedua unit saling mendekat.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangka skid harus cukup kaku agar frekuensi lentur pertamanya jauh di atas RPM kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan bagi penggunaan blok beton inersia pada Bab 20.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Jalur Rambat Sebelum Pengukuran Baseline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun inspeksi visual lima menit guna memastikan tidak ada jembatan getaran sebelum menyimpulkan kinerja isolator gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek celah bebas di sekeliling rangka mesin dan blok beton.</li>
    <li>Cek baut pengunci pengiriman sudah terlepas.</li>
    <li>Cek sambungan pipa fleksibel tidak kaku atau terisi cat/semen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Visual clearance check 360° sekeliling mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selipkan kartu tipis atau cek dengan senter di setiap sudut pelat dasar dan dudukan pipa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kebocoran coran semen lantai yang menyentuh sisi samping inertia base seluas telapak tangan sudah cukup menyalurkan getaran langsung ke struktur gedung.</p>

  <h4>Batas Cakupan</h4>
  <p>Inspeksi dilakukan dalam kondisi mesin mati maupun berjalan tunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat awal sebelum melakukan pengukuran lantai atas di Bab 21.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Akselerometer Piezoelektrik dan Amplifier Muatan dalam Rantai Ukur Lapangan</h2></summary>

<p><strong>Catatan:</strong> Kualitas evaluasi ISO 20816 dan spektrum FFT tidak pernah melampaui mutu rantai pengukuran sensor. Bab ini membahas prinsip kerja akselerometer piezoelektrik, pengondisian sinyal IEPE vs muatan, dan integrasi menjadi kecepatan.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Piezoelektrik dan Sensitivitas Muatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pembangkitan muatan listrik q oleh kristal kuarsa/keramik saat menerima gaya inersia F = m_s · a.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya inersia massa seismik menekan kristal menghasilkan muatan proporsional percepatan.</li>
    <li>Desain shear mode lebih kebal terhadap perubahan suhu dan regangan alas dibanding compression mode.</li>
    <li>Frekuensi resonansi internal sensor (f_res) membatasi batas atas frekuensi ukur (≈ f_res / 5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_q sensitivitas muatan (pC/g atau pC/(m/s²)); S_v sensitivitas tegangan (mV/g); f_res resonansi sensor (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>q = S_q · a.</li>
    <li>Rentang frekuensi rata (±5%): f_max ≈ 0,20 f_res (untuk ±3 dB ≈ 0,30 f_res).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Akselerometer dengan resonansi terpasang f_res = 25 kHz akurat (±5%) hingga sekitar 5.000 Hz, dan (±3 dB) hingga 7.500 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Kristal piezoelektrik tidak mampu mengukur percepatan statik murni (DC / 0 Hz).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi pemilihan tipe pemasangan sensor pada Bab 6.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.1, hal. 575-579.</p>

  </details>

  <details>
  <summary><h3>B. Amplifier Muatan (Charge Amplifier) vs Sensor IEPE / ICP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan kelemahan rantai charge mode (impedansi tinggi) terhadap IEPE bawaan (sumber arus konstan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Charge mode: tanpa elektronik di dalam sensor, tahan suhu tinggi (&gt;250°C), sensitif kapasitansi dan kabel triboelektrik.</li>
    <li>IEPE/ICP: elektronik terpadu, keluaran impedansi rendah, tahan kabel panjang, suhu terbatas (~125°C).</li>
    <li>Keduanya umum dalam pengujian getaran industri modern.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IEPE Integrated Electronics Piezo-Electric (eksitasi arus konstan 2–4 mA, 18–24 V DC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk charge amplifier: V_out = -q / C_f (bebas dari panjang kabel, namun peka kebocoran isolasi konektor).</li>
    <li>Untuk IEPE: V_out = S_v · a.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengukuran standar rumah bantalan pompa pada 60°C dengan kabel 10 m, sensor IEPE 100 mV/g jauh lebih praktis dan kebal noise daripada sensor charge-mode.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan konektor sensor charge-mode selalu bersih, kering, dan bebas minyak.</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi pemilihan kabel sensor agar bebas ayunan pada Bab 12.</p>
  <p><strong>Sumber:</strong> Serridge, M., &amp; Licht, T. R. (1987), Piezoelectric Accelerometers and Vibration Preamplifiers (Brüel &amp; Kjær).</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Sensitivitas Sensor (10, 100, atau 500 mV/g)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sensitivitas akselerometer sesuai tingkat getaran mesin agar sinyal tidak terpotong (clipping) maupun tenggelam derau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>100 mV/g adalah standar serbaguna mesin industri (rentang ±50 g atau ±80 g).</li>
    <li>10 mV/g untuk tumbukan keras/gearbox berisik (&gt; 50 g).</li>
    <li>500 mV/g untuk getaran sangat lemah (bangunan lantai atas, mesin presisi &lt; 1 g).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Full-scale range (±g); noise floor sensor (μg/√Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa tegangan puncak V_peak = S_v × a_peak harus di bawah batas tegangan linier ADC (biasanya ±5 V).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Akselerometer 100 mV/g (0,1 V/g) pada mesin bergetar 2,0 g puncak menghasilkan tegangan 0,2 V, aman jauh di bawah batas clipping 5,0 V sekaligus jauh di atas noise floor 0,5 mV.</p>

  <h4>Batas Cakupan</h4>
  <p>Sensor 500 mV/g memiliki massa lebih besar dan resonansi internal lebih rendah sehingga batas frekuensi atasnya menyempit.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk pengukuran getaran lantai gedung sangat kecil pada Bab 21.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 &amp; Panduan Aplikasi Sensor IEPE (PCB Piezotronics).</p>

  </details>

  <details>
  <summary><h3>D. Integrasi Sinyal Percepatan ke Kecepatan (mm/s RMS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konversi sinyal domain waktu atau spektrum percepatan menjadi kecepatan untuk evaluasi ISO 20816.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada domain frekuensi: V(f) = A(f) / (2πf).</li>
    <li>Pembagian oleh frekuensi f memperbesar derau frekuensi sangat rendah (efek ski-slope).</li>
    <li>Wajib memasang high-pass filter (HPF) pada 2 Hz atau 10 Hz sebelum integrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a percepatan (m/s²); v kecepatan (mm/s); f frekuensi (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk sinyal harmonik murni: v_rms (mm/s) = 1.000 × a_rms (m/s²) / (2πf).</li>
    <li>Dengan 1 g = 9,80665 m/s²: v_rms (mm/s) = 1.560,8 × a_rms (g) / f.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Getaran harmonik 0,10 g RMS pada frekuensi 25 Hz (1.500 RPM) menghasilkan kecepatan v_rms = 1.560,8 × 0,10 / 25 = 6,24 mm/s RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi ganda ke perpindahan memperparah noise frekuensi rendah sebagai 1/f².</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keluaran akselerometer langsung ke tabel zona ISO 20816 Bab 9.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.7.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi Lapangan dan Verifikasi Polaritas/Gain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan keakuratan rantai ukur sebelum turun ke lapangan menggunakan calibrator genggam standar (1 g RMS @ 159,2 Hz).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi 159,2 Hz dipilih karena ω = 2πf = 1.000 rad/s sehingga memudahkan konversi manual.</li>
    <li>Bandingkan pembacaan alat terhadap 1,00 g RMS (9,81 m/s² RMS).</li>
    <li>Toleransi terima lapangan umumnya ±5%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_cal = 159,155 Hz (ω = 1.000 rad/s); v_cal = 9,81 mm/s RMS pada 1 g RMS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat nomor seri sensor, tanggal kalibrasi tahunan ISO 17025, dan nilai sensitivitas aktual.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor 100 mV/g yang diuji pada calibrator 1 g RMS @ 159,2 Hz hanya membaca 0,82 g, periksa pengaturan gain input atau indikasi sensor rusak akibat jatuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menjatuhkan akselerometer ke lantai beton karena kejut ribuan g dapat menggeser sensitivitas kristal.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian wajib jaminan mutu dokumentasi hasil ukur di Bab 10.</p>
  <p><strong>Sumber:</strong> ISO 16063-21 (Methods for the calibration of vibration and shock transducers).</p>

  </details>

  <details>
  <summary><h3>F. Batas Bawah Frekuensi (Low-Frequency Cut-Off)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami penurunan penguatan (roll-off) rantai ukur di sekitar 0,5–2 Hz akibat konstanta waktu discharge RC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik -3 dB bawah (f_L) ditentukan oleh 1 / (2π R C).</li>
    <li>Untuk mesin &lt; 600 RPM (&lt; 10 Hz), pastikan f_L sensor dan ADC minimal ≤ 0,5 Hz.</li>
    <li>Hindari memotong sinyal kecepatan rendah saat mengukur ISO 20816 pita 2–1.000 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_L frekuensi potong bawah (-3 dB); τ = RC konstanta waktu peluruhan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih f_L ≤ f_min / 3 agar galat amplitudo di f_min kurang dari 5%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengevaluasi kipas 300 RPM (5 Hz) pada pita 2–1.000 Hz, rantai ukur wajib memiliki f_L ≤ 0,5 Hz agar harmonik 1× RPM tidak terpotong.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan AC coupling standar audio (f_L = 20 Hz) menghilangkan seluruh sinyal unbalance mesin 900 RPM.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci akurasi evaluasi mesin lambat di Bab 9 dan lantai gedung di Bab 21.</p>
  <p><strong>Sumber:</strong> Serridge, M., &amp; Licht, T. R. (1987), Piezoelectric Accelerometers and Vibration Preamplifiers.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pemasangan Sensor: Magnet, Stud, dan Lem serta Pengaruhnya pada Frekuensi Tinggi</h2></summary>

<p><strong>Catatan:</strong> Cara menempelkan akselerometer bertindak sebagai filter mekanik lolos-rendah (low-pass filter). Mengacu pada ISO 5348:2021, bab ini membandingkan pita frekuensi andal untuk setiap metode pemasangan.</p>

  <details>
  <summary><h3>A. Pemasangan Baut Tanam (Threaded Stud) sebagai Acuan Baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan standar pemasangan permanen dengan kekakuan kontak maksimum dan rentang frekuensi paling lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan dibor, ditap, dan diratakan (spot-face).</li>
    <li>Oleskan lapisan tipis gemuk/oli penghubung (coupling fluid) untuk menutup celah udara mikro.</li>
    <li>Pita ukur andal hingga batas atas sensor (sering ≥ 10 kHz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_mount kekakuan sambungan; f_mount resonansi terpasang (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan torsi pengencangan sesuai rekomendasi pabrikan (misal M5 ≈ 1,8 N·m, hindari over-torque).</li>
    <li>Pastikan permukaan rata tegak lurus sumbu lubang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Akselerometer stud-mount yang dikalibrasi pada 10 kHz mempertahankan respons datar (±5% hingga ±10%) hingga ~10 kHz ketika dipasang dengan film minyak tipis pada rumah bantalan baja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak praktis untuk survei keliling sementara atau titik yang dilarang dibor.</p>

  <h4>Keterkaitan</h4>
  <p>Metode rujukan utama dalam ISO 5348:2021.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 (Mechanical vibration and shock - Mechanical mounting of accelerometers).</p>

  </details>

  <details>
  <summary><h3>B. Pemasangan Lem Kaku (Cyanoacrylate / Epoxy Stud Pad)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan lem tipis keras atau bantalan baut tempel (mounting pad) bila pengeboran tidak diizinkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lem tipis epoxy atau cyanoacrylate memberi respons hingga sekitar 5–8 kHz.</li>
    <li>Lem lunak, pita busa, atau lapisan lem tebal menurunkan frekuensi resonansi drastis.</li>
    <li>Pad logam yang dilem permanen menjaga keterulangan titik ukur rute bulanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mounting pad cakram logam kecil berulir yang dilem ke mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bersihkan cat, oli, dan karat hingga logam dasar sebelum mengelem pad.</li>
    <li>Tekan pad kuat agar ketebalan lapisan lem sekecil mungkin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan mounting pad berlem epoxy keras pada pompa stainless steel memungkinkan pembacaan magnetik dan stud yang sangat konsisten hingga 5 kHz tanpa melubangi casing.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan batas suhu lem (cyanoacrylate melemah di atas 80°C).</p>

  <h4>Keterkaitan</h4>
  <p>Solusi terbaik untuk penandaan titik ukur permanen pada Bab 16.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021, Subbab adhesive mounting.</p>

  </details>

  <details>
  <summary><h3>C. Pemasangan Magnet (Two-Pole Rail vs Flat Magnet)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kemudahan survei keliling menggunakan magnet beserta batas frekuensi atas akibat kelenturan muka kontak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnet dua-kutub (rail magnet) untuk permukaan lengkung memberi pita andal ~2 kHz pada titik bersih.</li>
    <li>Magnet datar (flat magnet) pada permukaan rata memberi pita ~1–1,5 kHz.</li>
    <li>Cukup untuk evaluasi ISO 20816 (10–1.000 Hz) tetapi lemah untuk deteksi dini bantalan (&gt; 3 kHz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Two-pole magnet base; pull force gaya tarik magnet (N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Turunkan magnet secara menyamping/bergulir agar tidak menghentak kristal sensor.</li>
    <li>Jangan gunakan magnet di permukaan baja tahan karat austenitik non-magnetik atau aluminium.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Magnet dua-kutub di atas rumah bantalan motor baja rata bersih menangkap frekuensi 1× RPM (25 Hz) dan harmonik 2×–5× dengan akurat, namun dapat membesar-besarkan puncak palsu di sekitar 2,5 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Lapisan cat tebal atau kerak karat di bawah magnet dapat memotong pita frekuensi hingga separuhnya.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan utama pemilihan alat ukur untuk evaluasi zona Bab 9.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021, Subbab magnetic mounting.</p>

  </details>

  <details>
  <summary><h3>D. Lilin Lebah (Beeswax) untuk Uji Laboratorium Cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan beeswax tipis untuk uji modal cepat suhu ruang pada benda ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sangat mudah dipasang dan dilepas tanpa merusak permukaan cat/benda uji.</li>
    <li>Lapisan sangat tipis pada suhu ruang (≤ 40°C) cukup andal hingga beberapa kHz.</li>
    <li>Tidak cocok untuk mesin panas atau survei jangka panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu maksimum beeswax ≈ 40°C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tekan sensor memutar perlahan hingga lapisan lilin merata tipis tanpa rongga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji palu impak cepat pada rangka motor dingin di laboratorium sering memakai beeswax untuk menggeser titik ukur akselerometer dalam hitungan detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Daya lekat melemah drastis bila suhu permukaan melampaui 40°C.</p>

  <h4>Keterkaitan</h4>
  <p>Metode cepat untuk uji laboratorium pengantar dan verifikasi lokal.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 (Mounting with wax).</p>

  </details>

  <details>
  <summary><h3>E. Probe Genggam (Hand-Held Stinger) dan Batasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membatasi pemakaian probe tekan tangan hanya untuk pengecekan awal kasar, bukan pengambilan tren atau ISO 20816 resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tekanan tangan dan gerak tubuh menghasilkan respons yang tidak berulang.</li>
    <li>Batas frekuensi andal sering di bawah 1 kHz (bahkan 300–500 Hz).</li>
    <li>Dilarang dipakai untuk data tren maupun keputusan Zona C/D resmi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stinger batang perpanjangan tekan tangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan hanya untuk membedakan secara cepat komponen mana yang bergetar paling kuat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua teknisi berbeda menekan probe tangan pada pompa yang sama dapat memperoleh selisih pembacaan kecepatan RMS sebesar 30% sampai 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memenuhi keterulangan yang disyaratkan evaluasi tren ISO 20816.</p>

  <h4>Keterkaitan</h4>
  <p>Peringatan langsung sebelum menyusun laporan resmi pada Bab 10 dan Bab 22.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 &amp; ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh Persiapan Permukaan (Cat, Karat, dan Lengkung)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan penurunan drastis kekakuan kontak bila sensor dipasang langsung di atas lapisan cat tebal atau permukaan kotor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cat lunak berfungsi sebagai bantal karet tipis antara mesin dan sensor.</li>
    <li>Bersihkan cat hingga logam rata minimal seluas diameter dasar magnet.</li>
    <li>Oleskan pelumas tipis untuk mengusir udara mikro.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spot-facing perataan area dudukan sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tandai lingkaran cat permanen atau tempel pad logam tepat pada area yang sudah dikikis bersih.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Magnet yang menempel di atas cat epoxy tebal 1 mm dapat menurunkan resonansi terpasang dari 2,5 kHz menjadi 900 Hz, tepat mengganggu ujung atas pita ISO 20816 (1.000 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Di lingkungan korosif, lindungi area logam terbuka dengan gemuk tipis setelah pengukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur baku pembuatan rute ukur Bab 16.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021.</p>

  </details>

  <details>
  <summary><h3>G. Tabel Ringkas Batas Frekuensi Atas Tiap Metode Pasang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan cepat memilih metode pemasangan sesuai frekuensi cacat tertinggi yang ingin diamati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stud baut: hingga batas sensor (≥ 10 kHz).</li>
    <li>Lem keras / pad: ~5–8 kHz.</li>
    <li>Magnet dua-kutub: ~2 kHz; magnet datar: ~1–1,5 kHz; probe tangan: &lt; 1 kHz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_target frekuensi tertinggi yang dianalisis (Hz); syarat f_mount ≥ 3–5 f_target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek pita frekuensi target: untuk ISO 20816 (≤ 1.000 Hz) magnet bersih memadai; untuk frekuensi gigi/bantalan (&gt; 2 kHz) wajib stud atau lem keras.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mesin memiliki frekuensi meshing roda gigi 3.200 Hz, pemasangan magnet biasa tidak layak dan harus dinaikkan menjadi stud atau pad epoxy keras.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas angka bersifat kisaran tipikal tergantung massa sensor dan mutu permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Ringkasan operasional yang menjembatani Bab 6 ke analisis spektrum Bab 8.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Akuisisi Data Dasar: Laju Sampel, Durasi Rekam, dan Rata-Rata Spektrum</h2></summary>

<p><strong>Catatan:</strong> Pengaturan parameter akuisisi digital menentukan apakah puncak spektrum FFT tajam, bebas aliasing, dan stabil dari derau acak. Bab ini merangkum empat rumus dasar akuisisi data lapangan.</p>

  <details>
  <summary><h3>A. Teorema Nyquist dan Pemilihan Laju Sampel f_s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan laju sampel minimum agar sinyal tidak terlipat balik (aliasing) ke frekuensi rendah palsu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara teori f_s &gt; 2 f_max; dalam praktik industri dipakai f_s = 2,56 × f_max.</li>
    <li>Filter anti-aliasing analog wajib menyaring energi di atas f_max sebelum ADC.</li>
    <li>Faktor 2,56 muncul karena 1.024 garis / 400 garis spektrum yang bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_s laju sampel (sampel/s atau Hz); f_max frekuensi maksimum spektrum (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_s = 2,56 × f_max (contoh: f_max = 1.000 Hz → f_s = 2.560 Hz).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila laju sampel diset 1.000 Hz tanpa filter anti-aliasing, sinyal getaran 800 Hz akan terlipat balik dan tampak palsu pada frekuensi 200 Hz (1.000 - 800 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan pernah mematikan filter anti-aliasing analog pada analyzer modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data sinyal bersih bagi perhitungan FFT Bab 8.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2, hal. 579-583.</p>

  </details>

  <details>
  <summary><h3>B. Resolusi Frekuensi Δf dan Durasi Rekam T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang waktu perekaman yang diperlukan agar dua puncak frekuensi berdekatan dapat dipisahkan jelas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Δf = 1 / T = f_max / N_lines.</li>
    <li>Makin halus Δf, makin lama durasi perekaman T yang dibutuhkan.</li>
    <li>Contoh penting: memisahkan 2× RPM (99 Hz) dari 2× frekuensi listrik (100 Hz) pada motor 2 kutub.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δf resolusi frekuensi (Hz); T waktu rekam per blok (s); N_lines jumlah garis spektrum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>T = 1 / Δf.</li>
    <li>N_lines = f_max / Δf (pilih N_lines = 400, 800, 1.600, atau 3.200).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memisahkan 99 Hz dan 100 Hz pada f_max = 1.000 Hz, dibutuhkan minimal Δf ≤ 0,3125 Hz (N_lines = 3.200 garis), sehingga waktu rekam satu blok T = 1 / 0,3125 = 3,2 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Resolusi terlalu halus pada mesin berkecepatan naik-turun dapat mengaburkan puncak (smearing).</p>

  <h4>Keterkaitan</h4>
  <p>Esensial bagi evaluasi puncak berdekatan pada Bab 8.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.7.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Fungsi Jendela (Hanning vs Flat-Top vs Uniform)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kebocoran spektral (spectral leakage) akibat pemotongan sinyal waktu yang tidak pas satu periode penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanning: standar terbaik untuk sinyal kontinu mesin (resolusi dan akurasi amplitudo seimbang).</li>
    <li>Flat-Top: akurasi amplitudo sangat tinggi (±1%), namun lebar puncak lebih besar.</li>
    <li>Uniform (Rectangular): hanya untuk sinyal transien yang meluruh ke nol (uji palu impak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spectral leakage melebarnya energi puncak ke bin frekuensi sebelah; scallop loss penurunan puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan Hanning untuk hampir seluruh pengukuran rutin mesin berputar.</li>
    <li>Pakai Flat-Top hanya bila kalibrasi amplitudo presisi absolut menjadi prioritas utama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan jendela Rectangular pada sinyal sinus kontinu yang tidak sinkron dengan jendela rekam menyebarkan energi puncak dan memberi kesalahan baca amplitudo hingga -36% (scallop loss).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan faktor koreksi energi jendela diterapkan otomatis oleh perangkat lunak FFT.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pembuatan spektrum FFT Bab 8.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

  <details>
  <summary><h3>D. Perataan Spektrum (Linear Averaging) dan Overlap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi fluktuasi derau acak dengan merata-ratakan beberapa blok spektrum secara berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linear RMS averaging menstabilkan energi acak sambil mempertahankan puncak periodik.</li>
    <li>Gunakan minimal 4 sampai 8 rata-rata (averages) untuk pengukuran ISO 20816 rutin.</li>
    <li>Overlap 50% mempercepat pengambilan data tanpa membuang sinyal yang ditekan tepi Hanning.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_avg jumlah rata-rata spektrum; rasio reduksi varians derau sebanding √N_avg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Waktu total dengan overlap 50%: T_total ≈ T × [1 + 0,5 (N_avg - 1)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada durasi blok T = 1,6 detik dan N_avg = 8 dengan overlap 50%, total waktu tunggu pengambilan satu titik hanya 1,6 × 4,5 = 7,2 detik (bukan 12,8 detik).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai Peak Hold averaging untuk membandingkan terhadap batas zona RMS ISO 20816.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan keterulangan data rute ukur pada Bab 16.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing: Theory, Practice and Application (Ed. 2), Bab 4.</p>

  </details>

  <details>
  <summary><h3>E. Rentang Dinamis ADC dan Pencegahan Clipping (Overload)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga penguatan input (range) agar puncak impulsif tidak memotong sinyal dan merusak seluruh spektrum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan ADC 16-bit atau 24-bit untuk rentang dinamis lebar (90–110 dB).</li>
    <li>Indikator overload/clipping memaksa pengulangan pengukuran titik tersebut.</li>
    <li>Sinyal terpotong menciptakan deretan harmonik palsu yang menyerupai kelonggaran mekanis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DR ≈ 6,02 × B + 1,76 (dB) rentang dinamis ideal ADC B-bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa bahwa nilai puncak sinyal berada di kisaran 20% sampai 80% skala penuh input (full-scale).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>ADC 24-bit modern sangat toleran terhadap perbedaan sinyal besar dan kecil dalam satu waktu sehingga jarang membutuhkan penyesuaian attenuator manual di lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu ulangi perekaman jika lampu overload berkedip meski hanya satu kali.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas data mentah untuk laporan evaluasi Bab 10.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Analisis Spektrum FFT Tingkat Pengantar: Garis Dasar, Harmonik, dan Lantai Derau</h2></summary>

<p><strong>Catatan:</strong> Setelah memperoleh nilai keseluruhan (overall RMS) untuk ISO 20816, pembacaan spektrum FFT tingkat pengantar membantu membedakan energi getaran pada putaran utama (1× RPM), harmonik, dan lantai derau.</p>

  <details>
  <summary><h3>A. Hubungan Sinyal Waktu dan Spektrum Frekuensi FFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dekomposisi sinyal kompleks rumah bantalan menjadi penjumlahan komponen sinusoid diskrit berdasarkan frekuensinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal FFT: frekuensi (Hz atau CPM/order).</li>
    <li>Sumbu vertikal FFT: amplitudo kecepatan (mm/s RMS) atau percepatan (g).</li>
    <li>Konservasi energi total (Teorema Parseval) menghubungkan overall RMS dengan akar jumlah kuadrat puncak spektrum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overall_RMS = √[Σ A_i²] (dengan koreksi lebar pita jendela ENBW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah kecepatan putar RPM ke Hz: f_1x = RPM / 60.</li>
    <li>Tandai frekuensi 1× RPM sebagai referensi utama sumbu horizontal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin 1.480 RPM (f_1x = 24,67 Hz) yang memiliki puncak 1× = 2,0 mm/s RMS dan 2× = 1,5 mm/s RMS (sinyal lain diabaikan) menghasilkan overall RMS = √(2,0² + 1,5²) = 2,50 mm/s RMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menjumlahkan puncak FFT secara aritmetika biasa (2,0 + 1,5 ≠ 2,5).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penghubung antara nilai zona keseluruhan Bab 9 dan bacaan spektrum.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.7.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Fundamental 1× RPM dan Deret Harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola puncak kelipatan bulat (1×, 2×, 3×, ...) dari kecepatan putar poros sebagai ciri umum getaran sinkron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1× RPM mewakili gerak sekali setiap putaran poros.</li>
    <li>2× dan 3× RPM umum muncul sebagai harmonik orde rendah.</li>
    <li>Menggunakan satuan Orders (f / f_1x) mempermudah perbandingan saat kecepatan berubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n = n × (RPM / 60) frekuensi harmonik ke-n (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan kursor harmonik pada perangkat lunak untuk langsung menandai deret 1×, 2×, 3×, 4×.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada motor 1.800 RPM (30 Hz), puncak harmonik berada tepat di 30, 60, 90, dan 120 Hz. Bila terlihat puncak tajam di 47,5 Hz, puncak itu bersifat non-sinkron (bukan harmonik poros).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan buku ini, prosedur balancing detail dan diagnosis kerusakan lanjut merujuk ke Buku 54 dan rumpun Perawatan Prediktif.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun kosakata dasar spektrum tanpa melompat ke diagnosis dini (Bab 23).</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.2.</p>

  </details>

  <details>
  <summary><h3>C. Sub-Harmonik dan Frekuensi Non-Sinkron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan puncak di bawah 1× RPM (&lt; f_1x) dan puncak pecahan tidak bulat dari deret harmonik poros.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak 0,5× RPM atau 0,42×–0,48× RPM tergolong sub-sinkron.</li>
    <li>Puncak bukan kelipatan bulat bisa berasal dari mesin sebelah yang bergetar (background vibration).</li>
    <li>Lakukan uji matikan mesin (OFF) untuk memisahkan getaran dari luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sub-sinkron (f &lt; f_1x); non-sinkron (f/f_1x bukan bilangan bulat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat semua puncak non-sinkron beramplitudo &gt; 0,5 mm/s RMS pada lembar pengukuran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada unit pompa 25 Hz (1.500 RPM) yang menunjukkan puncak tinggi di 20 Hz, pemeriksaan saat pompa dimatikan dapat membuktikan apakah 20 Hz berasal dari kompresor tetangga 1.200 RPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya identifikasi lokasi frekuensi; langkah diagnosis kerusakan diserahkan ke spesialis perawatan prediktif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemisahan getaran eksternal di Bab 14 dan Bab 21.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>D. Lantai Derau (Noise Floor) dan Karpet Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan derau elektronik datar dasar dari peningkatan lantai derau nyata (broadband raised noise floor).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Noise floor normal berada sangat rendah (misal &lt; 0,05 mm/s RMS per bin).</li>
    <li>Lantai derau yang naik merata di rentang frekuensi tinggi menandakan energi acak lebar pita (seperti kavitasi fluida atau gesekan).</li>
    <li>Menggunakan skala logaritmik (dB) membantu melihat sinyal kecil di atas noise floor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Noise floor tingkat energi rata-rata pada bin frekuensi tanpa puncak tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan ketinggian noise floor terhadap pengukuran baseline mesin baru pada pengaturan N_lines yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Peningkatan lantai derau dari 0,02 mm/s menjadi 0,3 mm/s pada pita 500–2.000 Hz segera terlihat jelas pada perbandingan spektrum walaupun puncak 1× RPM tidak berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan membandingkan tinggi noise floor dari spektrum dengan Δf berbeda (pengaturan garis berbeda).</p>

  <h4>Keterkaitan</h4>
  <p>Penting dalam dokumentasi baseline pada Bab 10.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing: Theory, Practice and Application (Ed. 2), Bab 4.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Pita Frekuensi ISO 20816 vs Spektrum Lebar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa nilai RMS pita ISO 20816 (10–1.000 Hz) dapat tampak aman walaupun ada energi frekuensi tinggi di 3–8 kHz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO 20816-3 mengukur pita lebar 10–1.000 Hz (atau 2–1.000 Hz untuk mesin &lt; 600 RPM).</li>
    <li>Energi tumbukan mikro bantalan atau gigi berada di atas 1 kHz dan tidak banyak menambah mm/s RMS.</li>
    <li>Perlu melihat spektrum percepatan terpisah bila ingin memantau kondisi komponen internal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita ISO (10–1.000 Hz) vs pita frekuensi tinggi (&gt; 1 kHz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laporkan selalu batas pita frekuensi yang dipakai bersama nilai mm/s RMS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor dapat memiliki overall kecepatan 1,8 mm/s RMS (Zona B) pada 10–1.000 Hz, tetapi memiliki puncak percepatan kuat di 4.000 Hz yang tidak masuk ke hitungan zona ISO.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung ISO 20816-3 bahwa tabel zona mengevaluasi getaran mesin menyeluruh, bukan kondisi lokal bantalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar kritis sebelum membaca tabel zona Bab 9.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4 &amp; Annex A.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Mengubah Pengaturan Skala &amp; Satuan Spektrum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah tafsir akibat tertukarnya amplitudo RMS, Peak (0-P), dan Peak-to-Peak (P-P).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO 20816 menggunakan satuan kecepatan mm/s RMS.</li>
    <li>Untuk gelombang sinus murni: Peak = √2 × RMS = 1,414 × RMS; P-P = 2√2 × RMS = 2,828 × RMS.</li>
    <li>Membaca nilai Peak ke dalam tabel RMS menggelembungkan tingkat keparahan +41%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RMS root mean square; 0-P nol-ke-puncak; P-P puncak-ke-puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konversi sebelum membandingkan ke tabel zona: v_RMS = v_Peak / 1,414.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembacaan puncak 3,5 mm/s Peak (0-P) setara dengan 2,47 mm/s RMS. Kesalahan menganggapnya RMS dapat menaikkan penilaian secara keliru dari Zona B menjadi Zona C.</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor √2 hanya tepat untuk sinyal sinus tunggal; untuk sinyal multi-frekuensi gunakan pengukuran RMS sejati (true RMS).</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan paling umum dalam pelaporan ISO 20816 di Bab 10 dan Bab 22.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Interpretasi Zona A, B, C, dan D menurut ISO 20816 untuk Kelas Mesin Berputar</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan rujukan tunggal tabel batas zona evaluasi A, B, C, dan D seri buku Getaran Mekanik berdasarkan ISO 20816-1:2016 dan ISO 20816-3:2022 (serta pembaruan ISO 20816-3:2026 untuk mesin kecil Group 3).</p>

  <details>
  <summary><h3>A. Arsitektur Seri ISO 20816 dan Penggantian ISO 10816</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan ruang lingkup tiap bagian seri ISO 20816 agar pembaca tidak mengutip angka batas dari bagian standar yang salah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO 20816-1:2016 memuat panduan umum tanpa tabel batas angka mesin spesifik.</li>
    <li>ISO 20816-3:2022 menggantikan ISO 10816-3 &amp; ISO 7919-3 untuk mesin industri &gt; 15 kW (120–30.000 RPM).</li>
    <li>ISO 20816-3:2026 (terbit Oktober 2026) menambahkan Group 3 untuk mesin kecil ≤ 15 kW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagian seri lain: Bagian 2 (turbin pembangkit &gt; 40 MW), Bagian 4 (turbin gas 3–40 MW), Bagian 8 (kompresor resiprokal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih bagian standar sesuai jenis mesin dan daya sebelum membaca angka mm/s RMS.</li>
    <li>Jangan mengklaim batas angka bersumber dari ISO 20816-1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor listrik 75 kW penggerak kipas pada 1.480 RPM masuk ke cakupan ISO 20816-3 (Group 2), sedangkan kompresor piston gas masuk ke ISO 20816-8:2018.</p>

  <h4>Batas Cakupan</h4>
  <p>Pompa sentrifugal terkopel tertentu juga dapat merujuk kriteria spesifik pompa bila disepakati kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Diperjelas kembali hubungan fondasi besarannya dengan Buku 25 di Bab 13.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022 / ISO 20816-3:2026.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Resmi Zona A, B, C, dan D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan makna operasional setiap zona evaluasi pada kondisi kerja tunak (steady-state).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona A: tingkat getaran khas mesin yang baru dikomisioning.</li>
    <li>Zona B: dapat diterima untuk operasi kontinu tanpa batas waktu.</li>
    <li>Zona C: tidak memuaskan untuk operasi kontinu jangka panjang; perlu jadwal perbaikan.</li>
    <li>Zona D: tingkat keparahan cukup besar untuk menyebabkan kerusakan langsung pada mesin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Criterion I nilai absolut zona; hanya berlaku pada kecepatan kerja stabil dan beban nominal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Zona A bukanlah target wajib pemeliharaan rutin; usaha mengejar Zona A pada mesin tua sering tidak ekonomis.</li>
    <li>Evaluasi zona mengecualikan lonjakan transien saat start-up atau stop.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa yang stabil berjalan di 2,1 mm/s RMS (Zona B untuk Group 2 kaku) tidak perlu dibongkar hanya untuk mengejar angka 1,0 mm/s (Zona A).</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan tindak lanjut praktis untuk Zona C dan D dirinci tanpa diagnosis prematur di Bab 23.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan tunggal definisi zona untuk seluruh seri Getaran Mekanik.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022, Klausul 5.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Batas Zona ISO 20816-3:2022 untuk Group 1 dan Group 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan batas resmi kecepatan RMS pita lebar (10–1.000 Hz) rumah bantalan untuk mesin industri menengah dan besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Group 1 (&gt; 300 kW, tinggi poros ≥ 315 mm), kaku: A/B = 2,3; B/C = 4,5; C/D = 7,1 mm/s RMS.</li>
    <li>Group 1, lentur: A/B = 3,5; B/C = 7,1; C/D = 11,0 mm/s RMS.</li>
    <li>Group 2 (15–300 kW, tinggi poros 160–&lt;315 mm), kaku: A/B = 1,4; B/C = 2,8; C/D = 4,5 mm/s RMS.</li>
    <li>Group 2, lentur: A/B = 2,3; B/C = 4,5; C/D = 7,1 mm/s RMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan mm/s RMS broadband (10–1.000 Hz; atau 2–1.000 Hz bila putaran &lt; 600 RPM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan Group (1 atau 2) lalu kelas tumpuan (kaku atau lentur) sebelum membaca baris batas.</li>
    <li>Catat bahwa nilai batas Group 1 dan Group 2 tetap tidak berubah pada revisi ISO 20816-3:2026.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembacaan 4,1 mm/s RMS pada motor 90 kW (Group 2): berstatus Zona C bila di atas fondasi beton kaku (&gt; 2,8 mm/s), tetapi masih Zona B bila di atas struktur rangka baja lentur (&lt; 4,5 mm/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk mesin kecil ≤ 15 kW (Group 3 baru pada ISO 20816-3:2026), rujuk langsung Tabel A.3 standar terbaru resmi saat penerimaan unit.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada studi kasus kipas dan pompa Bab 14.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Annex A, Tabel A.1 &amp; A.2; ISO 20816-3:2026.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria II: Perubahan Besaran dari Nilai Dasar (Baseline)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa lonjakan mendadak getaran dari 0,8 ke 2,2 mm/s RMS tetap penting diselidiki walaupun masih di dalam Zona B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Criterion I menilai nilai absolut (zona); Criterion II menilai perubahan relatif dibanding baseline stabil.</li>
    <li>Pedoman praktis lama (ISO 10816-3) memakai lonjakan ≥ 25% dari batas atas Zona B sebagai pemicu perhatian.</li>
    <li>Perubahan tren sering mendahului kerusakan jauh sebelum mesin memasuki Zona C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V₀ nilai baseline awal (mm/s RMS); V_BC batas atas Zona B; ΔV = V - V₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk Group 2 kaku (V_BC = 2,8 mm/s): 25% × 2,8 = 0,70 mm/s RMS.</li>
    <li>Bila V₀ = 0,90 mm/s, alarm peringatan awal dapat diset di V₀ + 0,70 = 1,60 mm/s RMS (dibatasi maks 1,25 × V_BC).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin Group 2 kaku dengan baseline sehat 0,90 mm/s melonjak menjadi 2,00 mm/s dalam dua minggu. Meskipun masih Zona B (&lt; 2,8 mm/s), kenaikan +1,10 mm/s (+39% V_BC) wajib memicu investigasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas alarm operasional dan trip harus spesifik per mesin, bukan angka seragam seluruh pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Penjelasan batas cakupan pemeliharaan prediktif ada di header buku.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 (Criterion II) &amp; praktik Alarm Setting.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Kaku (Rigid) vs Lentur (Flexible) Secara Fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fondasi kaku dan lentur berdasarkan rasio frekuensi alami dudukan terhadap putaran kerja, bukan tampilan beton semata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumpuan kaku: frekuensi alami sistem mesin-fondasi di atas 1,25× frekuensi putar kerja.</li>
    <li>Tumpuan lentur: frekuensi alami sistem mesin-fondasi di bawah 1,0× frekuensi putar kerja.</li>
    <li>Contoh: mesin di atas isolator pegas lunak biasanya tergolong tumpuan lentur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n,sys frekuensi alami terpasang; f_op kecepatan putar (RPM / 60).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek f_n,sys / f_op: ≥ 1,25 → kaku (rigid); &lt; 1,0 → lentur (flexible).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 1.500 RPM (25 Hz) yang diletakkan di atas pegas baja berfrekuensi alami 4,0 Hz memiliki rasio 0,16 sehingga masuk kategori tumpuan lentur (batas B/C Group 2 menjadi 4,5 mm/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyebut lantai baja tipis sebagai rigid hanya karena bautnya kencang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung topik isolasi Bab 1–3 dengan standar evaluasi Bab 9.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 3 &amp; 4.</p>

  </details>

  <details>
  <summary><h3>F. Pengukuran Relatif Poros vs Absolut Rumah Bantalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penggunaan akselerometer pada rumah bantalan (mm/s RMS) terhadap proximity probe pada poros (μm P-P).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantalan gelinding (ball/roller) mentransfer energi dengan baik ke rumah bantalan sehingga diukur dengan akselerometer.</li>
    <li>Bantalan luncur minyak (fluid-film) meredam gerak poros; diukur dengan proximity probe relatif (μm P-P).</li>
    <li>ISO 20816-3 menyatukan kedua metode evaluasi ini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_(p-p) perpindahan relatif poros puncak-ke-puncak (μm); v_rms kecepatan rumah bantalan (mm/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan selalu metode sesuai jenis bantalan mesin; jangan membandingkan μm P-P poros ke tabel mm/s RMS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin besar berbantalan luncur, getaran rumah bantalan dapat tampak tenang (1,5 mm/s) padahal poros di dalamnya bergetar besar relatif terhadap bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran probe poros berada di luar fokus peralatan dasar Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran utuh standar ISO 20816-3:2022.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Annex B (Shaft relative vibration).</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Membaca Tabel Zona ISO 20816</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari empat kesalahan fatal saat mengutip status zona dalam laporan manajemen atau penerimaan mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengutip nilai mm/s tanpa menyebut Group dan status fondasi (kaku/lentur).</li>
    <li>Membandingkan nilai Peak (0-P) langsung ke tabel RMS.</li>
    <li>Mengukur saat beban kosong atau saat start-up.</li>
    <li>Menerapkan tabel ISO 20816-3 pada kompresor resiprokal (seharusnya Bagian 8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan laporan zona: [Angka RMS] + [Pita Hz] + [Group] + [Rigid/Flexible] + [Arah/Titik] + [Beban].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu tulis lengkap: contoh &#x27;2,4 mm/s RMS (10–1.000 Hz), Group 2 rigid, NDE Horizontal, beban 85% -&gt; Zona B&#x27;.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat laporan &#x27;Getaran pompa 4,1 mm/s, aman&#x27; tidak sahih secara teknik karena bisa berarti Zona C pada Group 2 rigid.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib dipatuhi dalam seluruh laporan evaluasi pada Bab 22.</p>

  <h4>Keterkaitan</h4>
  <p>Standar mutu laporan yang digunakan ulang pada studi kasus Bab 14.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Dokumentasi Hasil Pengukuran: Titik Ukur, Arah Ukur, dan Kondisi Operasi Mesin</h2></summary>

<p><strong>Catatan:</strong> Angka getaran yang sama bisa berbeda dua kali lipat jika beban turun, pintu kipas tertutup, atau arah sensor bergeser. Dokumentasi kondisi ukur yang disiplin membuat perbandingan data antar bulan bermakna.</p>

  <details>
  <summary><h3>A. Konvensi Penamaan Titik Ukur (DE/NDE dan H/V/A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menstandarkan kode lokasi pengukuran pada setiap rumah bantalan agar teknisi berbeda selalu mengukur titik yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor: M-DE (Drive End), M-NDE (Non-Drive End).</li>
    <li>Mesin yang digerakkan: P-DE, P-NDE (atau F-DE, F-NDE untuk kipas).</li>
    <li>Tiga arah ortogonal: H (Horizontal), V (Vertikal), A (Aksial).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DE sisi dekat kopling; NDE sisi belakang; H horizontal tegak lurus poros; V vertikal; A sejajar poros.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Format kode baku: [Aset]-[Titik]-[Arah], contoh: P101-MDE-H.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu set pengukuran lengkap unit motor-pompa kopling lurus menghasilkan 4 titik × 3 arah = 12 pembacaan (sebagian aksial cukup 1 per unit bila rumah bantalan kaku).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan posisi DE/NDE tidak tertukar saat mencatat pompa dengan kedua ujung menghadap kopling.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan secara visual dalam sketsa laporan Bab 22.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016, Klausul 4.</p>

  </details>

  <details>
  <summary><h3>B. Pencatatan Kondisi Operasi (RPM, Beban, Suhu, Tekanan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan parameter proses bersamaan dengan data getaran untuk menghindari salah tafsir perubahan beban sebagai kerusakan mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat RPM aktual (tachometer), arus listrik motor (Ampere), laju alir, tekanan hisap/buang, dan bukaan katup.</li>
    <li>Pada mesin bertenaga variabel (VFD), catat frekuensi inverter tepat saat akuisisi.</li>
    <li>Catat suhu rumah bantalan dengan termometer inframerah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Steady-state kondisi tunak termal dan beban (umumnya setelah mesin berjalan ≥ 30–60 menit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hindari membandingkan data bulan ini (beban 100%) dengan data bulan lalu (beban 40%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa sentrifugal yang diuji saat katup buang hampir tertutup (deadhead/resirkulasi) dapat mencatat kenaikan getaran 2× lipat dibanding saat beroperasi pada Best Efficiency Point (BEP).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila kondisi operasi tidak dapat disamakan, catat deviasinya secara eksplisit pada lembar laporan.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat wajib integritas data pada studi kasus Bab 14.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4.</p>

  </details>

  <details>
  <summary><h3>C. Metadata Instrumen dan Rantai Kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencantumkan identitas alat ukur, sensitivitas sensor, dan tanggal jatuh tempo kalibrasi untuk audit teknis maupun klaim garansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nomor seri analyzer dan akselerometer.</li>
    <li>Tipe pemasangan (stud, pad epoxy, magnet 2-kutub).</li>
    <li>Pita frekuensi (Hz), resolusi garis (N_lines), window, dan jumlah rata-rata (N_avg).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak audit (traceability) kalibrasi alat sesuai ISO/IEC 17025.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lampirkan status lulus uji calibrator genggam 1 g @ 159,2 Hz sebelum pengukuran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sengketa penerimaan mesin baru dengan pemasok (Factory Acceptance Test), laporan tanpa nomor seri sensor dan bukti kalibrasi aktif dapat ditolak.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu simpan arsip data digital mentah bersama laporan PDF.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur verifikasi lapangan Bab 5E.</p>
  <p><strong>Sumber:</strong> ISO 16063-21 &amp; ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>D. Lembar Catatan Lapangan Baku (Field Data Sheet)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur lembar isian ringkas yang dapat dibawa teknisi di papan jalan atau tablet lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Header aset, tanggal/jam, nama teknisi, kondisi cuaca/sekitar.</li>
    <li>Tabel 12 baris pembacaan mm/s RMS beserta kolom catatan anomali (suara kasar, bocor oli, baut kendor).</li>
    <li>Kolom verifikasi visual jalur rambat isolator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Template catatan standar inspeksi getaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Isi seluruh kolom wajib segera di lokasi sebelum berpindah ke mesin berikutnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat bunyi mendesis atau getaran pipa di dekat pompa pada kolom catatan lapangan sering kali lebih cepat menjelaskan puncak non-sinkron dibanding menebak dari layar komputer.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menunda penulisan kondisi operasi sampai kembali ke kantor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan mentah langsung pembuatan laporan Bab 22.</p>
  <p><strong>Sumber:</strong> Praktik standar ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan Umum Dokumentasi yang Menghancurkan Tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan pencatatan sederhana yang membuat grafik tren multi-bulan tidak dapat dibaca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti arah sumbu atau titik tempel magnet tiap bulan.</li>
    <li>Mencatat angka overall tanpa menyebut apakah memakai pita 2–1.000 Hz atau 10–1.000 Hz.</li>
    <li>Menggabungkan data dari dua unit sejenis dalam satu folder aset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterbandingan tren historis (data repeatability).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Terapkan foto titik ukur dan penandaan cat/pad permanen pada Bab 16.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan diam-diam dari magnet ke probe tangan menurunkan pembacaan dari 3,2 mm/s menjadi 2,0 mm/s sehingga seolah-olah kondisi mesin membaik secara ajaib.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika metode pemasangan terpaksa berubah, tandai titik putus (step change) pada grafik tren.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan disiplin pencatatan ke rute ukur berkala Bab 16.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Isolasi Getaran Dua Tahap untuk Mesin Presisi Sekilas</h2></summary>

<p><strong>Catatan:</strong> Ketika satu tahap isolator pegas masih meneruskan terlalu banyak getaran frekuensi menengah/tinggi atau dibutuhkan atenuasi sangat tajam (laju peluruhan -80 dB/dekade), perancang memakai sistem isolasi dua tahap (double-stage isolation).</p>

  <details>
  <summary><h3>A. Konsep Sistem Dua Derajat Kebebasan (2-DOF) Seri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan susunan mesin (m₁) di atas isolator tahap atas (k₁), massa antara / pelat perantara (m₂), lalu isolator tahap bawah (k₂).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi satu tahap meluruh dengan kemiringan -40 dB/dekade pada f ≫ f_n.</li>
    <li>Isolasi dua tahap meluruh dua kali lebih curam (-80 dB/dekade) di atas mode kedua.</li>
    <li>Massa antara m₂ bertindak sebagai blok penyangga energi dinamis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m₁ massa mesin (kg); m₂ massa perantara (kg); k₁, k₂ kekakuan isolator atas dan bawah (N/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rasio massa ideal biasanya m₂ / m₁ ≈ 0,5 hingga 2,0 agar efektif tanpa terlalu berat.</li>
    <li>Gunakan rasio kekakuan k₁/k₂ yang menjaga kedua mode alami terpisah baik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f = 100 Hz di atas dua frekuensi alami rendah (3 Hz dan 8 Hz), isolasi dua tahap dapat memberikan pengurangan tambahan 25–35 dB melampaui isolasi satu tahap biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Diperlukan ruang pemasangan lebih tinggi dan kontrol kestabilan lateral ekstra.</p>

  <h4>Keterkaitan</h4>
  <p>Pengembangan lanjutan sistem satu tahap Bab 1 dan Bab 2D.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>B. Dua Frekuensi Alami Sistem Dua Tahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kemunculan dua puncak resonansi (f_n1 sefasa dan f_n2 berlawanan fasa) yang harus keduanya berada di bawah f_d / √2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada mode 1, m₁ dan m₂ bergerak bersama sefasa.</li>
    <li>Pada mode 2, m₁ dan m₂ bergerak saling berlawanan arah.</li>
    <li>Pastikan f_n2 tetap jauh di bawah frekuensi operasi atau gangguan lantai terendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n1 mode terendah; f_n2 mode tertinggi (dua-duanya diukur dengan model 2-DOF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sebagai aturan awal: r_2 = f_d / f_n2 ≥ 2,0 agar manfaat kemiringan curam -80 dB/dekade tercapai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mesin CMM presisi bekerja di lingkungan lantai yang bergetar pada 25 Hz, dudukan dua tahap dengan f_n1 = 2,5 Hz dan f_n2 = 7,0 Hz memberi rasio r₂ = 3,57 sehingga kedua resonansi jauh di bawah gangguan.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan desain sering membiarkan f_n2 tepat menyentuh frekuensi gangguan lantai sehingga getaran justru berlipat ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pemeriksaan dua mode pada Bab 3E.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 5 &amp; 9.10.</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi Nyata: Meja Metrologi, CMM, dan Mesin Presisi Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencontohkan pemakaian blok granit di atas pegas udara yang diletakkan di atas lantai apung beton (floating slab).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap bawah: pelat beton apung di atas bantalan karet/pegas baja.</li>
    <li>Tahap atas: meja granit berat di atas dudukan udara (air spring).</li>
    <li>Sangat lazim di ruang laboratorium kalibrasi dan semikonduktor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Floating slab lantai beton terpisah dari struktur gedung dengan celah elastomer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selaraskan kedua tahap agar memiliki isolasi terbaik pada pita 10–100 Hz yang paling mengganggu alat optik/metrologi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Laboratorium metrologi di lantai gedung pabrik memanfaatkan floating slab (f_n ≈ 6–8 Hz) sebagai tahap 1 dan meja granit berpegas udara (f_n ≈ 1,5 Hz) sebagai tahap 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan celah di sekeliling floating slab tidak terisi debu beton keras atau terinjak pipa.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jalur rambat gedung sebagaimana prinsip Bab 4A.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>D. Peran Redaman pada Tahap Atas vs Tahap Bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan redaman secukupnya di tahap yang tepat agar puncak f_n1 dan f_n2 terkendali tanpa merusak isolasi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap bawah sering memakai redaman moderat (karet atau pegas dengan damper) untuk menahan goyangan lantai.</li>
    <li>Tahap atas biasanya redaman rendah (pegas udara/baja) untuk mengejar atenuasi maksimal.</li>
    <li>Kombinasi hibrida sering kali paling hemat biaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ζ₁ redaman tahap atas; ζ₂ redaman tahap bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hindari redaman kental berlebih pada kedua tahap sekaligus karena mengembalikan kemiringan peluruhan menjadi -40 dB/dekade.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi bantalan elastomer di bawah blok antara dan pegas udara di atasnya meredam gangguan transien langkah kaki sekaligus mengisolasi dengung mesin 50–100 Hz secara optimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kurva TR terhadap frekuensi gangguan dominan di lokasi sebelum membeli sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip trade-off redaman dari Bab 1C.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Isolasi Dua Tahap Tidak Diperlukan (Alternatif Ekonomis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan satu tahap berdefleksi tinggi atau blok inersia tunggal sudah cukup dan jauh lebih murah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk pompa, kipas, dan kompresor umum, isolasi satu tahap sudah mencukupi.</li>
    <li>Gunakan dua tahap hanya bila efisiensi &gt; 98% (&gt; 35 dB) mutlak diperlukan atau untuk perlindungan instrumen ultra-sensitif.</li>
    <li>Pengukuran spektrum lantai awal wajib dilakukan sebelum menetapkan sistem dua tahap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target efisiensi &gt; 98% sebagai pemicu pertimbangan dua tahap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan biaya dan tinggi ruang antara blok inersia tunggal vs dua tahap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasang isolasi dua tahap di bawah kipas exhaust gudang umum biasanya berlebihan; pegas baja 25 mm satu tahap sudah memberikan isolasi &gt; 90% dengan biaya seperlima.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian biaya-manfaat ini menjaga fokus desain tepat sasaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan isolasi ke blok beton Bab 20.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum: Massa Antara Terlalu Ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kegagalan sistem dua tahap apabila pelat perantara m₂ jauh lebih ringan dari mesin m₁.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika m₂ ≪ m₁, kedua isolator praktis berperilaku seperti dua pegas seri tunggal.</li>
    <li>Manfaat peluruhan -80 dB/dekade hilang dan biaya tambahan menjadi percuma.</li>
    <li>Mode kedua melonjak sangat tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kritis m₂ / m₁ ≥ 0,3 (ideal 0,5–1,5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa berat rangka perantara terhadap berat mesin sebelum memesan isolator dua tahap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Meletakkan rangka baja tipis 30 kg di antara kompresor 500 kg dan pegas bawah hanya menghasilkan rasio 0,06 sehingga tidak bertindak sebagai sistem dua tahap efektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan pelat beton bertulang atau pelat baja tebal untuk menambah m₂ secara ekonomis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori penambahan massa beton pada Bab 20.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Titik Ukur di Atas Penutup Tipis dan Kabel Sensor yang Berayun</h2></summary>

<p><strong>Catatan:</strong> Pengukuran getaran paling mahal sekalipun akan menghasilkan data sampah bila sensor diletakkan di atas penutup kipas tipis yang beresonansi lokal atau kabelnya dibiarkan melayang menghasilkan sinyal triboelektrik palsu.</p>

  <details>
  <summary><h3>A. Mengapa Pengukuran di Atas Cover Tipis Tidak Sahih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan besar antara getaran rumah bantalan (jalur beban kaku) dan getaran pelat penutup kipas tipis (shroud).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelat pelindung motor atau penutup sabuk mudah beresonansi secara lokal.</li>
    <li>Pembacaan mm/s RMS bisa melonjak 5× sampai 10× lebih besar dari rumah bantalan sebenarnya.</li>
    <li>ISO 20816 mewajibkan pengukuran pada bagian struktur kaku terdekat ke bantalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur transmisi beban kaku (stiff load path) poros → bantalan → rumah bantalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan pernah menempelkan sensor di atas fan guard, tutup kotak terminal, atau rangka tipis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fan cowl yang bergetar 12 mm/s RMS (tampak Zona D ekstrem) ternyata memiliki getaran rumah bantalan asli hanya 1,9 mm/s RMS (Zona B aman).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika pelat penutup terlalu bergetar dan berisiko retak, tangani sebagai masalah lokal terpisah dari zona mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan aturan titik ukur sahih dari Bab 10A.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016, Klausul 4.</p>

  </details>

  <details>
  <summary><h3>B. Efek Triboelektrik dan Ayunan Kabel Sensor (Cable Whip)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan timbulnya muatan listrik palsu berfrekuensi rendah saat kabel sensor bergetar atau bergesekan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran dielektrik di dalam kabel koaksial membangkitkan tegangan palsu.</li>
    <li>Paling parah terjadi pada kabel charge-mode, namun tetap memengaruhi IEPE beramplitudo sangat kecil.</li>
    <li>Muncul sebagai lonjakan palsu besar di bawah 10 Hz (efek ski-slope setelah integrasi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Triboelectric effect pembangkitan muatan oleh gesekan internal kabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kencangkan kabel ke rangka kaku mesin berjarak 5–10 cm dari konektor sensor menggunakan selotip atau cable tie tanpa menekuk tajam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel charge-mode yang tergantung bebas tertiup angin kipas pendingin motor menimbulkan lonjakan palsu di 2–5 Hz yang menggelembungkan nilai kecepatan RMS menjadi 2× lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan kabel low-noise khusus bila memakai akselerometer charge-mode.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah preventif langsung untuk mencegah kerusakan sinyal Bab 5B dan Bab 5D.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 (Cabling recommendations) &amp; Serridge &amp; Licht (1987).</p>

  </details>

  <details>
  <summary><h3>C. Ground Loop dan Interferensi Medan Elektromagnetik (EMI)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kemunculan puncak palsu 50 Hz / 100 Hz (atau 60 Hz / 120 Hz) akibat selisih potensial tanah listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bodi sensor yang menyentuh casing motor terhubung ke ground daya.</li>
    <li>Bila analyzer juga terhubung ke ground lain, arus loop masuk ke jalur sinyal.</li>
    <li>Gunakan isolator base elektrik atau analyzer bertenaga baterai mengambang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EMI gangguan gelombang elektromagnetik; ground loop arus balik antara dua titik tanah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan mounting pad terisolasi listrik (anodized/keramik) pada instalasi permanen bertegangan tinggi atau dekat VFD.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor induksi 4-kutub yang diukur menggunakan alat tersambung listrik gedung langsung memunculkan puncak besar di 50 Hz tepat menyamai 2× RPM; beralih ke baterai langsung menghilangkan puncak palsu tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Jauhkan kabel sensor dari kabel daya VFD yang tidak berpelindung.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan interpretasi puncak listrik sebagai unbalance pada Bab 8B.</p>
  <p><strong>Sumber:</strong> Serridge, M., &amp; Licht, T. R. (1987), Piezoelectric Accelerometers and Vibration Preamplifiers.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Pengukuran di Atas Sirip Pendingin (Cooling Fins)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi mengapa sirip pendingin motor bukan permukaan datar yang kaku dan rentan melentur seperti garpu tala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirip pendingin melentur tajam dan merusak kontak datar magnet.</li>
    <li>Pemasangan di ujung sirip menambah efek pengungkit lentur.</li>
    <li>Selalu ukur pada bodi blok rumah bantalan (endbell) di luar area sirip.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Endbell rumah tutup bantalan motor listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih area logam padat di sekeliling rumah bantalan untuk lokasi magnet atau pad permanen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor magnet di atas sirip pendingin motor 30 kW dapat membaca frekuensi lokal 800 Hz yang tidak ada sama sekali pada poros atau bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika endbell tertutup fan shroud, gunakan lubang akses yang aman atau pad permanen berkabel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan pemasangan pada Bab 6F.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022 &amp; ISO 5348:2021.</p>

  </details>

  <details>
  <summary><h3>E. Efek Massa Sensor pada Struktur Ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan akselerometer berat tidak membebani dan menggeser frekuensi getaran komponen kecil/tipis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akselerometer industri berat (50–100 g) mengubah perilaku dinamis komponen ringan (&lt; 2 kg).</li>
    <li>Aturan praktis: massa sensor ≤ 10% dari massa efektif lokal struktur.</li>
    <li>Untuk pelat/pipa tipis kecil gunakan sensor miniatur 2–10 g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mass loading pergeseran frekuensi akibat berat sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa rasio massa m_sensor / m_lokal sebelum merekam data pipa instrumentasi tipis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempelkan sensor 80 g ke pipa kapiler tembaga 100 g menurunkan frekuensi alaminya drastis dan memberi nilai getaran palsu jauh lebih rendah dari kondisi aslinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjadi masalah pada rumah bantalan besi cor seberat puluhan kilogram.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan efek massa terpusat Buku 32 Bab 21D.</p>
  <p><strong>Sumber:</strong> ISO 7626-1:2011 &amp; Ewins, D. J. (2000), Bab 3.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Menempatkan Sensor pada Arah yang Tidak Tegak Lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kemiringan sumbu sensor yang mencampur komponen horizontal dan vertikal serta merusak konsistensi tren.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akselerometer satu sumbu mengukur proyeksi cos θ dari getaran sebenarnya.</li>
    <li>Kemiringan 30° memotong sinyal arah utama hingga 13,4% (cos 30° = 0,866).</li>
    <li>Gunakan penanda sumbu H, V, A yang jelas pada mesin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ sudut deviasi pemasangan sensor terhadap sumbu target (derajat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jaga kemiringan pemasangan di bawah 10° (galat &lt; 1,5%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor yang ditempel miring 45° di sudut rumah bantalan pompa menghasilkan bacaan campuran 70,7% H dan 70,7% V yang tidak cocok dibandingkan dengan tren bulan lalu.</p>

  <h4>Batas Cakupan</h4>
  <p>Akselerometer triaksial meminimalkan risiko ini tetapi tetap perlu orientasi konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan keterulangan data rute Bab 16.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Membiarkan Sensor Terbentur Saat Menurunkan Magnet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi kristal piezoelektrik dan mencegah spike saturasi ADC akibat melepaskan tarikan magnet kuat secara mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnet neodymium kuat yang menghantam baja menghasilkan kejut ratusan hingga ribuan g.</li>
    <li>Kejut tersebut memicu saturasi amplifier (settling time beberapa detik).</li>
    <li>Tunggu minimal 5–10 detik hingga sinyal DC bias kembali stabil sebelum merekam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Settling time waktu pemulihan elektronik IEPE setelah kejut listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gulirkan (roll) dasar magnet dari pinggir ke permukaan logam secara perlahan dan tunggu stabilisasi layar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Merekam spektrum tepat 1 detik setelah magnet menempel keras pada baja menghasilkan energi DC palsu sangat besar yang mendominasi pita rendah 2–20 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek selalu bahwa indikator bias tegangan IEPE berada di zona normal (sekitar 8–12 V) sebelum merekam.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar periksa disiplin kerja operator lapangan.</p>
  <p><strong>Sumber:</strong> Panduan Praktis Pengukuran Sensor IEPE &amp; ISO 5348:2021.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Hubungan Evaluasi Zona dengan Fondasi Besaran Buku 25 sebagai Rujukan Tunggal Tabel Zona</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengikat arsitektur seri buku Getaran Mekanik: Buku 25 membangun definisi besaran dasar (perpindahan, kecepatan, percepatan), sedangkan Buku 33 ini menjadi acuan tunggal tabel zona ISO 20816 dan cara menafsirkannya.</p>

  <details>
  <summary><h3>A. Pembagian Peran Antara Buku 25 dan Buku 33</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas tegas agar penulis dan pembaca tahu tepat di buku mana definisi besaran dan tabel zona disimpan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 25: besaran dasar (x, v, a), konversi RMS/Peak/P-P, dan kerangka pengantar getaran mekanik.</li>
    <li>Buku 33: tabel zona resmi ISO 20816, tata cara pemasangan sensor (ISO 5348), isolasi getaran, dan pelaporan.</li>
    <li>Menghindari konflik angka ganda di antara buku dalam satu seri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Single source of truth (sumber rujukan tunggal) tabel zona evaluasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Seluruh buku lanjutan di seri ini merujuk balik ke Bab 9 Buku 33 saat menyebut batas Zona A/B/C/D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat Buku 54 (balancing) atau buku Perawatan Prediktif menilai keberhasilan penurunan getaran, mereka merujuk batas 1,4 / 2,8 / 4,5 mm/s RMS dari Bab 9C Buku 33.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila standar ISO diperbarui di masa depan, hanya tabel pada Buku 33 yang perlu disinkronkan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsistensi langsung dengan Batas Cakupan utama header buku.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022 / 2026.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Kecepatan (mm/s RMS) Dipilih sebagai Besaran Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau kembali alasan fisika mengapa ISO 20816 memakai kecepatan getaran untuk pita 10–1.000 Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan (μm) terlalu peka pada frekuensi rendah (&lt; 10 Hz).</li>
    <li>Percepatan (g) terlalu peka pada frekuensi tinggi (&gt; 1.000 Hz).</li>
    <li>Kecepatan (mm/s) berbanding lurus energi kinetik dan tegangan lelah pada pita menengah 10–1.000 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v = ω x = a / ω; energi getaran proporsional v².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan v_rms (mm/s) untuk evaluasi keparahan umum mesin 600–15.000 RPM.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tingkat keparahan 2,8 mm/s RMS yang sama: di 10 Hz perpindahannya 44,6 μm RMS (0,045 mm), sedangkan di 1.000 Hz hanya 0,45 μm RMS (100× lebih kecil!).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk mesin sangat lambat (&lt; 600 RPM), ISO tetap menyarankan pemantauan perpindahan tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi fondasi kinematika getaran Buku 25.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4 &amp; Annex A.</p>

  </details>

  <details>
  <summary><h3>C. Konversi Cepat Antar Besaran (μm, mm/s, g) pada Frekuensi Tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan rumus praktis konversi cepat untuk memeriksa ulang pembacaan alat di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>v_rms (mm/s) = 2πf × d_rms (mm) = 0,006283 × f × d_rms (μm).</li>
    <li>a_rms (g) = 0,0006407 × f × v_rms (mm/s).</li>
    <li>Hanya eksak untuk satu frekuensi sinus dominan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f frekuensi (Hz); d_rms (μm); v_rms (mm/s); a_rms (g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>d_rms (μm) = 159,15 × v_rms / f.</li>
    <li>d_(p-p) (μm) = 450,16 × v_rms / f.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Getaran dominan 1× RPM pada 25 Hz sebesar 2,8 mm/s RMS setara dengan d_rms = 17,8 μm RMS atau d_(p-p) = 50,4 μm P-P.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menerapkan rumus frekuensi tunggal ini pada sinyal broadband acak.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan hitungan tangan terhadap integrasi sinyal di Bab 5D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 1.6 &amp; Buku 25.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Terhadap Prosedur Balancing (Buku 54)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa Buku 33 hanya menilai status zona dan kelayakan operasi, bukan menghitung bobot koreksi balancing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 33 mendeteksi apakah mesin berada di Zona A, B, C, atau D.</li>
    <li>Bila dominan 1× RPM dan diputuskan perlu balancing, prosedur dua bidang/koefisien pengaruh ada di Buku 54.</li>
    <li>Menjaga buku tetap ramping dan fokus pada isolasi, pengukuran, dan evaluasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Balancing: topik Buku 54 (Konstruksi dan Perancangan Mekanikal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sertakan catatan rujukan silang ke Buku 54 pada laporan tindak lanjut Zona C/D bila ada indikasi getaran 1× dominan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi Zona C pada kipas yang menunjukkan puncak dominan 1× RPM dilaporkan sebagai &#x27;memerlukan penjadwalan pemeriksaan lebih lanjut (kandidat balancing, lihat Buku 54)&#x27;.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menulis instruksi bobot koreksi balancing di dalam laporan evaluasi awal Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras penuh dengan header Batas Cakupan.</p>
  <p><strong>Sumber:</strong> ISO 21940-11:2016 &amp; arsitektur seri buku.</p>

  </details>

  <details>
  <summary><h3>E. Sinkronisasi Revisi Standar ISO 20816-3:2022 ke 2026</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak praktis penerbitan edisi ISO 20816-3:2026 bagi pemakai tabel Buku 33.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi 2026 terbit 28 Oktober 2026 menggantikan edisi 2022.</li>
    <li>Nilai batas Group 1 dan Group 2 tetap identik dengan edisi 2022.</li>
    <li>Pembaruan utama adalah penambahan Group 3 untuk mesin kecil berdaya ≤ 15 kW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISO 20816-3:2022 (Group 1 &amp; 2) vs ISO 20816-3:2026 (Group 1, 2 &amp; 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk penerimaan resmi mesin kecil ≤ 15 kW baru, selalu rujuk langsung Tabel A.3 dokumen ISO 20816-3:2026.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel batas 1,4 / 2,8 / 4,5 mm/s RMS untuk motor pompa 45 kW (Group 2 kaku) tetap sahih tanpa perubahan pada edisi 2022 maupun 2026.</p>

  <h4>Batas Cakupan</h4>
  <p>Cantumkan selalu tahun edisi ISO yang dipakai dalam kontrak maupun laporan uji.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan informasi Buku 33 mutakhir terhadap edisi terbaru.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2026 (menggantikan ISO 20816-3:2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Menilai Kipas dan Pompa Satu Unit dengan Zona ISO 20816</h2></summary>

<p><strong>Catatan:</strong> Bab studi kasus terpadu ini menerapkan seluruh rantai kerja Buku 33 (verifikasi isolator, pemasangan sensor, akuisisi data, bacaan RMS dan FFT dasar, hingga keputusan zona ISO 20816-3) pada satu unit kipas 75 kW dan satu unit pompa 45 kW.</p>

  <details>
  <summary><h3>A. Profil Unit dan Klasifikasi Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendata spesifikasi motor, kecepatan kerja, daya, tipe isolator, dan kelas tumpuan kedua unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit A: Kipas sentrifugal 75 kW, 1.480 RPM (24,67 Hz), di atas pegas baja defleksi 25 mm.</li>
    <li>Unit B: Pompa sentrifugal 45 kW, 2.950 RPM (49,17 Hz), terpasang langsung di atas fondasi beton masif.</li>
    <li>Keduanya masuk Group 2 (15–300 kW) ISO 20816-3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unit A = Group 2 Flexible (2,3 / 4,5 / 7,1 mm/s); Unit B = Group 2 Rigid (1,4 / 2,8 / 4,5 mm/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan status isolator Unit A bebas short-circuit (celah stopper dan konektor fleksibel).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena Unit A berada di atas pegas 25 mm (f_n = 3,15 Hz, rasio 0,13 terhadap 24,67 Hz), statusnya jelas Flexible. Unit B di atas beton tebal berstatus Rigid.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua unit diukur saat kondisi tunak beban normal ≥ 80%.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan klasifikasi Group dan tumpuan dari Bab 9C dan 9E.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Annex A, Tabel A.2.</p>

  </details>

  <details>
  <summary><h3>B. Rencana Pengukuran dan Pengaturan Analyzer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik ukur, jenis sensor, cara pemasangan, dan parameter akuisisi FFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor: akselerometer IEPE 100 mV/g terkalibrasi (1 g @ 159,2 Hz).</li>
    <li>Pemasangan: magnet dua-kutub pada area bersih rumah bantalan M-DE, M-NDE, F-DE/P-DE, F-NDE/P-NDE.</li>
    <li>Pengaturan: pita 10–1.000 Hz, f_s = 2.560 Hz, 1.600 garis (Δf = 0,625 Hz), Hanning, 8 rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>12 titik pengukuran (H, V, A) per unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan cek kebisingan latar (background) saat unit sedang mati bila memungkinkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Δf = 0,625 Hz, waktu rekam per blok T = 1,6 detik; dengan 8 rata-rata overlap 50%, total waktu per titik ≈ 7,2 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan kabel sensor diikat rapi ke rangka agar bebas ayunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur Bab 5, 6, 7, dan 12.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 &amp; ISO 20816-3:2022.</p>

  </details>

  <details>
  <summary><h3>C. Hasil Pengukuran Unit A (Kipas 75 kW, Flexible)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi nilai overall RMS seluruh arah pada kipas sentrifugal dan mengklasifikasikan zonanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>M-DE: H = 2,1; V = 1,6; A = 1,4 mm/s RMS.</li>
    <li>F-DE: H = 3,8; V = 2,4; A = 1,9 mm/s RMS.</li>
    <li>F-NDE: H = 4,1; V = 2,6; A = 1,8 mm/s RMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai maksimum menentukan status zona unit: 4,1 mm/s RMS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan 4,1 mm/s RMS ke batas Group 2 Flexible (2,3 / 4,5 / 7,1 mm/s).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun angka 4,1 mm/s RMS terdengar tinggi, pada kategori Group 2 Flexible nilai tersebut masih masuk **Zona B** (di bawah 4,5 mm/s), tetapi sudah mendekati batas atas Zona B (91% dari batas B/C).</p>

  <h4>Batas Cakupan</h4>
  <p>Karena sudah dekat batas B/C (4,5 mm/s), unit perlu dipantau lebih rapat dan diperiksa spektrumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan betapa krusialnya klasifikasi kaku vs lentur Bab 9E.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Tabel A.2.</p>

  </details>

  <details>
  <summary><h3>D. Hasil Pengukuran Unit B (Pompa 45 kW, Rigid)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi nilai overall RMS pada pompa 45 kW yang dipasang kaku di atas beton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>M-DE: H = 1,9; V = 1,5; A = 1,8 mm/s RMS.</li>
    <li>P-DE: H = 3,6; V = 2,2; A = 3,1 mm/s RMS.</li>
    <li>P-NDE: H = 2,9; V = 1,8; A = 2,4 mm/s RMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai maksimum: 3,6 mm/s RMS pada P-DE Horizontal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan 3,6 mm/s RMS ke batas Group 2 Rigid (1,4 / 2,8 / 4,5 mm/s).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun nilai maksimum Unit B (3,6 mm/s) lebih kecil dari Unit A (4,1 mm/s), Unit B berstatus **Zona C** (melampaui 2,8 mm/s!) karena berdiri di atas fondasi kaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi hanya diperbolehkan terbatas sambil menjadwalkan pemeriksaan lebih lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Pelajaran kunci mengapa membandingkan angka antar mesin tanpa status fondasi selalu keliru.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Tabel A.2.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Spektrum FFT Dasar Kedua Unit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat puncak dominan spektrum kedua unit untuk memperkaya laporan tanpa melompat ke diagnosis pasti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit A (F-NDE H): puncak dominan 1× RPM (24,67 Hz) sebesar 3,7 mm/s RMS, harmonik kecil lainnya.</li>
    <li>Unit B (P-DE H &amp; A): puncak 1× RPM (49,17 Hz) sebesar 2,0 mm/s dan 2× RPM (98,3 Hz) sebesar 2,8 mm/s RMS.</li>
    <li>Lantai derau kedua unit normal (&lt; 0,05 mm/s).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overall RMS Unit A = √(3,7² + kecil) ≈ 4,1 mm/s; Unit B ≈ √(2,0² + 2,8²) = 3,44 mm/s (ditambah harmonik kecil menjadi 3,6 mm/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laporkan rasio komponen 1× dan 2× secara objektif sebagai data masukan tim diagnosis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Data spektrum mengindikasikan Unit A didominasi komponen sinkron 1× (bisa dirujuk untuk pemeriksaan lanjut seperti Buku 54), sementara Unit B memiliki komponen kuat di 2× dan arah aksial.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai prinsip Bab 23, laporan evaluasi awal tidak mengklaim penyebab pasti sebelum inspeksi mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 ke keputusan tindak lanjut Bab 23.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>F. Rekomendasi Dokumentasi dan Tindak Lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel keputusan akhir yang jelas untuk manajemen pabrik dari hasil evaluasi kedua unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit A (Zona B atas): lanjutkan operasi dengan pemantauan lebih sering (misal 2 minggu sekali).</li>
    <li>Unit B (Zona C): jadwalkan pemeriksaan mendalam (alignment, baut dasar, dan perpipaan) pada kesempatan berhenti terdekat.</li>
    <li>Lampirkan foto posisi sensor dan status isolator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksi tindak lanjut proporsional berbasis zona dan tren.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan tanggal evaluasi ulang dan penanggung jawab jelas untuk setiap temuan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menyajikan tabel evaluasi berdampingan beserta alasan Rigid/Flexible, manajer pemeliharaan dapat memprioritaskan perbaikan pada Unit B walaupun angka mm/s-nya lebih kecil daripada Unit A.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua data disimpan sebagai arsip tren tahunan unit.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup studi kasus terintegrasi sebelum latihan pemilihan isolator Bab 15.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Memilih Kekakuan Isolator dari Defleksi Statik yang Diizinkan Fondasi</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpandu ini melatih pembaca memilih isolator nyata untuk kompresor 600 kg (1.200 RPM) ketika ruang dan fondasi membatasi defleksi statik maksimum.</p>

  <details>
  <summary><h3>A. Pengumpulan Data Mesin dan Batas Defleksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendata berat total, distribusi titik tumpu, RPM kerja, dan batas defleksi izin pipa fleksibel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa unit total: m = 600 kg (4 kaki merata → 150 kg per kaki).</li>
    <li>Putaran kerja: N = 1.200 RPM (f_d = 20,0 Hz).</li>
    <li>Batas defleksi statik izin oleh koneksi pipa: δ_max = 12 mm.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_kaki = 150 kg; beban W = 150 × 9,81 = 1.471,5 N per isolator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung frekuensi alami minimum yang dapat dicapai dalam batas δ_max = 12 mm.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada batas δ_max = 12 mm, frekuensi alami terendah adalah f_n = 15,76 / √12 = 4,55 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika pusat massa eksentris, hitung reaksi tiap kaki terlebih dahulu (Bab 3D).</p>

  <h4>Keterkaitan</h4>
  <p>Langkah awal mengikuti rumus Bab 3A.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Kekakuan Target per Isolator k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi beban per kaki dan defleksi statik target menjadi kekakuan pegas k (N/mm atau kN/m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih target kerja aman δ_target = 10 mm (memberi ruang di bawah batas 12 mm).</li>
    <li>k = W / δ_target.</li>
    <li>Cek bahwa frekuensi alami masih memenuhi r &gt; √2 dan target isolasi ≥ 85%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k kekakuan satu isolator (N/mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>k = (m_kaki × 9,81) / δ_target (N/mm).</li>
    <li>f_n = 15,76 / √δ_target.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan δ_target = 10 mm: k = 1.471,5 / 10 = 147,2 N/mm (147,2 kN/m). Frekuensi alami f_n = 4,98 Hz, rasio r = 4,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Total kekakuan keempat isolator paralel = 4 × 147,2 = 588,6 kN/m.</p>

  <h4>Keterkaitan</h4>
  <p>Input langsung untuk memilih nomor seri katalog pabrikan.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi Transmissibilitas &amp; Efisiensi Isolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi berapa persen gaya gangguan 20 Hz yang berhasil dicegah masuk ke lantai gedung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung TR pada r = 4,01 untuk pegas baja (ζ = 0,02) dan karet (ζ = 0,10).</li>
    <li>Hitung efisiensi isolasi (1 - TR) × 100% dan atenuasi (dB).</li>
    <li>Pastikan memenuhi target minimal 85%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r = 20,0 / 4,98 = 4,01.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>TR = √[(1 + (2ζr)²) / ((1 - r²)² + (2ζr)²)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pegas baja (ζ = 0,02): TR = 0,067 (isolasi 93,3%, 23,5 dB). Untuk karet (ζ = 0,10): TR = 0,085 (isolasi 91,5%).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada karet, cek ulang kekakuan dinamis R_d = 1,3–1,5 yang menaikkan f_n menjadi ~5,8 Hz.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rumus Bab 1A dan Bab 3B.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>D. Seleksi dari Rentang Kapasitas Katalog (Margin 60–90%)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ukuran katalog isolator yang tepat agar pegas bekerja di zona beban optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban aktual per kaki = 150 kg.</li>
    <li>Cari katalog berkapasitas maksimum antara 167 kg (150/0,9) dan 250 kg (150/0,6).</li>
    <li>Hindari memilih pegas kapasitas 500 kg karena terlalu kaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Utilization ratio = m_aktual / m_rated ∈ [0,60; 0,90].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek defleksi aktual pada katalog terpilih: δ_aktual = δ_rated × (m_aktual / m_rated).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika katalog menyediakan seri Pegas-A (kapasitas 200 kg, δ_rated = 13,5 mm), beban 150 kg menghasilkan rasio pemanfaatan 75% dan defleksi aktual 13,5 × 0,75 = 10,1 mm (pas target!).</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi bahwa rasio kekakuan lateral terhadap vertikal k_h / k_v ≥ 1,0 agar unit tidak mudah miring.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan pembelian isolator Bab 2F.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>E. Pengecekan Gaya Transien Saat Start-Up dan Stop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan isolator tidak menghantam batas padat (solid height) saat motor melintasi resonansi f_n ≈ 5 Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama start-up singkat, frekuensi eksitasi melewati r = 1.</li>
    <li>Ruang gerak sisa pegas (travel to solid) sebaiknya minimal 50% dari defleksi kerja.</li>
    <li>Pasang limit stop bila gaya kejut torsi sangat besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solid height tinggi pegas saat seluruh kumparan rapat menyentuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan tinggi bebas dikurangi defleksi kerja menyisakan jarak ≥ 5–8 mm sebelum solid height.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada seri Pegas-A (δ_aktual = 10,1 mm), pastikan ruang gerak sisa menuju solid height minimal 10 mm lagi agar tidak terjadi bunyi benturan logam saat start-up.</p>

  <h4>Batas Cakupan</h4>
  <p>Percepat waktu ramp-up VFD melintasi pita resonansi 3–7 Hz bila mesin memakai inverter.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti peringatan stopper Bab 3G.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>F. Skenario Bila Target Isolasi Tidak Tercapai di Batas δ_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan jalan keluar rekayasa ketika batas defleksi fondasi/pipa terlalu sempit untuk mencapai target isolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi 1: ganti pipa kaku menjadi konektor fleksibel berkapasitas gerak lebih besar.</li>
    <li>Opsi 2: tambahkan blok beton inersia (Bab 20) untuk menurunkan amplitudo gerak.</li>
    <li>Opsi 3: naikkan efisiensi dengan pegas baja rendah redaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off defleksi izin vs efisiensi isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ulang r dan TR untuk setiap opsi sebelum merekomendasikan revisi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika batas δ_max diperketat menjadi hanya 3 mm (f_n = 9,1 Hz, r = 2,2), efisiensi isolasi turun ke ~75%; untuk mempertahankan 90%, konektor pipa harus ditingkatkan agar mengizinkan δ ≥ 10 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengorbankan fleksibilitas pipa demi memaksakan pegas keras.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan blok inersia Bab 20 dan pipa fleksibel Bab 19.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>G. Latihan Mandiri dan Kunci Pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan latihan variasi pompa 900 RPM dengan kunci angka cepat untuk pengujian pemahaman pembaca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal: pompa 400 kg (4 kaki merata), 900 RPM (15 Hz), target isolasi ≥ 90% dengan pegas baja (ζ = 0,02).</li>
    <li>Tentukan f_n maksimum, δ_min, dan k per kaki.</li>
    <li>Bandingkan hasil Anda dengan kunci.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_kaki = 100 kg (W = 981 N); f_d = 15 Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>r_min ≈ √(1/0,10 + 1) = 3,32 → f_n ≤ 15 / 3,32 = 4,52 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: δ_min = 248,4 / 4,52² = 12,2 mm (pilih katalog 15 mm); f_n = 4,07 Hz; k = 981 / 15 = 65,4 N/mm per isolator; TR = 0,080.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa ulang dengan berat air penuh di dalam rumah pompa saat operasi nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan seluruh alur seleksi Bab 1–3.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Rute Ukur Berkala dan Penandaan Titik Ukur Permanen pada Rumah Bantalan</h2></summary>

<p><strong>Catatan:</strong> Pengukuran satu kali hanya memberikan potret sesaat. Penandaan titik ukur permanen dan penyusunan rute ukur yang rapi memastikan data dari bulan ke bulan selalu konsisten dan efisien.</p>

  <details>
  <summary><h3>A. Penandaan Titik Permanen (Cat Stensil vs Mounting Pad)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode penandaan titik ukur agar setiap teknisi menempelkan sensor pada posisi tepat yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stensil cat tahan panas: murah dan cepat untuk rute magnet.</li>
    <li>Cakram baja (mounting pad) berlem epoxy keras: akurasi dan keterulangan tertinggi.</li>
    <li>Lubang ulir permanen (stud): standar wajib untuk mesin kritis &gt; 300 kW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mounting pad cakram baja bundar/heksagonal dengan ulir 1/4-28 atau M6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bersihkan permukaan hingga logam mengilap sebelum mengelem pad atau mengecat lingkaran penanda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan mounting pad pada 20 pompa proses menurunkan variasi pembacaan antar teknisi dari ±25% menjadi kurang dari ±4%.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan meletakkan pad tepat di atas garis sambungan las kasar atau lubang baut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik pemasangan Bab 6B.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021.</p>

  </details>

  <details>
  <summary><h3>B. Penyusunan Urutan Rute Ukur Berdasarkan Zona Pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan daftar mesin secara geografis agar waktu tempuh teknisi efisien dan risiko terlewat minimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan aset per lantai/ruangan/proses (misal Ruang Pompa Chiller, Atap AHU, Ruang Kompresor).</li>
    <li>Tentukan titik mulai dan urutan arah jarum jam.</li>
    <li>Catat syarat keselamatan khusus tiap zona (panas, bising, area bertekanan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Route list daftar berurutan mesin dan titik ukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rancang satu rute selesai dalam 1–2 jam kerja agar konsentrasi teknisi tetap terjaga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengurutkan 15 unit pompa dari sisi timur ke barat memangkas waktu jalan kaki dan mengurangi kelelahan hingga 35% dibanding daftar berdasarkan nomor inventaris acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari melewati jalur panas atau sabuk berputar terbuka saat berpindah titik.</p>

  <h4>Keterkaitan</h4>
  <p>Efisiensi operasional pengumpulan data sebelum evaluasi zona Bab 9.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>C. Penentuan Interval Pengukuran Awal Berdasarkan Zona</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jadwal ukur berkala sederhana secara proporsional terhadap tingkat kritis mesin dan zona ISO terkini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona A/B stabil: ukur berkala (misal bulanan atau triwulanan).</li>
    <li>Zona B tinggi (dekat batas B/C): perpendek interval (misal 2 mingguan).</li>
    <li>Zona C: pantau ketat mingguan sampai perbaikan terlaksana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval inspeksi berbasis kondisi dan kekritisan aset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sesuaikan interval bila terjadi perubahan suara, suhu bantalan, atau perbaikan besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi kasus Bab 14, Unit A (Zona B atas) dijadwalkan ulang tiap 2 minggu sementara Unit B (Zona C) dipantau mingguan hingga jadwal perbaikan tiba.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyusunan program manajemen alarm otomatis dan predictive maintenance menyeluruh berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Konsisten dengan Batas Cakupan header buku.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Cepat di Lokasi Sebelum Meninggalkan Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan layar 10 detik sebelum mencopot sensor untuk memastikan data bebas cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek angka overall RMS masuk akal dibanding bulan sebelumnya.</li>
    <li>Cek tidak ada indikator overload atau bias tegangan IEPE error.</li>
    <li>Cek kurva spektrum tidak didominasi lonjakan palsu di bawah 5 Hz (ski-slope).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>In-field data quality gate (gerbang kualitas data di tempat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ulangi titik ukur saat itu juga bila muncul lonjakan mencurigakan &gt; 50% dibanding data terakhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan puncak ski-slope palsu akibat kabel belum diikat langsung di ruang pompa menghemat satu kali perjalanan balik inspeksi lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu bandingkan pembacaan pada kondisi beban operasi yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah masuknya kesalahan Bab 12 ke dalam arsip tren.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021.</p>

  </details>

  <details>
  <summary><h3>E. Pengarsipan Penamaan Berkas dan Foto Referensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat konvensi penamaan folder dan berkas digital agar mudah ditelusuri siapa saja saat audit atau serah terima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan pola YYYY-MM-DD_[KodeAset]_[Titik]_[Arah].</li>
    <li>Sertakan satu foto jelas lokasi tempel sensor pada setiap aset baru.</li>
    <li>Simpan cadangan di drive bersama perusahaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Naming convention baku file data getaran dan foto.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Contoh nama berkas: 2026-12-17_P101_PDE_H.csv.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat teknisi baru menggantikan rute, foto titik ukur memastikan tidak ada kesalahan penempatan sensor di sisi casing yang salah.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu sertakan berkas catatan kondisi operasi berdampingan dengan data spektrum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan utama penyusunan laporan foto pada Bab 22.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas Evaluasi Zona untuk Mesin Resiprokal dan Mesin Berfondasi Lentur</h2></summary>

<p><strong>Catatan:</strong> Tidak semua mesin bergetar sehalus pompa sentrifugal. Mesin bolak-balik (resiprokal) dan unit berfondasi lentur memiliki karakteristik getaran berbeda yang membutuhkan bagian standar dan pita frekuensi tersendiri.</p>

  <details>
  <summary><h3>A. Mengapa Mesin Resiprokal Tidak Dinilai dengan ISO 20816-3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan sifat gaya guncang inersia piston bolak-balik dibanding rotor putar seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak piston membangkitkan gaya harmonik primer (1×) dan sekunder (2×) yang secara alami jauh lebih besar.</li>
    <li>Energi getaran dominan berada di frekuensi rendah (2–300 Hz).</li>
    <li>Gunakan ISO 20816-8:2018 (kompresor resiprokal) atau ISO 10816-6 (mesin resiprokal umum &gt; 100 kW).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISO 20816-8:2018 berlaku untuk kecepatan 120–1.800 RPM, pita lebar 2–1.000 Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan pernah menerapkan batas 2,8 mm/s RMS (ISO 20816-3 Group 2 kaku) pada blok silinder kompresor piston.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor udara piston yang sehat wajar memiliki getaran rangka 5–8 mm/s RMS; memakainya di tabel ISO 20816-3 akan melabelinya secara keliru sebagai Zona D berbahaya.</p>

  <h4>Batas Cakupan</h4>
  <p>Motor listrik penggerak kompresor tetap dinilai terpisah memakai bagian ISO 20816-3 yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas evaluasi ke desain isolator mesin resiprokal Bab 18.</p>
  <p><strong>Sumber:</strong> ISO 20816-8:2018, Klausul 1 &amp; 4.</p>

  </details>

  <details>
  <summary><h3>B. Pita Frekuensi 2–1.000 Hz pada ISO 20816-8:2018</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan rentang frekuensi dan besaran tambahan (perpindahan/kecepatan) saat mengukur sistem kompresor bolak-balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita keseluruhan wajib 2–1.000 Hz (bukan 10–1.000 Hz).</li>
    <li>Bila dominan di bawah frekuensi sudut 10 Hz, ukur pula perpindahan RMS (mm atau μm).</li>
    <li>Titik ukur mencakup fondasi, bagian atas rangka (frame), silinder, dan bejana peredam pulsasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Corner frequency 10 Hz dan 200 Hz pada kurva evaluasi ISO 20816-8:2018.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan rantai ukur (sensor &amp; ADC) memiliki batas bawah f_L ≤ 0,5 Hz agar pita 2–10 Hz tidak terpotong.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompresor gas 300 RPM (5 Hz), gaya guncang utama berada tepat di 5 Hz dan 10 Hz sehingga filter HPF 10 Hz akan menghapus seluruh gejala utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria evaluasi ISO 20816-8 bertujuan mencegah retak lelah pipa dan fondasi, bukan memantau katup internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan peringatan batas bawah frekuensi Bab 5F.</p>
  <p><strong>Sumber:</strong> ISO 20816-8:2018, Klausul 4.2 &amp; 4.3.</p>

  </details>

  <details>
  <summary><h3>C. Karakteristik Pengukuran pada Mesin Berfondasi Lentur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi mengapa mesin di atas lantai baja bertingkat atau pegas lunak secara alami menunjukkan simpangan lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fondasi lentur kurang menahan gerak rumah bantalan dibanding blok beton masif.</li>
    <li>Energi getaran sama menghasilkan kecepatan mm/s lebih tinggi karena kekakuan lokal lebih kecil.</li>
    <li>Oleh sebab itu batas zona Flexible (ISO 20816-3) naik satu tingkat di atas Rigid.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Group 2 Flexible (2,3 / 4,5 / 7,1 mm/s) vs Rigid (1,4 / 2,8 / 4,5 mm/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur selalu rasio frekuensi alami dudukan terhadap RPM sebelum menaikkan kelas fondasi ke Flexible.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah AHU di atap gedung di atas pegas baja dengan getaran 3,8 mm/s RMS (Group 2 Flexible) masih berstatus Zona B, sedangkan bila di atas beton masif masuk Zona C.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menaikkan status mesin menjadi Flexible tanpa bukti teknis bahwa f_n,sys &lt; f_op.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti studi kasus Unit A Bab 14C.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 4 &amp; Annex A.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Getaran Struktur vs Getaran Mesin di Atas Pegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan batas aman mekanis mesin (mm/s di rumah bantalan) terhadap kenyamanan penghuni lantai (di lantai bawah pegas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin di atas pegas bisa tenang atau sedang (2–4 mm/s) sementara lantai di bawahnya jauh lebih kecil (&lt; 0,2 mm/s) jika isolator bekerja.</li>
    <li>Sebaliknya, lantai tipis bisa beresonansi hebat meski mesin bergetar rendah.</li>
    <li>Ukur kedua titik (di atas rangka mesin dan di lantai beton di luar isolator).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Insertion loss = 20 log₁₀(v_mesin / v_lantai) (dB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung rasio v_lantai / v_mesin untuk memverifikasi kinerja isolator aktual di lapangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rangka kipas bergetar 3,5 mm/s dan lantai beton di sebelahnya 0,30 mm/s, rasio transmisi terukur 0,086 membuktikan isolasi efektif sebesar 91,4% (~21 dB).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran di lantai harus dilakukan saat mesin tetangga dimatikan bila memungkinkan.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada pengukuran bangunan lantai atas Bab 21.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 2631-2.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Pipa dan Peralatan Tambahan (Pulsation Damper)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti titik rawan retak lelah pada pipa cabang kecil, gauge tekanan, dan flange di sekitar kompresor resiprokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa kecil yang menggantung dari silinder sering beresonansi akibat pulsasi gas.</li>
    <li>Getaran pipa sering melebihi getaran rangka kompresor itu sendiri.</li>
    <li>Klasifikasi terpisah membantu menentukan kebutuhan klem pengaku (pipe support).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overall RMS 2–1.000 Hz pada flange masuk/keluar pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur arah tegak lurus sumbu pipa pada bentang bebas terpanjang di antara dua tumpuan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada unit kompresor gas, rangka utama dapat berstatus aman di Zona B sementara saluran pengukur tekanan kecil bergetar keras dan terancam patah lelah ulir.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan membebani pipa kecil dengan akselerometer magnet berat.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan pentingnya inspeksi pipa fleksibel Bab 19.</p>
  <p><strong>Sumber:</strong> ISO 20816-8:2018, Klausul 4.3.</p>

  </details>

  <details>
  <summary><h3>F. Batas Penerimaan Kontrak Pabrikan vs Standar ISO Umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan spesifikasi ketat OEM (seperti API 610 atau kontrak FAT) mengesampingkan angka batas zona ISO umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ISO 20816 bersifat umum untuk populasi mesin industri luas.</li>
    <li>Pabrikan atau standar sektor (misal API 610 untuk pompa minyak/gas) sering menetapkan batas penerimaan jauh lebih rendah.</li>
    <li>Selalu cek dokumen spesifikasi proyek sebelum memutuskan lulus/gagal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FAT Factory Acceptance Test; SAT Site Acceptance Test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan batas yang lebih ketat antara kontrak OEM dan ISO 20816-3 saat komisioning unit baru.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin baru di FAT umumnya diminta mencapai Zona A (≤ 1,4 mm/s untuk Group 2 rigid atau sesuai API), walaupun untuk operasi jangka panjang ISO mengizinkan Zona B (≤ 2,8 mm/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Catat selalu rujukan dokumen pembanding secara eksplisit pada lembar evaluasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata tertib pelaporan Bab 22.</p>
  <p><strong>Sumber:</strong> ISO 20816-3:2022, Klausul 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Isolasi Getaran Mesin Reciprocating dengan Gaya Guncang Tak Merata Sekilas</h2></summary>

<p><strong>Catatan:</strong> Kompresor piston dan genset diesel menghasilkan gaya dan momen guncang periodik beramplitudo besar pada frekuensi rendah. Isolasinya membutuhkan kombinasi pegas rendah frekuensi dan massa blok beton besar.</p>

  <details>
  <summary><h3>A. Karakteristik Gaya Inersia Primer (1×) dan Sekunder (2×)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dua sumber utama getaran mekanis pada mekanisme engkol-piston (slider-crank).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya inersia primer (1× RPM): F₁ = m_rec r ω² cos(ωt).</li>
    <li>Gaya inersia sekunder (2× RPM): F₂ = m_rec r ω² (r/l) cos(2ωt).</li>
    <li>Pada mesin 1 silinder, kedua gaya ini tidak saling meniadakan secara internal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_rec massa bolak-balik (kg); r jari-jari engkol (m); l panjang batang torak (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rasio panjang r/l umumnya 0,25–0,30 sehingga gaya sekunder sekitar 25–30% dari gaya primer.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor 1 silinder pada 600 RPM membangkitkan gaya guncang kuat di 10 Hz (primer) dan 20 Hz (sekunder), menuntut isolator berfrekuensi alami ≤ 3 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Torsi pembakaran/kompresi juga membangkitkan momen guncang (rocking torque) terhadap sumbu poros.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kebutuhan blok inersia Bab 20.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.8.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Mesin Silinder Tunggal Lebih Sulit Diisolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tingkat ketidakseimbangan bawaan mesin 1–2 silinder terhadap mesin 4–6 silinder sejajar atau V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi 4 silinder inline meniadakan gaya primer tetapi masih menyisakan gaya sekunder 2×.</li>
    <li>Konfigurasi 6 silinder inline seimbang penuh untuk gaya primer dan sekunder.</li>
    <li>Makin sedikit silinder, makin besar rasio massa blok beton yang diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_unbal gaya tak seimbang residu mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk kompresor 1–2 silinder, gunakan blok inersia bermassa 3–5× massa mesin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Genset diesel 6 silinder di ruang basement sering cukup memakai pegas baja 25 mm di atas rangka skid kaku, sedangkan kompresor 1 silinder menuntut blok beton berat.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsultasikan data gaya dan momen tak seimbang langsung dari lembar data pabrikan mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan praktis sebelum menetapkan ukuran blok beton Bab 20.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Defleksi Tinggi dan Snubber Lateral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan isolator pegas baja berdefleksi 25–50 mm yang dilengkapi penahan gerak samping (snubber).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya guncang rendah frekuensi membutuhkan f_n di kisaran 2–3,5 Hz.</li>
    <li>Tanpa snubber, mesin akan bergoyang terlalu jauh saat melintasi resonansi start/stop.</li>
    <li>Jarak celah snubber dijaga agar tidak menyentuh saat kondisi tunak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_st = 25–50 mm (f_n = 2,2–3,1 Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan isolator memiliki rumah penahan lateral yang kaku atau peredam viskos opsional (viscous damper) untuk mesin besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor 600 RPM (10 Hz) di atas pegas baja 40 mm (f_n = 2,49 Hz) memiliki rasio r = 4,01 sehingga efisiensi isolasi mencapai ~93%.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa ruang gerak fleksibel pada seluruh pipa hisap, buang, dan selang bahan bakar.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 3G dan Bab 19.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>D. Peran Redaman Tambahan (Viscous Damper) untuk Start/Stop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan damper viskos paralel bersama pegas baja agar lonjakan resonansi singkat saat mesin dimatikan terkendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pegas baja murni memiliki redaman sangat kecil (ζ ≈ 0,01).</li>
    <li>Damper minyak/elastomer menaikkan ζ ke kisaran 0,08–0,15.</li>
    <li>Mencegah mesin mengayun liar ketika putaran melambat melewati f_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ζ_opt kompromi redaman 0,08–0,15.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi kenaikan kecil TR pada frekuensi operasi dibanding pengurangan besar puncak resonansi start/stop.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan damper ringan menaikkan TR di r = 4 dari 0,067 menjadi 0,085, namun memangkas lonjakan puncak saat resonansi (r = 1) dari 50× menjadi hanya 5×.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa kebocoran segel oli pada damper viskos secara berkala.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung kurva trade-off Bab 1C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>E. Isolasi Kompresor Terpasang di Atas Tangki (Tank-Mounted)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan unit kompresor kecil yang dibaut di atas tangki udara receiver dan cara menanganinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Letakkan isolator di bawah kaki tangki receiver (bukan hanya di antara pompa dan tangki) agar pipa pengisi tetap aman.</li>
    <li>Pastikan baut penahan lantai tidak dikencangkan mati hingga menekan karet habis.</li>
    <li>Gunakan selang fleksibel untuk sambungan keluar tangki ke jaringan udara gedung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unit tank-mounted kompresor bengkel kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasang pad elastomer tebal atau isolator karet di bawah keempat pelat kaki tangki.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit kompresor bengkel 5 HP yang dibaut kaku langsung ke lantai beton tipis menyebarkan dengung 15–30 Hz ke seluruh dinding ruang kerja di sebelahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan kaki tangki diberi celah pengurasan air kondensasi di bagian bawah.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus praktis yang sering ditemui pada industri skala kecil.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 32.</p>

  </details>

  <details>
  <summary><h3>F. Pembatasan Amplitudo Pipa Keluar Kompresor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah retak lelah pipa akibat goyangan besar rangka kompresor bolak-balik di atas pegas lunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpangan dinamis kompresor: X = F_unbal / (m_total ω²).</li>
    <li>Makin besar massa blok beton m_total, makin kecil simpangan X.</li>
    <li>Target umum simpangan puncak rangka mesin &lt; 0,5–1,0 mm untuk melindungi pipa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X = F_unbal / (m_total ω²) pendekatan frekuensi tinggi (r ≫ 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah simpangan puncak X masih di bawah batas gerak lateral yang diizinkan konektor fleksibel pipa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gaya guncang F_unbal = 2.000 N pada 10 Hz (ω = 62,8 rad/s) dan massa total unit 500 kg, simpangan X ≈ 2.000/(500×3.948) = 1,01 mm; menambah blok beton 1.500 kg memangkas gerak menjadi 0,25 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini menjadi dasar penentuan rasio massa blok beton pada Bab 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 18 langsung ke Bab 19 dan Bab 20.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Mengisolasi Mesin Resiprokal Tanpa Blok Massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bahaya meletakkan kompresor 1 silinder ringan langsung di atas pegas empuk tanpa tambahan inertia base.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak guncang bisa mencapai beberapa milimeter sehingga mematahkan konektor pipa dan kabel.</li>
    <li>Menaikkan keausan dudukan motor dan memicu alarm trip getaran palsu.</li>
    <li>Tidak direkomendasikan di luar unit kecil berperedam internal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa blok terhadap mesin ≥ 3:1 untuk mesin bolak-balik tak seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tambahkan selalu massa inersia (beton atau baja) untuk menjinakkan amplitudo mesin bolak-balik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasang kompresor piston 300 kg langsung di atas pegas tanpa blok beton membuatnya melompat kasar setiap kali mulai bekerja dan segera merobek selang fleksibel dalam beberapa bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan daya dukung lantai gedung terhadap tambahan berat blok beton.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar langsung menuju perancangan blok beton Bab 20.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perpipaan Fleksibel sebagai Pemutus Rambat Getaran ke Struktur Bangunan</h2></summary>

<p><strong>Catatan:</strong> Konektor fleksibel pipa adalah pasangan wajib isolator mesin. Tanpa pemutus rambat pada pipa masuk dan keluar, getaran pompa atau kompresor langsung meloncat menuju dinding dan plafon gedung.</p>

  <details>
  <summary><h3>A. Jenis Konektor Fleksibel: Karet Bellow vs Braided Metal Hose</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kemampuan isolasi, batas tekanan, dan batas suhu sambungan fleksibel karet terhadap selang anyaman baja tahan karat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karet bellow (twin-sphere EPDM): atenuasi suara/getaran frekuensi tinggi sangat baik, terbatas suhu ~100°C dan tekanan moderat.</li>
    <li>Braided metal hose (stainless steel): tahan suhu tinggi, uap, bahan kimia, dan tekanan tinggi.</li>
    <li>Pemasangan harus memperhatikan arah arus aliran dan bebas puntir (torsion).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pressure thrust gaya dorong akibat tekanan internal pipa × luas efektif bellow.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih konektor sesuai media fluida, tekanan desain, suhu maksimum, dan kebutuhan gerak lateral.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa air dingin chiller umumnya memakai twin-sphere EPDM rubber connector untuk memutus dengung 50–1.000 Hz, sedangkan kompresor gas panas wajib memakai braided stainless steel hose.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menekuk braided hose lebih tajam dari radius lengkung minimum pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pencegahan vibration short-circuit Bab 4A.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>B. Bahaya Gaya Dorong Tekanan (Pressure Thrust) &amp; Tie Rods</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa konektor fleksibel menggelembung dan mendorong pompa secara aksial bila tidak ditahan jangkar pipa atau tie-rod.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya aksial hidrolik F_p = P × A_eff (dapat mencapai puluhan kN pada pipa besar).</li>
    <li>Pada instalasi di atas pegas, gaya dorong ini dapat memiringkan pompa keluar dari sumbu kopling.</li>
    <li>Solusi: gunakan control rod/tie-rod beralas bushing karet (elastomer grommet).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P tekanan kerja (Pa); A_eff luas penampang efektif bellow (m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>F_p = P × π D_eff² / 4.</li>
    <li>Jangan pernah mengencangkan tie-rod dengan ring baja langsung tanpa bushing karet karena memicu short-circuit getaran!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa DN150 (D_eff ≈ 0,16 m, A_eff ≈ 0,020 m²) bertekanan 10 bar (1 MPa) menghasilkan gaya dorong aksial sebesar 20.000 N (2 ton!) pada pompa jika tanpa tie-rod atau jangkar pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa ketebalan dan kelenturan grommet karet pada control rod secara berkala.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kegagalan mekanis akibat pemasangan konektor fleksibel yang keliru.</p>
  <p><strong>Sumber:</strong> Expansion Joint Manufacturers Association (EJMA) Standards &amp; ASHRAE Bab 48.</p>

  </details>

  <details>
  <summary><h3>C. Pemasangan Tegak Lurus (90°) untuk Braided Hose</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa selang anyaman baja bekerja jauh lebih efektif meredam getaran bila dipasang tegak lurus terhadap arah getaran utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Braided metal hose kaku terhadap tarikan aksial tetapi sangat lentur terhadap lenturan lateral (geser).</li>
    <li>Pasang pipa fleksibel tegak lurus terhadap arah gerak dominan mesin.</li>
    <li>Bila butuh isolasi tiga sumbu, susun dua selang membentuk konfigurasi siku L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekakuan aksial k_ax ≫ kekakuan lateral k_lat pada selang logam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Orientasikan panjang selang paralel arah sumbu yang paling diam agar getaran dominan bekerja sebagai gerak geser.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pompa dengan getaran dominan horizontal tegak lurus poros, selang baja yang dipasang vertikal menyerap getaran jauh lebih baik dibanding dipasang lurus mendatar searah getaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Sediakan ruang bebas agar selang tidak bergesekan dengan braket atau dinding.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan efektivitas pemutus rambat pada kompresor Bab 18.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>D. Isolasi Penembusan Dinding dan Lantai (Pipe Sleeves)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pipa yang melewati lubang beton dinding/lantai bersentuhan langsung dengan struktur bangunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beri selubung pipa (sleeve) berdiameter 25–50 mm lebih besar dari pipa luar.</li>
    <li>Isi celah melingkar dengan bahan elastis (karet sel tertutup, rockwool rapat, dan sealant fleksibel).</li>
    <li>Dilarang keras menyemen mati celah pipa ke dinding.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resilient pipe sleeve pemutus kontak akustik pipa-gedung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan pipa berada tepat di tengah sleeve tanpa kontak logam-ke-beton di sisi mana pun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa riser pompa yang menyentuh tepi lubang coran lantai beton ruang mekanikal langsung mengubah pelat lantai ruang di atasnya menjadi membran speaker raksasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan firestop elastomeric khusus pada dinding tahan api (fire-rated wall).</p>

  <h4>Keterkaitan</h4>
  <p>Bagian tak terpisahkan dari isolasi bangunan lantai atas Bab 21.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Pemeliharaan Konektor Karet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali tanda penuaan elastomer (retak rambut, menggelembung, mengeras) sebelum terjadi pecah mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi visual tiap 6 bulan untuk mencari retak ozon, perubahan bentuk, atau rembesan.</li>
    <li>Jadwalkan penggantian preventif umumnya tiap 5–8 tahun tergantung suhu dan tekanan.</li>
    <li>Jangan pernah mengecat bagian karet konektor karena pelarut cat mempercepat kerapuhan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi visual preventif elastomer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat tanggal pemasangan pada tag logam kecil di dekat flange konektor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Konektor karet yang telah mengeras akibat suhu tinggi kehilangan kelenturannya dan berubah menjadi jembatan kaku yang menaikkan kebisingan pipa secara bertahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggantian konektor wajib diikuti pemeriksaan ulang alignment pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kinerja isolasi jangka panjang bersama Bab 4E.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 32.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pondasi Blok Beton sebagai Penambah Massa Sistem Isolasi Sekilas</h2></summary>

<p><strong>Catatan:</strong> Blok inersia beton (inertia base) menambah massa m secara ekonomis di atas isolator. Langkah ini menurunkan amplitudo goyangan mesin, merendahkan pusat massa, dan menjaga keselarasan rangka pompa.</p>

  <details>
  <summary><h3>A. Tiga Fungsi Utama Blok Inersia Beton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan manfaat dinamis penambahan massa beton bertulang di bawah rangka mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperkecil amplitudo gerak mesin pada frekuensi kerja (X = F / (m ω²)).</li>
    <li>Menurunkan titik pusat gravitasi (h_cg) sehingga mengurangi goyangan rocking.</li>
    <li>Memberikan dudukan sangat kaku yang menjaga alignment motor-pompa dan menahan dorongan pipa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inertia base rangka baja berisi coran beton bertulang (ρ ≈ 2.400 kg/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Volume beton V = m_target / 2.400 (m³).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan blok beton 1.200 kg (0,5 m³) di bawah pompa 400 kg membuat total massa menjadi 1.600 kg sehingga amplitudo gerak dinamis pompa anjlok menjadi hanya ¼ (25%) dari semula.</p>

  <h4>Batas Cakupan</h4>
  <p>Blok beton harus mampu didukung oleh kapasitas beban mati lantai struktur gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti prinsip penurunan amplitudo mesin Bab 18F.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>B. Rasio Massa Blok Rekomendasi untuk Berbagai Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan cepat menentukan massa blok beton sebagai kelipatan massa mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pompa sentrifugal: 1,5–2,0× massa unit (termasuk air).</li>
    <li>Kipas sentrifugal / AHU besar: 1,5–2,0× massa unit.</li>
    <li>Kompresor resiprokal / genset: 3,0–5,0× massa unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_m = m_blok / m_mesin rasio massa blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>m_total = m_mesin + m_blok.</li>
    <li>Periksa ulang pilihan kapasitas isolator untuk memikul m_total (bukan m_mesin saja!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit pompa 400 kg memakai blok beton 800 kg (rasio 2,0×) sehingga keempat isolator dipilih untuk total 1.200 kg (300 kg per kaki, bukan 100 kg).</p>

  <h4>Batas Cakupan</h4>
  <p>Di lantai atas gedung, periksa beban per m² terhadap batas desain insinyur sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi proses pemilihan katalog isolator Bab 15.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Blok Beton Tidak Mengubah Nilai r Jika Defleksi Tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan salah paham umum bahwa menambah beton otomatis memperbaiki efisiensi isolasi TR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami f_n ditentukan oleh defleksi statik δ_st = m·g / k.</li>
    <li>Jika isolator disesuaikan agar δ_st tetap sama (misal 25 mm), maka f_n, r, dan TR tidak berubah.</li>
    <li>Keuntungan blok beton adalah menurunkan amplitudo gerak X mesin dan menstabilkan pusat massa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n = 15,76 / √δ_mm tetap konstan selama δ_mm tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan blok beton untuk meredam goyangan mesin/gaya pipa, bukan sebagai pengganti defleksi isolator.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa 400 kg di atas pegas 25 mm maupun pompa + blok beton 1.600 kg di atas pegas 25 mm sama-sama memiliki f_n = 3,15 Hz dan TR yang identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila beton hanya diletakkan di atas pegas lama yang sama tanpa diganti, defleksi pegas akan meningkat 4× dan berisiko membuat pegas rapat (bottom out).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman fisika dasar Bab 1 dan Bab 3.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>D. Menurunkan Titik Pusat Gravitasi (h_cg) terhadap Rocking</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi pusat massa gabungan mesin + blok beton agar stabilitas terhadap momen guncang meningkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat massa gabungan z_cg = (m₁ z₁ + m₂ z₂) / (m₁ + m₂).</li>
    <li>Blok tebal yang diletakkan rendah menarik z_cg jauh mendekati bidang isolator.</li>
    <li>Mengurangi lengan momen goyangan akibat gaya horizontal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z_cg tinggi pusat massa gabungan dari bidang tumpuan isolator (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Target praktis: rasio lebar kaki isolator terhadap tinggi pusat massa gabungan B / z_cg ≥ 1,5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin tinggi (z₁ = 0,8 m, 400 kg) di atas blok beton rendah (z₂ = 0,15 m, 800 kg) memiliki pusat massa gabungan turun tajam ke z_cg = (400×0,8 + 800×0,15)/1.200 = 0,37 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk stabilitas ekstra pada mesin sangat tinggi, isolator dapat dipasang sejajar tepi atas blok (recessed pocket mount).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah mode goyangan 6-DOF Bab 3E.</p>
  <p><strong>Sumber:</strong> Harris, C. M., &amp; Piersol, A. G. (2002), Harris&#x27; Shock and Vibration Handbook (Ed. 5), Bab 30.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan Blok di Atas Lantai Tanah vs Lantai Atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan blok beton tertanam (floor slab foundation) di lantai dasar terhadap inertia base mengambang di atas pegas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di lantai dasar tanah, blok beton masif beristirahat di atas tanah/bantalan elastomer penuh.</li>
    <li>Di lantai atas, inertia base diletakkan di atas pegas baja dengan celah udara bebas di bawahnya.</li>
    <li>Sediakan celah minimal 25–50 mm di bawah inertia base untuk memudahkan inspeksi dan pembersihan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clearance bawah inertia base ≥ 25 mm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan rangka baja saluran (channel steel frame) dengan tulangan besi menyilang untuk mencegah retak beton.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangka inertia base standar berketebalan 150–250 mm diisi beton K-300 yang dicor di tempat setelah pelat baja diratakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tunggu pengeringan beton minimal 7–14 hari sebelum menurunkan beban mesin berat di atasnya.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan praktis menuju topik isolasi lantai atas Bab 21.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Mengabaikan Beban Dinamis Sambungan Lantai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan berat blok beton tidak menyebabkan lendutan statik lantai atas yang menurunkan frekuensi alami gedung mendekati RPM mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan beban berat di tengah bentang lantai beton menurunkan frekuensi alami pelat lantai (f_lantai).</li>
    <li>Jika f_lantai turun mendekati f_d mesin, lantai akan beresonansi.</li>
    <li>Konsultasikan posisi blok kepada insinyur struktur (sedapat mungkin dekat kolom atau balok utama).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_lantai frekuensi alami lentur pelat lantai (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Letakkan unit berat bermassa beton tepat di atas balok induk atau dekat kolom penyangga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Meletakkan inertia base 3 ton tepat di tengah bentang pelat lantai tipis meningkatkan risiko lendutan berlebih dan transmisi dengung ke ruangan di bawahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan, analisis seismik dan struktur bangunan lengkap berada di luar seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip penempatan beban balok Buku 32.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pengukuran Getaran Bangunan akibat Mesin di Lantai Atas Sekilas</h2></summary>

<p><strong>Catatan:</strong> Mesin yang lulus Zona B di ruang atap atau lantai atas tetap dapat memicu keluhan pusing atau dengung pada penghuni kantor di bawahnya. Bab ini membahas cara mengukur getaran rendah lantai gedung dengan benar.</p>

  <details>
  <summary><h3>A. Perbedaan Tingkat Getaran Mesin vs Kenyamanan Lantai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan orde magnitudo getaran mesin (1–5 mm/s) terhadap ambang batas kepekaan manusia di lantai gedung (~0,1–0,5 mm/s).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manusia mulai merasakan getaran lantai pada kecepatan sekitar 0,10–0,15 mm/s RMS.</li>
    <li>Pada 0,30–0,50 mm/s RMS, penghuni kantor mulai terganggu dan merasa tidak nyaman.</li>
    <li>Evaluasi kenyamanan manusia merujuk pedoman seperti ISO 2631-2 (bukan ISO 20816-3!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang persepsi manusia (~0,1 mm/s RMS); evaluasi kenyamanan ISO 2631-2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan menggunakan batas ISO 20816-3 (2,8 mm/s) untuk menjawab keluhan getaran lantai kantor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang kerja yang mengalami getaran lantai 0,6 mm/s RMS akibat chiller di lantai atas sangat aman secara struktur dan mesin, tetapi sudah memicu keluhan berat dari pegawai.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas kenyamanan sangat bergantung pada jenis ruang (rumah sakit/laboratorium jauh lebih ketat dari gudang).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan aplikasi pengukuran di luar rumah bantalan.</p>
  <p><strong>Sumber:</strong> ISO 2631-2 (Evaluation of human exposure to whole-body vibration - Continuous and shock-induced vibrations in buildings).</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan Sensor Sensitivitas Tinggi (500 mV/g – 1 V/g)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa akselerometer industri 100 mV/g kurang peka untuk mengukur getaran lantai gedung sangat halus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Getaran lantai 0,1 mm/s pada 20 Hz hanya memiliki percepatan ~0,0013 g RMS (1,3 mg).</li>
    <li>Sensor 100 mV/g hanya mengeluarkan tegangan 0,13 mV (hampir tenggelam di noise floor).</li>
    <li>Sensor seismik 500–1.000 mV/g menghasilkan sinyal 5–10× lebih besar dan jauh lebih bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor seismik / low-noise accelerometer (500 mV/g atau 1.000 mV/g, f_L ≤ 0,2 Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan dudukan tiga kaki berat atau lem tipis langsung ke lantai beton terbuka (bukan di atas karpet tebal!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur lantai di atas karpet atau lantai kayu berongga dapat mendistorsi pembacaan hingga 50%; singkap karpet atau ukur pada alas beton/kolom terdekat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan tidak ada langkah kaki orang berjalan di sekitar sensor selama perekaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan panduan sensitivitas sensor dari Bab 5C.</p>
  <p><strong>Sumber:</strong> ISO 5348:2021 &amp; Panduan Aplikasi Sensor Seismik.</p>

  </details>

  <details>
  <summary><h3>C. Uji Mati-Nyala (ON/OFF Test) untuk Membuktikan Sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perbandingan spektrum FFT lantai saat mesin mati (background) vs hidup guna membuktikan keterkaitan sebab-akibat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekam spektrum lantai saat mesin target mati sebagai noise floor lingkungan (lalu lintas, lift, dll.).</li>
    <li>Nyalakan mesin target hingga stabil lalu rekam ulang pada titik lantai yang sama.</li>
    <li>Puncak tajam tepat di f_1x mesin yang muncul hanya saat ON menjadi bukti kuat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔA = A_ON - A_OFF kontribusi murni mesin target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan frekuensi puncak lantai terhadap 1× dan 2× RPM seluruh mesin di lantai atas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika lantai ruang rapat bergetar pada 24,7 Hz tepat saat kipas 1.480 RPM (24,67 Hz) dinyalakan dan menghilang saat dimatikan, sumber gangguan terkonfirmasi tanpa keraguan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lakukan uji ON/OFF minimal dua kali untuk memastikan konsistensi.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung pengenalan puncak non-sinkron Bab 8C.</p>
  <p><strong>Sumber:</strong> ISO 2631-2 &amp; ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>D. Aturan Praktis Defleksi Isolator Lantai Atas (2× Lantai Tanah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa mesin di lantai beton bentang panjang menuntut isolator lebih lunak dibanding di lantai dasar tanah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelat lantai atas bersifat lentur sehingga kekakuan tumpuan gedung ikut bekerja seri dengan isolator.</li>
    <li>Defleksi isolator harus jauh lebih besar dari lendutan statik pelat lantai (biasanya δ_iso ≥ 10 × δ_lantai).</li>
    <li>ASHRAE menyarankan pemilihan defleksi 2× lebih besar dari standar lantai dasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_lantai lendutan statik pelat lantai akibat beban unit (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika lantai dasar cukup dengan karet 6 mm, gunakan pegas baja 25–50 mm di lantai atas bentang lebar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas 1.200 RPM di lantai atap beton bentang 9 m yang semula memakai karet 8 mm (memicu dengung ruang bawah) menjadi tenang total setelah dinaikkan ke pegas baja 50 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa pula seluruh sambungan pipa riser dan gantungan pegasnya (Bab 4B &amp; 19D).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel defleksi statik Bab 3C.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>E. Pemetaan Titik Ukur Lantai dan Deteksi Resonansi Pelat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur grid sederhana (tengah bentang vs dekat kolom) untuk memastikan apakah pelat lantai sedang beresonansi lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo puncak selalu berada di tengah bentang antar kolom (antinode mode 1 lantai).</li>
    <li>Dekat kolom utama, getaran lantai paling kecil.</li>
    <li>Rekomendasi praktis: geser posisi mesin mendekati balok induk/kolom bila memungkinkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta getaran grid lantai (mm/s RMS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur minimal 3 titik: di bawah mesin, tengah bentang lantai, dan dekat kolom struktural.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila tengah bentang bergetar 5× lebih besar dari bawah kolom pada frekuensi tunggal 15 Hz, hal tersebut menandakan resonansi lokal pelat lantai.</p>

  <h4>Batas Cakupan</h4>
  <p>Modifikasi struktur pelat lantai harus selalu dirancang oleh insinyur struktur bersertifikat.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep antinode balok Buku 32 Bab 7.</p>
  <p><strong>Sumber:</strong> ISO 2631-2.</p>

  </details>

  <details>
  <summary><h3>F. Memisahkan Getaran Struktural dari Kebisingan Udara (Airborne)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah keluhan penghuni disebabkan rambat getaran struktur atau bunyi bising yang lolos lewat pintu/ducting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila getaran lantai tinggi dan terasa di kaki/kursi → structure-borne vibration (fokus isolator &amp; hanger).</li>
    <li>Bila getaran lantai sangat kecil (&lt; 0,05 mm/s) namun suara dengung keras → airborne noise (fokus insulasi akustik dinding/ducting).</li>
    <li>Menghindari biaya mahal mengganti isolator bila masalah aslinya adalah celah pintu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Structure-borne (rambat padat) vs airborne (rambat udara).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur getaran lantai menggunakan akselerometer seismik dan suara ruangan menggunakan sound level meter (dBA) secara bersamaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti pegas mesin tidak akan menurunkan kebisingan dengung bila suara justru bocor lewat lubang ducting tanpa peredam suara (silencer).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan akustik udara lengkap berada di luar cakupan Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Diagnosis jalur rambat sebelum melakukan investasi perbaikan besar.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

  <details>
  <summary><h3>G. Batas Cakupan Terhadap Getaran Seismik Bangunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa teknik isolasi mesin Buku 33 tidak dirancang untuk menggantikan rekayasa tahan gempa struktur gedung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi mesin bertujuan menahan gangguan harmonik kontinu frekuensi tinggi (&gt; 5 Hz).</li>
    <li>Isolasi seismik gedung menghadapi gempa frekuensi sangat rendah (0,2–3 Hz) dengan simpangan ratusan milimeter.</li>
    <li>Pegas mesin hanya perlu dilengkapi seismic restraint (penahan gempa) agar tidak terlempar saat gempa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seismic snubber / restraint untuk mesin di daerah rawan gempa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan penahan gempa memiliki celah bebas agar tidak menghambat isolasi selama operasi normal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bangunan di zona gempa, pegas terbuka wajib menggunakan tipe housed/restrained spring isolator yang bersertifikat tahan gaya lateral gempa.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan header buku: isolasi getaran seismik bangunan berada di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin batas ruang lingkup seluruh buku.</p>
  <p><strong>Sumber:</strong> ASHRAE Handbook - HVAC Applications, Bab 48.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Laporan Evaluasi Zona dengan Foto Titik Ukur dan Sketsa Arah Sensor</h2></summary>

<p><strong>Catatan:</strong> Sebuah laporan evaluasi getaran yang baik harus dapat dibaca dan ditindaklanjuti oleh manajer pabrik dalam 2 menit, sekaligus cukup lengkap secara teknis untuk diaudit insinyur lain satu tahun kemudian.</p>

  <details>
  <summary><h3>A. Anatomi Laporan Evaluasi ISO 20816 Satu Halaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur baku laporan ringkas mulai dari ringkasan eksekutif, tabel status zona, hingga tindakan selanjutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: Identitas mesin, tanggal ukur, kondisi operasi (RPM, beban), dan standar acuan beserta edisinya.</li>
    <li>Bagian 2: Tabel pembacaan mm/s RMS (H, V, A) diberi warna status Zona A/B/C/D.</li>
    <li>Bagian 3: Foto titik ukur + sketsa arah sensor + ringkasan tindak lanjut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Executive summary status zona warna (A=hijau tua, B=hijau/kuning muda, C=oranye, D=merah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sajikan angka tertinggi (worst-case reading) dan status zona di baris paling atas laporan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Manajer operasional dapat langsung melihat bahwa 1 unit berstatus Zona C memerlukan penjadwalan inspeksi tanpa harus membolak-balik 15 halaman grafik spektrum.</p>

  <h4>Batas Cakupan</h4>
  <p>Lampiran spektrum FFT mentah tetap disisipkan di halaman belakang untuk referensi teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan standar kelengkapan Bab 9G dan Bab 10.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>B. Standar Foto Titik Ukur dan Pemberian Label Digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan pengambilan foto dokumentasi mesin agar posisi tempel sensor selalu jelas dan tidak ambigu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil satu foto keseluruhan unit (wide shot) yang menampilkan motor, kopling, mesin, dan isolator.</li>
    <li>Tambahkan tanda panah/lingkaran digital bertuliskan kode titik (M-DE, M-NDE, P-DE, P-NDE).</li>
    <li>Ambil foto jarak dekat apabila ada anomali visual (baut longgar, karet isolator retak, atau stopper menyentuh).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Visual mapping pemetaan foto kode titik ukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan pencahayaan cukup dan tidak ada tangan/kabel yang menutupi rumah bantalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memberi label digital &#x27;P-DE-H: 3,6 mm/s (Zona C)&#x27; tepat di atas foto pompa menghilangkan 100% keraguan tim mekanik tentang sisi mana yang harus diperiksa.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu ikuti izin kamera dan kebijakan keselamatan area pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil arsip foto dari Bab 16E.</p>
  <p><strong>Sumber:</strong> Praktik terbaik pelaporan ISO 20816.</p>

  </details>

  <details>
  <summary><h3>C. Sketsa Arah Sensor Ortogonal (H, V, A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyertakan diagram panah arah sumbu sederhana agar pembacaan horizontal, vertikal, dan aksial tidak pernah tertukar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tandai arah poros sebagai sumbu Aksial (A).</li>
    <li>Arah tegak lurus poros mendatar sebagai Horizontal (H), dan tegak ke atas sebagai Vertikal (V).</li>
    <li>Sertakan pula keterangan sisi kiri/kanan atau arah pandang (misal &#x27;dilihat dari belakang motor&#x27;).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram sistem koordinat lokal unit mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan simbol standar segitiga/panah kecil di atas foto atau sketsa kotak blok sederhana.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pompa vertikal (vertical inline pump), arah Horizontal perlu diberi keterangan tambahan (misal H1 sejajar pipa, H2 tegak lurus pipa) agar konsisten tiap bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Arah aksial pada satu sisi bisa berlawanan tanda positif/negatif tergantung orientasi sensor; konsistensikan sisi hadap.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan koordinat Bab 10A.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016, Klausul 4.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan Grafik Tren Sederhana dan Perbandingan Baseline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan perkembangan nilai mm/s RMS dari 3–6 pengukuran terakhir agar pembaca langsung melihat apakah masalah stabil atau memburuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tampilkan garis batas B/C dan C/D secara horizontal di grafik tren.</li>
    <li>Beri penanda vertikal bila pernah dilakukan perbaikan (penggantian bantalan, alignment, atau isolator).</li>
    <li>Jangan memotong sumbu Y di atas nol karena melebih-lebihkan perubahan kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik tren deret waktu (time-series trend).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sertakan nilai perubahan dari baseline (+ΔV mm/s dan +%) pada kotak keterangan grafik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua mesin sama-sama di 2,7 mm/s RMS (Zona B): mesin pertama stabil di 2,6–2,7 selama 2 tahun (aman), sedangkan mesin kedua melonjak dari 1,0 ke 2,7 dalam 1 bulan (darurat diselidiki).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan seluruh titik pada grafik memakai pita frekuensi dan metode pemasangan yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Visualisasi langsung Criterion II Bab 9D.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 (Criterion II).</p>

  </details>

  <details>
  <summary><h3>E. Bahasa Laporan Objektif Tanpa Spekulasi Berlebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kredibilitas laporan evaluasi dengan memisahkan secara tegas antara fakta terukur dan hipotesis pemeriksaan lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis fakta: &#x27;P-DE Horizontal tercatat 3,6 mm/s RMS pada pita 10–1.000 Hz, melampaui batas Zona B/C (2,8 mm/s)&#x27;.</li>
    <li>Hindari klaim tanpa bukti: &#x27;Bantalan pasti pecah minggu depan&#x27;.</li>
    <li>Gunakan frasa rekomendasi berbasis bukti untuk tahap pemeriksaan berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan tegas antara observasi terukur, status zona, dan saran inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Akhiri setiap laporan dengan tabel aksi: No | Temuan | Prioritas | Rekomendasi Pemeriksaan | Target Tanggal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan yang objektif dan terukur memudahkan tim manajemen menyetujui anggaran perbaikan serta menjaga kepercayaan jangka panjang terhadap hasil inspeksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghindari tanggung jawab hukum atau bongkar-pasang sia-sia akibat diagnosis dini yang salah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip pengambilan keputusan akhir di Bab 23.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Keputusan Tindak Lanjut dari Zona C dan D tanpa Melompat ke Diagnosis</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum protokol keputusan yang aman dan disiplin ketika sebuah mesin tercatat memasuki Zona C atau Zona D, memisahkan evaluasi keparahan dari diagnosis akar masalah.</p>

  <details>
  <summary><h3>A. Prinsip Emas: Evaluasi Zona ≠ Diagnosis Akar Masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas profesional antara mengatakan &#x27;seberapa parah mesin bergetar&#x27; dengan &#x27;apa penyebab pastinya&#x27;.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO 20816 adalah alat saring keparahan (severity screening), bukan alat diagnosis otomatis.</li>
    <li>Satu nilai 5,0 mm/s RMS dapat disebabkan oleh unbalance, misalignment, baut kendor, atau resonansi.</li>
    <li>Membongkar mesin tanpa pemeriksaan awal sering mengulang masalah yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Screening (evaluasi zona) vs Diagnosis (analisis akar masalah lanjutan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laporkan status zona terlebih dahulu, lalu arahkan pemeriksaan awal yang berisiko rendah dan cepat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim yang langsung mengganti bantalan saat melihat Zona C pada pompa tanpa memeriksa kelonggaran baut kaki hanya mendapati pompa kembali ke Zona C sehari setelah dinyalakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis mendalam (envelope, fase, ODS, FEA) masuk ke ranah Perawatan Prediktif dan buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Batas Cakupan header buku ini.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>B. Protokol Aksi Cepat Saat Mesin Masuk Zona C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan lima langkah pemeriksaan cepat dan aman ketika hasil pengukuran pertama kali menembus batas B/C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Validasi pengukuran (ulangi titik ukur, pastikan kabel terikat, bebas overload, kondisi beban normal).</li>
    <li>2. Periksa visual sekitar (baut jangkar longgar, isolator rusak/short-circuit, pipa bergetar).</li>
    <li>3. Perpendek interval pemantauan (misal mingguan).</li>
    <li>4. Rujuk spektrum ke tim diagnosis/alignment.</li>
    <li>5. Jadwalkan perbaikan terencana sebelum mencapai Zona D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zona C: operasi terbatas hingga kesempatan perbaikan terdekat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat nilai tertinggi dan pastikan tidak ada kenaikan cepat harian yang menuju Zona D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi ulang cepat pada pompa 45 kW yang baru terbaca Zona C berhasil menemukan bahwa satu baut pelat dasar kendor setengah putaran; setelah dikencangkan sesuai torsi, getaran turun ke 1,9 mm/s (Zona B).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menunda penjadwalan perbaikan bila grafik tren terus menanjak tajam.</p>

  <h4>Keterkaitan</h4>
  <p>Operasionalisasi langsung definisi Zona C Bab 9B.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022.</p>

  </details>

  <details>
  <summary><h3>C. Protokol Aksi Darurat Saat Mesin Masuk Zona D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan langkah pengendalian risiko segera ketika getaran cukup besar untuk merusak mesin secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi cepat (tanpa berdiri di garis lemparan komponen berputar berbahaya!).</li>
    <li>Segera lapor supervisor operasi dan pemeliharaan untuk evaluasi pengurangan beban atau penghentian terkendali (controlled shutdown).</li>
    <li>Dilarang menjalankan mesin tanpa pengawasan sampai sumber bahaya diamankan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zona D: risiko kerusakan tinggi; tidak layak dioperasikan terus-menerus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa sekaligus suhu rumah bantalan, suara ketukan keras, dan kebocoran oli/seal sebagai tanda bahaya tambahan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kipas utama pabrik melonjak ke 9,5 mm/s RMS (Zona D pada Group 2 flexible &gt; 7,1 mm/s) disertai suhu bantalan naik drastis, penghentian terkendali menyelamatkan poros dari bengkok permanen.</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan mematikan mesin proses kritis selalu berkoordinasi dengan prosedur K3 (LOTO) dan operasi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Operasionalisasi langsung definisi Zona D Bab 9B.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022.</p>

  </details>

  <details>
  <summary><h3>D. Daftar Periksa Faktor Luar Sebelum Membongkar Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan masalah eksternal yang murah diperbaiki telah disingkirkan sebelum mengeluarkan biaya bongkar besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah ada baut pengiriman/stopper isolator yang masih mengunci?</li>
    <li>Apakah beban proses atau bukaan katup berubah drastis (kavitasi)?</li>
    <li>Apakah ada getaran menular dari mesin tetangga yang sedang rusak?</li>
    <li>Apakah baut kaki/fondasi longgar (soft foot)?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quick external checklist 5 menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji satu per satu faktor eksternal berbiaya nol sebelum mengeluarkan perintah kerja bongkar kopling/bantalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memeriksa bukaan katup hisap yang setengah tertutup langsung menghilangkan kavitasi pompa yang tadinya sempat menggeser pembacaan menuju Zona C.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu lakukan pemeriksaan dengan memperhatikan keselamatan bagian berputar.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh pelajaran praktis jalur rambat dan kondisi operasi (Bab 4, 10, 12).</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran Ulang Pasca-Perbaikan (Verifikasi Penutupan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup siklus evaluasi Zona C/D dengan melakukan pengukuran konfirmasi di bawah kondisi beban dan titik ukur yang persis sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah tindakan perbaikan selesai, jalankan mesin hingga kondisi tunak termal.</li>
    <li>Ukur kembali seluruh 12 titik (H, V, A) dengan sensor dan parameter yang sama.</li>
    <li>Bandingkan hasil sebelum vs sesudah untuk memverifikasi penurunan ke Zona A/B.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Before-after verification sebagai syarat resmi penutupan perintah kerja (work order).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Target penerimaan pasca-perbaikan: kembali ke Zona B (ideal Zona A untuk mesin baru/overhaul).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah penggantian konektor karet dan penyelarasan ulang pompa Unit B (Bab 14D), pengukuran ulang menunjukkan P-DE H turun dari 3,6 mm/s (Zona C) menjadi 1,5 mm/s (Zona B bawah).</p>

  <h4>Batas Cakupan</h4>
  <p>Simpan data pasca-perbaikan sebagai baseline baru mesin pada grafik tren.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali hasil ke siklus dokumentasi Bab 16 dan Bab 22.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 &amp; ISO 20816-3:2022.</p>

  </details>

  <details>
  <summary><h3>F. Penutup Seri Buku 33 dan Peta Rujukan Lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum posisi Buku 33 sebagai fondasi isolasi, pengukuran, dan evaluasi zona ISO 20816 yang mengantar pembaca ke buku spesialis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kembali ke Buku 25 untuk fondasi besaran kinematik.</li>
    <li>Lanjut ke Buku 54 bila keputusan mengarah pada prosedur balancing rotor.</li>
    <li>Lanjut ke rumpun Perawatan Prediktif untuk program manajemen alarm otomatis dan diagnosis bantalan/gigi lanjutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan seri buku Getaran Mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan selalu tabel zona Bab 9 Buku 33 sebagai rujukan tunggal lintas buku dan laporan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menyelesaikan seluruh alur Buku 33, insinyur dapat merancang isolasi getaran yang bekerja, mengukur secara sahih sesuai ISO 5348, menilai zona secara akurat menurut ISO 20816, dan mengambil keputusan tindak lanjut yang tenang serta profesional.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan cakupan Buku 33 tanpa melampaui batas buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan seluruh isi Bab 1 sampai Bab 23 ke dalam ekosistem seri Stepping-Stone.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016, ISO 20816-3:2022 / 2026, ISO 20816-8:2018 &amp; ISO 5348:2021.</p>

  </details>

</details>
